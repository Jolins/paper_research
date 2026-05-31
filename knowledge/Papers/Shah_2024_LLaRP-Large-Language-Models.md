---
type: paper
title: 'LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks'
authors:
- Dhruv Shah
- Błażej Osiński
- Brian Ichter
- Sergey Levine
- LLaRP Team
year: 2024
venue: ICLR 2024
venue_tier: tier_1
url: https://arxiv.org/abs/2310.17722
arxiv_id: '2310.17722'
status: extracted
---

## Claim
通过 RL 将 LLM 适配为可泛化具身策略，强调 LLM 可直接承担 policy 而不只是高层 planner。

## Research question
LLM 的语言与任务先验能否通过强化学习转化为 embodied policy 的泛化能力？

## Method
LLaRP 将 LLM 置于具身任务决策循环中，用强化学习微调其策略输出，使模型在语言描述任务上学习可执行行为。它连接 LLM planning 与 RL policy learning。

## Evidence
- 论文报告 LLM policy 经 RL 后在多种 embodied tasks 上泛化优于非 RL 或非 LLM baseline；具体指标见 ICLR/arXiv。
- venue: https://arxiv.org/abs/2310.17722
- method_summary: https://arxiv.org/abs/2310.17722
- metrics: https://arxiv.org/abs/2310.17722
- code_repo: https://arxiv.org/abs/2310.17722

## Strengths
(待填写)

## Limitation
低层控制通常依赖离散/抽象动作空间；与真实机器人连续控制仍有差距。

## Key fields
- learning_paradigm: reinforcement learning fine-tuning of LLM policy
- action_space: discrete high-level embodied actions
- observation_space: language, visual/semantic state [uncertain]
- embodiment_type: embodied agent / mobile robot
- task_type: navigation / embodied_reasoning
- base_model: LLM
- model_role: policy

## Sources
- https://arxiv.org/abs/2310.17722
