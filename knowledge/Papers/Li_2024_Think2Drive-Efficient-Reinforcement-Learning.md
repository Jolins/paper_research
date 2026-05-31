---
type: paper
title: 'Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World
  Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)'
authors:
- Qifeng Li
- Xiaosong Jia
- Shaobo Wang
- Junchi Yan
year: 2024
venue: ECCV 2024
venue_tier: tier_1
doi: 10.1007/978-3-031-72995-9_9
url: https://arxiv.org/abs/2402.16720
arxiv_id: '2402.16720'
code_repo: https://github.com/Thinklab-SJTU/CornerCaseRepo
status: extracted
---

## Claim
首个用于自动驾驶的 model-based RL 方法，基于 DreamerV3 在潜空间中进行 '思考'（想象 rollout），将世界模型作为神经模拟器训练规划器。在 CARLA v2 上首次实现 100% 路线完成率，仅需单张 A6000 GPU 训练 3 天即达到专家水平。同时提出 CornerCase-Repository 场景化评估基准和加权驾驶分数（WDS）新指标。

## Research question
如何利用 model-based RL 在潜空间中高效训练自动驾驶规划器，以应对 CARLA v2 中 39 种复杂交互场景的挑战？

## Method
Think2Drive 采用 model-based RL 架构，核心包含两个模块：(1) 世界模型基于 RSSM（GRU 循环 + 离散随机变量），在低维潜空间中学习环境转移、奖励和终止预测，作为神经模拟器替代 CARLA 仿真器进行并行张量运算（数百条 rollout vs 串行仿真器）；(2) 规划器使用 actor-critic 框架在潜空间中训练，critic 使用 symlog loss + bucket 排序 + two-hot 编码。提出 7 项关键技术（Bricks）：随机规划器重置逃逸局部最优、自动场景生成器增加覆盖、终止优先采样捕获有价值转移、转向代价函数稳定控制、课程学习从简单到复杂、递增训练比率（规划器:世界模型 = 4:1）、异步 CARLA 封装器减少重置时间。

## Evidence
- CornerCaseRepo（论文 Table 1, 3 runs 平均）：Think2Drive 驾驶分数 83.8±1，加权驾驶分数 WDS 89.0±0.2，路线完成率 99.6±0.1%，违规惩罚 0.84±0.01。CARLA v2 Leaderboard（论文 Table 3）：驾驶分数 56.8，WDS 91.7，路线完成率 98.6%。CARLA v1 Leaderboard：驾驶分数 90.2，完成率 99.7%。对比 Roach 基线：CornerCaseRepo 驾驶分数 57.5±9，完成率 96.4±1.1%。
- key_contribution: 论文 Abstract: 'first model-based RL method for autonomous driving' + 'expert-level proficiency within 3 days on a single A6000'
- metrics: 论文 Table 1 (CornerCaseRepo, 3 runs): DS 83.8±1, WDS 89.0±0.2, RC 99.6±0.1%; Table 3 (CARLA v2): DS 56.8, WDS 91.7, RC 98.6%
- reward_components: 论文 Section 3: reward composition r = r_speed + α_tr × r_travel + α_de × p_deviation + α_st × c_steer
- method_summary: 论文 Section 3: 完整方法描述 + 7 Bricks 技术细节
- architecture: 论文 Table 7: GRU 512, CNN 96x, MLP 5层×512, 总参数 104M
- action_space: 论文 Table 6: 30 个离散动作
- limitations: 论文 Section 3: 7 个障碍及对应的 Brick 解决方案

## Strengths
(待填写)

## Limitation
1. 不同场景的矛盾策略需求导致策略退化（通过随机重置缓解）；2. 稀疏路线中长尾分布的 corner case 覆盖不足（通过自动场景生成器缓解）；3. 有价值转移的非均匀分布（通过终止优先采样缓解）；4. 直线道路上的转向抖动（通过转向代价函数缓解）；5. 场景难度差异导致局部最优（通过课程学习缓解）；6. 世界模型与规划器训练比率相等时收敛缓慢（通过递增比率缓解）；7. CARLA 重置时间过长（>40 秒，通过异步封装器缓解）。（来源：论文 Section 3, 7 Bricks）

## Key fields
- learning_paradigm: RL
- rl_paradigm: model-based RL
- il_paradigm: 不适用（纯 RL 方法）
- policy_type: actor-critic（actor 在潜空间中输出动作，critic 使用 symlog 分布式值函数）
- policy_architecture: MLP（actor 和 critic 均为 5 层 MLP，在 RSSM 潜空间状态上操作；critic 输出 softmax 分布用于 symlog 分桶估计）
- reward_design: 手工设计（多分量加权和）
- action_space: 离散（30 个离散动作，组合 throttle {0, 0.3, 0.7} × brake {0, 0.1-1.0} × steer {-1 到 1} 的离散化，论文 Table 6）
- observation_space: BEV 语义分割（128×128 像素，C=34 通道：静态 C_s=1 道路/路线/车道/标线 + 动态 C_d=4 车辆/行人/紧急车/障碍物）+ 4 帧时序历史掩码（时间步 [-16, -11, -6, -1]）+ 向量输入（速度、控制动作、自车相对高度）
- simulator_or_real_world: CARLA（v1 和 v2 Leaderboard）
- closed_loop_eval: yes
- model_type: latent dynamics
- generation_modality: latent（+ BEV 解码器可重建 BEV 语义分割）
- downstream_use: RL training（作为神经模拟器训练规划器）+ data augmentation（后续 Bench2Drive 使用 Think2Drive 收集 200 万帧标注训练数据）

## Sources
- https://arxiv.org/abs/2402.16720
- https://arxiv.org/html/2402.16720
- https://thinklab-sjtu.github.io/CornerCaseRepo/
- https://dl.acm.org/doi/10.1007/978-3-031-72995-9_9
- https://github.com/Thinklab-SJTU/CornerCaseRepo
- https://github.com/Thinklab-SJTU/Bench2Drive
- https://github.com/Thinklab-SJTU/Bench2DriveZoo
