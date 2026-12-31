#!/usr/bin/env python3
"""Bounded publisher/Crossref journal extraction. No runtime service dependency."""
from __future__ import annotations
import argparse, concurrent.futures, hashlib, html, json, re, threading, time
from xml.etree import ElementTree
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urlencode, urljoin, urlsplit
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from html.parser import HTMLParser
LIMIT=32*1024*1024

# First-party page labels used when the journal's Crossref deposit has only the
# generic journal-article type. Each configured journal also pins its PDF route.
PUBLISHER_ARTICLE_TYPE={
    'nature': r'<(?:li|span)[^>]*class="[^"]*c-article-identifiers__type[^"]*"[^>]*>(.*?)</(?:li|span)>',
    'copernicus': r'class="ms-type[^>]*>.*?class="col-auto"[^>]*>(.*?)</div>',
    'aps': r'class="[^"]*(?:article-type-label|article-tag)[^"]*"[^>]*>(.*?)</[^>]+>',
    'rsc': r'class="[^"]*article-type[^"]*"[^>]*>(.*?)</[^>]+>',
    'iop': r'class="[^"]*wd-jnl-art-sur-title[^"]*"[^>]*>(.*?)</span>',
    'springeropen': r'<(?:li|span)[^>]*class="[^"]*c-article-identifiers__type[^"]*"[^>]*>(.*?)</(?:li|span)>',
    'olh': r'class="[^"]*article-type[^"]*"[^>]*>(.*?)</[^>]+>',
    'quantum': r'<article[^>]+class="[^"]*\btype-(paper)\b',
    'scholastica': None,
    'ojs': None,
    'cogitatio': None,
    'sciltp': None,
    'beilstein': None,
    'mdpi': None,
    'econometric_society': None,
    'diamond_oa': None,
}


def janeway_article_xml(parser,landing,doi,raw,excluded_sections):
    url=parser.meta.get('citation_xml_url','')
    parsed=urlsplit(url)
    if parsed.scheme!='https' or parsed.hostname!=urlsplit(landing).hostname or not re.fullmatch(r'/article/id/[0-9]+/download/xml/',parsed.path):
        raise ValueError('missing publisher JATS URL')
    try:
        article=ElementTree.fromstring(acquire(url,raw))
    except ElementTree.ParseError as error:
        raise ValueError('incomplete publisher JATS') from error
    metadata=article.find('./front/article-meta')
    if metadata is None or (metadata.findtext("./article-id[@pub-id-type='doi']") or '').strip().lower()!=doi:
        raise ValueError('publisher JATS DOI mismatch')
    abstract=metadata.find('abstract')
    licenses=[license.get('{http://www.w3.org/1999/xlink}href') for license in metadata.findall('./permissions/license')]
    section=metadata.findtext('./article-categories/subj-group/subject')
    native=section if section in excluded_sections else article.get('article-type','')
    return native,text(''.join(abstract.itertext())) if abstract is not None else '',[url for url in licenses if url]


