---
name: extract-progress_earth_planetary_science-metadata
description: Extract and validate official Progress in Earth and Planetary Science metadata for aPaper DailyPaper.
---

# Progress in Earth and Planetary Science

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://link.springer.com/).

Use electronic ISSN 2197-4284 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source progress_earth_planetary_science --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Use the canonical Springer article page for the publisher-native article type and direct PDF. Preserve the effective Crossref version-of-record license. Check that anonymous redirects return to the same PDF.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
