---
name: extract-the_baltic_journal_road_bridge_engineering-metadata
description: Extract and validate official The Baltic Journal of Road and Bridge Engineering metadata for aPaper DailyPaper.
---

# The Baltic Journal of Road and Bridge Engineering

Read the [catalog maintenance skill](../manage-apaper-cloud-metadata/SKILL.md) and use the [publisher source](https://bjrbe-journals.rtu.lv/bjrbe).

Use electronic ISSN 1822-4288 and the native type allowlist in `journal_sources.json`. Run `fetch_journal_collection.py --source the_baltic_journal_road_bridge_engineering --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>`.

Read the DOI-matched OJS page for the publisher article type, direct PDF, and article-level Creative Commons license.

Use the Cloud packer for the normalized journal JSONL. Keep publisher responses and PDFs outside the checkout. Require zero unresolved identities, verify a live PDF sample of at least 5% with a minimum of one, and reproduce the pack SHA-256 from the saved acquisition inputs.
