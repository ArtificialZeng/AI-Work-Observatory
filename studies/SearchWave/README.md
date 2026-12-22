# When information search came first

[中文](README.zh-CN.md) · [Interactive report](SearchWave.html) · [Monthly counts](monthly.csv) · [Area-by-month margins](area_month.csv)

In June 2026, the information-search task led the published Claude.ai task rankings in 119 of 120 reporting countries and territories. In the separate global table its share was 5.82%. A task can lead in many places with a small share when the remaining use spans many other tasks.

| Test in June | First including ties | Sole leader | Lead ≥ 1 percentage point |
| --- | ---: | ---: | ---: |
| All 120 areas | 119 | 113 | 78 |
| Same 114 areas, January through October | 113 | 109 | 74 |
| 54 areas reporting at least 100 labels | 54 | 54 | 40 |

In the fixed panel, the label came first in 18 places in January, 113 in June, 73 in September and 104 in October. Zambia was the June exception, at 3.21% versus the top task's 3.85%. Across all 31 months from April 2024 to October 2026, June 2026 had the highest share of reporting areas with one common first-place task. The task and month were identified retrospectively.

## Scope and correction

- We used the **country and global** rows of the pinned [Claude.ai CSV](https://huggingface.co/datasets/Anthropic/EconomicIndex/blob/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0/claude_ai.csv) in the [December release](https://www.anthropic.com/research/economic-index-data-release-december-2026). The selected rows have category onet, hierarchy level 0 and metric pct. ID 16221 covers searching electronic or manual information sources. It cannot identify a web search action. No conclusions about individual users, other products, employment effects or causes follow.
- Our earlier working file retained only five **local** IDs for an unrelated comparison. We withdraw regional rankings from that extract. Using all 585,933 national rows and 81,448 global rows, a local leader matches a global leader in 2,369 of 3,553 area-months (66.68%). Restricting both to shared labels gives 2,378 matches. The [audit](leaders.csv) counts any tie overlap. Fractional credit divides overlap by the product of the numbers tied. The [month-to-month comparison](persist.csv) uses at least three codes present in all four lists with positive maxima.
- Published shares are rounded and subject to sampling, classification and reporting limits. A missing task counts as no observed lead, with its share left blank. The denominator includes every area with at least one published task in the selected month. The matched sample requires ten observed months. In the CSV files, 100 basis points equal one percentage point.

## Reproduce

Use Python 3.11 or later. The first three commands work offline using the included aggregate data. The optional independent SQL check reads the original CSV, requires DuckDB, verifies the provider's hash, compares every extracted row and calculates the monthly leaders again.

```sh
python3 wave.py
python3 auditfull.py
python3 makepage.py
python3 direct.py /path/to/claude_ai.csv
```

For a fresh extract, put the original CSV next to the manifest and run `python3 extract.py claude_ai.csv`. The compressed bytes may have a different timestamp. The SQL check compares rows.

Source © Anthropic, [Economic Index 2026-10 v1.0](https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0), [CC BY](https://creativecommons.org/licenses/by/4.0/). Retrieved 21 December 2026 UTC. This independent analysis extracts aggregates, converts units, calculates rankings and adds translations.

## Comparison across products

From April to October 2026, information search led every global monthly table for Claude.ai and the first-party API. For Claude Code it came first only in August and October and ranked third in June. [All 21 rankings](products.csv) are calculated within products, which use different units. Run `python3 products.py` with the included aggregates.

Among 116 areas reporting in January and June, 97 moved from below first to first or tied first. In 96 of these, the search share rose. In 68, its June share equalled or beat January’s highest other share. Run `python3 switch.py` for the [two-month comparison](changes.csv). The competitor can change between months. This arithmetic holds one share fixed and does not model substitution.
