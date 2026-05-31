---
type: paper
title: 'IRL-DAL: Safe and Adaptive Trajectory Planning for Autonomous Driving via
  Energy-Guided Diffusion Models'
authors:
- Seyed Ahmad Hosseini Miangoleh
- Amin Jalal Aghdasian
- Farzaneh Abdollahi
year: 2026
venue: arXiv 2026
venue_tier: tier_4
url: https://arxiv.org/abs/2601.23266
arxiv_id: '2601.23266'
code_repo: 作者声称将公开代码，但截至 2026-04-16 尚未发现公开仓库链接
status: extracted
---

## Claim
提出统一 IRL + 扩散模型 + on-policy RL 的四组件框架（混合 IL-IRL-RL 训练 + 扩散安全规划器 DAL + 可学习自适应掩码 LAM + 安全感知经验修正 SAEC），实现安全自适应的自动驾驶轨迹规划。

## Research question
如何在自动驾驶中统一逆强化学习的意图恢复、扩散模型的安全轨迹生成和在线 RL 的策略优化，同时保证安全性和自适应性？

## Method
IRL-DAL 包含四个核心组件：(1) 混合 IL-IRL-RL 训练流程——首先通过 FSM 专家控制器的行为克隆进行 20,000 步模仿预训练，然后进行 30,000 步 IRL-PPO 微调，使用混合奖励 r_t = 0.7*r_env + 0.3*r_irl（环境反馈 + GAIL 判别器信号）；(2) 扩散自适应前瞻规划器（DAL）——条件 1D U-Net 扩散规划器，在高风险状态（d_min < 3.0m 或偏离车道 > 120px）激活，通过五项能量函数（车道保持、LiDAR 避障、控制平滑性、稳定性、专家对齐）进行能量引导采样生成安全轨迹；(3) 可学习自适应掩码（LAM）——基于归一化车速和危险等级动态调制视觉空间注意力，作为第四通道拼接到 RGB 输入；(4) 安全感知经验修正（SAEC）——扩散动作执行防止碰撞的同时，FSM 专家标注边界情况的正确恢复动作存入经验池用于策略学习。

## Evidence
- 成功率 96.3%（±1.2%），碰撞率 0.05/千步（±0.03），平均奖励 180.7（±2.9），平均位移误差 ADE 2.45m（±0.18），最终位移误差 FDE 5.1m（±0.41）—— 来源：论文实验结果表
- metrics: 论文实验结果表：Mean Reward 180.7±2.9, Collisions/1k 0.05±0.03, Success% 96.3±1.2, ADE 2.45±0.18, FDE 5.1±0.41
- ablation: 论文消融实验表：FSM replay +41% reward/-52% collisions; +Diffusion +29% reward/-50% collisions; +LAM+SAEC +16% reward/-67% collisions
- reward_weights: 论文 hybrid reward 公式：r_t = w_env*r_env + w_irl*r_irl, w_env=0.7, w_irl=0.3
- energy_terms: 论文 Equation 17: E = E_lane + E_lidar + E_jerk + E_stability + E_expert
- training_steps: 论文训练流程：N_imitation=20,000步, N_mixed=30,000步, 总计50,000步

## Strengths
(待填写)

## Limitation
仅在 Webots 仿真器中评估，未涉及真实世界部署；未与外部 baseline 方法（如 CARLA 上的主流方法）进行对比；论文未明确讨论 sim-to-real 迁移、计算成本或向物理车辆的扩展；仿真环境相对简单（64x64 图像分辨率）

## Key fields
- learning_paradigm: hybrid
- rl_paradigm: inverse RL + online RL（混合范式：IRL 恢复意图奖励 + PPO 在线优化）
- il_paradigm: BC + inverse RL / GAIL
- policy_type: actor-critic / PPO
- policy_architecture: MLP（RGB+LiDAR+运动学融合后经 MLP 编码为 512 维状态，actor-critic MLP 输出）
- reward_design: 混合（环境手工奖励 + IRL 学习奖励）
- action_space: 连续（二维连续向量 [steering, speed]）
- observation_space: raw sensor（多模态：64×64 RGB 前向摄像头 + 180 束 LiDAR 扫描 + 自车运动学信息，融合后经 MLP 编码为 512 维状态向量）
- simulator_or_real_world: Webots
- closed_loop_eval: yes
- model_type: latent dynamics（扩散模型用于安全轨迹规划，非用于世界模型预测）
- generation_modality: 轨迹序列（条件 1D U-Net 生成安全运动序列）
- downstream_use: planning（扩散模型直接用于安全轨迹规划，非数据增强或 RL 训练）

## Sources
- https://arxiv.org/abs/2601.23266
- https://arxiv.org/html/2601.23266
