# Latent Action Pretraining from Videos

## 核心结论

从 action-free videos 中学习 latent action，再迁移到机器人控制，降低对昂贵机器人动作标签的依赖。

## 方法

LAPA 对视频帧变化学习离散或连续 latent action 表示，再将该表示作为 downstream robot policy 的动作/技能接口。它把大量无动作视频转化为可用于控制的预训练资源。

## 预训练与 RL 创新

- 预训练信号：action-free videos / latent dynamics
- RL 创新：none；核心是 latent action pretraining
- 动作接口：latent action
- 模型角色：policy / representation_model

## 评测

- 任务：从无动作视频学习可迁移机器人 action representation
- 数据/benchmark：large-scale videos + robot manipulation datasets [uncertain]
- 指标摘要：论文报告 latent action pretraining 在多个机器人任务上提升数据效率和成功率；具体数值见 ICLR/OpenReview。
- baseline：behavior cloning, video representation learning, inverse dynamics baselines

## 局限

latent action 到真实机器人动作的 grounding 仍依赖少量有动作数据；视频域偏移会影响迁移。

## 来源

- https://openreview.net/forum?id=VYOe2eBQeh
