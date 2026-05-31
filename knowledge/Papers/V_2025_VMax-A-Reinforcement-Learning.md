---
type: paper
title: 'V-Max: A Reinforcement Learning Framework for Autonomous Driving'
authors: Valentin Charraut, Waël Doulazmi, Thomas Tournaire, Thibault Buhet
year: 2025
venue: RLC 2025 (Reinforcement Learning Conference) / Reinforcement Learning Journal,
  vol. 6, pp. 2427-2451
venue_tier: tier_2
doi: 未找到
url: https://arxiv.org/abs/2503.08388
arxiv_id: '2503.08388'
code_repo: https://github.com/valeoai/v-max
status: extracted
---

## Claim
构建首个基于 Waymax 的开放 RL 研究框架 V-Max，集成观测/奖励函数、多种 transformer 编码器、完整训练流水线（SAC/PPO/BC），并通过 ScenarioMax 实现跨数据集（WOMD/nuPlan/Argoverse 2）的统一加速仿真；引入对抗评估机制，证明 RL 策略在对抗场景中显著优于规则方法。

## Research question
如何构建一个全面的、可扩展的 RL 研究框架，使强化学习在自动驾驶中变得实用，并系统地研究网络架构、观测函数、训练数据和奖励塑形对 RL 性能的影响？

## Method
V-Max 是基于 Waymax 的即插即用扩展框架，全部使用 JAX 实现，使训练和仿真在同一计算图中运行。框架提供分层奖励函数（safety → navigation → behavior 三层递进），多种 transformer 编码器（Latent-Query, LQH, MTR, Wayformer, MLP），以及 SAC/PPO/BC 训练流水线。通过 ScenarioMax 将 WOMD/nuPlan/Argoverse 2 转换为统一 TfRecord 格式，并重新实现 nuPlan 评测指标。支持多智能体控制和基于 ReGentS 的对抗评估。

## Evidence
- 标准评估 (WOMD Valid, Table 5): SAC 准确率 97.86%, 碰撞率 0.89, 离路率 0.65, 进度 170.85, V-Max score 0.892; 编码器对比 (Table 2): LQ 97.45±0.22% (最优); 奖励对比 (Table 3): Navigation 97.45%, Behavior 97.25%, Safety-only 96.73%; 跨数据集 (Table 4): WOMD→nuPlan 87.73%; 对抗评估 (Table 7 ReGentS): SAC 76% vs PDM 53% vs IDM 43%
- metrics: Table 2 (编码器对比) + Table 3 (奖励对比) + Table 4 (跨数据集) + Table 5 (标准评估) + Table 6 (反应式) + Table 7 (对抗)
- driving_score: Table 5: V-Max score 0.892 (SAC)
- route_completion: Table 5: progress 170.85, accuracy 97.86%
- collision_rate: Table 5: collision 0.89; Table 6: at-fault 1.8 (vs IDM), 0.1 (vs PDM)
- reward_components: Section 4.2 + Appendix E (Table 12)
- baselines: Table 2 + Table 5 + Table 6 + Table 7
- adversarial_eval: Table 7 (ReGentS): SAC 76% vs PDM 53% vs IDM 43%

## Strengths
(待填写)

## Limitation
RL 策略在舒适性指标上表现较差 (18.69 vs 专家 96.92)；非反应式评估在智能体偏离专家行为时不够真实；驾驶难度呈长尾分布，当前 benchmark 对所有场景取平均；MARL 功能有限；SDC 路径重建不完美，wrapper 方式存在潜在错误

## Key fields
- learning_paradigm: RL / IL / hybrid
- rl_paradigm: online RL
- il_paradigm: BC（作为框架支持的基线之一）
- policy_type: SAC (主要) / PPO / actor-critic
- policy_architecture: Transformer（Latent-Query 编码器最优, 97.45%；另支持 MTR, Wayformer, MLP）
- reward_design: 手工设计 (分层结构化)
- action_space: 连续 (加速度 + 转向角，通过自行车动力学模型执行，10 Hz 控制频率，9 秒场景)
- observation_space: vectorized（最近 16 个物体含路点/速度/偏航/尺寸；200 个路网元素（50m 前/5m 后/20m 侧）；5 个最近信号灯含状态；10 条重建 SDC 路径）
- simulator_or_real_world: Waymax（硬件加速仿真器）
- closed_loop_eval: yes
- model_type: 不适用（非世界模型论文）
- generation_modality: 不适用
- downstream_use: 不适用

## Sources
- https://arxiv.org/abs/2503.08388
- https://arxiv.org/html/2503.08388v3
- https://github.com/valeoai/v-max
- https://rlj.cs.umass.edu/2025/papers/Paper295.html
- https://rlj.cs.umass.edu/2025/papers/RLJ_RLC_2025_295.pdf
