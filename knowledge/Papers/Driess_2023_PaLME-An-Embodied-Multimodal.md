---
type: paper
title: 'PaLM-E: An Embodied Multimodal Language Model'
authors:
- Danny Driess
- Fei Xia
- Mehdi S. M. Sajjadi
- Core PaLM-E Team
year: 2023
venue: ICML 2023
venue_tier: tier_1
url: https://proceedings.mlr.press/v202/driess23a.html
arxiv_id: '2303.03378'
status: extracted
---

## Claim
提出 embodied multimodal language model，把视觉、语言和具身观测接入 PaLM，使 web-scale 语义知识能迁移到机器人任务推理。

## Research question
大规模语言模型能否吸收视觉和具身传感输入，并在机器人任务中保持语言推理与控制相关泛化能力？

## Method
PaLM-E 将连续视觉/状态观测编码为可注入 LLM 的 multimodal tokens，在同一个语言模型中完成问答、规划和机器人相关决策。它保留 PaLM 的语言能力，同时加入 embodied data 训练，使模型能处理视觉目标、空间关系和机器人任务上下文。

## Evidence
- 论文报告在具身问答、规划和机器人任务上相对非具身 VLM/LLM baseline 提升；具体数值见 ICML/PMLR 论文表格。
- venue: https://proceedings.mlr.press/v202/driess23a.html
- method_summary: https://proceedings.mlr.press/v202/driess23a.html
- metrics: https://proceedings.mlr.press/v202/driess23a.html
- code_repo: https://palm-e.github.io/

## Strengths
(待填写)

## Limitation
动作层主要依赖高层接口或既有控制栈，低层连续控制不是本文重点。

## Key fields
- learning_paradigm: web-scale 多模态预训练 + 机器人任务监督微调
- action_space: high-level action / planner command
- observation_space: RGB/RGB-D, language, robot state
- embodiment_type: mobile manipulator / robot arm
- task_type: mobile_manipulation / manipulation / embodied_reasoning
- base_model: PaLM
- model_role: planner / multi-role

## Sources
- https://proceedings.mlr.press/v202/driess23a.html
- https://palm-e.github.io/
