# RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control

## 核心结论

把机器人动作离散化为 token 并与 web-scale VLM 联合训练，证明网页语义知识能迁移到真实机器人控制。

## 方法

RT-2 在 PaLI-X/PaLM-E 等 VLM 基础上加入机器人动作 token，将动作预测转化为语言建模问题。模型在 web data 与 robot trajectory data 上联合训练，既保留语义推理能力，又能输出可执行机器人动作。

## 预训练与 RL 创新

- 预训练信号：web VLM + robot trajectories
- RL 创新：none；主要是 VLA supervised policy learning
- 动作接口：language-tokenized action
- 模型角色：policy

## 评测

- 任务：真实机器人视觉语言操作和开放词汇指令执行
- 数据/benchmark：Google Robotics RT 系列真实机器人数据 + web-scale VLM 数据
- 指标摘要：论文报告 RT-2 在 unseen objects、unseen backgrounds 和 emergent semantic reasoning tasks 上显著优于 RT-1/BC-Z；具体成功率见原文实验表。
- baseline：RT-1, BC-Z, PaLM-E-style planner

## 局限

依赖大型私有机器人数据和 web-scale VLM；动作 token 化对高频灵巧控制仍有限。

## 来源

- https://arxiv.org/abs/2307.15818
- https://robotics-transformer2.github.io/
