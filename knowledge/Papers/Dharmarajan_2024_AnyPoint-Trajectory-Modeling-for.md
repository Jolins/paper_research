---
type: paper
title: Any-Point Trajectory Modeling for Policy Learning
authors:
- Kaustubh Dharmarajan
- Tongzhou Mu
- Lerrel Pinto
- Chelsea Finn
year: 2024
venue: RSS 2024
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss20/p023.html
arxiv_id: '2401.00025'
status: extracted
---

## Claim
提出任意点到任意点的 trajectory modeling，使策略学习能从轨迹中挖掘更密集、更灵活的监督信号。

## Research question
是否可以不只学习初始到终点映射，而是利用轨迹中任意状态间关系提高策略学习的数据效率？

## Method
ATM 从演示轨迹中构造任意时间点之间的条件化预测问题，让模型学习可组合的时序动态和目标到达能力。该方式增强了 demonstration 数据的可用监督信号。

## Evidence
- 论文报告在多个 policy learning benchmarks 上相对标准 BC/trajectory baselines 提升；具体数值见 RSS 论文。
- venue: https://www.roboticsproceedings.org/rss20/p023.html
- method_summary: https://www.roboticsproceedings.org/rss20/p023.html
- metrics: https://www.roboticsproceedings.org/rss20/p023.html
- code_repo: https://xingyu-lin.github.io/atm/

## Strengths
(待填写)

## Limitation
仍依赖示教轨迹质量；真实长时序泛化需要进一步验证。

## Key fields
- learning_paradigm: trajectory representation pretraining + imitation learning
- action_space: continuous robot actions
- observation_space: RGB, state, trajectories
- embodiment_type: robot arm
- task_type: manipulation
- base_model: trajectory model / transformer
- model_role: policy

## Sources
- https://www.roboticsproceedings.org/rss20/p023.html
- https://xingyu-lin.github.io/atm/
