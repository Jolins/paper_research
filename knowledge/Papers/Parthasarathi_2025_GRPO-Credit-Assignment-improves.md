---
type: paper
title: 'GRPO-λ: Credit Assignment improves LLM Reasoning'
authors:
- Prasanna Parthasarathi
- '[其余作者 uncertain]'
year: 2025
venue: arXiv preprint (2510.00194)
venue_tier: tier_4
url: https://arxiv.org/abs/2510.00194
arxiv_id: '2510.00194'
code_repo: '[uncertain: 论文摘要未披露仓库地址]'
status: extracted
---

## Claim
将经典 RL 的 eligibility trace / λ-return 引入 LLM RL，提供 critic-free 下的长时域 credit assignment。核心创新是一个 **critic-free approximation of temporal-difference error** — 用 token-level log-probabilities 在生成序列后重建 TD error，从而构造 λ-return eligibility trace，无需独立 value network。在 1.5B 至 7B 的 LLaMA-3.1 和 Qwen-2.5 家族上：训练动态改善 30-40%；在 AIME24/Math500/OlympiadMath/MinervaMath/AMC 平均超 GRPO 3+ 点，7B 规模达 4.5 点。把 LLM RL 与经典 RL 的 TD(λ) 算法显式桥接。

## Research question
GRPO 作为 critic-free 算法，如何解决 long-horizon credit assignment 的问题？能否在不引入 value network 的前提下利用经典 RL 的 eligibility trace / λ-return？

## Method
GRPO-λ 核心结构：(1) **Critic-free TD error 近似** — 使用已生成 response 的 token-level log-probabilities 构造 TD error 的代理量，不需要单独的 value network；(2) **λ-return eligibility trace** — 把 TD error 按 λ 加权累积，形成 long-horizon credit assignment 信号；(3) **Token-level advantage** — 每个 token 的 advantage 包含 λ-return 信号而非单一 outcome reward 的 group 归一化；(4) 保留 GRPO 的 group-relative 框架，仅在 advantage 计算层插入 λ-return。这使 critic-free 算法获得过去只有 critic-based 算法 (如 PPO+GAE) 才有的 long-horizon 信用分配能力，是 VinePPO 的反方向——VinePPO 用 MC rollout 估计 value，GRPO-λ 用 TD(λ) 替代 value。

## Evidence
- key_contribution: arXiv 2510.00194 Abstract：'novel critic-free approximation of the temporal-difference error' + 'λ-return with a reformulation of eligibility traces using token-level log-probabilities'
- vs_grpo_delta: arXiv 2510.00194 Abstract：平均比 GRPO 高 3+ 点，7B 达 4.5 点，跨 AIME24/Math500/OlympiadMath/MinervaMath/AMC 5 个 benchmark
- benchmark_suite: arXiv 2510.00194 Abstract 明确列出的 5 个数学 benchmark
- headline_metric: arXiv 2510.00194 Abstract：'30-40% improved performance during RL training'

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR (rule-based verifiable reward, critic-free)
- base_model: LLaMA-3.1 与 Qwen-2.5 家族，覆盖 1.5B 至 7B 参数量（包括 LLaMA-3.1-1.5B/7B/8B 和 Qwen-2.5-1.5B/7B）

## Sources
- https://arxiv.org/abs/2510.00194
- https://arxiv.org/pdf/2510.00194
- https://huggingface.co/papers/2510.00194
