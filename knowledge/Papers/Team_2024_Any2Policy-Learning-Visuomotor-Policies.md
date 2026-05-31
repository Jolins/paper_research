---
type: paper
title: 'Any2Policy: Learning Visuomotor Policies with Any-Modality Prompts'
authors:
- Any2Policy Team
year: 2024
venue: NeurIPS 2024
venue_tier: tier_1
url: https://openreview.net/forum?id=8lcW9ltJx9
arxiv_id: '2408.12460'
status: extracted
---

## Claim
把语言、图像、轨迹等不同 prompt 形式统一为 policy conditioning，使机器人策略能用任意模态指定任务。

## Research question
是否可以用统一接口接收不同任务提示模态，并学习共享 visuomotor policy？

## Method
Any2Policy 将不同模态 prompt 对齐到共享表示，再条件化 visuomotor policy 输出动作。它关注任务接口而不是机器人硬件，使同一策略可由多种提示驱动。

## Evidence
- 论文报告在多种 prompt modality 和操作任务中优于单模态或任务特化 baseline；具体结果见 NeurIPS/OpenReview。
- venue: https://openreview.net/forum?id=8lcW9ltJx9
- method_summary: https://openreview.net/forum?id=8lcW9ltJx9
- metrics: https://openreview.net/forum?id=8lcW9ltJx9
- code_repo: https://openreview.net/forum?id=8lcW9ltJx9

## Strengths
(待填写)

## Limitation
依赖 prompt 表示质量；真实开放环境泛化仍需更多验证。

## Key fields
- learning_paradigm: multi-modal prompt pretraining + imitation learning
- action_space: continuous robot actions
- observation_space: RGB, language, goal image/prompt
- embodiment_type: robot arm
- task_type: manipulation
- base_model: multi-modal prompt encoder + visuomotor policy
- model_role: policy

## Sources
- https://openreview.net/forum?id=8lcW9ltJx9
