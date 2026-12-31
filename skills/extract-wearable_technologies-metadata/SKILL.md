---
name: extract-wearable_technologies-metadata
description: Extract and validate official Wearable Technologies metadata for aPaper DailyPaper.
---

# Wearable Technologies

Read the catalog maintenance skill at ../manage-apaper-cloud-metadata/SKILL.md and use the publisher source at https://www.cambridge.org/core/journals/wearable-technologies/information/about-this-journal.

Use electronic ISSN 2631-7176 and the publisher-native article types in journal_sources.json. Run fetch_journal_collection.py --source wearable_technologies --year <year> --cutoff <UTC-cutoff> --output <scratch-dir>. Preserve the DOI, ordered authors, publication dates, publisher abstract and its effective CC BY or CC0 license. Reconcile all discovered identities. An unresolved article or failed PDF sample blocks publication.

Keep input responses and sample data outside the checkout. Run the normalizer and packer, verify a deterministic PDF sample, and run cargo run --quiet -- validate-site public. Record omitted publisher items in the acquisition receipt.
