---
type: paper
title: 'Reinforce-Ada: An Adaptive Sampling Framework under Non-linear RL Objectives'
authors:
- Wei Xiong
- Hanze Dong
- '[其余作者 uncertain]'
year: 2025
venue: arXiv preprint (2510.04996)
venue_tier: tier_4
url: https://arxiv.org/abs/2510.04996
arxiv_id: '2510.04996'
code_repo: https://github.com/RLHFlow/Reinforce-Ada
status: extracted
---

## Claim
提出 Reinforce-Ada — 一个 adaptive sampling 框架：基于 successive elimination 思想在线动态分配推理预算，把更多 rollouts 给难度适中的 prompt（正负样本比接近 1:1），而不是把预算均分给所有 prompt。相对 GRPO 的 uniform sampling 在相同总推理预算下收敛速度最多提升 **2×**，平均高 1-3 Avg@32 点。是 DAPO Dynamic Sampling 的升级版——DAPO 只 skip 全对/全错 group，Reinforce-Ada 主动按难度排序并分配。设计为一个可与 GRPO/PPO 等标准 RL 算法组合的 enhancement layer。

## Research question
在固定推理预算下，如何最优分配每个 prompt 的 rollout 数？按难度动态分配能比均匀分配节省多少计算？

## Method
Reinforce-Ada 核心结构：(1) **Successive elimination 排序** — 在线对 prompt 按采样难度排序，类似 multi-armed bandit 的 arm elimination；(2) **Adaptive rollout 分配** — 把更多 rollouts 给难度适中的 prompt (正负样本比接近 1:1，梯度信号最强)，跳过全对/全错的 prompt (DAPO Dynamic Sampling 已做过)；(3) 不同于 DAPO 的『过采样直到 batch 满足』的简单策略，Reinforce-Ada 有显式的 budget optimization 目标；(4) 作为 'enhancement layer' 架在现有 RL 算法之上，不修改 loss / clipping / advantage 计算。效果：相同总 inference 预算下，收敛速度最多 2× 于 GRPO uniform sampling；平均 benchmark 比 GRPO 高 1-3 个 Avg@32 点。

## Evidence
- key_contribution: arXiv 2510.04996 Abstract：'dynamically allocates inference budgets based on prompt difficulty' + 'recovering lost signals and accelerating convergence by up to 2× while maintaining the same total inference budget'
- headline_metric: arXiv 2510.04996 Abstract：相对 GRPO 收敛速度 up to 2× speedup
- code_repo: arXiv 2510.04996 Abstract：'Code is available at github.com/RLHFlow/Reinforce-Ada'

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR (与 GRPO/PPO 等 critic-free RL 组合)
- base_model: [uncertain: 具体 base model 未在 abstract 披露，可能 Qwen2.5 系列]

## Sources
- https://arxiv.org/abs/2510.04996
- https://arxiv.org/pdf/2510.04996
- https://github.com/RLHFlow/Reinforce-Ada
- https://huggingface.co/papers/2510.04996
