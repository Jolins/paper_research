# Translating Flow to Policy via Hindsight Online Imitation

## 核心结论

提出 hindsight flow-conditioned online imitation，把强 flow model 翻译成可执行策略，并通过在线交互修正 covariate shift。

## 方法

HinFlow 先利用 flow model 生成或评估目标轨迹，再通过 hindsight online imitation 将其转换成策略。它瞄准 video/flow model 到 policy 的转换瓶颈，减少直接 RL 的负担。

## 预训练与 RL 创新

- 预训练信号：flow trajectory/model prior
- RL 创新：online imitation as RL-light adaptation; not value-based RL
- 动作接口：flow action
- 模型角色：policy

## 评测

- 任务：把 flow 生成模型迁移为机器人策略
- 数据/benchmark：RLBench / CALVIN / real robot tasks [uncertain exact mix]
- 指标摘要：OpenReview 摘要报告 HinFlow 在 RLBench 和 CALVIN 上超过 Diffusion Policy / 3D Diffuser Actor / GR-1 / UniPi 等 baseline，并在真实机器人任务上超过 2x。
- baseline：Diffusion Policy, 3D Diffuser Actor, GR-1, UniPi

## 局限

2026 新工作，长期社区复现和真实机器人广泛评测仍待观察。

## 来源

- https://openreview.net/forum?id=vnJjr3QIrp
