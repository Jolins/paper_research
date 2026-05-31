---
type: paper
title: 'Driving Beyond Privilege: Distilling Dense-Reward Knowledge into Sparse-Reward
  Policies'
authors:
- Feeza Khan Khanzada
- Jaerock Kwon
year: 2025
venue: arXiv preprint
venue_tier: tier_4
doi: 10.48550/arXiv.2512.04279
url: https://arxiv.org/abs/2512.04279
arxiv_id: '2512.04279'
code_repo: 未公开发布，论文声称将释放环境定义与配置文件
status: extracted
---

## Claim
提出 reward-privileged world model distillation 两阶段框架：教师用稠密特权奖励训练 DreamerV3 世界模型，仅将其隐空间动力学蒸馏到学生中，学生从零开始仅用稀疏任务奖励训练策略。解耦了特权信息进入点（教师训练阶段的奖励）与部署策略的优化目标（稀疏任务奖励），避免了行为偏置的继承。

## Research question
如何利用仿真器定义的稠密特权奖励加速世界模型学习，同时避免策略对稠密信号过拟合并在稀疏部署指标上失败？

## Method
两阶段框架。阶段一：教师 DreamerV3 agent 在稠密特权奖励（含横向偏差惩罚、航向误差、速度对齐、车道入侵/碰撞惩罚、进度奖励等）下训练至收敛后冻结所有参数。阶段二：学生 agent 独立初始化，仅在稀疏二值奖励（到达目标=1，否则=0）下训练策略；但其世界模型通过蒸馏损失正则化，对齐教师的隐空间动力学（后验/先验的确定性与随机性分量）。学生不模仿教师的动作或价值函数，仅继承世界动力学知识。架构采用 DreamerV3 循环状态空间模型（RSSM），含 4096 维确定性分量与 32x32 类别型随机分量。

## Evidence
- {'车道保持_未见路线_Town07': {'Sparse+D（本文方法）': {'success_rate': '49.52% ± 1.40', 'collisions_per_km': '9.68 ± 0.39', 'lane_inv_per_km': '68.97 ± 40.93', 'off_centre_m': '0.736 ± 0.014'}, 'Dense_教师': {'success_rate': '40.30% ± 1.96', 'collisions_per_km': '10.0 ± 0.13', 'lane_inv_per_km': '68.76 ± 40.71', 'off_centre_m': '0.82 ± 0.02'}, 'Sparse_从零': {'success_rate': '1.17% ± 1.65', 'collisions_per_km': '22.94 ± 2.72', 'lane_inv_per_km': '225.58 ± 8.14', 'off_centre_m': '0.970 ± 0.061'}, 'Sparse+HER': {'success_rate': '45.52% ± 2.05', 'collisions_per_km': '16.87 ± 1.42', 'lane_inv_per_km': '168.40 ± 3.66', 'off_centre_m': '0.706 ± 0.009'}, '来源': 'Table I'}, '车道保持_已见路线_Town07': {'Sparse+D（本文方法）': {'success_rate': '92.48% ± 3.83', 'collisions_per_km': '0.41 ± 0.33', 'off_centre_m': '0.071 ± 0.001'}, 'Dense_教师': {'success_rate': '69.51% ± 4.99', 'collisions_per_km': '2.61 ± 3.69', 'off_centre_m': '0.079 ± 0.003'}, '来源': 'Table I'}, '超车_未见路线_Town04': {'Sparse+D（本文方法）': {'success_rate': '6.17% ± 0.85', 'overtaken_rate': '11.03% ± 0.79', 'collisions_per_km': '27.31 ± 0.47', 'lane_inv_per_km': '304.65 ± 0.86', 'off_centre_m': '0.498 ± 0.002'}, 'Dense_教师': {'success_rate': '0.23% ± 0.22', 'overtaken_rate': '0.68% ± 0.25', 'collisions_per_km': '28.49 ± 1.64', 'lane_inv_per_km': '387.84 ± 13.10', 'off_centre_m': '0.630 ± 0.004'}, '来源': 'Table II'}, '超车_已见路线_Town04': {'Sparse+D（本文方法）': {'success_rate': '93.15% ± 0.43', 'overtaken_rate': '93.28% ± 0.48'}, 'Dense_教师': {'success_rate': '95.29% ± 1.03', 'overtaken_rate': '71.24% ± 0.43'}, '来源': 'Table II'}, '关键提升': '未见车道保持路线: 相对 Dense 教师提升 ~23%（成功率 49.52% vs 40.30%）；未见超车路线: 成功率 27x 提升（6.17% vs 0.23%）；已见车道保持路线: 相对提升 33%（92.48% vs 69.51%）'}
- metrics: Table I (lane following) 和 Table II (overtaking) — arxiv.org/html/2512.04279
- method_summary: Section III (Methodology) — arxiv.org/html/2512.04279
- reward_components: Section III-C (Reward Design) — arxiv.org/html/2512.04279
- action_space: Section IV-A (Experimental Setup) — arxiv.org/html/2512.04279
- observation_space: Section IV-A — 128x128 semantic BEV from 20m height
- code_availability: Section IV-F — 承诺释放环境定义与配置文件，但截至 2026-04 未见公开仓库
- limitations: Section V (Discussion) — HER + distillation 失败现象

## Strengths
(待填写)

## Limitation
1) HER 与蒸馏结合会产生对抗性交互导致完全失败（成功率 < 2%）；2) 超车未见路线绝对成功率仍较低（6.17%）；3) 仅在单 ego 车辆（无交通流）或单前车场景测试；4) 离散动作空间（10 个动作）限制了精细控制能力；5) 仅在 CARLA 单一仿真器上验证

## Key fields
- learning_paradigm: RL（model-based RL + 知识蒸馏）
- rl_paradigm: model-based RL（DreamerV3 + 世界模型蒸馏）
- il_paradigm: N/A（本文非 IL 方法）
- policy_type: actor-critic（DreamerV3 式想象空间中的 actor-critic）
- policy_architecture: MLP（DreamerV3 actor-critic 在隐空间中使用 MLP）
- reward_design: 两阶段：教师用手工设计稠密奖励 + 学生用稀疏二值奖励
- action_space: 离散 10 动作网格：油门 {0.0, 0.3} x 转向 {-0.2, -0.1, 0, 0.1, 0.2}
- observation_space: 128x128 语义鸟瞰图（BEV，20m 高度）+ 二值碰撞/车道入侵标志
- simulator_or_real_world: CARLA 0.9.15
- closed_loop_eval: yes
- model_type: latent dynamics（DreamerV3 循环状态空间模型 RSSM）
- generation_modality: latent（隐空间动力学预测，非显式生成视频/点云）
- downstream_use: RL training（在想象空间中训练 actor-critic 策略）

## Sources
- https://arxiv.org/abs/2512.04279
- https://arxiv.org/html/2512.04279
