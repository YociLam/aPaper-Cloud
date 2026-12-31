---
name: extract-plos_genetics-metadata
description: Extract and validate official PLOS Genetics metadata for aPaper DailyPaper.
---

# PLOS Genetics

Read the catalog maintenance skill at ../manage-apaper-cloud-metadata/SKILL.md and use the publisher source at https://journals.plos.org/plosgenetics/s/journal-information.

Use electronic ISSN 1553-7404 and the publisher-native article types in journal_sources.json. Run fetch_journal_collection.py --source plos_genetics --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>. Preserve the DOI, ordered authors, publication dates, publisher abstract and its effective CC BY or CC0 license. Reconcile all discovered identities. An unresolved article or failed PDF sample blocks publication.

Keep input responses and sample data outside the checkout. Run the normalizer and packer, verify a deterministic PDF sample, and run cargo run --quiet -- validate-site public. Record omitted publisher items in the acquisition receipt.
