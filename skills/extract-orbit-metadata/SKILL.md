---
name: extract-orbit-metadata
description: Extract and validate official Orbit A Journal of American Literature metadata for aPaper DailyPaper.
---

# Orbit: A Journal of American Literature

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://orbit.openlibhums.org/).

Use electronic ISSN 2398-6786 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source orbit --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Match publisher landing-page and JATS DOI metadata. Preserve the article-level license and exclude publisher-marked accepted manuscripts awaiting publication.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
