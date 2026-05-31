---
type: paper
title: Latent Action Pretraining from Videos
authors:
- LAPA Team
year: 2025
venue: ICLR 2025
venue_tier: tier_1
url: https://openreview.net/forum?id=VYOe2eBQeh
arxiv_id: '2410.11758'
status: extracted
---

## Claim
从 action-free videos 中学习 latent action，再迁移到机器人控制，降低对昂贵机器人动作标签的依赖。

## Research question
视频中隐含的动作变化能否被抽取为 latent action，并作为通用机器人策略预训练信号？

## Method
LAPA 对视频帧变化学习离散或连续 latent action 表示，再将该表示作为 downstream robot policy 的动作/技能接口。它把大量无动作视频转化为可用于控制的预训练资源。

## Evidence
- 论文报告 latent action pretraining 在多个机器人任务上提升数据效率和成功率；具体数值见 ICLR/OpenReview。
- venue: https://openreview.net/forum?id=VYOe2eBQeh
- method_summary: https://openreview.net/forum?id=VYOe2eBQeh
- metrics: https://openreview.net/forum?id=VYOe2eBQeh
- code_repo: https://openreview.net/forum?id=VYOe2eBQeh

## Strengths
(待填写)

## Limitation
latent action 到真实机器人动作的 grounding 仍依赖少量有动作数据；视频域偏移会影响迁移。

## Key fields
- learning_paradigm: self-supervised video pretraining + latent action imitation
- action_space: latent action + downstream continuous action
- observation_space: RGB video
- embodiment_type: robot arm / embodied agent
- task_type: manipulation
- base_model: latent action video model
- model_role: policy / representation_model

## Sources
- https://openreview.net/forum?id=VYOe2eBQeh
