---
name: extract-chemengineering-metadata
description: Extract and validate official ChemEngineering metadata for aPaper DailyPaper.
---

# ChemEngineering

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://www.mdpi.com/journal/chemengineering).

Use electronic ISSN 2305-7084 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source chemengineering --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read the DOI-matched MDPI landing page for its article type, abstract, and citation PDF. Verify the effective Crossref article-level reuse license. When the citation PDF redirects to the publisher CDN, check the volume and article number in the final path.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
