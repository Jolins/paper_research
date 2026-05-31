---
type: paper
title: 'DriveVLM-RL: Neuroscience-Inspired Reinforcement Learning with Vision-Language
  Models for Safe and Deployable Autonomous Driving'
authors:
- Zilin Huang
- Zihao Sheng
- Zhengyang Wan
- Yansong Qu
- Junwei You
- Sicong Jiang
- Sikai Chen
year: 2026
venue: arXiv preprint
venue_tier: tier_4
url: https://arxiv.org/abs/2603.18315
arxiv_id: '2603.18315'
status: extracted
---

## Claim
受神经科学启发，提出双通路架构将 VLM 语义奖励学习分解为静态通路（CLIP 空间安全评估）和动态通路（注意力门控多帧语义风险推理），通过分层奖励合成整合双通路信号。关键创新在于 VLM 组件仅在离线训练阶段使用，部署时完全移除，消除推理延迟。在 CARLA 中对比 13 个 baseline 方法，即使在移除碰撞惩罚的极端设置下，agent 仍通过语义风险推理学会避碰，碰撞率较 VLM-RL 前作降低 69%。

## Research question
如何将视觉语言模型的语义理解能力整合到 RL 训练中以学习安全驾驶策略，同时避免 VLM 的高推理延迟和幻觉问题影响实时部署？

## Method
DriveVLM-RL 受人脑习惯性与审慎性视觉处理的启发，将语义奖励学习分解为双通路架构。静态通路（类比背侧视觉流/顶叶皮层）使用冻结的 OpenCLIP ViT-bigG-14 持续评估 BEV 语义分割图（224x224）与正/负语言目标的余弦相似度，提供空间安全奖励。动态通路（类比选择性注意网络/前额叶皮层）由 YOLOv8-small 检测 11 类安全关键对象（行人、自行车等），触发注意力门控后调用 Qwen3-VL-4B-Instruct 进行多帧（K=3）语义风险推理，捕捉时序动态威胁。分层奖励合成将双通路信号融合（R_combined = R_static + R_dynamic），归一化至 [0,1]（θ_min=-0.1, θ_max=0.2），再与车辆状态因子（速度/车道中心/航向/稳定性）乘法合成最终奖励。训练采用三线程异步架构（交互线程、奖励线程、学习线程），奖励线程每 Δ=10 步批处理一次（约 1Hz），使用 SAC 算法。部署时仅保留学到的策略网络 π_φ，CLIP、LVLM、检测器全部移除。

