# Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language Robotic Manipulation

## 核心结论

把 Transformer 与离散化 Q-learning 结合，使大规模离线机器人数据可用于 value-based manipulation policy 学习。

## 方法

Q-Transformer 将动作维度离散化为 bins，并用 transformer 表示 Q 函数，从大规模离线数据中学习动作选择。它是 VLA 时代之前少数面向真实机器人视觉语言操作的可扩展离线 RL 方法。

## 预训练与 RL 创新

- 预训练信号：offline robot trajectories
- RL 创新：scalable offline Q-learning with transformer and action discretization
- 动作接口：Q bins
- 模型角色：policy / critic

## 评测

- 任务：视觉-语言机器人操作的离线强化学习
- 数据/benchmark：Google Robotics real-world manipulation offline dataset
- 指标摘要：论文报告在真实机器人操作评测中相对 BC 和 prior offline RL baselines 提升成功率；具体数值见 CoRL/arXiv 实验表。
- baseline：behavior cloning, CQL-like offline RL, RT-style policies

## 局限

动作离散化和 Q 值估计对动作维度/精度敏感；需要大规模离线数据。

## 来源

- https://arxiv.org/abs/2309.10150
