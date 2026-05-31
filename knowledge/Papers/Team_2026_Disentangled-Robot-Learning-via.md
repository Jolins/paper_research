---
type: paper
title: Disentangled Robot Learning via Separate Forward and Inverse Dynamics Pretraining
authors:
- DeFI Team
year: 2026
venue: ICLR 2026
venue_tier: tier_1
url: https://openreview.net/forum?id=DdrsHWobR1
arxiv_id: '2604.16391'
status: extracted
---

## Claim
将 forward dynamics 与 inverse dynamics 预训练解耦，减少 joint dynamics-policy modeling 的干扰，提升策略学习迁移。

## Research question
机器人预训练中，分离动态预测和动作反演是否比统一建模更利于控制迁移？

## Method
DeFI 分别学习 forward dynamics 表示和 inverse dynamics/action inference 表示，再组合用于策略学习。它回应了 world model/VLA 中常见的联合建模问题，强调结构化预训练目标。

## Evidence
- OpenReview 摘要报告 DeFI 在 CALVIN 平均任务长度 4.51、SimplerEnv 成功率 51.2%、真实世界任务成功率 81.3%，优于若干 baseline。
- venue: https://openreview.net/forum?id=DdrsHWobR1
- method_summary: https://openreview.net/forum?id=DdrsHWobR1
- metrics: https://openreview.net/forum?id=DdrsHWobR1
- code_repo: https://openreview.net/forum?id=DdrsHWobR1

## Strengths
(待填写)

## Limitation
2026 新工作，作者和代码细节仍需随正式版本复核；依赖预训练数据覆盖。

## Key fields
- learning_paradigm: dynamics pretraining + imitation/policy learning
- action_space: continuous robot actions
- observation_space: RGB, state, action history
- embodiment_type: robot arm
- task_type: manipulation
- base_model: separate forward dynamics and inverse dynamics modules
- model_role: world_model / policy

## Sources
- https://openreview.net/forum?id=DdrsHWobR1
