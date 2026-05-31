---
type: paper
title: 'Unified World Models: Coupling Video and Action Diffusion for Pretraining
  on Large Robotic Datasets'
authors:
- Chuning Zhu
- Raymond Yu
- Siyuan Feng
- Benjamin Burchfiel
- Paarth Shah
- Abhishek Gupta
year: 2025
venue: RSS 2025
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss21/p015.html
arxiv_id: '2505.02792'
status: extracted
---

## Claim
耦合 video diffusion 与 action diffusion，在同一个 transformer 中统一表示 policy、forward dynamics、inverse dynamics 和 video generator。

## Research question
能否把视频预测、动作预测和逆动力学统一为一个机器人世界模型，并利用 action-free video 数据增强策略预训练？

## Method
UWM 使用共享 transformer 结合视觉扩散和动作扩散，使模型既能生成视频也能生成动作。统一建模让 action-free video pretraining 可以帮助机器人策略学习，是 video pretraining 和 control 的交叉路线。

## Evidence
- RSS 摘要报告 UWM 在 policy、inverse dynamics、forward dynamics 和 video generation 等多种 downstream 设置中有效；具体数值见 RSS 论文。
- venue: https://www.roboticsproceedings.org/rss21/p015.html
- method_summary: https://www.roboticsproceedings.org/rss21/p015.html
- metrics: https://www.roboticsproceedings.org/rss21/p015.html
- code_repo: https://weirdlabuw.github.io/uwm/

## Strengths
(待填写)

## Limitation
多目标训练复杂；大模型预训练成本较高。

## Key fields
- learning_paradigm: world model pretraining + video/action diffusion
- action_space: diffusion-modeled continuous actions
- observation_space: RGB video, robot action/history
- embodiment_type: robot arm / multiple embodiments
- task_type: manipulation
- base_model: unified transformer world model
- model_role: world_model / policy

## Sources
- https://www.roboticsproceedings.org/rss21/p015.html
- https://weirdlabuw.github.io/uwm/
