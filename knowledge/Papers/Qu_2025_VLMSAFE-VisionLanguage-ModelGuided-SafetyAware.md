---
type: paper
title: 'VLM-SAFE: Vision-Language Model-Guided Safety-Aware Reinforcement Learning
  with World Models for Autonomous Driving'
authors:
- Yansong Qu
- Zilin Huang
- Zihao Sheng
- Jiancong Chen
- Yue Leng
- Samuel Labi
- Sikai Chen
year: 2025
venue: arXiv
venue_tier: tier_4
url: https://arxiv.org/abs/2505.16377
arxiv_id: '2505.16377'
code_repo: https://github.com/ys-qu/vlm-safe
status: extracted
---

## Claim
首个将 VLM 引导的语义安全信号与世界模型结合的离线安全 RL 框架，提出 observe-imagine-evaluate-act 认知循环：CLIP 为每个状态生成安全评分，DreamerV3 世界模型在想象回合中预测安全分数，安全感知的 actor-critic 在高安全分时优化奖励、低安全分时最小化代价。

## Research question
如何在离线安全 RL 中引入视觉-语言模型的语义安全理解，使自动驾驶策略在不进行真实环境交互的情况下同时实现高性能与高安全性？

## Method
VLM-SAFE 遵循 observe-imagine-evaluate-act 的人类认知循环。首先，利用预训练 CLIP 模型计算 BEV 观测图像与安全文本提示（如 'the ego vehicle is driving safely with no car accidents'）之间的余弦相似度，生成每个状态的安全评分。然后将安全评分标注到离线数据集中，训练改进版 DreamerV3 世界模型，使其能在想象回合中同时预测奖励、代价和安全分数。最后，基于安全评分的策略加权机制进行 actor-critic 学习：安全分高时优先最大化奖励（w = ĥ_p(s)·exp(β₁A_r(s,a))），安全分低时优先最小化代价（(1-ĥ_p(s))·exp(-β₂A_c(s,a))），并通过拉格朗日乘子处理代价约束。

## Evidence
- Return（累计奖励）、Cost（累计代价）、CR（碰撞率）、TCF（交通冲突频率）、DCF（危险冲突频率）、CS（碰撞严重度）。VLM-SAFE 在大部分任务上取得最优的 Return-Cost 平衡：相比激进型 baseline（高 Return 但高 Cost/CR），VLM-SAFE 显著降低安全指标；相比保守型 baseline（低 Cost 但极低速度），VLM-SAFE 维持合理机动性。消融实验表明完整模型优于去除 VLM 引导（VL-SAFE-NC）和去除代价约束（VL-SAFE-NCNL）的变体。更大的 CLIP 模型（bigG）在复杂场景中表现更优。[来源: themoonlight.io 文献综述]
- key_contribution: arXiv abs 2505.16377 摘要 + themoonlight.io 文献综述
- method_summary: themoonlight.io 文献综述: 安全评分公式 p_t^VLM = cosine_similarity(CLIP_I(I_t), CLIP_T(T_t)); 策略加权 w = ĥ_p(s)·exp(β₁A_r(s,a)) + (1-ĥ_p(s))·exp(-β₂A_c(s,a))
- architecture: themoonlight.io: 世界模型组件 q_θ(z|h,x), p_θ(z'|h), f_θ(h,z,a), p_θ(x|h,z), p_θ(p|h,z)
- baselines: themoonlight.io: PPO, SAC, DQN, BC, CQL, IQL, DreamerV3, FSOP
- metrics: themoonlight.io: Return, Cost, CR, TCF, DCF, CS; 消融 VL-SAFE-NC, VL-SAFE-NCNL
- foundation_model_used: themoonlight.io: CLIP, bigG 变体在复杂场景中更优
- code_repo: GitHub ys-qu/vlm-safe: 占位仓库, 12 stars, 代码未公开

## Strengths
(待填写)

## Limitation
1. 目前仅在 CarDreamer/CARLA 仿真环境中验证，尚未在真实世界数据集上测试；2. 代码仓库为占位状态，标注'代码将在论文接收后公开'；3. CLIP 安全评分依赖于文本提示的设计，不同提示可能影响安全引导效果；4. 离线数据集的多样性和质量直接影响世界模型的想象准确性。

## Key fields
- learning_paradigm: offline RL + 世界模型（model-based）
- rl_paradigm: offline RL + model-based RL（世界模型想象训练）
- il_paradigm: BC（作为 baseline 之一，非本文方法）
- policy_type: actor-critic（安全感知加权策略）
- policy_architecture: MLP（actor-critic 网络）[uncertain]
- reward_design: 混合：世界模型预测的环境奖励 + VLM 引导的安全约束代价
- action_space: 连续（CarDreamer/CARLA 环境默认连续控制）[uncertain]
- observation_space: BEV 图像（供 CLIP 安全评分和世界模型编码）+ latent（DreamerV3 隐状态）
- simulator_or_real_world: CarDreamer（基于 CARLA）
- closed_loop_eval: yes
- model_type: latent dynamics（改进版 DreamerV3）
- generation_modality: BEV + latent
- downstream_use: RL training（离线安全策略学习）

## Sources
- https://arxiv.org/abs/2505.16377
- https://github.com/ys-qu/vlm-safe
- https://www.themoonlight.io/en/review/vl-safe-vision-language-guided-safety-aware-reinforcement-learning-with-world-models-for-autonomous-driving
- https://ys-qu.github.io/vlsafe-website/
