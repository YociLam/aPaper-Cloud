<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/aPaper-hero.dark.png">
    <img src="./assets/aPaper-hero.light.png" alt="aPaper Cloud" width="980">
  </picture>
</p>

<h1 align="center">aPaper Cloud</h1>

<h3 align="center">Public updates and research resources for aPaper</h3>

<p align="center">A shared home for verified App update metadata, research catalogs, and model configuration.</p>

<p align="center">
  <a href="https://github.com/YociLam/aPaper/releases"><img src="https://img.shields.io/badge/aPaper-0.2.5-2f6f62" alt="aPaper 0.2.5"></a>
  <a href="https://cloud.apaper.ai/v1/conferences/version.json"><img src="https://img.shields.io/badge/Literature-0.20-2f6f62" alt="Literature catalog 0.20"></a>
  <a href="https://cloud.apaper.ai/v1/config/dogzee-group-policy.v1.json"><img src="https://img.shields.io/badge/Dogzee%20models-9-2f6f62" alt="Dogzee model policy revision 9"></a>
</p>

<p align="center"><a href="https://cloud.apaper.ai">cloud.apaper.ai</a> · <a href="mailto:contact@apaper.ai">Contact</a></p>

<p align="center">English · <a href="./README.zh-CN.md">简体中文</a></p>

## Resources

