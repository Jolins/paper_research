---
type: paper
title: 'IRL-VLA: Training an Vision-Language-Action Policy via Reward World Model'
authors:
- Anqing Jiang
- Yu Gao
- Yiru Wang
- Zhigang Sun
- Shuo Wang
- Yuwen Heng
- Hao Sun
- Shichen Tang
- Lijuan Zhu
- Jinhao Chai
- Jijun Wang
- Zichong Gu
- Hao Jiang
- Li Sun
year: 2025
venue: arXiv 2025
venue_tier: tier_4
url: https://arxiv.org/abs/2508.06571
arxiv_id: '2508.06571'
code_repo: https://github.com/IRL-VLA/IRL-VLA
status: extracted
---

## Claim
提出三阶段范式：VLA 模仿学习预训练 -> 逆强化学习构建轻量级奖励世界模型（RWM）-> PPO 强化学习闭环微调。通过 IRL 从多样化策略中学习 RWM，绕过高保真传感器仿真的领域差距问题，实现无仿真器的闭环奖励计算。CVPR2025 自动驾驶大挑战赛亚军，NAVSIM v2 端到端驾驶 SOTA。

## Research question
如何在不依赖高保真传感器仿真的情况下，将 VLA 策略从开环模仿学习提升到闭环强化学习？如何构建轻量级奖励世界模型实现高效闭环奖励计算？

## Method
IRL-VLA 采用三阶段训练范式。第一阶段（模仿策略学习）：设计 VLA 架构包含三个模块——(a) 基于 Senna-VLM 框架的语义推理模块提供多视角语言指令，(b) 基于 V2-99 骨干 + BEV 视觉编码器的 3D 几何推理模块提取检测/地图 token，(c) 统一扩散轨迹规划器输出未来航路点序列 P={p_0,...,p_L}（每个 p_i=(x_i,y_i,θ_i)）；在人类示范数据上进行模仿学习预训练。第二阶段（逆环境学习）：通过 IRL 从多样化策略中构建轻量级奖励世界模型 RWM，架构镜像主智能体，以多视角摄像头输入和预测轨迹为输入，通过八个独立 MLP 头分别预测 EPDMS 八项指标（NC/DAC/DDC/TLC/EP/TTC/LK/HC），训练损失为预测与真实仿真器分数的 L2 距离。第三阶段（闭环强化学习）：使用 PPO（ε=0.2, γ=0.99, λ_GAE=0.95）进行策略微调，损失函数为 L=L_RL + w_IL*L_IL（最优 w_IL=0.5），加入 KL 散度正则化防止灾难性遗忘，组标准化优势值稳定训练。

## Evidence
- NAVSIM v2 navhard 上 IRL-VLA-RL：EPDMS 74.9, NC 96.9, DAC 91.3, DDC 99.1, TLC 99.6, EP 96.2, TTC 96.2, LK 98.0, HC 97.3, EC 72.4。IRL-VLA-PT（仅预训练）：EPDMS 74.4, EP 83.9, EC 76.0。CVPR2025 自动驾驶大挑战赛 EPDMS 45.0 获亚军 —— 来源：论文 Table 1 + CVPR2025 Grand Challenge 结果
- navsim_results: 论文 Table 1: IRL-VLA-RL EPDMS 74.9 on navhard
- ablation_architecture: 论文 Table 2: 3D only 70.0 → +Semantic 71.4 → +Diffusion 74.4 EPDMS
- ablation_wil: 论文 Table 3: w_IL=1.0→73.9, w_IL=0.5→74.9(best), w_IL=0.1→73.4 EPDMS
- cvpr_challenge: CVPR2025 Autonomous Grand Challenge: EPDMS 45.0, 1st runner up
- training_hardware: 8 NVIDIA A100 GPUs
- rwm_design: 论文 Stage 2: 8个独立MLP头预测EPDMS各子指标，L2损失训练

## Strengths
(待填写)

## Limitation
论文隐含讨论的局限：(1) RWM 基于数据驱动学习，其泛化性依赖训练数据分布的多样性；(2) 仅在 NAVSIM v2 非反应式伪仿真上评估，未在真实世界或全反应式仿真器中验证；(3) 代码尚未完全开源影响可复现性；(4) 计算资源需求较高（8 张 A100 GPU）

## Key fields
- learning_paradigm: hybrid（IL 预训练 + IRL 奖励学习 + RL 闭环微调）
- rl_paradigm: inverse RL + online RL（IRL 构建奖励世界模型 + PPO 闭环微调）
- il_paradigm: BC + diffusion policy（第一阶段通过行为克隆 + 扩散策略进行模仿学习预训练）
- policy_type: diffusion policy / PPO（VLA 架构中的扩散轨迹规划器 + PPO 策略优化）
- policy_architecture: Transformer / diffusion / hybrid（V2-99 骨干 + BEV Transformer 编码器 + 扩散轨迹规划器，整体为混合架构）
- reward_design: inverse RL / learned reward（通过 IRL 从多样化策略中学习轻量级奖励世界模型 RWM）
- action_space: trajectory（未来航路点序列 P={p_0,...,p_L}，每个 p_i=(x_i,y_i,θ_i) 包含坐标和航向角）
- observation_space: BEV / raw sensor（多视角摄像头图像经 BEV 编码器转为鸟瞰特征图 + 检测/地图 token）
- simulator_or_real_world: NAVSIM v2（基于 nuPlan 数据的伪仿真，非反应式闭环评测）
- closed_loop_eval: yes（NAVSIM v2 非反应式伪仿真闭环评测 + CVPR2025 Grand Challenge 闭环评测）
- model_type: latent dynamics（轻量级奖励世界模型 RWM 在潜空间中预测驾驶质量指标）
- generation_modality: BEV（基于 BEV 空间特征进行奖励预测）
- downstream_use: RL training（RWM 作为奖励函数直接用于 PPO 闭环训练，替代传感器仿真器）

## Sources
- https://arxiv.org/abs/2508.06571
- https://arxiv.org/html/2508.06571v2
- https://github.com/IRL-VLA/IRL-VLA
- https://peterjaq.github.io/IRLVLA/
- https://huggingface.co/papers/2508.06571
