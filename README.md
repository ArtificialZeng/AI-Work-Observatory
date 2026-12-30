# AI and work

[English](README.md) · [简体中文](README.zh-CN.md) · [AI4Science](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/README.md)

## Public data notes

**6 studies · 15 records** · [Research index](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/research/README.md#field-ai-work-observatory)

| Study | One reported finding | Records |
|---|---|---|
| [AI, hiring and job cuts](studies/EmploymentSignals/README.md) | Across the first eleven months of 2025 and 2026, the AI share of announced US job cuts rose from 4.67% to 20.56%. Combining AI with technology and automation raised the corresponding shares to 6.40% and 20.76%. | [155](studies/EmploymentSignals/README.md#r155) · [157](studies/EmploymentSignals/README.md#r157) · [158](studies/EmploymentSignals/README.md#r158) |
| [Coding, office use and customer service](studies/WorkplaceTrials/README.md) | A study of 4,867 developers at three firms estimated a 26.08% increase in completed pull requests per week for developers whose adoption of GitHub Copilot was influenced by access to the tool. A pull request brings a proposed code change into the review process. | [168](studies/WorkplaceTrials/README.md#r168) · [173](studies/WorkplaceTrials/README.md#r173) · [191](studies/WorkplaceTrials/README.md#r191) |
| [How many people use more than one AI assistant?](studies/AssistantReach/README.md) | In 2026, 34% of respondents reported using ChatGPT in the past week and 24% reported using Gemini. The Reuters Institute put weekly use of any generative AI tool at 51% across the same six countries. | [165](studies/AssistantReach/README.md#r165) · [253](studies/AssistantReach/README.md#r253) |
| [Model downloads and academic partnerships](studies/OpenModels/README.md) | Among the ten most downloaded models in each of seven size categories, Qwen took the largest combined share in the four smaller categories. Only two had a Qwen model in first place. The figures come from the May 23, 2026 Hugging Face snapshot in Appendix B of The ATOM Report. | [213](studies/OpenModels/README.md#r213) · [230](studies/OpenModels/README.md#r230) |
| [Enterprise and household AI adoption in Europe](studies/EnterpriseAIAdoption/README.md) | EU enterprise AI adoption reached 19.95% in 2025, driven by text tools and off-the-shelf software; all five manufacturing subsectors saw natural-language generation beat shop-floor processes (3.49%), logistics and robotics stayed near 1%, and compliance barriers doubled. | [275](studies/EnterpriseAIAdoption/README.md#r275) · [316](studies/EnterpriseAIAdoption/README.md#r316) · [335](studies/EnterpriseAIAdoption/README.md#r335) |
| [Creative employment and ICT talent shortages under AI](studies/CreativeAndTechLabor/README.md) | Eurostat cult_emp_sex (2025: 8.886M), CEATL Nov 2026 (1,785 translators), and GESAC Sep 2026 show live-event hiring and main-job headcounts mask lost commissions, rate cuts, and youth entry gaps among 31.6% self-employed (46.3% core creators). Ad agencies (M73.1) shrank first, Germany and 3 Nordics lost jobs, and Dutch ZZP crackdowns cut 136,000. | [486](studies/CreativeAndTechLabor/README.md#r486) · [559](studies/CreativeAndTechLabor/README.md#r559) |

Gemini (Carbon, High) analysed public sources for these notes. The figures have not been independently recalculated for publication. Some records revisit the same data or report results from the cited authors.

## What changes across products?

**6 studies in this section** · Compare disclosed task shares across three products. The same product can also change over time.

| Study | Finding | Evidence |
| --- | --- | --- |
| [Product differences exceeded month-to-month changes](studies/ProductMix/README.md) | Across seven months, the largest within-product distance was **0.222**. The smallest distance between products was **0.487** on published global task shares. | [CSV](studies/ProductMix/evidence/nearestapp_summary.csv) · [Evidence ZIP](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/ProductMix/ProductMix-evidence.zip) |

## What does an occupation label measure?

The studies trace a published percentage back to its release, task, channel and time window. These are aggregate usage and exposure measures. Jobs and users are unobserved.

![AI and work](overview.svg)

## How widely did the same task lead?

| Study | Finding | Evidence |
| --- | --- | --- |
| [Search across countries](studies/SearchWave/README.md) | In June 2026, information search ranked first in **119 of 120** reporting areas on Claude.ai, including ties. Its share in the global table was **5.82%**. | [Data](studies/SearchWave/monthly.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/SearchWave/SearchWave.html) |

## Occupations and task coverage

| Study | Finding | Evidence |
| --- | --- | --- |
| [A ranking moves from 73rd to fourth](studies/SameData/README.md) | Across 756 comparable occupations, the exposure score for software developers went from 28.80% to 68.94% in two published versions. | [Data](studies/SameData/revisions.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/SameData/SameData.html) |
| [One task dominates a protective services label](studies/OneTask/README.md) | For seven months in Claude Code, task 15261 represented 86.7% to 91.0% of the published protective services group share. | [Data](studies/OneTask/guard.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/OneTask/OneTask.html) |
| [Why coatroom attendants ranked ahead of developers](studies/TaskLabels/README.md) | In the May 2026 first-party API table, the attendants label ranked 16th. Software developers tied for 44th. | [Data](studies/TaskLabels/comparison.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/TaskLabels/TaskLabels.html) |
| [Does cumulative coverage persist each month?](studies/Coverage/README.md) | Among 48 newly qualifying occupations with six complete months, 15 met the 25% task threshold in every month and 10 in none. | [Data](studies/Coverage/window.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/Coverage/Coverage.html) |

## What to keep in mind

* **SameData**　The releases revise a measure applied to the same usage period. The 2.65 million jobs in eight newly above-threshold categories are employment weights. The data cannot measure layoffs.
* **OneTask**　The percentages compare published aggregates. Occupational labels cannot tell us who used the product. A separate fixed panel of 86 countries shows a falling top-five share in 15 of 20 overlapping 12-month windows.
* **TaskLabels**　The rank uses published labels. The most common associated task can be performed by people in many different occupations.
* **Coverage**　The six months begin with the first cumulative crossing. New task IDs can accumulate even when monthly coverage falls. Published values can round to zero.

## Additional checks

* [Cross-platform comparison](studies/SameData/README.md) · [CSV](studies/SameData/ai_applicability_scores.csv)
* [Which labels cover debugging?](studies/OneTask/README.md) · [CSV](studies/OneTask/debug_inputs.csv)

* [Did the same tasks persist?](studies/Coverage/README.md)　Of 48 occupations, 15 met the coverage threshold every month. **14** did so with the same set of tasks.

* [Where do the two rankings disagree?](studies/SameData/README.md)　About **77%** of squared rank differences between Microsoft and Anthropic remain within broad occupation groups.

* [How much depends on ties in published task shares?](studies/Coverage/README.md) · [CSV](studies/Coverage/tied_tasks.csv)

## Reproduce offline

Download the [complete repository](https://github.com/ArtificialZeng/AI-Work-Observatory/archive/refs/heads/main.zip) and open the HTML files locally. The following commands run from the repository root with Python 3.10 or later. Each study lists its source versions, optional retrieval steps and checksums.

~~~sh
(cd studies/SameData && python3 audit.py && python3 verify_coverage.py && python3 weights.py && python3 commas.py && python3 within_groups.py)
(cd studies/OneTask && python3 focus.py && python3 verify_groups.py && python3 taskrank.py && python3 reissue.py && python3 fixed.py && python3 geography_windows.py)
(cd studies/TaskLabels && python3 check.py)
(cd studies/Coverage && python3 persist.py && python3 same_tasks.py && python3 tied_tasks.py)
~~~

Independent analysis of public data, with source dates in the study notes. Source credits and data terms appear in the individual studies. The original providers have not endorsed these interpretations.
