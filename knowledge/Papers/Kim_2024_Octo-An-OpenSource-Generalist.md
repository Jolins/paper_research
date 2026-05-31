---
type: paper
title: 'Octo: An Open-Source Generalist Robot Policy'
authors:
- Moo Jin Kim
- Karl Pertsch
- Sudeep Dasari
- Chelsea Finn
- Sergey Levine
- Octo Team
year: 2024
venue: RSS 2024
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss20/p037.html
arxiv_id: '2405.12213'
code_repo: https://github.com/octo-models/octo
status: extracted
---

## Claim
发布开放 generalist robot policy 和训练管线，为后续开放 VLA 和通用策略研究提供强基线。

## Research question
能否在开放数据和开放模型基础上训练可复用的通用机器人策略，而不是依赖私有系统？

## Method
Octo 使用 transformer policy 从多来源机器人数据中学习，并支持多种任务条件输入。相比封闭 RT 系列，它的开源模型和训练代码让研究者可以复现实验、微调和作为后续 VLA baseline。

## Evidence
- 论文报告在多种仿真和真实机器人任务上优于或接近 prior open policies；具体成功率见 RSS 论文。
- venue: https://www.roboticsproceedings.org/rss20/p037.html
- method_summary: https://www.roboticsproceedings.org/rss20/p037.html
- metrics: https://www.roboticsproceedings.org/rss20/p037.html
- code_repo: https://github.com/octo-models/octo

## Strengths
(待填写)

## Limitation
主要依赖示教数据；对高难长时序任务仍需后训练或 RL。

## Key fields
- learning_paradigm: multi-task behavior cloning / robot policy pretraining
- action_space: continuous end-effector / robot action chunks
- observation_space: RGB, language, proprioception
- embodiment_type: robot arm / mobile manipulator
- task_type: manipulation / mobile_manipulation
- base_model: Octo transformer policy
- model_role: policy

## Sources
- https://www.roboticsproceedings.org/rss20/p037.html
- https://octo-models.github.io/
- https://github.com/octo-models/octo
