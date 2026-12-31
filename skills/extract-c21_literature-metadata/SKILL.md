---
name: extract-c21_literature-metadata
description: Extract and validate official C21 Literature Journal of 21st-Century Writings metadata for aPaper DailyPaper.
---

# C21 Literature: Journal of 21st-Century Writings

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://c21.openlibhums.org/).

Use electronic ISSN 2045-5224 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source c21_literature --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Match publisher landing-page and JATS DOI metadata. Preserve the article-level license and exclude publisher-marked accepted manuscripts awaiting publication.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
