---
name: extract-ms-metadata
description: Extract and validate official Mechanical Sciences metadata for aPaper DailyPaper.
---

# Mechanical Sciences

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://ms.copernicus.org/).

Use electronic ISSN 2191-916X and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source ms --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read the DOI-matched article page for its native publication type and citation PDF route. Check the article-level Crossref license, preserving CC0 where the deposit records it.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
