---
name: extract-nineteen-metadata
description: Extract and validate official 19 Interdisciplinary Studies in the Long Nineteenth Century metadata for aPaper DailyPaper.
---

# 19: Interdisciplinary Studies in the Long Nineteenth Century

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://19.bbk.ac.uk/).

Use electronic ISSN 1755-1560 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source nineteen --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Match publisher landing-page and JATS DOI metadata. Preserve the article-level license and exclude publisher-marked accepted manuscripts awaiting publication.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