def publisher_journal_fields(adapter,c,doi,landing,r,raw):
    if urlsplit(landing).hostname not in c['article_hosts']:
        raise ValueError('journal article landing host differs from configured publisher')
    page=acquire(landing,raw).decode('utf-8')
    parser=Metadata()
    parser.feed(page)
    identity=parser.meta.get('citation_doi') or parser.meta.get('dc.identifier') or ''
    identity=identity.lower().removeprefix('https://doi.org/').removeprefix('doi:')
    if identity!=doi or '</html>' not in page.lower():
        raise ValueError('publisher article page incomplete or DOI mismatch')
    if adapter=='olh' and parser.meta.get('dc.description','').startswith('This is an accepted article with a DOI pre-assigned that is not yet published.'):
        return 'Accepted manuscript (unpublished)',None,'',[],''
    if adapter=='olh' and parser.meta.get('citation_title','').casefold().startswith('[retracted]'):
        return 'Retracted article',None,'',[],''
    native=parser.meta.get('citation_article_type') or parser.meta.get('dc.type') or ''
    selector=PUBLISHER_ARTICLE_TYPE[adapter]
    match=re.search(selector,page,re.S|re.I) if selector else None
    if match and text(match[1]):
        native=text(match[1])
    publisher_abstract=text(parser.meta.get('citation_abstract') or parser.meta.get('dc.description',''))
    if adapter in ('ojs','cogitatio','scholastica'):
        native=parser.meta.get('dc.type.articletype','')
    if adapter=='ojs':
        publisher_rights=parser.rights
    else:
        publisher_rights=parser.licenses
    if adapter=='cogitatio':
        notice=re.search(r'distributed under the terms of the Creative Commons[^<]+?\((https?://creativecommons[.]org/[^)]+)\)',page)
        if notice:
            parser.licenses.append(notice[1])
    if adapter=='scholastica' and parser.meta.get('dc.rights'):
        parser.licenses.append(parser.meta['dc.rights'])
    if adapter=='olh' and parser.meta.get('citation_xml_url'):
        native,xml_abstract,licenses=janeway_article_xml(parser,landing,doi,raw,c.get('excluded_sections',[]))
        publisher_abstract=xml_abstract or publisher_abstract
        parser.licenses.extend(licenses)
    if adapter=='springeropen':
        rights=re.search(r'<div[^>]+id="rightslink-content"[^>]*>(.*?)</section>',page,re.S)
        if rights:
            match=re.search(r'This article is licensed under a Creative Commons[^<]+.*?href="(https?://creativecommons[.]org/[^"<>]+)"',rights[1],re.S)
            if match:
                parser.licenses.append(match[1])
    if not publisher_abstract and adapter in ('nature','springeropen'):
        section=re.search(r'<div[^>]+id="(?:Abs1|abstract)-content"[^>]*>(.*?)</div>',page,re.S|re.I)
        if section:publisher_abstract=text(section[1])
    if native.casefold() in ('','journal-article','text','journal article'):
        raise ValueError('missing publisher-native article type')
    links=[parser.meta.get('citation_pdf_url','')]
    links.extend(link['URL'] for link in r.get('link',[]) if link.get('content-version') in ('vor','unspecified',None))
    pdf=None
    for candidate in filter(None,links):
        url=urljoin(landing,candidate)
        parsed=urlsplit(url)
        pattern=c['pdf_paths'].get(parsed.hostname)
        if parsed.scheme=='https' and not parsed.username and not parsed.password and parsed.port is None and pattern and re.fullmatch(pattern,parsed.path):
            pdf=url
            break
    article_date=parser.meta.get('citation_online_date') or parser.meta.get('dc.date.issued') or parser.meta.get('citation_publication_date') or parser.meta.get('citation_date','')
    article_date=article_date.replace('/','-')
    return native,pdf,publisher_abstract,publisher_rights,article_date


def elife_journal_fields(doi,record,raw):
    article_id=doi.removeprefix('10.7554/elife.')
    if not re.fullmatch(r'[0-9]+',article_id):
        raise ValueError('unexpected eLife article DOI')
    prefix=f'https://cdn.elifesciences.org/articles/{article_id}/elife-{article_id}-v'
    xml=next((link['URL'] for link in record.get('link',[]) if link.get('content-version')=='vor'
              and re.fullmatch(re.escape(prefix)+r'[0-9]+[.]xml',link['URL'])),None)
    if not xml:
        raise ValueError('eLife version-of-record JATS deposit is missing')
    try:
        article=ElementTree.fromstring(acquire(xml,raw))
    except ElementTree.ParseError as error:
        raise ValueError('invalid eLife JATS') from error
    meta=article.find('./front/article-meta')
    if meta is None or (meta.findtext("./article-id[@pub-id-type='doi']") or '').strip().lower()!=doi:
        raise ValueError('eLife JATS DOI mismatch')
    abstract=meta.find('abstract')
    licenses=[node.get('{http://www.w3.org/1999/xlink}href') for node in meta.findall('./permissions/license')]
    pdf=xml.removesuffix('.xml')+'.pdf'
    if not any(link['URL']==pdf and link.get('content-version')=='vor' for link in record.get('link',[])):
        pdf=None
    return article.get('article-type',''),pdf,text(''.join(abstract.itertext())) if abstract is not None else '',[url for url in licenses if url],xml


