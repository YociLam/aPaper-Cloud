---
name: extract-alt-metadata
description: Extract and validate official International Conference on Algorithmic Learning Theory metadata for aPaper DailyPaper.
---

# International Conference on Algorithmic Learning Theory

Read the catalog maintenance skill at ../manage-apaper-cloud-metadata/SKILL.md and use the publisher source at https://proceedings.mlr.press/.

Confirm the event name and year in the PMLR volume index. Run fetch_pmlr_volume.py for alt and the matched volume. Reconcile paper IDs with the publisher index, preserving author order, title, abstract and the official PDF URL.

Keep input responses and sample data outside the checkout. Run the normalizer and packer, verify a deterministic PDF sample, and run cargo run --quiet -- validate-site public. Record omitted publisher items in the acquisition receipt.
