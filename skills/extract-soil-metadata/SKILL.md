---
name: extract-soil-metadata
description: Extract and validate official SOIL metadata for aPaper DailyPaper.
---

# SOIL

Read the catalog maintenance skill at ../manage-apaper-cloud-metadata/SKILL.md and use the publisher source at https://soil.copernicus.org/.

Use electronic ISSN 2199-398X and the publisher-native article types in journal_sources.json. Run fetch_journal_collection.py --source soil --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>. Preserve the DOI, ordered authors, publication dates, publisher abstract and its effective CC BY or CC0 license. Reconcile all discovered identities. An unresolved article or failed PDF sample blocks publication.

Keep input responses and sample data outside the checkout. Run the normalizer and packer, verify a deterministic PDF sample, and run cargo run --quiet -- validate-site public. Record omitted publisher items in the acquisition receipt.
