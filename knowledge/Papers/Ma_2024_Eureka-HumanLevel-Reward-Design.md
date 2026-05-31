---
type: paper
title: 'Eureka: Human-Level Reward Design via Coding Large Language Models'
authors:
- Yecheng Jason Ma
- William Liang
- Guanzhi Wang
- De-An Huang
- Osbert Bastani
- Dinesh Jayaraman
- Yuke Zhu
- Linxi Fan
- Anima Anandkumar
year: 2024
venue: ICLR 2024
venue_tier: tier_1
url: https://openreview.net/forum?id=IEduRUO55F
arxiv_id: '2310.12931'
code_repo: https://github.com/eureka-research/Eureka
status: extracted
---

## Claim
让 LLM 生成 reward code，并通过 evolutionary search/reflection 迭代奖励，使 RL 在大量任务上达到或超过人类设计奖励。

## Research question
编码型大语言模型能否自动设计高质量奖励函数，从而降低机器人 RL 的 reward engineering 成本？

## Method
Eureka 使用 GPT-4 等代码模型根据任务描述生成 reward function，在仿真中训练策略并用反馈迭代改写 reward。它把 LLM 作为 reward proposal/search engine，而低层技能仍由 RL 优化得到。

## Evidence
- 论文报告在多个任务中 LLM 生成奖励可达到 human-level，且在多数任务上超过专家手写 reward；具体任务成功率见 ICLR 原文。
- venue: https://openreview.net/forum?id=IEduRUO55F
- method_summary: https://openreview.net/forum?id=IEduRUO55F
- metrics: https://openreview.net/forum?id=IEduRUO55F
- code_repo: https://github.com/eureka-research/Eureka

## Strengths
(待填写)

## Limitation
依赖可执行模拟器和可观测状态变量；真实机器人 reward transfer 仍需额外验证。

## Key fields
- learning_paradigm: online RL + LLM reward synthesis
- action_space: continuous control
- observation_space: simulator state, proprioception
- embodiment_type: dexterous hand / quadruped / robot arm
- task_type: manipulation / locomotion
- base_model: GPT-4 / code LLM
- model_role: reward_model / critic

## Sources
- https://openreview.net/forum?id=IEduRUO55F
- https://eureka-research.github.io/
- https://github.com/eureka-research/Eureka
