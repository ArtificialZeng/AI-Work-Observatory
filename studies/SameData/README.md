# A ranking moves from 73rd to fourth

<!-- study-navigation -->
[English](README.md) · [简体中文](README.zh-CN.md) · [AI and work](../../README.md)

**Across 756 comparable occupations, the exposure score for software developers went from 28.80% to 68.94% in two published versions.**

The releases revise a measure applied to the same usage period. The 2.65 million jobs in eight newly above-threshold categories are employment weights. The data cannot measure layoffs.

[Data](revisions.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/SameData/SameData.html) · [SHA256SUMS](SHA256SUMS)

[Text comparison](comma_pairs.csv) · [Employment weights](weighted.json)

[Methods, sources and terms](REPRODUCE.md)

## Cross-platform comparison

Across the same 756 SOC codes, Microsoft’s applicability ranking and the revised Anthropic exposure ranking share 13 of the top 50 and 25 of the top 76. The corresponding counts for the prior version are 14 and 22. The apparent direction changes with the cutoff. We use midranks. The measures cover different products, task definitions and observation periods.

[ai_applicability_scores.csv](ai_applicability_scores.csv) · `python3 platforms.py`

Kiran Tomlinson, Sonia Jaffe, Will Wang, Scott Counts and Siddharth Suri. [Working with AI](https://arxiv.org/abs/2507.07935), 2026. [Microsoft source snapshot](https://github.com/microsoft/working-with-ai/tree/550c00c9d1b054ac78b87da3a26165bace334779) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original applicability scores are included unchanged. Rankings and comparisons are derived here.

## Check the result

Run from this folder with Python 3.10 or later and assertions enabled.

~~~sh
python3 audit.py
python3 verify_coverage.py
python3 weights.py
python3 commas.py
~~~

Save the HTML file and open it in a browser. Use the language control to switch to Chinese.

## Where do the two rankings disagree?

About **77%** of squared rank differences between Microsoft and Anthropic remain within broad occupation groups.

Rank the same 756 codes separately for Microsoft applicability and Anthropic exposure, averaging tied ranks. Subtract the mean rank difference in each of 22 two-digit SOC groups. The sum of squared residuals divided by the original sum of squared differences is 76.88% for the March 2026 release and 77.05% for December. Each occupation counts equally. These measures describe different constructs and the comparison does not validate one as a job-loss predictor.

Run from this folder [`python3 within_groups.py`](within_groups.py).
