# 同一批数据里，软件开发者从第 73 名升到第 4 名

<!-- study-navigation -->
[English](README.md) · [简体中文](README.zh-CN.md) · [AI 与工作](../../README.zh-CN.md)

**可比的 756 个职业中，软件开发者的暴露度从 28.80% 升至 68.94%，排名从第 73 位升至第 4 位。**

两版对应相同使用期。以 50% 为界，新增 8 个过线职业，涉及约 265 万个岗位。岗位数只用于加权，不能据此推算裁员。164 条新获正分的任务里，65 条文本仅差一个逗号。

[数据](revisions.csv) · [离线报告](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/SameData/SameData.html) · [SHA256SUMS](SHA256SUMS)

[方法、来源与数据许可](REPRODUCE.md)

## 跨平台排名

限定同一批 756 个 SOC 代码，微软适用性排名与新版 Anthropic 暴露度排名在前 50 名中重合 13 个，在前 76 名中重合 25 个。旧版对应 14 个和 22 个。改变分界会改变判断，两种指标的产品、任务定义和时期也不同。

[ai_applicability_scores.csv](ai_applicability_scores.csv) · `python3 platforms.py`

Kiran Tomlinson, Sonia Jaffe, Will Wang, Scott Counts and Siddharth Suri. [Working with AI](https://arxiv.org/abs/2507.07935), 2026. [Microsoft source snapshot](https://github.com/microsoft/working-with-ai/tree/550c00c9d1b054ac78b87da3a26165bace334779) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original applicability scores are included unchanged. Rankings and comparisons are derived here.

## 复算

在本目录使用 Python 3.10 或以上版本运行，保留断言。英文页提供方法和来源。

~~~sh
python3 audit.py
python3 verify_coverage.py
python3 weights.py
python3 commas.py
~~~

保存 HTML 文件后用浏览器打开，在页首切换到中文。

## 两种排名的分歧发生在哪里？

微软与 Anthropic 排名差的平方和中，约 **77%** 来自职业大类内部差异。

对共同覆盖的 756 个职业分别按微软适用性和 Anthropic 暴露度排序，并列取平均名次。按两位 SOC 代码分成 22 组，将每个职业的名次差减去本组平均差。残差平方和占原名次差平方和的比例，在 2026 年 3 月版和 12 月版分别为 76.88% 和 77.05%。职业等权。两指标定义不同，不能据此判断哪一个更能预测岗位流失。

在本目录运行 [`python3 within_groups.py`](within_groups.py)。
