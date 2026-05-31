---
type: paper
title: 'RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control'
authors:
- Anthony Brohan
- Noah Brown
- Justice Carbajal
- Google DeepMind Robotics Team
year: 2023
venue: CoRL 2023
venue_tier: tier_1
url: https://arxiv.org/abs/2307.15818
arxiv_id: '2307.15818'
status: extracted
---

## Claim
把机器人动作离散化为 token 并与 web-scale VLM 联合训练，证明网页语义知识能迁移到真实机器人控制。

## Research question
VLM 中的互联网知识能否通过 action tokenization 直接提升机器人对新物体、新语义和新任务的泛化？

## Method
RT-2 在 PaLI-X/PaLM-E 等 VLM 基础上加入机器人动作 token，将动作预测转化为语言建模问题。模型在 web data 与 robot trajectory data 上联合训练，既保留语义推理能力，又能输出可执行机器人动作。

## Evidence
- 论文报告 RT-2 在 unseen objects、unseen backgrounds 和 emergent semantic reasoning tasks 上显著优于 RT-1/BC-Z；具体成功率见原文实验表。
- venue: https://arxiv.org/abs/2307.15818
- method_summary: https://arxiv.org/abs/2307.15818
- metrics: https://arxiv.org/abs/2307.15818
- code_repo: https://robotics-transformer2.github.io/

## Strengths
(待填写)

## Limitation
依赖大型私有机器人数据和 web-scale VLM；动作 token 化对高频灵巧控制仍有限。

## Key fields
- learning_paradigm: VLA 预训练 + 行为克隆式 robot action fine-tuning
- action_space: discrete action tokens mapped to robot control
- observation_space: RGB, language
- embodiment_type: robot arm / mobile manipulator
- task_type: manipulation
- base_model: PaLI-X / PaLM-E family
- model_role: policy

## Sources
- https://arxiv.org/abs/2307.15818
- https://robotics-transformer2.github.io/
