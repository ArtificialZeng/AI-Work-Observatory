# Does cumulative coverage persist each month?

<!-- study-navigation -->
[English](README.md) · [简体中文](README.zh-CN.md) · [AI and work](../../README.md)

**Among 48 newly qualifying occupations with six complete months, 15 met the 25% task threshold in every month and 10 in none.**

The six months begin with the first cumulative crossing. New task IDs can accumulate even when monthly coverage falls. Published values can round to zero.

[Data](window.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/Coverage/Coverage.html) · [SHA256SUMS](SHA256SUMS)

[Occupation histories](occupation_path.csv) · [Thresholds](coverage_series.csv)

## Check the result

Run from this folder with Python 3.10 or later and assertions enabled.

~~~sh
python3 persist.py
~~~

Save the HTML file and open it in a browser. Use the language control to switch to Chinese.


---

# Following occupational task coverage over time

Open Coverage.html offline. The language control switches between English and Chinese. All counts are about tasks classified in the global Claude.ai sample. They do not identify users, the number of workers, time saved or automation of specific jobs.

## Reproduce the analysis

Run **python3 persist.py** with Python 3.10 or newer and assertions enabled. Only the standard library is needed. The script compares its reconstructed CSVs byte for byte with those in the archive and checks monthly counts and cumulative crossing dates with SQLite. Both algorithms use the same public data.

For optional full source verification, use **python3 -c "import reduce,sys; sys.argv.append('--fetch'); reduce.onet(); reduce.reduce('claude_ai')"** in the extracted folder with curl installed. This downloads the O*NET archive and approximately 2 GB of Claude.ai aggregates. The input digests are in reduce.py and manifest.json. The catalog and Claude.ai extracts will be checked against the sources. Each source_record counts the CSV header as record one. SHA256SUMS covers every other file in this package.

## Definitions and limitations

* Use the 18,796 task IDs in the US O*NET 30.2 Task Statements table, attached to 923 detailed occupation codes with listed tasks. Keep individual IDs even where task text repeats. The main analysis includes every global, level-zero task ID with a displayed positive share in the given month. A 0.00% row can hide tiny activity. Suppressed rows are not counted. Exclusion does not establish absence of real activity.
* occupation_path.csv lists every occupation, the ceiling of one quarter of its task count, the first month the cumulative union reaches that threshold and the number of qualifying task IDs in each month. Monthly qualification uses only that month. The cumulative union cannot shrink. A run of qualifying months can involve different tasks. Occupations with no cumulative crossing have a blank crossing date.
* window.csv takes newcomers after April 2024, excluding occupations that qualified in that first visible month. A window includes the crossing month and the next h minus one months. An incomplete window is excluded, never treated as failure. The first3, first6 and first12 fields in occupation_path.csv count qualifying months. An empty field marks ineligibility. A numeric zero means eligible with no monthly hits. Window comparisons involve different entry cohorts and do not estimate a causal decay rate.
* coverage_series.csv varies the task cutoff (0, 1 or 2 basis points of all conversation share as displayed) and the occupational cutoff (25% or 50%). The ex15 columns exclude Computer and Mathematical occupations. The six headline endpoints for the main reconstruction round to 4.6%, 10.5%, 7.7%, 8.0%, 1.7% and 0.7% in [Figure 2 and surrounding text](https://www.anthropic.com/research/economic-index-data-release-december-2026). Agreement does not identify the exact original procedure. The follow-up windows are new exploratory comparisons, selected after viewing the data.
* The [provider's documentation](https://huggingface.co/datasets/Anthropic/EconomicIndex/blob/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0/README.md) describes publication thresholds and sampling changes including Cowork entering in April 2026. Explanations for changes in coverage remain unresolved.

## Attribution

[Anthropic Economic Index v1.0](https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0), CC BY. [O*NET® 30.2](https://www.onetcenter.org/dl_files/database/db_30_2_text.zip), US Department of Labor, Employment and Training Administration, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source tables selected, joined, compared, translated and visualized. No endorsement is implied.

## Did the same tasks persist?

Of 48 occupations, 15 met the coverage threshold every month. **14** did so with the same set of tasks.

For the six months starting at the first cumulative crossing, we intersected positive task IDs across all six months. Financial managers needed five of 17 tasks. The monthly counts from March through August 2026 were 5, 6, 6, 6, 5 and 5. Only four appeared every month. Published precision affects visibility. The task labels cannot identify individual users or changes in employment.

Run from this folder [`python3 same_tasks.py`](same_tasks.py).

## How much depends on ties in published task shares?

In April 2024, 42 occupations met the 25% threshold across 979 tasks with a positive displayed share. In October 2026 the figures were 71 and 1,267. What happens if we keep only the highest-ranked **936** tasks each month, the smallest positive task count in the series?

The exact range over all tie choices is **16–42** occupations at the start and **26–71** at the end. These ranges overlap. The shares printed to two decimal places cannot establish the direction under this fixed-count rule. For each occupation the script counts how many tasks are strictly above the cutoff, then assigns all available slots among tied tasks to find the two extremes. The file includes 624 and 468 slots as sensitivity checks. This is a change of definition. The unfiltered counts remain 42 and 71.

[CSV](tied_tasks.csv) · [`python3 tied_tasks.py`](tied_tasks.py)
