---
type: paper
title: 'Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language
  Robotic Manipulation'
authors:
- Yevgen Chebotar
- Quan Vuong
- Karol Hausman
- Google Robotics Team
year: 2023
venue: CoRL 2023
venue_tier: tier_1
url: https://arxiv.org/abs/2309.10150
arxiv_id: '2309.10150'
status: extracted
---

## Claim
把 Transformer 与离散化 Q-learning 结合，使大规模离线机器人数据可用于 value-based manipulation policy 学习。

## Research question
能否在真实机器人离线数据上扩展 Q-learning，同时利用视觉语言条件完成多任务操作？

## Method
Q-Transformer 将动作维度离散化为 bins，并用 transformer 表示 Q 函数，从大规模离线数据中学习动作选择。它是 VLA 时代之前少数面向真实机器人视觉语言操作的可扩展离线 RL 方法。

## Evidence
- 论文报告在真实机器人操作评测中相对 BC 和 prior offline RL baselines 提升成功率；具体数值见 CoRL/arXiv 实验表。
- venue: https://arxiv.org/abs/2309.10150
- method_summary: https://arxiv.org/abs/2309.10150
- metrics: https://arxiv.org/abs/2309.10150
- code_repo: https://arxiv.org/abs/2309.10150

## Strengths
(待填写)

## Limitation
动作离散化和 Q 值估计对动作维度/精度敏感；需要大规模离线数据。

## Key fields
- learning_paradigm: offline RL / value-based RL
- action_space: discretized action bins
- observation_space: RGB, language, proprioception
- embodiment_type: robot arm
- task_type: manipulation
- base_model: Transformer Q-network
- model_role: policy / critic

## Sources
- https://arxiv.org/abs/2309.10150
