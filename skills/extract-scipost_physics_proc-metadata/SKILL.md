---
name: extract-scipost_physics_proc-metadata
description: Extract and validate official SciPost Physics Proceedings metadata for aPaper DailyPaper.
---

# SciPost Physics Proceedings

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://scipost.org/SciPostPhysProc).

Use electronic ISSN 2666-4003 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source scipost_physics_proc --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Reconcile the publisher Publications API with Crossref DOI deposits. Use the API article date, abstract, license and publication path. Exclude issue containers and linked publication updates.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
