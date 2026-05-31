---
type: paper
title: 'Balancing Progress and Safety: A Novel Risk-Aware Objective for RL in Autonomous
  Driving'
authors:
- Ahmed Abouelazm
- Jonas Michel
- Helen Gremmelmaier
- Tim Joseph
- Philip Schörner
- J. Marius Zöllner
year: 2025
venue: IEEE Intelligent Vehicles Symposium (IV 2025)
venue_tier: tier_3
doi: 10.1109/IV64158.2025.11097688
url: https://arxiv.org/abs/2505.06737
arxiv_id: '2505.06737'
status: extracted
---

## Claim
提出层次化、归一化的奖励目标框架，并引入基于二维椭球函数与扩展 RSS（Responsibility-Sensitive Safety）概念的风险感知目标函数，将碰撞前的风险行为也纳入奖励信号。在无信号灯交叉路口场景中碰撞率平均降低 21%。

## Research question
如何设计奖励函数使 RL agent 不仅在碰撞时受到惩罚，还能在碰撞前的风险行为阶段就获得安全引导信号？

## Method
提出分层奖励架构，将驾驶目标按优先级分为终端条件（碰撞/出路/成功）、L0 交通规则遵守、L1 进度、L1* 风险感知（核心创新）、L2 驾驶风格、L3 舒适性六个层次，层间权重用指数衰减 beta^(i-1) 分配。核心创新是 L1* 层的二维椭球风险函数，建模几何安全余量（固定间距）和动态安全余量（基于速度/加速度的最坏情况停车距离分析，扩展 RSS 概念）。针对同向跟车、对向驶来、交叉路口、静态障碍物四类交互场景分别设计椭球参数。使用 DQN + TransFuser 骨干网络，离散动作空间输出期望速度与横向偏移，经 Frenet 规划器生成轨迹后由 PID 控制器跟踪。

## Evidence
- {'交通密度_0.5': {'L_complete（本文方法）': {'success_rate': '73.1%', 'collision_rate': '19.6%', 'off_road_rate': '7.3%', 'cumulative_reward': '0.78 ± 1.53', 'route_progress': '0.79 ± 0.25', 'avg_velocity_m_s': '3.47 ± 0.67'}, 'L0-3（无风险感知）': {'success_rate': '64.0%', 'collision_rate': '35.5%', 'off_road_rate': '0.2%', 'cumulative_reward': '0.21 ± 1.98', 'route_progress': '0.72 ± 0.30', 'avg_velocity_m_s': '3.26 ± 0.67'}, 'L0-1（仅规则+进度）': {'success_rate': '34.2%', 'collision_rate': '42.5%', 'off_road_rate': '23.2%', 'cumulative_reward': '-1.07 ± 2.86', 'route_progress': '0.57 ± 0.34', 'avg_velocity_m_s': '2.75 ± 0.77'}, '来源': 'Table I'}, '交通密度_0.75': {'L_complete（本文方法）': {'success_rate': '60.6%', 'collision_rate': '30.5%', 'cumulative_reward': '0.32 ± 1.69', 'route_progress': '0.71 ± 0.30'}, 'L0-3（无风险感知）': {'success_rate': '45.5%', 'collision_rate': '53.9%', 'cumulative_reward': '-0.49 ± 2.23', 'route_progress': '0.60 ± 0.34'}, '来源': 'Table I'}, '交通密度_1.0': {'L_complete（本文方法）': {'success_rate': '48.4%', 'collision_rate': '38.8%', 'cumulative_reward': '-0.10 ± 1.82', 'route_progress': '0.63 ± 0.32'}, 'L0-3（无风险感知）': {'success_rate': '36.3%', 'collision_rate': '62.7%', 'cumulative_reward': '-1.04 ± 2.43', 'route_progress': '0.52 ± 0.35'}, '来源': 'Table I'}, '关键提升': '碰撞率平均降低 21%（across 三种交通密度）；成功率在所有密度下均最高（73.1%/60.6%/48.4%）；路径完成度在所有密度下均最优'}
- metrics: Table I (hold-out intersection evaluation) — arxiv.org/html/2505.06737
- reward_components: Section III, Equations 1-20 — arxiv.org/html/2505.06737
- method_summary: Section III (Method) — 层次化奖励结构 + 椭球风险函数 + RSS 扩展
- action_space: Section III — 离散 (v_f, d_f) → Frenet planner → PID
- observation_space: Section III — RGB 128x128 + LiDAR 128x128 grid + vehicle measurements + nav commands
- venue: Semantic Scholar API — IEEE IV 2025, DOI: 10.1109/IV64158.2025.11097688
- parameters: Table II — 完整超参数表（beta=0.25, P=4, v_max=6.0, rho=0.3s 等）

## Strengths
(待填写)

## Limitation
1) 评估仅限于无信号灯交叉路口场景；2) 使用离散动作空间（DQN）限制了连续控制精度；3) 无真实世界验证；4) 未讨论参数敏感性与迁移学习；5) L_complete 在高密度时出路率（off-road 12.8%）高于 L0-3（0.0%），风险回避可能导致过度保守

## Key fields
- learning_paradigm: RL
- rl_paradigm: online RL
- il_paradigm: N/A（本文非 IL 方法）
- policy_type: DQN（Deep Q-Network）+ TransFuser 骨干网络
- policy_architecture: TransFuser + DQN（跨注意力融合 RGB 与 LiDAR 特征，输出离散 Q 值）
- reward_design: 手工设计 + 层次化 + multi-objective
- action_space: 离散（输出期望速度 v_f 与横向偏移 d_f 作为边界条件，经 Frenet 空间规划器生成轨迹 + PID 跟踪）
- observation_space: multi-modal: 前视 RGB 128x128 + LiDAR 128x128 栅格图（2 层高度 bin）+ 车辆纵向/角速度 + 纵向/横向加速度 + 离散导航指令
- simulator_or_real_world: CARLA（Town04）
- closed_loop_eval: yes
- model_type: N/A（本文非世界模型方法）
- generation_modality: N/A
- downstream_use: N/A

## Sources
- https://arxiv.org/abs/2505.06737
- https://arxiv.org/html/2505.06737
- https://api.semanticscholar.org/graph/v1/paper/ArXiv:2505.06737
