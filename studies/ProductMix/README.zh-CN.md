# 产品之间的差异有多大？

[English](README.md) · [简体中文](README.zh-CN.md) · [本科目全部研究](../../README.zh-CN.md) · [AI4Science](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/README.zh-CN.md)

连续七个月的全球任务份额中，同一产品跨月的最大距离为 **0.222**，不同产品之间的最小距离为 **0.487**。

比较 2026 年 4 至 10 月的 Claude.ai、第一方 API 和 Claude Code。总变差距离为零代表分布相同，为一代表完全不重叠。基准口径按产品和月份归一化已披露份额，未显示标签按零处理。共有 63 对产品内比较和 147 对跨产品比较。

**结论边界**　各产品的计量单位不同，部分份额未披露。结果只能说明公开任务标签的分布，无法识别用户、用户职业或就业变化。

## 数据与方法

[nearestapp_summary.csv](evidence/nearestapp_summary.csv) · [appdistance_summary.csv](evidence/appdistance_summary.csv) · [task_overlap.csv](evidence/task_overlap.csv) · [threechannels_top_min_gaps.csv](evidence/threechannels_top_min_gaps.csv) · [area_concentration.csv](evidence/area_concentration.csv)

[证据包 ZIP](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/ProductMix/ProductMix-evidence.zip) · [浏览全部文件](evidence/)

### 继续看哪些表

* 三组产品两两比较，具体任务层面的距离均大于职业大类层面的距离。[前十任务交集](evidence/task_overlap.csv)显示，4 月和 5 月三榜共有两项任务，此后每月只有一项。上下界允许并列时有不同排序。
* [顺序检验](evidence/threechannels_top_min_gaps.csv)追踪七个月里三个产品的标签次序。份额取整到 0.01 个百分点，未披露的标签可能无法判断名次。
* 另一个[地区比较](evidence/area_concentration.csv)固定 Claude.ai 的 86 个地区。最初和末尾各六个月中，前十地区的平均份额从 63.88% 降至 60.79%。比较 2026 年 1 月和 6 月，按至少 50 个标签筛选，52 个地区有 31 个更接近全球构成。门槛提高至 200 个标签后为 34 个中的 18 个，剔除检索任务后为 15 个。

数据改编自 Anthropic [Economic Index v1.0](https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0/)，遵循 [CC BY](https://creativecommons.org/licenses/by/4.0/)。所附为汇总标签和份额，计量单位见[发布说明](https://huggingface.co/datasets/Anthropic/EconomicIndex/blob/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0/README.md)。最后一项可选地区比较需要 NumPy。

用 Python 3 在解压后的专题目录或 evidence 目录中执行。

~~~sh
python3 analyze_nearestapp.py
python3 analyze_appdistance.py
python3 compare_lists.py
python3 analyze_threechannels.py
python3 area_concentration.py
python3 compare_areas.py
~~~
