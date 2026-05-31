---
type: paper
title: 'SafeDreamer: Safe Reinforcement Learning with World Models'
authors:
- Weidong Huang
- Jiaming Ji
- Borong Zhang
- Chunhe Xia
- Yaodong Yang
year: 2024
venue: ICLR 2024
venue_tier: tier_1
doi: 10.1007/978-3-031-72995-9
url: https://openreview.net/forum?id=tsE5HLYtYg
arxiv_id: '2307.07176'
code_repo: https://github.com/PKU-Alignment/SafeDreamer
status: extracted
---

## Claim
首次将 Lagrangian 约束方法融入世界模型（DreamerV3）的规划过程，提出三种变体（OSRP / OSRP-Lag / BSRP-Lag），在 Safety-Gymnasium 视觉任务上首次实现近零 cost 性能，同时维持与无约束 DreamerV3 相当的 reward 水平。

## Research question
如何在世界模型框架中有效融合安全约束，使得 Safe RL 算法在视觉观测任务上既能满足安全性（近零 cost）又能保持高任务奖励？

## Method
SafeDreamer 基于 DreamerV3 框架，核心创新在于将 Lagrangian 方法引入世界模型的规划流程。世界模型使用 RSSM（GRU 循环 + 离散 VAE 潜变量）学习环境动态，并额外训练独立的 cost 解码器 C_ϕ 和 cost 值函数 V_ψc。提出三种变体：(1) OSRP 使用约束交叉熵方法（CCEM）在线规划，对采样轨迹执行硬安全约束过滤后最大化 reward；(2) OSRP-Lag 在 OSRP 基础上引入 PID-Lagrangian 乘子动态调节 reward-cost 权衡；(3) BSRP-Lag 使用增广 Lagrangian 方法在后台通过想象 rollout（T=15 步）离线训练安全 actor，避免在线规划的时间开销。训练 2M 环境步数，单块 3090Ti GPU 即可完成。

## Evidence
- reward（任务奖励）和 cost（安全代价）两个主要指标。SafeDreamer BSRP-Lag 相比 LAMBDA 基线实现 94.3% 的 cost 降低（论文 Figure 3），在 SafetyPointGoal1 等任务上达到近零 cost 同时 reward 与无约束 DreamerV3 相当。具体评估 5 个视觉任务和 2 个低维任务，使用 cost rate ρ_c = (∑c_t)/T 跟踪训练全程安全性。（来源：论文 Figure 3, Section 5）
- key_contribution: 论文 Abstract + Section 1: 'the first algorithm to achieve near-zero cost in vision-only tasks within Safety-Gymnasium'
- metrics: 论文 Figure 3: 归一化 reward/cost 曲线，5 seeds 平均；Section 5 实验部分
- reward_conflict_handling: 论文 Section 3 Equation 3-8, Algorithm 1
- method_summary: 论文 Section 3: SafeDreamer 方法描述，三种变体 OSRP/OSRP-Lag/BSRP-Lag
- limitations: 论文 Section 6: Limitations and Future Work
- baselines: 论文 Section 5.1: Baseline Comparison
- code_available: GitHub 仓库 PKU-Alignment/SafeDreamer，102 stars，80+ 模型 checkpoint

## Strengths
(待填写)

## Limitation
1. 每个任务独立训练，跨任务迁移成本高；2. OSRP 在线规划的时间开销限制了实时部署可行性；3. 有限规划视野（finite horizon）导致局部最优和潜在不安全解；4. 世界模型的预测误差在复杂场景下阻碍真正零 cost 的实现；5. OSRP 在需要精巧操控策略的场景中轨迹搜索能力不足。（来源：论文 Section 6 Limitations）

## Key fields
- learning_paradigm: RL
- rl_paradigm: model-based RL / safe RL
- il_paradigm: 不适用（纯 RL 方法）
- policy_type: actor-critic（BSRP-Lag 变体训练安全 actor）+ 在线规划（OSRP/OSRP-Lag 变体使用 CCEM）
- policy_architecture: MLP（actor 和 critic 均为 MLP 网络，在 RSSM 潜空间状态上操作）
- reward_design: multi-objective（reward 和 cost 分离建模）
- action_space: 连续控制（Safety-Gymnasium 环境的连续动作空间）
- observation_space: 视觉任务：图像观测 o_t，经 VAE 编码为离散潜变量 z_t；低维任务：向量观测。模型状态 s_t = {h_t, z_t}（GRU 隐状态 + 潜变量拼接）
- simulator_or_real_world: Safety-Gymnasium（仿真环境）
- closed_loop_eval: yes
- model_type: latent dynamics
- generation_modality: latent
- downstream_use: RL training（在潜空间中训练安全 actor 和进行在线规划）

## Sources
- https://arxiv.org/abs/2307.07176
- https://arxiv.org/html/2307.07176
- https://openreview.net/forum?id=tsE5HLYtYg
- https://github.com/PKU-Alignment/SafeDreamer
- https://sites.google.com/view/safedreamer
- https://proceedings.iclr.cc/paper_files/paper/2024/file/ece182f93af26c64187ba3f7dfd4309a-Paper-Conference.pdf
