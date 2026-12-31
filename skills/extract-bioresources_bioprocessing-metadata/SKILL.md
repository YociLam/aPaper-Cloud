---
name: extract-bioresources_bioprocessing-metadata
description: Extract and validate official Bioresources and Bioprocessing metadata for aPaper DailyPaper.
---

# Bioresources and Bioprocessing

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://link.springer.com/).

Use electronic ISSN 2197-4365 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source bioresources_bioprocessing --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Use the canonical Springer article page for the publisher-native article type and direct PDF. Preserve the effective Crossref version-of-record license. Check that anonymous redirects return to the same PDF.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
