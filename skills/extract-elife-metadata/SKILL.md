---
name: extract-elife-metadata
description: Extract and validate official eLife metadata for aPaper DailyPaper.
---

# eLife

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://elifesciences.org/).

Use electronic ISSN 2050-084X and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source elife --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Use Crossref version-of-record JATS and its matching PDF. Verify the JATS DOI and license. Exclude a version DOI when its parent article DOI is enumerated.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
