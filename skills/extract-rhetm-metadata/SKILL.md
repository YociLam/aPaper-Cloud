---
name: extract-rhetm-metadata
description: Extract and validate official Review of the History of Economic Thought and Methodology metadata for aPaper DailyPaper.
---

# Review of the History of Economic Thought and Methodology

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://rhetm.org/).

Use electronic ISSN 3049-9542 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source rhetm --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Match publisher landing-page and JATS DOI metadata. Preserve the article-level license and exclude publisher-marked accepted manuscripts awaiting publication.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
