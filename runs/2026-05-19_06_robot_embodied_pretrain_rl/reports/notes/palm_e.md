# PaLM-E: An Embodied Multimodal Language Model

## 核心结论

提出 embodied multimodal language model，把视觉、语言和具身观测接入 PaLM，使 web-scale 语义知识能迁移到机器人任务推理。

## 方法

PaLM-E 将连续视觉/状态观测编码为可注入 LLM 的 multimodal tokens，在同一个语言模型中完成问答、规划和机器人相关决策。它保留 PaLM 的语言能力，同时加入 embodied data 训练，使模型能处理视觉目标、空间关系和机器人任务上下文。

## 预训练与 RL 创新

- 预训练信号：web-scale VLM/LLM + robot trajectories
- RL 创新：none；主要贡献是多模态具身预训练
- 动作接口：language-conditioned high-level action
- 模型角色：planner / multi-role

## 评测

- 任务：多模态机器人规划、视觉问答、移动操作和桌面操作
- 数据/benchmark：PaLM-E 多任务混合数据；包含 web-scale 语言/视觉数据和多个机器人任务数据集
- 指标摘要：论文报告在具身问答、规划和机器人任务上相对非具身 VLM/LLM baseline 提升；具体数值见 ICML/PMLR 论文表格。
- baseline：PaLM, Flamingo-like VLM, task-specific robot models

## 局限

动作层主要依赖高层接口或既有控制栈，低层连续控制不是本文重点。

## 来源

- https://proceedings.mlr.press/v202/driess23a.html
- https://palm-e.github.io/
