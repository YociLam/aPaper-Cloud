<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/aPaper-hero.dark.png">
    <img src="./assets/aPaper-hero.light.png" alt="aPaper Cloud" width="980">
  </picture>
</p>

<h1 align="center">aPaper Cloud</h1>

<h3 align="center">aPaper 的公开更新与研究资源</h3>

<p align="center">集中提供经过核验的应用更新信息、研究目录与模型配置。</p>

<p align="center">
  <a href="https://github.com/YociLam/aPaper/releases"><img src="https://img.shields.io/badge/aPaper-0.2.3-2f6f62" alt="aPaper 0.2.3"></a>
  <a href="https://cloud.apaper.ai/v1/conferences/version.json"><img src="https://img.shields.io/badge/Literature-0.20-2f6f62" alt="文献目录 0.20"></a>
  <a href="https://cloud.apaper.ai/v1/config/dogzee-group-policy.v1.json"><img src="https://img.shields.io/badge/Dogzee%20models-9-2f6f62" alt="Dogzee 模型策略修订 9"></a>
</p>

<p align="center"><a href="https://cloud.apaper.ai">cloud.apaper.ai</a> · <a href="mailto:contact@apaper.ai">联系支持</a></p>

<p align="center"><a href="./README.md">English</a> · 简体中文</p>

## 资源