def scipost_publications(c,year,cutoff,raw):
    base='https://scipost.org/api/publications/'
    items={}; pages=[]; total=None; previous_date='9999-12-31'
    for offset in range(0,25000,500):
        url=base+'?'+urlencode({'format':'json','limit':500,'offset':offset})
        response=json.loads(acquire(url,raw)); batch=response['results']
        if total is None:
            total=response['count']
        if total!=response['count'] or len(batch)!=min(500,total-offset):
            raise ValueError('SciPost publications pagination changed or ended prematurely')
        pages.append({'url':url,'count':len(batch),'total':total})
        for article in batch:
            published=article['publication_date']
            if published>previous_date:
                raise ValueError('SciPost publications are out of date order')
            previous_date=published
            if published<f'{year}-01-01':
                return items,pages
            if published>cutoff[:10] or article['doi_label'].split('.',1)[0]!=c['slug']:
                continue
            doi=article['doi'].lower()
            if doi in items or ('10.21468/'+article['doi_label']).lower()!=doi:
                raise ValueError('invalid or duplicate SciPost publication DOI')
            if not re.fullmatch('/'+re.escape(c['slug'])+r'(?:[.][0-9]+){2,3}',article['url']):
                raise ValueError('unexpected SciPost article path')
            items[doi]=dict(article,provenance=url)
        if offset+len(batch)==total:
            return items,pages
    raise ValueError('SciPost publications pagination bound exceeded')

class Metadata(HTMLParser):
    def __init__(self): super().__init__(); self.meta={}; self.licenses=[]; self.rights=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='meta' and a.get('name') and a.get('content'):
            name=a['name'].lower()
            self.meta.setdefault(name,a['content'])
            if name=='dc.rights' and re.fullmatch(r'https?://creativecommons[.]org/[^\s]+',a['content']):
                self.rights.append(a['content'])
        if tag in ('a','link') and 'license' in a.get('rel','').lower().split() and a.get('href'):
            self.licenses.append(a['href'])
CONTACT='contact@apaper.ai'
USER_AGENT=f'aPaper-Cloud-Metadata/1.0 (mailto:{CONTACT})'
CROSSREF_LOCK=threading.Lock()
PUBLISHER_SLOTS=threading.BoundedSemaphore(8)
crossref_next_request=0.0


def retry_after(error):
    value=error.headers.get('Retry-After', '5') if error.headers else '5'
    try:
        return max(1, int(value))
    except ValueError:
        try:
            return max(1, parsedate_to_datetime(value).timestamp() - time.time())
        except (TypeError, ValueError):
            return 5


def read_response(url):
    with urlopen(Request(url, headers={'User-Agent':USER_AGENT}), timeout=25) as response:
        data=response.read(LIMIT+1)
        if len(data)>=LIMIT:
            raise ValueError('response ceiling reached; completeness unproven')
        length=response.headers.get('Content-Length')
        if length and not response.headers.get('Content-Encoding') and len(data)!=int(length):
            raise ValueError('truncated response')
        if not data:
            raise ValueError('empty acquisition response')
        return data


def crossref_response(url):
    global crossref_next_request
    with CROSSREF_LOCK:
        time.sleep(max(0, crossref_next_request-time.monotonic()))
        crossref_next_request=time.monotonic()+1
    try:
        return read_response(url)
    except HTTPError as error:
        if error.code==429:
            with CROSSREF_LOCK:
                crossref_next_request=max(crossref_next_request,time.monotonic()+retry_after(error))
        raise


