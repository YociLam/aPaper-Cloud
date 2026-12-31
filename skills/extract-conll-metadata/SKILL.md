---
name: extract-conll-metadata
description: Extract and validate official Conference on Computational Natural Language Learning metadata for aPaper DailyPaper.
---

# Conference on Computational Natural Language Learning

Read the catalog maintenance skill at ../manage-apaper-cloud-metadata/SKILL.md and use the publisher source at https://aclanthology.org/venues/conll/.

Use the publisher-maintained ACL Anthology XML for conll. Include its official Findings volume when present. Normalize with ingest-acl, preserving the Anthology volume and paper IDs. Exclude front matter that lacks research metadata.

Keep input responses and sample data outside the checkout. Run the normalizer and packer, verify a deterministic PDF sample, and run cargo run --quiet -- validate-site public. Record omitted publisher items in the acquisition receipt.
