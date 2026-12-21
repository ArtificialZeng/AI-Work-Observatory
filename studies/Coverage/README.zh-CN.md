# 累计达标后，每个月还能达标吗

<!-- study-navigation -->
[English](README.md) · [简体中文](README.zh-CN.md) · [AI 与工作](../../README.zh-CN.md)

**48 个新达标且有完整半年记录的职业中，15 个每月都覆盖至少四分之一任务，10 个没有一个月达标。**

从累计首次达标当月算起，观察六个月。累计任务只增不减，月度任务却可能减少。份额四舍五入为零也不代表从未使用。

[数据](window.csv) · [离线报告](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/Coverage/Coverage.html) · [SHA256SUMS](SHA256SUMS)

## 复算

在本目录使用 Python 3.10 或以上版本运行，保留断言。英文页提供方法和来源。

~~~sh
python3 persist.py
~~~

保存 HTML 文件后用浏览器打开，在页首切换到中文。

## 每月达标的是同一批任务吗？

48 个职业中有 15 个每月达标，其中 **14 个**凭相同的一组任务就能达标。

从累计覆盖率首次过线的月份起，取六个月内每月公开份额都大于零的任务编号交集。财务经理有 17 个任务，至少需要 5 个。2026 年 3 月至 8 月每月分别有 5、6、6、6、5、5 个，仅 4 个贯穿全期。发布精度影响任务可见性，标签无法识别实际用户或就业变化。

在本目录运行 [`python3 same_tasks.py`](same_tasks.py)。
