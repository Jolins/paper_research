---
type: paper
title: 'pi0: A Vision-Language-Action Flow Model for General Robot Control'
authors:
- Physical Intelligence Team
year: 2025
venue: RSS 2025
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss21/p010.html
arxiv_id: '2410.24164'
status: extracted
---

## Claim
用 flow matching/action chunking 构建 VLA policy，提升通用机器人控制中连续动作生成的表达力。

## Research question
面向多机器人、多任务控制，flow-based action generation 是否比离散 action token 或直接回归更适合通用 VLA？

## Method
pi0 将 VLA 表示与 flow model 动作生成结合，对未来动作 chunk 建模。相比逐 token 语言化动作，它更强调连续控制的平滑性和高频 action sequence 表达。

## Evidence
- RSS 页面和论文报告 pi0 在多种真实机器人任务上展示高成功率和跨任务泛化；具体任务结果见 RSS 论文。
- venue: https://www.roboticsproceedings.org/rss21/p010.html
- method_summary: https://www.roboticsproceedings.org/rss21/p010.html
- metrics: https://www.roboticsproceedings.org/rss21/p010.html
- code_repo: https://www.physicalintelligence.company/blog/pi0

## Strengths
(待填写)

## Limitation
训练数据和部分实现细节未完全开放；大规模真实机器人数据门槛高。

## Key fields
- learning_paradigm: VLA pretraining + flow matching action modeling
- action_space: continuous action chunks
- observation_space: RGB, language, proprioception
- embodiment_type: multiple robot arms / mobile manipulators
- task_type: manipulation / general robot control
- base_model: VLA backbone + flow action model
- model_role: policy

## Sources
- https://www.roboticsproceedings.org/rss21/p010.html
- https://www.physicalintelligence.company/blog/pi0
