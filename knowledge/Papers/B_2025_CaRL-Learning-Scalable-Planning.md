---
type: paper
title: 'CaRL: Learning Scalable Planning Policies with Simple Rewards'
authors: Bernhard Jaeger, Daniel Dauner, Jens Beißwenger, Simon Gerstenecker, Kashyap
  Chitta, Andreas Geiger
year: 2025
venue: CoRL 2025 (Conference on Robot Learning)
venue_tier: tier_1
doi: 未找到
url: https://arxiv.org/abs/2504.17838
arxiv_id: '2504.17838'
code_repo: https://github.com/autonomousvision/CaRL
status: extracted
---

## Claim
发现 PPO 在使用复杂多分量加权奖励时无法随 mini-batch 增大而扩展；提出基于单一路线完成率 (route completion) 的简洁奖励设计，辅以违规乘性惩罚和终止机制；在 CARLA 和 nuPlan 上将 PPO 扩展至 3-5 亿样本规模，达到学习方法的 SOTA。

## Research question
如何设计一种简洁的奖励函数，使 PPO 能够随 mini-batch 大小和样本量的增加而持续提升性能，从而实现可扩展的自动驾驶规划？

## Method
CaRL 提出一种基于路线完成率 (route completion) 的简洁奖励设计。核心奖励公式为 r_t = RC_t × ∏p_t - T，其中 RC_t 为当前步的路线完成增量，p_t∈[0,1] 为软惩罚因子（对超速、舒适性违规等进行乘性折减），T 为终止惩罚（碰撞或闯红灯时 T=1）。论文证明传统复杂加权奖励在 mini-batch 增大时 PPO 无法优化（从 34 DS 降至 2 DS），而简洁奖励反而随 mini-batch 增大而提升（从 21 DS 增至 38 DS）。通过分布式 DD-PPO 训练，CaRL 在 CARLA 上扩展至 3 亿样本、nuPlan 上扩展至 5 亿样本，使用 8×A100 GPU 约训练一周。

## Evidence
- CARLA longest6 v2: Driving Score (DS) = 64±2, Route Completion (RC) = 82±1, 行人碰撞 0.01/km, 车辆碰撞 0.36/km, 推理延迟 8ms (Table 5); nuPlan Val14: NR-CLS = 91.3, NR-Collision = 97.4, NR-RC = 94.4, R-CLS = 90.6, R-Collision = 97.1, R-RC = 91.3, 推理延迟 14ms (Table 6); 扩展性: 10M/batch=1024 → 31±7 DS, 300M/batch=16384 → 64±2 DS (Table 4)
- driving_score: Table 5 (CARLA longest6 v2): DS = 64±2
- route_completion: Table 5: RC = 82±1; Table 6 (nuPlan): NR-RC = 94.4, R-RC = 91.3
- collision_rate: Table 5: Ped 0.01/km, Veh 0.36/km; Table 6: NR-Col 97.4, R-Col 97.1
- metrics: Table 5 (CARLA) + Table 6 (nuPlan) + Table 4 (scaling)
- reward_design: Section 3 + Equation r_t = RC_t × ∏p_t - T
- baselines: Table 5 + Table 6
- mini_batch_scaling: Table 3: 复杂奖励 34→2 DS (退化), 简洁奖励 21→38 DS (提升)

## Strengths
(待填写)

## Limitation
仅测试中速城市场景（最高 80 km/h），未涉及高速公路；仅训练 longest6 v2 的 7 种场景类型；舒适性指标需基于人类数据设定边界；存在高速公路出口遗漏和追尾碰撞失败模式；奖励不编码到达目标的速度偏好（不鼓励更快完成）；未验证 Sim2Real 迁移；奖励提供的局部引导比复杂奖励少

## Key fields
- learning_paradigm: RL
- rl_paradigm: online RL
- il_paradigm: 不适用（纯 RL 方法）
- policy_type: PPO (Beta 分布输出)
- policy_architecture: CNN (6层卷积) + MLP (2层)，共 2M 参数；使用 LayerNorm + ReLU
- reward_design: 手工设计 (简洁单一目标)
- action_space: 连续 (Beta 分布参数化: 输出 α, β 值控制连续动作)
- observation_space: CARLA: BEV 语义分割 + 车辆测量值 (速度、位置等)，使用 6 层 CNN + 2 层 MLP; nuPlan: vectorized scene (智能体、地图元素的向量化表示)
- simulator_or_real_world: CARLA 0.9.15 / nuPlan
- closed_loop_eval: yes
- model_type: 不适用（非世界模型论文）
- generation_modality: 不适用
- downstream_use: 不适用

## Sources
- https://arxiv.org/abs/2504.17838
- https://arxiv.org/html/2504.17838v1
- https://github.com/autonomousvision/CaRL
- https://research.nvidia.com/labs/avg/publication/jaeger.dauner.etal.corl2025/
- https://proceedings.mlr.press/v305/jaeger25a.html
