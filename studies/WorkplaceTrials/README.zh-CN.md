# 编程、办公与客服试验

[English](README.md) · [简体中文](README.zh-CN.md) · [AI 与工作](../../README.zh-CN.md) · [双语清单 CSV](records.csv)

> 这些记录由 Gemini（Carbon，High）依据公开资料整理，发布时未独立复算。部分记录使用同一批数据，或转述所引文献的研究结果。

- [168 · AI 编程试验报告的 26.08% 增幅，哪家企业影响最大？](#r168)
- [173 · 英国内政部 Copilot 试点周活跃率达八成，能说明员工每周使用多少次吗？](#r173)
- [191 · 淘宝客服试验中，AI 先接手的对话有多少转给了人工？](#r191)

<a id="r168"></a>

## 168 · AI 编程试验报告的 26.08% 增幅，哪家企业影响最大？

一项涉及三家企业、4,867 名开发者的研究估计，对那些因获准使用 GitHub Copilot 而开始采用它的人，每周完成的代码合并请求数增加了 **26.08%**。合并请求是开发者提交代码变更、供团队评审的工作记录。它的数量无法直接说明节省了多少工时或用户收到了多少新功能。

微软占样本人数的 31.25%，在合并估计中占 63.91% 的权重。人数最多的匿名企业占样本的 62.26%，权重为 5.83%。研究人员给估计更精确的试验分配了更高权重。

### 三个估计回答了不同问题

| 估计对象 | 企业与观察期 | 增幅估计 | 标准误（百分点） |
|---|---|---:|---:|
| 采用工具的影响，侧重两组采用率差距较大的周 | 三家企业，完整观察期 | +26.08% | 10.30 |
| 采用工具的影响，取消上述按周加权 | 三家企业，完整观察期 | +18.73% | 15.10 |
| 获得使用权限的影响，含没有启用的人 | 微软前 29 周、埃森哲前 21 周 | +4.66% | 3.56 |

试验初期，一部分获准使用的人尚未启用工具。到了后期，对照组也陆续获得权限。作者因此更重视两组采用率相差较大的时期。第三行同时改变了研究问题、企业范围和观察期，论文没有给出最大样本企业的对应结果。

表中只有第一行在 5% 显著性水平下能排除零。另两行的估计不够精确，无法据此认定没有效果。换成代码构建次数，三种方法都显示显著增加，但构建次数增加也可能来自更多次尝试。

### Sources · 数据定位

[Cui et al., The Effects of Generative AI on High-Skilled Work](https://www.mertdemirer.com/Papers/Demirer_AI_productivity.pdf), June 2025 working paper. Tables 2–3, PDF pp. 7 and 12 · Footnote 18, p. 12 · Table 5, p. 25 · Table 9, p. 35.

The reference for each percentage effect is the pre-trial weekly mean for the control group. Gemini derived the pooling weights from the reported standard errors. 百分比以各企业试验前对照组每人每周的平均完成量为基准。Gemini 根据论文所列标准误推算了企业权重。

---

<a id="r173"></a>

## 173 · 英国内政部 Copilot 试点周活跃率达八成，能说明员工每周使用多少次吗？

英国内政部报告，截至 2025 年 12 月 14 日的一周，已部署的 Microsoft 365 Copilot 许可证中有 **80%** 达到活跃标准。一周内发出一次初始提示词，就计入周活跃。

报告另按连续四周的使用频率分档。假设一位员工每个工作日都提问一次，他每周都会计入活跃用户，但仍达不到每周至少十次的使用门槛。

| 指标 | 使用门槛 | 报告所列比例和时期 |
|---|---|---|
| 周活跃 | 一周至少一次操作 | 截至 12 月 14 日当周为 80% |
| Habitual 档 | 连续四周每周至少十次操作，Power 另列 | 12 月为 21% |
| Power 档 | 连续四周每周至少五十次操作 | 近三个月约为 3% |

**更正说明**　前稿把两个频率档位的比例相加。报告给出的是一个档位在 12 月的占比，以及另一个档位近三个月的大致水平，因此已撤回合计数。试点中的部署规模也有变化，无法用这些比例确定精确人数、留存率或节省的工作时间。

### Source · 来源

[UK Home Office, M365 Copilot evaluation report](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-evaluation-report), section 3.1, figures 1–2, Annex A table 3 and footnote 1.

---

<a id="r191"></a>

## 191 · 淘宝客服试验中，AI 先接手的对话有多少转给了人工？

2024 年 8 月，为期 17 天的试验期间，实验组有 11,069 次会话由 AI 先接待。其中 **7,195 次由人工接管**。大部分转接由系统自动触发，也有客服人员主动介入。因此，不能把转人工比例当作 AI 失败率。

研究人员将 647 名客服随机分组。把实验组、对照组和干预前的记录都算在内，全部 680,676 次会话中有 39,432 次符合 AI 处理条件，占 5.8%。转人工率的分母仅包括干预期间实验组实际交给 AI 的会话。

| Outcome · 处理流程 | Chats · 会话数 | Share · 占比 |
|---|---:|---:|
| Automatic transfer for a technical reason · 技术条件触发转接 | 4,879 | 44.1% |
| Automatic transfer based on customer sentiment · 系统根据顾客情绪转接 | 954 | 8.6% |
| Staff member intervened · 人工主动接管 | 1,362 | 12.3% |
| No handoff · 未转人工 | 3,874 | 35.0% |

**顾客是否会再次联系？**
在符合 AI 处理条件的会话中，按每名客服每天汇总，七日再联系率估计上升 2.3 个百分点。按每名客服每小时汇总，估计上升 2.5 个百分点。只有后者达到 5% 显著性水平。两个估计很接近，不能由此断定两者有显著差异。试验期间绩效激励也有调整，难以单独确定 AI 的作用。

### Sources · 来源

[Agentic AI and Human-in-the-Loop Interventions, Alibaba customer service field experiment](https://arxiv.org/pdf/2605.14830), sections 3–5, Tables 3, 5 and A4, PDF pp. 8, 11, 13–15, 24–25 and 33.
