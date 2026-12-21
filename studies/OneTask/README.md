# One task dominates a protective services label

<!-- study-navigation -->
[English](README.md) · [简体中文](README.zh-CN.md) · [AI and work](../../README.md)

**For seven months in Claude Code, task 15261 represented 86.7% to 91.0% of the published protective services group share.**

The percentages compare published aggregates. Occupational labels cannot tell us who used the product. A separate fixed panel of 86 countries shows a falling top-five share in 15 of 20 overlapping 12-month windows.

[Data](guard.csv) · [Offline report](https://github.com/ArtificialZeng/AI-Work-Observatory/raw/refs/heads/main/studies/OneTask/OneTask.html) · [SHA256SUMS](SHA256SUMS)

[988 groups](groups.csv) · [Country panel](fixed.csv) · [Channel comparisons](panels.csv)

## Which labels cover debugging?

The software developers label accounts for an estimated 5.36% to 7.48% of code-fix or debugging artifacts in seven global Claude Code months. In October 2026 this estimate is 5.83%, rising to 38.35% for programmers, developers and testers together and 82.28% for the computer and mathematical group. Multiply each label share by its within-label debug rate and divide by the global debug rate. The public values are rounded. Provide the original claude_code.csv as an optional argument to check the extract against its source.

[debug_inputs.csv](debug_inputs.csv) · `python3 debug.py`

## Check the result

Run from this folder with Python 3.10 or later and assertions enabled.

~~~sh
python3 focus.py
python3 verify_groups.py
python3 taskrank.py
python3 reissue.py
python3 fixed.py
python3 geography_windows.py
~~~

Save the HTML file and open it in a browser. Use the language control to switch to Chinese.


---

# One computer task behind a Claude Code occupation label

An independent audit of the Anthropic Economic Index, release 2026-10, v1.0. Retrieved 21 December 2026 UTC. The relevant [release note](https://www.anthropic.com/research/economic-index-data-release-december-2026) was published in December 2026. Open OneTask.html offline and use the language button to switch between English and Chinese.

## Three rows to inspect

In the October 2026 slice of [claude_code.csv](https://huggingface.co/datasets/Anthropic/EconomicIndex/blob/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0/claude_code.csv), counting the header as record 1, inspect these GLOBAL pct records. They can also be found by source_record in claude_code_details.csv.

| Record | Category | Level | Key | Share |
|---|---|---:|---|---:|
| 525057 | onet | 0 | 15261 | 1.56% |
| 614506 | soc_occupation | 0 | 33-3012.00 | 1.56% |
| 619828 | soc_occupation | 1 | 33 | 1.80% |

The first key is a general computer-use task in the [US occupation catalog](https://www.onetonline.org/link/moreinfo/task/15261?j=33-3012.00&r=summary). The second is the Correctional Officers and Jailers label, and the third is the entire Protective Service group. A task with a unique description in O*NET maps to just one occupation in our screen. The [provider's documentation](https://huggingface.co/datasets/Anthropic/EconomicIndex/blob/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0/README.md) explains that occupation shares are derived from classified tasks. Several occupations can share a task, in which case the provider splits its weight. These are classifications of sampled activity. Neither the identities nor the actual occupations of users can be inferred. No individual conversations were accessed.

## Reproduce in an extracted folder

Use Python 3.10+ with assertions enabled. Offline checks need only the standard library.

1. Run **python3 focus.py** to check monthly, geographic, major-group, occupation and field-level results using the extracts. This also invokes audit.py and groups.py. The scripts compare rebuilt outputs to the packaged CSVs.
2. Run **python3 verify_groups.py** to independently verify all 988 major-group cells with SQL window functions. These computations share the raw extracts.
3. Optionally run **python3 reduce.py --fetch** to check all extracts directly against the three original files and O*NET 30.2. This requires curl, network access and about 2.2 GB of downloads. The three original SHA-256 digests and record counts are in the provider's manifest.json. The O*NET ZIP digest and exact source URLs are in reduce.py. A source change fails verification. Do not pass --build when verifying.
4. SHA256SUMS covers every other packaged file. The raw 2 GB downloads are omitted. The spreadsheet projections, headline observations and charts are traceable to guard.csv, panels.csv, groups.csv, monthly.csv, markets.csv and field_check.csv.

## Scope and numerical conventions

* Time windows are April 2024 through October 2026 for Claude.ai, and April through October 2026 for the API and Claude Code. The three files contain 15,168,807, 1,006,430 and 620,255 aggregate records respectively. The sample units differ across products. The API excludes Claude Code. Shares are computed separately for each channel-month. Never add these percentages across channels or infer the volume of requests. The April 2026 samples for the API and Claude Code cover only part of the month.
* Monthly series use a common classifier in v1.0. The publisher identifies multiple changes. For example, background API calls were filtered differently from August, long-running sessions were handled differently from September and chat and Cowork sampling changed in October. April and May 2026 Claude.ai values were reissued. Do not silently splice values from the June release into these series.
* A share in *_shares.csv is in percentage points as published. In derived files _bp and the integer share fields of groups.csv and monthly.csv are in basis points of all sampled activity in that channel and month. 100 basis points = 1%. The ratio divides the task share by its group's share. It is descriptive. Suppression, classifier error, privacy protection and rounding all limit interpretation. Rounding checks address only rounding.
* The task and occupation share match to published precision in all seven Claude Code months. Of 317 comparable metric-month pairs, 299 are identical. Eighteen differ, by up to 0.03 in their native units. These fields are correlated summaries, not independent observations. The only published task ID from this occupation's 27 tasks is 15261. Omitted cells can still contain activity. The top artifact is the largest published artifact field, including the no-artifact category. These are model labels, not inspected content. The estimated remainder in guard.csv holds all other weights fixed and moves the task to an unassigned category. It does not simulate rerunning the classifier.
* For every combination of channel, month and published two-digit occupational group, select the largest published task whose O*NET 30.2 text appears only once in Task Statements.txt. Restrict to counts where the task, occupation and group shares are nested to within one basis point. All 988 meet that check. Break a displayed tie by taking the lexicographically last task ID. Group 37 and group 45 are absent in April 2026 API data, giving 988 published cells of 990 possible. An omitted cell is never filled with zero.
* Count a hit only if the lower rounding endpoint of the task share is at least half the upper endpoint of the group share. For reported values t and g in basis points this requires t − 0.5 ≥ (g + 0.5) / 2. The repeated monthly results concern overlapping sets of labels. They are not 988 independent experiments. As an additional sensitivity, limit the comparison to groups with a displayed share of at least 1%. The examples and comparisons were selected after exploration. Concentration does not prove that the underlying classifications are wrong.
* Rank uses one plus the number of strictly larger published shares. The three-label software check adds the shares for 15-1251.00, 15-1252.00 and 15-1253.00. This choice tests sensitivity to one specific definition of the comparison group. It does not represent all software-related jobs or the software industry. For geography.csv and markets.csv, higher or lower requires a margin greater than one basis point. Close includes ties and touching rounding intervals. Use the published usage-share country universe. US subregions include only areas with a selected label or task. The weight column sums the available reported usage percentages. Missing geography, IP location filtering, rounding and publication thresholds limit comparisons. Country figures are Claude.ai only.

## Additional checks

* **python3 taskrank.py** checks monthly ranks of 15261 among all published Claude Code task IDs including those displayed at 0.00%. It reports the highest individual task by catalog assignment for each of the three software occupations. Only October clears both the programmer and developer maxima, using a gap greater than one basis point. These are comparisons of single tasks.
* **python3 reissue.py** compares the ordering of the attendants and developer labels within each country and month in two Claude.ai releases. Both labels must be observed in both versions and both gaps must exceed one basis point for a reversal. Old and new refer to the [June snapshot](https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/release_2026_06_26) and December v1.0 respectively. For an optional source check run **python3 reissue.py --fetch** to rebuild and compare june_selected.csv from the original June file by digest. Neither missing shares nor near ties count as a reversal.
* **python3 fixed.py** rechecks the 86 countries with usage percentages in every month. fixed.csv gives the sum of published percentages in basis points, the five largest shares as a percentage of the fixed panel, and the sum of squared percentage shares (HHI). The two ex-USA statistics renormalize the remaining 85 countries. In markets.csv published_usage_bp sums only countries with both selected occupation shares. In fixed.csv all_bp sums all countries reporting usage. Neither measures the number of users.

## Attribution

Anthropic, [Economic Index data release 2026-10 v1.0](https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/f2c8dc763ffb71835f6d1a05b76cd4e67351c2a9/v1.0), CC BY. The provider's manifest is reproduced and the tables were selected, joined, translated, compared and visualized. O*NET® 30.2, US Department of Labor, Employment and Training Administration, [source database](https://www.onetcenter.org/dl_files/database/db_30_2_text.zip), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Task metadata were extracted and summarized by the authors. No endorsement is implied.
