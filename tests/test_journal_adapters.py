import importlib.util, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('journal',ROOT/'skills/manage-apaper-cloud-metadata/scripts/fetch_journal_collection.py')
j=importlib.util.module_from_spec(spec);spec.loader.exec_module(j)
class JournalAdapterTests(unittest.TestCase):
    def fixture(self):
        c=json.loads((ROOT/'skills/manage-apaper-cloud-metadata/scripts/journal_sources.json').read_text())['jlb']
        r={'DOI':'10.1/example','URL':'https://doi.org/10.1/example','type':'journal-article','title':['Legal scholarship'], 'author':[{'given':'A','family':'Author'}], 'abstract':'<jats:p>Actual licensed abstract.</jats:p>', 'published-online':{'date-parts':[[2026,2,4]]},'published-print':{'date-parts':[[2026,6]]}, 'license':[{'URL':'https://creativecommons.org/licenses/by/4.0/','start':{'date-parts':[[2026,2,4]]}}]}
        return c,r
    def normalize(self,r):
        c,_=self.fixture()
        return j.normalize('10.1/example',r,None,c,'jlb',2026,'2026-10-14T15:44:19Z',Path('/tmp'))
    def test_dates_abstract_author_order_and_issue_precision(self):
        _,r=self.fixture();record,status,_=self.normalize(r)
        self.assertEqual(status,'admitted');self.assertEqual(record['published_at'],'2026-02-04')
        self.assertEqual(record['journal']['issue_published_at'],'2026-06');self.assertEqual(record['abstract'],'Actual licensed abstract.')
        self.assertEqual(record['authors'],['A Author']);self.assertIsNone(record['journal']['article_number'])
    def test_missing_abstract_and_license_are_unresolved(self):
        _,r=self.fixture();r.pop('abstract');self.assertEqual(self.normalize(r)[1],'unresolved')
        _,r=self.fixture();r['license'][0]['URL']='https://creativecommons.org/licenses/by-nc/4.0/';self.assertEqual(self.normalize(r)[1],'excluded')
    def test_publication_updates_and_retractions(self):
        _,r=self.fixture();r['update-to']=[{'DOI':'10.1/example','type':'new_version','updated':{'date-parts':[[2026,3]]}}]
        record,status,_=self.normalize(r);self.assertEqual(status,'admitted');self.assertEqual(record['journal']['publication_updates'][0]['published_at'],'2026-03')
        r['update-to'][0]['type']='retraction';self.assertEqual(self.normalize(r)[1],'excluded')
    def test_future_and_corrections_are_excluded(self):
        _,r=self.fixture();r['published-online']={'date-parts':[[2026,12,1]]};self.assertEqual(self.normalize(r)[1],'excluded')
        _,r=self.fixture();r['title']=['Correction: Legal scholarship'];self.assertEqual(self.normalize(r)[1],'excluded')
    def test_incomplete_and_repeated_pagination_fail(self):
        c,_=self.fixture()
        response={'message':{'total-results':2,'items':[]}}
        with patch.object(j,'acquire',return_value=json.dumps(response).encode()):
            with self.assertRaisesRegex(ValueError,'incomplete pagination'):j.crossref(c,2026,'2026-10-14T15:44:19Z',Path('/tmp'))
        response={'message':{'total-results':2,'items':[{'DOI':'10.1/a'}],'next-cursor':'repeat'}}
        with patch.object(j,'acquire',return_value=json.dumps(response).encode()):
            with self.assertRaisesRegex(ValueError,'repeated nonterminal'):j.crossref(c,2026,'2026-10-14T15:44:19Z',Path('/tmp'))
    def test_truncated_json_is_rejected(self):
        c,_=self.fixture()
        with patch.object(j,'acquire',return_value=b'{"message":'):
            with self.assertRaises(json.JSONDecodeError):j.crossref(c,2026,'2026-10-14T15:44:19Z',Path('/tmp'))
    def test_cached_byte_ceiling_and_empty_response_fail(self):
        import hashlib
        with tempfile.TemporaryDirectory() as directory:
            raw=Path(directory);url='https://publisher.example/metadata'
            path=raw/(hashlib.sha256(url.encode()).hexdigest()+'.input')
            with patch.object(j,'LIMIT',8):
                path.write_bytes(b'12345678')
                with self.assertRaisesRegex(ValueError,'byte ceiling'):j.acquire(url,raw)
                path.write_bytes(b'')
                with self.assertRaisesRegex(ValueError,'empty'):j.acquire(url,raw)

    def test_janeway_preassigned_doi_is_excluded_before_xml_acquisition(self):
        c,r=self.fixture()
        c.update(adapter='olh', article_hosts=['example.org'], pdf_paths={})
        r['URL']='https://example.org/article/id/42/'
        page=b'''<html><meta name="citation_doi" content="10.1/example">
        <meta name="dc.description" content="This is an accepted article with a DOI pre-assigned that is not yet published. Pending abstract.">
        <meta name="citation_xml_url" content="https://example.org/article/id/42/download/xml/"></html>'''
        with patch.object(j,'acquire',return_value=page) as acquire:
            _,status,reason=j.normalize('10.1/example',r,None,c,'fixture',2026,'2026-12-31T12:00:00Z',Path('/tmp'))
        self.assertEqual((status,reason),('excluded','publisher_article_type: Accepted manuscript (unpublished)'))
        acquire.assert_called_once()

    def test_ojs_license_comes_from_article_rights_metadata(self):
        c,r=self.fixture()
        landing='https://journal.test/article/view/1'
        pdf='https://journal.test/article/download/1/2'
        c.update(adapter='ojs',article_hosts=['journal.test'],pdf_paths={'journal.test':r'/article/download/[0-9]+/[0-9]+'},types=['Articles'])
        r.update(URL=landing,license=[])
        page=b'''<html><meta name="citation_doi" content="10.1/example">
        <meta name="DC.Type.articleType" content="Articles">
        <meta name="DC.Rights" content="Copyright (c) 2026 The Authors.">
        <meta name="DC.Rights" content="https://creativecommons.org/licenses/by/4.0">
        <meta name="citation_pdf_url" content="/article/download/1/2">
        <footer><a rel="license" href="https://creativecommons.org/licenses/by/4.0/">Site license</a></footer></html>'''
        with patch.object(j,'acquire',return_value=page):
            record,status,_=j.normalize('10.1/example',r,None,c,'fixture',2026,'2026-12-31T12:00:00Z',Path('/tmp'))
        self.assertEqual(status,'admitted')
        self.assertEqual(record['pdf_url'],pdf)
        self.assertEqual(record['journal']['license_url'],'https://creativecommons.org/licenses/by/4.0/')
        restricted=page.replace(b'content="https://creativecommons.org/licenses/by/4.0"',b'content="https://creativecommons.org/licenses/by-nc/4.0"')
        with patch.object(j,'acquire',return_value=restricted):
            _,status,reason=j.normalize('10.1/example',r,None,c,'fixture',2026,'2026-12-31T12:00:00Z',Path('/tmp'))
        self.assertEqual((status,reason),('excluded','non_cc_by_license_outside_redistribution_scope'))

    def test_springer_uses_article_rights_when_vor_license_is_missing(self):
        c,r=self.fixture()
        landing='https://link.springer.com/article/10.1/example'
        c.update(adapter='springeropen',article_hosts=['link.springer.com'],pdf_paths={},types=['Research'])
        r.update(URL=landing,license=[{'URL':'https://creativecommons.org/licenses/by-nc/4.0','content-version':'am'}])
        page=b'''<html><meta name="citation_doi" content="10.1/example">
        <meta name="citation_article_type" content="Research">
        <section><div id="rightslink-content"><p>This article is licensed under a Creative Commons Attribution 4.0 International License.
        To view a copy of this licence, visit <a href="http://creativecommons.org/licenses/by/4.0/">the license</a>.</p></div></section></html>'''
        with patch.object(j,'acquire',return_value=page):
            record,status,_=j.normalize('10.1/example',r,None,c,'fixture',2026,'2026-12-31T12:00:00Z',Path('/tmp'))
        self.assertEqual(status,'admitted')
        self.assertEqual(record['journal']['license_url'],'https://creativecommons.org/licenses/by/4.0/')

    def test_elife_jats_requires_matching_identity_and_pdf_version(self):
        xml='https://cdn.elifesciences.org/articles/12345/elife-12345-v2.xml'
        pdf=xml.removesuffix('.xml')+'.pdf'
        r={'link':[{'URL':xml,'content-version':'vor'},{'URL':pdf,'content-version':'vor'}]}
        document=b'''<article article-type="research-article" xmlns:xlink="http://www.w3.org/1999/xlink">
        <front><article-meta><article-id pub-id-type="doi">10.7554/eLife.12345</article-id>
        <abstract><p>Verified abstract.</p></abstract><permissions><license xlink:href="https://creativecommons.org/licenses/by/4.0/"/>
        </permissions></article-meta></front></article>'''
        with patch.object(j,'acquire',return_value=document):
            self.assertEqual(j.elife_journal_fields('10.7554/elife.12345',r,Path('/tmp')),
                             ('research-article',pdf,'Verified abstract.',['https://creativecommons.org/licenses/by/4.0/'],xml))
            r['link'][1]['URL']=pdf.replace('-v2','-v1')
            self.assertIsNone(j.elife_journal_fields('10.7554/elife.12345',r,Path('/tmp'))[1])
        with patch.object(j,'acquire',return_value=document.replace(b'eLife.12345',b'eLife.12346')):
            with self.assertRaisesRegex(ValueError,'DOI mismatch'):
                j.elife_journal_fields('10.7554/elife.12345',r,Path('/tmp'))

if __name__=='__main__':unittest.main()
