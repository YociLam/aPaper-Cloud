---
name: extract-sociological_science-metadata
description: Extract and validate official Sociological Science metadata for aPaper DailyPaper.
---

# Sociological Science

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://sociologicalscience.com/).

Use electronic ISSN 2330-6696 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source sociological_science --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read article type and license from Scholastica Dublin Core metadata. Use the publisher citation PDF URL.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
