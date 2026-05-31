---
type: paper
title: 'OpenVLA: An Open-Source Vision-Language-Action Model'
authors:
- Moo Jin Kim
- Karl Pertsch
- Sudeep Dasari
- Chelsea Finn
- Sergey Levine
- OpenVLA Team
year: 2024
venue: CoRL 2024
venue_tier: tier_1
url: https://arxiv.org/abs/2406.09246
arxiv_id: '2406.09246'
code_repo: https://github.com/openvla/openvla
status: extracted
---

## Claim
训练并开源 7B 级 VLA 模型和微调栈，使研究社区拥有可复用的 vision-language-action baseline。

## Research question
开放 VLM 和开放机器人数据能否训练出可复现、可微调的高性能 VLA？

## Method
OpenVLA 基于开放 VLM backbone，使用 Open X-Embodiment 等机器人数据训练 action-generating policy。它成为后续 VLA fine-tuning、RLFT 和 action tokenizer 研究的公共基线。

## Evidence
- 论文报告在多任务机器人操作评测中优于或接近封闭/专用模型；具体成功率见 CoRL/arXiv。
- venue: https://arxiv.org/abs/2406.09246
- method_summary: https://arxiv.org/abs/2406.09246
- metrics: https://arxiv.org/abs/2406.09246
- code_repo: https://github.com/openvla/openvla

## Strengths
(待填写)

## Limitation
动作频率和推理延迟限制高频控制；需要任务数据微调达到最佳性能。

## Key fields
- learning_paradigm: VLA pretraining / supervised fine-tuning on robot trajectories
- action_space: continuous robot actions represented by VLA head
- observation_space: RGB, language
- embodiment_type: robot arm / multiple embodiments
- task_type: manipulation
- base_model: Prismatic VLM / LLaMA-style VLM backbone
- model_role: policy

## Sources
- https://arxiv.org/abs/2406.09246
- https://openvla.github.io/
- https://github.com/openvla/openvla
