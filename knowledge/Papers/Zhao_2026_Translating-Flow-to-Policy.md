---
type: paper
title: Translating Flow to Policy via Hindsight Online Imitation
authors:
- Jiwei Zhao
- Xiaoshuai Zhang
- Xiuxian Li
- Fanrui Zhang
- Guyue Zhou
- Jiangmiao Pang
- He Wang
- Hao Dong
year: 2026
venue: ICLR 2026
venue_tier: tier_1
url: https://openreview.net/forum?id=vnJjr3QIrp
arxiv_id: '2512.19269'
status: extracted
---

## Claim
提出 hindsight flow-conditioned online imitation，把强 flow model 翻译成可执行策略，并通过在线交互修正 covariate shift。

## Research question
强大的流式生成模型能否不经昂贵 RL 直接转化为高性能机器人策略？

## Method
HinFlow 先利用 flow model 生成或评估目标轨迹，再通过 hindsight online imitation 将其转换成策略。它瞄准 video/flow model 到 policy 的转换瓶颈，减少直接 RL 的负担。

## Evidence
- OpenReview 摘要报告 HinFlow 在 RLBench 和 CALVIN 上超过 Diffusion Policy / 3D Diffuser Actor / GR-1 / UniPi 等 baseline，并在真实机器人任务上超过 2x。
- venue: https://openreview.net/forum?id=vnJjr3QIrp
- method_summary: https://openreview.net/forum?id=vnJjr3QIrp
- metrics: https://openreview.net/forum?id=vnJjr3QIrp
- code_repo: https://openreview.net/forum?id=vnJjr3QIrp

## Strengths
(待填写)

## Limitation
2026 新工作，长期社区复现和真实机器人广泛评测仍待观察。

## Key fields
- learning_paradigm: flow model pretraining + online imitation learning
- action_space: flow-conditioned continuous actions
- observation_space: RGB/RGB-D, state
- embodiment_type: robot arm
- task_type: manipulation
- base_model: flow model + online imitation policy
- model_role: policy

## Sources
- https://openreview.net/forum?id=vnJjr3QIrp
