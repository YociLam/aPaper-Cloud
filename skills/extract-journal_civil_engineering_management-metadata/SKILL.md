---
name: extract-journal_civil_engineering_management-metadata
description: Extract and validate official Journal of Civil Engineering and Management metadata for aPaper DailyPaper.
---

# Journal of Civil Engineering and Management

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://journals.vilniustech.lt/index.php/JCEM).

Use electronic ISSN 1822-3605 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source journal_civil_engineering_management --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read the DOI-matched OJS page for the publisher article type, direct PDF, and article-level Creative Commons license.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
