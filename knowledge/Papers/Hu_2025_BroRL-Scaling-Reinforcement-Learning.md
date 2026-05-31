---
type: paper
title: 'BroRL: Scaling Reinforcement Learning via Broadened Exploration'
authors:
- Jian Hu
- '[其余 10 位作者 uncertain]'
year: 2025
venue: arXiv preprint (2510.01180)
venue_tier: tier_4
url: https://arxiv.org/abs/2510.01180
arxiv_id: '2510.01180'
code_repo: '[uncertain: 论文摘要未披露仓库]'
status: extracted
---

## Claim
实证验证 'scaling via rollout breadth' 比 'scaling via training steps' 更有效：把每个 prompt 的 rollout 从常规 16 扩到 **hundreds (512)**，在已饱和的 ProRL 1.5B 模型上（~3k steps 后 plateau）继续获得显著提升。达到 1.5B 模型跨 benchmark 的 SOTA。论文从经济学角度论证：更多 rollouts 使阶段从 memory-bound 转为 compute-bound，反而节省整体算力。是对 'RL 训练瓶颈 = step 数' 这一默认假设的挑战。与 DAPO Dynamic Sampling / Reinforce-Ada 的 adaptive 路线形成对照，Bro RL 走 'brute-force scale' 路线。

## Research question
当 RL 训练达到 scaling plateau (ProRL 3k step 后)，继续提升应该通过增加 training steps 还是增加 rollouts per prompt？512 vs 16 rollouts 的具体 tradeoff？

## Method
BroRL 核心方法：(1) **Rollout scaling from 16 to 512** — 每个 prompt 生成数百条 response 而非常规几十条；(2) **Broadened exploration** — 更多 rollouts 提供更高概率观察到 rare successful trajectory，突破 collapse；(3) **Memory-bound → compute-bound shift** — 扩 rollouts 会让训练阶段从 memory 受限 (因要存多条 trajectory) 变成 compute 受限 (因要跑多次 forward)，后者在现代 GPU 上反而更经济；(4) 具体证明点：在 ProRL (1.5B 模型的 scaling run) 已饱和 ~3k step 的情况下，BroRL 继续显著改进，打破 plateau，达到 1.5B 跨 benchmark SOTA。保留 GRPO/PPO 的标准 loss 框架，只改 rollout 数；作为 enhancement 可与任何 RL 算法组合。

## Evidence
- key_contribution: arXiv 2510.01180 Abstract：'increasing number of rollouts per example to hundreds to exhaustively Broaden exploration' + '1.5B parameter model state-of-the-art results'
- sampling_strategy: arXiv 2510.01180 Abstract：rollouts per prompt 从 16 扩到 hundreds (含 512 的 ablation setting)
- stability_issue_addressed: arXiv 2510.01180 Abstract：解决 ProRL ~3k step plateau

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR (rule-based verifiable reward)
- base_model: 1.5B 模型 (ProRL 对应的 1.5B base model scaling run)

## Sources
- https://arxiv.org/abs/2510.01180
- https://arxiv.org/pdf/2510.01180
- https://huggingface.co/papers/2510.01180
