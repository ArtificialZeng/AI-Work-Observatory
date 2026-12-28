# Model downloads and academic partnerships

[English](README.md) · [简体中文](README.zh-CN.md) · [AI and work](../../README.md) · [Bilingual CSV](records.csv)

> Gemini (Carbon, High) analysed public sources for these notes. The figures have not been independently recalculated for publication. Some records revisit the same data or report results from the cited authors.

- [213 · Qwen led four download categories by model family and two by individual model](#r213)
- [230 · How university and industry collaborations change the count of notable AI systems](#r230)

<a id="r213"></a>

## 213 · Qwen led four download categories by model family and two by individual model

Among the ten most downloaded models in each of seven size categories, Qwen took the largest combined share in the four smaller categories. Only two had a Qwen model in first place. The figures come from the May 23, 2026 Hugging Face snapshot in Appendix B of *The ATOM Report*.

| Parameters · 参数量 | Top ten downloads, millions · 前十累计下载量，百万次 | Qwen share · 千问占比 | Leading family · 领先系列 | Top model · 单款第一 |
|---|---:|---:|---|---|
| Under 1B | 298.9 | 62.19% | Qwen | Qwen3-0.6B |
| 1–5B | 844.4 | 80.70% | Qwen | Qwen3-VL-2B-Instruct |
| 7–9B | 649.5 | 44.90% | Qwen | Llama-3.1-8B-Instruct |
| 10–50B | 275.8 | 40.25% | Qwen | gpt-oss-20b |
| 50–100B | 86.9 | 32.34% | Llama | Llama-3.1-70B-Instruct |
| 100–250B | 78.1 | 19.72% | gpt-oss | gpt-oss-120b |
| 250B+ | 119.2 | 3.19% | DeepSeek | DeepSeek-R1 |

In the 7–9B group, Llama-3.1-8B-Instruct led with 152.4 million downloads. The four Qwen models together drew 291.6 million, ahead of 267.9 million for the four Llama models. In the 10–50B group, gpt-oss-20b led with 68.3 million downloads, while four Qwen releases together drew 111 million.

The table assigns distilled models to the family that released them. Counting DeepSeek-R1-Distill-Qwen-32B with its Qwen base instead raises Qwen’s 10–50B share from 40.25% to 49.20%. Qwen leads under either rule.

The categories follow the source and leave gaps between some ranges. B means billion parameters. Each share covers only the ten listed models in that group. Downloads can include automated transfers and do not measure users or production deployments.

### Sources · 来源

[*The ATOM Report*, v2, Appendix B, pp. 20–21 · 附录 B，第 20 至 21 页](https://arxiv.org/pdf/2604.07190v2#page=20)

---

<a id="r230"></a>

## 230 · How university and industry collaborations change the count of notable AI systems

From 2018 through 2025, the *Academia and industry collaboration* category in Our World in Data recorded more notable AI systems each year than the *Academia* category. Over those eight years, the counts were **126 and 74**, respectively.

This matters for a comparison of recent industry entries with the historical academic record. In the snapshot used by Gemini, 253 systems carried the *Industry* label in 2023–2025. The *Academia* category had 220 entries through 2022. Crediting joint projects to each sector in its own period reverses that ordering.

| Coverage · 统计范围 | Industry · 企业 2023–2025 | Academia · 学界 1950–2022 |
|---|---:|---:|
| Single-sector label · 单独类别 | 253 | 220 |
| Joint projects · 产学合作 | 46 | 121 |
| Including joint projects · 计入合作 | 299 | 341 |

Moving the comparison back just one year also changes the result. The *Industry* category contained 201 systems for 2022–2024, compared with 203 in *Academia* through 2021.

Our World in Data compiles the series from Epoch AI. Fifteen years between 1950 and 1985 have no rows in this snapshot. Earlier coverage is sparse, affiliations can miss collaborations, and later releases can add records for prior years. The two periods differ greatly in length. These counts cannot establish how much each sector contributed to AI research.

### Sources · 来源

[Our World in Data · Affiliation of research teams building notable AI systems, by year of publication · CSV](https://ourworldindata.org/grapher/affiliation-researchers-building-artificial-intelligence-systems-all.csv) · [Metadata · 分类说明](https://ourworldindata.org/grapher/affiliation-researchers-building-artificial-intelligence-systems-all.metadata.json)