def acquire(url, raw, *, page=None):
    cache_key=url if page is None else f'{url}#page={page}'
    path=raw/(hashlib.sha256(cache_key.encode()).hexdigest()+'.input')
    if path.exists():
        data=path.read_bytes()
        if not data or len(data)>=LIMIT:
            raise ValueError('cached response is empty or reaches the byte ceiling')
        return data
    for attempt in range(5):
        try:
            if url.startswith('https://api.crossref.org/'):
                data=crossref_response(url)
            else:
                with PUBLISHER_SLOTS:
                    data=read_response(url)
            path.write_bytes(data)
            return data
        except (OSError, ValueError) as error:
            if isinstance(error, HTTPError) and 400<=error.code<500 and error.code not in (408,429):
                raise RuntimeError(f'{url}: {error}') from error
            if attempt==4:
                raise RuntimeError(f'{url}: {error}') from error
            time.sleep(retry_after(error) if isinstance(error, HTTPError) and error.code==429 else attempt+1)


def text(value):
    value=re.sub(r'</(?:jats:)?(?:p|title|sec)>','\n',value,flags=re.I)
    return '\n'.join(' '.join(html.unescape(re.sub('<[^>]+>',' ',line)).split()) for line in value.splitlines() if line.strip()).strip()
def date(parts):
    if not parts:return None
    p=parts.get('date-parts',[[]])[0]
    return '-'.join(str(n) if i==0 else f'{n:02d}' for i,n in enumerate(p)) or None
def crossref(c,year,cutoff,raw):
    items={};pages=[];dups=0
    page_size=500
    # Union covers online-first and records which only provide issue dates.
    for field in ['online-pub-date','pub-date']:
        cursor='*';seen=set();total=None;count=0
        for number in range(200):
            filters=f'from-{field}:{year}-01-01,until-{field}:{cutoff[:10]},until-created-date:{cutoff[:10]}'
            query={'filter':filters,'rows':page_size,'cursor':cursor,'mailto':CONTACT}
            if c['adapter'] not in ('cambridge','oup','plos'):
                query['select']='DOI,title,author,abstract,URL,ISSN,container-title,publisher,resource,link,license,type,created,issued,published-online,published-print,volume,issue,article-number,page,relation,update-to,assertion'
            url='https://api.crossref.org/journals/'+c['issn']+'/works?'+urlencode(query)
            msg=json.loads(acquire(url,raw,page=number))['message'];batch=msg['items']
            if total is None:total=msg['total-results']
            if total!=msg['total-results']:raise ValueError('Crossref count changed within pagination')
            terminal=len(batch)<page_size and count+len(batch)==total
            pages.append({'url':url,'count':len(batch),'total':total,'terminal':terminal})
            if not batch:
                if count!=total:raise ValueError(f'incomplete pagination {count}/{total}')
                break
            count+=len(batch)
            for r in batch:
                doi=r['DOI'].lower()
                if doi in seen:raise ValueError('repeated nonterminal Crossref identity')
                seen.add(doi)
                if doi in items:dups+=1
                items[doi]=r
            if terminal:break
            cursor=msg['next-cursor']
        else:raise ValueError('pagination bound exceeded')
    return items,pages,dups

def plos(c,year,cutoff,raw):
    items={};pages=[];total=None
    q=f'eissn:{c["issn"]} AND doc_type:full AND publication_date:[{year}-01-01T00:00:00Z TO {cutoff}]'
    fields='id,eissn,journal,article_type,publication_date,abstract'
    for start in range(0,30001,200):
        url='https://api.plos.org/search?'+urlencode({'q':q,'wt':'json','rows':200,'start':start,'sort':'id asc','fl':fields})
        r=json.loads(acquire(url,raw))['response'];batch=r['docs']
        if total is None:total=r['numFound']
        if r['numFound']!=total:raise ValueError('publisher count changed')
        pages.append({'url':url,'count':len(batch),'total':total,'terminal':not batch})
        if not batch:
            if len(items)!=total:raise ValueError('publisher pagination mismatch')
            if total == 0:raise ValueError('empty publisher corpus requires explicit latest-period investigation')
            return items,pages
        for item in batch:
            if item['id'] in items:raise ValueError('duplicate publisher identity')
            if item['eissn']!=c['issn'] or item['journal'].casefold()!=c['title'].casefold():raise ValueError('publisher identity mismatch')
            items[item['id'].lower()]=item
    raise ValueError('publisher pagination bound exceeded')

