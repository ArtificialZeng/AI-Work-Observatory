# Coding, office use and customer service

[English](README.md) · [简体中文](README.zh-CN.md) · [AI and work](../../README.md) · [Bilingual CSV](records.csv)

> Gemini (Carbon, High) analysed public sources for these notes. The figures have not been independently recalculated for publication. Some records revisit the same data or report results from the cited authors.

- [168 · What the 26% gain in a Copilot trial measured](#r168)
- [173 · What an 80% weekly activity rate meant in a UK government Copilot trial](#r173)
- [191 · People took over 65% of chats initially routed to AI in a Taobao trial](#r191)

<a id="r168"></a>

## 168 · What the 26% gain in a Copilot trial measured

A study of 4,867 developers at three firms estimated a **26.08% increase in completed pull requests per week** for developers whose adoption of GitHub Copilot was influenced by access to the tool. A pull request brings a proposed code change into the review process. The count alone cannot show how much time developers saved or what reached customers.

Microsoft accounted for 31.25% of developers and 63.91% of the weight in the pooled estimate. The largest employer by sample size, an unnamed company, accounted for 62.26% of developers and 5.83% of the weight. The researchers gave more precise estimates more weight.

### Three estimates answer different questions

| What was estimated | Firms and window | Change | Standard error, percentage points |
|---|---|---:|---:|
| Adoption, giving more weight to weeks when uptake differed most between groups | All three, full period | +26.08% | 10.30 |
| Adoption, without that extra weighting by week | All three, full period | +18.73% | 15.10 |
| Assignment to receive access, including those who never used it | Microsoft, first 29 weeks and Accenture, first 21 weeks | +4.66% | 3.56 |

Uptake initially lagged and the comparison groups later gained access. The authors therefore emphasised weeks when the groups differed more in their use of Copilot. The third estimate changes the question, the sample and the time window. The paper gives no corresponding access estimate for the largest employer.

Only the first estimate in this table was statistically distinguishable from zero at the 5% level. The other results are too imprecise to establish no effect. Build counts rose significantly under all three approaches, although more builds can also reflect more attempts.

### Sources · 数据定位

[Cui et al., The Effects of Generative AI on High-Skilled Work](https://www.mertdemirer.com/Papers/Demirer_AI_productivity.pdf), June 2025 working paper. Tables 2–3, PDF pp. 7 and 12 · Footnote 18, p. 12 · Table 5, p. 25 · Table 9, p. 35.

The reference for each percentage effect is the pre-trial weekly mean for the control group. Gemini derived the pooling weights from the reported standard errors. 百分比以各企业试验前对照组每人每周的平均完成量为基准。Gemini 根据论文所列标准误推算了企业权重。

---

<a id="r173"></a>

## 173 · What an 80% weekly activity rate meant in a UK government Copilot trial

The UK Home Office reported that **80%** of deployed Microsoft 365 Copilot licences were active in the week ending 14 December 2025. Sending a single initial prompt was enough to qualify.

The department also looked at how often people used Copilot across four consecutive weeks. Someone who sent one prompt every working day would count as active each week and still fall short of the ten prompts per week required for the Habitual category.

| Measure | Activity threshold | Reported share and period |
|---|---|---|
| Weekly active | At least one action during the week | 80% in the week ending 14 December |
| Habitual tier | At least ten actions each week for four weeks, with Power reported separately | 21% in December |
| Power tier | At least fifty actions each week for four weeks | About 3% over the last three months |

**Correction.** An earlier draft added the two frequency categories. The report gives a December observation for one and a three-month description for the other. We withdrew the combined figure. The number of licences in use also changed over the trial, so these percentages cannot establish an exact headcount, a retention rate or the amount of time saved.

### Source · 来源

[UK Home Office, M365 Copilot evaluation report](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-evaluation-report), section 3.1, figures 1–2, Annex A table 3 and footnote 1.

---

<a id="r191"></a>

## 191 · People took over 65% of chats initially routed to AI in a Taobao trial

During a 17-day trial in August 2024, an AI system began handling 11,069 customer service chats for staff in the treatment group. A human took over **7,195 of those chats**. Most transfers followed automatic rules. Staff also intervened on their own initiative.

The researchers randomly assigned 647 customer service workers to two groups. Across both groups and the periods before and during the trial, 39,432 of 680,676 chats qualified for AI handling. That 5.8% describes eligibility across the study. The 65% handoff rate covers only chats that the AI actually started in the treatment group.

| Outcome · 处理流程 | Chats · 会话数 | Share · 占比 |
|---|---:|---:|
| Automatic transfer for a technical reason · 技术条件触发转接 | 4,879 | 44.1% |
| Automatic transfer based on customer sentiment · 系统根据顾客情绪转接 | 954 | 8.6% |
| Staff member intervened · 人工主动接管 | 1,362 | 12.3% |
| No handoff · 未转人工 | 3,874 | 35.0% |

**Did customers contact support again?**
For eligible chats, the estimated change in the seven-day repeat contact rate was +2.3 percentage points when the researchers grouped records by worker and day, and +2.5 points by worker and hour. Only the hourly result met the 5% significance threshold. The estimates are close, and the difference in significance does not establish a difference between them. Performance incentives changed alongside the AI rollout, limiting what the trial can attribute to AI alone.

### Sources · 来源

[Agentic AI and Human-in-the-Loop Interventions, Alibaba customer service field experiment](https://arxiv.org/pdf/2605.14830), sections 3–5, Tables 3, 5 and A4, PDF pp. 8, 11, 13–15, 24–25 and 33.
