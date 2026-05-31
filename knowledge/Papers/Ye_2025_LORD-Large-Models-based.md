---
type: paper
title: 'LORD: Large Models based Opposite Reward Design for Autonomous Driving'
authors:
- Xin Ye
- Feng Tao
- Abhirup Mallik
- Burhaneddin Yaman
- Liu Ren
year: 2025
venue: WACV 2025
venue_tier: tier_3
url: https://arxiv.org/abs/2403.18965
arxiv_id: '2403.18965'
status: extracted
---

## Claim
提出'反向奖励设计'（Opposite Reward Design）：利用大规模预训练模型（CLIP/S3D/SentenceBERT）通过不期望目标（如'碰撞'）的语言描述进行零样本奖励建模。核心洞察是负面目标（collision）比正面目标（drive safely）更具体、可操作，更容易被预训练模型理解。

## Research question
在自动驾驶中，期望目标（如'安全驾驶'）对大模型而言模糊不可解，如何利用更具体的不期望目标（如'碰撞'）来实现有效的零样本奖励建模？

## Method
LORD 将观测状态 o_t 和反向语言目标（opposite linguistic goal）通过预训练大模型映射到同一嵌入空间，计算余弦距离作为奖励：r_t = 1 - cosine_similarity(LM^o(o_t), LM^g(goal))。针对不同观测模态分别使用：图像观测用 CLIP（ViT，LAION-2B 预训练），视频观测用 S3D（HowTo100M 预训练），文本观测用 SentenceBERT。反向语言目标设计为'White car collides with a blue car'（图像/视频）或 'A collision will be happening in {ttc} seconds'（文本，TTC<5 秒时触发）。不对大模型进行微调，实现零样本奖励。

## Evidence
- 成功率 (SR)、行驶距离 (TD)、累计奖励 (RE)。主要结果 (Table 1): 训练环境 lane-4-density-2 中所有 LORD 变体 SR=100%，比 GRAD 高 5.88%，比 DiLu 高 30%。域外泛化 lane-5-density-3: LORD(video) SR=82.35% 为最优，LORD(image) SR=64.71%，LORD(text) SR=58.82%。反向 vs 正向目标消融 (Table 3): image 反向 64.71% vs 正向 29.41%（lane-5-density-3），video 反向 82.35% vs 正向 58.82%，text 反向 58.82% vs 正向 23.53%。
- key_contribution: arXiv abs 2403.18965 摘要 + HTML 全文
- reward_formula: arXiv HTML: r_t = 1 - cosine_similarity(LM^o(o_t), LM^g(goal))
- model_variants: arXiv HTML Table: Image=CLIP(ViT, LAION-2B), Video=S3D(HowTo100M), Text=SentenceBERT
- main_results_table1: arXiv HTML Table 1: LORD(image/video/text) SR=100% on lane-4-density-2; LORD(video) SR=82.35% on lane-5-density-3
- ablation_table3: arXiv HTML Table 3: 所有模态下反向目标一致优于正向目标
- action_space: arXiv HTML: 离散元动作, 5 种速度 [20,25,30,35,40] km/h
- observation_space: arXiv HTML: V×F 数组, V=5, F=8
- baselines: arXiv HTML: GRAD, Const., DiLu
- limitations: arXiv HTML Section 5 / Discussion

## Strengths
(待填写)

## Limitation
1. 实验仅限于 Highway-env 仿真环境，因 baseline 仅报告该环境结果；2. 大模型能力未被充分利用，因输入为仿真图像/视频而非真实场景；3. 仅测试了'碰撞'一种不期望目标，未涉及闯红灯、占用紧急车道等交通规则违规；4. 未对大模型进行 Highway-env 域内微调。

## Key fields
- learning_paradigm: RL（在线强化学习）
- rl_paradigm: online RL
- policy_type: PPO
- policy_architecture: MLP（PPO 默认策略网络）[uncertain]
- reward_design: language-guided（零样本，基于大模型嵌入空间的余弦距离）
- action_space: 离散元动作（meta-actions）：3 种车道变化（左、右、保持）× 5 种目标速度（20/25/30/35/40 km/h），共 15 个离散动作
- observation_space: 运动学观测: V×F 数组（V=5 辆临近车辆，F=8 维特征：位置、速度、朝向等）。奖励计算另用：图像观测（224×224 修改版仿真截图）/ 视频观测 / 文本观测（TTC 描述）
- simulator_or_real_world: Highway-env
- closed_loop_eval: yes

## Sources
- https://arxiv.org/abs/2403.18965
- https://arxiv.org/html/2403.18965v1
- https://openaccess.thecvf.com/content/WACV2025/papers/Ye_LORD_Large_Models_Based_Opposite_Reward_Design_for_Autonomous_Driving_WACV_2025_paper.pdf
- https://ieeexplore.ieee.org/document/10943854/
