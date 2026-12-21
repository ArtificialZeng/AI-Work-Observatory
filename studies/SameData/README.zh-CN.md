# 同一批数据里，软件开发者从第 73 名升到第 4 名

<!-- study-navigation -->
[English](README.md) · [简体中文](README.zh-CN.md) · [AI 与工作](../../README.zh-CN.md)

**可比的 756 个职业中，软件开发者的暴露度从 28.80% 升至 68.94%，排名从第 73 位升至第 4 位。**

两版对应相同使用期。以 50% 为界，新增 8 个过线职业，涉及约 265 万个岗位。岗位数只用于加权，不能据此推算裁员。164 条新获正分的任务里，65 条文本仅差一个逗号。

[数据](revisions.csv) · [离线报告](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/SameData/SameData.html) · [SHA256SUMS](SHA256SUMS)

[方法、来源与数据许可](REPRODUCE.md)

## 复算

在本目录使用 Python 3.10 或以上版本运行，保留断言。英文页提供方法和来源。

~~~sh
python3 audit.py
python3 verify_coverage.py
python3 weights.py
python3 commas.py
~~~

保存 HTML 文件后用浏览器打开，在页首切换到中文。
