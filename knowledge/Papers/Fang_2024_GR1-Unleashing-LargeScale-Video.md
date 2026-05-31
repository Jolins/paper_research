---
type: paper
title: 'GR-1: Unleashing Large-Scale Video Generative Pre-training for Visual Robot
  Manipulation'
authors:
- Hao-Shu Fang
- Hengxu Yan
- Cewu Lu
- GR-1 Team
year: 2024
venue: ICLR 2024
venue_tier: tier_1
url: https://openreview.net/forum?id=NxoFmGgWC9
arxiv_id: '2312.13139'
status: extracted
---

## Claim
将大规模视频生成式预训练引入机器人操作策略，利用未来帧预测/生成信号改善视觉控制。

## Research question
视频生成预训练能否为机器人操作提供更好的动态和目标表示，从而提升少量机器人数据下的策略学习？

## Method
GR-1 先在大规模视频上学习生成式时序表示，再迁移到机器人 manipulation policy。它代表 action-labeled robot data 之外的 video pretraining 路线，为后续 latent action/world model 方法提供背景。

## Evidence
- 论文报告在视觉机器人操作 benchmark 上相对从头训练和非生成式预训练 baseline 提升；具体数值见 ICLR/OpenReview。
- venue: https://openreview.net/forum?id=NxoFmGgWC9
- method_summary: https://openreview.net/forum?id=NxoFmGgWC9
- metrics: https://openreview.net/forum?id=NxoFmGgWC9
- code_repo: https://gr1-manipulation.github.io/

## Strengths
(待填写)

## Limitation
从视频生成到动作控制存在 action grounding gap；对真实机器人高精度接触控制仍需动作数据。

## Key fields
- learning_paradigm: self-supervised video generative pretraining + imitation learning
- action_space: continuous robot actions
- observation_space: RGB video, language/task condition
- embodiment_type: robot arm
- task_type: manipulation
- base_model: video generative transformer
- model_role: policy / world_model

## Sources
- https://openreview.net/forum?id=NxoFmGgWC9
- https://gr1-manipulation.github.io/
