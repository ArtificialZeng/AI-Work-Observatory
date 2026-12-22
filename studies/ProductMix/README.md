# Product differences exceeded month-to-month changes

[English](README.md) · [简体中文](README.zh-CN.md) · [All studies in this field](../../README.md) · [AI4Science](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/README.md)

Across seven months, the largest within-product distance was **0.222**. The smallest distance between products was **0.487** on published global task shares.

Compare Claude.ai, the first-party API and Claude Code from April through October 2026. Total variation distance runs from zero for identical distributions to one for disjoint distributions. The baseline normalizes disclosed shares within each product and month and gives absent labels zero weight. It compares 63 within-product pairs and 147 cross-product pairs.

**Limits**　The products use different reporting units and omit some shares. The comparison describes published task labels. It cannot identify users, their occupations or changes in employment.

## Data and methods

[nearestapp_summary.csv](evidence/nearestapp_summary.csv) · [appdistance_summary.csv](evidence/appdistance_summary.csv) · [task_overlap.csv](evidence/task_overlap.csv) · [threechannels_top_min_gaps.csv](evidence/threechannels_top_min_gaps.csv) · [area_concentration.csv](evidence/area_concentration.csv)

[Evidence ZIP](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/ProductMix/ProductMix-evidence.zip) · [Browse files](evidence/)

### Look beyond the average

* In all three product pairs, differences were larger for tasks than for broad occupation groups. In the [top-ten comparison](evidence/task_overlap.csv), the three lists shared two tasks in April and May and one in each later month. The lower and upper columns allow alternate tie resolutions.
* The [ranking check](evidence/threechannels_top_min_gaps.csv) follows labels in all three products for seven months. Published shares are rounded to 0.01 percentage points. A blank label can have unknown rank.
* A separate [geographic comparison](evidence/area_concentration.csv) follows 86 reporting areas on Claude.ai. The mean top-ten share in that fixed panel fell from 63.88% to 60.79% between the first and last six months. In the January to June 2026 comparison, 31 of 52 areas moved closer to the global mix under a 50-label threshold. At 200 labels, the count was 18 of 34, or 15 of 34 after removing search.

Source data are adapted from Anthropic’s [Economic Index v1.0](https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0) under [CC BY](https://creativecommons.org/licenses/by/4.0/). The files retain aggregate labels and shares. See the [release notes](https://huggingface.co/datasets/Anthropic/EconomicIndex/blob/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0/README.md) for reporting units. The last optional geographic check requires NumPy.

Run from the extracted study folder or the evidence directory with Python 3.

~~~sh
python3 analyze_nearestapp.py
python3 analyze_appdistance.py
python3 compare_lists.py
python3 analyze_threechannels.py
python3 area_concentration.py
python3 compare_areas.py
~~~
