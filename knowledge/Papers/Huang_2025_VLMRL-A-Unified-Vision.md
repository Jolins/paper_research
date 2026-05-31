---
type: paper
title: 'VLM-RL: A Unified Vision Language Models and Reinforcement Learning Framework
  for Safe Autonomous Driving'
authors:
- Zilin Huang
- Zihao Sheng
- Yansong Qu
- Junwei You
- Sikai Chen
year: 2025
venue: 'Transportation Research Part C: Emerging Technologies'
venue_tier: tier_2
url: https://arxiv.org/abs/2412.15544
arxiv_id: '2412.15544'
code_repo: https://github.com/zihaosheng/VLM-RL
status: extracted
---

## Claim
提出首个将视觉语言模型（VLM）与强化学习统一用于 CARLA 端到端驾驶策略学习的框架 VLM-RL。核心创新为对比语言目标（CLG）即奖励范式：利用正向和负向语言目标与 CLIP（ViT-bigG-14）的余弦相似度生成语义奖励信号，结合分层奖励合成整合车辆状态信息。通过批处理优化解耦 VLM 推理与 RL 训练循环，实现碰撞率降低 10.5%、路线完成率提升 104.6%。

## Research question
如何利用预训练视觉语言模型生成驾驶奖励信号以替代人工设计的奖励函数，同时保证安全性和对未知场景的泛化能力？

## Method
VLM-RL 使用预训练的 OpenCLIP ViT-bigG-14 模型作为奖励信号来源。核心是对比语言目标（CLG）即奖励范式：定义正向语言目标（'the road is clear with no car accidents'）和负向语言目标（'two cars have collided'），将 BEV 语义分割图像通过视觉编码器映射到共享潜在空间，计算与正/负语言编码的余弦相似度之差作为语义奖励。分层奖励合成分两阶段：Phase I 将语义奖励归一化到 [0,1]（阈值 θ_min=-0.03, θ_max=0.0），Phase II 将归一化语义奖励与车辆状态因子（速度匹配、车道中心偏差、航向角对齐、横向稳定性）相乘得到最终奖励。采用 SAC 算法训练，策略网络包含 6 层 CNN（处理 BEV 图像）+ MLP（处理自车状态和导航路点）+ 拼接后的策略头。批处理优化将 VLM 推理与主 RL 循环解耦：CLG 嵌入在训练开始时一次性计算，BEV 图像奖励通过异步批处理定期更新。

## Evidence
- {'collision_rate_reduction': '10.5%（相对最优 baseline）', 'route_completion_increase': '104.6%（相对最优 baseline）', 'average_speed': '17.4 km/h [uncertain]', 'collision_speed': '2.6 km/h [uncertain]', 'route_completion_score': '4.4 [uncertain]', 'source': '论文 Section 5 实验结果'}
- metrics: Section 5 实验结果 + 项目主页展示数据
- method_summary: Section 3 (Method) 和 Section 4 (Reward Design)
- reward_design: Section 4 CLG-as-Reward 和 Hierarchical Reward Synthesis
- baselines: Section 5.3 Baseline Methods
- code_available: GitHub 仓库 https://github.com/zihaosheng/VLM-RL 已公开
- venue: ScienceDirect 页面确认已被 Transportation Research Part C 接收（2025.08）
- authors_affiliation: University of Wisconsin-Madison 和 Purdue University

## Strengths
(待填写)

## Limitation
依赖 VLM 的零样本语义理解能力（假设 CLIP 能正确判断驾驶场景安全性）；归一化阈值（θ_min=-0.03, θ_max=0.0）为经验设定；车辆状态奖励组件仍需手动指定（虽比完全手工设计奖励更具泛化性）；仅在 CARLA 仿真环境中评测，未进行实车验证。

## Key fields
- learning_paradigm: RL
- rl_paradigm: online RL
- il_paradigm: 不适用（纯 RL 方法）
- policy_type: SAC（同时验证 PPO 兼容性）
- policy_architecture: hybrid（6 层 CNN 处理 BEV 语义分割 + MLP 处理自车状态和导航路点 + 拼接后全连接策略头）
- reward_design: VLM-evaluated + 混合（CLIP 语义评估 + 车辆状态手工因子的分层合成）
- action_space: 连续（2D，[-1,1]²）—— 转向角（-1=最大左转, +1=最大右转）+ 油门/刹车（-1=全刹车, +1=全油门）
- observation_space: BEV 语义分割图像 + 自车状态（转向角、油门值、车速）+ 未来 15 个导航路点（相对自车坐标系的 (x,y) 坐标）
- simulator_or_real_world: CARLA（0.9.13 版本）
- closed_loop_eval: yes
- model_type: 不适用（非世界模型论文）
- generation_modality: 不适用
- downstream_use: 不适用

## Sources
- https://arxiv.org/abs/2412.15544
- https://arxiv.org/html/2412.15544v1
- https://github.com/zihaosheng/VLM-RL
- https://www.huang-zilin.com/VLM-RL-website/
- https://www.sciencedirect.com/science/article/abs/pii/S0968090X25003250
