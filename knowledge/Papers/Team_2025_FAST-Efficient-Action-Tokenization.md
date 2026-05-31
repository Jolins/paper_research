---
type: paper
title: 'FAST: Efficient Action Tokenization for Vision-Language-Action Models'
authors:
- FAST Team
year: 2025
venue: RSS 2025
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss21/p012.html
arxiv_id: '2501.09747'
status: extracted
---

## Claim
提出面向 VLA 的高效动作 tokenization，降低连续动作表示的序列长度和训练/推理成本。

## Research question
如何把机器人连续动作编码成适合 LLM/VLM 处理的 token，同时保持控制精度和效率？

## Method
FAST 针对 VLA 中 action token 过长、离散化粗糙或控制低效的问题，设计更紧凑的动作 tokenizer。它是模型结构组件论文，但直接影响 VLA 的可扩展训练和部署。

## Evidence
- 论文报告 FAST 在保持任务成功率的同时提升动作 tokenization/推理效率；具体效率和成功率见 RSS 论文。
- venue: https://www.roboticsproceedings.org/rss21/p012.html
- method_summary: https://www.roboticsproceedings.org/rss21/p012.html
- metrics: https://www.roboticsproceedings.org/rss21/p012.html
- code_repo: https://www.roboticsproceedings.org/rss21/p012.html

## Strengths
(待填写)

## Limitation
主要解决动作接口，不单独提供完整通用策略训练范式。

## Key fields
- learning_paradigm: action representation learning / VLA pretraining component
- action_space: tokenized continuous actions
- observation_space: RGB, language, robot state
- embodiment_type: robot arm / multiple embodiments
- task_type: manipulation / general control
- base_model: VLA backbone with FAST tokenizer
- model_role: policy

## Sources
- https://www.roboticsproceedings.org/rss21/p012.html
