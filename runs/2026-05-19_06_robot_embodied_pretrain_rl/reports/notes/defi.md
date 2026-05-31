# Disentangled Robot Learning via Separate Forward and Inverse Dynamics Pretraining

## 核心结论

将 forward dynamics 与 inverse dynamics 预训练解耦，减少 joint dynamics-policy modeling 的干扰，提升策略学习迁移。

## 方法

DeFI 分别学习 forward dynamics 表示和 inverse dynamics/action inference 表示，再组合用于策略学习。它回应了 world model/VLA 中常见的联合建模问题，强调结构化预训练目标。

## 预训练与 RL 创新

- 预训练信号：forward dynamics + inverse dynamics
- RL 创新：none；核心是 dynamics pretraining structure
- 动作接口：continuous action via inverse dynamics
- 模型角色：world_model / policy

## 评测

- 任务：机器人 forward/inverse dynamics 预训练和策略迁移
- 数据/benchmark：CALVIN, SimplerEnv, real robot tasks [uncertain exact mix]
- 指标摘要：OpenReview 摘要报告 DeFI 在 CALVIN 平均任务长度 4.51、SimplerEnv 成功率 51.2%、真实世界任务成功率 81.3%，优于若干 baseline。
- baseline：joint dynamics pretraining, VLA/BC baselines [uncertain exact set]

## 局限

2026 新工作，作者和代码细节仍需随正式版本复核；依赖预训练数据覆盖。

## 来源

- https://openreview.net/forum?id=DdrsHWobR1
