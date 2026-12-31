---
name: extract-international_labour_review-metadata
description: Extract and validate official International Labour Review metadata for aPaper DailyPaper.
---

# International Labour Review

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://en.ilr-rit.org/).

Use electronic ISSN 1564-913X and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source international_labour_review --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Match publisher landing-page and JATS DOI metadata. Preserve the article-level license and exclude publisher-marked accepted manuscripts awaiting publication.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
