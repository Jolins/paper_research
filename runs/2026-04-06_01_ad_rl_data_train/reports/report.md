# 自动驾驶领域强化学习数据组织与训练效率提升

**研究问题**: 自动驾驶领域强化学习相关数据如何组织，如何提高训练效率
**研究模式**: question
**论文数量**: 20
**Run ID**: `2026-04-06_01_ad_rl_data_train`

---

## 目录


**Offline RL 数据收集与质量控制**

1. [AD4RL: Autonomous Driving Benchmarks for Offline Reinforcement Learning with Value-based Dataset](#ad4rl-autonomous-driving-benchmarks-for-offline-reinforcement-learning-with-value-based-dataset) — venue: ICRA 2024 (IEEE International Conference on Robotics and Automation) | rl_paradigm: offline RL | open_source_status: code / dataset

**Offline-to-Online 数据利用**

2. [ZTRS: Zero-Imitation End-to-end Autonomous Driving with Trajectory Scoring](#ztrs-zero-imitation-end-to-end-autonomous-driving-with-trajectory-scoring) — venue: arXiv 2025 (ICLR 2026 投稿，OpenReview 可查) | rl_paradigm: offline RL | open_source_status: code + model (Apache 2.0 许可，GitHub 67 stars，HuggingFace 提供模型 checkpoint)
3. [The Three Regimes of Offline-to-Online Reinforcement Learning](#the-three-regimes-of-offline-to-online-reinforcement-learning) — venue: arXiv 2025 (ICLR 2026 投稿，OpenReview 可查，2026-02 更新至 v3) | rl_paradigm: offline-to-online | open_source_status: none

**经验回放与数据采样**

4. [Prioritized Generative Replay](#prioritized-generative-replay) — venue: ICLR 2025 (Oral) | rl_paradigm: online RL | open_source_status: code

**世界模型加速训练**

5. [DreamerAD: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving](#dreamerad-efficient-reinforcement-learning-via-latent-world-model-for-autonomous-driving) — venue: arXiv 2026 | rl_paradigm: model-based RL（基于潜在世界模型的 imagination-based RL） | open_source_status: none
6. [AdaWM: Adaptive World Model based Planning for Autonomous Driving](#adawm-adaptive-world-model-based-planning-for-autonomous-driving) — venue: ICLR 2025 | rl_paradigm: model-based RL（offline-to-online，pretrain-finetune 范式） | open_source_status: none（承诺开源但截至目前未公开）

**Sim-to-Real 与高效迁移**

7. [InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement](#indrive-reward-free-world-model-pretraining-for-autonomous-driving-via-latent-disagreement) — venue: arXiv 2025 | rl_paradigm: model-based RL（基于 DreamerV3 世界模型的 imagination-based RL + 内在动机探索） | open_source_status: none
8. [V-Max: A Reinforcement Learning Framework for Autonomous Driving](#v-max-a-reinforcement-learning-framework-for-autonomous-driving) — venue: RLC 2025（Reinforcement Learning Conference / Reinforcement Learning Journal, vol. 6, pp. 2427-2451） | rl_paradigm: online RL（SAC / PPO；同时支持 IL 基线 BC） | open_source_status: code（GitHub 开源全部框架代码 + HuggingFace 托管预处理数据集）

**安全 RL 与多目标优化**

9. [Multi-Objective Reinforcement Learning for Adaptable Personalized Autonomous Driving](#multi-objective-reinforcement-learning-for-adaptable-personalized-autonomous-driving) — venue: ICRA 2025 (IEEE International Conference on Robotics and Automation) | rl_paradigm: online RL | open_source_status: code

**其他**

10. [CurricuVLM: Towards Safe Autonomous Driving via Personalized Safety-Critical Curriculum Learning with Vision-Language Models](#curricuvlm-towards-safe-autonomous-driving-via-personalized-safety-critical-curriculum-learning-with-vision-language-models) — venue: arXiv 2025（后发表于 Transportation Research Part C: Emerging Technologies, 2026） | rl_paradigm: online RL | open_source_status: code
11. [Diffusion-Based Planning for Autonomous Driving with Flexible Guidance](#diffusion-based-planning-for-autonomous-driving-with-flexible-guidance) — venue: ICLR 2025 Oral (top-2%) | rl_paradigm: 不适用（非 RL 方法，但 classifier guidance 可类比 reward-guided 推理） | open_source_status: code / model
12. [DiffusionDrive: Truncated Diffusion Model for End-to-End Autonomous Driving](#diffusiondrive-truncated-diffusion-model-for-end-to-end-autonomous-driving) — venue: CVPR 2025 Highlight | rl_paradigm: 无（纯 IL 方法，不涉及 RL） | open_source_status: code + model（训练/评测脚本 + nuScenes 预训练权重已开源）
13. [DiffusionDriveV2: Reinforcement Learning-Constrained Truncated Diffusion Modeling in End-to-End Autonomous Driving](#diffusiondrivev2-reinforcement-learning-constrained-truncated-diffusion-modeling-in-end-to-end-autonomous-driving) — venue: arXiv 2025 | rl_paradigm: online RL（基于 GRPO 的在线策略优化，REINFORCE 风格梯度） | open_source_status: code / model（代码和模型权重均已在 GitHub 和 Hugging Face 发布，Apache 2.0 协议）
14. [Diverse and Adaptive Behavior Curriculum for Autonomous Driving: A Student-Teacher Framework with Multi-Agent RL](#diverse-and-adaptive-behavior-curriculum-for-autonomous-driving-a-student-teacher-framework-with-multi-agent-rl) — venue: ICRA 2025 (IEEE International Conference on Robotics and Automation) | rl_paradigm: online RL（Student 和 Teacher 均为在线 RL） | open_source_status: none
15. [Efficient Diversity-based Experience Replay for Deep Reinforcement Learning](#efficient-diversity-based-experience-replay-for-deep-reinforcement-learning) — venue: IJCAI 2025 | rl_paradigm: online RL | open_source_status: code
16. [Gen-Drive: Enhancing Diffusion Generative Driving Policies with Reward Modeling and Reinforcement Learning Fine-tuning](#gen-drive-enhancing-diffusion-generative-driving-policies-with-reward-modeling-and-reinforcement-learning-fine-tuning) — venue: ICRA 2025 | rl_paradigm: online RL（基于 DDPO 的在线策略优化） | open_source_status: none（代码标注 Coming Soon，截至调研日期尚未公开发布）
17. [Robust Autonomy Emerges from Self-Play](#robust-autonomy-emerges-from-self-play) — venue: ICML 2025 | rl_paradigm: online RL（大规模自博弈 + PPO） | open_source_status: none
18. [MindDrive: A Vision-Language-Action Model for Autonomous Driving via Online Reinforcement Learning](#minddrive-a-vision-language-action-model-for-autonomous-driving-via-online-reinforcement-learning) — venue: arXiv 2025 | rl_paradigm: online RL（IL 预训练 + PPO 在线微调） | open_source_status: code + model（推理框架 + 闭环评测 + 训练框架 + 检查点均已开源）
19. [Mining the Long Tail: A Comparative Study of Data-Centric Criticality Metrics for Robust Offline Reinforcement Learning in Autonomous Motion Planning](#mining-the-long-tail-a-comparative-study-of-data-centric-criticality-metrics-for-robust-offline-reinforcement-learning-in-autonomous-motion-planning) — venue: arXiv 2025（预印本） | rl_paradigm: offline RL | open_source_status: code / model
20. [Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)](#raw2drive-reinforcement-learning-with-aligned-world-models-for-end-to-end-autonomous-driving-in-carla-v2) — venue: NeurIPS 2025 | rl_paradigm: model-based RL | open_source_status: none

---

## AD4RL: Autonomous Driving Benchmarks for Offline Reinforcement Learning with Value-based Dataset

### 论文基本信息

- **title**: AD4RL: Autonomous Driving Benchmarks for Offline Reinforcement Learning with Value-based Dataset
- **authors**: Dongsu Lee, Chanin Eom, Minhae Kwon
- **year**: 2024
- **venue**: ICRA 2024 (IEEE International Conference on Robotics and Automation) ^(ICRA 2024 确认来自项目主页和作者个人主页 (https://dongsuleetech.github.io/))
- **venue_tier**: tier_1
- **arxiv_id**: 2404.02429
- **url**: https://arxiv.org/abs/2404.02429
- **code_repo**: https://github.com/DongsuLeeTech/AD4RL
- **project_page**: https://sites.google.com/view/ad4rl

### 研究定位

- **problem_type**: benchmark / 数据集
- **task**: 城市/高速公路自动驾驶决策（highway driving, lane reduction, cut-in）
**key_contribution**:

> 提出首个面向自动驾驶的离线强化学习标准化 benchmark，提供 19 个数据集（含真实人类驾驶 NGSIM 数据）和 7 种 offline RL 算法基准，并建立统一的决策过程模型框架，填补了自动驾驶离线 RL 缺乏标准评测资源的空白。
- **research_question**: 如何为自动驾驶场景提供包含真实人类驾驶数据的标准化离线强化学习 benchmark，使离线 RL 算法能在现实驾驶任务上被公平评估？

### 方法概述

- **learning_paradigm**: offline RL
- **modality**: 传感器数值特征（value-based，非图像）
**method_summary**:

> AD4RL 构建了一个自动驾驶离线 RL benchmark 框架。基于 FLOW/SUMO 仿真平台设计了三种驾驶场景（高速公路、车道缩减、强制汇入），生成 18 个合成数据集（由 IDM 控制器、预训练 DDPG 策略、随机策略等不同质量来源生成），并预处理了 1 个真实世界 NGSIM US-101 人类驾驶数据集。每个数据集包含约一百万条 transition。同时实现了 7 种主流离线 RL 算法（BC, BCQ, CQL, IQL, EDAC, PLAS, DDPG+BC），通过统一的部分可观测决策过程模型进行公平对比评测。

### 评估与结果

**dataset**:

> AD4RL 自建数据集（19 个），包含：1 个真实世界 NGSIM US-101 数据集 + 18 个合成数据集（3 场景 x 6 种数据质量：human-like, final, medium, random, final-medium, final-random）
**metrics**: ^(Table I (arXiv 论文原文))

> 归一化得分（Normalized Score）和四分位距（IQR）。代表性结果（Table I）：Highway-US101-NGSIM 场景 PLAS 得分 1468.11 +/- 25.89；Lane Reduction-random 场景 PLAS 得分 1088.64 +/- 45.48；Cut-in-final 场景 IQL 得分 1737.22 +/- 244.82。PLAS 在多数场景表现最优。数据质量排序：Final >>> Final-Medium >>> Medium >>> Final-Random >>> Random。
**baselines**:
- BC (Behavioral Cloning)
- DDPG+BC (Imitative Learning)
- BCQ (Batch Constrained Q-learning)
- CQL (Conservative Q-learning)
- IQL (Implicit Q-learning)
- EDAC (Ensemble-Diversified Actor-Critic)
- PLAS (Policy in Latent Action Space)

### 可复现性

- **code_available**: yes
**limitations**:

> 评测仅在仿真环境中进行，未在真实世界部署验证；离策略评估（off-policy evaluation）方法可靠性不足；框架仅关注安全高效驾驶决策，不涉及路径规划和目的地选择；为兼容混合动作空间，对部分算法进行了量化修改。

### 溯源

- **_sources**: https://arxiv.org/abs/2404.02429, https://arxiv.org/html/2404.02429, https://sites.google.com/view/ad4rl, https://github.com/DongsuLeeTech/AD4RL, https://dongsuleetech.github.io/
**_evidence**:
- **metrics**: Table I (arXiv 论文原文)
- **reward_components**: Section III-C Reward Design (arXiv 论文原文)
- **observation_space**: Section III-A State (arXiv 论文原文)
- **action_space**: Section III-B Action (arXiv 论文原文)
- **data_scale**: Section IV-B Dataset Details (arXiv 论文原文)
- **venue**: ICRA 2024 确认来自项目主页和作者个人主页 (https://dongsuleetech.github.io/)

### RL 方法特化

- **rl_paradigm**: offline RL
- **policy_type**: BC / BCQ / CQL / IQL / EDAC / PLAS / DDPG+BC（7 种算法全面评测）
- **reward_design**: 手工设计（multi-objective）
**reward_components**: ^(Section III-C Reward Design (arXiv 论文原文))

> 五个加权分量：R1（速度奖励，鼓励维持期望速度且不超速）、R2（变道收益，变道后行驶空间改善则给正奖励）、R3（前车安全距离惩罚）、R4（后车安全距离惩罚，仅在变道时激活）、R5（事故惩罚，碰撞或非法变道返回 -1）。总公式：r = eta1*R1 + eta2*R2 + eta3*R3 + eta4*R4 + eta5*R5 + C
- **reward_conflict_handling**: 加权求和（weighted sum），通过调节 eta1-eta5 权重系数平衡不同目标
- **curriculum_design**: 未提及
- **exploration_strategy**: 不适用（离线 RL 不涉及在线探索）

### 驾驶特化

- **action_space**: 混合动作空间：连续加速度 a_acc 属于 [A_min, A_max] + 离散变道动作 a_lc 属于 {-1, 0, 1}（左变道、保持、右变道） ^(Section III-B Action (arXiv 论文原文))
- **observation_space**: 部分可观测的传感器数值特征：包括自车速度 v_n、与最近前/后车的相对速度和相对距离（Δv, Δp）、车道交通密度 rho、车道存在性指示 zeta。智能体仅感知可感知范围内最近的前车和后车。 ^(Section III-A State (arXiv 论文原文))
**expert_data_source**:

> human driving（NGSIM US-101 真实人类驾驶数据）/ rule-based planner（IDM 控制器 + LC2013 变道模型生成 human-like 数据）/ 预训练 DDPG 在线 RL 策略（final/medium 数据）/ 随机策略（random 数据）
- **simulator_or_real_world**: FLOW/SUMO 仿真平台 + 真实世界 NGSIM 数据

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 归一化得分；PLAS 在 Highway-NGSIM 达 1468.11（Table I）

### 数据组织与训练效率

- **data_source_type**: real-world logs（NGSIM US-101）/ simulator（FLOW/SUMO 合成数据）/ human demonstration（IDM 生成 human-like 数据）
- **data_scale**: 19 个数据集，每个数据集约 100 万条 transition；3 种驾驶场景 x 6 种数据质量 + 1 个真实数据集 ^(Section IV-B Dataset Details (arXiv 论文原文))
- **reward_design_method**: hand-crafted（5 个加权分量的多目标手工设计 reward）
- **world_model_type**: none
- **sim_platform**: FLOW/SUMO
- **curriculum_strategy**: none
- **open_source_status**: code / dataset

### 参考来源

- https://arxiv.org/abs/2404.02429
- https://arxiv.org/html/2404.02429
- https://sites.google.com/view/ad4rl
- https://github.com/DongsuLeeTech/AD4RL
- https://dongsuleetech.github.io/

*不确定字段*: doi, collision_rate, route_completion, intervention_rate, long_horizon_planning, training_efficiency_metric

---

## ZTRS: Zero-Imitation End-to-end Autonomous Driving with Trajectory Scoring

### 论文基本信息

- **title**: ZTRS: Zero-Imitation End-to-end Autonomous Driving with Trajectory Scoring
**authors**:
- Zhenxin Li
- Wenhao Yao
- Zi Wang
- Xinglong Sun
- Jingde Chen
- Nadine Chang
- Maying Shen
- Jingyu Song
- Zuxuan Wu
- Shiyi Lan
- Jose M. Alvarez
- **year**: 2025
- **venue**: arXiv 2025 (ICLR 2026 投稿，OpenReview 可查)
- **arxiv_id**: 2510.24108
- **url**: https://arxiv.org/abs/2510.24108
- **code_repo**: https://github.com/woxihuanjiangguo/ZTRS

### 研究定位

- **problem_type**: 方法论文
- **task**: 端到端自动驾驶规划 (urban driving)
**key_contribution**:

> 首个完全抛弃模仿学习 (IL) 的端到端自动驾驶框架，纯粹通过 offline RL 从 reward 信号学习驾驶策略。提出 Exhaustive Policy Optimization (EPO)，一种面向可枚举动作空间的策略梯度变体，在 Navhard 基准上取得 SOTA，并在 HUGSIM 闭环评测中超越 IL 基线。
- **research_question**: 能否完全不依赖模仿学习（即不使用人类专家示范监督），仅通过基于规则的 reward 信号，在高维传感器输入上训练端到端自动驾驶策略？

### 方法概述

- **learning_paradigm**: offline RL
- **modality**: camera (多视角 RGB 图像)
**method_summary**: ^(arXiv 论文原文 Section 3 (方法概述) 及 Figure 2 (框架图))

> ZTRS 将端到端自动驾驶建模为离线强化学习问题。框架包含五个模块：图像骨干网络（V2-99 或 ViT-L）、轨迹 tokenizer、Transformer Decoder（轨迹 token 对图像 token 做 cross-attention）、策略头和评分头。动作空间为 16384 条从 nuPlan 数据集通过 K-means 聚类得到的预定义轨迹候选。核心创新是 Exhaustive Policy Optimization (EPO)：与传统策略梯度随机采样不同，EPO 穷举所有可枚举动作并利用基于 EPDMS 的 advantage 函数进行优化，提供更密集的监督信号。训练时引入时序一致性修正项 b，显著提升 Extended Comfort 指标。整个训练流程完全不依赖 IL，仅从规则化 reward 学习。

### 评估与结果

**dataset**:

> Navtrain（来自 NAVSIM 的 103k 驾驶场景用于训练）；评测使用 Navtest（通用真实世界开环规划）、Navhard（挑战性真实与合成场景开环规划）、HUGSIM（基于 3DGS 合成图像的闭环驾驶）
**metrics**: ^(arXiv 论文原文 Table 1 (Navhard EPDMS=45.5%), Table 2 (Navtest EPDMS=86.2%), Table 3 (HUGSIM RC=42.6%, HD-Score=28.9%))

> 主要指标: EPDMS (Extended Predictive Driver Model Score)；子指标: NC (No At-fault Collision)、DAC (Drivable Area Compliance)、DDC (Driving Direction Compliance)、TLC (Traffic Light Compliance)、EP (Ego Progress)、TTC (Time to Collision)、LK (Lane Keeping)、HC (History Comfort)、EC (Extended Comfort)。Navhard EPDMS=45.5% (V2-99, Table 1, SOTA)；Navtest EPDMS=86.2% (ViT-L, Table 2)；HUGSIM RC=42.6%, HD-Score=28.9% (Table 3)
- **baselines**: LTF (Chitta et al., 2022), DriveSuprim (Yao et al., 2025), GTRS-Dense (Li et al., 2025), HydraMDP++ (Li et al., 2025), PDM-Closed (符号输入基线) ^(arXiv 论文原文 Table 1, Table 2, Table 3)

### 可复现性

- **code_available**: yes ^(GitHub 仓库 https://github.com/woxihuanjiangguo/ZTRS (Apache 2.0, 已开源))
**limitations**:

> 动作空间受限于预定义轨迹聚类集合（16384 条固定轨迹候选）；依赖离线数据质量；缺乏面向新领域/新仿真器的适应机制；开环评测占比较大，闭环评测仅在 HUGSIM 上进行；Navtest 上未超过最强 IL 基线 DriveSuprim (87.1% vs 86.2%)

### 溯源

**_sources**:
- https://arxiv.org/abs/2510.24108
- https://arxiv.org/html/2510.24108v1
- https://openreview.net/pdf/07b8a78dda56f8ad51ccfd77a6608161173a4c47.pdf
- https://github.com/woxihuanjiangguo/ZTRS
- https://developer.nvidia.com/blog/author/zhenxinl/
**_evidence**:
- **metrics**: arXiv 论文原文 Table 1 (Navhard EPDMS=45.5%), Table 2 (Navtest EPDMS=86.2%), Table 3 (HUGSIM RC=42.6%, HD-Score=28.9%)
- **reward_components**: arXiv 论文原文 Section 3.2 (EPDMS 定义公式)
- **action_space**: arXiv 论文原文 Section 3.1 及 Table 4 消融实验 (16384 轨迹)
- **method_summary**: arXiv 论文原文 Section 3 (方法概述) 及 Figure 2 (框架图)
- **baselines**: arXiv 论文原文 Table 1, Table 2, Table 3
- **code_available**: GitHub 仓库 https://github.com/woxihuanjiangguo/ZTRS (Apache 2.0, 已开源)

### RL 方法特化

- **rl_paradigm**: offline RL
- **policy_type**: Exhaustive Policy Optimization (EPO)，策略梯度变体，面向可枚举离散动作空间
- **reward_design**: 手工设计 (基于规则的 EPDMS 指标)
**reward_components**: ^(arXiv 论文原文 Section 3.2 (EPDMS 定义公式))

> 惩罚性指标（乘法）: 无责碰撞 (NC)、可行驶区域合规 (DAC)、行驶方向合规 (DDC)、交通灯合规 (TLC)；加权指标（加权平均）: 碰撞时间 (TTC)、自车进度 (EP)、车道保持 (LK)、历史舒适度 (HC)、扩展舒适度 (EC)
- **reward_conflict_handling**: 惩罚性指标采用乘法组合（违反任一项直接将总分降至零）；加权指标采用加权平均；引入时序一致性修正项 b 解决 Extended Comfort 阈值违反问题
- **exploration_strategy**: 无在线探索（纯离线 RL）；EPO 通过穷举所有轨迹候选替代传统探索

### 驾驶特化

- **action_space**: 离散 / trajectory（16384 条预定义轨迹候选，每条 4 秒 10Hz，通过 K-means 聚类 nuPlan 数据集获得） ^(arXiv 论文原文 Section 3.1 及 Table 4 消融实验 (16384 轨迹))
- **observation_space**: raw sensor（前视摄像头 RGB 图像，中心裁剪左前/右前视角，调整为 512x2048 分辨率）
- **expert_data_source**: none（完全不使用人类驾驶示范或专家数据进行监督学习）
- **simulator_or_real_world**: 混合（训练使用 Navtrain 真实世界数据；评测使用 NAVSIM/Navtest/Navhard 开环 + HUGSIM 闭环仿真）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: HUGSIM HD-Score=28.9% (Table 3)
- **route_completion**: HUGSIM RC=42.6% (overall, Table 3)
- **long_horizon_planning**: 未提及

### 数据组织与训练效率

- **data_source_type**: real-world logs (Navtrain, 来自 nuPlan 数据集的 NAVSIM 子集)
- **data_scale**: 103k 驾驶场景 (Navtrain)
- **reward_design_method**: hand-crafted (基于 EPDMS 规则化评分指标)
- **world_model_type**: none
- **sim_platform**: NAVSIM (开环) + HUGSIM (闭环)
- **curriculum_strategy**: none
- **open_source_status**: code + model (Apache 2.0 许可，GitHub 67 stars，HuggingFace 提供模型 checkpoint)

### 参考来源

- https://arxiv.org/abs/2510.24108
- https://arxiv.org/html/2510.24108v1
- https://openreview.net/pdf/07b8a78dda56f8ad51ccfd77a6608161173a4c47.pdf
- https://github.com/woxihuanjiangguo/ZTRS
- https://developer.nvidia.com/blog/author/zhenxinl/

*不确定字段*: doi, project_page, venue_tier, collision_rate, intervention_rate, training_efficiency_metric, curriculum_design

---

## The Three Regimes of Offline-to-Online Reinforcement Learning

### 论文基本信息

- **title**: The Three Regimes of Offline-to-Online Reinforcement Learning
- **authors**: Lu Li, Tianwei Ni, Yihao Sun, Pierre-Luc Bacon
- **year**: 2025
- **venue**: arXiv 2025 (ICLR 2026 投稿，OpenReview 可查，2026-02 更新至 v3)
- **arxiv_id**: 2510.01460
- **url**: https://arxiv.org/abs/2510.01460

### 研究定位

- **problem_type**: 方法论文（系统性实证研究）
- **task**: offline-to-online 强化学习的在线微调策略选择（通用控制任务: locomotion, navigation, manipulation, multi-task）
**key_contribution**:

> 提出 stability-plasticity 原则，将 offline-to-online RL 的在线微调行为系统性划分为三个范式 (Superior / Inferior / Comparable Regime)。通过 63 组实验设置的大规模实证研究验证该框架，在 45/63 场景中预测正确（71%），仅 3 例出现反向错误。为实践者提供了基于预训练策略与离线数据相对性能的微调策略选择指南。
- **research_question**: 为什么 offline-to-online RL 中，同一微调策略在不同设置下表现不一致？能否建立一个统一框架来解释并指导微调策略选择？

### 方法概述

- **learning_paradigm**: offline RL + online RL (offline-to-online fine-tuning)
- **modality**: 低维状态向量 (D4RL 标准观测)
**method_summary**: ^(arXiv 论文原文 Section 3 (stability-plasticity 分解公式) 及 Section 4 (三个范式定义))

> 本文提出将 offline-to-online RL 的最终性能分解为 '先验知识 + 稳定性（知识退化） + 可塑性（在线新知识）'。基于预训练策略 J(pi_0) 与离线数据集隐含策略 J(pi_D) 的相对性能，定义三个范式：(1) Superior Regime: J(pi_0) > J(pi_D)，应优先保护预训练策略的知识；(2) Inferior Regime: J(pi_0) < J(pi_D)，应优先保护离线数据集的知识；(3) Comparable Regime: J(pi_0) ≈ J(pi_D)，两种策略表现相近。论文使用 CalQL、ReBRAC 和 BC 三种预训练算法，在 D4RL 四个领域 21 种数据-任务组合上进行实验，比较 6 种代表性微调方法（最小基线、在线数据预热、离线 RL 正则化、离线数据回放、带参数重置的回放、混合方法），每组 10 个随机种子，共 500k 环境步数的在线微调。

### 评估与结果

**dataset**: ^(arXiv 论文原文 Section 5.1 (21 种 D4RL 数据-任务组合))

> D4RL benchmark: MuJoCo locomotion (halfcheetah, hopper, walker2d; random/medium/expert 变体)、AntMaze navigation (large-diverse, large-play, ultra-diverse)、Adroit manipulation (pen, door, relocate; binary 变体)、Kitchen multi-task (partial, mixed, complete)
**metrics**: ^(arXiv 论文原文 Table 1 (Confusion Matrix: 45/63 正确, 5% 反向错误))

> J(pi): 期望折扣回报；Stability(l): 相对基线 l 的最差性能下降；Plasticity: 训练过程中最大改善幅度；IQM (Interquartile Mean) 用于鲁棒性能对比；双侧 t 检验 (alpha=0.05) 用于统计显著性；Confusion Matrix 准确率: 45/63 正确 (71%)，仅 3/63 反向错误 (5%) (Table 1)
**baselines**: ^(arXiv 论文原文 Section 5.2 (6 种微调方法定义))
- Minimal baseline (标准在线 RL 无修改)
- pi_0-centric: 在线数据预热 (5000 步)
- pi_0-centric: 离线 RL 正则化
- D-centric: 离线数据回放 (alpha=0.5)
- D-centric: 离线数据回放 + 参数重置
- Mixed: 离线回放 + 正则化

### 可复现性

- **code_available**: no
**limitations**: ^(arXiv 论文原文 Section 7 (Limitations and Discussion))

> 将行为离散化为三个范式是一种简化，实际系统往往处于连续谱上；其他数据集特征（如覆盖度、多样性）虽然重要但难以一致性地捕捉；Comparable Regime 中性能差距较小，结果对实现细节敏感；未涉及自动驾驶或高维输入等复杂场景

### 溯源

- **_sources**: https://arxiv.org/abs/2510.01460, https://arxiv.org/html/2510.01460v1, https://openreview.net/forum?id=qkddTMfmdn, https://huggingface.co/papers/2510.01460, https://mila.quebec/en/directory/lu-li
**_evidence**:
- **metrics**: arXiv 论文原文 Table 1 (Confusion Matrix: 45/63 正确, 5% 反向错误)
- **method_summary**: arXiv 论文原文 Section 3 (stability-plasticity 分解公式) 及 Section 4 (三个范式定义)
- **baselines**: arXiv 论文原文 Section 5.2 (6 种微调方法定义)
- **dataset**: arXiv 论文原文 Section 5.1 (21 种 D4RL 数据-任务组合)
- **limitations**: arXiv 论文原文 Section 7 (Limitations and Discussion)

### RL 方法特化

- **rl_paradigm**: offline-to-online
- **policy_type**: CalQL / ReBRAC / BC（预训练阶段使用，在线微调阶段使用各类微调策略）
- **reward_design**: 手工设计（使用 D4RL 标准环境内置 reward）
- **reward_components**: D4RL 各环境标准 reward（locomotion 的速度/能耗、AntMaze 的目标到达、Adroit 的操作成功、Kitchen 的子任务完成）
- **exploration_strategy**: 在线微调阶段的探索策略是论文研究的核心变量之一: 包括在线数据预热、离线数据回放、正则化约束等不同组合

### 驾驶特化

- **action_space**: 连续（D4RL MuJoCo/AntMaze/Adroit/Kitchen 标准连续动作空间）
- **observation_space**: 低维状态向量（D4RL 标准 vectorized 观测）
- **expert_data_source**: D4RL 标准离线数据集（包含 random/medium/expert 等不同质量的数据）
- **simulator_or_real_world**: MuJoCo 仿真器（D4RL 标准环境）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **long_horizon_planning**: 未提及

### 数据组织与训练效率

- **data_source_type**: simulator (D4RL 标准离线数据集，由仿真器中不同质量策略采集)
- **data_scale**: D4RL 标准规模; 在线微调阶段每组 500k 环境步数
- **reward_design_method**: hand-crafted (D4RL 环境内置 reward)
- **world_model_type**: none
- **sim_platform**: custom (MuJoCo/D4RL 标准环境)
- **curriculum_strategy**: none
- **open_source_status**: none

### 参考来源

- https://arxiv.org/abs/2510.01460
- https://arxiv.org/html/2510.01460v1
- https://openreview.net/forum?id=qkddTMfmdn
- https://huggingface.co/papers/2510.01460
- https://mila.quebec/en/directory/lu-li

*不确定字段*: doi, code_repo, project_page, venue_tier, reward_conflict_handling, driving_score, route_completion, collision_rate, intervention_rate, training_efficiency_metric, curriculum_design

---

## Prioritized Generative Replay

### 论文基本信息

- **title**: Prioritized Generative Replay
- **authors**: Renhao Wang, Kevin Frans, Pieter Abbeel, Sergey Levine, Alexei A. Efros
- **year**: 2025
- **venue**: ICLR 2025 (Oral)
- **venue_tier**: tier_1
- **arxiv_id**: 2410.18082
- **url**: https://openreview.net/forum?id=5IkDAfabuo
- **code_repo**: https://github.com/renwang435/pgr
- **project_page**: https://pgenreplay.github.io/

### 研究定位

- **problem_type**: 方法论文
- **task**: 通用连续控制任务（运动控制、像素控制）
**key_contribution**:

> 提出用条件扩散模型参数化智能体在线记忆，结合 curiosity/value-based 相关性函数引导生成合成 transitions，同时实现经验密化与优先回放，在状态域和像素域均显著提升样本效率。
- **research_question**: 如何利用生成模型将经验回放从「存储-重放」范式升级为「参数化记忆-引导生成」范式，在避免过拟合的同时实现对稀有但有价值样本的密化？

### 方法概述

- **learning_paradigm**: RL (online RL)
- **modality**: multi-modal（状态向量 + 像素图像）
**method_summary**: ^(论文原文 Section 3 (Method), Algorithm 1)

> PGR 训练一个条件扩散模型来捕获智能体的在线经验，使用 classifier-free guidance（CFG）架构，条件丢弃概率为 0.25。核心创新是定义一族「相关性函数」（curiosity-based 前向动力学预测误差、return-based Q 值、TD-error）来引导扩散模型生成更有学习价值的合成 transitions。Curiosity 函数在特征空间计算前向动力学预测误差 ½||g(h(s),a)-h(s')||²，表现最优。生成的合成数据与真实数据按比例混合（默认 r=0.5）用于策略训练，支持更高的 update-to-data ratio（UTD=20~40）。该方法基于 SynthER 框架扩展，在外层循环收集真实 transitions 并更新相关性函数，内层循环训练扩散模型并生成合成数据更新策略。

### 评估与结果

**dataset**:

> DMControl-100k（Quadruped-Walk、Cheetah-Run、Reacher-Hard、Finger-Turn-Hard）、OpenAI Gym（Walker2d-v2、HalfCheetah-v2、Hopper-v2）、DMControl 像素域（Walker-Walk、Cheetah-Run）
**metrics**: ^(论文原文 Table 1 (DMControl-100k), Table 2 (OpenAI Gym))

> DMControl-100k episode return（Table 1）：Quadruped-Walk 927.98±25.18（PGR-Curiosity）vs 727.01±86.66（SynthER）vs 496.75±151.00（REDQ）；Cheetah-Run 817.36±35.93 vs 729.35±49.59 vs 606.86±99.77；Reacher-Hard 915.21±48.24 vs 838.60±131.15 vs 733.54±79.66；Finger-Turn-Hard 885.98±67.29 vs 554.01±220.77 vs 520.53±114.88。OpenAI Gym（Table 2）：Walker2d-v2 5682.33±370.04 vs 4829.32（SynthER）；HalfCheetah-v2 9234.61±658.77 vs 8165.35（SynthER）；Hopper-v2 4101.79±244.05 vs 3395.21（SynthER）。
**baselines**: ^(论文原文 Table 1, Table 2)
- SAC
- REDQ
- DRQ-v2
- MBPO
- Dreamer-v3
- SynthER（无条件生成基线）
- PER（TD-error 优先回放）
- PER（curiosity 优先回放）

### 可复现性

- **code_available**: yes
**limitations**: ^(论文原文 Section 5.3 (Scaling experiments) 及 Discussion)

> 当合成数据比例推至 0.875 时 PGR 和 SynthER 均会灾难性失败；像素域生成受限于策略 CNN 编码器的潜空间而非完整像素空间；相较 SynthER 有约 4.3% 的额外训练时间开销（Table 3）；相关性函数设计依赖于特定 RL 算法的 Q 函数或动力学模型。

### 溯源

**_sources**:
- https://arxiv.org/abs/2410.18082
- https://arxiv.org/html/2410.18082v1
- https://openreview.net/forum?id=5IkDAfabuo
- https://pgenreplay.github.io/
- https://github.com/renwang435/pgr
- https://proceedings.iclr.cc/paper_files/paper/2025/file/74b7956113fdf0ec87288f351a1d8a34-Paper-Conference.pdf
**_evidence**:
- **metrics**: 论文原文 Table 1 (DMControl-100k), Table 2 (OpenAI Gym)
- **training_efficiency_metric**: 论文原文 Table 1 (性能数值), Table 3 (计算开销)
- **limitations**: 论文原文 Section 5.3 (Scaling experiments) 及 Discussion
- **exploration_strategy**: 论文原文 Figure 6a (Dormant Ratio 分析)
- **method_summary**: 论文原文 Section 3 (Method), Algorithm 1
- **baselines**: 论文原文 Table 1, Table 2

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: SAC（actor-critic）
- **reward_design**: 环境原生 reward（非本文贡献重点）
**exploration_strategy**: ^(论文原文 Figure 6a (Dormant Ratio 分析))

> 通过 curiosity-based 相关性函数引导生成高前向动力学预测误差的合成 transitions，间接促进探索多样性；同时 dormant ratio 分析（Figure 6a）表明 PGR-Curiosity 维持低且稳定的神经元休眠比，防止网络退化

### 驾驶特化

- **action_space**: 连续
- **observation_space**: 状态域任务使用本体感知向量；像素域任务在策略 CNN 编码器的 latent space 中表示 transitions (f_θ(s), a, f_θ(s'), r)
- **expert_data_source**: none（纯在线 RL，无专家数据）
- **simulator_or_real_world**: DMControl / OpenAI Gym MuJoCo（仿真）

### 驾驶评测指标

- **closed_loop_eval**: yes（在线 RL 训练过程中持续评估策略表现）
- **long_horizon_planning**: 未提及

### 数据组织与训练效率

- **data_source_type**: synthetic generation（扩散模型生成合成 transitions）+ 在线交互采集
- **data_scale**: 100K 环境步（DMControl-100k 设定）
**training_efficiency_metric**: ^(论文原文 Table 1 (性能数值), Table 3 (计算开销))

> 在 DMControl-100k 上相比 SynthER，Quadruped-Walk 提升 27.6%（927.98 vs 727.01），Finger-Turn-Hard 提升 59.9%（885.98 vs 554.01）；支持 UTD 从 20 扩展至 40（结合 6x 网络参数量扩展）；额外训练时间开销仅 4.3%（Table 3）
- **world_model_type**: none（扩散模型用于生成合成 transitions，非传统世界模型；不做未来状态预测，而是对记忆分布建模）
- **sim_platform**: DMControl / OpenAI Gym MuJoCo
- **curriculum_strategy**: none
- **open_source_status**: code

### 参考来源

- https://arxiv.org/abs/2410.18082
- https://arxiv.org/html/2410.18082v1
- https://openreview.net/forum?id=5IkDAfabuo
- https://pgenreplay.github.io/
- https://github.com/renwang435/pgr
- https://proceedings.iclr.cc/paper_files/paper/2025/file/74b7956113fdf0ec87288f351a1d8a34-Paper-Conference.pdf

---

## DreamerAD: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving

### 论文基本信息

- **title**: DreamerAD: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving
**authors**:
- Pengxuan Yang
- Yupeng Zheng
- Deheng Qian
- Zebin Xing
- Qichao Zhang
- Linbo Wang
- Yichen Zhang
- Shaoyu Guo
- Zhongpu Xia
- Qiang Chen
- Junyu Han
- Lingyun Xu
- Yifeng Pan
- Dongbin Zhao
- **year**: 2026
- **venue**: arXiv 2026
- **venue_tier**: tier_4
- **arxiv_id**: 2603.24587
- **url**: https://arxiv.org/abs/2603.24587

### 研究定位

- **problem_type**: 方法论文
- **task**: urban driving（城市自动驾驶端到端规划）
**key_contribution**:

> 提出首个基于潜在世界模型的 RL 框架 DreamerAD，通过 shortcut forcing 将扩散模型采样从 100 步压缩至 1 步（80 倍加速），结合自回归密集奖励模型和高斯词汇采样 GRPO，在 NavSim v2 上以 87.7 EPDMS 达到 SOTA。
- **research_question**: 如何在保持视觉可解释性的前提下，将像素级扩散世界模型的推理延迟从 2 秒/帧降低到可供高频 RL 交互使用的水平，从而实现高效的基于想象的强化学习训练？

### 方法概述

- **learning_paradigm**: hybrid（IL 预训练 + model-based RL 微调）
- **modality**: multi-modal（8 路环视 RGB 相机 + LiDAR 点云）
**method_summary**:

> DreamerAD 基于 Epona（自回归扩散世界模型）构建潜在空间 RL 框架。首先，Shortcut Forcing 机制利用递归多分辨率步长压缩和师生蒸馏将 rectified flow 的采样步数从 100 压缩至 1 步，推理延迟降至 0.03 秒/帧。其次，自回归密集奖励模型（AD-RM）在潜在空间上直接操作，通过查询压缩和交叉注意力机制对 8 个驾驶指标在多时间步上进行细粒度信用分配。最后，高斯词汇采样（Gaussian Vocabulary Sampling）为 GRPO 提供物理可行的轨迹候选，结合马氏距离排序和混合采样策略约束探索空间。

### 评估与结果

- **dataset**: NavSim v2（基于 nuPlan 数据集构建的闭环评测基准，训练集 1192 场景，测试集 136 场景）；同时在 NavSim v1 上验证
**metrics**:
- **NavSim_v2**:
  - EPDMS: 87.7（SOTA）
  - NC: 98.0
  - DAC: 97.2
  - DDC: 99.5
  - TLC: 99.8
  - EP: 87.8
  - TTC: 97.4
  - LK: 97.5
  - HC: 98.3
  - EC: 72.4
- **NavSim_v1**:
  - PDMS: 88.7
  - NC: 98.0
  - DAC: 97.2
  - TTC: 94.3
  - Comf: 100.0
  - EP: 83.1
- **来源**: Table 1（NavSim v2）, Table 2（NavSim v1）
**baselines**:
- Epona（基线世界模型，EPDMS 85.1）
- TransFuser
- UniAD
- VAD
- PARA-Drive
- SparseDrive
- Hydra-MDP
- AutoVLA
- RecogDrive

### 可复现性

- **code_available**: no
**limitations**:

> 1) EP（ego progress）下降 0.8 分，反映安全优先策略下驾驶激进性的有意让步；2) 相比 AutoVLA/RecogDrive 等方法整体得分偏低，因后者使用更强的预训练编码器，而 DreamerAD 使用从无监督驾驶视频训练的编码器；3) 世界模型在近专家示范上训练，对分布外轨迹易产生幻觉（通过词汇约束缓解）。

### 溯源

- **_sources**: https://arxiv.org/abs/2603.24587, https://arxiv.org/html/2603.24587v1
**_evidence**:
- **metrics.NavSim_v2**: Table 1（论文原文）
- **metrics.NavSim_v1**: Table 2（论文原文）
- **training_efficiency_metric.推理加速**: Table 4（论文原文）：1 步推理 0.03s/帧，EPDMS 87.7
- **training_efficiency_metric.数据效率**: Table 5（论文原文）：20% 数据 EPDMS 87.5
- **reward_components**: Section 3.2（论文原文）
- **method_summary.shortcut_forcing**: Section 3.1（论文原文）
- **method_summary.AD-RM**: Section 3.2（论文原文）
- **method_summary.GRPO**: Section 3.3（论文原文）
- **ablation**: Table 3（论文原文）：SF-WM+AD-RM+Vocab Sampling = 87.7 EPDMS

### RL 方法特化

- **rl_paradigm**: model-based RL（基于潜在世界模型的 imagination-based RL）
- **policy_type**: GRPO（Group Relative Policy Optimization）+ 行为克隆正则化
- **reward_design**: learned reward（自回归密集奖励模型，从闭环评测标注学习）
**reward_components**: ^(Section 3.2（论文原文）)
- NC（无碰撞）
- DAC（可行驶区域合规）
- DDC（行驶方向合规）
- TLC（交通灯合规）
- EP（自车行进进度）
- TTC（碰撞时间）
- LK（车道保持）
- HC（历史舒适性）
**reward_conflict_handling**:

> 层次化融合：安全项 {NC, DAC, DDC, TLC} 通过对数乘积融合（logarithmic fusion），违规时主导总奖励；任务项 {EP, TTC, LK, HC} 通过加权求和融合。公式: r_total = log(prod(r_i^w_i)) + sum(w_j * r_j)。
**exploration_strategy**:

> 高斯词汇采样（Gaussian Vocabulary Sampling）：从策略轨迹为中心的高斯分布中采样候选轨迹，通过马氏距离排序选取 g1 个判别性样本和 g2 个近邻样本（G=g1+g2），约束探索在物理可行轨迹空间内。

### 驾驶特化

- **action_space**: trajectory（轨迹级：从 8192 个参考轨迹中筛选 256 个代表性轨迹构成词汇表，x 阈值 10m, y 阈值 5m, theta 阈值 20 度）
- **observation_space**: latent（通过 DCAE 编码器将环视 RGB 图像压缩为 Z in R^(B x P x 512 x C) 的潜在表示）
- **expert_data_source**: human driving（nuPlan 真实驾驶数据）
- **simulator_or_real_world**: NAVSIM（基于 nuPlan 真实数据的非反应式闭环评测）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **long_horizon_planning**: 未提及

### 数据组织与训练效率

- **data_source_type**: real-world logs（nuPlan 真实驾驶日志）
- **data_scale**: 训练集 1192 场景，测试集 136 场景（NavSim v2 基准）
**training_efficiency_metric**:

> 80 倍推理加速（扩散采样从 100 步压缩至 1 步）；单步推理延迟 0.03 秒/帧（对比原始 2 秒/帧）；RL 阶段训练约 8 小时（2 epochs）；奖励模型对数据高效（20% 数据 EPDMS 87.5 vs 100% 数据 87.7）
- **reward_design_method**: learned reward（自回归密集奖励模型，基于二元交叉熵损失训练，支持 8 个时间步的多预测视野）
- **world_model_type**: latent（基于 Epona 的自回归扩散世界模型 + rectified flow matching，通过 shortcut forcing 蒸馏至单步推理）
- **sim_platform**: NAVSIM（v1 和 v2）
- **curriculum_strategy**: none
- **open_source_status**: none

### 参考来源

- https://arxiv.org/abs/2603.24587
- https://arxiv.org/html/2603.24587v1

*不确定字段*: doi, code_repo, project_page, driving_score, route_completion, collision_rate, intervention_rate, curriculum_design

---

## AdaWM: Adaptive World Model based Planning for Autonomous Driving

### 论文基本信息

- **title**: AdaWM: Adaptive World Model based Planning for Autonomous Driving
**authors**:
- Hang Wang
- Xin Ye
- Feng Tao
- Abhirup Mallik
- Burhaneddin Yaman
- Liu Ren
- Junshan Zhang
- **year**: 2025
- **venue**: ICLR 2025
- **venue_tier**: tier_1
- **arxiv_id**: 2501.13072
- **url**: https://openreview.net/forum?id=NEu8wgPctU

### 研究定位

- **problem_type**: 方法论文
- **task**: urban driving（城市自动驾驶规划，含右转、左转、环岛等多种场景）
**key_contribution**:

> 提出 AdaWM 框架解决世界模型 pretrain-finetune 中的分布偏移问题，通过 mismatch identification（基于 TV 距离量化策略和动力学模型不匹配程度）和 alignment-driven finetuning（基于 LoRA 低秩适配选择性更新策略或模型），在 CARLA 多任务上显著超越 DreamerV3 等基线。
- **research_question**: 在世界模型 RL 的 pretrain-finetune 范式中，如何诊断并高效修正策略不匹配与动力学模型不匹配导致的性能退化？

### 方法概述

- **learning_paradigm**: hybrid（offline 预训练 + online RL 微调，offline-to-online）
- **modality**: camera（鸟瞰视图 BEV 表示）
**method_summary**:

> AdaWM 解决世界模型 pretrain-finetune 范式中的分布偏移问题。首先，通过 Total Variation（TV）距离分别量化策略不匹配（D_TV(pi||pi_hat)）和动力学模型不匹配（D_TV(P||P_hat)），以阈值参数 C 决定优先更新哪个组件。其次，对动力学模型采用 LoRA 低秩适配（仅更新低维权重矩阵 B），对策略采用加权凸组合分解（更新混合权重 Delta）。理论分析（Theorem 1）给出性能差距上界的分解公式，证明选择性更新的合理性。

### 评估与结果

- **dataset**: CARLA 仿真器（Bench2Drive 数据集用于预训练，CARLA Leaderboard v2 任务用于评测）
**metrics**:
- **CARLA_tasks**:
  - ROM03: {'TTC': 2.05, 'SR': 0.82}
  - RTD12: {'TTC': 1.25, 'SR': 0.66}
  - LTM03: {'TTC': 1.32, 'SR': 0.72}
  - LTD03: {'TTC': 1.92, 'SR': 0.7}
- **指标说明**: TTC = Time-to-Collision（越高越安全），SR = Success Rate（成功率，越高越好）
- **对比DreamerV3**:
  - ROM03: {'TTC_提升': '0.95 -> 2.05（+115%）', 'SR_提升': '0.40 -> 0.82（+105%）'}
  - RTD12: {'TTC_提升': '0.42 -> 1.25（+198%）', 'SR_提升': '0.32 -> 0.66（+106%）'}
  - LTM03: {'TTC_提升': '0.25 -> 1.32（+428%）', 'SR_提升': '0.28 -> 0.72（+157%）'}
  - LTD03: {'TTC_提升': '0.15 -> 1.92（+1180%）', 'SR_提升': '0.35 -> 0.70（+100%）'}
- **来源**: Table 2, Table 3（论文原文）
**baselines**:
- DreamerV3（最强 RL 基线，model-based RL）
- UniAD（监督学习方法）
- VAD（监督学习方法）
- Think2Drive（基于 DreamerV3 的 RL 方法）
- 消融对比：No finetuning / Policy-only / Model-only / Model+Policy

### 可复现性

- **code_available**: no（论文声称将提供实验复现文档和超参数，但截至目前未发现公开代码仓库）
- **limitations**: 1) 实验仅在 CARLA 仿真器上验证，未涉及真实世界数据；2) 阈值参数 C 需要调优（敏感性实验显示 C=5 最优，过大或过小均导致性能下降）；3) 论文未充分讨论多智能体交互场景的泛化能力。

### 溯源

**_sources**:
- https://openreview.net/forum?id=NEu8wgPctU
- https://arxiv.org/abs/2501.13072
- https://arxiv.org/html/2501.13072v1
- https://proceedings.iclr.cc/paper_files/paper/2025/hash/d4c745dcbaf8ef0d7e145754e31b1516-Abstract-Conference.html
**_evidence**:
- **metrics.CARLA_tasks**: Table 2（论文原文）
- **metrics.消融对比**: Table 3（论文原文）
- **metrics.参数敏感性**: Table 4（论文原文）：C=5 为最优阈值
- **training_efficiency_metric**: 论文原文：预训练 12h / 微调 1h（单 V100 GPU）
- **method_summary.TV_距离**: Section 3.1（论文原文）
- **method_summary.LoRA**: Section 3.2（论文原文）
- **method_summary.理论分析**: Theorem 1（论文原文）
- **reward_components**: Section 4.1（论文原文）

### RL 方法特化

- **rl_paradigm**: model-based RL（offline-to-online，pretrain-finetune 范式）
- **policy_type**: actor-critic（基于 DreamerV3 的 actor-critic 架构，策略为加权凸组合分解）
- **reward_design**: 手工设计（五个属性的加权求和）
- **reward_components**: safety（安全性）, comfort（舒适性）, driving time（驾驶时间）, velocity（速度）, distance to waypoints（到路径点的距离） ^(Section 4.1（论文原文）)
- **reward_conflict_handling**: 加权求和（weighted sum of five attributes）
- **exploration_strategy**: 基于 DreamerV3 的 imagination-based 探索，在学习的世界模型潜在空间中进行策略优化

### 驾驶特化

- **action_space**: 连续（加速/制动控制）
- **observation_space**: BEV（鸟瞰视图，统一多模态信息的视觉表示）
- **simulator_or_real_world**: CARLA

### 驾驶评测指标

- **closed_loop_eval**: yes
- **long_horizon_planning**: 未提及

### 数据组织与训练效率

- **data_source_type**: simulator（CARLA 仿真器生成的驾驶数据）
- **data_scale**: 预训练使用 Bench2Drive 数据集和 CARLA Leaderboard v2 数据
- **training_efficiency_metric**: 预训练 12 小时（单 V100 GPU）；微调仅需 1 小时（单 V100 GPU）；LoRA 低秩适配仅更新低维参数子集，显著降低微调成本 ^(论文原文：预训练 12h / 微调 1h（单 V100 GPU）)
- **reward_design_method**: hand-crafted（五属性加权求和：安全、舒适、驾驶时间、速度、路径点距离）
- **world_model_type**: latent（基于 DreamerV3 的 RNN 潜在动力学模型，含自编码器 + 循环隐状态预测 + 解码器）
- **sim_platform**: CARLA
- **curriculum_strategy**: none（但采用 pretrain-finetune 范式，预训练任务与微调任务不同）
- **open_source_status**: none（承诺开源但截至目前未公开）

### 参考来源

- https://openreview.net/forum?id=NEu8wgPctU
- https://arxiv.org/abs/2501.13072
- https://arxiv.org/html/2501.13072v1
- https://proceedings.iclr.cc/paper_files/paper/2025/hash/d4c745dcbaf8ef0d7e145754e31b1516-Abstract-Conference.html

*不确定字段*: doi, code_repo, project_page, expert_data_source, driving_score, route_completion, collision_rate, intervention_rate, curriculum_design

---

## InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement

### 论文基本信息

- **title**: InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement
- **authors**: Feeza Khan Khanzada, Jaerock Kwon
- **year**: 2025
- **venue**: arXiv 2025
- **venue_tier**: tier_4
- **arxiv_id**: 2512.18850
- **url**: https://arxiv.org/abs/2512.18850

### 研究定位

- **problem_type**: 方法论文
- **task**: urban driving（城市自动驾驶：车道保持与碰撞规避）
**key_contribution**:

> 提出基于 DreamerV3 的 reward-free 预训练框架 InDRiVE，利用潜在集成分歧（latent ensemble disagreement）作为内在动机信号驱动无奖励探索，在 CARLA 中仅用 500k 环境步预训练即可实现 zero-shot 迁移到未见城镇，并以 10k 步 few-shot 微调达到接近任务专训 DreamerV3 的性能，同时泛化能力显著更强。
- **research_question**: 能否通过纯内在动机驱动的 reward-free 世界模型预训练，学习到可复用的驾驶潜在表示，从而消除对手工任务奖励的依赖，并实现 zero-shot / few-shot 迁移到新环境和新任务？

### 方法概述

- **learning_paradigm**: hybrid（reward-free 内在动机预训练 + 少量外在奖励微调）
- **modality**: camera（128x128 前视语义分割图像）
**method_summary**:

> InDRiVE 基于 DreamerV3 的循环状态空间模型（RSSM）构建世界模型，采用 32x32 离散随机潜在变量。预训练阶段使用 K=8 的集成前向预测器，以预测下一时刻随机潜在状态的方差作为潜在分歧（Latent Disagreement）内在奖励信号，驱动想象空间中的 actor-critic 探索策略学习。预训练完成后冻结世界模型参数，仅用 10k 步外在奖励微调任务策略和价值网络，实现 few-shot 下游任务适配。该方法同时对比了 ICM 和 RND 两种替代内在动机方案，证明潜在分歧在驾驶场景中的优越性。

### 评估与结果

- **dataset**: CARLA 0.9.15 仿真环境（Town01 训练，Town02 测试迁移；车辆密度 5/10/20；10 Hz 控制频率；1000 步/回合）
**metrics**:
- **zero_shot_success_rate**:
  - InDRiVE_Town01_avg: 75.65%
  - InDRiVE_Town02_avg: 73.20%
  - generalization_gap: 2.45 个百分点
  - ICM_Town01_avg: 62.58%
  - ICM_Town02_avg: 48.61%
  - ICM_gap: 13.97 个百分点
  - RND_Town01_avg: 68.58%
  - RND_Town02_avg: 55.83%
  - RND_gap: 12.75 个百分点
- **few_shot_lane_following**:
  - InDRiVE_Town01: 97.59%
  - InDRiVE_Town02: 93.67%
  - InDRiVE_gap: 3.92 个百分点
  - DreamerV3_Town01: 100%
  - DreamerV3_Town02: 89.01%
  - DreamerV3_gap: 10.99 个百分点
- **few_shot_collision_avoidance**:
  - InDRiVE_Town01: 96.43%
  - InDRiVE_Town02: 94.78%
  - InDRiVE_gap: 1.65 个百分点（所有方法中最小）
- **来源**: Table III（zero-shot）, Table IV（few-shot 车道保持）, Table V（few-shot 碰撞规避）, Table VI（平均 zero-shot 汇总）
- **baselines**: DreamerV3（从零开始使用任务奖励训练 510k 步）, DreamerV3 + ICM（潜在空间内在好奇心模块）, DreamerV3 + RND（潜在空间随机网络蒸馏）

### 可复现性

- **code_available**: no
**limitations**:

> 1) 仅在 CARLA Town01 到 Town02 的迁移上验证，未涉及更多城镇或真实世界；2) 观测仅使用语义分割图像而非原始 RGB；3) 采用简化的离散控制空间（3x3=9 个动作）；4) 结果应被视为城镇/布局迁移下的受控实验证据，而非完整驾驶系统的评估；5) 未提供 GPU 型号和训练时间等硬件细节。

### 溯源

- **_sources**: https://arxiv.org/abs/2512.18850, https://arxiv.org/html/2512.18850
**_evidence**:
- **metrics.zero_shot_success_rate**: Table III, Table VI（论文原文）
- **metrics.few_shot_lane_following**: Table IV（论文原文）
- **metrics.few_shot_collision_avoidance**: Table V（论文原文）
- **reward_components**: Table I（论文原文，外在奖励权重配置）
- **exploration_strategy**: Section III-B / Equation 3（论文原文，Latent Disagreement 公式）
- **action_space**: Section IV-B（论文原文）
- **observation_space**: Section IV-B（论文原文）
- **method_summary.RSSM**: Section III-A（论文原文）
- **method_summary.ensemble**: Section III-B（论文原文，K=8 ensemble）
- **data_scale**: Section IV-A（论文原文，500k 预训练 + 10k 微调）

### RL 方法特化

- **rl_paradigm**: model-based RL（基于 DreamerV3 世界模型的 imagination-based RL + 内在动机探索）
- **policy_type**: actor-critic（DreamerV3 风格的想象空间 actor-critic，预训练探索策略 + 微调任务策略）
- **reward_design**: 混合（预训练阶段为纯内在奖励 / 微调阶段为手工设计外在奖励）
**reward_components**: ^(Table I（论文原文，外在奖励权重配置）)
- 内在奖励：潜在分歧（Latent Disagreement）= K 个集成预测器对下一潜在状态预测方差的均值
- 外在奖励-航点进度（waypoint progress，车道保持权重 1.0 / 碰撞规避权重 0.5）
- 外在奖励-速度跟踪（speed tracking，车道保持 0.05 / 碰撞规避 0.03）
- 外在奖励-车道保持惩罚（lane keeping penalty，车道保持 2.0 / 碰撞规避 1.0）
- 外在奖励-碰撞惩罚（collision penalty，车道保持 30.0 / 碰撞规避 80.0）
- 外在奖励-到达目的地奖励（destination bonus = 100）
- 外在奖励-时间惩罚（0.01）
- 外在奖励-横向速度惩罚（上限 0.5 m/s）
- **reward_conflict_handling**: 分阶段处理：预训练阶段仅使用内在奖励（无冲突）；微调阶段使用加权求和的多分量外在奖励，通过手动调整权重平衡安全性与任务进度，车道保持与碰撞规避任务使用不同的权重配置。
- **curriculum_design**: 隐式课程：预训练期间每 10,000 步随机重采样交通密度（从 {5, 10, 20} 辆车中选取），形成逐步多样化的训练分布。
**exploration_strategy**: ^(Section III-B / Equation 3（论文原文，Latent Disagreement 公式）)

> 潜在集成分歧（Latent Ensemble Disagreement）：使用 K=8 个轻量级前向预测器预测下一步随机潜在状态，以预测方差均值作为认识论不确定性代理和内在奖励信号，驱动策略探索世界模型不确定的状态区域。同时对比了 ICM（前向预测误差）和 RND（随机网络蒸馏）两种替代方案。

### 驾驶特化

- **action_space**: 离散（steering: {-0.3, 0.0, 0.3} x throttle: {0.0, 0.2, 0.3} x brake: 固定 0.0 = 共 9 个离散动作，10 Hz 控制频率） ^(Section IV-B（论文原文）)
- **observation_space**: raw sensor（128x128 前视语义分割图像，3 通道 RGB 编码的 CARLA 语义 palette，归一化至 [0,1]；无高级路线指令或特权仿真状态） ^(Section IV-B（论文原文）)
- **expert_data_source**: none（reward-free 预训练无需专家数据；CARLA TrafficManager 控制非自车车辆）
- **simulator_or_real_world**: CARLA（0.9.15 同步模式）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **long_horizon_planning**: 未提及

### 数据组织与训练效率

- **data_source_type**: simulator（CARLA 在线交互生成）
- **data_scale**: 预训练 500k 环境步（Town01）；微调 10k 环境步/任务；评估每配置 50 回合 x 5 随机种子 ^(Section IV-A（论文原文，500k 预训练 + 10k 微调）)
**training_efficiency_metric**:

> 500k 步 reward-free 预训练 + 10k 步 few-shot 微调即可达到接近 510k 步从零任务训练的性能；zero-shot 泛化差距仅 2.45 个百分点（对比 ICM 13.97 和 RND 12.75）；few-shot 碰撞规避泛化差距仅 1.65 个百分点（所有方法中最小）
- **reward_design_method**: hand-crafted（外在奖励为手工设计的加权多分量奖励）+ intrinsic reward（预训练阶段的潜在分歧内在奖励为自动计算）
- **world_model_type**: latent（DreamerV3 风格 RSSM：确定性隐状态 h_t + 离散随机潜在 s_t，32 个类别变量 x 32 类，特征表示 u_t = [h_t; s_t]）
- **sim_platform**: CARLA（0.9.15）
- **curriculum_strategy**: none（无显式课程策略，但交通密度每 10k 步随机重采样可视为隐式多样化）
- **open_source_status**: none

### 参考来源

- https://arxiv.org/abs/2512.18850
- https://arxiv.org/html/2512.18850

*不确定字段*: doi, code_repo, project_page, driving_score, route_completion, collision_rate, intervention_rate

---

## V-Max: A Reinforcement Learning Framework for Autonomous Driving

### 论文基本信息

- **title**: V-Max: A Reinforcement Learning Framework for Autonomous Driving
- **authors**: Valentin Charraut, Wael Doulazmi, Thomas Tournaire, Thibault Buhet
- **year**: 2025
- **venue**: RLC 2025（Reinforcement Learning Conference / Reinforcement Learning Journal, vol. 6, pp. 2427-2451）
- **venue_tier**: tier_3
- **arxiv_id**: 2503.08388
- **url**: https://arxiv.org/abs/2503.08388
- **code_repo**: https://github.com/valeoai/V-Max ^(GitHub valeoai/V-Max（136 stars, 17 forks, Apache 许可证）)

### 研究定位

- **problem_type**: 系统论文
- **task**: urban driving（城市自动驾驶运动规划与决策）
**key_contribution**:

> 提出首个基于 Waymax 的全 JAX 实现开源 RL 研究框架 V-Max，集成 ScenarioMax 多数据集支持（WOMD/nuPlan/Argoverse 2）、可配置观测与奖励函数、多种 Transformer 编码器和标准 RL/IL 算法（SAC/PPO/BC），在单 L4 GPU 上实现训练-仿真一体化，SAC 策略在 WOMD 验证集上达到 97.86% 完成准确率和 0.892 V-Max 综合评分。
- **research_question**: 如何构建一个标准化、高效、可扩展的 RL 研究框架，使自动驾驶 RL 研究能够在硬件加速仿真环境中系统地评估观测函数、奖励塑形、训练数据选择、网络架构和学习算法对性能和样本效率的影响？

### 方法概述

- **learning_paradigm**: RL（支持在线 RL: SAC/PPO；同时支持 IL: BC 及混合 BC+SAC）
- **modality**: multi-modal（BEV 表示：轨迹特征 + 路网特征 + 交通灯特征 + 路径目标特征，自车坐标系）
**method_summary**:

> V-Max 将 Waymax 硬件加速仿真器与 ScenarioMax 数据标准化工具相结合，构建端到端全 JAX 计算图。观测空间采用自车坐标系 BEV 表示，包含最近 8-16 个物体的轨迹特征（速度、朝向、尺寸）、2 米间隔采样的路网特征（方向、限速）、5 个最近交通灯状态、以及 10 个间隔 5 米的 SDC 路径目标点。动作空间为连续的加速度和转向角，通过自行车模型映射到车辆动力学。奖励函数采用三级层次结构：安全（碰撞/出路/闯红灯）、导航（安全+路线偏离+进度）、行为（导航+舒适性+限速）。框架重新实现了 nuPlan 评测指标并新增红灯违规和多车道占用检测，通过加权混合计算 V-Max 综合评分。

### 评估与结果

- **dataset**: Waymo Open Motion Dataset（WOMD，41,872 验证场景）；nuPlan 数据集（跨数据集泛化验证）；Argoverse 2（通过 ScenarioMax 支持）
**metrics**:
- **WOMD_closed_loop_non_reactive**:
  - SAC_accuracy: 97.86%
  - SAC_collision_rate: 0.89%
  - SAC_vmax_score: 0.892
  - Expert_accuracy: 98.26%
  - Expert_collision_rate: 0.49%
  - Expert_vmax_score: 0.945
  - PDM_accuracy: 93.60%
  - PDM_collision_rate: 0.96%
  - PDM_vmax_score: 0.887
  - BC_accuracy: 79.42%
  - BC_collision_rate: 13.14%
  - BC_vmax_score: 0.721
  - PPO_accuracy: 90.75%
  - PPO_collision_rate: 7.81%
  - PPO_vmax_score: 0.784
- **encoder_comparison**:
  - LQ_accuracy: 97.45+-0.22%
  - LQ_collision: 1.73+-0.15%
  - LQ_vmax_score: 0.87+-0.01
  - Wayformer_accuracy: 96.08+-0.42%
  - MTR_accuracy: 95.94+-0.24%
  - MLP_accuracy: 87.54+-0.48%
- **cross_dataset**:
  - WOMD_trained_on_nuPlan_accuracy: 87.73+-0.64%
  - WOMD_trained_on_nuPlan_vmax_score: 0.76+-0.01
- **reactive_eval**:
  - SAC_accuracy: 98.5%
  - Expert_accuracy: 98.4%
- **adversarial_ReGentS**:
  - SAC_accuracy: 76%
  - PDM_accuracy: 53%
  - IDM_accuracy: 43%
- **来源**: Table 5（基准对比）, Table 2（编码器对比）, Table 3（奖励塑形）, Table 4（跨数据集）, Table 6（反应式评估）, Table 7（对抗评估）
**baselines**:
- Expert（专家轨迹上界）
- SAC（Soft Actor-Critic）
- PPO（Proximal Policy Optimization）
- BC（Behavioral Cloning，Wayformer 编码器）
- BC+SAC（混合训练）
- PDM-Closed（基于规则的规划器）
- IDM（Intelligent Driver Model）

### 可复现性

- **code_available**: yes
**limitations**:

> 1) 非反应式评估中当智能体偏离专家轨迹时导致不真实交互（如减速后被追尾）；2) 策略仍无法优化舒适性指标；3) SDC 路径重建在 JAX jitted 函数中可能存在误差；4) 驾驶难度呈长尾分布，大多数场景容易解决而少数场景挑战性极高；5) 设计为单智能体 RL，多智能体学习不如 GPUDrive；6) 框架不预设通用目标，需实践者自定义期望行为。

### 溯源

**_sources**:
- https://arxiv.org/abs/2503.08388
- https://arxiv.org/html/2503.08388v3
- https://github.com/valeoai/V-Max
- https://rlj.cs.umass.edu/2025/papers/Paper295.html
**_evidence**:
- **metrics.WOMD_closed_loop_non_reactive**: Table 5（论文原文）
- **metrics.encoder_comparison**: Table 2（论文原文）
- **metrics.cross_dataset**: Table 4（论文原文）
- **metrics.reactive_eval**: Table 6（论文原文）
- **metrics.adversarial_ReGentS**: Table 7（论文原文）
- **reward_components**: Section 4.3 / Equation 1-3（论文原文，三级奖励层次）
- **training_efficiency_metric.SPS**: Table 8（论文原文，吞吐量基准）
- **training_efficiency_metric.sample_efficiency**: Table 11（论文原文，SAC 25M vs BC/PPO 200M 步）
- **action_space**: Section 4.1（论文原文，连续自行车模型）
- **observation_space**: Section 4.2 / Table 1（论文原文，观测特征配置）
- **code_repo**: GitHub valeoai/V-Max（136 stars, 17 forks, Apache 许可证）

### RL 方法特化

- **rl_paradigm**: online RL（SAC / PPO；同时支持 IL 基线 BC）
- **policy_type**: SAC（最优配置）/ PPO / actor-critic（Transformer 编码器 + MLP 策略头）
- **reward_design**: 手工设计（三级层次化二值指示函数组合）
- **reward_components**: 安全层：碰撞惩罚（-1）, 安全层：出路惩罚（-1）, 安全层：闯红灯惩罚（-1）, 导航层：安全 + 偏离路线惩罚（-0.2）+ 行进进度奖励（+0.2）, 行为层：导航 + 舒适性奖励（+0.2）+ 超速惩罚（-0.1） ^(Section 4.3 / Equation 1-3（论文原文，三级奖励层次）)
- **reward_conflict_handling**: 层次化：三级嵌套结构，安全奖励为最底层（必须满足），导航奖励在安全基础上叠加路线与进度，行为奖励在导航基础上叠加舒适性与限速。导航奖励（进度 0.2 + 偏离 -0.2）通过网格搜索确定为最优配置。
- **exploration_strategy**: SAC 的最大熵探索（自动温度调节，初始 alpha=0.2）；PPO 使用标准熵正则化（alpha=0.2）

### 驾驶特化

- **action_space**: 连续（加速度 + 转向角，通过自行车模型映射到车辆动力学） ^(Section 4.1（论文原文，连续自行车模型）)
**observation_space**: ^(Section 4.2 / Table 1（论文原文，观测特征配置）)

> vectorized（自车坐标系 BEV 向量化表示：最近 8-16 个物体的轨迹特征（速度/朝向/尺寸）+ 路网特征（2m 间隔采样的方向/限速）+ 5 个最近交通灯状态 + 10 个路径目标点（5m 间隔）；空间过滤：前方 50m、后方 5m、两侧 20m；时序上下文 1-5 步）
- **expert_data_source**: human driving（WOMD / nuPlan 真实驾驶日志，用于场景初始化和专家轨迹参考）
- **simulator_or_real_world**: Waymax（基于 WOMD 真实场景的硬件加速仿真器）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **route_completion**: 97.86%（SAC，WOMD 验证集闭环非反应式，Table 5 中 Accuracy 指标）
- **collision_rate**: 0.89%（SAC，WOMD 验证集闭环非反应式，Table 5）
- **long_horizon_planning**: 未提及

### 数据组织与训练效率

- **data_source_type**: real-world logs（WOMD / nuPlan / Argoverse 2 真实驾驶日志，通过 ScenarioMax 统一格式化）
- **data_scale**: WOMD 验证集 41,872 场景；多智能体扩展 31,379 场景（平均 8.72 个可控智能体/场景）；每场景 9 秒时长、10 Hz 频率
**training_efficiency_metric**:

> SAC 仅需 25M 步达到最优性能（对比 BC/PPO 需 200M 步）；单 L4 GPU 12-48 小时训练；V-Max 全流水线批处理吞吐量 4,609 SPS（32 场景批次），比 CPU 仿真器（nuPlan/MetaDrive/Nocturne）快 2-3 个数量级；反应式评估中 SAC 98.5% 准确率超过专家 98.4%
- **reward_design_method**: hand-crafted（三级层次化二值指示函数，通过网格搜索优化权重）
- **world_model_type**: none（无世界模型，直接在线 model-free RL）
- **sim_platform**: Waymax（通过 ScenarioMax 扩展支持 WOMD/nuPlan/Argoverse 2）
- **curriculum_strategy**: none
- **open_source_status**: code（GitHub 开源全部框架代码 + HuggingFace 托管预处理数据集）

### 参考来源

- https://arxiv.org/abs/2503.08388
- https://arxiv.org/html/2503.08388v3
- https://github.com/valeoai/V-Max
- https://rlj.cs.umass.edu/2025/papers/Paper295.html

*不确定字段*: doi, project_page, driving_score, intervention_rate, curriculum_design

---

## Multi-Objective Reinforcement Learning for Adaptable Personalized Autonomous Driving

### 论文基本信息

- **title**: Multi-Objective Reinforcement Learning for Adaptable Personalized Autonomous Driving
- **authors**: Hendrik Surmann, Jorge de Heuvel, Maren Bennewitz
- **year**: 2025
- **venue**: ICRA 2025 (IEEE International Conference on Robotics and Automation) ^(IEEE Xplore (https://ieeexplore.ieee.org/document/11163190/))
- **venue_tier**: tier_1
- **arxiv_id**: 2505.05223
- **url**: https://arxiv.org/abs/2505.05223
- **code_repo**: https://github.com/HumanoidsBonn/morl_preference_driving ^(论文原文声称 + GitHub 仓库可访问 (https://github.com/HumanoidsBonn/morl_preference_driving))

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（urban driving），个性化驾驶风格适配
**key_contribution**:

> 首次将 Preference-Driven MORL（PD-MORL）应用于视觉输入的端到端自动驾驶场景，通过连续偏好权重向量 lambda 在运行时动态调节驾驶风格（效率、舒适性、速度、激进性），无需重训练策略。单一策略即可覆盖整个偏好空间，并在 CARLA 仿真器中验证了偏好反映的统计显著性。
- **research_question**: 如何训练一个单一的端到端自动驾驶策略，使其能在运行时根据连续偏好向量动态适配不同驾驶风格，而无需为每种风格重新训练？

### 方法概述

- **learning_paradigm**: RL
- **modality**: camera（前置语义分割图像 + 车辆里程计）
**method_summary**: ^(Section III PD-MORL TD3 Algorithm (arXiv 论文原文))

> 基于 PD-MORL TD3（Preference-Driven Multi-Objective TD3）算法训练单一策略网络。策略以连续偏好向量 lambda 属于 [0,1]^4 为条件输入，通过偏好插值器将 lambda 映射到归一化潜在空间，并使用角度损失约束 Q 值方向与偏好对齐。训练时每个 episode 随机采样偏好向量（归一化凸组合），结合偏好感知的 Hindsight Experience Replay（HER）增强偏好泛化。视觉特征由截断 ResNet-18 从 224x224 语义分割图像提取为 128 维向量，与里程计、动作历史、导航路点、限速拼接为 154 维状态输入 Actor-Critic MLP。评估时固定偏好向量即可获得对应驾驶风格。

### 评估与结果

- **dataset**: CARLA 仿真器自生成数据（无离线数据集），训练时在 Town01-Town04 随机路线上在线采集
**metrics**: ^(Table I (arXiv 论文原文 v2))

> Driving Score: 42+/-17%；Preference Score: 38+/-3 (x10^2)；Preference Alignment: 11.30+/-0.06 度；Route Completion: 57+/-16%；Vehicle Collision Rate: 0.40+/-0.43 (x10^2)；Environment Collision Rate: 0.38+/-0.38 (x10^2)；Lane Invasion Rate: 0.32+/-0.05 (x10)；Lane Deviation: 1.31+/-0.34m（以上均为最佳配置 ResNet+SEG 的结果，10 个随机种子 x 7 个场景 x 540 个偏好向量的均值+/-标准差，来自 Table I）
**baselines**:
- ResNet+SEG（最佳配置，本文方法）
- MobileNet+SEG
- 自定义 CNN+SEG
- ResNet+RGB
- ResNet+Depth
- ResNet+RGB-D
- ResNet+SEG-D

### 可复现性

- **code_available**: yes
**limitations**:

> 交通灯遵守未纳入考虑；高级交通规则仅部分支持；仅在 CARLA 仿真器中评估，无真实世界部署验证；仅包含四个偏好维度（舒适性、效率、速度、激进性）；仅使用前置单目相机；论文未与其他个性化驾驶或 MORL 基线方法进行对比，仅做了自身消融实验。

### 溯源

**_sources**:
- https://arxiv.org/abs/2505.05223
- https://arxiv.org/html/2505.05223
- https://arxiv.org/html/2505.05223v1
- https://ieeexplore.ieee.org/document/11163190/
- https://github.com/HumanoidsBonn/morl_preference_driving
**_evidence**:
- **metrics**: Table I (arXiv 论文原文 v2)
- **reward_components**: Section III-C Reward Design + Table II (arXiv 论文原文)
- **observation_space**: Section III-B State Representation (arXiv 论文原文)
- **action_space**: Section III-B Action Space (arXiv 论文原文)
- **method_summary**: Section III PD-MORL TD3 Algorithm (arXiv 论文原文)
- **driving_score**: Table I (arXiv 论文原文)
- **route_completion**: Table I (arXiv 论文原文)
- **collision_rate**: Table I (arXiv 论文原文)
- **preference_alignment**: Table I + Figure 4 统计显著性检验 (arXiv 论文原文)
- **venue**: IEEE Xplore (https://ieeexplore.ieee.org/document/11163190/)
- **code_repo**: 论文原文声称 + GitHub 仓库可访问 (https://github.com/HumanoidsBonn/morl_preference_driving)

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: actor-critic / PD-MORL TD3（基于 Twin Delayed DDPG 的多目标扩展）
- **reward_design**: 手工设计 / multi-objective
**reward_components**: ^(Section III-C Reward Design + Table II (arXiv 论文原文))

> 五维奖励向量 r_t = (r_core, r_agg, r_comfort, r_speed, r_eff)。r_core（静态核心奖励）：碰撞惩罚（基础 5，加速度缩放 0.1，制动奖励 2.75）+ 边界惩罚（越界 1.2，车道入侵 1）+ 车道保持偏差惩罚（0.15）+ 导航奖励（路点 0.25，路口 0.1，终点 20）+ 性能奖励（超速 0.3，怠速 3.5，振荡 0.2）。r_agg（激进性）：鼓励高加速度和偏航率。r_comfort（舒适性）：惩罚方向盘变化、油门变化、速度变化、加速度变化和 jerk。r_speed（速度）：惩罚与目标速度偏差。r_eff（效率）：最小化油门和加速度同时保持适度速度。
**reward_conflict_handling**:

> Pareto + 偏好向量加权：训练时随机采样凸归一化的偏好向量 lambda 与 Q 值逐元素相乘（lambda 点乘 Q），通过偏好插值器和角度损失实现 Q 值方向与偏好对齐；运行时用户指定固定偏好向量即可选择权衡点
- **exploration_strategy**: TD3 标准探索（动作噪声）+ 偏好感知 HER（Hindsight Experience Replay）：使用替代偏好向量重采样经验以增强偏好空间泛化

### 驾驶特化

**action_space**: ^(Section III-B Action Space (arXiv 论文原文))

> 连续二维：转向 theta 属于 [-1,1]（每步 +/-11 度）+ 油门/制动 u 属于 [-1,1]（u > -0.5 映射油门 [0,1]，u < -0.5 映射制动 [0,1]），控制频率 10 Hz
**observation_space**: ^(Section III-B State Representation (arXiv 论文原文))

> 向量化状态 s 属于 R^154：视觉特征 f 属于 R^128（截断 ResNet-18 从 224x224 语义分割图提取）+ 车辆里程计 o（速度、加速度、油门/制动/转向位置）+ 动作历史 a_hist（前 3 步控制输入）+ 导航路点 wp（极坐标：欧氏距离 + 角偏移）+ 限速 v_limit
- **expert_data_source**: none（纯在线 RL 训练，无专家数据）
- **simulator_or_real_world**: CARLA

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 42+/-17%（ResNet+SEG 最佳配置，Table I） ^(Table I (arXiv 论文原文))
- **route_completion**: 57+/-16%（ResNet+SEG 最佳配置，Table I） ^(Table I (arXiv 论文原文))
- **collision_rate**: 车辆碰撞率 0.40+/-0.43 (x10^2)，环境碰撞率 0.38+/-0.38 (x10^2)（Table I） ^(Table I (arXiv 论文原文))

### 数据组织与训练效率

- **data_source_type**: simulator（CARLA 在线交互数据）
- **data_scale**: 1,000,000 梯度步训练，每 episode 最长 1400 步（约 140 秒），7 个评测路线 x 10 种子 x 540 偏好向量
- **reward_design_method**: hand-crafted（5 维手工设计的多目标奖励函数）
- **world_model_type**: none
- **sim_platform**: CARLA 0.9.15
- **curriculum_strategy**: none
- **open_source_status**: code

### 参考来源

- https://arxiv.org/abs/2505.05223
- https://arxiv.org/html/2505.05223
- https://arxiv.org/html/2505.05223v1
- https://ieeexplore.ieee.org/document/11163190/
- https://github.com/HumanoidsBonn/morl_preference_driving

*不确定字段*: doi, intervention_rate, long_horizon_planning, training_efficiency_metric, curriculum_design

---

## CurricuVLM: Towards Safe Autonomous Driving via Personalized Safety-Critical Curriculum Learning with Vision-Language Models

### 论文基本信息

**title**:

> CurricuVLM: Towards Safe Autonomous Driving via Personalized Safety-Critical Curriculum Learning with Vision-Language Models
**authors**:
- Zihao Sheng
- Zilin Huang
- Yansong Qu
- Yue Leng
- Sruthi Bhavanam
- Sikai Chen
- **year**: 2025
- **venue**: arXiv 2025（后发表于 Transportation Research Part C: Emerging Technologies, 2026） ^(arXiv 预印本（2025.02）；ScienceDirect 页面确认后发表于 Transportation Research Part C)
- **venue_tier**: tier_4
- **arxiv_id**: 2502.15119
- **url**: https://arxiv.org/abs/2502.15119
- **code_repo**: https://github.com/zihaosheng/CurricuVLM
- **project_page**: https://zihaosheng.github.io/CurricuVLM/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶安全决策（urban driving, safety-critical scenarios）
**key_contribution**:

> 首次利用视觉语言模型（VLM）实现闭环自动驾驶训练中的动态课程生成。通过 GPT-4o 分析 agent 的不安全驾驶行为模式，自动生成个性化安全关键训练场景，并设计动态课程调度策略逐步增加训练难度，显著提升了 agent 在安全关键场景中的表现。
- **research_question**: 如何利用视觉语言模型自动分析自动驾驶 agent 的行为弱点，并据此动态生成个性化的安全关键训练课程，以在闭环训练中持续提升驾驶安全性？

### 方法概述

- **learning_paradigm**: RL
- **modality**: lidar / 导航信息 / 视频帧（VLM 分析用）
**method_summary**: ^(论文 Section III 方法章节四个模块描述，arXiv 论文原文)

> CurricuVLM 是一个闭环课程学习框架，包含四个核心模块：(1) 视觉观测理解模块——当 AV 遭遇安全关键事件时，利用 GPT-4o 处理视频帧生成叙事描述，识别违规类型、车辆位置和因果因素；(2) 行为模式分析模块——采用批量策略累积 N 个安全关键事件后，由 GPT-4o 进行模式分析和推理，生成包含情境评估、推理和关键区域识别的结构化建议；(3) 个性化场景生成模块——将 VLM 洞察转化为可执行场景，通过优化背景车辆轨迹（基于 DenseTNT 先验模型），分解联合概率分布为 BV 轨迹先验、AV 条件响应和关键区域对齐评分三个组件；(4) 动态课程调度模块——使用概率调度公式 pt = min(kappa*(t/T)*pmax, pmax) 逐步增加安全关键场景暴露比例。底层 RL 算法采用 TD3。

### 评估与结果

- **dataset**: Waymo Open Motion Dataset（WOMD），500 个代表性场景（400 训练 + 100 测试），包含真实世界驾驶轨迹和高精地图信息
**metrics**: ^(Table 1（常规场景）和 Table 2（安全关键场景），arXiv 论文原文)

> Episode Reward、Road Completion、Crash Rate、Failure-to-Success Rate、Success-to-Success Rate。常规场景测试（Table 1）：CurricuVLM Episode Reward 52.3 +/- 2.28，Road Completion 76.2 +/- 2.28%，Crash Rate 16.0 +/- 0.80%，Failure-to-Success Rate 51.3 +/- 6.26%，Success-to-Success Rate 75.0 +/- 2.91%。安全关键场景测试（Table 2）：Episode Reward 48.2 +/- 3.45，Road Completion 71.8 +/- 4.12%，Crash Rate 20.5 +/- 1.23%（TD3 基线为 39.7%，碰撞率降低约 48%）。
**baselines**:
- SAC
- PPO
- TD3
- SAC-PID（Safe RL）
- TD3-Lag（Safe RL）
- TD3-PID（Safe RL）
- BC（行为克隆）
- GAIL
- AIRL
- SQIL
- CAT（闭环课程学习）
- CLIC（闭环课程学习）

### 可复现性

- **code_available**: yes ^(GitHub 仓库 https://github.com/zihaosheng/CurricuVLM 确认代码已开源)
**limitations**:

> 论文未明确列出局限性章节。隐含局限包括：依赖 GPT-4o API 调用增加计算成本；场景生成依赖 DenseTNT 轨迹先验模型的质量；仅在 MetaDrive/WOMD 上验证，未在其他仿真平台或真实世界测试；VLM 分析的批量策略需要累积足够多的安全关键事件才能产生有效建议。

### 溯源

**_sources**:
- https://arxiv.org/abs/2502.15119
- https://arxiv.org/html/2502.15119v1
- https://zihaosheng.github.io/CurricuVLM/
- https://github.com/zihaosheng/CurricuVLM
- https://www.sciencedirect.com/science/article/abs/pii/S0968090X26000379
**_evidence**:
- **metrics**: Table 1（常规场景）和 Table 2（安全关键场景），arXiv 论文原文
- **reward_components**: Equation 13, arXiv 论文原文
- **action_space**: 论文方法章节，arXiv 论文原文
- **observation_space**: 论文方法章节，arXiv 论文原文
- **curriculum_design**: Section: Dynamic Curriculum Scheduling，arXiv 论文原文
- **method_summary**: 论文 Section III 方法章节四个模块描述，arXiv 论文原文
- **code_available**: GitHub 仓库 https://github.com/zihaosheng/CurricuVLM 确认代码已开源
- **venue**: arXiv 预印本（2025.02）；ScienceDirect 页面确认后发表于 Transportation Research Part C

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: TD3（Twin Delayed DDPG）
- **reward_design**: 手工设计（multi-objective）
**reward_components**: ^(Equation 13, arXiv 论文原文)

> 三个组成部分（Equation 13）：(1) Rdrive——鼓励前进运动和车道居中，公式为 alpha * dlon * clip(1 - 2|dlat|/dmax, 0, 1)；(2) Rcollision——碰撞惩罚 -1；(3) Rdone——成功到达目的地奖励 +10，驶出可行驶区域惩罚 -10。
- **reward_conflict_handling**: 加权求和（weighted sum）
**curriculum_design**: ^(Section: Dynamic Curriculum Scheduling，arXiv 论文原文)

> 基于 VLM 的动态课程生成。GPT-4o 持续分析 agent 行为弱点，生成针对性安全关键场景。课程调度采用概率公式 pt = min(kappa*(t/T)*pmax, pmax)，训练初期以常规场景为主（pt 较低），中期逐步增加安全关键场景暴露比例，后期在 pmax 处饱和。通过 VLM 持续分析新出现的弱点来适应 agent 不断演化的能力水平。
- **exploration_strategy**: TD3 默认探索机制（高斯噪声）

### 驾驶特化

- **action_space**: 连续 2D 空间 [-1,1]^2：转向 asteer 属于 [-1,1]，油门/刹车 aacc 属于 [-1,1] ^(论文方法章节，arXiv 论文原文)
- **observation_space**: 三部分组成：(1) 自车状态——速度、转向角、油门/刹车、偏航率；(2) 导航信息——到下两个路点的相对距离和航向；(3) LiDAR 点云用于环境感知 ^(论文方法章节，arXiv 论文原文)
- **expert_data_source**: none（框架本身不使用专家数据；对比实验中 IL 基线使用专家数据）
- **simulator_or_real_world**: MetaDrive（轻量级开源自动驾驶仿真平台）+ Waymo Open Motion Dataset 真实场景数据

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: Episode Reward 作为综合评分：常规场景 52.3（Table 1），安全关键场景 48.2（Table 2）
- **route_completion**: Road Completion：常规场景 76.2%，安全关键场景 71.8%（Table 1, 2）
- **collision_rate**: Crash Rate：常规场景 16.0%，安全关键场景 20.5%（Table 1, 2），相比 TD3 基线安全关键场景碰撞率降低约 48%

### 数据组织与训练效率

**data_source_type**:

> real-world logs（Waymo Open Motion Dataset 真实驾驶轨迹用于构建仿真场景）/ simulator（MetaDrive 在线交互训练）/ synthetic generation（VLM 生成安全关键场景）
- **data_scale**: 500 个 WOMD 真实驾驶场景（400 训练 + 100 测试），每个场景包含多车辆轨迹和高精地图
- **training_efficiency_metric**: 安全关键场景 Crash Rate 从 TD3 基线 39.7% 降至 20.5%（降低约 48%）；常规场景 Success-to-Success Rate 从 67.1% 提升至 75.0%
- **reward_design_method**: hand-crafted（三组件加权求和 reward）
- **world_model_type**: none
- **sim_platform**: MetaDrive
- **curriculum_strategy**: VLM-driven（GPT-4o 分析 agent 行为弱点，动态生成个性化安全关键训练场景）
- **open_source_status**: code

### 参考来源

- https://arxiv.org/abs/2502.15119
- https://arxiv.org/html/2502.15119v1
- https://zihaosheng.github.io/CurricuVLM/
- https://github.com/zihaosheng/CurricuVLM
- https://www.sciencedirect.com/science/article/abs/pii/S0968090X26000379

*不确定字段*: doi, intervention_rate, long_horizon_planning

---

## Diffusion-Based Planning for Autonomous Driving with Flexible Guidance

### 论文基本信息

- **title**: Diffusion-Based Planning for Autonomous Driving with Flexible Guidance
**authors**:
- Yinan Zheng
- Ruiming Liang
- Kexin Zheng
- Jinliang Zheng
- Liyuan Mao
- Jianxiong Li
- Weihao Gu
- Rui Ai
- Shengbo Eben Li
- Xianyuan Zhan
- Jingjing Liu
- **year**: 2025
- **venue**: ICLR 2025 Oral (top-2%) ^(ICLR 2025 Oral 确认来自 OpenReview (https://openreview.net/forum?id=wM2sfVgMDH) + GitHub README + 官方项目页)
- **venue_tier**: tier_1
- **arxiv_id**: 2501.15564
- **url**: https://arxiv.org/abs/2501.15564
- **code_repo**: https://github.com/ZhengYinan-AIR/Diffusion-Planner ^(GitHub 仓库可访问且包含完整代码 (https://github.com/ZhengYinan-AIR/Diffusion-Planner))
- **project_page**: https://zhengyinan-air.github.io/Diffusion-Planner/

### 研究定位

- **problem_type**: 方法论文
- **task**: 自动驾驶闭环运动规划（closed-loop motion planning），联合预测与规划
**key_contribution**:

> 提出基于 Transformer 的扩散规划器（Diffusion Planner），通过学习轨迹得分函数的梯度来建模多模态驾驶行为分布，联合建模自车规划与周围车辆预测，并引入灵活的无需额外训练的 classifier guidance 机制实现安全自适应规划行为（碰撞避免、舒适性、目标速度、可行驶区域），在 nuPlan 基准上作为纯学习方法达到 SOTA，加上后处理后超越所有混合与规则方法。
- **research_question**: 如何充分利用扩散模型建模多模态轨迹分布的能力，实现无需规则后处理的高质量闭环自动驾驶规划，并通过灵活的引导机制在推理时调节规划行为？

### 方法概述

- **learning_paradigm**: supervised / self-supervised（扩散模型监督学习轨迹分布）+ classifier guidance（推理时引导）
- **modality**: vectorized（向量化地图 + 车辆状态）
**method_summary**: ^(Section 3 Method (arXiv 论文原文))

> Diffusion Planner 基于 DiT（Diffusion Transformer）架构，将自车规划和邻近车辆预测统一为联合轨迹生成任务。训练阶段，模型通过得分匹配目标学习轨迹得分函数梯度，以 x0-prediction 方式最小化重建误差；输入为邻近车辆历史轨迹（MLP-Mixer 编码）、车道信息（MLP-Mixer 编码）和噪声化未来轨迹，通过多头交叉注意力融合场景上下文与轨迹嵌入。推理阶段，使用 DPM-Solver++ 求解器在约 0.04 秒内（约 20Hz）生成 8 秒未来轨迹（80 时步 x 10Hz）。通过 classifier guidance 机制，以可微能量函数的梯度修改扩散得分，无需额外训练即可在推理时调节安全性、舒适性、目标速度和可行驶区域等规划行为。数据预处理采用 z-score 归一化和状态扰动增强。

### 评估与结果

**dataset**:

> nuPlan 大规模真实世界自动驾驶规划数据集（Val14 / Test14 / Test14-hard 三个分割）+ 自采 200 小时配送车驾驶数据集（Haomo.AI 配送车辆，自行车道、密集人车交互场景）
**metrics**: ^(Table 1 (nuPlan 闭环结果) + Table 2 (配送车数据集结果) + Table 3 (消融实验) + Table 4 (扩散方法对比)，均来自 arXiv 论文原文)

> nuPlan 综合得分（0-100）。纯学习方法结果（Table 1）：Val14 NR 89.87 / Val14 R 82.80 / Test14-hard NR 75.99 / Test14-hard R 69.22 / Test14 NR 89.19 / Test14 R 82.93。加后处理结果：Val14 NR 94.26 / Val14 R 92.90 / Test14-hard NR 78.87 / Test14-hard R 82.00 / Test14 NR 94.80 / Test14 R 91.75。配送车数据集结果（Table 2）：综合得分 92.08 / Collisions 96.00 / TTC 91.00 / Drivable 100.0 / Comfort 94.00 / Progress 100.0。消融实验（Table 3）：去掉 z-score 归一化得分降至 85.02，去掉插值降至 83.78，去掉数据增强降至 76.53。推理速度 0.04 秒/步（Table 4）。
**baselines**: ^(Table 1 + Table 2 + Table 4 (arXiv 论文原文))
- Log-replay (Expert)
- IDM (Rule-based)
- PDM-Closed
- PDM-Hybrid
- PDM-Open
- GameFormer
- GameFormer w/o refine.
- PLUTO
- PLUTO w/o refine.
- UrbanDriver
- PlanTF
- Diffusion-ES
- STR-16M
- STR2-CPKS-800M

### 可复现性

- **code_available**: yes
- **limitations**: classifier guidance 的能量函数需要可微形式，限制了某些不可微轨迹评估协议的适用性；配送车数据集尚未公开（计划开源）；论文未讨论在极端罕见场景下的泛化能力。

### 溯源

**_sources**:
- https://arxiv.org/abs/2501.15564
- https://arxiv.org/html/2501.15564v1
- https://openreview.net/forum?id=wM2sfVgMDH
- https://proceedings.iclr.cc/paper_files/paper/2025/file/5c0cd43063f087eb32e572d040a19cd2-Paper-Conference.pdf
- https://github.com/ZhengYinan-AIR/Diffusion-Planner
- https://zhengyinan-air.github.io/Diffusion-Planner/
- https://huggingface.co/ZhengYinan2001/Diffusion-Planner
**_evidence**:
- **metrics**: Table 1 (nuPlan 闭环结果) + Table 2 (配送车数据集结果) + Table 3 (消融实验) + Table 4 (扩散方法对比)，均来自 arXiv 论文原文
- **driving_score**: Table 1 (arXiv 论文原文)
- **collision_rate**: Table 2 (arXiv 论文原文，配送车数据集)
- **method_summary**: Section 3 Method (arXiv 论文原文)
- **observation_space**: Section 3.1 Scene Context Encoding (arXiv 论文原文)
- **action_space**: Section 3 输出定义 Equation 4 (arXiv 论文原文)
- **reward_components**: Section 3.3 Classifier Guidance (arXiv 论文原文)
- **training_efficiency_metric**: Table 4 + Section 4.1 Implementation Details (arXiv 论文原文)
- **venue**: ICLR 2025 Oral 确认来自 OpenReview (https://openreview.net/forum?id=wM2sfVgMDH) + GitHub README + 官方项目页
- **code_repo**: GitHub 仓库可访问且包含完整代码 (https://github.com/ZhengYinan-AIR/Diffusion-Planner)
- **baselines**: Table 1 + Table 2 + Table 4 (arXiv 论文原文)

### RL 方法特化

- **rl_paradigm**: 不适用（非 RL 方法，但 classifier guidance 可类比 reward-guided 推理）
- **policy_type**: diffusion policy（基于 DiT 的扩散规划器）
- **reward_design**: 不适用（训练阶段为监督学习；推理阶段通过可微能量函数引导，类似 reward shaping）
**reward_components**: ^(Section 3.3 Classifier Guidance (arXiv 论文原文))

> classifier guidance 能量函数包含四个可组合分量：(1) 目标速度（惩罚偏离期望速度 10-14 m/s）；(2) 舒适性（惩罚超过预定义加速度/jerk 阈值的状态）；(3) 碰撞避免（基于边界框有符号距离的平滑惩罚）；(4) 可行驶区域（惩罚偏离车道的距离）
- **reward_conflict_handling**: 加权组合：多个可微能量函数的梯度在推理时并行计算并线性叠加，权重灵活可调，无需额外训练
- **exploration_strategy**: 不适用（监督学习 + 扩散采样，训练时采用状态扰动增强数据多样性）

### 驾驶特化

- **action_space**: trajectory（8 秒未来轨迹，80 个时步 x 10Hz，每个时步包含 x, y 坐标和航向角的 sin/cos） ^(Section 3 输出定义 Equation 4 (arXiv 论文原文))
**observation_space**: ^(Section 3.1 Scene Context Encoding (arXiv 论文原文))

> vectorized：邻近车辆 2 秒历史轨迹（坐标、航向、尺寸、类别）+ 车道数据（坐标、交通灯状态、限速）+ 静态障碍物信息，自车中心坐标系；输入通过 MLP-Mixer 网络编码后与噪声化轨迹通过多头交叉注意力融合
- **expert_data_source**: human driving（nuPlan 真实人类驾驶日志）+ human driving（Haomo.AI 200 小时配送车驾驶数据）
- **simulator_or_real_world**: nuPlan（真实世界数据 + 闭环仿真评估）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: nuPlan Test14 NR: 89.19（纯学习方法 SOTA）/ 94.80（加后处理，超越所有方法含规则方法）；Test14-hard NR: 75.99 / 78.87（Table 1） ^(Table 1 (arXiv 论文原文))
- **route_completion**: 配送车数据集 Progress: 100.0（Table 2）
- **collision_rate**: 配送车数据集 Collision Score: 96.00（Table 2，越高越好，100 为无碰撞） ^(Table 2 (arXiv 论文原文，配送车数据集))
- **long_horizon_planning**: yes（8 秒规划视野，80 个时步）

### 数据组织与训练效率

- **data_source_type**: real-world logs（nuPlan 真实驾驶日志 + 200 小时 Haomo.AI 配送车数据）
- **training_efficiency_metric**: 推理速度 0.04 秒/规划步（约 20Hz 实时），8 卡 A100 训练 500 epoch ^(Table 4 + Section 4.1 Implementation Details (arXiv 论文原文))
- **reward_design_method**: 不适用（训练为监督学习；推理时使用手工设计的可微能量函数作为 classifier guidance）
- **world_model_type**: none（扩散模型直接生成轨迹，非像素级或潜在空间世界模型）
- **sim_platform**: nuPlan
- **curriculum_strategy**: none
- **open_source_status**: code / model

### 参考来源

- https://arxiv.org/abs/2501.15564
- https://arxiv.org/html/2501.15564v1
- https://openreview.net/forum?id=wM2sfVgMDH
- https://proceedings.iclr.cc/paper_files/paper/2025/file/5c0cd43063f087eb32e572d040a19cd2-Paper-Conference.pdf
- https://github.com/ZhengYinan-AIR/Diffusion-Planner
- https://zhengyinan-air.github.io/Diffusion-Planner/
- https://huggingface.co/ZhengYinan2001/Diffusion-Planner

*不确定字段*: doi, intervention_rate, curriculum_design, data_scale

---

## DiffusionDrive: Truncated Diffusion Model for End-to-End Autonomous Driving

### 论文基本信息

- **title**: DiffusionDrive: Truncated Diffusion Model for End-to-End Autonomous Driving
**authors**:
- Bencheng Liao
- Shaoyu Chen
- Haoran Yin
- Bo Jiang
- Cheng Wang
- Sixu Yan
- Xinbang Zhang
- Xiangyu Li
- Ying Zhang
- Qian Zhang
- Xinggang Wang
- **year**: 2025
- **venue**: CVPR 2025 Highlight
- **venue_tier**: tier_1
- **arxiv_id**: 2411.15139
- **url**: https://arxiv.org/abs/2411.15139
- **code_repo**: https://github.com/hustvl/DiffusionDrive

### 研究定位

- **problem_type**: 方法论文
- **task**: 端到端自动驾驶（end-to-end autonomous driving）
**key_contribution**:

> 提出截断扩散模型（Truncated Diffusion Policy），通过引入先验多模态锚点轨迹并截断扩散调度（从 1000 步截断至 50 步训练、仅需 2 步推理），实现 10 倍去噪步数缩减，在 NAVSIM 上以 88.1 PDMS 达到 SOTA，同时保持 45 FPS 实时推理速度。此外设计级联扩散解码器增强与场景上下文的交互。
- **research_question**: 如何在保持扩散模型多模态表达能力的同时实现实时端到端自动驾驶推理？

### 方法概述

- **learning_paradigm**: IL（模仿学习，从人类驾驶演示直接学习）
- **modality**: multi-modal（多摄像头图像 + LiDAR BEV 栅格化 + 高精地图）
**method_summary**:

> DiffusionDrive 将扩散模型应用于端到端自动驾驶规划。核心创新是截断扩散策略：通过 K-Means 聚类从训练集生成 N_anchor=20 条锚点轨迹，前向扩散仅在锚点高斯分布上添加有限噪声（截断至 50/1000 步），推理时仅需 2 步去噪即可生成高质量多模态轨迹。级联扩散解码器包含可变形空间交叉注意力（与 BEV/PV 特征交互）、agent/map 交叉注意力、时间步调制等模块，通过 2 级级联逐步精化轨迹。训练使用 L1 重建损失 + BCE 分类损失，在 NAVSIM navtrain 分割上训练 100 epochs。

### 评估与结果

- **dataset**: NAVSIM（基于 OpenScene/nuPlan，navtrain 训练 / navtest 评测）；nuScenes（开环评测）；CARLA Longest6（泛化测试）
**metrics**:
- **NAVSIM navtest（闭环指标）**:
  - PDMS: 88.1（Table 1）
  - NC (No-Collision): 98.2（Table 1）
  - DAC (Drivable Area Compliance): 96.2（Table 1）
  - TTC: 94.7（Table 1）
  - Comfort: 100（Table 1）
  - EP (Ego Progress): 82.2（Table 1）
  - Mode Diversity: 74%（Table 2）
  - FPS: 45（NVIDIA 4090, Table 2）
  - 参数量: 60M（Table 2）
- **nuScenes（开环指标, ResNet-50）**:
  - L2 Error (avg): 0.57m（Table 7）
  - L2 Error (1s/2s/3s): 0.27m / 0.54m / 0.90m（Table 7）
  - Collision Rate (avg): 0.08%（Table 7）
  - FPS: 8.2（Table 7）
- **CARLA Longest6（泛化测试）**:
  - Driving Score: 64.27±2.43（Table 9）
  - Route Completion: 94.16±1.46（Table 9）
  - Infraction Score: 0.69±0.02（Table 9）
**baselines**:
- UniAD
- PARA-Drive
- LTF
- Transfuser
- DRAMA
- VADv2-V8192
- Hydra-MDP-V8192
- Hydra-MDP-V8192-W-EP（NAVSIM 挑战赛冠军）
- TransfuserDP（vanilla diffusion policy）
- TransfuserTD（truncated diffusion baseline）
- ST-P3
- OccNet
- VAD
- SparseDrive

### 可复现性

- **code_available**: yes
**limitations**: ^(DiffusionDriveV2 论文 (arxiv.org/html/2512.07745) 对 V1 的分析 + 社区评估)

> 去噪过程与前向扩散过程存在理论不一致性，可能导致不可预测行为；IL 训练缺乏对负样本模态（碰撞轨迹）的监督，生成的多模态轨迹中包含碰撞轨迹；固定锚点集无法在线适应；nuScenes 开环评测场景相对简单，主要实验限于 NAVSIM 非反应式模拟环境

### 溯源

**_sources**:
- https://arxiv.org/abs/2411.15139
- https://arxiv.org/html/2411.15139v3
- https://github.com/hustvl/DiffusionDrive
- https://openaccess.thecvf.com/content/CVPR2025/html/Liao_DiffusionDrive_Truncated_Diffusion_Model_for_End-to-End_Autonomous_Driving_CVPR_2025_paper.html
**_evidence**:
- **metrics.NAVSIM**: Table 1 + Table 2, arxiv.org/html/2411.15139v3
- **metrics.nuScenes**: Table 7, arxiv.org/html/2411.15139v3
- **metrics.CARLA**: Table 9, arxiv.org/html/2411.15139v3
- **training_efficiency_metric**: Table 2 + Section 4.2, arxiv.org/html/2411.15139v3
- **driving_score**: Table 1 (NAVSIM) + Table 9 (CARLA), arxiv.org/html/2411.15139v3
- **collision_rate**: Table 7 (nuScenes) + Table 1 (NAVSIM NC), arxiv.org/html/2411.15139v3
- **limitations**: DiffusionDriveV2 论文 (arxiv.org/html/2512.07745) 对 V1 的分析 + 社区评估

### RL 方法特化

- **rl_paradigm**: 无（纯 IL 方法，不涉及 RL）
- **policy_type**: diffusion policy（截断扩散策略）
- **reward_design**: 无（纯模仿学习，无 reward 设计）

### 驾驶特化

- **action_space**: trajectory（多模态轨迹：τ = {(x_t, y_t)}_{t=1}^{T_f}，T_f=8 个路点覆盖 4 秒未来，推理时采样 N_infer=20 条候选轨迹并选择最高置信度者）
**observation_space**:

> multi-modal（3 张前向摄像头裁剪拼接为 1024×256 输入 + 5 路 LiDAR 融合后的 BEV 栅格图，感知范围前后左右各 32m；辅助感知含 3D 目标检测和 2D BEV 语义分割）
- **expert_data_source**: human driving（NAVSIM 中的人类驾驶演示数据，基于 nuPlan 大规模标注驾驶数据集）
- **simulator_or_real_world**: NAVSIM（非反应式模拟）+ nuScenes（开环）+ CARLA（泛化测试）

### 驾驶评测指标

- **closed_loop_eval**: yes（NAVSIM 闭环指标含 NC/DAC/TTC/Comfort/EP；CARLA Longest6 闭环泛化测试）
- **driving_score**: NAVSIM PDMS 88.1；CARLA Longest6 DS 64.27±2.43 ^(Table 1 (NAVSIM) + Table 9 (CARLA), arxiv.org/html/2411.15139v3)
- **route_completion**: CARLA Longest6: 94.16±1.46（Table 9）
- **collision_rate**: nuScenes 开环: 0.08%（avg, Table 7）；NAVSIM NC: 98.2（Table 1） ^(Table 7 (nuScenes) + Table 1 (NAVSIM NC), arxiv.org/html/2411.15139v3)
- **long_horizon_planning**: yes（4 秒规划视野，8 个路点）

### 数据组织与训练效率

- **data_source_type**: real-world logs（NAVSIM 基于 nuPlan 真实驾驶数据；nuScenes 真实传感器数据）
- **data_scale**: NAVSIM navtrain 分割（基于 nuPlan，最大公开标注驾驶数据集）；nuScenes 28,130 训练样本 / 6,019 验证样本
**training_efficiency_metric**: ^(Table 2 + Section 4.2, arxiv.org/html/2411.15139v3)

> 推理去噪步数 10 倍缩减（20→2 步）；相比 TransfuserDP 实现 6 倍 FPS 提升（7→45 FPS）；相比 vanilla diffusion policy 运行时间缩减 650 倍；仅需 60M 参数（比 TransfuserDP 的 101M 少 39%）
- **reward_design_method**: 无（纯 IL 方法）
- **world_model_type**: none
- **sim_platform**: NAVSIM（非反应式模拟评测）+ CARLA Longest6（泛化闭环评测）
- **curriculum_strategy**: none
- **open_source_status**: code + model（训练/评测脚本 + nuScenes 预训练权重已开源）

### 参考来源

- https://arxiv.org/abs/2411.15139
- https://arxiv.org/html/2411.15139v3
- https://github.com/hustvl/DiffusionDrive
- https://openaccess.thecvf.com/content/CVPR2025/html/Liao_DiffusionDrive_Truncated_Diffusion_Model_for_End-to-End_Autonomous_Driving_CVPR_2025_paper.html

*不确定字段*: intervention_rate, doi, project_page

---

## DiffusionDriveV2: Reinforcement Learning-Constrained Truncated Diffusion Modeling in End-to-End Autonomous Driving

### 论文基本信息

**title**:

> DiffusionDriveV2: Reinforcement Learning-Constrained Truncated Diffusion Modeling in End-to-End Autonomous Driving
**authors**:
- Jialv Zou
- Shaoyu Chen
- Bencheng Liao
- Zhiyu Zheng
- Yuehao Song
- Lefei Zhang
- Qian Zhang
- Wenyu Liu
- Xinggang Wang
- **year**: 2025
- **venue**: arXiv 2025
- **venue_tier**: tier_4
- **arxiv_id**: 2512.07745
- **url**: https://arxiv.org/abs/2512.07745
- **code_repo**: https://github.com/hustvl/DiffusionDriveV2

### 研究定位

- **problem_type**: 方法论文
- **task**: 端到端自动驾驶规划（end-to-end autonomous driving）
**key_contribution**:

> 提出双层 GRPO（Intra-Anchor GRPO + Inter-Anchor Truncated GRPO）对 diffusion 驾驶策略进行 RL 约束微调，结合 scale-adaptive 乘性探索噪声，解决 diffusion 模型在模仿学习中的多样性-质量困境，在 NAVSIM v1 上达到 91.2 PDMS、NAVSIM v2 上达到 85.5 EPDMS 的 SOTA。
- **research_question**: 如何在保持 diffusion 模型多模态轨迹生成能力的同时，通过 RL 约束消除低质量模式、探索更优轨迹，从而解决 imitation learning 导致的多样性-质量困境？

### 方法概述

- **learning_paradigm**: hybrid（IL 预训练 + RL 微调）
- **modality**: multi-modal（camera 图像 + LiDAR BEV 栅格化表示）
**method_summary**:

> DiffusionDriveV2 基于 DiffusionDrive（CVPR 2025 Highlight）的截断扩散模型框架，引入 RL 约束解决 IL 训练中的多样性-质量困境。核心创新包含三点：(1) scale-adaptive 乘性探索噪声，替代传统加性高斯噪声，使探索轨迹在不同尺度下保持平滑性和结构完整性；(2) Intra-Anchor GRPO，在单个 anchor 生成的 G 条轨迹内进行组相对优势估计，避免跨意图（如直行 vs 转弯）的不当比较导致模式坍缩；(3) Inter-Anchor Truncated GRPO，跨 anchor 进行全局优势评估，将负优势截断为 0、碰撞设为 -1，形成非对称奖励机制。训练分两阶段：Stage 1 用 RL 约束微调 diffusion 策略 10 epochs，Stage 2 训练模式选择器 20 epochs。使用 20 个 K-Means 聚类的轨迹 anchor 和仅 2 步去噪推理。

### 评估与结果

- **dataset**: NAVSIM v1 和 NAVSIM v2（基于 OpenScene 构建，OpenScene 是 nuPlan 数据集的紧凑版本）
**metrics**:
- **NAVSIM_v1**:
  - DiffusionDriveV2_ResNet34: {'PDMS': 91.2, 'NC': 98.3, 'DAC': 97.9, 'TTC': 94.8, 'Comfort': 99.9, 'EP': 87.5}
  - DiffusionDrive_ResNet34: {'PDMS': 88.1}
  - DIVER: {'PDMS': 88.3}
  - DriveSuprim_ResNet34: {'PDMS': 89.9}
  - 来源: Table 1
- **NAVSIM_v2**:
  - DiffusionDriveV2_ResNet34: {'EPDMS': 85.5, 'NC': 97.7, 'DAC': 96.6, 'DDC': 99.2, 'TL': 99.8, 'EP': 88.9, 'TTC': 97.2, 'LK': 96.0, 'HC': 97.8, 'EC': 91.0}
  - DriveSuprim: {'EPDMS': 83.1}
  - ARTEMIS: {'EPDMS': 83.1}
  - 来源: Table 2
- **多样性-质量权衡**:
  - DiffusionDriveV2: {'Diversity': 30.3, 'PDMS@1': 94.9, 'PDMS@5': 91.1, 'PDMS@10': 84.4}
  - DiffusionDrive: {'Diversity': 42.3, 'PDMS@1': 93.5, 'PDMS@5': 84.3, 'PDMS@10': 75.3}
  - 来源: Table 3
**baselines**:
- DiffusionDrive（CVPR 2025 Highlight，88.1 PDMS）
- DIVER（RL-based，88.3 PDMS）
- DriveSuprim（ResNet-34，89.9 PDMS）
- ARTEMIS（NAVSIM v2，83.1 EPDMS）
- Transfuser
- UniAD

### 可复现性

- **code_available**: yes
**limitations**:

> 论文未显式列出局限性章节。隐含局限包括：依赖 NAVSIM 非反应式仿真评估，未在真实世界或全反应式闭环仿真器中验证；多样性指标从 42.3 降至 30.3，说明 RL 约束在提升质量的同时一定程度上牺牲了生成多样性。

### 溯源

**_sources**:
- https://arxiv.org/abs/2512.07745
- https://arxiv.org/html/2512.07745
- https://github.com/hustvl/DiffusionDriveV2
- https://www.themoonlight.io/en/review/diffusiondrivev2-reinforcement-learning-constrained-truncated-diffusion-modeling-in-end-to-end-autonomous-driving
- https://www.emergentmind.com/topics/diffusiondrivev2
**_evidence**:
- **NAVSIM_v1_metrics**: Table 1, 论文原文 (PDMS 91.2, NC 98.3, DAC 97.9, TTC 94.8, Comfort 99.9, EP 87.5)
- **NAVSIM_v2_metrics**: Table 2, 论文原文 (EPDMS 85.5)
- **diversity_quality_tradeoff**: Table 3, 论文原文 (Diversity 30.3, PDMS@1 94.9, PDMS@5 91.1, PDMS@10 84.4)
- **ablation_exploration_noise**: Table 4, 论文原文 (Multiplicative 90.1 vs Additive 89.7 PDMS)
- **ablation_intra_anchor_grpo**: Table 5, 论文原文 (+0.9 PDMS gain)
- **ablation_inter_anchor_grpo**: Table 6, 论文原文 (+0.6 PDMS gain)
- **improvement_over_DiffusionDrive**: 论文原文 (+3.1 PDMS, +5.3 EP over DiffusionDrive)
- **improvement_over_DIVER**: 论文原文 (+2.9 PDMS over DIVER)

### RL 方法特化

- **rl_paradigm**: online RL（基于 GRPO 的在线策略优化，REINFORCE 风格梯度）
- **policy_type**: diffusion policy（truncated diffusion model，基于高斯混合模型 GMM 先验的截断扩散策略）
- **reward_design**: 基于 PDMS 子指标的隐式 reward（碰撞罚分 -1，非碰撞用组相对优势截断）
- **reward_components**: 碰撞检测（collision=-1 硬罚分）、组相对优势（基于轨迹评估指标的归一化优势），inter-anchor 层级将负优势截断为 0，仅保留正向改进信号。
- **reward_conflict_handling**: 通过双层 GRPO 架构处理：Intra-Anchor 层在同一驾驶意图内比较避免意图冲突；Inter-Anchor 层用截断机制（负优势归零）避免不同意图间的不当比较。
- **curriculum_design**: 未提及
- **exploration_strategy**: scale-adaptive 乘性探索噪声：替代传统加性高斯噪声，噪声与轨迹尺度成比例缩放，保持探索轨迹的平滑性和结构完整性。最小去噪标准差设为 0.04 防止熵坍缩。

### 驾驶特化

- **action_space**: trajectory（轨迹 waypoint 序列 τ={(x_n, y_n)}，8 个 waypoint 覆盖 4 秒规划视野，20 个 K-Means 聚类 anchor 定义不同驾驶意图）
- **observation_space**: multi-modal 原始传感器（3 张裁剪的前向相机图像 1024×256 + LiDAR 点云的 BEV 栅格化表示）
- **expert_data_source**: human driving（NAVSIM / OpenScene 数据集，来自 nuPlan 真实人类驾驶日志）
- **simulator_or_real_world**: NAVSIM（基于 OpenScene/nuPlan 的非反应式闭环仿真评测）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: NAVSIM v1 PDMS 91.2 / NAVSIM v2 EPDMS 85.5（Table 1 & Table 2）
- **route_completion**: EP（Ego Progress）：NAVSIM v1 为 87.5，NAVSIM v2 为 88.9（Table 1 & Table 2）
- **collision_rate**: NC（No At-Fault Collisions）：NAVSIM v1 为 98.3，NAVSIM v2 为 97.7（Table 1 & Table 2）
- **long_horizon_planning**: no（4 秒规划视野，8 个 waypoint）

### 数据组织与训练效率

- **data_source_type**: real-world logs（NAVSIM / OpenScene，来自 nuPlan 真实驾驶日志）
- **data_scale**: 1,192 个训练场景（navtrain split），batch size 512，训练 10 epochs
- **training_efficiency_metric**: 仅需 2 步去噪推理；RL 微调阶段 10 epochs，模式选择器 20 epochs；8 块 NVIDIA L20 GPU
- **reward_design_method**: hand-crafted（基于 PDMS 子指标的碰撞罚分和截断优势机制）
- **world_model_type**: none
- **sim_platform**: NAVSIM
- **curriculum_strategy**: none
- **open_source_status**: code / model（代码和模型权重均已在 GitHub 和 Hugging Face 发布，Apache 2.0 协议）

### 参考来源

- https://arxiv.org/abs/2512.07745
- https://arxiv.org/html/2512.07745
- https://github.com/hustvl/DiffusionDriveV2
- https://www.themoonlight.io/en/review/diffusiondrivev2-reinforcement-learning-constrained-truncated-diffusion-modeling-in-end-to-end-autonomous-driving
- https://www.emergentmind.com/topics/diffusiondrivev2

*不确定字段*: intervention_rate

---

## Diverse and Adaptive Behavior Curriculum for Autonomous Driving: A Student-Teacher Framework with Multi-Agent RL

### 论文基本信息

**title**:

> Diverse and Adaptive Behavior Curriculum for Autonomous Driving: A Student-Teacher Framework with Multi-Agent RL
- **authors**: Ahmed Abouelazm, Johannes Ratz, Philip Schörner, J. Marius Zöllner
- **year**: 2025
- **venue**: ICRA 2025 (IEEE International Conference on Robotics and Automation) ^(IEEE Xplore 页面 (https://ieeexplore.ieee.org/document/11246550/) 确认为 ICRA 2025)
- **venue_tier**: tier_1
- **arxiv_id**: 2507.19146
- **url**: https://arxiv.org/abs/2507.19146

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市无信号交叉口自动驾驶（unsignalized urban intersections）
**key_contribution**:

> 提出 Student-Teacher 课程学习框架，其中 Teacher 是基于图网络的多智能体强化学习（MARL）模型，能够生成多样化且难度可控的交通行为。通过辅助输入 lambda 控制 NPC 行为难度级别，Student 通过自适应课程从简单到复杂逐步学习，实现了对多样化交通行为的鲁棒泛化。核心创新在于将课程学习焦点从场景设计转移到交通行为动态生成。
- **research_question**: 如何通过 MARL 生成多样化且难度可控的交通行为（而非仅设计场景），并结合自适应课程学习提升 RL 驾驶策略的鲁棒性和泛化能力？

### 方法概述

- **learning_paradigm**: RL（Student-Teacher 框架，双层 RL）
- **modality**: camera / lidar / multi-modal（Student 使用前视 RGB 相机 + LiDAR 点云 + 车辆状态）
**method_summary**: ^(论文 Section III-IV 方法与实验章节，arXiv 论文原文)

> 该框架采用交替马尔可夫博弈（Alternating Markov Game）进行 Student-Teacher 并行训练。Teacher 是基于图网络的独立 PPO（IPPO）多智能体模型，处理全局可观测状态（所有智能体时序姿态、向量化车道图、辅助输入 lambda），通过异构消息传递（HMP）层编码智能体-地图-智能体间的多层次关系。lambda 属于 [-1,1] 控制 NPC 行为难度：lambda=1 时 NPC 合作（容易），lambda=-1 时 NPC 对抗（困难）。Teacher reward 由内在奖励（真实驾驶行为：目标导向、避碰、车道保持、舒适性）和外在奖励（基于 Student 驾驶表现、距离 RBF 核加权）组成，通过 lambda 平衡两者。Student 是基于 PPO 的深度 RL 智能体，使用 TransFuser 架构融合前视 RGB 相机（256x256）和 LiDAR 点云（256x256 网格，两个高度 bin），具有部分可观测性。课程调度：当 Student 成功率超过阈值 Tsuccess=0.75 时增加难度，低于 Tfail=0.25 时降低难度，并以概率 Pold=0.3 回顾较低难度级别以缓解灾难性遗忘。

### 评估与结果

- **dataset**: CARLA 仿真环境自生成数据（无外部数据集）。训练使用 3 个 T 型交叉口和 4 个四向交叉口；评测使用 1 个 T 型交叉口和 2 个四向交叉口（训练中未见过）。
**metrics**: ^(Table II（交通行为生成各难度结果）和 Table III（Student 泛化性评测），arXiv 论文原文)

> 成功率（SR）、碰撞率（CR）、偏离道路率（OR）、超时率（TR）、路线进度（RP）、平均速度（v, m/s）、累积驾驶奖励（R）。Table II（交通行为生成）：lambda=1 时 SR=0.65, R=0.43+/-1.40, v_NPCs=0.84+/-0.41；lambda=-1 时 SR=0.40, R=-2.41+/-3.64, v_NPCs=2.39+/-0.38。Table III（Student 泛化性）：StudentCL 在 CARLA Traffic Manager 上 SR=0.72, CR=0.21, OR=0.07, RP=0.72+/-0.32, v=2.21+/-0.80；StudentRule 基线 SR=0.76, CR=0.03, OR=0.03, v=1.35+/-0.28。StudentCL 展现更高平均速度（assertive driving），但碰撞率略高。
- **baselines**: StudentRule（使用 CARLA 内置规则交通管理器训练的 RL 智能体）

### 可复现性

- **code_available**: no
**limitations**: ^(论文 Section V Conclusion and Future Work，arXiv 论文原文)

> 论文自述局限：(1) 仅在无信号城市交叉口场景验证，未扩展到更复杂的交通场景；(2) Teacher reward 未考虑周围 NPC 之间的协调奖励；(3) 课程仅涵盖车辆交互，未包含自行车和行人等其他交通参与者。

### 溯源

**_sources**:
- https://arxiv.org/abs/2507.19146
- https://arxiv.org/html/2507.19146
- https://ieeexplore.ieee.org/document/11246550/
- https://www.researchgate.net/profile/Ahmed-Abouelazm-2
**_evidence**:
- **metrics**: Table II（交通行为生成各难度结果）和 Table III（Student 泛化性评测），arXiv 论文原文
- **reward_components**: Equation 1-3（Teacher NPC reward 公式），arXiv 论文原文
- **observation_space**: 论文方法章节 Student/Teacher 观测描述，arXiv 论文原文
- **curriculum_design**: Table I（算法超参数）和方法章节课程调度描述，arXiv 论文原文
- **method_summary**: 论文 Section III-IV 方法与实验章节，arXiv 论文原文
- **limitations**: 论文 Section V Conclusion and Future Work，arXiv 论文原文
- **venue**: IEEE Xplore 页面 (https://ieeexplore.ieee.org/document/11246550/) 确认为 ICRA 2025

### RL 方法特化

- **rl_paradigm**: online RL（Student 和 Teacher 均为在线 RL）
- **policy_type**: PPO（Student 使用 PPO + TransFuser；Teacher 使用 Independent PPO / IPPO）
- **reward_design**: 手工设计（multi-objective）+ 自适应外在奖励
**reward_components**: ^(Equation 1-3（Teacher NPC reward 公式），arXiv 论文原文)

> Teacher NPC Reward（Eq. 1-3）：(1) 内在奖励 Rintrinsic = (1-K(d)) * max(epsilon, 1-|lambda|) * Rdriving_NPC，鼓励真实驾驶行为（目标导向进展、避碰、车道保持、舒适性）；(2) 外在奖励 Rextrinsic = K(d) * Rdriving_student * lambda_clipped，基于 Student 驾驶表现，通过距离 RBF 核 K(d)=exp(-d^2/(2*sigma^2)) 加权（sigma=5.0, epsilon=0.1）。Student Reward：标准驾驶奖励（论文未给出详细公式）。
**reward_conflict_handling**:

> 通过 lambda 参数动态平衡 Teacher 的内在奖励（真实行为）和外在奖励（影响 Student），lambda>0 时 NPC 合作，lambda<0 时 NPC 对抗；距离 RBF 核进一步调节远近 NPC 的影响权重
**curriculum_design**: ^(Table I（算法超参数）和方法章节课程调度描述，arXiv 论文原文)

> 三阶段交替马尔可夫博弈：(1) Teacher 训练阶段（N_teacher=10 轮迭代）——lambda 从离散集合 {-1, -0.75, ..., 1} 均匀采样，训练 Teacher 在各难度级别生成多样化行为；(2) 可选校准阶段（N_recalibrate=100 回合）——评估 Student 在各 lambda 级别的表现以设定初始难度；(3) Student 训练阶段（N_student=10 轮迭代）——lambda 固定，根据 Student 成功率自适应调整：SR > Tsuccess=0.75 时增加难度，SR < Tfail=0.25 时降低难度，以 Pold=0.3 概率回顾低难度级别缓解灾难性遗忘。
- **exploration_strategy**: PPO 默认策略梯度探索机制

### 驾驶特化

**observation_space**: ^(论文方法章节 Student/Teacher 观测描述，arXiv 论文原文)

> Student：部分可观测——前视 RGB 相机 256x256 + LiDAR 点云离散化为 256x256 网格（两个高度 bin）+ 车辆状态（纵向/横向速度、纵向/横向加速度）。Teacher：全局可观测——所有智能体时序姿态序列（位置、航向、2D 速度、加速度）+ 向量化车道图（节点表示车道段）+ 辅助输入 lambda。
- **expert_data_source**: none（论文明确指出模仿学习不适用于本框架，因为不存在覆盖多样化行为和难度的专家轨迹）
- **simulator_or_real_world**: CARLA

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 累积驾驶奖励 R：StudentCL 在 CARLA Traffic Manager 上 R=0.16+/-2.72（Table III）
- **route_completion**: 路线进度 RP：StudentCL 在 CARLA Traffic Manager 上 RP=0.72+/-0.32（Table III）
- **collision_rate**: 碰撞率 CR：StudentCL 在 CARLA Traffic Manager 上 CR=0.21；在 Teacher lambda=1 上 CR=0.31（Table III）

### 数据组织与训练效率

- **data_source_type**: simulator（CARLA 仿真器在线生成，无外部数据集）/ self-play（Student-Teacher 交替训练，Teacher 生成对抗/合作行为）
- **data_scale**: 训练使用 7 个交叉口场景（3 个 T 型 + 4 个四向），评测使用 3 个 hold-out 交叉口
- **reward_design_method**: hand-crafted（Teacher 和 Student 均使用手工设计 reward）+ lambda 参数自适应调节
- **world_model_type**: none
- **sim_platform**: CARLA
- **curriculum_strategy**: teacher-student（基于 MARL 的 Teacher 生成难度可控的交通行为，Student 通过成功率阈值自适应调整课程难度）
- **open_source_status**: none

### 参考来源

- https://arxiv.org/abs/2507.19146
- https://arxiv.org/html/2507.19146
- https://ieeexplore.ieee.org/document/11246550/
- https://www.researchgate.net/profile/Ahmed-Abouelazm-2

*不确定字段*: doi, action_space, intervention_rate, long_horizon_planning, training_efficiency_metric

---

## Efficient Diversity-based Experience Replay for Deep Reinforcement Learning

### 论文基本信息

- **title**: Efficient Diversity-based Experience Replay for Deep Reinforcement Learning
**authors**:
- Kaiyan Zhao
- Yiming Wang
- Yuyang Chen
- Yan Li
- Leong Hou U
- Xiaoguang Niu
- **year**: 2025
- **venue**: IJCAI 2025
- **venue_tier**: tier_3
- **arxiv_id**: 2410.20487
- **doi**: 10.24963/ijcai.2025/788
- **url**: https://www.ijcai.org/proceedings/2025/788
- **code_repo**: https://github.com/KaiyanZhaoPhoenix/EDER

### 研究定位

- **problem_type**: 方法论文
- **task**: 通用深度强化学习任务（机器人操作、Atari 游戏、3D 室内导航）
**key_contribution**: ^(论文原文 Abstract 与 Introduction)

> 提出基于行列式点过程（DPP）建模样本多样性的经验回放方法 EDER，通过 Cholesky 分解将行列式计算复杂度从 O(n^3) 降至 O(n^2)，并用拒绝采样优先回放高多样性轨迹片段，在高维状态空间和稀疏奖励环境中显著提升学习效率。
- **research_question**: 如何高效地量化经验回放中样本的多样性，并优先回放多样性高的样本以提升深度强化学习的样本效率，尤其在高维状态空间场景下？

### 方法概述

- **learning_paradigm**: RL (online RL)
- **modality**: multi-modal（状态向量 + 视觉观测，覆盖连续与离散动作空间）
**method_summary**: ^(论文原文 DPP 公式推导与算法描述（复杂度分析: O(Nbd+Nb^3) -> O(Nbd+Nb^2)）)

> EDER 将经验回放缓冲区中的 transitions 分割为固定长度的轨迹片段，使用行列式点过程（DPP）量化每个片段的多样性。具体地，对轨迹片段 τ_j 构建核矩阵 L_τj = M^T M（M 为 ℓ2 归一化状态向量），其行列式 det(L_τj) 代表状态向量张成的平行多面体体积的平方，值越大表示多样性越高。为解决高维场景下行列式计算的 O(b^3) 瓶颈，引入 Cholesky 分解将其降至 O(b^2)：det(L_τj) = ∏ l_ii^2。在数据入库阶段使用拒绝采样，对候选片段计算多样性得分 Q_j，以概率 α = d_τ'/max(Q) 接受，从而在存储层面即偏向高多样性片段。总体复杂度从 O(Nbd + Nb^3 + N log m + m) 降至 O(Nbd + Nb^2 + N log m + m)。

### 评估与结果

**dataset**:

> MuJoCo 机器人操作（FetchPickAndPlace、FetchPush、HandBlockRotate、HandPenRotate）、Atari 游戏（20 款游戏）、Habitat 3D 室内导航（Residential、Office、Commercial）
**metrics**: ^(论文原文实验部分（MuJoCo 成功率表格、Atari 20 游戏得分表格、Habitat 导航成功率表格）)

> MuJoCo: 成功率与学习速度（FetchPickAndPlace 训练时间 DDPG+EDER 103.1min vs DDPG+HER 80.7min，但成功率更高）。Atari: 在 20 款游戏中 18 款取得最优成绩（如 CrazyClimber 147,305 vs LaBER 145,672；Asterix 54,328 vs LaBER 44,823）。Habitat 导航成功率: Residential 64.0%（EDER）vs 55.0%（ReLo）；Office 74.5% vs 53.0%；Commercial 68.4% vs 59.5%。
**baselines**: ^(论文原文实验部分各环境对比表格)
- DDPG
- DQN
- PER（Prioritized Experience Replay，基于 TD-error）
- HER（Hindsight Experience Replay）
- TER（Topological Experience Replay）
- LaBER（Large Batch Experience Replay）
- ReLo（Reducible Loss）

### 可复现性

- **code_available**: yes

### 溯源

**_sources**:
- https://arxiv.org/abs/2410.20487
- https://arxiv.org/html/2410.20487v4
- https://www.ijcai.org/proceedings/2025/788
- https://github.com/KaiyanZhaoPhoenix/EDER
- https://kaiyanzhaophoenix.github.io/bio/
- https://dl.acm.org/doi/10.24963/ijcai.2025/788
**_evidence**:
- **metrics**: 论文原文实验部分（MuJoCo 成功率表格、Atari 20 游戏得分表格、Habitat 导航成功率表格）
- **training_efficiency_metric**: 论文原文消融实验表格（训练时间对比：含/不含 Cholesky、含/不含拒绝采样）
- **method_summary**: 论文原文 DPP 公式推导与算法描述（复杂度分析: O(Nbd+Nb^3) -> O(Nbd+Nb^2)）
- **baselines**: 论文原文实验部分各环境对比表格
- **key_contribution**: 论文原文 Abstract 与 Introduction

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: DDPG（actor-critic，MuJoCo/Habitat）/ DQN（Atari）
- **reward_design**: 环境原生 reward（非本文贡献重点）
- **exploration_strategy**: 通过 DPP 多样性建模实现对经验回放的多样性优先采样，间接鼓励对状态空间的广泛覆盖

### 驾驶特化

- **action_space**: 连续（MuJoCo 7-DOF 机械臂、24-DOF 灵巧手、Habitat 导航）/ 离散（Atari）
- **observation_space**: MuJoCo: 高维连续状态向量（含物体位姿）；Atari: 视觉像素帧（经预处理）；Habitat: 高维照片级真实感 3D 视觉观测
- **expert_data_source**: none（纯在线 RL，无专家数据；MuJoCo 任务中 HER 使用虚拟目标替换）
- **simulator_or_real_world**: MuJoCo / Atari / Habitat（均为仿真）

### 驾驶评测指标

- **closed_loop_eval**: yes（在线 RL 训练过程中持续评估策略表现）
- **long_horizon_planning**: 未提及

### 数据组织与训练效率

- **data_source_type**: simulator（在线交互采集，多样性优先存储与回放）
**training_efficiency_metric**: ^(论文原文消融实验表格（训练时间对比：含/不含 Cholesky、含/不含拒绝采样）)

> Atari 20 款游戏中 18/20 取得最优；Habitat 导航成功率提升显著（Office 环境 74.5% vs ReLo 53.0%，提升 40.6%）；Cholesky 分解将行列式计算从 O(b^3) 降至 O(b^2)；移除 Cholesky 后训练时间增加 25.3%（129.2 vs 103.1 min），移除拒绝采样后增加 67.9%（173.2 vs 103.1 min）
- **world_model_type**: none
- **sim_platform**: MuJoCo / Atari (ALE) / Habitat
- **curriculum_strategy**: none
- **open_source_status**: code

### 参考来源

- https://arxiv.org/abs/2410.20487
- https://arxiv.org/html/2410.20487v4
- https://www.ijcai.org/proceedings/2025/788
- https://github.com/KaiyanZhaoPhoenix/EDER
- https://kaiyanzhaophoenix.github.io/bio/
- https://dl.acm.org/doi/10.24963/ijcai.2025/788

*不确定字段*: limitations

---

## Gen-Drive: Enhancing Diffusion Generative Driving Policies with Reward Modeling and Reinforcement Learning Fine-tuning

### 论文基本信息

**title**:

> Gen-Drive: Enhancing Diffusion Generative Driving Policies with Reward Modeling and Reinforcement Learning Fine-tuning
**authors**:
- Zhiyu Huang
- Xinshuo Weng
- Maximilian Igl
- Yuxiao Chen
- Yulong Cao
- Boris Ivanovic
- Marco Pavone
- Chen Lv
- **year**: 2025
- **venue**: ICRA 2025
- **venue_tier**: tier_1
- **arxiv_id**: 2410.05582
- **url**: https://arxiv.org/abs/2410.05582
- **project_page**: https://mczhi.github.io/GenDrive/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶规划（urban driving planning）
**key_contribution**:

> 提出 generation-then-evaluation 规划范式，用 diffusion 模型生成多样化未来场景，通过 VLM 辅助收集偏好数据训练场景评估器（reward model），再用 DDPO 对 diffusion 策略进行 RL 微调，在 nuPlan 闭环测试中超越其他学习型方法。
- **research_question**: 如何将生成式 diffusion 模型应用于自动驾驶规划，并通过 reward modeling 和 RL 微调提升生成质量，从而替代传统的预测+确定性规划框架？

### 方法概述

- **learning_paradigm**: hybrid（IL 预训练 + RL 微调）
- **modality**: vectorized（向量化地图与轨迹表示，无原始传感器输入）
**method_summary**:

> Gen-Drive 将自动驾驶规划从传统 prediction-then-planning 范式转向 generation-then-evaluation 范式。核心包含三个模块：(1) query-centric Transformer 场景编码器，将物体轨迹和地图折线编码为向量表示；(2) diffusion-based 场景生成器，通过多个 attention block 迭代去噪生成多样化的未来场景（包含所有交通参与者的联合未来轨迹）；(3) Transformer encoder-decoder 场景评估器，融合未来场景与地图信息输出场景质量评分。训练分三阶段：先用 OpenScene 数据集 IL 预训练 diffusion 生成器，再用 VLM（GPT-4o）辅助的偏好数据训练 pairwise reward model，最后用 DDPO 算法对 diffusion 模型进行 RL 微调。

### 评估与结果

- **dataset**: OpenScene（nuPlan 的紧凑子集），训练集 450k 段，每段包含 2 秒历史 + 5 秒未来
**metrics**: ^(Table I (nuPlan Closed-Loop Planning Results), 论文原文)
- **nuPlan_Val14_闭环规划**:
  - Gen-Drive（微调后，多样本+学习评估器）: {'Overall_Score': 0.8753, 'Collision_Score': 0.9572, 'Progress_Score': 0.8994}
  - Gen-Drive（微调后，单样本）: {'Overall_Score': 0.8633, 'Collision_Score': 0.9414, 'Progress_Score': 0.9012}
  - Gen-Drive（多样本+学习评估器）: {'Overall_Score': 0.8512, 'Collision_Score': 0.9365, 'Progress_Score': 0.8664}
  - Gen-Drive（单样本基线）: {'Overall_Score': 0.826, 'Collision_Score': 0.916, 'Progress_Score': 0.8435}
  - 来源: Table I
- **baselines**: PDM-Closed（规则型，Score 0.9121）, GameFormer（Score 0.8376）, DTPP（Score 0.8243）, PlanTF（Score 0.8366）

### 可复现性

- **code_available**: no
- **limitations**: 当前方法仍未超越规则型 PDM-Closed 规划器的整体分数；缺乏从原始传感器输入到规划的端到端感知模块；作者表示未来研究将加入感知模块以构建完全端到端可学习的驾驶系统。

### 溯源

**_sources**:
- https://arxiv.org/abs/2410.05582
- https://arxiv.org/html/2410.05582v1
- https://mczhi.github.io/GenDrive/
- https://research.nvidia.com/labs/avg/publication/huang.weng.etal.icra2025/
- https://ieeexplore.ieee.org/document/11127286/
**_evidence**:
- **metrics**: Table I (nuPlan Closed-Loop Planning Results), 论文原文
- **ablation_object_count**: Table II, 论文原文
- **ablation_finetuning_steps**: Table III, 论文原文
- **driving_score**: Table I, 论文原文 (Gen-Drive Fine-tuned Multiple: Overall Score 0.8753)
- **collision_rate**: Table I, 论文原文 (Collision Score 0.9572)
- **data_scale**: 论文原文 Section IV-A: '450k segments'
- **reward_design**: 论文原文 Section III-C: VLM-assisted pairwise preference pipeline
- **rl_algorithm**: 论文原文 Section III-D: DDPO with clipped policy gradient

### RL 方法特化

- **rl_paradigm**: online RL（基于 DDPO 的在线策略优化）
- **policy_type**: diffusion policy（denoising diffusion 生成策略）
- **reward_design**: learned reward（VLM 辅助偏好学习） ^(论文原文 Section III-C: VLM-assisted pairwise preference pipeline)
**reward_components**:

> 场景评估器综合考虑安全性（碰撞检测）、交互性（轨迹差异性）和进展性（完成路线进度）。偏好数据收集流程：先通过轨迹差异度过滤，再用碰撞和驶出道路检测自动判断，对于模糊情况使用 GPT-4o 提供最终评估。reward model 训练为 pairwise Bradley-Terry 模型：-log σ(R(S_a) - R(S_r))。
- **reward_conflict_handling**: 使用 pairwise preference 学习统一评估，由 VLM 综合权衡安全性与进展性的冲突，避免手工设计多目标权重。
- **curriculum_design**: 未提及
**exploration_strategy**:

> DDPO 中基于当前 diffusion 模型采样 m 个样本，收集 reward 后用 clipped policy gradient 更新（ε=0.01），结合回归正则项（α=10）防止策略偏离过大。

### 驾驶特化

- **action_space**: 连续动作空间（acceleration + yaw rate），联合预测所有物体（最多 50 个），5 秒规划视野（Tf=10，0.5 秒间隔）
- **observation_space**: vectorized（向量化表示：100 个物体的 2 秒历史轨迹，350 条地图折线各含 20 个路点，query-centric 局部坐标系编码）
- **expert_data_source**: human driving（OpenScene 数据集，来自 nuPlan 真实人类驾驶日志的紧凑版本）
- **simulator_or_real_world**: nuPlan（闭环仿真评测）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 0.8753（微调后多样本 + 学习评估器，Table I） ^(Table I, 论文原文 (Gen-Drive Fine-tuned Multiple: Overall Score 0.8753))
- **collision_rate**: 碰撞评分 0.9572（微调后多样本，Table I；越高越安全） ^(Table I, 论文原文 (Collision Score 0.9572))
- **intervention_rate**: 未提及
- **long_horizon_planning**: yes（5 秒未来规划视野，联合预测所有交通参与者）

### 数据组织与训练效率

- **data_source_type**: real-world logs（nuPlan 真实驾驶日志通过 OpenScene 处理）
- **data_scale**: 450k 训练段（OpenScene），5k 场景用于偏好数据收集 ^(论文原文 Section IV-A: '450k segments')
- **training_efficiency_metric**: RL 微调仅需 1000 步即达最佳效果（Table III），基础模型训练 20 epochs、reward 模型训练 50 epochs，8 块 NVIDIA A100 GPU
- **reward_design_method**: VLM-assisted / preference-based（GPT-4o 辅助偏好标注 + Bradley-Terry reward model）
- **world_model_type**: none（无显式世界模型，仅用前向运动学将动作转换为状态）
- **sim_platform**: nuPlan
- **curriculum_strategy**: none
- **open_source_status**: none（代码标注 Coming Soon，截至调研日期尚未公开发布）

### 参考来源

- https://arxiv.org/abs/2410.05582
- https://arxiv.org/html/2410.05582v1
- https://mczhi.github.io/GenDrive/
- https://research.nvidia.com/labs/avg/publication/huang.weng.etal.icra2025/
- https://ieeexplore.ieee.org/document/11127286/

*不确定字段*: doi, route_completion, code_repo

---

## Robust Autonomy Emerges from Self-Play

### 论文基本信息

- **title**: Robust Autonomy Emerges from Self-Play
**authors**:
- Marco Cusumano-Towner
- David Hafner
- Alex Hertzberg
- Brody Huval
- Aleksei Petrenko
- Eugene Vinitsky
- Erik Wijmans
- Taylor Killian
- Stuart Bowers
- Ozan Sener
- Philipp Krahenbuhl
- Vladlen Koltun
- **year**: 2025
- **venue**: ICML 2025 ^(ICML 2025 确认来自 OpenReview (yOXoJpG6Qy)、Apple ML Research 页面和 ICML 官方页面)
- **venue_tier**: tier_1
- **arxiv_id**: 2502.03349
- **url**: https://arxiv.org/abs/2502.03349
- **project_page**: https://machinelearning.apple.com/research/robust-autonomy-emerges

### 研究定位

- **problem_type**: 方法论文 / 系统论文
- **task**: 城市自动驾驶（urban driving），多智能体交互决策与规划
**key_contribution**:

> 提出 GIGAFLOW 批量仿真器，实现前所未有的大规模自博弈强化学习训练（1.6B km 驾驶数据 / 9500 年主观驾驶经验），单一 6M 参数的通用策略在零样本条件下同时在 CARLA、nuPlan、Waymax 三个独立 benchmark 上达到 SOTA，且训练过程完全不使用人类驾驶数据。策略在仿真中平均 1750 万公里（17.5 年连续驾驶）才发生一次事故。
- **research_question**: 大规模自博弈强化学习能否仅通过仿真中的自我对弈（无需任何人类驾驶数据）产生鲁棒且自然的自动驾驶策略？

### 方法概述

- **learning_paradigm**: RL（online RL，大规模自博弈）
- **modality**: 结构化状态输入（vectorized：车道特征、边界特征、交通标志/信号灯、智能体状态）
**method_summary**:

> GIGAFLOW 是一个 GPU 加速的批量仿真器，可在单个 8-GPU 节点上同时运行 38400 个并行环境（每个含最多 150 个智能体），达到实时速度的 36 万倍。所有智能体共享一个参数化的反应式策略 pi(a|W,S,A,C)，通过条件参数 C（车辆类型、reward 权重、动力学参数）实现行为多样性。训练采用 PPO + 优势过滤（Advantage Filtering），过滤至多 80% 低绝对优势样本以聚焦于分布尾部的关键决策。策略网络采用 Deep Sets 架构（6M 参数），保持对观测输入的置换不变性。训练在不到 10 天内完成超过 1 万亿次状态转移。

### 评估与结果

- **dataset**: CARLA（闭环城市驾驶）、nuPlan（1118 个真实世界场景，8-14 秒短时域）、Waymax/WOMD（44097 个真实世界场景）、WOSAC（真实性评估）
**metrics**: ^(论文原文 Section 5 Experiments + Appendix Table A5-A7)

> 三个 benchmark 均达到 SOTA（零样本迁移，论文声称）。nuPlan val14 reactive 得分约 93.8（reported by CaRL 论文对比）。WOSAC 真实性得分 0.62（零样本）。nuPlan：1118 个场景中 15 次碰撞（其中 9 次不可避免、4 次由非反应行人导致、仅 2 次归因于交通灯违规）。Waymax：44097 个场景中 187 次碰撞（55.6% 不可避免的 IDM 智能体行为、41.7% 初始化即处于碰撞状态、仅 2.7% 即 5 个场景为主动过失）。长时评测：平均 300 万 km（17.5 年连续驾驶）之间才发生一次事故，远超美国人类驾驶员平均 82.9 万 km/次碰撞的水平。
**baselines**: ^(论文原文 Section 5 + Appendix Table A5-A7)
- 各 benchmark 特定的 SOTA 专家策略
- Gulino et al. (2023, Waymax 专家)
- TransFuser (Chitta et al. 2023)
- Jaeger et al. (2023)
- Dauner et al. (2023, PDM)
- 多种基于监督自回归预测的 WOSAC 方法

### 可复现性

- **code_available**: no
**limitations**:

> 研究完全在仿真中进行，从仿真到真实世界的迁移（sim-to-real transfer）尚未解决；聚焦于规划和决策层面，感知模块被大幅抽象化（使用真值状态而非摄像头/激光雷达输入），集成到实际系统需更紧密建模感知；人类数据在训练中的角色仍不确定，未探索自博弈与监督学习结合的效果。

### 溯源

**_sources**:
- https://arxiv.org/abs/2502.03349
- https://arxiv.org/html/2502.03349v1
- https://machinelearning.apple.com/research/robust-autonomy-emerges
- https://openreview.net/forum?id=yOXoJpG6Qy
- https://icml.cc/virtual/2025/poster/43537
- http://vladlen.info/papers/gigaflow.pdf
- https://arxiv.org/html/2504.17838v2
- https://medium.com/@madhubashi.p/self-play-isnt-just-for-games-anymore-how-gigaflow-is-redefining-autonomous-driving-de276efdf366
**_evidence**:
- **metrics**: 论文原文 Section 5 Experiments + Appendix Table A5-A7
- **driving_score**: nuPlan val14 reactive 93.8: reported by CaRL 论文 (arxiv 2504.17838) 对比引用; CARLA 具体值在论文 Table A6（公开摘要未披露精确值）
- **collision_rate**: nuPlan 15/1118, Waymax 187/44097: 论文原文 Section 5 故障分析
- **data_scale**: 论文原文 Abstract + Section 4: '1.6 billion km', '9,500 years'
- **training_efficiency_metric**: 论文原文 Section 4: '42 years per hour', 'under $5 per million km', 'under 10 days'
- **reward_components**: 论文原文 Section 3.2 Reward Design
- **curriculum_design**: 论文原文 Figure 3 技能涌现时间线
- **action_space**: 论文原文 Section 3.1: 'a_long in {-15, -4, 0, 4} m/s^3, a_lat in {-3, 0, 3} m/s^3'
- **observation_space**: 论文原文 Section 3.1 + Appendix
- **baselines**: 论文原文 Section 5 + Appendix Table A5-A7
- **venue**: ICML 2025 确认来自 OpenReview (yOXoJpG6Qy)、Apple ML Research 页面和 ICML 官方页面

### RL 方法特化

- **rl_paradigm**: online RL（大规模自博弈 + PPO）
- **policy_type**: PPO（Proximal Policy Optimization + Advantage Filtering）
- **reward_design**: 手工设计（multi-objective，权重随机化）
**reward_components**: ^(论文原文 Section 3.2 Reward Design)

> 多目标 reward 组成：到达目标点奖励、碰撞避免惩罚、车道保持（居中和航向对齐）、交通规则遵守（闯红灯/停车标志惩罚）、舒适性约束（加速度和 jerk 超限惩罚）。各分量权重作为条件参数 C_reward 在每个智能体上随机化，产生从谨慎到激进/违规的连续驾驶风格谱系。
- **reward_conflict_handling**: 条件化随机加权（Reward Conditioning）：每个智能体的 reward 分量权重随机采样作为策略的条件输入，使单一策略能表征从极度谨慎到激进违规的多样化驾驶风格，天然覆盖不同目标权衡
**curriculum_design**: ^(论文原文 Figure 3 技能涌现时间线)

> 无显式课程设计；通过 1 万亿次状态转移的大规模训练实现技能渐进涌现：10^8 次转移后仅能保持车道、10^9 次后基本避碰、5x10^9 次后尝试多车道合流、10^11 次后可靠完成无保护左转、10^12 次后近乎完美的瓶颈协商和三叉路口合流（Figure 3）
- **exploration_strategy**: 通过 reward 权重条件化实现行为多样性探索（不同的 C_reward 参数产生不同驾驶风格）；优势过滤聚焦于分布尾部的高信息量转移

### 驾驶特化

- **action_space**: 离散（12 个动作，纵向 jerk {-15, -4, 0, 4} m/s^3 x 横向 jerk {-3, 0, 3} m/s^3 的笛卡尔积） ^(论文原文 Section 3.1: 'a_long in {-15, -4, 0, 4} m/s^3, a_lat in {-3, 0, 3} m/s^3')
**observation_space**: ^(论文原文 Section 3.1 + Appendix)

> vectorized（结构化状态输入）：自车状态 S（车道中心距离、航向角、道路曲率、速度、速度限制、转向角、纵横向加速度、车辆尺寸）；地图观测 W_lane（200m 范围内 80 个最近车道特征，40m 间隔采样）、W_boundary（约 1m 间隔精细边界点）、W_stop（停车线和交通灯状态）；智能体观测 A（最近 20 个智能体的位置、朝向、速度、尺寸，以自我中心坐标系归一化至 [-1,1]）；目标观测 G（通过离线 Dijkstra 算法计算的目标点和中间路点）
- **expert_data_source**: none（完全自博弈，不使用任何人类驾驶数据或专家数据）
- **simulator_or_real_world**: GIGAFLOW（自研 GPU 加速批量仿真器）/ 评测：CARLA + nuPlan + Waymax

### 驾驶评测指标

- **closed_loop_eval**: yes
- **route_completion**: 长时评测平均 300 万 km 之间才发生一次事故（论文原文）
**collision_rate**: ^(nuPlan 15/1118, Waymax 187/44097: 论文原文 Section 5 故障分析)

> nuPlan: 15/1118 场景（1.34%，其中仅 2 次完全归因于策略过失）；Waymax: 187/44097 场景（0.42%，其中仅 5 次即 0.01% 为主动过失）；长时评测: 约 3百万 km 之间一次事故
- **long_horizon_planning**: yes（CARLA 评测涉及公里级长路线；nuPlan 为 8-14 秒短时域场景）

### 数据组织与训练效率

- **data_source_type**: self-play（完全自博弈仿真数据，无人类驾驶数据）
- **data_scale**: 1.6B km 驾驶数据（9500 年主观驾驶经验），超过 1 万亿（10^12）次状态转移 ^(论文原文 Abstract + Section 4: '1.6 billion km', '9,500 years')
**training_efficiency_metric**: ^(论文原文 Section 4: '42 years per hour', 'under $5 per million km', 'under 10 days')

> 单个 8-GPU A100 节点每小时 42 年主观驾驶经验（720 万 km / 44 亿次状态转移）；完整训练不到 10 天；每百万公里成本不到 5 美元（基于公有云价格）；策略推理速度 740 万次决策/秒
- **reward_design_method**: hand-crafted（多目标手工设计 + reward 权重随机化条件化）
- **world_model_type**: none（无世界模型，直接在仿真器中 model-free RL）
- **sim_platform**: GIGAFLOW（自研）/ 评测：CARLA + nuPlan + Waymax
- **curriculum_strategy**: none（无显式课程；技能通过大规模训练自然涌现）
- **open_source_status**: none

### 参考来源

- https://arxiv.org/abs/2502.03349
- https://arxiv.org/html/2502.03349v1
- https://machinelearning.apple.com/research/robust-autonomy-emerges
- https://openreview.net/forum?id=yOXoJpG6Qy
- https://icml.cc/virtual/2025/poster/43537
- http://vladlen.info/papers/gigaflow.pdf
- https://arxiv.org/html/2504.17838v2
- https://medium.com/@madhubashi.p/self-play-isnt-just-for-games-anymore-how-gigaflow-is-redefining-autonomous-driving-de276efdf366

*不确定字段*: doi, driving_score, intervention_rate

---

## MindDrive: A Vision-Language-Action Model for Autonomous Driving via Online Reinforcement Learning

### 论文基本信息

- **title**: MindDrive: A Vision-Language-Action Model for Autonomous Driving via Online Reinforcement Learning
**authors**:
- Haoyu Fu
- Diankun Zhang
- Zongchuang Zhao
- Jianfeng Cui
- Hongwei Xie
- Bing Wang
- Guang Chen
- Dingkang Liang
- Xiang Bai
- **year**: 2025
- **venue**: arXiv 2025
- **venue_tier**: tier_4
- **arxiv_id**: 2512.13636
- **url**: https://arxiv.org/abs/2512.13636
- **code_repo**: https://github.com/xiaomi-mlab/MindDrive
- **project_page**: https://xiaomi-mlab.github.io/MindDrive/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（urban driving）
**key_contribution**:

> 首个证明 online RL 对 VLA 模型有效的工作。提出双 LoRA 架构（Decision Expert + Action Expert），将动作空间从连续轨迹转化为有限离散语言决策空间，通过将轨迹级 reward 反馈到推理空间实现高效探索，在 Bench2Drive 上取得 DS 78.04、SR 55.09% 的闭环性能。
- **research_question**: 如何将 online RL 有效应用于 VLA 模型以克服模仿学习中的分布偏移和因果混淆问题？

### 方法概述

- **learning_paradigm**: hybrid（IL 预训练 + online RL 微调）
- **modality**: multi-modal（多视角摄像头 + 语言导航指令）
**method_summary**:

> MindDrive 采用共享 Qwen2-0.5B 基座的双 LoRA 架构：Decision Expert（LoRA rank=16, alpha=16）负责场景推理并生成离散语言元动作（7 种速度 + 6 种路径），Action Expert 将语言决策动态映射为连续轨迹。训练分两阶段：第一阶段在 Bench2Drive 数据集上进行模仿学习（含交叉熵、行为克隆、VAE、检测辅助损失），第二阶段在 CARLA 模拟器中通过 PPO 算法进行 online RL 微调，使用 KL 散度正则化防止灾难性遗忘。核心创新在于将探索空间从高维连续轨迹压缩到有限离散语言决策，大幅提升探索效率。

### 评估与结果

- **dataset**: Bench2Drive（1000 clips，950 训练 / 50 验证；234,769 条规划 QA 对由 Qwen2VL-72B 生成 + 人工过滤）
**metrics**:
- **Bench2Drive（闭环）**:
  - Driving Score (DS): 78.04（Table 1）
  - Success Rate (SR): 55.09%（Table 1）
  - Mean Ability: 56.94（Table 1）
- **MindDrive-3B（代码仓库报告）**:
  - Driving Score (DS): 80.59
  - Success Rate (SR): 58.26%
- **多能力分解**:
  - Merging: 32.89%
  - Overtaking: 75.56%
  - Emergency Brake: 68.33%
  - Give Way: 50.00%
  - Traffic Sign: 57.89%
**baselines**:
- TCP-traj
- ThinkTwice
- DriveAdapter
- UniAD-Base
- VAD
- GenAD
- MomAD
- WoTE
- DriveTransformer-Large
- DiffAD
- DriveDPO
- Raw2Drive
- ORION (Qwen2-0.5B / Vicuna-7B)
- Driveπ0
- DriveMoE
- RecogDrive

### 可复现性

- **code_available**: yes
**limitations**:

> 评估仅限于 CARLA 模拟器，缺乏真实世界交互环境验证；多 CARLA 实例同步困难，无法从同一初始状态评估替代动作，限制了 GRPO 等算法的应用；0.5B 模型推理能力有限，3B 模型可进一步提升。

### 溯源

- **_sources**: https://arxiv.org/abs/2512.13636, https://arxiv.org/html/2512.13636v3, https://xiaomi-mlab.github.io/MindDrive/, https://github.com/xiaomi-mlab/MindDrive
**_evidence**:
- **driving_score**: Table 1, arxiv.org/html/2512.13636v3
- **metrics.Bench2Drive**: Table 1, arxiv.org/html/2512.13636v3
- **metrics.MindDrive-3B**: GitHub README, github.com/xiaomi-mlab/MindDrive
- **reward_conflict_handling**: Table 2, arxiv.org/html/2512.13636v3
- **training_efficiency_metric**: Table 2 + Figure 4, arxiv.org/html/2512.13636v3
- **exploration_strategy**: Table 3（正则化消融）+ Table 4（控制方法消融）, arxiv.org/html/2512.13636v3
- **reward_components**: Section 3.3 + Table 2, arxiv.org/html/2512.13636v3

### RL 方法特化

- **rl_paradigm**: online RL（IL 预训练 + PPO 在线微调）
- **policy_type**: PPO（基于语言元动作的策略优化）
- **reward_design**: 手工设计（稀疏 reward + 多类违规惩罚）
**reward_components**: ^(Section 3.3 + Table 2, arxiv.org/html/2512.13636v3)
- 到达目的地奖励 (+1)
- 碰撞惩罚 (-1，含行人/车辆碰撞)
- 闯红灯惩罚 (-1)
- 路线偏离惩罚 (-1，偏离 > 30 米)
- 违反停车标志惩罚 (-1)
- 其他情况 reward = 0
- **reward_conflict_handling**: 渐进式惩罚叠加：从单一碰撞惩罚（SR 50.70%）逐步叠加四种惩罚至最佳效果（SR 55.09%），Table 2 展示消融结果 ^(Table 2, arxiv.org/html/2512.13636v3)
- **curriculum_design**: 从 IL 阶段筛选 44 条成功路线作为 RL 训练起点，每条路线执行 5 次 rollout
- **exploration_strategy**: 将探索空间从高维连续轨迹压缩为 13 种离散语言元动作（7 速度 + 6 路径），Action Expert 确定性地将语言决策映射为轨迹，配合 KL 散度正则化（β=0.5）约束策略更新幅度 ^(Table 3（正则化消融）+ Table 4（控制方法消融）, arxiv.org/html/2512.13636v3)

### 驾驶特化

- **action_space**: 分层（离散语言元动作 → 连续轨迹）：7 种速度元动作 + 6 种路径元动作；速度轨迹 Ns=6 点（3 秒 @2Hz），路径轨迹 Np=20 点（20 米 @1 米间隔）
- **observation_space**: multi-modal（EVA-02-L 视觉编码器处理多视角图像 + 文本 tokenizer 处理导航指令）
- **expert_data_source**: rule-based planner（Bench2Drive 专家数据 + Qwen2VL-72B 生成规划 QA 对）
- **simulator_or_real_world**: CARLA（v0.9.15，24 并行实例，约 24 小时数据采集）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 78.04（0.5B）/ 80.59（3B） ^(Table 1, arxiv.org/html/2512.13636v3)
- **long_horizon_planning**: yes（220 条短路线跨 44 种交互场景）

### 数据组织与训练效率

- **data_source_type**: simulator（CARLA Bench2Drive 专家演示 + online RL 自我探索数据）
- **data_scale**: IL 阶段：1000 clips + 234,769 条 QA 对；RL 阶段：44 路线 × 5 rollouts × 24 并行实例
**training_efficiency_metric**: ^(Table 2 + Figure 4, arxiv.org/html/2512.13636v3)

> RL 微调仅需 2 轮 rollout（10 epochs, batch=32）即达最优，3 轮以上出现灾难性遗忘；DS 提升 +2.19（75.85→78.04），SR 提升 +5.79%（49.30%→55.09%）
- **reward_design_method**: hand-crafted（稀疏 +1/-1 奖惩 + 多类违规事件惩罚）
- **world_model_type**: none
- **sim_platform**: CARLA（v0.9.15）+ Bench2Drive 闭环评测框架
- **curriculum_strategy**: manual（从 IL 成功路线中筛选 44 条作为 RL 训练起点）
- **open_source_status**: code + model（推理框架 + 闭环评测 + 训练框架 + 检查点均已开源）

### 参考来源

- https://arxiv.org/abs/2512.13636
- https://arxiv.org/html/2512.13636v3
- https://xiaomi-mlab.github.io/MindDrive/
- https://github.com/xiaomi-mlab/MindDrive

*不确定字段*: route_completion, collision_rate, intervention_rate

---

## Mining the Long Tail: A Comparative Study of Data-Centric Criticality Metrics for Robust Offline Reinforcement Learning in Autonomous Motion Planning

### 论文基本信息

**title**:

> Mining the Long Tail: A Comparative Study of Data-Centric Criticality Metrics for Robust Offline Reinforcement Learning in Autonomous Motion Planning
- **authors**: Antonio Guillen-Perez
- **year**: 2025
- **venue**: arXiv 2025（预印本）
- **venue_tier**: tier_4
- **arxiv_id**: 2508.18397
- **doi**: 10.48550/arXiv.2508.18397
- **url**: https://arxiv.org/abs/2508.18397
- **code_repo**: https://github.com/AntonioAlgaida/LongTailOfflineRL
- **project_page**: https://antonioalgaida.github.io/

### 研究定位

- **problem_type**: 方法论文
- **task**: 自动驾驶运动规划（autonomous motion planning）
**key_contribution**:

> 系统性地提出并对比了三大家族六种 data-centric criticality weighting 方案（启发式、不确定性、行为稀有性），用于从大规模真实驾驶日志中挖掘长尾安全关键场景以提升 offline RL 数据质量。研究发现基于模型不确定性的加权方法（CQL-E）能将碰撞率从 16.0% 降至 5.5%（近 3 倍改善），并揭示了时间步级与场景级加权在反应安全性与长视野规划之间的权衡关系。
- **research_question**: 在大规模真实驾驶数据中存在极端数据不平衡（长尾分布）的情况下，哪种 data-centric criticality 加权策略能最有效地提升离线 RL 驾驶策略的安全性和鲁棒性？

### 方法概述

- **learning_paradigm**: offline RL
- **modality**: 结构化状态特征（vectorized：ego kinematics + agents + map polylines + traffic lights + goal waypoints）
**method_summary**: ^(Section III-IV (arXiv 论文原文) 六种 criticality 方案描述)

> 本文针对离线 RL 训练数据中长尾安全关键场景被大量平凡场景淹没的问题，提出了系统性的数据策展（data curation）方法。设计了三大家族六种 criticality 加权方案：(1) 启发式方法（CQL-H/CQL-HS）——基于运动学波动性、交互评分、偏离道路距离、车道偏差和社交密度的手工特征加权；(2) 不确定性方法（CQL-E/CQL-ES）——使用 K=5 个 ensemble 模型预测动作的协方差矩阵迹作为认知不确定性信号；(3) 行为稀有性方法（CQL-AR/CQL-ARS）——基于 2D 动作直方图的平滑逆频率识别统计上罕见的操作。每种方法分时间步级和场景级两种粒度。使用 goal-conditioned CQL + attention-based 架构训练 7 个智能体，在 Waymax 仿真器中进行闭环评测。

### 评估与结果

- **dataset**: Waymo Open Motion Dataset (WOMD) v1.2
**metrics**: ^(Table 3 (arXiv 论文原文))

> 碰撞率、偏离道路率、闯红灯率、成功率、目标距离。关键结果（Table 3）：基线 CQL 碰撞率 16.0% -> CQL-E（不确定性-时间步级）碰撞率 5.5%（近 3 倍降低）；偏离道路率 29.5% -> 15.0%；闯红灯率 15.0% -> 2.5%；成功率 63.5% -> 81.0%；目标距离 3.78m -> 1.25m。CQL-AR（行为稀有性）碰撞率 6.5% 为次优；CQL-HS（启发式-场景级）碰撞率 11.5% 表现最差。
- **baselines**: CQL（标准均匀采样基线）, CQL+BC（添加行为克隆辅助损失，权重从 0.99 衰减至 0）

### 可复现性

- **code_available**: yes
- **limitations**: 研究主要在仿真环境（Waymax）中进行，未在真实世界机器人平台上验证；未探索混合加权方案（结合三种信号家族）；场景级和时间步级加权存在固有权衡，尚无统一最优方案。

### 溯源

**_sources**:
- https://arxiv.org/abs/2508.18397
- https://arxiv.org/html/2508.18397
- https://github.com/AntonioAlgaida/LongTailOfflineRL
- https://github.com/AntonioAlgaida/WaymoOfflineRL
- https://antonioalgaida.github.io/
**_evidence**:
- **collision_rate**: Table 3 (arXiv 论文原文)：基线 CQL 16.0% -> CQL-E 5.5%
- **metrics**: Table 3 (arXiv 论文原文)
- **observation_space**: Table 2 (arXiv 论文原文)
- **action_space**: Section III / Table 2 (arXiv 论文原文)
- **data_scale**: Section IV (arXiv 论文原文) 及 GitHub README
- **long_horizon_planning**: Figure 4 (arXiv 论文原文)：场景级 vs 时间步级加权对比
- **method_summary**: Section III-IV (arXiv 论文原文) 六种 criticality 方案描述

### RL 方法特化

- **rl_paradigm**: offline RL
- **policy_type**: CQL（Conservative Q-Learning）+ attention-based Transformer 编码器架构
- **reward_design**: 手工设计（multi-objective）
- **reward_components**: 多目标加权 reward：目标进度（正奖励）、安全惩罚（二次函数随接近度递增）、舒适性惩罚（jerk 和横向加速度）、路径遵循惩罚、规则合规惩罚（闯红灯违规）
- **reward_conflict_handling**: 加权求和（weighted sum）
- **curriculum_design**: 未提及（数据策展替代课程学习的功能）
- **exploration_strategy**: 不适用（离线 RL 不涉及在线探索）

### 驾驶特化

- **action_space**: 连续 2D 向量 [a_accel, a_steer]：加速度范围 [-10.0, 8.0] m/s^2，转向角速度范围 [-1.0, 1.0] rad/s ^(Section III / Table 2 (arXiv 论文原文))
**observation_space**: ^(Table 2 (arXiv 论文原文))

> 结构化向量化表示（Table 2）：ego 当前速度（1D）；16 个最近 agents 的位置、速度、朝向、边界框、类型（N x 10）；64 条 map polylines 每条 10 个点（M x P x 2）；交通灯红灯状态 + 停止线距离（2D）；5 个未来目标路径点（G x 2）
- **expert_data_source**: human driving（Waymo Open Motion Dataset 真实人类驾驶日志）
- **simulator_or_real_world**: Waymax（基于 JAX 的高保真仿真器，使用 WOMD 地图和智能体数据）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **collision_rate**: 基线 CQL 16.0% -> CQL-E 5.5%（近 3 倍降低，Table 3） ^(Table 3 (arXiv 论文原文)：基线 CQL 16.0% -> CQL-E 5.5%)
- **long_horizon_planning**: yes（论文明确发现场景级加权（scenario-level）改善长视野规划，Figure 4） ^(Figure 4 (arXiv 论文原文)：场景级 vs 时间步级加权对比)

### 数据组织与训练效率

- **data_source_type**: real-world logs（Waymo Open Motion Dataset v1.2 真实驾驶日志）
- **data_scale**: 100,000+ 训练场景；1,000 个验证场景（held-out）；原始数据约 32GB ^(Section IV (arXiv 论文原文) 及 GitHub README)
- **training_efficiency_metric**: 碰撞率降低近 3 倍（16.0% -> 5.5%）；成功率提升 27%（63.5% -> 81.0%）；偏离道路率降低 49%（29.5% -> 15.0%）
- **reward_design_method**: hand-crafted（多目标加权工程设计）
- **world_model_type**: none
- **sim_platform**: Waymax
- **curriculum_strategy**: none（使用 criticality-weighted 数据采样替代课程策略）
- **open_source_status**: code / model

### 参考来源

- https://arxiv.org/abs/2508.18397
- https://arxiv.org/html/2508.18397
- https://github.com/AntonioAlgaida/LongTailOfflineRL
- https://github.com/AntonioAlgaida/WaymoOfflineRL
- https://antonioalgaida.github.io/

*不确定字段*: route_completion, intervention_rate, driving_score

---

## Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)

### 论文基本信息

**title**:

> Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)
**authors**:
- Zhenjie Yang
- Xiaosong Jia
- Qifeng Li
- Xue Yang
- Maoqing Yao
- Junchi Yan
- **year**: 2025
- **venue**: NeurIPS 2025 ^(NeurIPS 2025 确认来自 OpenReview (CAz7UGRdLs) 和 NeurIPS 官方页面)
- **venue_tier**: tier_1
- **arxiv_id**: 2505.16394
- **url**: https://arxiv.org/abs/2505.16394

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（urban driving），端到端自动驾驶
**key_contribution**:

> 提出首个从原始多视图传感器输入进行基于模型的强化学习（MBRL）的端到端自动驾驶框架。设计双流世界模型架构（特权流 + 原始传感器流）和两阶段对齐引导机制（Rollout Guidance + Head Guidance），使原始传感器世界模型在推理时无需特权信息即可独立工作。是 CARLA Leaderboard 2.0 和 Bench2Drive 上唯一的 RL 端到端方法，在原始传感器方法中达到 SOTA。
- **research_question**: 如何将基于模型的强化学习（MBRL）从特权信息输入扩展到原始多视图传感器输入，以解决模仿学习中的因果混淆和分布偏移问题？

### 方法概述

- **learning_paradigm**: RL（model-based RL）
- **modality**: camera（多视图 RGB 图像）+ IMU
**method_summary**:

> Raw2Drive 采用双流 MBRL 架构。第一阶段训练特权世界模型（以 BEV 语义掩码和 HD-Map 为输入）及其配套的 actor-critic 神经规划器。第二阶段引入原始传感器世界模型（以多视图 RGB 图像经 BEVFormer 编码为输入），通过 Guidance Mechanism 进行对齐训练。Rollout Guidance 包含时空对齐损失（MSE + KL 散度）确保两个世界模型滚动预测的一致性，并通过单次采样消除累积误差；Head Guidance 使原始传感器策略从特权世界模型获取 reward 和 continuation 信号，避免感知混淆问题。推理时仅使用原始传感器流。

### 评估与结果

- **dataset**: CARLA Leaderboard 2.0（验证集 + Devtest 集）、Bench2Drive 多能力评测和闭环评测
**metrics**: ^(Table 3, 4, 5（arXiv 论文原文）)

> CARLA Leaderboard 2.0 验证集：Driving Score 4.12, Route Completion 9.32%, Infraction Score 0.43（Table 3）。CARLA Leaderboard 2.0 Devtest：Driving Score 3.56, Route Completion 6.04%, Infraction Score 0.42（Table 3）。Bench2Drive 闭环评测：Driving Score 71.36, Success Rate 50.24%, Efficiency 214.17, Comfort 22.42（Table 5）。Bench2Drive 多能力评测平均成功率 53.34%（Table 4）。原始传感器方法中 SOTA，超越 UniAD-Base（DS 45.81）、DriveAdapter（DS 64.22）等 IL 方法。消融实验中最佳配置 DS 83.5（Table 6-11）。
**baselines**: ^(Table 3, 5（arXiv 论文原文）)
- Think2Drive（特权输入，DS 91.85）
- UniAD-Base（DS 45.81）
- DriveAdapter（DS 64.22）
- VAD
- DriveTrans
- DriveE2E

### 可复现性

- **code_available**: no
**limitations**:

> 特权输入依赖真值边界框和 HD-Map，实际部署无法直接获取；BEVFormer 编码器推理延迟高达 600ms，是系统瓶颈；当前仅在 CARLA 仿真器中验证，真实世界迁移需借助 3DGS 或扩散模型仿真器；摄像头传感器难以重建遮挡区域或视野外信息。

### 溯源

**_sources**:
- https://arxiv.org/abs/2505.16394
- https://arxiv.org/html/2505.16394
- https://openreview.net/forum?id=CAz7UGRdLs
- https://neurips.cc/virtual/2025/loc/san-diego/poster/119310
- https://www.semanticscholar.org/paper/Raw2Drive:-Reinforcement-Learning-with-Aligned-for-Yang-Jia/e6a78146f35ebb45474326f388b4e10c0f55d513
- https://arxiv.org/html/2402.16720v2
**_evidence**:
- **metrics**: Table 3, 4, 5（arXiv 论文原文）
- **driving_score**: Table 3（CARLA LB2.0）, Table 5（Bench2Drive 闭环）
- **route_completion**: Table 3（arXiv 论文原文）
- **collision_rate**: Table 3 Infraction Score（arXiv 论文原文）
- **action_space**: Table 12, Section 方法描述（arXiv 论文原文）
- **observation_space**: Section 方法描述 + Appendix（arXiv 论文原文）
- **training_efficiency_metric**: Table 13 推理延迟 + 正文训练成本描述（arXiv 论文原文）
- **reward_components**: 继承自 Think2Drive（arXiv 2402.16720），Raw2Drive 原文表述 'We adopt the reward design and reward shaping approach from Think2Drive'
- **baselines**: Table 3, 5（arXiv 论文原文）
- **ablation**: Table 6-11 消融实验（arXiv 论文原文）
- **venue**: NeurIPS 2025 确认来自 OpenReview (CAz7UGRdLs) 和 NeurIPS 官方页面

### RL 方法特化

- **rl_paradigm**: model-based RL
- **policy_type**: actor-critic（在潜在世界模型中进行想象力滚动训练）
- **reward_design**: 手工设计（继承自 Think2Drive 的 reward 设计和 reward shaping 方案）
- **curriculum_design**: 两阶段渐进式训练：第一阶段训练特权世界模型和策略，第二阶段通过引导机制训练原始传感器世界模型和策略微调
- **exploration_strategy**: 通过世界模型的想象力滚动（imagination rollout）进行隐式探索，在潜在空间中生成虚拟轨迹

### 驾驶特化

**action_space**: ^(Table 12, Section 方法描述（arXiv 论文原文）)

> 离散（39 个离散动作，组合 throttle {0, 0.3, 0.5, 0.7, 1.0}、brake {0, 1}、steering {-1.0 到 1.0 的 15 个离散值}、reverse {True, False}）
**observation_space**: ^(Section 方法描述 + Appendix（arXiv 论文原文）)

> 特权流：BEV 语义掩码（H x W x 43 通道，含静态/动态目标）+ 自车信息向量 + HD-Map。原始传感器流：多视图 RGB 图像经 BEVFormer 编码为网格化 BEV 特征 + IMU 数据。
- **expert_data_source**: privileged agent（Think2Drive 训练的特权世界模型和策略提供引导信号）
- **simulator_or_real_world**: CARLA（Leaderboard 2.0 + Bench2Drive）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: CARLA LB2.0 验证集 4.12, Devtest 3.56; Bench2Drive 闭环 71.36（Table 3, 5） ^(Table 3（CARLA LB2.0）, Table 5（Bench2Drive 闭环）)
- **route_completion**: CARLA LB2.0 验证集 9.32%, Devtest 6.04%（Table 3） ^(Table 3（arXiv 论文原文）)
- **collision_rate**: 通过 Infraction Score 隐式反映：CARLA LB2.0 验证集 0.43, Devtest 0.42（Table 3） ^(Table 3 Infraction Score（arXiv 论文原文）)
- **long_horizon_planning**: yes（CARLA Leaderboard 2.0 评测涉及公里级长路线驾驶）

### 数据组织与训练效率

- **data_source_type**: simulator（CARLA 仿真器中在线数据采集）
- **data_scale**: 训练总计约 64 H100 GPU days（若复用 Think2Drive 第一阶段可降至 40 GPU days）
- **training_efficiency_metric**: 总训练成本 64 H100 GPU days；特权流编码器延迟 2ms vs 原始传感器流编码器延迟 600ms（Table 13） ^(Table 13 推理延迟 + 正文训练成本描述（arXiv 论文原文）)
- **reward_design_method**: hand-crafted（继承 Think2Drive 的手工设计 reward 方案）
- **world_model_type**: latent（双流潜在世界模型：特权世界模型 + 原始传感器世界模型，基于 RSSM 架构）
- **sim_platform**: CARLA（Leaderboard 2.0 + Bench2Drive）
- **curriculum_strategy**: manual（手动两阶段：先特权流后原始传感器流）
- **open_source_status**: none

### 参考来源

- https://arxiv.org/abs/2505.16394
- https://arxiv.org/html/2505.16394
- https://openreview.net/forum?id=CAz7UGRdLs
- https://neurips.cc/virtual/2025/loc/san-diego/poster/119310
- https://www.semanticscholar.org/paper/Raw2Drive:-Reinforcement-Learning-with-Aligned-for-Yang-Jia/e6a78146f35ebb45474326f388b4e10c0f55d513
- https://arxiv.org/html/2402.16720v2

*不确定字段*: doi, intervention_rate, reward_components, reward_conflict_handling

---
