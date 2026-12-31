---
name: extract-media_and_communication-metadata
description: Extract and validate official Media and Communication metadata for aPaper DailyPaper.
---

# Media and Communication

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://www.cogitatiopress.com/mediaandcommunication).

Use electronic ISSN 2183-2439 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source media_and_communication --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read the DOI-matched publisher article page for its Dublin Core article type, direct PDF URL, and article-level reuse notice.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
