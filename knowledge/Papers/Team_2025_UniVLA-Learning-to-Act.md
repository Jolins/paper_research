---
type: paper
title: 'UniVLA: Learning to Act Anywhere with Task-centric Latent Actions'
authors:
- UniVLA Team
year: 2025
venue: RSS 2025
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss21/p014.html
arxiv_id: '2505.06111'
status: extracted
---

## Claim
提出 task-centric latent actions，把不同机器人动作映射到共享任务动作空间，提升 VLA 跨 embodiment 泛化。

## Research question
能否用 latent action 作为中间层，减少机器人本体差异对通用策略学习的干扰？

## Method
UniVLA 将低层机器人动作抽象为任务中心 latent actions，使模型学习更接近任务语义的行动接口。它面向跨 embodiment 和跨场景行动能力，而非单一硬件控制器。

## Evidence
- RSS 摘要报告 UniVLA 在多仿真和真实世界 benchmark 上用少于 1/20 的训练计算达到 SOTA，并在真实任务上相对 OpenVLA 提升约 20%。
- venue: https://www.roboticsproceedings.org/rss21/p014.html
- method_summary: https://www.roboticsproceedings.org/rss21/p014.html
- metrics: https://www.roboticsproceedings.org/rss21/p014.html
- code_repo: https://arxiv.org/abs/2505.06111

## Strengths
(待填写)

## Limitation
latent action 的可解释性和跨机器人动作映射质量仍是关键风险。

## Key fields
- learning_paradigm: VLA pretraining + latent action representation learning
- action_space: task-centric latent actions mapped to robot actions
- observation_space: RGB, language
- embodiment_type: multiple robot arms / embodiments
- task_type: manipulation / general robot control
- base_model: VLA with task-centric latent action module
- model_role: policy

## Sources
- https://www.roboticsproceedings.org/rss21/p014.html
- https://arxiv.org/abs/2505.06111
