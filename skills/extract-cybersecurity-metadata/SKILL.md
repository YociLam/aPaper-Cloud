---
name: extract-cybersecurity-metadata
description: Extract and validate official Cybersecurity metadata for aPaper DailyPaper.
---

# Cybersecurity

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://cybersecurity.springeropen.com/).

Use electronic ISSN 2523-3246 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source cybersecurity --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Use the canonical Springer article page for the publisher-native article type and direct PDF. Verify the effective version-of-record license from the Crossref deposit or the article rights notice. Check that anonymous redirects return to the same PDF.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
