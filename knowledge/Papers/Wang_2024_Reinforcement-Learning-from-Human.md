---
type: paper
title: Reinforcement Learning from Human Feedback for Lane Changing of Autonomous
  Vehicles in Mixed Traffic
authors:
- Yuting Wang
- Lu Liu
- Maonan Wang
- Xi Xiong
year: 2024
venue: arXiv preprint
venue_tier: tier_4
doi: 10.48550/arXiv.2408.04447
url: https://arxiv.org/abs/2408.04447
arxiv_id: '2408.04447'
code_repo: 未公开
status: extracted
---

## Claim
将 RLHF 范式应用于自动驾驶换道场景，通过人类偏好标注训练 LSTM-based reward model 区分保守/激进换道风格，实现可定制的类人换道行为。

## Research question
如何通过人类反馈引导 RL 策略学习不同风格（保守/激进）的换道行为，使自动驾驶车辆在混合交通流中表现出更类人的驾驶特征？

## Method
采用三阶段 RLHF 流程：(1) 使用 PPO 预训练初始换道策略，reward 包含安全（碰撞惩罚 -10）、舒适（换道惩罚 -1）和效率（速度归一化奖励）三个分量；(2) 收集 6,000 组可视化轨迹片段，由人类标注者进行成对偏好比较，训练 LSTM 网络作为 reward model 区分保守/激进风格；(3) 用学习到的 reward model 替代手工 reward，通过 PPO 微调策略（仅优化最后两层线性层，冻结 LSTM 特征提取层）。

## Evidence
- 换道距离分布作为主要评估指标——以 40 米为阈值区分保守/激进风格。障碍物避让场景：激进 RLHF 在 0-40m 范围换道增加 49.1%，保守 RLHF 在 >40m 范围换道增加 6.7%。混合交通场景：激进 RLHF 在 0-40m 范围增加 27.4%，保守 RLHF 在 >40m 范围增加 35.5%（来源：论文评估章节，1,000 次仿真统计）。
- observation_space: 论文方法章节：'S=(v_e,a_e, v_1,a_1,Δy_1,..., n_1,v̄_1,...,n_K,v̄_K)'
- action_space: 论文方法章节：'{a_left, a_right, a_keep, a_acc, a_dec}'，加减速幅度 2 m/s^2
- reward_function: 论文方法章节：'r_s = -C_s (C_s=10) if collision; r_lc = -C_lc (C_lc=1) if lane change; r_e = v/v_max'
- reward_model: 论文 Table 2：learning rate 1e-4, batch size 32, weight decay 1e-5, hidden 8, output 2, Adam optimizer
- ppo_params: 论文 Table 1：batch size 64, steps 64, epochs 64, lr 1e-4, clipping 0.2, gamma 0.99
- evaluation_numbers: 论文评估章节：激进 RLHF 在障碍物场景 0-40m 换道增加 49.1%；保守 RLHF 在混合交通 >40m 增加 35.5%
- scenario_1: 论文实验设置：600m 双车道，初始速度 40km/h，最高 70km/h，障碍物距入口 180m
- scenario_2: 论文实验设置：1000m 多车道，3.75m 车道宽，限速 120km/h，人类车辆最高 72km/h
- authors_affiliation: Yuting Wang/Lu Liu/Xi Xiong: 同济大学道路与交通工程教育部重点实验室；Maonan Wang: 香港中文大学（深圳）理工学院
- hardware: NVIDIA RTX 4070 Ti GPU, PyTorch

## Strengths
(待填写)

## Limitation
仅在 SUMO 仿真器中验证，缺乏真实车辆实验；场景局限于直道换道（障碍物避让和混合交通流），未覆盖交叉口、环岛等复杂场景；人类标注者数量和标注一致性未详细报告；baselines 仅有预训练基准模型，未与其他 RLHF 或 IRL 方法对比。

## Key fields
- learning_paradigm: RL + RLHF（hybrid）
- rl_paradigm: online RL（PPO 预训练 + RLHF 微调）
- il_paradigm: 不适用（非 IL 方法）
- policy_type: PPO（LSTM + 线性层）
- policy_architecture: LSTM + MLP（LSTM 特征提取 + 两层线性层输出动作）
- reward_design: learned reward（LSTM reward model 从人类偏好学习）
- action_space: 离散（5 个动作：左换道、右换道、保持车道、加速 2m/s^2、减速 2m/s^2）
- observation_space: vectorized：自车速度 v_e 和加速度 a_e（2 维）+ 3 辆前方车辆各自的速度 v_i、加速度 a_i、横向偏移 Δy_i（9 维）+ K 条车道各自的车辆数 n_j 和平均速度 v̄_j（2K 维），总维度 11+2K
- simulator_or_real_world: SUMO（Simulation of Urban Mobility）
- closed_loop_eval: yes
- model_type: 不适用（非世界模型论文）
- generation_modality: 不适用
- downstream_use: 不适用

## Sources
- https://arxiv.org/abs/2408.04447
- https://arxiv.org/html/2408.04447v1
