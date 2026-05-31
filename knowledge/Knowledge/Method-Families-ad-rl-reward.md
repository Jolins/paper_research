# 自动驾驶 RL Reward 方法家族

> Run: 2026-04-16_04_ad_rl_reward | 37 篇 | 2024.06-2026.04

## 家族 A: 规则奖励工程 (Rule-based)

**核心思路**: 手工设计 safety/comfort/efficiency/progress 多分量加权奖励

| 论文 | 年份 | 关键创新 |
|---|---|---|
| CaRL | 2025 | 单一路线完成率 > 复杂加权奖励 (PPO 可扩展性) |
| V-Max | 2025 | Waymax 开放 RL 框架 + 分层 reward 函数库 |
| ROAD | 2025 | 交通法规知识图谱 + VLM + RAG 自动化责任归属 reward |
| Dense-to-Sparse | 2025 | Reward-privileged WM distillation: 稀疏学生 > 稠密教师 |
| Risk-Aware | 2025 | 椭球风险函数扩展 RSS，碰撞前风险行为纳入 reward |
| Reward Review | 2024 | 综述 70+ 篇，Safety/Comfort/Progress/Rules 四分类 |

**演进**: 从复杂加权 → 简洁单目标 (CaRL) + 稀疏化 (Dense-to-Sparse) + 法规自动化 (ROAD)

## 家族 B: 学习型奖励 / 偏好学习 (Learned Reward)

| 论文 | 年份 | 关键创新 |
|---|---|---|
| PE-RLHF | 2025 | 物理模型 + RLHF，reward-free 代理价值函数 |
| RLHF Lane Change | 2024 | LSTM reward model 区分保守/激进换道偏好 |
| Neuro-Cognitive | 2026 | EEG 脑电 ERP 信号 → CNN reward predictor |
| Reward Models Survey | 2025 | 三维分类 (来源×机制×范式) 综述 |

**演进**: 人类偏好 (RLHF) → 物理+偏好混合 (PE-RLHF) → 神经认知信号 (Neuro-Cognitive)

## 家族 C: 逆强化学习 (IRL)

| 论文 | 年份 | 关键创新 |
|---|---|---|
| IRL-VLA | 2025 | IRL 构建 Reward World Model → PPO 闭环微调 |
| IRL-DAL | 2026 | IRL + Diffusion + RL 混合框架 |
| Rethinking AIRL | 2024 | SAC-AIRL 模仿强但 reward 不可迁移 (已撤回) |

**演进**: 传统 IRL (AIRL) → 与 VLA/Diffusion 融合 (IRL-VLA, IRL-DAL)

## 家族 D: 多目标 / 安全约束 (Multi-objective / Safe RL)

| 论文 | 年份 | 关键创新 |
|---|---|---|
| SafeDreamer | 2024 | Lagrangian + DreamerV3，近零 cost |
| C-MORL | 2025 | 两阶段 Pareto 发现，支持 9 目标 |
| CIMRL | 2024 | Recovery-RL + 实车部署 (Nuro) |
| Game-Theoretic | 2025 | 博弈论世界模型 + 自适应 rollout + 风险约束 |

**演进**: Lagrangian 分离 (SafeDreamer) → Pareto 多目标 (C-MORL) → 博弈论风险感知 (GTR2L)

## 家族 E: 世界模型辅助奖励 (World Model + Reward)

| 论文 | 年份 | 关键创新 |
|---|---|---|
| Think2Drive | 2024 | 首个 AD MBRL，DreamerV3 潜空间 reward prediction |
| InDRiVE | 2025 | Reward-free 预训练 (latent disagreement 内在动机) |
| Imagine-2-Drive | 2024 | Stable Video Diffusion WM + Diffusion Policy |
| DreamerAD | 2026 | 1-step diffusion WM + 自回归稠密 reward model |
| VL-SAFE | 2025 | VLM 安全评分 + DreamerV3 想象安全预测 |

**演进**: 标准 MBRL (Think2Drive) → reward-free (InDRiVE) → diffusion WM (DreamerAD) → VLM 融合 (VL-SAFE)

## 家族 F: 大模型驱动奖励 (LLM/VLM-based)

| 论文 | 年份 | 关键创新 |
|---|---|---|
| LORD | 2025 | 反向目标 (negative goal) 零样本 reward |
| LLM-Reward-Gen | 2025 | LLM 生成 reward 代码 + 反思迭代进化 |
| LearningFlow | 2025 | 多 LLM agent 协作生成 curriculum + reward |
| VLM-RL | 2025 | CLIP 对比语言目标 (CLG) 即 reward |
| DriveVLM-RL | 2026 | 双通路 VLM reward (训练用、部署移除) |
| LA-RL | 2025 | LLM 语义推理 + MPC/DCBF 安全层 |

**三条技术线**:
1. **LLM-as-coder**: LLM 直接生成 reward 函数代码 (LLM-Reward-Gen, LearningFlow)
2. **VLM-as-evaluator**: VLM 提供语义 reward 信号 (VLM-RL, DriveVLM-RL, VL-SAFE)
3. **LLM-as-reasoner**: LLM 提供高层语义推理辅助 reward (LORD, LA-RL)

## 家族 G: 端到端 RL 奖励 (E2E + RL)

| 论文 | 年份 | 关键创新 |
|---|---|---|
| RAD | 2025 | 3DGS 真实世界数字孪生 + 解耦 reward |
| READ | 2025 | GRPO reward decomposition 微调 E2E 模型 |
| AutoVLA | 2025 | VLA + GRPO 强化微调 |
| Offline-RL-E2E | 2025 | 纯相机 offline RL + reward 过估计讨论 |
| Latent-WAM | 2026 | 潜空间世界动作模型 NAVSIM v2 SOTA |

## 家族 H: 评测基准 (Benchmark)

| 论文 | 年份 | 关键创新 |
|---|---|---|
| GPUDrive | 2025 | 百万 FPS GPU 加速多 agent 仿真 |
| NAVSIM | 2024 | PDMScore 伪仿真评测标准 |
| nuPlan-R | 2025 | 反应式多 agent 闭环评测 |
| Pareto Space | 2026 | 多目标 Pareto 前沿面作为 reward 参考基准 |