| Resource | Public path | Purpose |
| --- | --- | --- |
| macOS App updates | [Available updates](https://cloud.apaper.ai/v1/app/macos/arm64/stable/appcast.xml) | Offers an App update only after its archive has been published and verified. |
| Literature catalog | [Version](https://cloud.apaper.ai/v1/conferences/version.json) · [Manifest](https://cloud.apaper.ai/v1/conferences/manifest.json) | Lists available conference and journal metadata packs with checksums. |
| Dogzee model groups · revision 9 | [Policy JSON](https://cloud.apaper.ai/v1/config/dogzee-group-policy.v1.json) | Public group names, model reasoning options, and agent defaults. |

The Dogzee policy sets **GPT-6.2 Sol at Medium** in the GPT (Pro) group as the default for Paper Mentor, Research Assistant, and Knowledge Steward when they need a Dogzee model. GPT-6.2 Sol, GPT-6.2 Astra, and GPT-6.3 Astra offer `low`, `medium`, `high`, `xhigh`, and `max`. Manage your own selections in the App under **Settings → Models**.

Current stable: [0.2.5 (build 1016)](https://github.com/YociLam/aPaper/releases/tag/v0.2.5-b1016) · 2027-01-01T02:08:49Z · Ad-hoc / unnotarized / sparkle-eddsa + v2-ed25519.

App installers are published in [aPaper Releases](https://github.com/YociLam/aPaper/releases). Verified update archives, when available, are published in this repository's [Releases](https://github.com/YociLam/aPaper-Cloud/releases). The translator and its runtime environment are bundled inside each App archive and update with the App; they are not separate Cloud downloads.

## Literature packs

Catalog version: **0.20** · Updated (UTC): **2026-12-31T12:00:00Z**

106 sources: 37 conferences and 69 journals, with 156 packs across 163 annual entries. Tables follow the Manifest’s OECD disciplines; interdisciplinary sources appear in each applicable category.

<details>
<summary><strong>Browse all sources and annual literature packs</strong></summary>

### Computer and information sciences

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Conference | NeurIPS | — | [3,540](https://cloud.apaper.ai/v1/conferences/packs/neurips/2023.jsonl.zst) | [4,493](https://cloud.apaper.ai/v1/conferences/packs/neurips/2024.jsonl.zst) | [5,823](https://cloud.apaper.ai/v1/conferences/packs/neurips/2025.jsonl.zst) | announced |
| Conference | ICML | — | [1,828](https://cloud.apaper.ai/v1/conferences/packs/icml/2023.jsonl.zst) | [2,610](https://cloud.apaper.ai/v1/conferences/packs/icml/2024.jsonl.zst) | [3,330](https://cloud.apaper.ai/v1/conferences/packs/icml/2025.jsonl.zst) | [6,552](https://cloud.apaper.ai/v1/conferences/packs/icml/2026.jsonl.zst) |
| Conference | ICLR | — | [435](https://cloud.apaper.ai/v1/conferences/packs/iclr/2023.jsonl.zst) (partial) | [2,261](https://cloud.apaper.ai/v1/conferences/packs/iclr/2024.jsonl.zst) (partial) | [3,708](https://cloud.apaper.ai/v1/conferences/packs/iclr/2025.jsonl.zst) (partial) | [5,359](https://cloud.apaper.ai/v1/conferences/packs/iclr/2026.jsonl.zst) (partial) |
| Conference | CVPR | — | [2,352](https://cloud.apaper.ai/v1/conferences/packs/cvpr/2023.jsonl.zst) | [2,710](https://cloud.apaper.ai/v1/conferences/packs/cvpr/2024.jsonl.zst) | [2,871](https://cloud.apaper.ai/v1/conferences/packs/cvpr/2025.jsonl.zst) | [4,068](https://cloud.apaper.ai/v1/conferences/packs/cvpr/2026.jsonl.zst) |
| Conference | ACL | — | [2,150](https://cloud.apaper.ai/v1/conferences/packs/acl/2023.jsonl.zst) | [1,982](https://cloud.apaper.ai/v1/conferences/packs/acl/2024.jsonl.zst) | [3,353](https://cloud.apaper.ai/v1/conferences/packs/acl/2025.jsonl.zst) | [4,806](https://cloud.apaper.ai/v1/conferences/packs/acl/2026.jsonl.zst) (partial) |
| Conference | AAAI | — | [1,578](https://cloud.apaper.ai/v1/conferences/packs/aaai/2023.jsonl.zst) | [2,331](https://cloud.apaper.ai/v1/conferences/packs/aaai/2024.jsonl.zst) | [3,028](https://cloud.apaper.ai/v1/conferences/packs/aaai/2025.jsonl.zst) | [4,149](https://cloud.apaper.ai/v1/conferences/packs/aaai/2026.jsonl.zst) |
| Conference | IJCAI | — | [850](https://cloud.apaper.ai/v1/conferences/packs/ijcai/2023.jsonl.zst) | [1,047](https://cloud.apaper.ai/v1/conferences/packs/ijcai/2024.jsonl.zst) | [1,279](https://cloud.apaper.ai/v1/conferences/packs/ijcai/2025.jsonl.zst) | [972](https://cloud.apaper.ai/v1/conferences/packs/ijcai/2026.jsonl.zst) |
| Conference | EMNLP | — | [2,241](https://cloud.apaper.ai/v1/conferences/packs/emnlp/2023.jsonl.zst) | [2,388](https://cloud.apaper.ai/v1/conferences/packs/emnlp/2024.jsonl.zst) | [3,488](https://cloud.apaper.ai/v1/conferences/packs/emnlp/2025.jsonl.zst) | [5,540](https://cloud.apaper.ai/v1/conferences/packs/emnlp/2026.jsonl.zst) |
| Conference | ICCV | — | [2,156](https://cloud.apaper.ai/v1/conferences/packs/iccv/2023.jsonl.zst) | — | [2,701](https://cloud.apaper.ai/v1/conferences/packs/iccv/2025.jsonl.zst) | — |
| Conference | ECCV | [1,645](https://cloud.apaper.ai/v1/conferences/packs/eccv/2022.jsonl.zst) | — | [2,387](https://cloud.apaper.ai/v1/conferences/packs/eccv/2024.jsonl.zst) | — | announced |
| Conference | AISTATS | — | — | [547](https://cloud.apaper.ai/v1/conferences/packs/aistats/2024.jsonl.zst) | [583](https://cloud.apaper.ai/v1/conferences/packs/aistats/2025.jsonl.zst) | [588](https://cloud.apaper.ai/v1/conferences/packs/aistats/2026.jsonl.zst) |
| Conference | COLT | — | — | — | [181](https://cloud.apaper.ai/v1/conferences/packs/colt/2025.jsonl.zst) | [196](https://cloud.apaper.ai/v1/conferences/packs/colt/2026.jsonl.zst) |
| Conference | AAMAS | — | — | — | [479](https://cloud.apaper.ai/v1/conferences/packs/aamas/2025.jsonl.zst) | [640](https://cloud.apaper.ai/v1/conferences/packs/aamas/2026.jsonl.zst) (partial) |
| Conference | CoRL | — | — | [264](https://cloud.apaper.ai/v1/conferences/packs/corl/2024.jsonl.zst) (partial) | [263](https://cloud.apaper.ai/v1/conferences/packs/corl/2025.jsonl.zst) | announced |
| Conference | RSS | — | — | [134](https://cloud.apaper.ai/v1/conferences/packs/rss/2024.jsonl.zst) | [163](https://cloud.apaper.ai/v1/conferences/packs/rss/2025.jsonl.zst) | [210](https://cloud.apaper.ai/v1/conferences/packs/rss/2026.jsonl.zst) |
| Conference | OSDI | — | [55](https://cloud.apaper.ai/v1/conferences/packs/osdi/2023.jsonl.zst) | [53](https://cloud.apaper.ai/v1/conferences/packs/osdi/2024.jsonl.zst) | [53](https://cloud.apaper.ai/v1/conferences/packs/osdi/2025.jsonl.zst) | [136](https://cloud.apaper.ai/v1/conferences/packs/osdi/2026.jsonl.zst) |
| Conference | SOSP | — | [9](https://cloud.apaper.ai/v1/conferences/packs/sosp/2023.jsonl.zst) (partial) | [43](https://cloud.apaper.ai/v1/conferences/packs/sosp/2024.jsonl.zst) (partial) | [65](https://cloud.apaper.ai/v1/conferences/packs/sosp/2025.jsonl.zst) (partial) | cataloged |
| Conference | IEEE S&P | — | cataloged | [261](https://cloud.apaper.ai/v1/conferences/packs/ieee_sp/2024.jsonl.zst) | [65](https://cloud.apaper.ai/v1/conferences/packs/ieee_sp/2025.jsonl.zst) | 254 (partial; no pack) |
| Conference | NDSS | — | [94](https://cloud.apaper.ai/v1/conferences/packs/ndss/2023.jsonl.zst) | [140](https://cloud.apaper.ai/v1/conferences/packs/ndss/2024.jsonl.zst) | [211](https://cloud.apaper.ai/v1/conferences/packs/ndss/2025.jsonl.zst) | [265](https://cloud.apaper.ai/v1/conferences/packs/ndss/2026.jsonl.zst) |
| Conference | ACCV | [277](https://cloud.apaper.ai/v1/conferences/packs/accv/2022.jsonl.zst) | — | [269](https://cloud.apaper.ai/v1/conferences/packs/accv/2024.jsonl.zst) | — | cataloged |
| Conference | MIDL | — | — | — | — | [221](https://cloud.apaper.ai/v1/conferences/packs/midl/2026.jsonl.zst) |
| Conference | MLHC | — | — | — | — | [74](https://cloud.apaper.ai/v1/conferences/packs/mlhc/2026.jsonl.zst) |
| Conference | CHIL | — | — | — | — | [40](https://cloud.apaper.ai/v1/conferences/packs/chil/2026.jsonl.zst) |
| Conference | MLCB | — | — | — | [23](https://cloud.apaper.ai/v1/conferences/packs/mlcb/2025.jsonl.zst) | — |
| Conference | L4DC | — | — | — | — | [106](https://cloud.apaper.ai/v1/conferences/packs/l4dc/2026.jsonl.zst) |
| Conference | AACL | — | — | — | — | [644](https://cloud.apaper.ai/v1/conferences/packs/aacl/2026.jsonl.zst) |
| Conference | ACML | — | — | — | [79](https://cloud.apaper.ai/v1/conferences/packs/acml/2025.jsonl.zst) | — |
| Conference | ALT | — | — | — | [51](https://cloud.apaper.ai/v1/conferences/packs/alt/2025.jsonl.zst) | [69](https://cloud.apaper.ai/v1/conferences/packs/alt/2026.jsonl.zst) |
| Conference | CLeaR | — | — | — | [58](https://cloud.apaper.ai/v1/conferences/packs/clear/2025.jsonl.zst) | [53](https://cloud.apaper.ai/v1/conferences/packs/clear/2026.jsonl.zst) |
| Conference | CoNLL | — | — | — | [40](https://cloud.apaper.ai/v1/conferences/packs/conll/2025.jsonl.zst) | [46](https://cloud.apaper.ai/v1/conferences/packs/conll/2026.jsonl.zst) (partial) |
| Conference | EACL | — | — | [435](https://cloud.apaper.ai/v1/conferences/packs/eacl/2024.jsonl.zst) (partial) | — | [979](https://cloud.apaper.ai/v1/conferences/packs/eacl/2026.jsonl.zst) (partial) |
| Conference | FAST | — | — | — | [36](https://cloud.apaper.ai/v1/conferences/packs/fast/2025.jsonl.zst) | [44](https://cloud.apaper.ai/v1/conferences/packs/fast/2026.jsonl.zst) |
| Conference | NAACL | — | — | — | [1,337](https://cloud.apaper.ai/v1/conferences/packs/naacl/2025.jsonl.zst) (partial) | — |
| Conference | NSDI | — | — | — | [82](https://cloud.apaper.ai/v1/conferences/packs/nsdi/2025.jsonl.zst) (partial) | [150](https://cloud.apaper.ai/v1/conferences/packs/nsdi/2026.jsonl.zst) |
| Conference | UAI | — | — | — | [229](https://cloud.apaper.ai/v1/conferences/packs/uai/2025.jsonl.zst) | [329](https://cloud.apaper.ai/v1/conferences/packs/uai/2026.jsonl.zst) (partial) |
| Conference | USENIX ATC | — | — | — | [100](https://cloud.apaper.ai/v1/conferences/packs/usenix_atc/2025.jsonl.zst) | — |
| Conference | USENIX Security | — | — | — | [435](https://cloud.apaper.ai/v1/conferences/packs/usenix_security/2025.jsonl.zst) (partial) | [356](https://cloud.apaper.ai/v1/conferences/packs/usenix_security/2026.jsonl.zst) (partial) |
| Journal | PLOS Complex Systems | — | — | — | — | [45](https://cloud.apaper.ai/v1/conferences/packs/plos_complex_systems/2026.jsonl.zst) |
| Journal | PLOS Digital Health | — | — | — | — | [494](https://cloud.apaper.ai/v1/conferences/packs/plos_digital_health/2026.jsonl.zst) |
| Journal | Geoscientific Model Development | — | — | — | — | [491](https://cloud.apaper.ai/v1/conferences/packs/gmd/2026.jsonl.zst) |
| Journal | PLOS Computational Biology | — | — | — | — | [882](https://cloud.apaper.ai/v1/conferences/packs/plos_comp_biology/2026.jsonl.zst) |
| Journal | Cybersecurity | — | — | — | — | [249](https://cloud.apaper.ai/v1/conferences/packs/cybersecurity/2026.jsonl.zst) |

### Mathematics

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Conference | AISTATS | — | — | [547](https://cloud.apaper.ai/v1/conferences/packs/aistats/2024.jsonl.zst) | [583](https://cloud.apaper.ai/v1/conferences/packs/aistats/2025.jsonl.zst) | [588](https://cloud.apaper.ai/v1/conferences/packs/aistats/2026.jsonl.zst) |
| Conference | COLT | — | — | — | [181](https://cloud.apaper.ai/v1/conferences/packs/colt/2025.jsonl.zst) | [196](https://cloud.apaper.ai/v1/conferences/packs/colt/2026.jsonl.zst) |
| Conference | ALT | — | — | — | [51](https://cloud.apaper.ai/v1/conferences/packs/alt/2025.jsonl.zst) | [69](https://cloud.apaper.ai/v1/conferences/packs/alt/2026.jsonl.zst) |
| Conference | CLeaR | — | — | — | [58](https://cloud.apaper.ai/v1/conferences/packs/clear/2025.jsonl.zst) | [53](https://cloud.apaper.ai/v1/conferences/packs/clear/2026.jsonl.zst) |
| Conference | UAI | — | — | — | [229](https://cloud.apaper.ai/v1/conferences/packs/uai/2025.jsonl.zst) | [329](https://cloud.apaper.ai/v1/conferences/packs/uai/2026.jsonl.zst) (partial) |

### Biological sciences

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Conference | MLCB | — | — | — | [23](https://cloud.apaper.ai/v1/conferences/packs/mlcb/2025.jsonl.zst) | — |
| Journal | PLOS Biol | — | — | — | — | [457](https://cloud.apaper.ai/v1/conferences/packs/plos_biology/2026.jsonl.zst) |
| Journal | PLOS Genetics | — | — | — | — | [299](https://cloud.apaper.ai/v1/conferences/packs/plos_genetics/2026.jsonl.zst) |
| Journal | Biogeosciences | — | — | — | — | [439](https://cloud.apaper.ai/v1/conferences/packs/bg/2026.jsonl.zst) |
| Journal | eLife | — | — | — | — | [987](https://cloud.apaper.ai/v1/conferences/packs/elife/2026.jsonl.zst) |
| Journal | PLOS Computational Biology | — | — | — | — | [882](https://cloud.apaper.ai/v1/conferences/packs/plos_comp_biology/2026.jsonl.zst) |
| Journal | PLOS Pathogens | — | — | — | — | [736](https://cloud.apaper.ai/v1/conferences/packs/plos_pathogens/2026.jsonl.zst) |
| Journal | Web Ecology | — | — | — | — | [17](https://cloud.apaper.ai/v1/conferences/packs/we/2026.jsonl.zst) |

### Electrical engineering, electronic engineering, information engineering

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Conference | CoRL | — | — | [264](https://cloud.apaper.ai/v1/conferences/packs/corl/2024.jsonl.zst) (partial) | [263](https://cloud.apaper.ai/v1/conferences/packs/corl/2025.jsonl.zst) | announced |
| Conference | RSS | — | — | [134](https://cloud.apaper.ai/v1/conferences/packs/rss/2024.jsonl.zst) | [163](https://cloud.apaper.ai/v1/conferences/packs/rss/2025.jsonl.zst) | [210](https://cloud.apaper.ai/v1/conferences/packs/rss/2026.jsonl.zst) |
| Conference | L4DC | — | — | — | — | [106](https://cloud.apaper.ai/v1/conferences/packs/l4dc/2026.jsonl.zst) |
| Conference | FAST | — | — | — | [36](https://cloud.apaper.ai/v1/conferences/packs/fast/2025.jsonl.zst) | [44](https://cloud.apaper.ai/v1/conferences/packs/fast/2026.jsonl.zst) |
| Conference | NSDI | — | — | — | [82](https://cloud.apaper.ai/v1/conferences/packs/nsdi/2025.jsonl.zst) (partial) | [150](https://cloud.apaper.ai/v1/conferences/packs/nsdi/2026.jsonl.zst) |
| Conference | USENIX ATC | — | — | — | [100](https://cloud.apaper.ai/v1/conferences/packs/usenix_atc/2025.jsonl.zst) | — |
| Journal | Wearable Technologies | — | — | — | — | [18](https://cloud.apaper.ai/v1/conferences/packs/wearable_technologies/2026.jsonl.zst) |
| Journal | Atmospheric Measurement Techniques | — | — | — | — | [417](https://cloud.apaper.ai/v1/conferences/packs/amt/2026.jsonl.zst) |
| Journal | Journal of Sensors and Sensor Systems | — | — | — | — | [22](https://cloud.apaper.ai/v1/conferences/packs/jsss/2026.jsonl.zst) |

### Medical engineering

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Conference | MIDL | — | — | — | — | [221](https://cloud.apaper.ai/v1/conferences/packs/midl/2026.jsonl.zst) |
| Journal | Wearable Technologies | — | — | — | — | [18](https://cloud.apaper.ai/v1/conferences/packs/wearable_technologies/2026.jsonl.zst) |

### Health sciences

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Conference | MLHC | — | — | — | — | [74](https://cloud.apaper.ai/v1/conferences/packs/mlhc/2026.jsonl.zst) |
| Conference | CHIL | — | — | — | — | [40](https://cloud.apaper.ai/v1/conferences/packs/chil/2026.jsonl.zst) |
| Journal | PLOS Med | — | — | — | — | [223](https://cloud.apaper.ai/v1/conferences/packs/plos_medicine/2026.jsonl.zst) |
| Journal | PLOS GPH | — | — | — | — | [1,014](https://cloud.apaper.ai/v1/conferences/packs/plos_global_public_health/2026.jsonl.zst) |
| Journal | PLOS Neglected Tropical Diseases | — | — | — | — | [884](https://cloud.apaper.ai/v1/conferences/packs/plos_ntds/2026.jsonl.zst) |
| Journal | PLOS Digital Health | — | — | — | — | [494](https://cloud.apaper.ai/v1/conferences/packs/plos_digital_health/2026.jsonl.zst) |
| Journal | PLOS Pathogens | — | — | — | — | [736](https://cloud.apaper.ai/v1/conferences/packs/plos_pathogens/2026.jsonl.zst) |
| Journal | PLOS Mental Health | — | — | — | — | [219](https://cloud.apaper.ai/v1/conferences/packs/plos_mental_health/2026.jsonl.zst) |

### Earth and related environmental sciences

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | PLOS Clim | — | — | — | — | [161](https://cloud.apaper.ai/v1/conferences/packs/plos_climate/2026.jsonl.zst) |
| Journal | PLOS Water | — | — | — | — | [107](https://cloud.apaper.ai/v1/conferences/packs/plos_water/2026.jsonl.zst) |
| Journal | PLOS Sustainability and Transformation | — | — | — | — | [46](https://cloud.apaper.ai/v1/conferences/packs/plos_sustainability/2026.jsonl.zst) |
| Journal | Earth System Dynamics | — | — | — | — | [94](https://cloud.apaper.ai/v1/conferences/packs/esd/2026.jsonl.zst) |
| Journal | Nonlinear Processes in Geophysics | — | — | — | — | [33](https://cloud.apaper.ai/v1/conferences/packs/npg/2026.jsonl.zst) |
| Journal | SOIL | — | — | — | — | [76](https://cloud.apaper.ai/v1/conferences/packs/soil/2026.jsonl.zst) |
| Journal | Hydrology and Earth System Sciences | — | — | — | — | [357](https://cloud.apaper.ai/v1/conferences/packs/hess/2026.jsonl.zst) |
| Journal | Ocean Science | — | — | — | — | [184](https://cloud.apaper.ai/v1/conferences/packs/ocean_science/2026.jsonl.zst) |
| Journal | Atmospheric Chemistry and Physics | — | — | — | — | [870](https://cloud.apaper.ai/v1/conferences/packs/acp/2026.jsonl.zst) |
| Journal | Biogeosciences | — | — | — | — | [439](https://cloud.apaper.ai/v1/conferences/packs/bg/2026.jsonl.zst) |
| Journal | Geoscientific Model Development | — | — | — | — | [491](https://cloud.apaper.ai/v1/conferences/packs/gmd/2026.jsonl.zst) |
| Journal | The Cryosphere | — | — | — | — | [356](https://cloud.apaper.ai/v1/conferences/packs/cryosphere/2026.jsonl.zst) |
| Journal | Weather and Climate Dynamics | — | — | — | — | [123](https://cloud.apaper.ai/v1/conferences/packs/wcd/2026.jsonl.zst) |
| Journal | Atmospheric Measurement Techniques | — | — | — | — | [417](https://cloud.apaper.ai/v1/conferences/packs/amt/2026.jsonl.zst) |
| Journal | Solid Earth | — | — | — | — | [65](https://cloud.apaper.ai/v1/conferences/packs/se/2026.jsonl.zst) |
| Journal | Natural Hazards and Earth System Sciences | — | — | — | — | [309](https://cloud.apaper.ai/v1/conferences/packs/nhess/2026.jsonl.zst) |
| Journal | Progress in Earth and Planetary Science | — | — | — | — | [81](https://cloud.apaper.ai/v1/conferences/packs/progress_earth_planetary_science/2026.jsonl.zst) |
| Journal | Geoscience Communication | — | — | — | — | [34](https://cloud.apaper.ai/v1/conferences/packs/gc/2026.jsonl.zst) |
| Journal | Climate of the Past | — | — | — | — | [106](https://cloud.apaper.ai/v1/conferences/packs/cp/2026.jsonl.zst) |
| Journal | Annales Geophysicae | — | — | — | — | [83](https://cloud.apaper.ai/v1/conferences/packs/angeo/2026.jsonl.zst) |

### Clinical medicine

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | PLOS Med | — | — | — | — | [223](https://cloud.apaper.ai/v1/conferences/packs/plos_medicine/2026.jsonl.zst) |
| Journal | PLOS Neglected Tropical Diseases | — | — | — | — | [884](https://cloud.apaper.ai/v1/conferences/packs/plos_ntds/2026.jsonl.zst) |

### Law

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | GLJ | — | — | — | — | [66](https://cloud.apaper.ai/v1/conferences/packs/glj/2026.jsonl.zst) |
| Journal | JLB | — | — | — | — | [10](https://cloud.apaper.ai/v1/conferences/packs/jlb/2026.jsonl.zst) (partial) |

### Environmental engineering

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | PLOS Water | — | — | — | — | [107](https://cloud.apaper.ai/v1/conferences/packs/plos_water/2026.jsonl.zst) |
| Journal | PLOS Sustainability and Transformation | — | — | — | — | [46](https://cloud.apaper.ai/v1/conferences/packs/plos_sustainability/2026.jsonl.zst) |
| Journal | Wind Energy Science | — | — | — | — | [198](https://cloud.apaper.ai/v1/conferences/packs/wind_energy_science/2026.jsonl.zst) |
| Journal | Hydrology and Earth System Sciences | — | — | — | — | [357](https://cloud.apaper.ai/v1/conferences/packs/hess/2026.jsonl.zst) |
| Journal | Natural Hazards and Earth System Sciences | — | — | — | — | [309](https://cloud.apaper.ai/v1/conferences/packs/nhess/2026.jsonl.zst) |

### Languages and literature

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Conference | AACL | — | — | — | — | [644](https://cloud.apaper.ai/v1/conferences/packs/aacl/2026.jsonl.zst) |
| Conference | CoNLL | — | — | — | [40](https://cloud.apaper.ai/v1/conferences/packs/conll/2025.jsonl.zst) | [46](https://cloud.apaper.ai/v1/conferences/packs/conll/2026.jsonl.zst) (partial) |
| Conference | EACL | — | — | [435](https://cloud.apaper.ai/v1/conferences/packs/eacl/2024.jsonl.zst) (partial) | — | [979](https://cloud.apaper.ai/v1/conferences/packs/eacl/2026.jsonl.zst) (partial) |
| Conference | NAACL | — | — | — | [1,337](https://cloud.apaper.ai/v1/conferences/packs/naacl/2025.jsonl.zst) (partial) | — |
| Journal | Open Library of Humanities | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/open_lib_humanities/2026.jsonl.zst) |
| Journal | Glossa: a journal of general linguistics | — | — | — | — | [87](https://cloud.apaper.ai/v1/conferences/packs/glossa/2026.jsonl.zst) |
| Journal | 19: Interdisciplinary Studies in the Long Nineteenth Century | — | — | — | — | [13](https://cloud.apaper.ai/v1/conferences/packs/nineteen/2026.jsonl.zst) |
| Journal | Orbit: A Journal of American Literature | — | — | — | — | [18](https://cloud.apaper.ai/v1/conferences/packs/orbit/2026.jsonl.zst) |
| Journal | C21 Literature: Journal of 21st-Century Writings | — | — | — | — | [22](https://cloud.apaper.ai/v1/conferences/packs/c21_literature/2026.jsonl.zst) |
| Journal | The Comics Grid: Journal of Comics Scholarship | — | — | — | — | [13](https://cloud.apaper.ai/v1/conferences/packs/comics_grid/2026.jsonl.zst) |

### Physical sciences

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | PLOS Complex Systems | — | — | — | — | [45](https://cloud.apaper.ai/v1/conferences/packs/plos_complex_systems/2026.jsonl.zst) |
| Journal | Nonlinear Processes in Geophysics | — | — | — | — | [33](https://cloud.apaper.ai/v1/conferences/packs/npg/2026.jsonl.zst) |
| Journal | Wind Energy Science | — | — | — | — | [198](https://cloud.apaper.ai/v1/conferences/packs/wind_energy_science/2026.jsonl.zst) |
| Journal | Quantum | — | — | — | — | [358](https://cloud.apaper.ai/v1/conferences/packs/quantum/2026.jsonl.zst) |
| Journal | SciPost Physics Proceedings | — | — | — | — | [29](https://cloud.apaper.ai/v1/conferences/packs/scipost_physics_proc/2026.jsonl.zst) |

### Mechanical engineering

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Wind Energy Science | — | — | — | — | [198](https://cloud.apaper.ai/v1/conferences/packs/wind_energy_science/2026.jsonl.zst) |
| Journal | Mechanical Sciences | — | — | — | — | [77](https://cloud.apaper.ai/v1/conferences/packs/ms/2026.jsonl.zst) |
| Journal | Journal of Sensors and Sensor Systems | — | — | — | — | [22](https://cloud.apaper.ai/v1/conferences/packs/jsss/2026.jsonl.zst) |
| Journal | Fluids | — | — | — | — | [318](https://cloud.apaper.ai/v1/conferences/packs/fluids/2026.jsonl.zst) |

### Agriculture, forestry, and fisheries

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | SOIL | — | — | — | — | [76](https://cloud.apaper.ai/v1/conferences/packs/soil/2026.jsonl.zst) |

### History and archaeology

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Open Library of Humanities | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/open_lib_humanities/2026.jsonl.zst) |
| Journal | Review of the History of Economic Thought and Methodology | — | — | — | — | [16](https://cloud.apaper.ai/v1/conferences/packs/rhetm/2026.jsonl.zst) |
| Journal | 19: Interdisciplinary Studies in the Long Nineteenth Century | — | — | — | — | [13](https://cloud.apaper.ai/v1/conferences/packs/nineteen/2026.jsonl.zst) |

### Philosophy, ethics and religion

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Open Library of Humanities | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/open_lib_humanities/2026.jsonl.zst) |

### Arts (arts, history of arts, performing arts, music)

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Open Library of Humanities | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/open_lib_humanities/2026.jsonl.zst) |
| Journal | The Comics Grid: Journal of Comics Scholarship | — | — | — | — | [13](https://cloud.apaper.ai/v1/conferences/packs/comics_grid/2026.jsonl.zst) |

### Chemical sciences

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Atmospheric Chemistry and Physics | — | — | — | — | [870](https://cloud.apaper.ai/v1/conferences/packs/acp/2026.jsonl.zst) |
| Journal | Beilstein Journal of Organic Chemistry | — | — | — | — | [155](https://cloud.apaper.ai/v1/conferences/packs/bjoc/2026.jsonl.zst) |

### Materials engineering

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Nano-Micro Letters | — | — | — | — | [420](https://cloud.apaper.ai/v1/conferences/packs/nano_micro_letters/2026.jsonl.zst) |

### Environmental biotechnology

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Bioresources and Bioprocessing | — | — | — | — | [185](https://cloud.apaper.ai/v1/conferences/packs/bioresources_bioprocessing/2026.jsonl.zst) |

### Industrial biotechnology

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Bioresources and Bioprocessing | — | — | — | — | [185](https://cloud.apaper.ai/v1/conferences/packs/bioresources_bioprocessing/2026.jsonl.zst) |

### Nanotechnology

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Nano-Micro Letters | — | — | — | — | [420](https://cloud.apaper.ai/v1/conferences/packs/nano_micro_letters/2026.jsonl.zst) |
| Journal | Beilstein Journal of Nanotechnology | — | — | — | — | [118](https://cloud.apaper.ai/v1/conferences/packs/bjnano/2026.jsonl.zst) |

### Basic medicine

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | eLife | — | — | — | — | [987](https://cloud.apaper.ai/v1/conferences/packs/elife/2026.jsonl.zst) |

### Psychology and cognitive sciences

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | PLOS Mental Health | — | — | — | — | [219](https://cloud.apaper.ai/v1/conferences/packs/plos_mental_health/2026.jsonl.zst) |

### Economics and business

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | International Labour Review | — | — | — | — | [27](https://cloud.apaper.ai/v1/conferences/packs/international_labour_review/2026.jsonl.zst) |
| Journal | Review of the History of Economic Thought and Methodology | — | — | — | — | [16](https://cloud.apaper.ai/v1/conferences/packs/rhetm/2026.jsonl.zst) |
| Journal | Future Business Journal | — | — | — | — | [346](https://cloud.apaper.ai/v1/conferences/packs/future_business_journal/2026.jsonl.zst) |

### Sociology

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | International Labour Review | — | — | — | — | [27](https://cloud.apaper.ai/v1/conferences/packs/international_labour_review/2026.jsonl.zst) |
| Journal | Sociological Science | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/sociological_science/2026.jsonl.zst) |
| Journal | Social Inclusion | — | — | — | — | [151](https://cloud.apaper.ai/v1/conferences/packs/social_inclusion/2026.jsonl.zst) |

### Civil engineering

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Journal of Civil Engineering and Management | — | — | — | — | [62](https://cloud.apaper.ai/v1/conferences/packs/journal_civil_engineering_management/2026.jsonl.zst) |
| Journal | The Baltic Journal of Road and Bridge Engineering | — | — | — | — | [17](https://cloud.apaper.ai/v1/conferences/packs/the_baltic_journal_road_bridge_engineering/2026.jsonl.zst) |

### Chemical engineering

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | ChemEngineering | — | — | — | — | [157](https://cloud.apaper.ai/v1/conferences/packs/chemengineering/2026.jsonl.zst) |
| Journal | Smart Chemical Engineering | — | — | — | — | [14](https://cloud.apaper.ai/v1/conferences/packs/smart_chemical_engineering/2026.jsonl.zst) |

### Animal and dairy science

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Archives Animal Breeding | — | — | — | — | [68](https://cloud.apaper.ai/v1/conferences/packs/aab/2026.jsonl.zst) |
| Journal | Journal of Animal Science and Biotechnology | — | — | — | — | [207](https://cloud.apaper.ai/v1/conferences/packs/jasb/2026.jsonl.zst) |

### Veterinary science

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Acta Veterinaria Scandinavica | — | — | — | — | [57](https://cloud.apaper.ai/v1/conferences/packs/acta_veterinaria_scandinavica/2026.jsonl.zst) |
| Journal | Veterinary Research | — | — | — | — | [211](https://cloud.apaper.ai/v1/conferences/packs/veterinary_research/2026.jsonl.zst) |

### Education

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | International Journal of Educational Technology in Higher Education | — | — | — | — | [68](https://cloud.apaper.ai/v1/conferences/packs/ijethe/2026.jsonl.zst) |
| Journal | Smart Learning Environments | — | — | — | — | [53](https://cloud.apaper.ai/v1/conferences/packs/smart_learning_environments/2026.jsonl.zst) |

### Political science

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Politics and Governance | — | — | — | — | [150](https://cloud.apaper.ai/v1/conferences/packs/politics_and_governance/2026.jsonl.zst) |
| Journal | Social Inclusion | — | — | — | — | [151](https://cloud.apaper.ai/v1/conferences/packs/social_inclusion/2026.jsonl.zst) |

### Media and communications

| Type | Source | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Journal | Media and Communication | — | — | — | — | [129](https://cloud.apaper.ai/v1/conferences/packs/media_and_communication/2026.jsonl.zst) |
| Journal | Geoscience Communication | — | — | — | — | [34](https://cloud.apaper.ai/v1/conferences/packs/gc/2026.jsonl.zst) |

</details>

The App uses versioned metadata and checksums to detect catalog changes and verify downloaded packs. The model policy contains public configuration only; account credentials and API keys are never stored here.

For publication and channel details, see the [App distribution contract](APP-DISTRIBUTION.md). To validate the public catalog locally, run the repository's catalog validator and tests.