def normalize(doi,r,p,c,source,year,cutoff,raw,publication=None):
    adapter=c['adapter']
    online=date(r.get('published-online'));issue=date(r.get('published-print'));published=p['publication_date'][:10] if p else online or date(r.get('issued'))
    needs_publisher_date=adapter in PUBLISHER_ARTICLE_TYPE and len(published or '')<10
    if not needs_publisher_date and (not published or not f'{year}-01-01'<=published<=cutoff[:10]):return None,'excluded','outside_canonical_publication_period'
    if not p and r.get('created',{}).get('date-time','')>cutoff:
        return None,'excluded','first_doi_deposit_after_snapshot_cutoff'
    title=text((r.get('title') or [''])[0]);abstract=text(' '.join(p.get('abstract',[]))) if p else text(r.get('abstract',''))
    native=p['article_type'] if p else r.get('type','')
    if not p and native in ('journal-issue','journal-volume','journal'):
        return None,'excluded','publisher_deposit_type: '+native
    publisher_licenses=[]
    article_provenance=[]
    landing=r.get('resource',{}).get('primary',{}).get('URL') or r['URL'];pdf=None
    update_types=('correction','retraction','withdrawal','expression_of_concern','erratum')
    if any(x.get('type') in update_types for x in r.get('update-to',[])) or r.get('relation',{}).get('is-retracted-by'):
        return None,'excluded','publication_update_or_retraction_relation'
    if adapter=='cambridge':
        try:
            b=acquire(landing,raw);page=b.decode('utf-8');parser=Metadata();parser.feed(page)
            if '</html>' not in page.lower() or parser.meta.get('citation_doi','').lower()!=doi:return None,'unresolved','publisher_page_incomplete_or_identity_mismatch'
            match=re.search(r'>\s*Type\s*</dt>\s*<dd[^>]*>(.*?)</dd>',page,re.S);native=text(match[1]) if match else ''
            if not native:
                return None,'unresolved','missing_publisher_native_article_type'
            pdf=parser.meta.get('citation_pdf_url');abstract=text(parser.meta.get('citation_abstract','')) or abstract
        except Exception as e:return None,'unresolved','publisher_page_acquisition: '+str(e)
    elif adapter=='plos':
        landing=f'https://journals.plos.org/{c["slug"]}/article?id={doi}'
        pdf=f'https://journals.plos.org/{c["slug"]}/article/file?id={doi}&type=printable'
    elif adapter=='oup':
        pdf=next((a['URL'] for a in r.get('link',[]) if a.get('content-version') in ('vor',None) and a.get('content-type')=='application/pdf' and a['URL'].startswith('https://academic.oup.com/') and '/article-pdf/' in a['URL']),None)
    elif adapter=='elife':
        try:
            native,pdf,publisher_abstract,publisher_licenses,xml=elife_journal_fields(doi,r,raw)
            abstract=publisher_abstract or abstract
            article_provenance.append(xml)
            landing='https://elifesciences.org/articles/'+doi.removeprefix('10.7554/elife.')
        except (RuntimeError,ValueError) as error:
            return None,'unresolved','publisher_jats_acquisition: '+str(error)
    elif adapter=='scipost':
        if not publication:
            return None,'unresolved','article_absent_from_scipost_publications'
        native=c['types'][0]
        published=publication['publication_date']
        abstract=text(publication['abstract'])
        landing='https://scipost.org'+publication['url']
        pdf=landing+'/pdf'
        if publication['cc_license']=='CC BY 4.0':
            publisher_licenses=['https://creativecommons.org/licenses/by/4.0/']
        article_provenance.append(publication['provenance'])
    elif adapter in PUBLISHER_ARTICLE_TYPE:
        try:
            if adapter=='springeropen' and urlsplit(landing).hostname=='link.springer.com' and urlsplit(landing).path.lower()=='/'+doi:
                landing='https://link.springer.com/article/'+doi
            native,pdf,publisher_abstract,publisher_licenses,publisher_date=publisher_journal_fields(adapter,c,doi,landing,r,raw)
            abstract=publisher_abstract or abstract
        except (RuntimeError,UnicodeError,ValueError) as error:
            return None,'unresolved','publisher_page_acquisition: '+str(error)
    else:
        raise ValueError(f'unsupported journal adapter {adapter}')
    if native.casefold() not in {item.casefold() for item in c['types']} or re.match(r'(?i)^(correction|retraction|expression of concern|erratum|editorial|corrigendum)',title):return None,'excluded','publisher_article_type: '+native
    if needs_publisher_date:
        if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}',publisher_date):
            return None,'unresolved','missing_exact_publisher_publication_date'
        published=publisher_date
        if not f'{year}-01-01'<=published<=cutoff[:10]:
            return None,'excluded','outside_canonical_publication_period'
    licenses=[l['URL'].replace('http://creativecommons.org/','https://creativecommons.org/') for l in r.get('license',[]) if (date(l.get('start')) or '0000')<=cutoff[:10] and l.get('content-version','unspecified') in ('vor','unspecified')]
    if adapter in ('elife','scipost') or not licenses:
        licenses=[u.replace('http://creativecommons.org/','https://creativecommons.org/') for u in publisher_licenses]
    license=next((l.rstrip('/')+'/' for l in licenses if re.fullmatch(r'https://creativecommons\.org/(?:licenses/by/(?:3\.0/igo|[1-4]\.0)|publicdomain/zero/1\.0)/?',l)),None)
    if not license and p:
        try:
            b=acquire(landing,raw);page=b.decode('utf-8');parser=Metadata();parser.feed(page)
            if '</html>' in page.lower() and parser.meta.get('citation_doi','').lower()==doi:
                match=re.search(r'https?://creativecommons.org/(?:licenses/by/4.0/|publicdomain/zero/1.0/)' ,page)
                if match: license=match.group().replace('http://','https://')
        except Exception: pass
    if not license:
        if any(re.match(r'https://creativecommons\.org/licenses/(?!by/)',url) for url in licenses):return None,'excluded','non_cc_by_license_outside_redistribution_scope'
        return None,'unresolved','missing_effective_abstract_reuse_license'
    authors=[' '.join(filter(None,[a.get('given'),a.get('family')])) or a.get('name','') for a in r.get('author',[])]
    if not abstract or not title or not authors or any(not a for a in authors):return None,'unresolved','missing_abstract_title_or_ordered_authors'
    journal={'title':c['title'],'publisher':c['publisher'],'issns':[c['issn']], 'article_type':native,'volume':r.get('volume'),'issue':r.get('issue'),'article_number':r.get('article-number'),'pages':r.get('page'),'provenance_urls':['https://api.crossref.org/works/'+doi,landing,*article_provenance],'online_published_at':online,'issue_published_at':issue,'license_url':license,'publication_updates':[{'doi':u['DOI'].lower(),'update_type':u['type'],'published_at':date(u.get('updated'))} for u in r.get('update-to',[])]}
    return {'schema_version':1,'source_kind':'journal','journal':journal,'id':doi,'venue_id':source,'edition_id':f'{source}:{year}','year':year,'title':title,'authors':authors,'abstract':abstract,'landing_url':landing,'pdf_url':pdf,'doi':doi,'categories':[],'published_at':published,'updated_at':published,'acceptance_status':'published','provenance_url':'https://api.crossref.org/works/'+doi,'metadata_channel':'publisher-crossref'+('-plos-api' if p else '-cambridge-page' if adapter=='cambridge' else '-'+adapter+'-page' if adapter in PUBLISHER_ARTICLE_TYPE else '')},'admitted','licensed_published_article'

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source',required=True);ap.add_argument('--year',type=int,required=True);ap.add_argument('--cutoff',required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
    c=json.loads(Path(__file__).with_name('journal_sources.json').read_text())[a.source]
    print(json.dumps(collect(a.source,c,a.year,a.cutoff,a.output)))


