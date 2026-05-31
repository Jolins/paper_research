# GR-1: Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation

## 核心结论

将大规模视频生成式预训练引入机器人操作策略，利用未来帧预测/生成信号改善视觉控制。

## 方法

GR-1 先在大规模视频上学习生成式时序表示，再迁移到机器人 manipulation policy。它代表 action-labeled robot data 之外的 video pretraining 路线，为后续 latent action/world model 方法提供背景。

## 预训练与 RL 创新

- 预训练信号：large-scale video generative prediction
- RL 创新：none；核心是视频预训练到策略迁移
- 动作接口：continuous action
- 模型角色：policy / world_model

## 评测

- 任务：视觉机器人操作和长时序 manipulation
- 数据/benchmark：large-scale videos + robot manipulation datasets such as CALVIN/real robot data [uncertain full list]
- 指标摘要：论文报告在视觉机器人操作 benchmark 上相对从头训练和非生成式预训练 baseline 提升；具体数值见 ICLR/OpenReview。
- baseline：behavior cloning, video-pretrained baselines, task-specific policies

## 局限

从视频生成到动作控制存在 action grounding gap；对真实机器人高精度接触控制仍需动作数据。

## 来源

- https://openreview.net/forum?id=NxoFmGgWC9
- https://gr1-manipulation.github.io/
