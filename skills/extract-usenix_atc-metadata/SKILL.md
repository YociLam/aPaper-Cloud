---
name: extract-usenix_atc-metadata
description: Extract and validate official USENIX Annual Technical Conference metadata for aPaper DailyPaper.
---

# USENIX Annual Technical Conference

Read the catalog maintenance skill at ../manage-apaper-cloud-metadata/SKILL.md and use the publisher source at https://www.usenix.org/conference/atc25.

Enumerate the final technical-session papers in the USENIX publisher program. Read ordered citation_author tags and citation_pdf_url from each official detail page. Use the publisher abstracts and technical-session labels. Keep papers distinct from slides, keynotes and ancillary events.

Keep input responses and sample data outside the checkout. Run the normalizer and packer, verify a deterministic PDF sample, and run cargo run --quiet -- validate-site public. Record omitted publisher items in the acquisition receipt.
