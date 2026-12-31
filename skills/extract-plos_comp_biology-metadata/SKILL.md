---
name: extract-plos_comp_biology-metadata
description: Extract and validate official PLOS Computational Biology metadata for aPaper DailyPaper.
---

# PLOS Computational Biology

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://journals.plos.org/ploscompbiol/s/journal-information).

Use electronic ISSN 1553-7358 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source plos_comp_biology --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Reconcile the publisher Solr index with the DOI deposit. Exclude out-of-scope Solr article types before validating research metadata and licenses.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
