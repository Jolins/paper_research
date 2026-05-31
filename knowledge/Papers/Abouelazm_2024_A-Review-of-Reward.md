---
type: paper
title: A Review of Reward Functions for Reinforcement Learning in the context of Autonomous
  Driving
authors:
- Ahmed Abouelazm
- Jonas Michel
- J. Marius Zöllner
year: 2024
venue: IEEE Intelligent Vehicles Symposium (IV 2024)
venue_tier: tier_3
doi: 10.48550/arXiv.2405.01440
url: https://arxiv.org/abs/2405.01440
arxiv_id: '2405.01440'
status: extracted
---

## Claim
系统综述自动驾驶 RL 奖励函数文献（70+ 篇论文），将驾驶目标分为 Safety/Comfort/Progress/Traffic Rules 四大类，识别出当前奖励设计的关键缺陷（聚合方式不当、缺乏上下文感知、标准化缺失），并提出 Rulebook、Reward Machine、奖励验证框架三个未来方向。

## Research question
自动驾驶 RL 领域中奖励函数的设计现状如何？存在哪些系统性缺陷？未来改进方向是什么？

## Method
本文是一篇系统综述而非方法论文。核心工作包括：(1) 将自动驾驶奖励函数目标分为 Safety（碰撞惩罚、TTC、近碰撞评估、距离度量、严重性加权）、Comfort（加速度/急动度/转向平滑性惩罚）、Progress（目标到达延迟奖励、行驶距离代理、速度奖励、时间步惩罚）、Traffic Rules（车道保持、限速遵守、车头时距、路权遵守）四大类；(2) 分析奖励聚合方式的三种范式——简单求和（无优先级）、加权求和（需手动调参）、字典序排列（需严格排序与阈值）；(3) 识别关键缺陷：上下文不敏感（无场景切换机制）、经济因素忽视、安全-进度冲突（等待惩罚可能超过碰撞惩罚）、舒适性建模不完整；(4) 提出三个未来方向：Rulebook 替代加权函数、Reward Machine 实现上下文感知、自动化奖励验证框架。

## Evidence
- {'说明': '本文为综述论文，不包含自有实验结果', '综述覆盖': '70+ 篇论文的奖励函数设计方案', '典型公式': {'简单碰撞惩罚_Eq1': 'r_safety = x (if collision), 0 (otherwise)', '速度相关碰撞惩罚_Eq2': 'r_safety = -x * (velocity^2 + 0.5)', 'TTC_安全_Eq3': 'r_safety = f(TTC) if TTC < t, else 0', '简单求和_Eq4': 'r = r_safety + r_progress + r_comfort + r_rules', '加权求和_Eq5': 'r = w_safety*r_safety + w_progress*r_progress + w_comfort*r_comfort + w_rules*r_rules'}}
- taxonomy: Section III (A-D): Safety / Comfort / Progress / Traffic Rules 四大类 — arxiv.org/html/2405.01440
- aggregation_analysis: Section IV-A: 简单求和 / 加权求和 / 字典序排列三种范式 — arxiv.org/html/2405.01440
- context_sensitivity: Section IV-B: '无综述论文对奖励函数进行上下文感知修改' — arxiv.org/html/2405.01440
- future_directions: Section V: Rulebook (V-A) / Reward Machine (V-B) / 验证框架 (V-C) — arxiv.org/html/2405.01440
- formulas: Equations 1-5 — 典型奖励公式 — arxiv.org/html/2405.01440
- venue: IEEE IV 2024 — ieeexplore.ieee.org/document/10588385/
- funding: 德国联邦经济与气候行动部 'KI Wissen' 项目 (19A20020L)

## Strengths
(待填写)

## Limitation
1) 综述范围局限于自动驾驶 RL 的奖励函数，不涵盖模块化架构中的目标函数设计（虽承认局限性可推广）；2) 缺乏定量元分析，以定性综合为主；3) 未系统覆盖 2024 年后出现的 LLM/VLM 辅助奖励设计新范式；4) 未提供跨论文的标准化性能对比表

## Key fields
- learning_paradigm: RL（综述覆盖: DQN, DDPG, PPO 等多种 RL 算法的奖励设计）
- rl_paradigm: N/A（综述覆盖 online RL / offline RL / model-based RL 等多种范式）
- il_paradigm: N/A（综述论文）
- policy_type: N/A（综述覆盖 DQN / DDPG / PPO 等多种策略类型）
- policy_architecture: N/A（综述覆盖多种架构: DQN / DDPG / PPO 等）
- reward_design: 综述分类: 手工设计为主（绝大多数被综述论文），少数使用 IRL 从专家数据恢复权重
- action_space: N/A（综述覆盖离散/连续/轨迹多种动作空间的工作）
- observation_space: N/A（综述覆盖多种观测空间）
- simulator_or_real_world: 综述覆盖: CARLA（最常见）、城市驾驶、高速公路、交叉路口、合流、赛道等多种环境
- closed_loop_eval: N/A（综述论文）
- model_type: N/A（综述论文，非世界模型方法）
- generation_modality: N/A
- downstream_use: N/A

## Sources
- https://arxiv.org/abs/2405.01440
- https://arxiv.org/html/2405.01440
- https://ieeexplore.ieee.org/document/10588385/
