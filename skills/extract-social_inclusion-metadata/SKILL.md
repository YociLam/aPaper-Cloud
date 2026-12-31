---
name: extract-social_inclusion-metadata
description: Extract and validate official Social Inclusion metadata for aPaper DailyPaper.
---

# Social Inclusion

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://www.cogitatiopress.com/socialinclusion).

Use electronic ISSN 2183-2803 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source social_inclusion --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read the DOI-matched publisher article page for its Dublin Core article type, direct PDF URL, and article-level reuse notice.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
