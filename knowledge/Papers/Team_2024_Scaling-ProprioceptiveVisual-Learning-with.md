---
type: paper
title: Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers
authors:
- HPT Team
year: 2024
venue: NeurIPS 2024
venue_tier: tier_1
url: https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html
arxiv_id: '2409.20537'
status: extracted
---

## Claim
研究异构预训练 Transformer 如何统一 proprioception 与视觉输入，并给出机器人控制中的 scaling evidence。

## Research question
预训练 Transformer 能否跨不同感知模态和机器人任务扩展，并提升低层控制的数据效率？

## Method
HPT 将视觉和本体感知等异构输入映射到统一 transformer 表示，在多任务机器人数据上预训练，再迁移到控制任务。它补上了 VLA 之外对 proprioceptive low-level control 的扩展分析。

## Evidence
- 论文报告随模型/数据规模增加，多个机器人控制任务性能提升；具体 scaling 曲线见 NeurIPS 论文。
- venue: https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html
- method_summary: https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html
- metrics: https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html
- code_repo: https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html

## Strengths
(待填写)

## Limitation
公开信息中跨真实机器人部署细节有限；依赖多源数据标准化。

## Key fields
- learning_paradigm: heterogeneous transformer pretraining + imitation / policy learning
- action_space: continuous robot actions
- observation_space: RGB, proprioception
- embodiment_type: robot arm / multiple robots
- task_type: manipulation / general control
- base_model: heterogeneous pre-trained transformer
- model_role: policy

## Sources
- https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html