| 资源 | 公开路径 | 用途 |
| --- | --- | --- |
| macOS App 更新 | [可用更新](https://cloud.apaper.ai/v1/app/macos/arm64/stable/appcast.xml) | 仅在更新归档发布并核验后提供可用更新。 |
| 文献目录 | [版本记录](https://cloud.apaper.ai/v1/conferences/version.json) · [Manifest](https://cloud.apaper.ai/v1/conferences/manifest.json) | 列出可用的会议、期刊元数据包及其校验值。 |
| Dogzee 模型分组 · 修订 9 | [策略 JSON](https://cloud.apaper.ai/v1/config/dogzee-group-policy.v1.json) | 提供公开分组名称、模型推理选项与智能体默认配置。 |

研究导师、研究助理和知识管家默认使用 Dogzee 时，策略为它们选择 GPT（专业）组的 **GPT-6.2 Sol · 中（`medium`）**。GPT-6.2 Sol、GPT-6.2 Astra 与 GPT-6.3 Astra 提供 `low`、`medium`、`high`、`xhigh` 和 `max`。在 App 的「设置 › 模型」中可以调整自己的选择。

当前稳定发布： [0.2.3 (build 1014)](https://github.com/YociLam/aPaper/releases/tag/v0.2.3-b1014) · 2026-12-30T08:03:34Z · Ad-hoc / unnotarized / sparkle-eddsa + v2-ed25519.

App 安装包放在 [aPaper Releases](https://github.com/YociLam/aPaper/releases)。经过验证的更新归档在可用时发布到本仓库的 [Releases](https://github.com/YociLam/aPaper-Cloud/releases)。翻译器和运行环境包含在每个 App 归档中，随 App 更新，不单独作为 Cloud 下载资源发布。

## 文献包列表

目录版本： **0.20** · 更新时间（UTC）： **2026-12-31T12:00:00Z**

共 106 个来源：37 个会议、69 个期刊；163 个年份条目中有 156 个数据包。按 Manifest 的 OECD 学科分类列出，跨学科来源会在多个分类中出现。

<details>
<summary><strong>查看所有来源与年度文献包</strong></summary>

### 计算机与信息科学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 会议 | NeurIPS | — | [3,540](https://cloud.apaper.ai/v1/conferences/packs/neurips/2023.jsonl.zst) | [4,493](https://cloud.apaper.ai/v1/conferences/packs/neurips/2024.jsonl.zst) | [5,823](https://cloud.apaper.ai/v1/conferences/packs/neurips/2025.jsonl.zst) | 已宣布 |
| 会议 | ICML | — | [1,828](https://cloud.apaper.ai/v1/conferences/packs/icml/2023.jsonl.zst) | [2,610](https://cloud.apaper.ai/v1/conferences/packs/icml/2024.jsonl.zst) | [3,330](https://cloud.apaper.ai/v1/conferences/packs/icml/2025.jsonl.zst) | [6,552](https://cloud.apaper.ai/v1/conferences/packs/icml/2026.jsonl.zst) |
| 会议 | ICLR | — | [435](https://cloud.apaper.ai/v1/conferences/packs/iclr/2023.jsonl.zst) (部分) | [2,261](https://cloud.apaper.ai/v1/conferences/packs/iclr/2024.jsonl.zst) (部分) | [3,708](https://cloud.apaper.ai/v1/conferences/packs/iclr/2025.jsonl.zst) (部分) | [5,359](https://cloud.apaper.ai/v1/conferences/packs/iclr/2026.jsonl.zst) (部分) |
| 会议 | CVPR | — | [2,352](https://cloud.apaper.ai/v1/conferences/packs/cvpr/2023.jsonl.zst) | [2,710](https://cloud.apaper.ai/v1/conferences/packs/cvpr/2024.jsonl.zst) | [2,871](https://cloud.apaper.ai/v1/conferences/packs/cvpr/2025.jsonl.zst) | [4,068](https://cloud.apaper.ai/v1/conferences/packs/cvpr/2026.jsonl.zst) |
| 会议 | ACL | — | [2,150](https://cloud.apaper.ai/v1/conferences/packs/acl/2023.jsonl.zst) | [1,982](https://cloud.apaper.ai/v1/conferences/packs/acl/2024.jsonl.zst) | [3,353](https://cloud.apaper.ai/v1/conferences/packs/acl/2025.jsonl.zst) | [4,806](https://cloud.apaper.ai/v1/conferences/packs/acl/2026.jsonl.zst) (部分) |
| 会议 | AAAI | — | [1,578](https://cloud.apaper.ai/v1/conferences/packs/aaai/2023.jsonl.zst) | [2,331](https://cloud.apaper.ai/v1/conferences/packs/aaai/2024.jsonl.zst) | [3,028](https://cloud.apaper.ai/v1/conferences/packs/aaai/2025.jsonl.zst) | [4,149](https://cloud.apaper.ai/v1/conferences/packs/aaai/2026.jsonl.zst) |
| 会议 | IJCAI | — | [850](https://cloud.apaper.ai/v1/conferences/packs/ijcai/2023.jsonl.zst) | [1,047](https://cloud.apaper.ai/v1/conferences/packs/ijcai/2024.jsonl.zst) | [1,279](https://cloud.apaper.ai/v1/conferences/packs/ijcai/2025.jsonl.zst) | [972](https://cloud.apaper.ai/v1/conferences/packs/ijcai/2026.jsonl.zst) |
| 会议 | EMNLP | — | [2,241](https://cloud.apaper.ai/v1/conferences/packs/emnlp/2023.jsonl.zst) | [2,388](https://cloud.apaper.ai/v1/conferences/packs/emnlp/2024.jsonl.zst) | [3,488](https://cloud.apaper.ai/v1/conferences/packs/emnlp/2025.jsonl.zst) | [5,540](https://cloud.apaper.ai/v1/conferences/packs/emnlp/2026.jsonl.zst) |
| 会议 | ICCV | — | [2,156](https://cloud.apaper.ai/v1/conferences/packs/iccv/2023.jsonl.zst) | — | [2,701](https://cloud.apaper.ai/v1/conferences/packs/iccv/2025.jsonl.zst) | — |
| 会议 | ECCV | [1,645](https://cloud.apaper.ai/v1/conferences/packs/eccv/2022.jsonl.zst) | — | [2,387](https://cloud.apaper.ai/v1/conferences/packs/eccv/2024.jsonl.zst) | — | 已宣布 |
| 会议 | AISTATS | — | — | [547](https://cloud.apaper.ai/v1/conferences/packs/aistats/2024.jsonl.zst) | [583](https://cloud.apaper.ai/v1/conferences/packs/aistats/2025.jsonl.zst) | [588](https://cloud.apaper.ai/v1/conferences/packs/aistats/2026.jsonl.zst) |
| 会议 | COLT | — | — | — | [181](https://cloud.apaper.ai/v1/conferences/packs/colt/2025.jsonl.zst) | [196](https://cloud.apaper.ai/v1/conferences/packs/colt/2026.jsonl.zst) |
| 会议 | AAMAS | — | — | — | [479](https://cloud.apaper.ai/v1/conferences/packs/aamas/2025.jsonl.zst) | [640](https://cloud.apaper.ai/v1/conferences/packs/aamas/2026.jsonl.zst) (部分) |
| 会议 | CoRL | — | — | [264](https://cloud.apaper.ai/v1/conferences/packs/corl/2024.jsonl.zst) (部分) | [263](https://cloud.apaper.ai/v1/conferences/packs/corl/2025.jsonl.zst) | 已宣布 |
| 会议 | RSS | — | — | [134](https://cloud.apaper.ai/v1/conferences/packs/rss/2024.jsonl.zst) | [163](https://cloud.apaper.ai/v1/conferences/packs/rss/2025.jsonl.zst) | [210](https://cloud.apaper.ai/v1/conferences/packs/rss/2026.jsonl.zst) |
| 会议 | OSDI | — | [55](https://cloud.apaper.ai/v1/conferences/packs/osdi/2023.jsonl.zst) | [53](https://cloud.apaper.ai/v1/conferences/packs/osdi/2024.jsonl.zst) | [53](https://cloud.apaper.ai/v1/conferences/packs/osdi/2025.jsonl.zst) | [136](https://cloud.apaper.ai/v1/conferences/packs/osdi/2026.jsonl.zst) |
| 会议 | SOSP | — | [9](https://cloud.apaper.ai/v1/conferences/packs/sosp/2023.jsonl.zst) (部分) | [43](https://cloud.apaper.ai/v1/conferences/packs/sosp/2024.jsonl.zst) (部分) | [65](https://cloud.apaper.ai/v1/conferences/packs/sosp/2025.jsonl.zst) (部分) | 已编目 |
| 会议 | IEEE S&P | — | 已编目 | [261](https://cloud.apaper.ai/v1/conferences/packs/ieee_sp/2024.jsonl.zst) | [65](https://cloud.apaper.ai/v1/conferences/packs/ieee_sp/2025.jsonl.zst) | 254 (部分；无数据包) |
| 会议 | NDSS | — | [94](https://cloud.apaper.ai/v1/conferences/packs/ndss/2023.jsonl.zst) | [140](https://cloud.apaper.ai/v1/conferences/packs/ndss/2024.jsonl.zst) | [211](https://cloud.apaper.ai/v1/conferences/packs/ndss/2025.jsonl.zst) | [265](https://cloud.apaper.ai/v1/conferences/packs/ndss/2026.jsonl.zst) |
| 会议 | ACCV | [277](https://cloud.apaper.ai/v1/conferences/packs/accv/2022.jsonl.zst) | — | [269](https://cloud.apaper.ai/v1/conferences/packs/accv/2024.jsonl.zst) | — | 已编目 |
| 会议 | MIDL | — | — | — | — | [221](https://cloud.apaper.ai/v1/conferences/packs/midl/2026.jsonl.zst) |
| 会议 | MLHC | — | — | — | — | [74](https://cloud.apaper.ai/v1/conferences/packs/mlhc/2026.jsonl.zst) |
| 会议 | CHIL | — | — | — | — | [40](https://cloud.apaper.ai/v1/conferences/packs/chil/2026.jsonl.zst) |
| 会议 | MLCB | — | — | — | [23](https://cloud.apaper.ai/v1/conferences/packs/mlcb/2025.jsonl.zst) | — |
| 会议 | L4DC | — | — | — | — | [106](https://cloud.apaper.ai/v1/conferences/packs/l4dc/2026.jsonl.zst) |
| 会议 | AACL | — | — | — | — | [644](https://cloud.apaper.ai/v1/conferences/packs/aacl/2026.jsonl.zst) |
| 会议 | ACML | — | — | — | [79](https://cloud.apaper.ai/v1/conferences/packs/acml/2025.jsonl.zst) | — |
| 会议 | ALT | — | — | — | [51](https://cloud.apaper.ai/v1/conferences/packs/alt/2025.jsonl.zst) | [69](https://cloud.apaper.ai/v1/conferences/packs/alt/2026.jsonl.zst) |
| 会议 | CLeaR | — | — | — | [58](https://cloud.apaper.ai/v1/conferences/packs/clear/2025.jsonl.zst) | [53](https://cloud.apaper.ai/v1/conferences/packs/clear/2026.jsonl.zst) |
| 会议 | CoNLL | — | — | — | [40](https://cloud.apaper.ai/v1/conferences/packs/conll/2025.jsonl.zst) | [46](https://cloud.apaper.ai/v1/conferences/packs/conll/2026.jsonl.zst) (部分) |
| 会议 | EACL | — | — | [435](https://cloud.apaper.ai/v1/conferences/packs/eacl/2024.jsonl.zst) (部分) | — | [979](https://cloud.apaper.ai/v1/conferences/packs/eacl/2026.jsonl.zst) (部分) |
| 会议 | FAST | — | — | — | [36](https://cloud.apaper.ai/v1/conferences/packs/fast/2025.jsonl.zst) | [44](https://cloud.apaper.ai/v1/conferences/packs/fast/2026.jsonl.zst) |
| 会议 | NAACL | — | — | — | [1,337](https://cloud.apaper.ai/v1/conferences/packs/naacl/2025.jsonl.zst) (部分) | — |
| 会议 | NSDI | — | — | — | [82](https://cloud.apaper.ai/v1/conferences/packs/nsdi/2025.jsonl.zst) (部分) | [150](https://cloud.apaper.ai/v1/conferences/packs/nsdi/2026.jsonl.zst) |
| 会议 | UAI | — | — | — | [229](https://cloud.apaper.ai/v1/conferences/packs/uai/2025.jsonl.zst) | [329](https://cloud.apaper.ai/v1/conferences/packs/uai/2026.jsonl.zst) (部分) |
| 会议 | USENIX ATC | — | — | — | [100](https://cloud.apaper.ai/v1/conferences/packs/usenix_atc/2025.jsonl.zst) | — |
| 会议 | USENIX Security | — | — | — | [435](https://cloud.apaper.ai/v1/conferences/packs/usenix_security/2025.jsonl.zst) (部分) | [356](https://cloud.apaper.ai/v1/conferences/packs/usenix_security/2026.jsonl.zst) (部分) |
| 期刊 | PLOS 复杂系统 | — | — | — | — | [45](https://cloud.apaper.ai/v1/conferences/packs/plos_complex_systems/2026.jsonl.zst) |
| 期刊 | PLOS 数字健康 | — | — | — | — | [494](https://cloud.apaper.ai/v1/conferences/packs/plos_digital_health/2026.jsonl.zst) |
| 期刊 | 地球科学模型开发 | — | — | — | — | [491](https://cloud.apaper.ai/v1/conferences/packs/gmd/2026.jsonl.zst) |
| 期刊 | PLOS 计算生物学 | — | — | — | — | [882](https://cloud.apaper.ai/v1/conferences/packs/plos_comp_biology/2026.jsonl.zst) |
| 期刊 | 网络安全 | — | — | — | — | [249](https://cloud.apaper.ai/v1/conferences/packs/cybersecurity/2026.jsonl.zst) |

### 数学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 会议 | AISTATS | — | — | [547](https://cloud.apaper.ai/v1/conferences/packs/aistats/2024.jsonl.zst) | [583](https://cloud.apaper.ai/v1/conferences/packs/aistats/2025.jsonl.zst) | [588](https://cloud.apaper.ai/v1/conferences/packs/aistats/2026.jsonl.zst) |
| 会议 | COLT | — | — | — | [181](https://cloud.apaper.ai/v1/conferences/packs/colt/2025.jsonl.zst) | [196](https://cloud.apaper.ai/v1/conferences/packs/colt/2026.jsonl.zst) |
| 会议 | ALT | — | — | — | [51](https://cloud.apaper.ai/v1/conferences/packs/alt/2025.jsonl.zst) | [69](https://cloud.apaper.ai/v1/conferences/packs/alt/2026.jsonl.zst) |
| 会议 | CLeaR | — | — | — | [58](https://cloud.apaper.ai/v1/conferences/packs/clear/2025.jsonl.zst) | [53](https://cloud.apaper.ai/v1/conferences/packs/clear/2026.jsonl.zst) |
| 会议 | UAI | — | — | — | [229](https://cloud.apaper.ai/v1/conferences/packs/uai/2025.jsonl.zst) | [329](https://cloud.apaper.ai/v1/conferences/packs/uai/2026.jsonl.zst) (部分) |

### 生物科学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 会议 | MLCB | — | — | — | [23](https://cloud.apaper.ai/v1/conferences/packs/mlcb/2025.jsonl.zst) | — |
| 期刊 | PLOS 生物学 | — | — | — | — | [457](https://cloud.apaper.ai/v1/conferences/packs/plos_biology/2026.jsonl.zst) |
| 期刊 | PLOS 遗传学 | — | — | — | — | [299](https://cloud.apaper.ai/v1/conferences/packs/plos_genetics/2026.jsonl.zst) |
| 期刊 | 生物地球科学 | — | — | — | — | [439](https://cloud.apaper.ai/v1/conferences/packs/bg/2026.jsonl.zst) |
| 期刊 | eLife 生命科学 | — | — | — | — | [987](https://cloud.apaper.ai/v1/conferences/packs/elife/2026.jsonl.zst) |
| 期刊 | PLOS 计算生物学 | — | — | — | — | [882](https://cloud.apaper.ai/v1/conferences/packs/plos_comp_biology/2026.jsonl.zst) |
| 期刊 | PLOS 病原体 | — | — | — | — | [736](https://cloud.apaper.ai/v1/conferences/packs/plos_pathogens/2026.jsonl.zst) |
| 期刊 | 网络生态学 | — | — | — | — | [17](https://cloud.apaper.ai/v1/conferences/packs/we/2026.jsonl.zst) |

### 电气工程、电子工程与信息工程

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 会议 | CoRL | — | — | [264](https://cloud.apaper.ai/v1/conferences/packs/corl/2024.jsonl.zst) (部分) | [263](https://cloud.apaper.ai/v1/conferences/packs/corl/2025.jsonl.zst) | 已宣布 |
| 会议 | RSS | — | — | [134](https://cloud.apaper.ai/v1/conferences/packs/rss/2024.jsonl.zst) | [163](https://cloud.apaper.ai/v1/conferences/packs/rss/2025.jsonl.zst) | [210](https://cloud.apaper.ai/v1/conferences/packs/rss/2026.jsonl.zst) |
| 会议 | L4DC | — | — | — | — | [106](https://cloud.apaper.ai/v1/conferences/packs/l4dc/2026.jsonl.zst) |
| 会议 | FAST | — | — | — | [36](https://cloud.apaper.ai/v1/conferences/packs/fast/2025.jsonl.zst) | [44](https://cloud.apaper.ai/v1/conferences/packs/fast/2026.jsonl.zst) |
| 会议 | NSDI | — | — | — | [82](https://cloud.apaper.ai/v1/conferences/packs/nsdi/2025.jsonl.zst) (部分) | [150](https://cloud.apaper.ai/v1/conferences/packs/nsdi/2026.jsonl.zst) |
| 会议 | USENIX ATC | — | — | — | [100](https://cloud.apaper.ai/v1/conferences/packs/usenix_atc/2025.jsonl.zst) | — |
| 期刊 | 可穿戴技术 | — | — | — | — | [18](https://cloud.apaper.ai/v1/conferences/packs/wearable_technologies/2026.jsonl.zst) |
| 期刊 | 大气测量技术 | — | — | — | — | [417](https://cloud.apaper.ai/v1/conferences/packs/amt/2026.jsonl.zst) |
| 期刊 | 传感器与传感系统期刊 | — | — | — | — | [22](https://cloud.apaper.ai/v1/conferences/packs/jsss/2026.jsonl.zst) |

### 医学工程

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 会议 | MIDL | — | — | — | — | [221](https://cloud.apaper.ai/v1/conferences/packs/midl/2026.jsonl.zst) |
| 期刊 | 可穿戴技术 | — | — | — | — | [18](https://cloud.apaper.ai/v1/conferences/packs/wearable_technologies/2026.jsonl.zst) |

### 健康科学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 会议 | MLHC | — | — | — | — | [74](https://cloud.apaper.ai/v1/conferences/packs/mlhc/2026.jsonl.zst) |
| 会议 | CHIL | — | — | — | — | [40](https://cloud.apaper.ai/v1/conferences/packs/chil/2026.jsonl.zst) |
| 期刊 | PLOS 医学 | — | — | — | — | [223](https://cloud.apaper.ai/v1/conferences/packs/plos_medicine/2026.jsonl.zst) |
| 期刊 | PLOS 全球公共卫生 | — | — | — | — | [1,014](https://cloud.apaper.ai/v1/conferences/packs/plos_global_public_health/2026.jsonl.zst) |
| 期刊 | PLOS 被忽视的热带病 | — | — | — | — | [884](https://cloud.apaper.ai/v1/conferences/packs/plos_ntds/2026.jsonl.zst) |
| 期刊 | PLOS 数字健康 | — | — | — | — | [494](https://cloud.apaper.ai/v1/conferences/packs/plos_digital_health/2026.jsonl.zst) |
| 期刊 | PLOS 病原体 | — | — | — | — | [736](https://cloud.apaper.ai/v1/conferences/packs/plos_pathogens/2026.jsonl.zst) |
| 期刊 | PLOS 心理健康 | — | — | — | — | [219](https://cloud.apaper.ai/v1/conferences/packs/plos_mental_health/2026.jsonl.zst) |

### 地球与相关环境科学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | PLOS 气候 | — | — | — | — | [161](https://cloud.apaper.ai/v1/conferences/packs/plos_climate/2026.jsonl.zst) |
| 期刊 | PLOS 水科学 | — | — | — | — | [107](https://cloud.apaper.ai/v1/conferences/packs/plos_water/2026.jsonl.zst) |
| 期刊 | PLOS 可持续发展与转型 | — | — | — | — | [46](https://cloud.apaper.ai/v1/conferences/packs/plos_sustainability/2026.jsonl.zst) |
| 期刊 | 地球系统动力学 | — | — | — | — | [94](https://cloud.apaper.ai/v1/conferences/packs/esd/2026.jsonl.zst) |
| 期刊 | 地球物理非线性过程 | — | — | — | — | [33](https://cloud.apaper.ai/v1/conferences/packs/npg/2026.jsonl.zst) |
| 期刊 | 土壤 | — | — | — | — | [76](https://cloud.apaper.ai/v1/conferences/packs/soil/2026.jsonl.zst) |
| 期刊 | 水文学与地球系统科学 | — | — | — | — | [357](https://cloud.apaper.ai/v1/conferences/packs/hess/2026.jsonl.zst) |
| 期刊 | 海洋科学 | — | — | — | — | [184](https://cloud.apaper.ai/v1/conferences/packs/ocean_science/2026.jsonl.zst) |
| 期刊 | 大气化学与物理 | — | — | — | — | [870](https://cloud.apaper.ai/v1/conferences/packs/acp/2026.jsonl.zst) |
| 期刊 | 生物地球科学 | — | — | — | — | [439](https://cloud.apaper.ai/v1/conferences/packs/bg/2026.jsonl.zst) |
| 期刊 | 地球科学模型开发 | — | — | — | — | [491](https://cloud.apaper.ai/v1/conferences/packs/gmd/2026.jsonl.zst) |
| 期刊 | 冰冻圈 | — | — | — | — | [356](https://cloud.apaper.ai/v1/conferences/packs/cryosphere/2026.jsonl.zst) |
| 期刊 | 天气与气候动力学 | — | — | — | — | [123](https://cloud.apaper.ai/v1/conferences/packs/wcd/2026.jsonl.zst) |
| 期刊 | 大气测量技术 | — | — | — | — | [417](https://cloud.apaper.ai/v1/conferences/packs/amt/2026.jsonl.zst) |
| 期刊 | 固体地球 | — | — | — | — | [65](https://cloud.apaper.ai/v1/conferences/packs/se/2026.jsonl.zst) |
| 期刊 | 自然灾害与地球系统科学 | — | — | — | — | [309](https://cloud.apaper.ai/v1/conferences/packs/nhess/2026.jsonl.zst) |
| 期刊 | 地球与行星科学进展 | — | — | — | — | [81](https://cloud.apaper.ai/v1/conferences/packs/progress_earth_planetary_science/2026.jsonl.zst) |
| 期刊 | 地球科学传播 | — | — | — | — | [34](https://cloud.apaper.ai/v1/conferences/packs/gc/2026.jsonl.zst) |
| 期刊 | 古气候 | — | — | — | — | [106](https://cloud.apaper.ai/v1/conferences/packs/cp/2026.jsonl.zst) |
| 期刊 | 地球物理学年鉴 | — | — | — | — | [83](https://cloud.apaper.ai/v1/conferences/packs/angeo/2026.jsonl.zst) |

### 临床医学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | PLOS 医学 | — | — | — | — | [223](https://cloud.apaper.ai/v1/conferences/packs/plos_medicine/2026.jsonl.zst) |
| 期刊 | PLOS 被忽视的热带病 | — | — | — | — | [884](https://cloud.apaper.ai/v1/conferences/packs/plos_ntds/2026.jsonl.zst) |

### 法学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 德国法律期刊 | — | — | — | — | [66](https://cloud.apaper.ai/v1/conferences/packs/glj/2026.jsonl.zst) |
| 期刊 | 法律与生物科学期刊 | — | — | — | — | [10](https://cloud.apaper.ai/v1/conferences/packs/jlb/2026.jsonl.zst) (部分) |

### 环境工程

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | PLOS 水科学 | — | — | — | — | [107](https://cloud.apaper.ai/v1/conferences/packs/plos_water/2026.jsonl.zst) |
| 期刊 | PLOS 可持续发展与转型 | — | — | — | — | [46](https://cloud.apaper.ai/v1/conferences/packs/plos_sustainability/2026.jsonl.zst) |
| 期刊 | 风能科学 | — | — | — | — | [198](https://cloud.apaper.ai/v1/conferences/packs/wind_energy_science/2026.jsonl.zst) |
| 期刊 | 水文学与地球系统科学 | — | — | — | — | [357](https://cloud.apaper.ai/v1/conferences/packs/hess/2026.jsonl.zst) |
| 期刊 | 自然灾害与地球系统科学 | — | — | — | — | [309](https://cloud.apaper.ai/v1/conferences/packs/nhess/2026.jsonl.zst) |

### 语言与文学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 会议 | AACL | — | — | — | — | [644](https://cloud.apaper.ai/v1/conferences/packs/aacl/2026.jsonl.zst) |
| 会议 | CoNLL | — | — | — | [40](https://cloud.apaper.ai/v1/conferences/packs/conll/2025.jsonl.zst) | [46](https://cloud.apaper.ai/v1/conferences/packs/conll/2026.jsonl.zst) (部分) |
| 会议 | EACL | — | — | [435](https://cloud.apaper.ai/v1/conferences/packs/eacl/2024.jsonl.zst) (部分) | — | [979](https://cloud.apaper.ai/v1/conferences/packs/eacl/2026.jsonl.zst) (部分) |
| 会议 | NAACL | — | — | — | [1,337](https://cloud.apaper.ai/v1/conferences/packs/naacl/2025.jsonl.zst) (部分) | — |
| 期刊 | 开放人文图书馆 | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/open_lib_humanities/2026.jsonl.zst) |
| 期刊 | Glossa 普通语言学期刊 | — | — | — | — | [87](https://cloud.apaper.ai/v1/conferences/packs/glossa/2026.jsonl.zst) |
| 期刊 | 19：漫长十九世纪跨学科研究 | — | — | — | — | [13](https://cloud.apaper.ai/v1/conferences/packs/nineteen/2026.jsonl.zst) |
| 期刊 | 轨道：美国文学期刊 | — | — | — | — | [18](https://cloud.apaper.ai/v1/conferences/packs/orbit/2026.jsonl.zst) |
| 期刊 | C21 文学：二十一世纪写作期刊 | — | — | — | — | [22](https://cloud.apaper.ai/v1/conferences/packs/c21_literature/2026.jsonl.zst) |
| 期刊 | 漫画网格：漫画研究期刊 | — | — | — | — | [13](https://cloud.apaper.ai/v1/conferences/packs/comics_grid/2026.jsonl.zst) |

### 物理科学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | PLOS 复杂系统 | — | — | — | — | [45](https://cloud.apaper.ai/v1/conferences/packs/plos_complex_systems/2026.jsonl.zst) |
| 期刊 | 地球物理非线性过程 | — | — | — | — | [33](https://cloud.apaper.ai/v1/conferences/packs/npg/2026.jsonl.zst) |
| 期刊 | 风能科学 | — | — | — | — | [198](https://cloud.apaper.ai/v1/conferences/packs/wind_energy_science/2026.jsonl.zst) |
| 期刊 | 量子 | — | — | — | — | [358](https://cloud.apaper.ai/v1/conferences/packs/quantum/2026.jsonl.zst) |
| 期刊 | SciPost 物理学会议论文集 | — | — | — | — | [29](https://cloud.apaper.ai/v1/conferences/packs/scipost_physics_proc/2026.jsonl.zst) |

### 机械工程

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 风能科学 | — | — | — | — | [198](https://cloud.apaper.ai/v1/conferences/packs/wind_energy_science/2026.jsonl.zst) |
| 期刊 | 机械科学 | — | — | — | — | [77](https://cloud.apaper.ai/v1/conferences/packs/ms/2026.jsonl.zst) |
| 期刊 | 传感器与传感系统期刊 | — | — | — | — | [22](https://cloud.apaper.ai/v1/conferences/packs/jsss/2026.jsonl.zst) |
| 期刊 | 流体 | — | — | — | — | [318](https://cloud.apaper.ai/v1/conferences/packs/fluids/2026.jsonl.zst) |

### 农业、林业与渔业

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 土壤 | — | — | — | — | [76](https://cloud.apaper.ai/v1/conferences/packs/soil/2026.jsonl.zst) |

### 历史学与考古学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 开放人文图书馆 | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/open_lib_humanities/2026.jsonl.zst) |
| 期刊 | 经济思想史与方法论评论 | — | — | — | — | [16](https://cloud.apaper.ai/v1/conferences/packs/rhetm/2026.jsonl.zst) |
| 期刊 | 19：漫长十九世纪跨学科研究 | — | — | — | — | [13](https://cloud.apaper.ai/v1/conferences/packs/nineteen/2026.jsonl.zst) |

### 哲学、伦理与宗教

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 开放人文图书馆 | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/open_lib_humanities/2026.jsonl.zst) |

### 艺术（艺术、艺术史、表演艺术与音乐）

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 开放人文图书馆 | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/open_lib_humanities/2026.jsonl.zst) |
| 期刊 | 漫画网格：漫画研究期刊 | — | — | — | — | [13](https://cloud.apaper.ai/v1/conferences/packs/comics_grid/2026.jsonl.zst) |

### 化学科学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 大气化学与物理 | — | — | — | — | [870](https://cloud.apaper.ai/v1/conferences/packs/acp/2026.jsonl.zst) |
| 期刊 | 拜尔斯坦有机化学期刊 | — | — | — | — | [155](https://cloud.apaper.ai/v1/conferences/packs/bjoc/2026.jsonl.zst) |

### 材料工程

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 纳微快报 | — | — | — | — | [420](https://cloud.apaper.ai/v1/conferences/packs/nano_micro_letters/2026.jsonl.zst) |

### 环境生物技术

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 生物资源与生物加工 | — | — | — | — | [185](https://cloud.apaper.ai/v1/conferences/packs/bioresources_bioprocessing/2026.jsonl.zst) |

### 工业生物技术

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 生物资源与生物加工 | — | — | — | — | [185](https://cloud.apaper.ai/v1/conferences/packs/bioresources_bioprocessing/2026.jsonl.zst) |

### 纳米技术

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 纳微快报 | — | — | — | — | [420](https://cloud.apaper.ai/v1/conferences/packs/nano_micro_letters/2026.jsonl.zst) |
| 期刊 | 拜尔斯坦纳米技术期刊 | — | — | — | — | [118](https://cloud.apaper.ai/v1/conferences/packs/bjnano/2026.jsonl.zst) |

### 基础医学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | eLife 生命科学 | — | — | — | — | [987](https://cloud.apaper.ai/v1/conferences/packs/elife/2026.jsonl.zst) |

### 心理与认知科学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | PLOS 心理健康 | — | — | — | — | [219](https://cloud.apaper.ai/v1/conferences/packs/plos_mental_health/2026.jsonl.zst) |

### 经济学与商业

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 国际劳工评论 | — | — | — | — | [27](https://cloud.apaper.ai/v1/conferences/packs/international_labour_review/2026.jsonl.zst) |
| 期刊 | 经济思想史与方法论评论 | — | — | — | — | [16](https://cloud.apaper.ai/v1/conferences/packs/rhetm/2026.jsonl.zst) |
| 期刊 | 未来商业期刊 | — | — | — | — | [346](https://cloud.apaper.ai/v1/conferences/packs/future_business_journal/2026.jsonl.zst) |

### 社会学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 国际劳工评论 | — | — | — | — | [27](https://cloud.apaper.ai/v1/conferences/packs/international_labour_review/2026.jsonl.zst) |
| 期刊 | 社会学科学 | — | — | — | — | [52](https://cloud.apaper.ai/v1/conferences/packs/sociological_science/2026.jsonl.zst) |
| 期刊 | 社会包容 | — | — | — | — | [151](https://cloud.apaper.ai/v1/conferences/packs/social_inclusion/2026.jsonl.zst) |

### 土木工程

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 土木工程与管理期刊 | — | — | — | — | [62](https://cloud.apaper.ai/v1/conferences/packs/journal_civil_engineering_management/2026.jsonl.zst) |
| 期刊 | 波罗的海道路与桥梁工程期刊 | — | — | — | — | [17](https://cloud.apaper.ai/v1/conferences/packs/the_baltic_journal_road_bridge_engineering/2026.jsonl.zst) |

### 化学工程

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 化学工程 | — | — | — | — | [157](https://cloud.apaper.ai/v1/conferences/packs/chemengineering/2026.jsonl.zst) |
| 期刊 | 智能化学工程 | — | — | — | — | [14](https://cloud.apaper.ai/v1/conferences/packs/smart_chemical_engineering/2026.jsonl.zst) |

### 动物与乳品科学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 动物育种档案 | — | — | — | — | [68](https://cloud.apaper.ai/v1/conferences/packs/aab/2026.jsonl.zst) |
| 期刊 | 动物科学与生物技术期刊 | — | — | — | — | [207](https://cloud.apaper.ai/v1/conferences/packs/jasb/2026.jsonl.zst) |

### 兽医学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 斯堪的纳维亚兽医学报 | — | — | — | — | [57](https://cloud.apaper.ai/v1/conferences/packs/acta_veterinaria_scandinavica/2026.jsonl.zst) |
| 期刊 | 兽医研究 | — | — | — | — | [211](https://cloud.apaper.ai/v1/conferences/packs/veterinary_research/2026.jsonl.zst) |

### 教育学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 国际高等教育技术期刊 | — | — | — | — | [68](https://cloud.apaper.ai/v1/conferences/packs/ijethe/2026.jsonl.zst) |
| 期刊 | 智慧学习环境 | — | — | — | — | [53](https://cloud.apaper.ai/v1/conferences/packs/smart_learning_environments/2026.jsonl.zst) |

### 政治学

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 政治与治理 | — | — | — | — | [150](https://cloud.apaper.ai/v1/conferences/packs/politics_and_governance/2026.jsonl.zst) |
| 期刊 | 社会包容 | — | — | — | — | [151](https://cloud.apaper.ai/v1/conferences/packs/social_inclusion/2026.jsonl.zst) |

### 媒体与传播

| 类型 | 来源 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 期刊 | 媒体与传播 | — | — | — | — | [129](https://cloud.apaper.ai/v1/conferences/packs/media_and_communication/2026.jsonl.zst) |
| 期刊 | 地球科学传播 | — | — | — | — | [34](https://cloud.apaper.ai/v1/conferences/packs/gc/2026.jsonl.zst) |

</details>

App 使用版本信息与校验值检测文献目录变化并验证下载的数据包。模型策略只包含公开配置，不存储账户凭据或 API 密钥。

发布流程与渠道约定见[应用分发说明](APP-DISTRIBUTION.md)。本地可运行仓库中的目录校验器和测试检查公开资源。
