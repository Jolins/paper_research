---
type: paper
title: 'RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning'
authors:
- Charles Xu
- Qiyang Li
- Jianlan Luo
- Sergey Levine
year: 2025
venue: RSS 2025
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss21/p028.html
arxiv_id: '2503.01878'
status: extracted
---

## Claim
先用任务级 RL 生成高质量数据，再蒸馏到 generalist policy，缓解通用策略在精细任务中缺少高质量示教的问题。

## Research question
能否通过 RL 生成 targeted high-quality data，再把它转化为通用机器人策略的训练数据？

## Method
RLDG 针对特定任务训练 RL expert 或数据生成策略，再将生成数据并入通用策略训练。它将 RL 的探索和优化能力作为数据引擎，而最终部署使用 generalist distilled policy。

## Evidence
- RSS 摘要报告 RLDG 在精密操作上显著提升 generalist policy，相比仅 imitation 数据训练更稳健；具体成功率见 RSS 论文。
- venue: https://www.roboticsproceedings.org/rss21/p028.html
- method_summary: https://www.roboticsproceedings.org/rss21/p028.html
- metrics: https://www.roboticsproceedings.org/rss21/p028.html
- code_repo: https://generalist-distillation.github.io/

## Strengths
(待填写)

## Limitation
生成高质量 RL 数据仍依赖可用奖励和仿真/环境；扩展到开放真实任务需要成本控制。

## Key fields
- learning_paradigm: reinforcement learning data generation + policy distillation
- action_space: continuous robot actions
- observation_space: RGB, state, task condition
- embodiment_type: robot arm
- task_type: manipulation
- base_model: generalist robot policy
- model_role: policy

## Sources
- https://www.roboticsproceedings.org/rss21/p028.html
- https://generalist-distillation.github.io/
