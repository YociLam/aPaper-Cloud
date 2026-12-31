---
name: extract-nhess-metadata
description: Extract and validate official Natural Hazards and Earth System Sciences metadata for aPaper DailyPaper.
---

# Natural Hazards and Earth System Sciences

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://nhess.copernicus.org/).

Use electronic ISSN 1684-9981 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source nhess --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read the DOI-matched article page for its native publication type and citation PDF route. Check the article-level Crossref license, preserving CC0 where the deposit records it.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