def collect(source,c,year,cutoff,output):
    output.mkdir(parents=True,exist_ok=True);raw=output/'raw';raw.mkdir(exist_ok=True)
    records,pages,dups=crossref(c,year,cutoff,raw)
    publisher,ppages=plos(c,year,cutoff,raw) if c['adapter']=='plos' else ({},[])
    scipost,spages=scipost_publications(c,year,cutoff,raw) if c['adapter']=='scipost' else ({},[])
    ids=sorted(set(publisher) if publisher else records.keys()|scipost.keys());out=[];audit=[]
    def one(doi):
        if c['adapter']=='elife' and re.fullmatch(r'10[.]7554/elife[.][0-9]+[.][0-9]+',doi) and doi.rsplit('.',1)[0] in records:
            return doi,None,'excluded','version_doi_of_enumerated_article'
        if publisher.get(doi,{}).get('article_type') not in c['types'] and publisher:
            return doi,None,'excluded','publisher_article_type: '+publisher[doi].get('article_type','unknown')
        if doi not in records:return doi,None,'unresolved','publisher_identity_absent_from_deposit'
        record,status,reason=normalize(doi,records[doi],publisher.get(doi),c,source,year,cutoff,raw,scipost.get(doi))
        return doi,record,status,reason
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for doi,record,status,reason in pool.map(one,ids):
            upstream=records.get(doi,{})
            audit.append({'doi':doi,'status':status,'reason':reason,'publisher_updates':upstream.get('update-to',[]),'publisher_relations':upstream.get('relation',{}),'publisher_license_urls':[x['URL'] for x in upstream.get('license',[])],'publisher_article_type':publisher.get(doi,{}).get('article_type') or upstream.get('type')})
            if record:out.append(record)
    checks_path = output/'pdf-checks.json'
    if checks_path.exists():
        checks = json.loads(checks_path.read_text())
        for record in out:
            check = checks.get(record['id'])
            if check and check['url'] == record['pdf_url'] and check['status'] != 'verified': record['pdf_url'] = None
    counts={k:sum(x['status']==k for x in audit) for k in ['admitted','excluded','unresolved']}
    basis='PLOS publisher Solr index' if publisher else 'SciPost publications API and publisher-deposited Crossref works' if scipost else 'publisher-deposited Crossref online/issued works'
    coverage={'period_start':f'{year}-01-01','period_end':cutoff[:10],'cutoff':cutoff,'included_article_types':c['types'],'discovered':len(ids),**counts,'duplicates':dups,'completeness':'snapshot_partial' if counts['unresolved'] else 'snapshot_complete','identity_basis':basis}
    result={'source':source,'identity':c,'coverage':coverage,'identity_basis':basis,'duplicate_basis':'overlap between the two Crossref date-filter enumerations; packs contain unique DOI records','crossref_only_ids':sorted(set(records)-set(publisher or scipost)) if (publisher or scipost) else [],'pages':pages+ppages+spages,'identities':audit,'raw_input_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in raw.iterdir()}}
    (output/(source+'.jsonl')).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in out))
    (output/'reconciliation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    if not out:raise ValueError('zero admitted articles is not successful ingestion')
    return coverage
if __name__=='__main__':main()