## Evidence
- {'Table_1_training_performance': {'DriveVLM-RL': {'AS_kmh': '25.10±3.59', 'RC_routes': '4.61±0.54', 'TD_m': '1282.7±104.19', 'CS_kmh': '0.005±0.01', 'CR': '0.126±0.09', 'DCF_per_km': '0.33±0.51', 'TCF_per_1000steps': '0.065±0.11'}, 'VLM-RL': {'AS_kmh': '22.53±0.57', 'RC_routes': '2.77±0.33', 'TD_m': '806.97±190.56', 'CS_kmh': '0.008±0.01', 'CR': '0.407±0.01', 'DCF_per_km': '1.50±0.48', 'TCF_per_1000steps': '0.404±0.05'}, 'ChatScene-SAC': {'AS_kmh': '18.00±0.07', 'RC_routes': '5.54±2.14', 'TD_m': '2116.2±777.70', 'CS_kmh': '0.33±0.30', 'CR': '0.800±0.11', 'DCF_per_km': '0.62±0.06', 'TCF_per_1000steps': '0.287±0.01'}, 'Revolve-auto': {'AS_kmh': '17.92±2.06', 'RC_routes': '3.65±0.44', 'TD_m': '1283.8±313.86', 'CS_kmh': '0.50±0.25', 'CR': '0.930±0.03', 'DCF_per_km': '0.81±0.19', 'TCF_per_1000steps': '0.281±0.17'}, 'Chen-SAC': {'AS_kmh': '25.06±0.20', 'RC_routes': '2.28±0.76', 'TD_m': '560.92±265.32', 'CS_kmh': '3.02±1.25', 'CR': '0.293±0.05', 'DCF_per_km': '2.71±0.75', 'TCF_per_1000steps': '1.833±0.75'}, 'TIRL-SAC': {'AS_kmh': '15.20±5.11', 'RC_routes': '0.26±0.25', 'TD_m': '14.18±6.51', 'CS_kmh': '4.02±5.48', 'CR': '0.083±0.07', 'DCF_per_km': '130.77±28.73', 'TCF_per_1000steps': '3.028±2.15'}, 'ASAP-RL-PPO': {'AS_kmh': '18.66±3.37', 'RC_routes': '0.75±0.39', 'TD_m': '67.17±46.87', 'CS_kmh': '0.04±0.05', 'CR': '0.403±0.16', 'DCF_per_km': '34.71±25.75', 'TCF_per_1000steps': '0.426±0.25'}, 'Revolve': {'AS_kmh': '18.46±0.71', 'RC_routes': '2.78±0.63', 'TD_m': '910.12±283.56', 'CS_kmh': '0.53±0.56', 'CR': '0.767±0.13', 'DCF_per_km': '1.18±0.39', 'TCF_per_1000steps': '0.493±0.10'}, 'VLM-SR': {'AS_kmh': '1.49±1.54', 'RC_routes': '0.51±0.36', 'TD_m': '53.44±61.79', 'CS_kmh': '0.02±0.02', 'CR': '0.024±0.04', 'DCF_per_km': '42.73±30.12', 'TCF_per_1000steps': '0.192±0.14'}, 'RoboCLIP': {'AS_kmh': '11.05±5.74', 'RC_routes': '0.73±0.51', 'TD_m': '130.17±67.78', 'CS_kmh': '0.008±0.01', 'CR': '0.097±0.10', 'DCF_per_km': '47.17±46.46', 'TCF_per_1000steps': '0.391±0.21'}, 'VLM-RM': {'AS_kmh': '10.86±4.57', 'RC_routes': '0.66±0.24', 'TD_m': '61.81±48.32', 'CS_kmh': '0.14±0.19', 'CR': '0.067±0.06', 'DCF_per_km': '35.26±24.13', 'TCF_per_1000steps': '0.211±0.05'}, 'LORD': {'AS_kmh': '15.77±8.13', 'RC_routes': '0.72±0.32', 'TD_m': '111.10±130.47', 'CS_kmh': '0.56±0.91', 'CR': '0.063±0.03', 'DCF_per_km': '60.92±74.85', 'TCF_per_1000steps': '0.398±0.21'}, 'metric_definitions': {'AS': '平均速度 (km/h)', 'RC': '路线完成数（routes completed per episode）', 'TD': '总行驶距离 (m)', 'CS': '碰撞速度 (km/h)', 'CR': '碰撞率（collision ratio）', 'DCF': '基于距离的碰撞频率（collisions per km）', 'TCF': '基于时间的碰撞频率（collisions per 1000 steps）'}, 'source': 'Table 1'}, 'key_improvements_vs_VLM-RL': {'collision_rate_reduction': '69%（CR 从 0.407 降至 0.126）', 'route_completion_improvement': '66%（RC 从 2.77 升至 4.61）', 'total_distance_improvement': '59%（TD 从 806.97m 升至 1282.7m）', 'source': 'Table 1 对比计算'}, 'no_reward_after_collision': '在移除碰撞惩罚的极端设置下，累积碰撞次数比依赖惩罚的 baseline 低 67%', 'collision_rate_vs_ChatScene': '碰撞率降低 84%（CR 从 0.800 降至 0.126）'}
- metrics: Table 1（训练阶段 13 个 baseline 对比）
- method_summary: Section 3 (Method)，Figure 2（神经科学对应关系），Section 3.3（双通路架构）
- dual_pathway: Section 3.3.1（静态通路）和 Section 3.3.2（动态通路）
- reward_synthesis: Section 3.4（分层奖励合成）
- deployment: Section 3.5（训练-部署分离机制）
- neuroscience: Figure 2 和 Section 3 开头
- baselines: Section 4.4 和 Table 1
- hardware: 3x NVIDIA RTX A6000 (48GB), AMD Ryzen Threadripper Pro 7985WX (64 cores, 512GB RAM)
- authors_affiliation: University of Wisconsin-Madison, Purdue University, McGill University

## Strengths
(待填写)

## Limitation
当安全关键对象不在预定义的 11 类检测集合 C_critical 中时，系统优雅退化至仅静态通路但语义理解能力下降（Remark 1）；检测模型在遮挡、恶劣天气或域迁移条件下可能失效；仅在 CARLA 仿真环境中评测，未进行实车部署验证。

## Key fields
- learning_paradigm: RL
- rl_paradigm: online RL
- il_paradigm: 不适用（纯 RL 方法）
- policy_type: SAC（同时验证 PPO 的兼容性）
- policy_architecture: hybrid（6 层 CNN 处理 BEV 语义分割 + MLP 处理自车状态和导航路点 + 拼接后全连接策略头）
- reward_design: VLM-evaluated + 混合（双通路 CLIP/LVLM 语义评估 + 车辆状态因子的分层合成）
- action_space: 连续（2D，[-1,1]²）—— 转向（-1=最大左转, +1=最大右转）+ 油门/刹车（-1=全刹车, +1=全油门）
- observation_space: BEV 语义分割图像（224x224）+ 前视相机图像（动态通路用）+ 自车状态（转向角、油门/刹车值、瞬时速度 km/h）+ 未来 15 个导航路点（2m 间隔，约 30m 前瞻，自车坐标系）
- simulator_or_real_world: CARLA（Town 2 训练，含 20 车 + 20 行人 + 20 摩托 + 20 自行车的密集交通）
- closed_loop_eval: yes
- model_type: 不适用（非世界模型论文）
- generation_modality: 不适用
- downstream_use: 不适用

## Sources
- https://arxiv.org/abs/2603.18315
- https://arxiv.org/html/2603.18315v1
- https://zilin-huang.github.io/DriveVLM-RL-website/
