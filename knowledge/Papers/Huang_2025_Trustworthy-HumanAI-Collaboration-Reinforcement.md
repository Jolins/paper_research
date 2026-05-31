---
type: paper
title: 'Trustworthy Human-AI Collaboration: Reinforcement Learning with Human Feedback
  and Physics Knowledge for Safe Autonomous Driving'
authors:
- Zilin Huang
- Zihao Sheng
- Sikai Chen
year: 2025
venue: 'Transportation Research Part C: Emerging Technologies'
venue_tier: tier_2
doi: 10.1016/S0968-090X(25)00266-9
url: https://arxiv.org/abs/2409.00858
arxiv_id: '2409.00858'
code_repo: https://github.com/zilin-huang/PE-RLHF
status: extracted
---

## Claim
提出 PE-RLHF 框架，首次将物理模型（IDM+MOBIL 交通流模型）与人类反馈协同融入 RL 训练循环，采用 reward-free 的代理价值函数捕获人类偏好，并通过动态动作选择机制在人类反馈质量退化时提供可信的安全性能下界。

## Research question
如何在人类反馈质量不完美甚至退化的条件下，仍能学到安全、高效、可泛化的自动驾驶策略？

## Method
PE-RLHF 框架包含三个核心组件：(1) 物理增强人机协作范式（PE-HAI），在人类介入时通过集成 Q 网络动态选择人类动作或物理模型（IDM+MOBIL）动作中 Q 值更高者；(2) Reward-free 价值网络学习，使用代理 Q 函数从混合行为策略中捕获人类偏好而非手动设计奖励函数；(3) 最小干预机制，显式优化以降低人类认知负担。理论上证明了混合行为策略回报的界以及人机共控下状态分布偏移的约束。

## Evidence
- 主要指标：episodic return（回合回报）、episodic safety cost（回合安全代价）、success rate（成功率）、safety violation rate（安全违规率）。PE-RLHF 在所有指标上达到 SOTA 表现，训练数据需求减少 74%，训练时间仅需 1 小时（对比传统 RL 的 30+ 小时）。episodic safety cost 为 0.47（来源：项目主页）。
- venue: ScienceDirect 页面确认发表于 Transportation Research Part C
- code_repo: GitHub 仓库包含完整代码，MIT 许可，使用 MetaDrive 环境
- reward_design: 论文 Section 4-5 详述 reward-free proxy value function 方法
- baselines: GitHub README 列出全部 baseline 实现：SAC/PPO/PPO-Lag/SAC-Lag/BC/CQL/GAIL/IWR/HG-DAgger/HACO
- expert_data: GitHub README: '100% success rate, 388.16 episodic return, 0.03 safety violation rate, approximately 49,000 transitions'
- training_efficiency: 项目主页: '训练数据需求减少 74%，训练时间仅需 1 小时'
- human_quality_robustness: 论文 Section 6.7 敏感性分析测试了 60%/80%/100% 人类导师熟练度
- physics_model: 论文 Section 3 详述 IDM（纵向）和 MOBIL（横向）交通流模型集成

## Strengths
(待填写)

## Limitation
物理模型（IDM+MOBIL）能处理大部分常规驾驶场景但对长尾事件的覆盖有限；安全性保证受限于物理模型本身的精度范围；当前框架专注于驾驶策略学习，尚未扩展到更广泛的安全关键领域。

## Key fields
- learning_paradigm: RL + human-in-the-loop（hybrid）
- rl_paradigm: online RL（human-in-the-loop）
- il_paradigm: 不适用（非纯 IL 方法，但 warmup 阶段使用 BC 热启动）
- policy_type: actor-critic（集成 Q 网络 + 策略网络）
- policy_architecture: MLP（集成 Q 网络 + 策略网络，具体架构细节参见代码实现）
- reward_design: reward-free（代理价值函数）+ 物理模型约束
- action_space: 连续（油门/转向控制命令）
- observation_space: 结构化向量（vectorized）：包含自车状态、周围车辆信息、道路环境信息
- simulator_or_real_world: MetaDrive
- closed_loop_eval: yes
- model_type: 不适用（非世界模型论文）
- generation_modality: 不适用
- downstream_use: 不适用

## Sources
- https://arxiv.org/abs/2409.00858
- https://arxiv.org/html/2409.00858v2
- https://github.com/zilin-huang/PE-RLHF
- https://www.huang-zilin.com/PE-RLHF-website/
- https://www.sciencedirect.com/science/article/abs/pii/S0968090X25002669
