---
name: extract-bjoc-metadata
description: Extract and validate official Beilstein Journal of Organic Chemistry metadata for aPaper DailyPaper.
---

# Beilstein Journal of Organic Chemistry

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://www.beilstein-journals.org/bjoc).

Use electronic ISSN 1860-5397 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source bjoc --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read the DOI-matched Beilstein article page for its Dublin Core article type, article-specific license, and citation PDF.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
