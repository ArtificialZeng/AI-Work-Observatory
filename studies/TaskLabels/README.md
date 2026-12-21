# Why coatroom attendants ranked ahead of developers

<!-- study-navigation -->
[English](README.md) · [简体中文](README.zh-CN.md) · [AI and work](../../README.md)

**In the May 2026 first-party API table, the attendants label ranked 16th. Software developers tied for 44th.**

The rank uses published labels. The most common associated task can be performed by people in many different occupations.

[Data](comparison.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/TaskLabels/TaskLabels.html) · [SHA256SUMS](SHA256SUMS)

[Task keys](keys.csv) · [Published shares](global.csv)

## Check the result

Run from this folder with Python 3.10 or later and assertions enabled.

~~~sh
python3 check.py
~~~

Save the HTML file and open it in a browser. Use the language control to switch to Chinese.


---

# The coatroom puzzle

These are labels for requests and tasks. No one’s actual job is observable from these tables. Comparing occupation and task percentages does not reveal which requests contributed to both. A larger label share does not imply greater adoption or greater employment risk.

## Reproduce

Open TaskLabels.html in a browser, offline. Run **python3 check.py** on a clean extraction. This recomputes the 2,758 occupation-by-channel-by-month rows, with a separate SQL check of ranks, maxima and sums. Use **python3 extract.py --fetch** to compare the included extracts with the three full original files (about 310 MB with curl). The source SHA-256 values are embedded in extract.py. File checksums are in SHA256SUMS.

* [Anthropic Economic Index, June 26 release](https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/release_2026_06_26) and [data documentation](https://huggingface.co/datasets/Anthropic/EconomicIndex/blob/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/release_2026_06_26/data_documentation.md). The data describe April and May 2026 separately. Use GLOBAL, global, level zero, metric pct, categories soc_occupation and onet. No pooled API and chat denominator. The first-party API table excludes Claude Code. The Claude.ai table includes chat and Cowork on the indicated plans. Aggregation thresholds suppress some cells. Published zeros are rounded. The [June report](https://www.anthropic.com/research/economic-index-june-2026-report) explicitly distinguishes inferred task labels from a person’s actual occupation.
* global.csv gives data values in percentage points and the original source record number counting the header as 1. keys.csv maps each [O*NET 30.2 task ID](https://www.onetcenter.org/dl_files/database/db_30_2_text.zip) to its full occupation subcode and text. All 9,410 released task rows across four slices map by ID and exact text. Each task ID in the database is unique. Identical text can exist under different IDs. The frequencies in this release do not tell us how a classifier chose between occupations.
* comparison.csv reports basis points, e.g. 135 = 1.35%. Rank is one plus the number of strictly larger published shares. Keep all ties at a cutoff. We select the largest published matching task by share, using the lexicographically last ID to break a tie in the display. Missing task shares remain missing. Do not assume each job share is the sum of released task shares. Both tables use a global denominator for the same channel-month. Category-specific classification and suppression can still affect their relationship.
* summary.json contains arrays giving the size of the selected set, counts meeting the half and nine-tenths comparisons, half with unique task text, and count with no published task or a task more than one basis point larger than the occupation share. For a task share t and occupation share s, both in basis points, require t − 0.5 ≥ (s + 0.5) × cutoff. Also require a positive occupation value and t ≤ s + 1. This allows for rounding to two decimal places in the published percentages. It cannot remove classification error. The top 50 sets have exactly 50 entries and none with missing or inconsistent top-task percentages. Some broader sets do have such cases. Do not interpret a ratio as a fraction of matched individual conversations.
* These are descriptive comparisons across two adjacent months and two related channels. The example was discovered in the same data, without a preregistered hypothesis. The unusually high concentration also occurs among plainly occupational tasks. Concentration alone does not demonstrate a labeling error. This audit is independent of the older employment-exposure measure.

Data adapted from Anthropic Economic Index (MIT, original dataset linked above) and O*NET® 30.2, U.S. Department of Labor, Employment and Training Administration, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Selections, joins, translation, summaries and visualizations are our own. No endorsement is implied.
