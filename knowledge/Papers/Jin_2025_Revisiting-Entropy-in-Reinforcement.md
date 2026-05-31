---
type: paper
title: Revisiting Entropy in Reinforcement Learning for Large Reasoning Models
authors:
- Renren Jin
- '[其余 8 位作者 uncertain]'
year: 2025
venue: arXiv preprint (2511.05993)
venue_tier: tier_4
url: https://arxiv.org/abs/2511.05993
arxiv_id: '2511.05993'
code_repo: '[uncertain: 论文摘要未披露仓库]'
status: extracted
---

## Claim
系统分析 RLVR 训练中的 entropy collapse 现象，识别三大影响因素：(1) **Clipping thresholds** — clipping 上下限如何影响 entropy 动态；(2) **Off-policy update 数量** — 每个 rollout 被重复使用的次数；(3) **Data diversity** — 训练 prompt 的多样性。论文提出 **Positive-Advantage Reweighting** 作为新的 entropy 正则方法。同时揭示 entropy collapse 与 calibration miscalibration 的强相关（不是正则化太强，而是策略过度自信）。是 DAPO Clip-Higher 之后 entropy 机制最系统的实证研究。

## Research question
RLVR 训练中为什么 entropy 会崩溃？影响 entropy 动态的主要因素是什么？如何区分 'exploration collapse' 与 'miscalibration' 两种问题？

## Method
本文不是新算法，而是系统 ablation 研究。方法学上：(1) 在固定 base model / 固定 reward 框架下，系统扫描 **clipping thresholds** (上下限)、**off-policy update 次数 per rollout**、**data diversity level** 三大维度；(2) 跟踪 entropy 动态曲线、benchmark 性能、calibration 指标；(3) 分析 entropy collapse 与 miscalibration 的相关性；(4) 提出 **Positive-Advantage Reweighting** — 一种对正 advantage token 按其概率 reweight 的方法，作为 entropy 正则替代。发现：用精心选择的 600 问题训练可与 17000 问题效果相当（数据多样性比数据量更重要）。

## Evidence
- key_contribution: arXiv 2511.05993 Abstract：三大因素 'clipping thresholds / number of off-policy updates / diversity of training data'
- entropy_regularization: arXiv 2511.05993 Abstract：提出 Positive-Advantage Reweighting 方法
- stability_issue_addressed: arXiv 2511.05993 Abstract：分析 entropy 与 response diversity / calibration / performance 的相关性

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR (rule-based verifiable reward)
- base_model: [uncertain: 具体 base model 未在 abstract 披露]

## Sources
- https://arxiv.org/abs/2511.05993
- https://arxiv.org/pdf/2511.05993
- https://huggingface.co/papers/2511.05993
