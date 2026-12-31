---
name: extract-eacl-metadata
description: Extract and validate official Conference of the European Chapter of the Association for Computational Linguistics metadata for aPaper DailyPaper.
---

# Conference of the European Chapter of the Association for Computational Linguistics

Read the catalog maintenance skill at ../manage-apaper-cloud-metadata/SKILL.md and use the publisher source at https://aclanthology.org/venues/eacl/.

Use the publisher-maintained ACL Anthology XML for eacl. Include its official Findings volume when present. Normalize with ingest-acl, preserving the Anthology volume and paper IDs. Exclude front matter that lacks research metadata.

Keep input responses and sample data outside the checkout. Run the normalizer and packer, verify a deterministic PDF sample, and run cargo run --quiet -- validate-site public. Record omitted publisher items in the acquisition receipt.
