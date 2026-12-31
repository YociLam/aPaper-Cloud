---
name: extract-smart_chemical_engineering-metadata
description: Extract and validate official Smart Chemical Engineering metadata for aPaper DailyPaper.
---

# Smart Chemical Engineering

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://www.sciltp.com/journals/sce).

Use electronic ISSN 3083-3906 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source smart_chemical_engineering --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read the DOI-matched article page for the publisher article type, article-level license, and direct PDF on the publisher media host.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
