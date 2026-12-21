# 一个电脑任务占据防护服务标签的大部分份额

<!-- study-navigation -->
[English](README.md) · [简体中文](README.zh-CN.md) · [AI 与工作](../../README.zh-CN.md)

**Claude Code 连续七个月公布的数据中，任务 15261 的份额相当于防护服务大类份额的 86.7% 至 91.0%。**

分子分母来自公布的汇总份额，无法识别用户的实际职业。固定 86 国后，前五国占比由 54.77% 降至 40.82%，20 个连续十二个月窗口中有 15 个下降。

[数据](guard.csv) · [离线报告](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/OneTask/OneTask.html) · [SHA256SUMS](SHA256SUMS)

## 调试产物分布在哪些标签下

按公开份额估算，七个月中软件开发者标签占修复代码或调试产物的 5.36% 至 7.48%。2026 年 10 月该数值为 5.83%，将程序员、软件开发与测试标签合计为 38.35%，计算机与数学大类为 82.28%。按各标签份额乘以标签内调试比例再除以总体调试比例。存在舍入误差，不能识别使用者身份。

[debug_inputs.csv](debug_inputs.csv) · `python3 debug.py`

## 复算

在本目录使用 Python 3.10 或以上版本运行，保留断言。英文页提供方法和来源。

~~~sh
python3 focus.py
python3 verify_groups.py
python3 taskrank.py
python3 reissue.py
python3 fixed.py
python3 geography_windows.py
~~~

保存 HTML 文件后用浏览器打开，在页首切换到中文。
