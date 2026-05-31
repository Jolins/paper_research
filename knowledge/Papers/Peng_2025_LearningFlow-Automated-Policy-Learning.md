---
type: paper
title: 'LearningFlow: Automated Policy Learning Workflow for Urban Driving with Large
  Language Models'
authors:
- Zengqi Peng
- Yubin Wang
- Xu Han
- Lei Zheng
- Jun Ma
year: 2025
venue: arXiv preprint
venue_tier: tier_4
url: https://arxiv.org/abs/2501.05057
arxiv_id: '2501.05057'
status: extracted
---

## Claim
提出 LearningFlow 框架，利用多个 LLM agent（GPT-4o）协作自动生成课程序列和奖励函数，替代人工奖励设计。框架包含课程分析/生成 agent 和奖励分析/生成 agent 四个专用 LLM agent，通过记忆模块实现闭环反馈，在 CARLA 仿真器中高密度交通场景下显著提升 RL 训练的成功率和样本效率。

## Research question
如何利用 LLM 的广泛知识库自动化 RL 训练中的课程设计和奖励函数生成，从而避免人工设计奖励的繁琐过程并提升复杂城市驾驶场景下的策略学习效率？

## Method
LearningFlow 采用四个专用 LLM agent（均基于 GPT-4o）协作完成 RL 训练流程：(1) 课程分析 agent 评估训练进展和课程适配性；(2) 课程生成 agent 通过 epsilon-greedy 策略从两层课程集（交通密度 x 周围车辆运动模式）中选取训练场景；(3) 奖励分析 agent 检查策略表现并给出奖励组件调整建议；(4) 奖励生成 agent 设计可执行的奖励函数代码。所有 agent 共享记忆模块存储推理结果、课程记录、奖励函数和训练指标，形成闭环反馈。RL 策略（PPO）在离散动作空间中输出路点选择、参考速度和换道决策，由底层 MPC 控制器（CasADi + IPOPT）将决策转换为执行轨迹和控制命令。

## Evidence
- {'success_rate': {'description': '任务完成率（%）', 'LearningFlow_overtaking_high': '85%', 'LearningFlow_merging_high': '87%', 'Vanilla_PPO_overtaking_high': '62%', 'Vanilla_PPO_merging_high': '68%', 'AutoReward_iter5_overtaking_high': '70%', 'AutoReward_iter5_merging_high': '71%', 'source': 'Table I'}, 'collision_rate': {'description': '碰撞率（%）', 'LearningFlow_overtaking_high': '15%', 'LearningFlow_merging_high': '13%', 'Vanilla_PPO_overtaking_high': '38%', 'Vanilla_PPO_merging_high': '32%', 'AutoReward_iter5_overtaking_high': '30%', 'AutoReward_iter5_merging_high': '29%', 'source': 'Table I'}, 'algorithm_generalization': {'description': '不同 RL 算法的泛化性能（超车任务 High 密度）', 'LearningFlow_DQN_success': '81%', 'Vanilla_DQN_success': '59%', 'LearningFlow_SAC_success': '79%', 'Vanilla_SAC_success': '63%', 'source': 'Table II'}}
- metrics: Table I 和 Table II（论文正文）
- method_summary: Section III (Methodology) 和 Figure 1-4
- action_space: Section III-C (Action Space) 和 Equation 描述
- curriculum_design: Section III-B (Curriculum Generation) 和 Equation 6
- reward_design: Section III-D (Reward Generation) 和 Figure 4
- limitations: Section V (Conclusion) 和 Figure 6 (failure cases)
- baselines: Section IV-B (Baseline Methods) 和 Table I-II
- authors_affiliation: HKUST(GZ) Robotics and Autonomous Systems Thrust; HKUST CSE Department

## Strengths
(待填写)

## Limitation
成功率随周围车辆数量增加而下降；DQN 在多维离散动作空间中表现不佳；SAC 在多维离散动作空间中固有受限；LLM 可能误解交通密度对奖励函数的影响方向（反转运算符）或不当加权导致累积值超过任务完成奖励；未来工作计划引入扩散模型以增强多模态决策能力。

## Key fields
- learning_paradigm: RL
- rl_paradigm: online RL
- il_paradigm: 不适用（纯 RL 方法，无模仿学习）
- policy_type: PPO（同时验证 DQN 和 SAC 的适配性）
- policy_architecture: MLP（Actor-Critic，2 隐藏层 256+128 单元，PyTorch 实现）
- reward_design: LLM-generated（GPT-4o 自动生成奖励函数代码）
- action_space: 离散（多维离散：3 个子动作空间）—— 路点选择（5 个最近路点）、参考速度（5 档：0, vlimit/4, vlimit/2, 3vlimit/4, vlimit）、换道（左/保持/右）
- observation_space: vectorized（运动学状态向量）—— 自车坐标(X,Y)、速度、航向角；周围车辆相对差值(δx, δy, δv, δψ)；与目标位置的相对差值
- simulator_or_real_world: CARLA
- closed_loop_eval: yes
- model_type: 不适用（非世界模型论文）
- generation_modality: 不适用
- downstream_use: 不适用

## Sources
- https://arxiv.org/abs/2501.05057
- https://arxiv.org/html/2501.05057v1
- https://www.themoonlight.io/en/review/learningflow-automated-policy-learning-workflow-for-urban-driving-with-large-language-models
