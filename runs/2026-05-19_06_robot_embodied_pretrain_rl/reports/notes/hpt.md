# Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers

## 核心结论

研究异构预训练 Transformer 如何统一 proprioception 与视觉输入，并给出机器人控制中的 scaling evidence。

## 方法

HPT 将视觉和本体感知等异构输入映射到统一 transformer 表示，在多任务机器人数据上预训练，再迁移到控制任务。它补上了 VLA 之外对 proprioceptive low-level control 的扩展分析。

## 预训练与 RL 创新

- 预训练信号：robot trajectories with vision and proprioception
- RL 创新：none；核心是预训练 scaling
- 动作接口：continuous action
- 模型角色：policy

## 评测

- 任务：视觉-本体感知机器人控制和多任务策略预训练
- 数据/benchmark：heterogeneous robot datasets [uncertain]
- 指标摘要：论文报告随模型/数据规模增加，多个机器人控制任务性能提升；具体 scaling 曲线见 NeurIPS 论文。
- baseline：single-modality transformers, task-specific BC, non-pretrained policies

## 局限

公开信息中跨真实机器人部署细节有限；依赖多源数据标准化。

## 来源

- https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html
