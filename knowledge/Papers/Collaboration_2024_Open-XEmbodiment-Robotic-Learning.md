---
type: paper
title: 'Open X-Embodiment: Robotic Learning Datasets and RT-X Models'
authors:
- Open X-Embodiment Collaboration
year: 2024
venue: ICRA 2024
venue_tier: tier_1
url: https://arxiv.org/abs/2310.08864
arxiv_id: '2310.08864'
code_repo: https://github.com/google-deepmind/open_x_embodiment
status: extracted
---

## Claim
汇聚多机构跨 embodiment 数据集并训练 RT-X 模型，验证跨机器人数据合训可提升策略泛化。

## Research question
不同实验室、不同机器人形态和任务的数据能否联合训练出更强的通用机器人策略？

## Method
Open X-Embodiment 标准化多来源机器人数据，并训练 RT-1-X/RT-2-X 等模型。核心价值是证明数据多样性和跨 embodiment 合训能让策略在多个机器人与任务上具备更好迁移能力。

## Evidence
- 论文报告 RT-X 系列在多机器人评测中相对单数据集模型取得更好平均成功率；具体结果见 ICRA/arXiv 表格。
- venue: https://arxiv.org/abs/2310.08864
- method_summary: https://arxiv.org/abs/2310.08864
- metrics: https://arxiv.org/abs/2310.08864
- code_repo: https://github.com/google-deepmind/open_x_embodiment

## Strengths
(待填写)

## Limitation
数据标准化成本高；跨 embodiment 动作空间仍需工程映射。

## Key fields
- learning_paradigm: large-scale behavior cloning / multi-task policy pretraining
- action_space: heterogeneous robot actions normalized across datasets
- observation_space: RGB, language, proprioception
- embodiment_type: multiple robot arms / mobile manipulators
- task_type: manipulation / mobile_manipulation
- base_model: RT-1-X / RT-2-X
- model_role: policy

## Sources
- https://arxiv.org/abs/2310.08864
- https://robotics-transformer-x.github.io/
- https://github.com/google-deepmind/open_x_embodiment
