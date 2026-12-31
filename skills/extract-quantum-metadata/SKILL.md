---
name: extract-quantum-metadata
description: Extract and validate official Quantum metadata for aPaper DailyPaper.
---

# Quantum

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://quantum-journal.org/).

Use electronic ISSN 2521-327X and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source quantum --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Use the publisher article page for the native paper post type and PDF. Accept only the article-level version-of-record reuse license.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
