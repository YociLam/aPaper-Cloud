---
name: extract-comics_grid-metadata
description: Extract and validate official The Comics Grid Journal of Comics Scholarship metadata for aPaper DailyPaper.
---

# The Comics Grid: Journal of Comics Scholarship

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://www.comicsgrid.com/).

Use electronic ISSN 2048-0792 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source comics_grid --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Match publisher landing-page and JATS DOI metadata. Preserve the article-level license and exclude publisher-marked accepted manuscripts awaiting publication.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
