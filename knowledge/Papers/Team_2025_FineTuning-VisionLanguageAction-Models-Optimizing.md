---
type: paper
title: 'Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success'
authors:
- OpenVLA-OFT Team
year: 2025
venue: RSS 2025
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss21/p017.html
arxiv_id: '2502.19645'
code_repo: https://github.com/moojink/openvla-oft
status: extracted
---

## Claim
系统研究 VLA fine-tuning 策略，强调不仅要优化成功率，还要优化机器人执行速度和控制效率。

## Research question
预训练 VLA 部署到具体机器人任务时，怎样微调才能同时提升 success rate 和 execution speed？

## Method
该工作围绕 OpenVLA 等模型设计微调策略和评测，比较不同 fine-tuning choices 对成功率、速度和部署成本的影响。它把 VLA 从 foundation model 训练推进到实际任务适配问题。

## Evidence
- RSS 摘要和论文报告 fine-tuning 可改善速度-成功率权衡；具体数值见 RSS 论文和代码仓库。
- venue: https://www.roboticsproceedings.org/rss21/p017.html
- method_summary: https://www.roboticsproceedings.org/rss21/p017.html
- metrics: https://www.roboticsproceedings.org/rss21/p017.html
- code_repo: https://github.com/moojink/openvla-oft

## Strengths
(待填写)

## Limitation
仍主要依赖任务级示教/微调数据；不是完全在线 RL。

## Key fields
- learning_paradigm: VLA supervised fine-tuning / policy optimization
- action_space: continuous robot actions / action chunks
- observation_space: RGB, language
- embodiment_type: robot arm
- task_type: manipulation
- base_model: OpenVLA
- model_role: policy

## Sources
- https://www.roboticsproceedings.org/rss21/p017.html
- https://github.com/moojink/openvla-oft
