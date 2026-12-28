# 模型下载与产学合作

[English](README.md) · [简体中文](README.zh-CN.md) · [AI 与工作](../../README.zh-CN.md) · [双语清单 CSV](records.csv)

> 这些记录由 Gemini（Carbon，High）依据公开资料整理，发布时未独立复算。部分记录使用同一批数据，或转述所引文献的研究结果。

- [213 · 千问在不同规模的开放权重模型下载榜上都领先吗？](#r213)
- [230 · 企业三年的显著 AI 系统数量是否超过此前学界累计数？](#r230)

<a id="r213"></a>

## 213 · 千问在不同规模的开放权重模型下载榜上都领先吗？

《The ATOM Report》附录 B 列出了截至 2026 年 5 月 23 日 Hugging Face 上七个参数规模档各自累计下载量最高的十款模型。按发布系列汇总，千问在较小的四档居首。单看下载量最高的一款，千问拿下了其中两档。

在 7–9B 档，Llama-3.1-8B-Instruct 以 1.524 亿次下载位居单款第一。千问的四款上榜模型合计下载 2.916 亿次，超过 Llama 四款的 2.679 亿次。在 10–50B 档，单款第一 gpt-oss-20b 下载量为 6,830 万次，千问四款合计 1.11 亿次。

表中把蒸馏模型计入发布方的系列。如果改按底座归类，把 DeepSeek-R1-Distill-Qwen-32B 计入千问，千问在 10–50B 档的份额会从 40.25% 上升至 49.20%，排名仍为第一。

B 表示十亿个参数。表格沿用原报告的分档，部分区间不连续。每档占比只以该档前十名的累计下载量为分母。下载可能包含自动拉取，无法据此判断用户人数或实际部署规模。

| Parameters · 参数量 | Top ten downloads, millions · 前十累计下载量，百万次 | Qwen share · 千问占比 | Leading family · 领先系列 | Top model · 单款第一 |
|---|---:|---:|---|---|
| Under 1B | 298.9 | 62.19% | Qwen | Qwen3-0.6B |
| 1–5B | 844.4 | 80.70% | Qwen | Qwen3-VL-2B-Instruct |
| 7–9B | 649.5 | 44.90% | Qwen | Llama-3.1-8B-Instruct |
| 10–50B | 275.8 | 40.25% | Qwen | gpt-oss-20b |
| 50–100B | 86.9 | 32.34% | Llama | Llama-3.1-70B-Instruct |
| 100–250B | 78.1 | 19.72% | gpt-oss | gpt-oss-120b |
| 250B+ | 119.2 | 3.19% | DeepSeek | DeepSeek-R1 |

### Sources · 来源

[*The ATOM Report*, v2, Appendix B, pp. 20–21 · 附录 B，第 20 至 21 页](https://arxiv.org/pdf/2604.07190v2#page=20)

---

<a id="r230"></a>

## 230 · 企业三年的显著 AI 系统数量是否超过此前学界累计数？

在 Our World in Data 收录的显著 AI 系统中，2018 至 2025 年，产学合作类别每年都多于学界单独类别，八年累计分别为 126 个和 74 个。

只看单独类别，企业在 2023 至 2025 年有 253 个系统，学界在 1950 至 2022 年有 220 个。若双方都计入各自时段的产学合作项目，结果为 299 个对 341 个，学界一方更多。

将比较窗口提前一年，结果也会改变。2022 至 2024 年企业单独类别有 201 个，学界单独类别截至 2021 年累计有 203 个。

该表汇总自 Epoch AI。1950 至 1985 年间有 15 个年份没有记录行。早年收录稀疏，单独类别可能遗漏合作关系，数据库也会回补历史记录。时间跨度相差很大，条目数无法衡量各方累积的科研贡献。

| Coverage · 统计范围 | Industry · 企业 2023–2025 | Academia · 学界 1950–2022 |
|---|---:|---:|
| Single-sector label · 单独类别 | 253 | 220 |
| Joint projects · 产学合作 | 46 | 121 |
| Including joint projects · 计入合作 | 299 | 341 |

### Sources · 来源

[Our World in Data · Affiliation of research teams building notable AI systems, by year of publication · CSV](https://ourworldindata.org/grapher/affiliation-researchers-building-artificial-intelligence-systems-all.csv) · [Metadata · 分类说明](https://ourworldindata.org/grapher/affiliation-researchers-building-artificial-intelligence-systems-all.metadata.json)
