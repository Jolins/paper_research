---
type: paper
title: 'GTPO and GRPO-S: Token and Sequence-Level Reward Shaping with Policy Entropy'
authors:
- Hongze Tan
- Zihan Wang
- Jianfei Pan
- Jinghao Lin
- Hao Wang
- Yifan Wu
- Tao Chen
- Zhihang Zheng
- Zhihao Tang
- Haihua Yang
year: 2025
venue: arXiv 2508.04349
venue_tier: tier_4
url: https://arxiv.org/abs/2508.04349
arxiv_id: '2508.04349'
code_repo: '[uncertain: 论文未明确给出 GitHub 仓库链接]'
status: extracted
---

## Claim
指出 GRPO/DAPO 的 '粗粒度信用分配' 缺陷 — 同一 response 内所有 token 共享相同的 outcome reward，忽视了推理过程中关键决策点 (高熵 token) 与常规 token 的差异。提出两个 entropy-aware reward shaping 变体：(1) **GTPO (Group Token Policy Optimization)** 按 token 熵占比重新分配 reward (高熵 token 获更大正向奖励/更严苛惩罚)；(2) **GRPO-S** 按序列平均熵 Ĥ_i 做组内 reward 重分布。在 Qwen2.5-7B/32B base 上 AIME24 从 GRPO 的 46.01 提升到 GTPO 的 64.89 (7B) / 68.91 (32B)，超越 DAPO (54.16) 与 vanilla GRPO。

## Research question
GRPO/DAPO 把 outcome reward 均匀分给 response 所有 token 是否合理？能否用 policy entropy 区分关键推理决策点与常规 token，给关键点更强的学习信号？

## Method
GTPO/GRPO-S 都基于 GRPO 框架，核心修改在 reward 分配：(1) **GTPO 公式**：对成功 response (o_i ∈ O⁺) 的 token t，shaped reward r̃_{i,t}⁺ = α_1·r_i + α_2·(H_{i,t}/Σ_k H_{k,t})·d_t，其中 H 为 token entropy，d_t 为该 step 中成功序列数；对失败 response，用倒数熵 1/H 作为惩罚权重 r̃_{j,t}⁻ = α_1·(-1) + α_2·((1/H_{j,t})/Σ_k(1/H_{n+k,t}))·h_t·(-1)，即高熵失败 token 反而被更轻惩罚 (因为它可能只是探索性试错)，低熵 (高自信) 的失败 token 被重罚。(2) **GRPO-S 公式**：按序列平均熵 Ĥ_i 做 reward shaping，r̂_i⁺ = β_1·r_i + β_2·(Ĥ_i/Σ_k Ĥ_k)·n。默认超参 α_1=β_1=1, α_2=β_2=0.1 (entropy 项权重较小，作为主 reward 的软调制)。底层 PPO clip 为 symmetric (1-ε, 1+ε)，advantage 仍按组内归一化。

## Evidence
- headline_metric: arXiv 2508.04349 v6 实验表：Qwen2.5-7B GTPO AIME24=64.89, GRPO-S=64.76, DAPO Forking=54.16, GRPO=46.01; Qwen2.5-32B GTPO AIME24=68.91, MATH500=85.72
- vs_grpo_delta: arXiv 2508.04349 实验表横向对比，GTPO 相对 vanilla GRPO 在 Qwen2.5-7B AIME24 上 +18.88 点
- advantage_computation: arXiv 2508.04349 §2 公式 r̃_{i,t}⁺ = α_1·r_i + α_2·(H_{i,t}/Σ H)·d_t 为 reward shaping；§2 Prop 2.2/2.3 证明 reward 守恒与渐近一致性
- loss_aggregation: arXiv 2508.04349 GTPO 为 1/Σ|o_k| token-level，GRPO-S 为 1/G sequence-level
- training_steps: arXiv 2508.04349 §实验设置：~210 step 收敛，64 GPUs，global batch 128，group size 16，lr 1e-6
- ablation_dimensions: arXiv 2508.04349 §敏感性分析 Figure 5：β_2 > 0.1 性能下降

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RL-zero / RLVR (pure RL from base model，rule-based verifiable reward + entropy-aware reshaping)
- base_model: Qwen2.5-7B base, Qwen2.5-32B base (与 Dr. GRPO、DAPO 同基座以便横向对比)

## Sources
- https://arxiv.org/abs/2508.04349
- https://arxiv.org/abs/2508.04349v6
- https://arxiv.org/pdf/2508.04349
- https://arxiv.org/html/2508.04349v6
- https://huggingface.co/papers/2508.04349
