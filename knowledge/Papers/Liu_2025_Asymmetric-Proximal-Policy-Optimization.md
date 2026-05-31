---
type: paper
title: 'Asymmetric Proximal Policy Optimization (AsyPPO): Mini-critics Boost LLM Reasoning'
authors:
- Jiacai Liu
- Johan Obando-Ceron
- '[其余作者 uncertain]'
year: 2025
venue: arXiv preprint (2510.01656)
venue_tier: tier_4
url: https://arxiv.org/abs/2510.01656
arxiv_id: '2510.01656'
code_repo: '[uncertain: 论文摘要未披露仓库地址]'
status: extracted
---

## Claim
正面挑战 'critic-free 已胜' 的主流叙事：提出 Asymmetric PPO (AsyPPO)，用**一组轻量 mini-critics** (各自训练在 disjoint prompt shards) 替代传统单一大 critic。通过 inter-critic uncertainty 双重作用：(1) 在 critics agree 处 mask advantage（低学习信号）；(2) 过滤 high-divergence state 的 entropy 正则。仅用 5000 开源样本训练：Qwen3-4B-Base 相对经典 PPO +6%；Qwen3-8B / 14B ~+3%；同步超过 GRPO。是对 Dr. GRPO / VAPO 的 critic 争论的第三条路线——不是抛弃 critic，也不是加回重型 critic，而是 'lightweight ensemble'。

## Research question
在 LLM 规模下如何保留 value function 的 credit assignment 能力，同时克服 'conventional value functions 计算昂贵' 的问题？单一 critic 是否可以被 disjoint-shard mini-critic 集成替代？

## Method
AsyPPO 核心结构：(1) **Mini-critics ensemble** — 不训练一个大 critic，而是训练 N 个轻量 critic，每个 critic 只看 disjoint prompt shard 的数据，鼓励多样性；(2) **Inter-critic uncertainty utilization** — 当多个 critic 的 value 预测低分歧时，表示 advantage 已充分学习，mask 该 advantage 以减少 overupdate；当高分歧时，表示 value 估计不可靠，从 entropy regularization 中过滤该 state 以抑制盲目探索；(3) **Asymmetric PPO loss** — 正负 advantage 的处理不对称（论文 title 'asymmetric' 来源）。claim: 5000 样本级的极小规模训练即可超越 PPO 与 GRPO，证明 value estimation 在 LLM RL 中未死亡，只是需要新的架构（ensemble 而非 single）。

## Evidence
- key_contribution: arXiv 2510.01656 Abstract：'set of lightweight mini-critics, each trained on disjoint prompt shards'
- critic_used: arXiv 2510.01656 Abstract：明确 'restores critics role' 并引入 ensemble critic 设计
- vs_grpo_delta: arXiv 2510.01656 Abstract：Qwen3-4B-Base +6% vs PPO, Qwen3-8B/14B-Base ~+3% vs PPO
- training_steps: arXiv 2510.01656 Abstract：'only 5,000 open-source samples'

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR (rule-based verifiable reward + critic-augmented policy)
- base_model: Qwen3-4B-Base, Qwen3-8B-Base, Qwen3-14B-Base

## Sources
- https://arxiv.org/abs/2510.01656
- https://arxiv.org/pdf/2510.01656
- https://huggingface.co/papers/2510.01656
