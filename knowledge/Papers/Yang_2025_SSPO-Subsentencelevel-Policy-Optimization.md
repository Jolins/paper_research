---
type: paper
title: 'SSPO: Subsentence-level Policy Optimization'
authors:
- Kun Yang
- Zikang Chen
- '[其余作者 uncertain]'
year: 2025
venue: arXiv preprint (2511.04256)
venue_tier: tier_4
url: https://arxiv.org/abs/2511.04256
arxiv_id: '2511.04256'
code_repo: '[uncertain: 论文摘要未披露仓库地址]'
status: extracted
---

## Claim
填补 GRPO (token-level) 与 GSPO (sequence-level) 之间的空缺粒度：提出 **subsentence-level importance ratio**，每个子句内的 token 共享一个 IS weight。论点：(1) GRPO 的 token-level ratio 存在 instability — 单 token ratio 可能极端；(2) GSPO 的 sequence-level ratio 会把极端 token ratio 稀释到整条序列；(3) subsentence 级别是二者之间的折中，既保留部分 token 粒度差异，又避免单 token 极端值。在 Qwen2.5-1.5B/7B-Math 上超过 GRPO (43.01) / GSPO (44.42)，SSPO 达 46.72（5 数据集平均）。7B-Math 在 5 个 baseline 上获最高平均分。

## Research question
GRPO (token-level) 和 GSPO (sequence-level) 之间的 importance ratio 粒度是否存在最优中间点？subsentence 级别能否兼得二者优点？

## Method
SSPO 核心结构：(1) **Subsentence 划分** — 将 response 切为若干子句（具体划分标准 [uncertain: 可能基于标点或语法]）；(2) **Subsentence-level IS weight** — 每个子句内的 token 共享单一 IS ratio，相当于 per-clause 几何平均或其他聚合；(3) **Subsentence-level clipping** — clipping 发生在子句级别而非 token 级别；(4) 保留 GRPO 的 group-relative baseline 与 rule-based reward 框架；(5) 效果上：兼具 GRPO 的 token 级精细度 (single token ratio 不被稀释到整句) 与 GSPO 的稳定性 (极端单 token ratio 被子句内其他 token 稀释，但不被整句稀释)。直接填补 token/sequence 粒度光谱。

## Evidence
- key_contribution: arXiv 2511.04256 Abstract：'computes importance ratios at the subsentence level'
- headline_metric: arXiv 2511.04256 Abstract：'SSPO achieved 46.72 across five datasets, compared to GRPO (43.01) and GSPO (44.42)'
- base_model: arXiv 2511.04256 Abstract：'Qwen2.5-1.5B-Math and Qwen2.5-7B-Math'
- importance_ratio_level: arXiv 2511.04256 Abstract：'strikes a balance' between token-level (GRPO) and sequence-level (GSPO)

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR (rule-based verifiable reward, critic-free)
- base_model: Qwen2.5-Math-1.5B, Qwen2.5-Math-7B

## Sources
- https://arxiv.org/abs/2511.04256
- https://arxiv.org/pdf/2511.04256
- https://huggingface.co/papers/2511.04256
