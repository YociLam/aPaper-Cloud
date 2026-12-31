---
name: extract-ijethe-metadata
description: Extract and validate official International Journal of Educational Technology in Higher Education metadata for aPaper DailyPaper.
---

# International Journal of Educational Technology in Higher Education

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://educationaltechnologyjournal.springeropen.com/).

Use electronic ISSN 2365-9440 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source ijethe --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Use the canonical Springer article page for the publisher-native article type and direct PDF. Verify the effective version-of-record license from the Crossref deposit or the article rights notice. Check that anonymous redirects return to the same PDF.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
