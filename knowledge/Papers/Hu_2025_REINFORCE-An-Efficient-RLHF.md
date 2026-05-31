---
type: paper
title: 'REINFORCE++: An Efficient RLHF Algorithm with Robustness to Both Prompt and
  Reward Models'
authors:
- Jian Hu
- Jason Klein Liu
- Haotian Xu
- Wei Shen
year: 2025
venue: arXiv preprint (2501.03262)
venue_tier: tier_4
url: https://arxiv.org/abs/2501.03262
arxiv_id: '2501.03262'
code_repo: https://github.com/OpenRLHF/OpenRLHF
status: extracted
---

## Claim
提出 critic-free 的 REINFORCE++ 家族，核心创新是 global advantage normalization（跨整个训练 batch 归一化，而非 GRPO/RLOO 的 per-prompt 分组归一化）。作者论证 group-level 归一化是有偏估计且容易在单 prompt 上过拟合/reward hacking，而 batch-level 归一化在 batch size 足够大时为无偏估计，从而提升训练稳定性与对 prompt 集/奖励模型的鲁棒性。同时提供 REINFORCE++（k≥1，单样本也适用）与 REINFORCE++ w/ baseline（k>1，结合 group mean baseline 后再做 batch 归一化）两个变体，覆盖通用 RLHF 与长 CoT 推理两类场景。

## Research question
能否在去除 critic 网络的前提下，通过把优势归一化从 per-prompt (局部) 升级为 per-batch (全局)，获得比 GRPO/RLOO 更稳定、对奖励模型和 prompt 分布更鲁棒的 RLHF 算法，同时计算开销显著低于 PPO？

## Method
REINFORCE++ 在 PPO 风格的 clipped surrogate loss 上去除 critic 网络，用 batch-level 归一化后的 return 作为 baseline。对每个 token 位置 t，先按 token 级 KL 惩罚对 outcome reward 做折扣构造 per-token return，然后对整个训练 batch 的 (prompt, token) 对做 z-score 归一化得到 advantage：A_norm = (A - mean_batch(A)) / std_batch(A)。REINFORCE++ 支持 k≥1 采样（包括 k=1 纯 REINFORCE 情形）；REINFORCE++ w/ baseline 变体在 k>1 时先减去 group-level 均值再做 batch-level 归一化，兼顾局部方差消除与全局无偏。相对 GRPO 的核心区别在于把 per-prompt (mean-std) 归一化换成 per-batch z-score，避免了因 group 内样本过少导致的估计偏差与过拟合。

## Evidence
- title: arXiv abs page v7 (最新版本标题)
- authors: arXiv abs page v7 author list
- key_contribution: arXiv v5 HTML §1 Introduction + v7 abstract
- advantage_computation: arXiv v5 HTML §3 Method, Eqs. 8-10（global normalization 公式）
- importance_ratio_level: arXiv v5 HTML §3, s_t(θ) 公式为 token-level ratio
- clip_strategy: arXiv v5 HTML §3, Eq. 1 PPO clipping objective
- kl_handling: arXiv v5 HTML §3, KL(t) 公式，β=0.001，KL 累加进 return
- critic_used: arXiv v5 HTML §3 明确移除 critic
- sampling_strategy: arXiv v5 HTML §3 variant 设计：k=1 for REINFORCE++, k>1 for baseline 变体（默认 k=8）
- headline_metric: arXiv v5 HTML Tables 1/2/3/4, Figures 2/3/4 (OOD avg, AIME 过拟合对比, 数学 Pass@8)
- vs_grpo_delta: arXiv v5 HTML Table 2 (OOD +1.99pp), Table 4 (AIME +2.08pp), Figure 4 (Logic-RL +6.4pp), Table 3 (generalization gap)
- compute_cost: arXiv v1 HTML Table 2, 训练时间 42h vs PPO 60h
- stability_issue_addressed: arXiv v5 HTML Figure 2 显示 GRPO KL 爆炸、REINFORCE++ 曲线平缓
- code_repo: arXiv v5 footer + OpenRLHF README

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLHF（同时覆盖 Bradley-Terry 人类偏好 reward model 的通用对齐，与 rule-based verifiable reward 的长 CoT 数学推理）
- base_model: Llama-3-8B（SFT 初始化，通用 RLHF 实验）; Qwen2.5-7B / Qwen2.5-Math-7B-Base（数学与长 CoT 实验）

## Sources
- https://arxiv.org/abs/2501.03262
- https://arxiv.org/abs/2501.03262v7
- https://arxiv.org/html/2501.03262v1
- https://arxiv.org/html/2501.03262v5
- https://arxiv.org/pdf/2501.03262
- https://github.com/OpenRLHF/OpenRLHF
- https://huggingface.co/papers/2501.03262
