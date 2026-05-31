# Eureka: Human-Level Reward Design via Coding Large Language Models

## 核心结论

让 LLM 生成 reward code，并通过 evolutionary search/reflection 迭代奖励，使 RL 在大量任务上达到或超过人类设计奖励。

## 方法

Eureka 使用 GPT-4 等代码模型根据任务描述生成 reward function，在仿真中训练策略并用反馈迭代改写 reward。它把 LLM 作为 reward proposal/search engine，而低层技能仍由 RL 优化得到。

## 预训练与 RL 创新

- 预训练信号：LLM code pretraining + simulator feedback
- RL 创新：LLM-generated reward + evolutionary reward search
- 动作接口：continuous control optimized by RL
- 模型角色：reward_model / critic

## 评测

- 任务：机器人技能学习、灵巧手操作和复杂控制任务
- 数据/benchmark：Isaac Gym / dexterous manipulation / legged locomotion 等仿真任务
- 指标摘要：论文报告在多个任务中 LLM 生成奖励可达到 human-level，且在多数任务上超过专家手写 reward；具体任务成功率见 ICLR 原文。
- baseline：human-designed rewards, L2R, RL with sparse/manual rewards

## 局限

依赖可执行模拟器和可观测状态变量；真实机器人 reward transfer 仍需额外验证。

## 来源

- https://openreview.net/forum?id=IEduRUO55F
- https://eureka-research.github.io/
- https://github.com/eureka-research/Eureka
