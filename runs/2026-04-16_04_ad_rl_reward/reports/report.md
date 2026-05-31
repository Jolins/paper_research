# 自动驾驶强化学习 Reward 研究综述 — 深度分析报告

> 共 37 篇论文 | 时间范围 2024.06-2026.04 | 生成日期 2026-04-16

## 目录

1. [AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning](#autovla) (NeurIPS 2025 2025) — 提出 AutoVLA，一个统一推理与动作生成的 VLA 模型。(1) 将连续轨迹离散化为 2048 个物理可行动作 token，直接集成到语言模型中；(2) 通...
2. [C-MORL: Multi-Objective Reinforcement Learning through Efficient Discovery of Pareto Front](#c-morl) (ICLR 2025 2025) — 提出 C-MORL 两阶段 Pareto 前沿发现算法，将约束优化与多目标 RL 无缝桥接。第一阶段并行训练策略集进行 Pareto 初始化，第二阶段通过约束优...
3. [CaRL: Learning Scalable Planning Policies with Simple Rewards](#carl) (CoRL 2025 (Conference on Robot Learning) 2025) — 发现 PPO 在使用复杂多分量加权奖励时无法随 mini-batch 增大而扩展；提出基于单一路线完成率 (route completion) 的简洁奖励设计，...
4. [CIMRL: Combining IMitation and Reinforcement Learning for Safe Autonomous Driving](#cimrl) (CVPR 2024 Workshop on Data-Driven Autonomous Driving Simulation (DDASD) 2024) — 提出基于 Recovery-RL 的约束安全 RL 框架 CIMRL，同时训练任务策略和恢复策略（recovery policy），在安全状态下最大化任务奖励、...
5. [Driving Beyond Privilege: Distilling Dense-Reward Knowledge into Sparse-Reward Policies](#dense-to-sparse) (arXiv preprint 2025) — 提出 reward-privileged world model distillation 两阶段框架：教师用稠密特权奖励训练 DreamerV3 世界模型，仅...
6. [DreamerAD: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving](#dreamerad) (arXiv preprint 2026) — 提出 DreamerAD，首个将扩散采样从 100 步压缩至 1 步（80 倍加速）的潜空间世界模型框架，包含三项核心创新：(1) Shortcut Forci...
7. [DriveVLM-RL: Neuroscience-Inspired Reinforcement Learning with Vision-Language Models for Safe and Deployable Autonomous Driving](#drivevlm-rl) (arXiv preprint 2026) — 受神经科学启发，提出双通路架构将 VLM 语义奖励学习分解为静态通路（CLIP 空间安全评估）和动态通路（注意力门控多帧语义风险推理），通过分层奖励合成整合双通...
8. [Game-Theoretic Risk-Shaped Reinforcement Learning for Safe Autonomous Driving](#game-theoretic-rl) (arXiv preprint (under review) 2025) — 提出 GTR2L 框架，整合四大核心组件：(1) 多层博弈论世界模型（K-level 递归推理）联合预测周围车辆交互行为及风险；(2) 基于预测不确定性的自适应...
9. [GPUDrive: Data-driven, Multi-agent Driving Simulation at 1 Million FPS](#gpudrive) (ICLR 2025 2025) — 基于 Madrona 游戏引擎构建的 GPU 加速多智能体驾驶模拟器，在消费级 GPU 上实现每秒超过 100 万步模拟，较 Nocturne 提速 25-40...
10. [Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies](#imagine-2-drive) (IROS 2025 2025) — 提出 Imagine-2-Drive 框架，包含基于 Stable Video Diffusion 的高保真世界模型 DiffDreamer 和多模态扩散策略执...
11. [InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement](#indrive) (arXiv preprint 2025) — 提出 InDRiVE，一种基于 DreamerV3 的 MBRL 框架，利用潜空间集成不一致（latent ensemble disagreement）作为内在...
12. [IRL-DAL: Safe and Adaptive Trajectory Planning for Autonomous Driving via Energy-Guided Diffusion Models](#irl-dal) (arXiv 2026 2026) — 提出统一 IRL + 扩散模型 + on-policy RL 的四组件框架（混合 IL-IRL-RL 训练 + 扩散安全规划器 DAL + 可学习自适应掩码 L...
13. [IRL-VLA: Training an Vision-Language-Action Policy via Reward World Model](#irl-vla) (arXiv 2025 2025) — 提出三阶段范式：VLA 模仿学习预训练 -> 逆强化学习构建轻量级奖励世界模型（RWM）-> PPO 强化学习闭环微调。通过 IRL 从多样化策略中学习 RWM...
14. [LA-RL: Language Action-guided Reinforcement Learning with Safety Guarantees for Autonomous Highway Driving](#la-rl) (arXiv 2025) — 将大语言模型（LLM）语义推理能力融入 actor-critic RL 架构，结合 MPC+DCBF 安全层实现形式化安全保障。在高密度交通场景中成功率比基线高...
15. [Latent-WAM: Latent World Action Modeling for End-to-End Autonomous Driving](#latent-wam) (arXiv 2026 2026) — 提出空间感知压缩世界编码器 (SCWE) 和动态潜世界模型 (DLWM) 两个核心模块：SCWE 从几何基础模型蒸馏知识并压缩多视角图像为紧凑场景 token，...
16. [LearningFlow: Automated Policy Learning Workflow for Urban Driving with Large Language Models](#learningflow) (arXiv preprint 2025) — 提出 LearningFlow 框架，利用多个 LLM agent（GPT-4o）协作自动生成课程序列和奖励函数，替代人工奖励设计。框架包含课程分析/生成 ag...
17. [Generating and Evolving Reward Functions for Highway Driving with Large Language Models](#llm-reward-gen) (IEEE IV 2025 2025) — 提出 LLM 驱动的 reward 函数自动生成与迭代进化框架：LLM 根据驾驶环境代码和任务描述生成初始 reward 函数代码，然后通过 RL 训练 + L...
18. [LORD: Large Models based Opposite Reward Design for Autonomous Driving](#lord) (WACV 2025 2025) — 提出'反向奖励设计'（Opposite Reward Design）：利用大规模预训练模型（CLIP/S3D/SentenceBERT）通过不期望目标（如'碰撞...
19. [NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking](#navsim) (NeurIPS 2024 (Datasets and Benchmarks Track) + CoRL 2025 (v2 Pseudo-Simulation 扩展) 2024) — 提出介于开环评测和闭环评测之间的非反应式伪模拟方法论 NAVSIM，设计 PDMScore (PDMS) 综合评估指标，整合 progress/safety/c...
20. [Neuro-Cognitive Reward Modeling for Human-Centered Autonomous Vehicle Control](#neuro-cognitive) (CVPR 2026（IEEE/CVF Conference on Computer Vision and Pattern Recognition，主会议） 2026) — 提出基于 EEG 脑电信号的 reward 建模框架：收集 20 名被试在 VR 驾驶模拟器中的 EEG 数据，分析事件相关电位（ERP）响应，训练轻量 CNN...
21. [nuPlan-R: A Closed-Loop Planning Benchmark for Autonomous Driving via Reactive Multi-Agent Simulation](#nuplan-r) (arXiv 2025 (预印本) 2025) — 在 nuPlan 框架中用噪声解耦扩散模型替代传统规则式 IDM 反应式 agent，引入交互感知 agent 选择机制和两个新评测指标 (Success Ra...
22. [Pseudo-Expert Regularized Offline RL for End-to-End Autonomous Driving in Photorealistic Closed-Loop Environments](#offline-rl-e2e) (CVPR Findings 2026 2025) — 提出纯相机端到端 offline RL 框架 (PEBC)，仅在固定模拟器数据集上训练，不需要额外在线探索。核心创新是伪专家正则化 (Pseudo-Expert...
23. [Learning the Pareto Space of Multi-Objective Autonomous Driving: A Modular, Data-Driven Approach](#pareto-space) (arXiv (投稿至 IEEE Intelligent Vehicles Symposium 2026) 2026) — 提出模块化、数据驱动框架，从自然主义轨迹数据中构建统一目标空间（安全性、效率、交互性），通过 Pareto 优势分析识别非支配状态，并用高斯过程回归（GPR）学...
24. [Trustworthy Human-AI Collaboration: Reinforcement Learning with Human Feedback and Physics Knowledge for Safe Autonomous Driving](#pe-rlhf) (Transportation Research Part C: Emerging Technologies 2025) — 提出 PE-RLHF 框架，首次将物理模型（IDM+MOBIL 交通流模型）与人类反馈协同融入 RL 训练循环，采用 reward-free 的代理价值函数捕获...
25. [RAD: Training an End-to-End Driving Policy via Large-Scale 3DGS-based Reinforcement Learning](#rad) (NeurIPS 2025 2025) — 提出基于 3D Gaussian Splatting (3DGS) 的闭环 RL 训练框架，构建真实世界的光真实数字孪生环境，设计针对安全关键事件的专用 rew...
26. [READ: End-to-End Autonomous Driving Made Safer with Efficient Reinforcement Learning](#read) (OpenReview 2025（ICLR 2026 withdrawn submission） 2025) — 提出基于 reward decomposition 的 GRPO 强化学习微调框架，将复合奖励信号分解为语义清晰的子分量，为每个分量计算独立的策略梯度损失并优化...
27. [Rethinking Adversarial Inverse Reinforcement Learning: Policy Imitation, Transferable Reward Recovery and Algebraic Equilibrium Proof](#rethinking-airl) (arXiv preprint (已被作者撤回，注明需大幅修订) 2024) — 系统分析了 SAC-AIRL 与 PPO-AIRL 在策略模仿和可迁移奖励恢复两方面的根本差异：SAC-AIRL 在策略模仿阶段效率显著更高，但由于最大熵正则项...
28. [Reward Models in Deep Reinforcement Learning: A Survey](#reward-models-survey) (IJCAI 2025 Survey Track 2025) — 提出三维分类框架（来源、机制、学习范式）对深度 RL 中的奖励模型进行系统分类，覆盖从人工设计到 AI 生成的完整奖励建模谱系，并总结了奖励模型的评估方法与未来...
29. [A Review of Reward Functions for Reinforcement Learning in the context of Autonomous Driving](#reward-review) (IEEE Intelligent Vehicles Symposium (IV 2024) 2024) — 系统综述自动驾驶 RL 奖励函数文献（70+ 篇论文），将驾驶目标分为 Safety/Comfort/Progress/Traffic Rules 四大类，识别...
30. [Balancing Progress and Safety: A Novel Risk-Aware Objective for RL in Autonomous Driving](#risk-aware-obj) (IEEE Intelligent Vehicles Symposium (IV 2025) 2025) — 提出层次化、归一化的奖励目标框架，并引入基于二维椭球函数与扩展 RSS（Responsibility-Sensitive Safety）概念的风险感知目标函数，...
31. [Reinforcement Learning from Human Feedback for Lane Changing of Autonomous Vehicles in Mixed Traffic](#rlhf-lane-change) (arXiv preprint 2024) — 将 RLHF 范式应用于自动驾驶换道场景，通过人类偏好标注训练 LSTM-based reward model 区分保守/激进换道风格，实现可定制的类人换道行为...
32. [ROAD: Responsibility-Oriented Reward Design for Reinforcement Learning in Autonomous Driving](#road) (arXiv 2025 (预印本) 2025) — 提出面向责任归属的奖励设计方法 ROAD：构建交通法规知识图谱 (TRKG)，利用 VLM (GPT-4o) + RAG 自动化责任推断，将事故责任比例动态编码...
33. [SafeDreamer: Safe Reinforcement Learning with World Models](#safedreamer) (ICLR 2024 2024) — 首次将 Lagrangian 约束方法融入世界模型（DreamerV3）的规划过程，提出三种变体（OSRP / OSRP-Lag / BSRP-Lag），在 S...
34. [Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)](#think2drive) (ECCV 2024 2024) — 首个用于自动驾驶的 model-based RL 方法，基于 DreamerV3 在潜空间中进行 '思考'（想象 rollout），将世界模型作为神经模拟器训练...
35. [V-Max: A Reinforcement Learning Framework for Autonomous Driving](#v-max) (RLC 2025 (Reinforcement Learning Conference) / Reinforcement Learning Journal, vol. 6, pp. 2427-2451 2025) — 构建首个基于 Waymax 的开放 RL 研究框架 V-Max，集成观测/奖励函数、多种 transformer 编码器、完整训练流水线（SAC/PPO/BC）...
36. [VLM-SAFE: Vision-Language Model-Guided Safety-Aware Reinforcement Learning with World Models for Autonomous Driving](#vl-safe) (arXiv 2025) — 首个将 VLM 引导的语义安全信号与世界模型结合的离线安全 RL 框架，提出 observe-imagine-evaluate-act 认知循环：CLIP 为每...
37. [VLM-RL: A Unified Vision Language Models and Reinforcement Learning Framework for Safe Autonomous Driving](#vlm-rl) (Transportation Research Part C: Emerging Technologies 2025) — 提出首个将视觉语言模型（VLM）与强化学习统一用于 CARLA 端到端驾驶策略学习的框架 VLM-RL。核心创新为对比语言目标（CLG）即奖励范式：利用正向和负...

---

## 1. AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning {#autovla}

### 论文基本信息

- **title**: AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning
- **authors**:   - Zewei Zhou
  - Tianhui Cai
  - Seth Z. Zhao
  - Yun Zhang
  - Zhiyu Huang
  - Bolei Zhou
  - Jiaqi Ma
- **year**: 2025
- **venue**: NeurIPS 2025
- **venue_tier**: tier_1
- **arxiv_id**: 2506.13757
- **doi**: https://doi.org/10.48550/arXiv.2506.13757
- **url**: https://arxiv.org/abs/2506.13757
- **code_repo**: https://github.com/ucla-mobility/AutoVLA
- **project_page**: https://autovla.github.io/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶 (urban driving)，端到端轨迹规划与语义推理
- **key_contribution**: 提出 AutoVLA，一个统一推理与动作生成的 VLA 模型。(1) 将连续轨迹离散化为 2048 个物理可行动作 token，直接集成到语言模型中；(2) 通过监督微调实现双模态思维（快思考/慢思考）；(3) 使用 GRPO 强化微调在保持规划性能的同时减少不必要推理，实现 PDMS 提升 10.6% 及推理时间缩减 66.8%。
- **research_question**: 如何在单一自回归模型中统一语义推理与轨迹规划，并通过强化学习自适应地选择推理深度以平衡性能与效率？

### 方法概述

- **learning_paradigm**: hybrid (IL + RL)
- **modality**: multi-modal (camera + language)
- **method_summary**: AutoVLA 基于 Qwen2.5-VL-3B 构建，将多视角 RGB 图像（前/前左/前右三个相机，每个 4 帧 @2Hz）和语言指令作为输入。方法核心是动作 token 化：使用 K-Disk 聚类从 Waymo 运动数据集中提取 2048 个离散动作 token，每个 token 编码 (Δx, Δy, Δθ) 表示 0.5 秒车辆运动，规划 5 秒时域需 10 个顺序 token。训练分两阶段：(1) SFT 阶段在 nuPlan+Waymo 数据上训练双思考模式（快思考仅输出轨迹，慢思考附带 CoT 推理），CoT 样本损失加权 λ_cot=40；(2) RFT 阶段使用 GRPO 优化，采样组大小 G=6，reward 函数 r = r_Driving - λ_r·r_CoT，其中 r_Driving 为 PDMS/ADE，r_CoT 为推理长度惩罚，通过 LoRA 微调 6000 步。

### 评估与结果

- **dataset**: nuPlan NAVSIM, nuScenes, Waymo End-to-End, CARLA Bench2Drive
- **metrics**: nuPlan NAVSIM: PDMS 89.11 (post-RFT one-shot), 92.12 (Best-of-N); Collision 98.41, Area 95.64, Direction 95.40, Progress 81.87, TTC 98.04, Comfort 99.94 (Table 1)。CARLA Bench2Drive: Driving Score 78.84, Success Rate 57.73%, Efficiency 146.93, Comfortness 39.33 (Table 2)。Waymo E2E: RFS Overall 和 ADE 指标高排名，RFS Spotlight 最高分。物理动作 token vs 文本路点: PDM Score 80.54 vs 59.24, Avg L2 0.86m vs 1.29m (Table 3)。
- **baselines**: TransFuser (PDMS 83.88), DRAMA (86.87), Hydra-MDP (91.26), Centaur (92.10), TrajHF (93.95), TCP-traj, DriveAdapter (DS 64.22), UniAD-Base, VAD, Orion (DS 77.74), Ego Status MLP

### 可复现性

- **code_available**: partial
- **limitations**: 虽然模型接近实时推理 (1 Hz)，但高度依赖 GPU，需要大量显存和计算资源。未来工作将聚焦于实时应用，通过模型量化等方法优化推理效率以实现实时部署。模型权重和数据集尚未完全公开发布。

### RL 方法特化

- **rl_paradigm**: online RL (GRPO 强化微调，基于采样的策略优化)
- **policy_type**: 基于 VLM 的自回归策略 (Qwen2.5-VL-3B + LoRA)，输出离散动作 token
- **reward_design**: 混合: 手工设计的驾驶性能 reward + 推理长度惩罚。r = r_Driving - λ_r·r_CoT。r_Driving 在 nuPlan 上为 PDMS (Predictive Driver Model Score)，在 Waymo 上为 ADE (Average Displacement Error)。r_CoT 为 CoT 推理长度惩罚，鼓励在简单场景中使用快思考模式。
- **reward_components**: 两个分量：(1) r_Driving — 驾驶性能评估，包含碰撞、区域合规、方向、进度、TTC、舒适性等子指标的综合分数 (PDMS) 或轨迹精度 (ADE)；(2) r_CoT — 推理效率惩罚，惩罚不必要的长推理链。
- **reward_conflict_handling**: 加权求和: r = r_Driving - λ_r·r_CoT，通过 λ_r 平衡驾驶性能与推理效率
- **curriculum_design**: 未明确提及课程学习设计
- **exploration_strategy**: GRPO 组采样: 每个查询采样 G=6 个候选输出，通过组内相对优势归一化 (group-relative advantage normalization) 进行策略更新，KL 散度正则化 (β=0.04) 约束与参考策略的偏离

### 驾驶特化

- **action_space**: 离散动作 token (2048 个 K-Disk 聚类中心)，每个 token 编码 (Δx, Δy, Δθ) 表示 0.5 秒运动增量，10 个顺序 token 构成 5 秒规划轨迹
- **observation_space**: raw sensor: 多视角 RGB 相机 (前/前左/前右，3 个视角)，每视角 4 帧 @2Hz；自车状态 (速度、加速度、历史动作)；高层级导航指令 (语言)
- **expert_data_source**: human driving (nuPlan 45.6k 样本 + Waymo E2E 7.2k 样本)，CoT 推理标注由 Qwen2.5-VL-72B 生成
- **simulator_or_real_world**: 混合: nuPlan (real-world 数据 open-loop), nuScenes (real-world 数据), Waymo (real-world 数据), CARLA Bench2Drive (模拟器 closed-loop)

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 78.84 (CARLA Bench2Drive, Table 2)
- **collision_rate**: nuPlan NAVSIM post-RFT Collision Score 98.41 (越高越好, Table 1); CARLA 未单独报告碰撞率
- **long_horizon_planning**: yes (5 秒规划时域, 10 个动作 token)

### 规划特化

- **planning_paradigm**: end-to-end
- **input_representation**: language + sensor (多视角 RGB + 语言导航指令 + 自车状态)
- **output_representation**: trajectory (离散动作 token 序列解码为连续轨迹)
- **action_space**: 离散动作 token (2048 个 K-Disk 聚类中心)，每个 token 编码 (Δx, Δy, Δθ) 表示 0.5 秒运动增量，10 个顺序 token 构成 5 秒规划轨迹
- **safety_mechanism**: none (论文未提及显式安全机制)
- **interpretability**: language explanation (CoT 慢思考模式输出包含环境分析、目标识别、意图预测、决策过程的文本推理链；人工评估 88.8% 准确率)
- **simulator_or_real_world**: 混合: nuPlan (real-world 数据 open-loop), nuScenes (real-world 数据), Waymo (real-world 数据), CARLA Bench2Drive (模拟器 closed-loop)
- **closed_loop_eval**: yes
- **driving_score**: 78.84 (CARLA Bench2Drive, Table 2)
- **collision_rate**: nuPlan NAVSIM post-RFT Collision Score 98.41 (越高越好, Table 1); CARLA 未单独报告碰撞率

### 世界模型特化

- **model_type**: 不适用 — AutoVLA 不包含世界模型组件
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用
- **controllability**: 不适用
- **downstream_use**: 不适用
- **fidelity_metrics**: 不适用
- **architecture**: 不适用
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: BC (行为克隆, SFT 阶段)
- **expert_data_source**: human driving (nuPlan 45.6k 样本 + Waymo E2E 7.2k 样本)，CoT 推理标注由 Qwen2.5-VL-72B 生成
- **distribution_shift_handling**: GRPO 强化微调在 SFT 基础上进行在线策略优化，部分缓解分布偏移
- **policy_architecture**: Transformer (Qwen2.5-VL-3B, 自回归语言模型扩展动作 token)
- **temporal_modeling**: history stacking (每视角 4 帧 @2Hz, 即 2 秒历史)

### Reward 设计深度

- **reward_type**: hybrid
- **reward_granularity**: dense
- **reward_aggregation**: weighted-sum
- **reward_source**: hand-crafted
- **reward_space**: observation-space
- **reward_automation_level**: fully-manual
- **reward_robustness**: 不适用

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: Qwen2.5-VL-3B (VLA 骨干)
- **vlm_inference_mode**: runtime

### 其他信息

- **paper_info**:   - **title**: AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning
  - **authors**: ['Zewei Zhou', 'Tianhui Cai', 'Seth Z. Zhao', 'Yun Zhang', 'Zhiyu Huang', 'Bolei Zhou', 'Jiaqi Ma']
  - **year**: 2025
  - **venue**: NeurIPS 2025
  - **venue_tier**: tier_1
  - **arxiv_id**: 2506.13757
  - **doi**: https://doi.org/10.48550/arXiv.2506.13757
  - **url**: https://arxiv.org/abs/2506.13757
  - **code_repo**: https://github.com/ucla-mobility/AutoVLA
  - **project_page**: https://autovla.github.io/
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 城市自动驾驶 (urban driving)，端到端轨迹规划与语义推理
  - **key_contribution**: 提出 AutoVLA，一个统一推理与动作生成的 VLA 模型。(1) 将连续轨迹离散化为 2048 个物理可行动作 token，直接集成到语言模型中；(2) 通过监督微调实现双模态思维（快思考/慢思考）；(3) 使用 GRPO 强化微调在保持规划性能的同时减少不必要推理，实现 PDMS 提升 10.6% 及推理时间缩减 66.8%。
  - **research_question**: 如何在单一自回归模型中统一语义推理与轨迹规划，并通过强化学习自适应地选择推理深度以平衡性能与效率？
- **method_overview**:   - **learning_paradigm**: hybrid (IL + RL)
  - **modality**: multi-modal (camera + language)
  - **method_summary**: AutoVLA 基于 Qwen2.5-VL-3B 构建，将多视角 RGB 图像（前/前左/前右三个相机，每个 4 帧 @2Hz）和语言指令作为输入。方法核心是动作 token 化：使用 K-Disk 聚类从 Waymo 运动数据集中提取 2048 个离散动作 token，每个 token 编码 (Δx, Δy, Δθ) 表示 0.5 秒车辆运动，规划 5 秒时域需 10 个顺序 token。训练分两阶段：(1) SFT 阶段在 nuPlan+Waymo 数据上训练双思考模式（快思考仅输出轨迹，慢思考附带 CoT 推理），CoT 样本损失加权 λ_cot=40；(2) RFT 阶段使用 GRPO 优化，采样组大小 G=6，reward 函数 r = r_Driving - λ_r·r_CoT，其中 r_Driving 为 PDMS/ADE，r_CoT 为推理长度惩罚，通过 LoRA 微调 6000 步。
- **evaluation**:   - **dataset**: nuPlan NAVSIM, nuScenes, Waymo End-to-End, CARLA Bench2Drive
  - **metrics**: nuPlan NAVSIM: PDMS 89.11 (post-RFT one-shot), 92.12 (Best-of-N); Collision 98.41, Area 95.64, Direction 95.40, Progress 81.87, TTC 98.04, Comfort 99.94 (Table 1)。CARLA Bench2Drive: Driving Score 78.84, Success Rate 57.73%, Efficiency 146.93, Comfortness 39.33 (Table 2)。Waymo E2E: RFS Overall 和 ADE 指标高排名，RFS Spotlight 最高分。物理动作 token vs 文本路点: PDM Score 80.54 vs 59.24, Avg L2 0.86m vs 1.29m (Table 3)。
  - **baselines**: TransFuser (PDMS 83.88), DRAMA (86.87), Hydra-MDP (91.26), Centaur (92.10), TrajHF (93.95), TCP-traj, DriveAdapter (DS 64.22), UniAD-Base, VAD, Orion (DS 77.74), Ego Status MLP
- **可复现性**:   - **code_available**: partial
  - **limitations**: 虽然模型接近实时推理 (1 Hz)，但高度依赖 GPU，需要大量显存和计算资源。未来工作将聚焦于实时应用，通过模型量化等方法优化推理效率以实现实时部署。模型权重和数据集尚未完全公开发布。
- **rl_method**:   - **rl_paradigm**: online RL (GRPO 强化微调，基于采样的策略优化)
  - **policy_type**: 基于 VLM 的自回归策略 (Qwen2.5-VL-3B + LoRA)，输出离散动作 token
  - **reward_design**: 混合: 手工设计的驾驶性能 reward + 推理长度惩罚。r = r_Driving - λ_r·r_CoT。r_Driving 在 nuPlan 上为 PDMS (Predictive Driver Model Score)，在 Waymo 上为 ADE (Average Displacement Error)。r_CoT 为 CoT 推理长度惩罚，鼓励在简单场景中使用快思考模式。
  - **reward_components**: 两个分量：(1) r_Driving — 驾驶性能评估，包含碰撞、区域合规、方向、进度、TTC、舒适性等子指标的综合分数 (PDMS) 或轨迹精度 (ADE)；(2) r_CoT — 推理效率惩罚，惩罚不必要的长推理链。
  - **reward_conflict_handling**: 加权求和: r = r_Driving - λ_r·r_CoT，通过 λ_r 平衡驾驶性能与推理效率
  - **curriculum_design**: 未明确提及课程学习设计
  - **exploration_strategy**: GRPO 组采样: 每个查询采样 G=6 个候选输出，通过组内相对优势归一化 (group-relative advantage normalization) 进行策略更新，KL 散度正则化 (β=0.04) 约束与参考策略的偏离
- **driving_specific**:   - **action_space**: 离散动作 token (2048 个 K-Disk 聚类中心)，每个 token 编码 (Δx, Δy, Δθ) 表示 0.5 秒运动增量，10 个顺序 token 构成 5 秒规划轨迹
  - **observation_space**: raw sensor: 多视角 RGB 相机 (前/前左/前右，3 个视角)，每视角 4 帧 @2Hz；自车状态 (速度、加速度、历史动作)；高层级导航指令 (语言)
  - **expert_data_source**: human driving (nuPlan 45.6k 样本 + Waymo E2E 7.2k 样本)，CoT 推理标注由 Qwen2.5-VL-72B 生成
  - **simulator_or_real_world**: 混合: nuPlan (real-world 数据 open-loop), nuScenes (real-world 数据), Waymo (real-world 数据), CARLA Bench2Drive (模拟器 closed-loop)
- **driving_metrics**:   - **closed_loop_eval**: yes
  - **driving_score**: 78.84 (CARLA Bench2Drive, Table 2)
  - **route_completion**: 未单独报告 (CARLA 报告 Success Rate 57.73%)
  - **collision_rate**: nuPlan NAVSIM post-RFT Collision Score 98.41 (越高越好, Table 1); CARLA 未单独报告碰撞率
  - **intervention_rate**: 未提及
  - **long_horizon_planning**: yes (5 秒规划时域, 10 个动作 token)
- **planning_specific**:   - **planning_paradigm**: end-to-end
  - **input_representation**: language + sensor (多视角 RGB + 语言导航指令 + 自车状态)
  - **output_representation**: trajectory (离散动作 token 序列解码为连续轨迹)
  - **action_space**: 离散动作 token (2048 类)，每个代表 0.5 秒运动增量 (Δx, Δy, Δθ)
  - **safety_mechanism**: none (论文未提及显式安全机制)
  - **interpretability**: language explanation (CoT 慢思考模式输出包含环境分析、目标识别、意图预测、决策过程的文本推理链；人工评估 88.8% 准确率)
  - **simulator_or_real_world**: 混合: nuPlan/nuScenes/Waymo (real-world open-loop) + CARLA (模拟器 closed-loop)
  - **closed_loop_eval**: yes
  - **driving_score**: 78.84 (CARLA Bench2Drive, Table 2)
  - **route_completion**: 未单独报告
  - **collision_rate**: Collision Score 98.41 (nuPlan NAVSIM post-RFT, Table 1)
- **world_model_specific**:   - **model_type**: 不适用 — AutoVLA 不包含世界模型组件
  - **generation_modality**: 不适用
  - **conditioning**: 不适用
  - **rollout_horizon**: 不适用
  - **controllability**: 不适用
  - **downstream_use**: 不适用
  - **fidelity_metrics**: 不适用
  - **architecture**: 不适用
  - **temporal_consistency**: 不适用
- **il_method**:   - **il_paradigm**: BC (行为克隆, SFT 阶段)
  - **expert_data_source**: human (nuPlan 真实驾驶日志) + mixed (Waymo 数据 + Qwen2.5-VL-72B 生成 CoT 标注)
  - **distribution_shift_handling**: GRPO 强化微调在 SFT 基础上进行在线策略优化，部分缓解分布偏移
  - **policy_architecture**: Transformer (Qwen2.5-VL-3B, 自回归语言模型扩展动作 token)
  - **temporal_modeling**: history stacking (每视角 4 帧 @2Hz, 即 2 秒历史)

### 参考来源

- https://arxiv.org/abs/2506.13757
- https://arxiv.org/html/2506.13757v1
- https://autovla.github.io/
- https://github.com/ucla-mobility/AutoVLA


---

## 2. C-MORL: Multi-Objective Reinforcement Learning through Efficient Discovery of Pareto Front {#c-morl}

### 论文基本信息

- **title**: C-MORL: Multi-Objective Reinforcement Learning through Efficient Discovery of Pareto Front
- **authors**:   - Ruohong Liu
  - Yuxin Pan
  - Linjie Xu
  - Lei Song
  - Jiang Bian
  - Pengcheng You
  - Yize Chen
- **year**: 2025
- **venue**: ICLR 2025
- **venue_tier**: tier_1
- **arxiv_id**: 2410.02236
- **url**: https://openreview.net/forum?id=fDGPIuCdGi
- **code_repo**: https://github.com/RuohLiuq/C-MORL

### 研究定位

- **problem_type**: 方法论文
- **task**: 多目标强化学习中的 Pareto 前沿高效发现（离散控制、连续控制、建筑能源管理，支持最多 9 个目标）
- **key_contribution**: 提出 C-MORL 两阶段 Pareto 前沿发现算法，将约束优化与多目标 RL 无缝桥接。第一阶段并行训练策略集进行 Pareto 初始化，第二阶段通过约束优化步（最大化一个目标同时约束其余目标超过预设阈值）扩展 Pareto 前沿覆盖范围。时间复杂度 O(nKN) 相比 PG-MORL 的 O(KN^(n-2)) 实现线性扩展。
- **research_question**: 如何在高维状态和偏好空间下高效发现多目标 RL 的 Pareto 前沿，避免现有方法将偏好嵌入策略/价值函数导致的可扩展性瓶颈？

### 方法概述

- **learning_paradigm**: RL
- **modality**: 状态向量（state-based）
- **method_summary**: C-MORL 分两阶段工作。Pareto 初始化阶段：使用多目标策略梯度并行训练多个策略，每个策略针对固定偏好向量优化。Pareto 扩展阶段：通过拥挤距离度量（crowd-distance metric）识别 Pareto 前沿的稀疏区域，对选中策略施加约束优化——最大化第 l 个目标的期望回报，同时约束其余目标 G_i^π >= d_i。使用 Lagrangian 松弛求解（零对偶间隙保证，Theorem 4.5），提供两种实现变体：C-MORL-CPO（信赖域约束策略优化，KL 散度约束）和 C-MORL-IPO（内点法，对数屏障函数）。关键创新在于不将偏好维度嵌入策略/价值函数输入，从而避免随目标数增长的维度灾难。

### 评估与结果

- **dataset**: 离散环境：Fruit-Tree（6 目标）、MO-Lunar-Lander（4 目标）、Minecart（4 目标）；连续控制环境（基于 MuJoCo）：MO-Hopper-2d/3d、MO-Ant-2d/3d、MO-Humanoid-2d；建筑能源管理（基于 SustainGym）：Building-3d、Building-9d（9 目标）
- **metrics**: 三大核心指标——Hypervolume (HV)、Expected Utility (EU)、Sparsity (SP，越低越好)。代表性结果（来源：论文 Table 2/3）：MO-Hopper-2d HV=1.39±0.01(×10^5) vs 最佳基线 Q-Pensieve 1.26(×10^5) 提升 10%；MO-Ant-3d HV=4.09±0.13(×10^7) vs Q-Pensieve 3.82(×10^7) 提升 7%；Building-3d HV=1.15±0.00(×10^12) vs Q-Pensieve 1.00(×10^12) 提升 15%；Building-9d HV=7.93±0.07(×10^31) vs GPI-LS 7.28(×10^31) 提升 9%。EU：MO-Hopper-2d 2.56±0.02 vs PG-MORL 2.34。SP：MO-Hopper-3d 0.28±0.09 vs GPI-LS 0.74；Fruit-Tree 0.42±0.03 vs 基线 5.29-5.46。关键发现：PG-MORL 和 GPI-LS 在 Building-9d 任务上超过 100 小时时间限制未完成，C-MORL 在合理时间内完成。
- **baselines**: Envelope、CAPQL、Q-Pensieve、PG-MORL、GPI-LS，在 10 个环境共 30 个 benchmark 实例上评估

### 可复现性

- **code_available**: yes
- **limitations**: 作者指出在某些场景下长期局部极小值可能导致 Pareto 前沿恢复困难；稀疏性指标偶尔表现不理想——当算法仅发现相似解时 sparsity 可能亚优；方法假设每个局部极小值都是可行的（Assumption 4.2）；约束系数 β 和内点屏障参数 t 需要调优。

### RL 方法特化

- **rl_paradigm**: online RL（多目标强化学习 + 约束优化）
- **policy_type**: actor-critic（多目标策略梯度 + 约束策略优化 CPO/内点法 IPO）
- **reward_design**: multi-objective（多目标向量奖励，每个目标有独立回报 G_i）
- **reward_components**: 取决于具体环境——如 MO-Hopper 中包含速度和能量效率两个目标；Building 环境中最多 9 个目标（各区域温度控制与能耗）
- **reward_conflict_handling**: 约束优化方式（constrained）：最大化一个目标同时约束其余目标超过阈值 d_i，通过 Lagrangian 对偶求解。拥挤距离度量识别 Pareto 稀疏区域后定向扩展。
- **curriculum_design**: 两阶段渐进设计：第一阶段 Pareto 初始化（并行策略各自优化），第二阶段 Pareto 扩展（约束优化步逐步填充 Pareto 前沿空白）
- **exploration_strategy**: 标准策略梯度探索 + 拥挤距离引导的 Pareto 前沿稀疏区域定向搜索

### 驾驶特化

- **action_space**: 连续（MuJoCo 连续控制）/ 离散（Fruit-Tree、MO-Lunar-Lander）
- **observation_space**: 状态向量（标准 MuJoCo / Gymnasium 状态空间）
- **expert_data_source**: none（纯 RL 训练，无专家数据）
- **simulator_or_real_world**: MO-Gymnasium（MuJoCo 基础）+ SustainGym（Building 环境）

### 驾驶评测指标

- **closed_loop_eval**: yes（在线 RL 环境中闭环交互评估）
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end（RL 策略直接输出动作）
- **input_representation**: 状态向量
- **output_representation**: 连续/离散动作
- **action_space**: 连续（MuJoCo 连续控制）/ 离散（Fruit-Tree、MO-Lunar-Lander）
- **safety_mechanism**: 约束优化提供隐式安全保障（目标约束阈值 d_i）
- **interpretability**: Pareto 前沿可视化提供决策权衡的可解释性
- **simulator_or_real_world**: MO-Gymnasium（MuJoCo 基础）+ SustainGym（Building 环境）
- **closed_loop_eval**: yes（在线 RL 环境中闭环交互评估）

### 世界模型特化

- **model_type**: 不涉及世界模型
- **generation_modality**: 不涉及
- **conditioning**: 不涉及
- **downstream_use**: 不涉及
- **architecture**: 不涉及
- **temporal_consistency**: 未提及

### IL 方法特化

- **il_paradigm**: 不涉及 IL
- **expert_data_source**: none（纯 RL 训练，无专家数据）
- **distribution_shift_handling**: 不涉及
- **policy_architecture**: MLP（标准 actor-critic 网络架构，具体超参见论文 Appendix E.2）
- **temporal_modeling**: 未提及

### Reward 设计深度

- **reward_type**: rule-based（每个环境预定义的多目标向量奖励）
- **reward_granularity**: dense
- **reward_aggregation**: constrained（约束优化方式聚合多目标：最大化一目标、约束其余目标超过阈值）
- **reward_source**: hand-crafted（各环境内置的多目标奖励定义）
- **reward_space**: observation-space
- **reward_automation_level**: fully-manual（环境预定义奖励，方法本身不学习或生成奖励）
- **reward_robustness**: 论文未专门讨论奖励鲁棒性；方法聚焦于 Pareto 前沿发现效率

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: C-MORL: Multi-Objective Reinforcement Learning through Efficient Discovery of Pareto Front
  - **authors**: ['Ruohong Liu', 'Yuxin Pan', 'Linjie Xu', 'Lei Song', 'Jiang Bian', 'Pengcheng You', 'Yize Chen']
  - **year**: 2025
  - **venue**: ICLR 2025
  - **venue_tier**: tier_1
  - **arxiv_id**: 2410.02236
  - **doi**: None
  - **url**: https://openreview.net/forum?id=fDGPIuCdGi
  - **code_repo**: https://github.com/RuohLiuq/C-MORL
  - **project_page**: None
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 多目标强化学习中的 Pareto 前沿高效发现（离散控制、连续控制、建筑能源管理，支持最多 9 个目标）
  - **key_contribution**: 提出 C-MORL 两阶段 Pareto 前沿发现算法，将约束优化与多目标 RL 无缝桥接。第一阶段并行训练策略集进行 Pareto 初始化，第二阶段通过约束优化步（最大化一个目标同时约束其余目标超过预设阈值）扩展 Pareto 前沿覆盖范围。时间复杂度 O(nKN) 相比 PG-MORL 的 O(KN^(n-2)) 实现线性扩展。
  - **research_question**: 如何在高维状态和偏好空间下高效发现多目标 RL 的 Pareto 前沿，避免现有方法将偏好嵌入策略/价值函数导致的可扩展性瓶颈？
- **method_overview**:   - **learning_paradigm**: RL
  - **modality**: 状态向量（state-based）
  - **method_summary**: C-MORL 分两阶段工作。Pareto 初始化阶段：使用多目标策略梯度并行训练多个策略，每个策略针对固定偏好向量优化。Pareto 扩展阶段：通过拥挤距离度量（crowd-distance metric）识别 Pareto 前沿的稀疏区域，对选中策略施加约束优化——最大化第 l 个目标的期望回报，同时约束其余目标 G_i^π >= d_i。使用 Lagrangian 松弛求解（零对偶间隙保证，Theorem 4.5），提供两种实现变体：C-MORL-CPO（信赖域约束策略优化，KL 散度约束）和 C-MORL-IPO（内点法，对数屏障函数）。关键创新在于不将偏好维度嵌入策略/价值函数输入，从而避免随目标数增长的维度灾难。
- **evaluation**:   - **dataset**: 离散环境：Fruit-Tree（6 目标）、MO-Lunar-Lander（4 目标）、Minecart（4 目标）；连续控制环境（基于 MuJoCo）：MO-Hopper-2d/3d、MO-Ant-2d/3d、MO-Humanoid-2d；建筑能源管理（基于 SustainGym）：Building-3d、Building-9d（9 目标）
  - **metrics**: 三大核心指标——Hypervolume (HV)、Expected Utility (EU)、Sparsity (SP，越低越好)。代表性结果（来源：论文 Table 2/3）：MO-Hopper-2d HV=1.39±0.01(×10^5) vs 最佳基线 Q-Pensieve 1.26(×10^5) 提升 10%；MO-Ant-3d HV=4.09±0.13(×10^7) vs Q-Pensieve 3.82(×10^7) 提升 7%；Building-3d HV=1.15±0.00(×10^12) vs Q-Pensieve 1.00(×10^12) 提升 15%；Building-9d HV=7.93±0.07(×10^31) vs GPI-LS 7.28(×10^31) 提升 9%。EU：MO-Hopper-2d 2.56±0.02 vs PG-MORL 2.34。SP：MO-Hopper-3d 0.28±0.09 vs GPI-LS 0.74；Fruit-Tree 0.42±0.03 vs 基线 5.29-5.46。关键发现：PG-MORL 和 GPI-LS 在 Building-9d 任务上超过 100 小时时间限制未完成，C-MORL 在合理时间内完成。
  - **baselines**: Envelope、CAPQL、Q-Pensieve、PG-MORL、GPI-LS，在 10 个环境共 30 个 benchmark 实例上评估
- **可复现性**:   - **code_available**: yes
  - **limitations**: 作者指出在某些场景下长期局部极小值可能导致 Pareto 前沿恢复困难；稀疏性指标偶尔表现不理想——当算法仅发现相似解时 sparsity 可能亚优；方法假设每个局部极小值都是可行的（Assumption 4.2）；约束系数 β 和内点屏障参数 t 需要调优。
- **rl_method**:   - **rl_paradigm**: online RL（多目标强化学习 + 约束优化）
  - **policy_type**: actor-critic（多目标策略梯度 + 约束策略优化 CPO/内点法 IPO）
  - **reward_design**: multi-objective（多目标向量奖励，每个目标有独立回报 G_i）
  - **reward_components**: 取决于具体环境——如 MO-Hopper 中包含速度和能量效率两个目标；Building 环境中最多 9 个目标（各区域温度控制与能耗）
  - **reward_conflict_handling**: 约束优化方式（constrained）：最大化一个目标同时约束其余目标超过阈值 d_i，通过 Lagrangian 对偶求解。拥挤距离度量识别 Pareto 稀疏区域后定向扩展。
  - **curriculum_design**: 两阶段渐进设计：第一阶段 Pareto 初始化（并行策略各自优化），第二阶段 Pareto 扩展（约束优化步逐步填充 Pareto 前沿空白）
  - **exploration_strategy**: 标准策略梯度探索 + 拥挤距离引导的 Pareto 前沿稀疏区域定向搜索
- **driving_specific**:   - **action_space**: 连续（MuJoCo 连续控制）/ 离散（Fruit-Tree、MO-Lunar-Lander）
  - **observation_space**: 状态向量（标准 MuJoCo / Gymnasium 状态空间）
  - **expert_data_source**: none（纯 RL 训练，无专家数据）
  - **simulator_or_real_world**: MO-Gymnasium（MuJoCo 基础）+ SustainGym（Building 环境）
  - **closed_loop_eval**: yes（在线 RL 环境中闭环交互评估）
  - **driving_score**: None
  - **route_completion**: None
  - **collision_rate**: None
  - **intervention_rate**: None
  - **long_horizon_planning**: 未提及
- **planning_specific**:   - **planning_paradigm**: end-to-end（RL 策略直接输出动作）
  - **input_representation**: 状态向量
  - **output_representation**: 连续/离散动作
  - **action_space**: 连续（MuJoCo）/ 离散（Gymnasium）
  - **safety_mechanism**: 约束优化提供隐式安全保障（目标约束阈值 d_i）
  - **interpretability**: Pareto 前沿可视化提供决策权衡的可解释性
  - **simulator_or_real_world**: MO-Gymnasium + SustainGym
  - **closed_loop_eval**: yes
  - **driving_score**: None
  - **route_completion**: None
  - **collision_rate**: None
- **world_model_specific**:   - **model_type**: 不涉及世界模型
  - **generation_modality**: 不涉及
  - **conditioning**: 不涉及
  - **rollout_horizon**: None
  - **controllability**: None
  - **downstream_use**: 不涉及
  - **fidelity_metrics**: None
  - **architecture**: 不涉及
  - **temporal_consistency**: 未提及
- **il_method**:   - **il_paradigm**: 不涉及 IL
  - **expert_data_source**: none
  - **distribution_shift_handling**: 不涉及
  - **policy_architecture**: MLP（标准 actor-critic 网络架构，具体超参见论文 Appendix E.2）
  - **temporal_modeling**: 未提及

### 参考来源

- https://arxiv.org/abs/2410.02236
- https://arxiv.org/html/2410.02236v1
- https://openreview.net/forum?id=fDGPIuCdGi
- https://proceedings.iclr.cc/paper_files/paper/2025/file/adb77ecc8ba1c2d3135c86a46b8f2496-Paper-Conference.pdf
- https://github.com/RuohLiuq/C-MORL


---

## 3. CaRL: Learning Scalable Planning Policies with Simple Rewards {#carl}

### 论文基本信息

- **title**: CaRL: Learning Scalable Planning Policies with Simple Rewards
- **authors**: Bernhard Jaeger, Daniel Dauner, Jens Beißwenger, Simon Gerstenecker, Kashyap Chitta, Andreas Geiger
- **year**: 2025
- **venue**: CoRL 2025 (Conference on Robot Learning)
- **venue_tier**: tier_1
- **arxiv_id**: 2504.17838
- **url**: https://arxiv.org/abs/2504.17838
- **code_repo**: https://github.com/autonomousvision/CaRL
- **project_page**: https://research.nvidia.com/labs/avg/publication/jaeger.dauner.etal.corl2025/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶规划 (urban driving planning)
- **key_contribution**: 发现 PPO 在使用复杂多分量加权奖励时无法随 mini-batch 增大而扩展；提出基于单一路线完成率 (route completion) 的简洁奖励设计，辅以违规乘性惩罚和终止机制；在 CARLA 和 nuPlan 上将 PPO 扩展至 3-5 亿样本规模，达到学习方法的 SOTA。
- **research_question**: 如何设计一种简洁的奖励函数，使 PPO 能够随 mini-batch 大小和样本量的增加而持续提升性能，从而实现可扩展的自动驾驶规划？

### 方法概述

- **learning_paradigm**: RL
- **modality**: camera（BEV 语义分割）/ vectorized scene（nuPlan）
- **method_summary**: CaRL 提出一种基于路线完成率 (route completion) 的简洁奖励设计。核心奖励公式为 r_t = RC_t × ∏p_t - T，其中 RC_t 为当前步的路线完成增量，p_t∈[0,1] 为软惩罚因子（对超速、舒适性违规等进行乘性折减），T 为终止惩罚（碰撞或闯红灯时 T=1）。论文证明传统复杂加权奖励在 mini-batch 增大时 PPO 无法优化（从 34 DS 降至 2 DS），而简洁奖励反而随 mini-batch 增大而提升（从 21 DS 增至 38 DS）。通过分布式 DD-PPO 训练，CaRL 在 CARLA 上扩展至 3 亿样本、nuPlan 上扩展至 5 亿样本，使用 8×A100 GPU 约训练一周。

### 评估与结果

- **dataset**: CARLA longest6 v2 (36 条路线, 7 类场景); nuPlan Val14 (1118 个模拟)
- **metrics**: CARLA longest6 v2: Driving Score (DS) = 64±2, Route Completion (RC) = 82±1, 行人碰撞 0.01/km, 车辆碰撞 0.36/km, 推理延迟 8ms (Table 5); nuPlan Val14: NR-CLS = 91.3, NR-Collision = 97.4, NR-RC = 94.4, R-CLS = 90.6, R-Collision = 97.1, R-RC = 91.3, 推理延迟 14ms (Table 6); 扩展性: 10M/batch=1024 → 31±7 DS, 300M/batch=16384 → 64±2 DS (Table 4)
- **baselines**: CARLA: Roach (RL, 22±14 DS), Think2Drive (RL+世界模型, 7±1 DS), PlanT (IL, 62±2 DS), PDM-Lite (规则, 73 DS); nuPlan: PDM-Closed (规则, 92.8 NR-CLS), PLUTO (IL+规则), PlanTF (IL, 84.6 NR-CLS), Diffusion Planner (IL, 89.6 NR-CLS), Log Replay (人类)

### 可复现性

- **code_available**: yes
- **limitations**: 仅测试中速城市场景（最高 80 km/h），未涉及高速公路；仅训练 longest6 v2 的 7 种场景类型；舒适性指标需基于人类数据设定边界；存在高速公路出口遗漏和追尾碰撞失败模式；奖励不编码到达目标的速度偏好（不鼓励更快完成）；未验证 Sim2Real 迁移；奖励提供的局部引导比复杂奖励少

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: PPO (Beta 分布输出)
- **reward_design**: 手工设计 (简洁单一目标)
- **reward_components**: 路线完成率 (route completion) 为唯一正向奖励；违规处理分两类：硬惩罚（碰撞/闯红灯 → 终止 episode 并扣除 T=1）和软惩罚（超速/舒适性违规 → 乘性折减因子 p_t∈[0,1]）；nuPlan 额外加入存活奖励 (survival bonus) 以激励路线完成后继续避免违规
- **reward_conflict_handling**: single（单一目标设计，无多目标冲突问题）：正向奖励仅有路线完成率一项，违规通过乘性折减和终止机制处理，避免了多分量加权求和的冲突
- **curriculum_design**: 未提及显式课程学习；但通过扩大 mini-batch 和样本量实现隐式的性能提升
- **exploration_strategy**: PPO 默认的 on-policy 探索（Beta 分布参数化动作），未使用额外探索机制

### 驾驶特化

- **action_space**: 连续 (Beta 分布参数化: 输出 α, β 值控制连续动作)
- **observation_space**: CARLA: BEV 语义分割 + 车辆测量值 (速度、位置等)，使用 6 层 CNN + 2 层 MLP; nuPlan: vectorized scene (智能体、地图元素的向量化表示)
- **expert_data_source**: none（纯 RL 训练，不使用专家数据；但训练阶段使用 ground truth 感知输入即特权规划）
- **simulator_or_real_world**: CARLA 0.9.15 / nuPlan

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: CARLA longest6 v2: 64±2 DS (Table 5)
- **route_completion**: CARLA: 82±1 RC (Table 5); nuPlan NR-RC: 94.4, R-RC: 91.3 (Table 6)
- **collision_rate**: CARLA: 行人碰撞 0.01/km, 车辆碰撞 0.36/km (Table 5); nuPlan NR-Collision: 97.4 (无碰撞率), R-Collision: 97.1 (Table 6)
- **intervention_rate**: 未提及
- **long_horizon_planning**: yes（CARLA longest6 v2 路线长度 1-2km，每条路线含 5-21 个场景）

### 规划特化

- **planning_paradigm**: end-to-end (RL 直接从观测到动作)
- **input_representation**: CARLA: BEV 语义分割; nuPlan: vectorized scene
- **output_representation**: 连续控制指令 (Beta 分布参数化)
- **action_space**: 连续 (Beta 分布参数化: 输出 α, β 值控制连续动作)
- **safety_mechanism**: rule-based fallback（违规终止 episode + 乘性惩罚机制；但无显式安全护盾）
- **interpretability**: none（未提供注意力图或语言解释等可解释性机制）
- **simulator_or_real_world**: CARLA 0.9.15 / nuPlan
- **closed_loop_eval**: yes
- **driving_score**: CARLA longest6 v2: 64±2 DS (Table 5)
- **route_completion**: CARLA: 82±1 RC (Table 5); nuPlan NR-RC: 94.4, R-RC: 91.3 (Table 6)
- **collision_rate**: CARLA: 行人碰撞 0.01/km, 车辆碰撞 0.36/km (Table 5); nuPlan NR-Collision: 97.4 (无碰撞率), R-Collision: 97.1 (Table 6)

### 世界模型特化

- **model_type**: 不适用（非世界模型论文）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用
- **controllability**: 不适用
- **downstream_use**: 不适用
- **fidelity_metrics**: 不适用
- **architecture**: 不适用
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: 不适用（纯 RL 方法）
- **expert_data_source**: none（纯 RL 训练，不使用专家数据；但训练阶段使用 ground truth 感知输入即特权规划）
- **distribution_shift_handling**: 不适用（RL 无分布偏移问题）
- **policy_architecture**: CNN (6层卷积) + MLP (2层)，共 2M 参数；使用 LayerNorm + ReLU
- **temporal_modeling**: 未提及显式时序建模

### Reward 设计深度

- **reward_type**: rule-based
- **reward_granularity**: dense（每步计算路线完成增量）
- **reward_aggregation**: multiplicative（正向路线完成率 × 软惩罚因子乘积 - 终止惩罚）
- **reward_source**: hand-crafted
- **reward_space**: observation-space
- **reward_automation_level**: fully-manual
- **reward_robustness**: reward-hacking-mitigation（论文明确指出：奖励总量有限（仅 100% RC 可收集），全局最优与评测指标全局最优一致，从而降低 reward hacking 风险；简洁设计避免了复杂加权奖励的优化失败问题）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **expert_data_source_il**: 不适用

### 参考来源

- https://arxiv.org/abs/2504.17838
- https://arxiv.org/html/2504.17838v1
- https://github.com/autonomousvision/CaRL
- https://research.nvidia.com/labs/avg/publication/jaeger.dauner.etal.corl2025/
- https://proceedings.mlr.press/v305/jaeger25a.html


---

## 4. CIMRL: Combining IMitation and Reinforcement Learning for Safe Autonomous Driving {#cimrl}

### 论文基本信息

- **title**: CIMRL: Combining IMitation and Reinforcement Learning for Safe Autonomous Driving
- **authors**:   - Jonathan Booher
  - Khashayar Rohanimanesh
  - Junhong Xu
  - Vladislav Isenbaev
  - Ashwin Balakrishna
  - Ishan Gupta
  - Wei Liu
  - Aleksandr Petiushko
- **year**: 2024
- **venue**: CVPR 2024 Workshop on Data-Driven Autonomous Driving Simulation (DDASD)
- **venue_tier**: tier_3
- **arxiv_id**: 2406.08878
- **url**: https://arxiv.org/abs/2406.08878
- **project_page**: https://www.nuro.ai/blog/cimrl-combining-imitation-reinforcement-learning-for-safe-autonomous-driving

### 研究定位

- **problem_type**: 方法论文 / 系统论文
- **task**: 城市自动驾驶（urban driving），含交叉路口、T 型路口等复杂场景
- **key_contribution**: 提出基于 Recovery-RL 的约束安全 RL 框架 CIMRL，同时训练任务策略和恢复策略（recovery policy），在安全状态下最大化任务奖励、在危险状态下切换至风险最小化策略。在 Waymax 仿真器上超越纯 RL 和纯 IL 基线，并成功部署到 Nuro 实车自动驾驶车队，是少数实现 sim-to-real 迁移的 IL+RL 混合方法。
- **research_question**: 如何结合模仿学习的数据先验和强化学习的在线优化能力，在无需大量 reward 工程的前提下训练出安全且高效的自动驾驶策略？

### 方法概述

- **learning_paradigm**: hybrid（IL + RL 混合）
- **modality**: multi-modal（轨迹历史 + 高精地图 + 运动规划方案）
- **method_summary**: CIMRL 将自动驾驶建模为约束 MDP（CMDP），引入独立折扣因子的任务目标和风险目标。核心架构包含四个网络：任务策略 π_task、恢复策略 π_recov、任务 critic Q_task 和风险 critic Q_risk。安全区域 Ω 定义为存在至少一个动作使风险 Q 值低于阈值 ε_risk 的状态集合。在安全状态下执行任务策略（最大化路线进度），在不安全状态下切换至恢复策略（最小化风险严重度）。创新点包括：(1) 抑制型任务 Q 值 Q_task↓ = Q_task / f(Q_risk)，使任务价值自适应地被风险估计抑制；(2) 使用 Tree Backup 算法（N 步 off-policy 方法）解决稀疏风险反馈的信用分配问题；(3) 动作空间为运动生成器（Motion Generator）输出的 N 条候选轨迹的离散选择。

### 评估与结果

- **dataset**: Waymo Open Motion Dataset（通过 Waymax 仿真器进行闭环评估）+ Nuro 内部实车数据集（30k 场景）
- **metrics**: Waymax 仿真结果（论文 Table I）：CIMRL 碰撞率 16.76%、off-road 率 21.65%、Log ADE 1.62m；对比 SAC 碰撞率 18.03%、off-road 率 24.73%。实车结果（论文 Table II）：CIMRL(BC+Heuristics) 碰撞率降低 87.64%（相对 BC baseline）、卡住率降低 16.98%。
- **baselines**:   - MTR（Motion Transformer，最高概率选择）
  - MTR（概率分布采样）
  - SAC（Soft Actor-Critic，纯 RL）
  - BC（Behavior Cloning，纯模仿学习）

### 可复现性

- **code_available**: no（Nuro 内部系统，未公开代码）
- **limitations**: 1. MTR 运动生成器的轨迹平滑性问题导致噪声 yaw 信号；2. 开环与闭环性能存在差距（MTR 初始目标点旋转到自车坐标系后随时间累积 yaw 误差导致 off-road）；3. 训练未包含反应性智能体行为（reactive agent behaviors），因此无法达到零碰撞率；4. 实车部署中任何偏离收集数据分布的微小偏差都可能导致碰撞。（来源：论文 Section V-A, V-B）

### RL 方法特化

- **rl_paradigm**: safe RL（基于 Recovery-RL 的约束强化学习）
- **policy_type**: actor-critic（双策略：任务策略 + 恢复策略，各自通过 KL 散度与 softmax Q 值匹配更新）
- **reward_design**: multi-objective（任务奖励 + 风险约束分离建模）
- **reward_components**: 任务奖励 r_task：沿自车路线的进度（route progress）；风险代价 c_risk：碰撞和 off-road 事件的安全违规
- **reward_conflict_handling**: constrained（CMDP 约束优化）+ 层次化策略切换：安全区域内执行任务策略最大化进度，不安全状态切换至恢复策略最小化风险。此外使用抑制型 Q 值 Q_task↓ = Q_task/f(Q_risk) 将风险估计融入任务价值评估，实现 reward-risk 的自适应权衡。（来源：论文 Section III-B, Equation 1-3）
- **curriculum_design**: 未提及
- **exploration_strategy**: IL 先验（imitative motion prior）提供初始探索分布，RL 在此基础上优化

### 驾驶特化

- **action_space**: 离散（从运动生成器 MG 输出的 N 条候选轨迹中选择，每条轨迹包含 k 步的 (x, y, yaw) 序列）
- **observation_space**: vectorized（轨迹历史 + 高精地图，经 Transformer 编码器处理）+ 候选动作（N 条运动规划方案，经 MLP/Transformer 编码）
- **expert_data_source**: human driving（Waymo Open Motion Dataset 中的人类驾驶数据 + Nuro 实车采集数据）
- **simulator_or_real_world**: 混合（Waymax 仿真器训练/评估 + Nuro 实车验证）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **collision_rate**: Waymax: CIMRL 16.76%（论文 Table I）；实车: 相对 BC baseline 碰撞率降低 87.64%（论文 Table II）
- **long_horizon_planning**: yes（Tree Backup 多步回溯 + 候选轨迹为 k 步的长视野运动规划方案）

### 规划特化

- **planning_paradigm**: hybrid（IL 运动生成器产生候选 + RL 评估选择）
- **input_representation**: vectorized scene（轨迹历史 + 高精地图 + 候选运动方案）
- **output_representation**: trajectory（从 N 条候选轨迹中选择最优，包含位置和航向序列）
- **action_space**: 离散（从运动生成器 MG 输出的 N 条候选轨迹中选择，每条轨迹包含 k 步的 (x, y, yaw) 序列）
- **safety_mechanism**: learned constraint（Recovery-RL 框架：风险 critic Q_risk 判断安全区域，不安全时切换至恢复策略 π_recov；抑制型 Q 值将风险融入任务价值评估）
- **interpretability**: intermediate representation（双 Q 值网络可分别解释任务价值和风险评估，安全区域判断可追踪）
- **simulator_or_real_world**: 混合（Waymax 仿真器训练/评估 + Nuro 实车验证）
- **closed_loop_eval**: yes
- **collision_rate**: Waymax: CIMRL 16.76%（论文 Table I）；实车: 相对 BC baseline 碰撞率降低 87.64%（论文 Table II）

### 世界模型特化

- **model_type**: 不适用（非世界模型方法，model-free RL）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用（model-free，无世界模型 rollout）
- **controllability**: 不适用
- **downstream_use**: 不适用
- **architecture**: 不适用（非世界模型）
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: BC（通过 MTR 运动生成器提供 imitative motion prior）
- **expert_data_source**: human driving（Waymo Open Motion Dataset 中的人类驾驶数据 + Nuro 实车采集数据）
- **distribution_shift_handling**: RL 在线优化补偿 BC 的分布偏移问题；Recovery-RL 在 OOD 状态下切换至恢复策略
- **policy_architecture**: Transformer（状态编码器使用 Transformer 处理轨迹历史和地图）+ MLP（动作编码器和 Q 值网络）
- **temporal_modeling**: Transformer（处理轨迹历史序列）

### Reward 设计深度

- **reward_type**: rule-based（路线进度 + 碰撞/off-road 安全违规）
- **reward_granularity**: semi-sparse（任务奖励为密集的路线进度，风险反馈为稀疏的碰撞/off-road 事件）
- **reward_aggregation**: constrained（CMDP 框架下任务奖励和风险约束分离优化，不直接加权聚合）
- **reward_source**: hand-crafted（人工定义的路线进度奖励和安全违规代价）
- **reward_space**: observation-space（基于自车状态和环境交互计算）
- **reward_automation_level**: semi-auto（IL 先验减少了 reward 工程需求，但基础 reward/cost 仍为手工设计）
- **reward_robustness**: sim-to-real（方法在 Waymax 仿真训练后成功迁移至 Nuro 实车）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 参考来源

- https://arxiv.org/abs/2406.08878
- https://arxiv.org/html/2406.08878
- https://www.nuro.ai/blog/cimrl-combining-imitation-reinforcement-learning-for-safe-autonomous-driving
- https://medium.com/nuro/cimrl-combining-imitation-and-reinforcement-learning-for-safe-autonomous-driving-13148ac99527
- https://cvpr.thecvf.com/virtual/2024/workshop/23649


---

## 5. Driving Beyond Privilege: Distilling Dense-Reward Knowledge into Sparse-Reward Policies {#dense-to-sparse}

### 论文基本信息

- **title**: Driving Beyond Privilege: Distilling Dense-Reward Knowledge into Sparse-Reward Policies
- **authors**: Feeza Khan Khanzada, Jaerock Kwon
- **year**: 2025
- **venue**: arXiv preprint
- **venue_tier**: tier_4
- **arxiv_id**: 2512.04279
- **url**: https://arxiv.org/abs/2512.04279
- **code_repo**: 未公开发布，论文声称将释放环境定义与配置文件

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（车道保持与超车）
- **key_contribution**: 提出 reward-privileged world model distillation 两阶段框架：教师用稠密特权奖励训练 DreamerV3 世界模型，仅将其隐空间动力学蒸馏到学生中，学生从零开始仅用稀疏任务奖励训练策略。解耦了特权信息进入点（教师训练阶段的奖励）与部署策略的优化目标（稀疏任务奖励），避免了行为偏置的继承。
- **research_question**: 如何利用仿真器定义的稠密特权奖励加速世界模型学习，同时避免策略对稠密信号过拟合并在稀疏部署指标上失败？

### 方法概述

- **learning_paradigm**: RL（model-based RL + 知识蒸馏）
- **modality**: camera（语义鸟瞰图 BEV）
- **method_summary**: 两阶段框架。阶段一：教师 DreamerV3 agent 在稠密特权奖励（含横向偏差惩罚、航向误差、速度对齐、车道入侵/碰撞惩罚、进度奖励等）下训练至收敛后冻结所有参数。阶段二：学生 agent 独立初始化，仅在稀疏二值奖励（到达目标=1，否则=0）下训练策略；但其世界模型通过蒸馏损失正则化，对齐教师的隐空间动力学（后验/先验的确定性与随机性分量）。学生不模仿教师的动作或价值函数，仅继承世界动力学知识。架构采用 DreamerV3 循环状态空间模型（RSSM），含 4096 维确定性分量与 32x32 类别型随机分量。

### 评估与结果

- **dataset**: CARLA 仿真器自生成数据（无离线数据集）
- **metrics**:   - **车道保持_未见路线_Town07**: {'Sparse+D（本文方法）': {'success_rate': '49.52% ± 1.40', 'collisions_per_km': '9.68 ± 0.39', 'lane_inv_per_km': '68.97 ± 40.93', 'off_centre_m': '0.736 ± 0.014'}, 'Dense_教师': {'success_rate': '40.30% ± 1.96', 'collisions_per_km': '10.0 ± 0.13', 'lane_inv_per_km': '68.76 ± 40.71', 'off_centre_m': '0.82 ± 0.02'}, 'Sparse_从零': {'success_rate': '1.17% ± 1.65', 'collisions_per_km': '22.94 ± 2.72', 'lane_inv_per_km': '225.58 ± 8.14', 'off_centre_m': '0.970 ± 0.061'}, 'Sparse+HER': {'success_rate': '45.52% ± 2.05', 'collisions_per_km': '16.87 ± 1.42', 'lane_inv_per_km': '168.40 ± 3.66', 'off_centre_m': '0.706 ± 0.009'}, '来源': 'Table I'}
  - **车道保持_已见路线_Town07**: {'Sparse+D（本文方法）': {'success_rate': '92.48% ± 3.83', 'collisions_per_km': '0.41 ± 0.33', 'off_centre_m': '0.071 ± 0.001'}, 'Dense_教师': {'success_rate': '69.51% ± 4.99', 'collisions_per_km': '2.61 ± 3.69', 'off_centre_m': '0.079 ± 0.003'}, '来源': 'Table I'}
  - **超车_未见路线_Town04**: {'Sparse+D（本文方法）': {'success_rate': '6.17% ± 0.85', 'overtaken_rate': '11.03% ± 0.79', 'collisions_per_km': '27.31 ± 0.47', 'lane_inv_per_km': '304.65 ± 0.86', 'off_centre_m': '0.498 ± 0.002'}, 'Dense_教师': {'success_rate': '0.23% ± 0.22', 'overtaken_rate': '0.68% ± 0.25', 'collisions_per_km': '28.49 ± 1.64', 'lane_inv_per_km': '387.84 ± 13.10', 'off_centre_m': '0.630 ± 0.004'}, '来源': 'Table II'}
  - **超车_已见路线_Town04**: {'Sparse+D（本文方法）': {'success_rate': '93.15% ± 0.43', 'overtaken_rate': '93.28% ± 0.48'}, 'Dense_教师': {'success_rate': '95.29% ± 1.03', 'overtaken_rate': '71.24% ± 0.43'}, '来源': 'Table II'}
  - **关键提升**: 未见车道保持路线: 相对 Dense 教师提升 ~23%（成功率 49.52% vs 40.30%）；未见超车路线: 成功率 27x 提升（6.17% vs 0.23%）；已见车道保持路线: 相对提升 33%（92.48% vs 69.51%）
- **baselines**:   - Dense（标准 DreamerV3 稠密奖励训练）
  - Sparse（DreamerV3 稀疏奖励无蒸馏）
  - Sparse+HER（稀疏 + Hindsight Experience Replay, k=4）
  - Sparse+D+HER（稀疏 + 蒸馏 + HER，效果极差）

### 可复现性

- **code_available**: no
- **limitations**: 1) HER 与蒸馏结合会产生对抗性交互导致完全失败（成功率 < 2%）；2) 超车未见路线绝对成功率仍较低（6.17%）；3) 仅在单 ego 车辆（无交通流）或单前车场景测试；4) 离散动作空间（10 个动作）限制了精细控制能力；5) 仅在 CARLA 单一仿真器上验证

### RL 方法特化

- **rl_paradigm**: model-based RL（DreamerV3 + 世界模型蒸馏）
- **policy_type**: actor-critic（DreamerV3 式想象空间中的 actor-critic）
- **reward_design**: 两阶段：教师用手工设计稠密奖励 + 学生用稀疏二值奖励
- **reward_components**:   - **教师_稠密奖励_车道保持**: ['横向偏差惩罚', '航向误差惩罚', '速度对齐奖励', '车道入侵惩罚', '碰撞惩罚', '进度奖励', '终端成功奖励 (+200)']
  - **教师_稠密奖励_超车**: ['航点进度奖励', '速度对齐奖励', '车道纪律奖励', '超越前车事件奖励 (+200)', '完成超车事件奖励 (+200)']
  - **学生_稀疏奖励**: ['二值成功信号（到达目标 = 1，否则 = 0）']
- **reward_conflict_handling**: 通过两阶段蒸馏框架回避冲突：教师阶段使用多分量加权和处理稠密奖励，学生阶段使用单一稀疏信号无需冲突处理
- **exploration_strategy**: 标准熵正则化（熵系数 3e-4）+ 优先经验回放（alpha=0.7, beta=0.7）

### 驾驶特化

- **action_space**: 离散 10 动作网格：油门 {0.0, 0.3} x 转向 {-0.2, -0.1, 0, 0.1, 0.2}
- **observation_space**: 128x128 语义鸟瞰图（BEV，20m 高度）+ 二值碰撞/车道入侵标志
- **expert_data_source**: none（无专家数据，纯 RL 训练）
- **simulator_or_real_world**: CARLA 0.9.15

### 驾驶评测指标

- **closed_loop_eval**: yes
- **collision_rate**: 车道保持未见路线: 9.68 碰撞/km（本文）vs 10.0（Dense 教师）；超车未见路线: 27.31 碰撞/km（本文）vs 28.49（Dense）
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end（传感器直接到控制）
- **input_representation**: BEV 语义图
- **output_representation**: control commands（离散油门 + 转向）
- **action_space**: 离散 10 动作网格：油门 {0.0, 0.3} x 转向 {-0.2, -0.1, 0, 0.1, 0.2}
- **safety_mechanism**: none（无显式安全机制，安全通过稀疏奖励信号隐式学习）
- **interpretability**: latent representation（世界模型隐空间可视化用于分析蒸馏效果）
- **simulator_or_real_world**: CARLA 0.9.15
- **closed_loop_eval**: yes
- **collision_rate**: 车道保持未见路线: 9.68 碰撞/km（本文）vs 10.0（Dense 教师）；超车未见路线: 27.31 碰撞/km（本文）vs 28.49（Dense）

### 世界模型特化

- **model_type**: latent dynamics（DreamerV3 循环状态空间模型 RSSM）
- **generation_modality**: latent（隐空间动力学预测，非显式生成视频/点云）
- **conditioning**: action-conditioned（动作条件隐空间 rollout）
- **rollout_horizon**: H=15 步想象空间 rollout
- **downstream_use**: RL training（在想象空间中训练 actor-critic 策略）
- **architecture**: RSSM（循环状态空间模型: 4096 维确定性分量 + 32x32 类别型随机分量，ResNet-style CNN 编码器/解码器）
- **temporal_consistency**: yes（RSSM 循环结构天然维护时序一致性）

### IL 方法特化

- **il_paradigm**: N/A（本文非 IL 方法）
- **expert_data_source**: none（无专家数据，纯 RL 训练）
- **distribution_shift_handling**: N/A
- **policy_architecture**: MLP（DreamerV3 actor-critic 在隐空间中使用 MLP）
- **temporal_modeling**: RSSM 循环状态空间模型（GRU-based 确定性路径 + 类别型随机路径）

### Reward 设计深度

- **reward_type**: hybrid（教师: rule-based 稠密 / 学生: rule-based 稀疏）
- **reward_granularity**: 教师: dense / 学生: sparse
- **reward_aggregation**: 教师: weighted-sum / 学生: single
- **reward_source**: hand-crafted（基于仿真器特权状态手工定义）
- **reward_space**: observation-space（基于仿真器状态变量计算）
- **reward_automation_level**: fully-manual
- **reward_robustness**: dense-sparse-generalization（核心贡献即解决稠密-稀疏泛化问题：稠密奖励过拟合、稀疏奖励泛化更好）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 参考来源

- https://arxiv.org/abs/2512.04279
- https://arxiv.org/html/2512.04279


---

## 6. DreamerAD: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving {#dreamerad}

### 论文基本信息

- **title**: DreamerAD: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving
- **authors**:   - Pengxuan Yang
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
- **venue**: arXiv preprint
- **venue_tier**: tier_4
- **arxiv_id**: 2603.24587
- **url**: https://arxiv.org/abs/2603.24587
- **code_repo**: 未公开
- **project_page**: 无

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（闭环规划）
- **key_contribution**: 提出 DreamerAD，首个将扩散采样从 100 步压缩至 1 步（80 倍加速）的潜空间世界模型框架，包含三项核心创新：(1) Shortcut Forcing 递归多分辨率步骤压缩，(2) 自回归稠密奖励模型（AD-RM）在潜空间中进行细粒度信用分配，(3) 高斯词汇表采样约束 GRPO 探索至物理可行轨迹。在 NAVSIM v2 上达到 87.7 EPDMS SOTA。
- **research_question**: 如何在保持视觉可解释性的同时大幅降低扩散世界模型的推理延迟，使其支持高频 RL 交互训练？如何设计适合潜空间的稠密奖励模型和物理约束的策略优化方法？

### 方法概述

- **learning_paradigm**: model-based RL
- **modality**: multi-modal（环视 8 相机图像 + LiDAR 点云辅助）
- **method_summary**: DreamerAD 基于 Epona 自回归扩散世界模型（ICCV 2025），通过三项关键技术实现高效潜空间 RL 训练：(1) Shortcut Forcing（SF-WM）：在 rectified flow 框架下采用 teacher-student 蒸馏进行递归多分辨率步骤压缩（步长从 d~1/U({1,2,4,8,...,K_max}) 采样），将 100 步扩散推理压缩至 1 步（延迟从 2s/帧降至 0.03s/帧），损失加权全局结构（0.9t）和局部细节（0.1）。(2) 自回归稠密奖励模型（AD-RM）：在潜空间中预测 8 个时间窗口（0-4.0s，0.5s 间隔）的 8 维奖励向量（NC, DAC, DDC, TLC, EP, TTC, LK, HC），使用可学习查询将 L=512 空间 token 压缩至 l=32 维，交叉注意力解码器 + MLP 头输出。(3) 高斯词汇表采样：从 8192 候选轨迹筛选 K=256 条物理可行轨迹（ΔY≤5m, ΔX≤10m, Δθ≤20°），混合 softmax 判别采样和高斯邻域局部探索，用 GRPO 进行策略优化。

### 评估与结果

- **dataset**: NAVSIM v2 + NAVSIM v1（基于 nuPlan 数据集）
- **metrics**:   - **NAVSIM_v2_主要结果（Table 1）**: {'DreamerAD_EPDMS': '87.7', 'DreamerAD_NC': '98.0', 'DreamerAD_DAC': '97.2', 'DreamerAD_DDC': '99.5', 'DreamerAD_TLC': '99.8', 'DreamerAD_EP': '87.8', 'DreamerAD_TTC': '97.4', 'DreamerAD_LK': '97.5', 'DreamerAD_HC': '98.3', 'DreamerAD_EC': '72.4', 'Epona_Baseline_EPDMS': '85.1'}
  - **NAVSIM_v1_结果（Table 2）**: {'DreamerAD_PDMS': '88.7', 'DreamerAD_NC': '98.0', 'DreamerAD_DAC': '97.2', 'DreamerAD_TTC': '94.3', 'DreamerAD_Comfort': '100.0', 'DreamerAD_EP': '83.1', 'Epona_Baseline_PDMS': '86.2'}
  - **组件消融（Table 3）**: {'Epona_Baseline': '85.1 EPDMS', '+SF-WM': '86.4 EPDMS', '+SF-WM+AD-RM': '87.0 EPDMS', '+所有组件（词汇表采样）': '87.7 EPDMS', '+SF-WM+AD-RM+WorldRFT': '86.6 EPDMS', '+SF-WM+AD-RM+Flow-GRPO': '87.0 EPDMS'}
  - **推理步数消融**: {'16步_延迟': '0.40s/帧', '16步_EPDMS': '87.7', '4步_延迟': '0.10s/帧', '4步_EPDMS': '87.8', '1步_延迟': '0.03s/帧', '1步_EPDMS': '87.7'}
  - **奖励模型数据效率**: {'20%数据_EPDMS': '87.5', '40%数据_EPDMS': '87.5', '100%数据_EPDMS': '87.7'}
- **baselines**:   - Epona（ICCV 2025，自回归扩散世界模型）
  - WorldRFT（86.7 EPDMS）
  - DriveVLA-W0（86.1 EPDMS）
  - DiffusionDrive（84.5 EPDMS）
  - ipad（84.1 EPDMS）
  - DriveSuprim（83.1 EPDMS）

### 可复现性

- **code_available**: no
- **limitations**: 安全优化导致自车进度（EP）相比基线下降 0.8 个百分点；需要预筛选的轨迹词汇表（空间约束）防止幻觉；依赖底层视频生成模型（Epona）的质量；训练资源需求大（32 块 H20 GPU）。

### RL 方法特化

- **rl_paradigm**: model-based RL
- **policy_type**: GRPO（Group Relative Policy Optimization，带高斯词汇表采样）
- **reward_design**: learned reward（自回归稠密奖励模型在潜空间中预测多维奖励）
- **reward_components**:   - **NC（No Collisions）**: 无碰撞
  - **DAC（Drivable Area Compliance）**: 可行驶区域合规
  - **DDC（Driving Direction Compliance）**: 行驶方向合规
  - **TLC（Traffic Light Compliance）**: 交通信号灯合规
  - **EP（Ego Progress）**: 自车行进进度
  - **TTC（Time-to-Collision）**: 碰撞时间
  - **LK（Lane Keeping）**: 车道保持
  - **HC（History Comfort）**: 历史舒适度
  - **聚合方式**: 安全 L = Σ w_i * log(sigmoid(r_i))，任务 S = log(Σ w_j * r_j)，总奖励 r_total = L + S
- **reward_conflict_handling**: decomposed（安全指标和任务指标分别用对数 sigmoid 和对数线性聚合后相加）
- **curriculum_design**: 未提及
- **exploration_strategy**: 高斯词汇表采样：混合 softmax 判别采样（g₁ 条轨迹）+ 高斯邻域局部探索（g₂ 条轨迹），Mahalanobis 距离度量，约束探索在物理可行轨迹空间内

### 驾驶特化

- **action_space**: trajectory（3D 轨迹输出 τ ∈ R^(B×T×3)，包含 x, y, θ 位姿）
- **observation_space**: 环视图像：8 相机 512×1024 分辨率，3 帧历史上下文，DCAE 编码至 L=512 空间 token
- **expert_data_source**: none（在潜空间世界模型想象中训练，不使用专家数据）
- **simulator_or_real_world**: NAVSIM（基于 nuPlan 的非反应式模拟评测）

### 驾驶评测指标

- **closed_loop_eval**: yes（NAVSIM 非反应式闭环评测）
- **driving_score**: EPDMS 87.7（NAVSIM v2，Table 1）/ PDMS 88.7（NAVSIM v1，Table 2）
- **route_completion**: EP（Ego Progress）87.8（NAVSIM v2）
- **collision_rate**: NC（No Collisions）98.0（NAVSIM v2）
- **intervention_rate**: 未提及
- **long_horizon_planning**: yes（8 个时间窗口 0-4.0s 的自回归稠密奖励预测）

### 规划特化

- **planning_paradigm**: end-to-end
- **input_representation**: 环视多相机图像（8 相机 512×1024）+ 历史帧序列
- **output_representation**: trajectory（3D 轨迹 x, y, θ）
- **action_space**: trajectory（3D 轨迹输出 τ ∈ R^(B×T×3)，包含 x, y, θ 位姿）
- **safety_mechanism**: learned constraint（高斯词汇表采样约束轨迹在物理可行空间 ΔY≤5m, ΔX≤10m, Δθ≤20°）
- **interpretability**: intermediate representation（潜空间 PCA 可视化展示空间/语义一致性，Figure 2）
- **simulator_or_real_world**: NAVSIM（基于 nuPlan 的非反应式模拟评测）
- **closed_loop_eval**: yes（NAVSIM 非反应式闭环评测）
- **driving_score**: EPDMS 87.7（NAVSIM v2，Table 1）/ PDMS 88.7（NAVSIM v1，Table 2）
- **route_completion**: EP（Ego Progress）87.8（NAVSIM v2）
- **collision_rate**: NC（No Collisions）98.0（NAVSIM v2）

### 世界模型特化

- **model_type**: latent dynamics（基于 Epona 的自回归扩散潜空间模型）
- **generation_modality**: latent（DCAE 编码的潜空间 token，L=512 空间 token）
- **conditioning**: action-conditioned（轨迹 + 历史帧条件生成）
- **rollout_horizon**: 自回归多步展开，奖励模型覆盖 8 个时间窗口（0-4.0s，0.5s 间隔）
- **controllability**: trajectory（通过轨迹条件控制潜空间生成）
- **downstream_use**: RL training（在潜空间想象中训练 GRPO 策略）
- **fidelity_metrics**: Shortcut Forcing 1 步推理保持与 16 步相同 EPDMS（87.7 vs 87.7），Figure 4 定性对比显示 SF-WM 维持清晰度
- **architecture**: autoregressive + diffusion（Epona 自回归扩散模型 + rectified flow + Shortcut Forcing 压缩）
- **temporal_consistency**: yes（自回归生成维护时序一致性，历史帧条件约束）

### IL 方法特化

- **il_paradigm**: 其他（SFT 初始化后 RL 微调，非纯 IL）
- **expert_data_source**: none（在潜空间世界模型想象中训练，不使用专家数据）
- **distribution_shift_handling**: none
- **policy_architecture**: Transformer（Epona 骨干的轨迹预测头）
- **temporal_modeling**: autoregressive（自回归时序建模，3 帧历史上下文）

### Reward 设计深度

- **reward_type**: world-model-predicted
- **reward_granularity**: dense
- **reward_aggregation**: weighted-sum
- **reward_source**: hand-crafted
- **reward_space**: latent-space
- **reward_automation_level**: fully-manual
- **reward_robustness**: 不适用

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: DreamerAD: Efficient Reinforcement Learning via Latent World Model for Autonomous Driving
  - **authors**: ['Pengxuan Yang', 'Yupeng Zheng', 'Deheng Qian', 'Zebin Xing', 'Qichao Zhang', 'Linbo Wang', 'Yichen Zhang', 'Shaoyu Guo', 'Zhongpu Xia', 'Qiang Chen', 'Junyu Han', 'Lingyun Xu', 'Yifeng Pan', 'Dongbin Zhao']
  - **year**: 2026
  - **venue**: arXiv preprint
  - **venue_tier**: tier_4
  - **arxiv_id**: 2603.24587
  - **doi**: 10.48550/arXiv.2603.24587
  - **url**: https://arxiv.org/abs/2603.24587
  - **code_repo**: 未公开
  - **project_page**: 无
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 城市自动驾驶（闭环规划）
  - **key_contribution**: 提出 DreamerAD，首个将扩散采样从 100 步压缩至 1 步（80 倍加速）的潜空间世界模型框架，包含三项核心创新：(1) Shortcut Forcing 递归多分辨率步骤压缩，(2) 自回归稠密奖励模型（AD-RM）在潜空间中进行细粒度信用分配，(3) 高斯词汇表采样约束 GRPO 探索至物理可行轨迹。在 NAVSIM v2 上达到 87.7 EPDMS SOTA。
  - **research_question**: 如何在保持视觉可解释性的同时大幅降低扩散世界模型的推理延迟，使其支持高频 RL 交互训练？如何设计适合潜空间的稠密奖励模型和物理约束的策略优化方法？
- **method_overview**:   - **learning_paradigm**: model-based RL
  - **modality**: multi-modal（环视 8 相机图像 + LiDAR 点云辅助）
  - **method_summary**: DreamerAD 基于 Epona 自回归扩散世界模型（ICCV 2025），通过三项关键技术实现高效潜空间 RL 训练：(1) Shortcut Forcing（SF-WM）：在 rectified flow 框架下采用 teacher-student 蒸馏进行递归多分辨率步骤压缩（步长从 d~1/U({1,2,4,8,...,K_max}) 采样），将 100 步扩散推理压缩至 1 步（延迟从 2s/帧降至 0.03s/帧），损失加权全局结构（0.9t）和局部细节（0.1）。(2) 自回归稠密奖励模型（AD-RM）：在潜空间中预测 8 个时间窗口（0-4.0s，0.5s 间隔）的 8 维奖励向量（NC, DAC, DDC, TLC, EP, TTC, LK, HC），使用可学习查询将 L=512 空间 token 压缩至 l=32 维，交叉注意力解码器 + MLP 头输出。(3) 高斯词汇表采样：从 8192 候选轨迹筛选 K=256 条物理可行轨迹（ΔY≤5m, ΔX≤10m, Δθ≤20°），混合 softmax 判别采样和高斯邻域局部探索，用 GRPO 进行策略优化。
- **evaluation**:   - **dataset**: NAVSIM v2 + NAVSIM v1（基于 nuPlan 数据集）
  - **metrics**: {'NAVSIM_v2_主要结果（Table 1）': {'DreamerAD_EPDMS': '87.7', 'DreamerAD_NC': '98.0', 'DreamerAD_DAC': '97.2', 'DreamerAD_DDC': '99.5', 'DreamerAD_TLC': '99.8', 'DreamerAD_EP': '87.8', 'DreamerAD_TTC': '97.4', 'DreamerAD_LK': '97.5', 'DreamerAD_HC': '98.3', 'DreamerAD_EC': '72.4', 'Epona_Baseline_EPDMS': '85.1'}, 'NAVSIM_v1_结果（Table 2）': {'DreamerAD_PDMS': '88.7', 'DreamerAD_NC': '98.0', 'DreamerAD_DAC': '97.2', 'DreamerAD_TTC': '94.3', 'DreamerAD_Comfort': '100.0', 'DreamerAD_EP': '83.1', 'Epona_Baseline_PDMS': '86.2'}, '组件消融（Table 3）': {'Epona_Baseline': '85.1 EPDMS', '+SF-WM': '86.4 EPDMS', '+SF-WM+AD-RM': '87.0 EPDMS', '+所有组件（词汇表采样）': '87.7 EPDMS', '+SF-WM+AD-RM+WorldRFT': '86.6 EPDMS', '+SF-WM+AD-RM+Flow-GRPO': '87.0 EPDMS'}, '推理步数消融': {'16步_延迟': '0.40s/帧', '16步_EPDMS': '87.7', '4步_延迟': '0.10s/帧', '4步_EPDMS': '87.8', '1步_延迟': '0.03s/帧', '1步_EPDMS': '87.7'}, '奖励模型数据效率': {'20%数据_EPDMS': '87.5', '40%数据_EPDMS': '87.5', '100%数据_EPDMS': '87.7'}}
  - **baselines**: ['Epona（ICCV 2025，自回归扩散世界模型）', 'WorldRFT（86.7 EPDMS）', 'DriveVLA-W0（86.1 EPDMS）', 'DiffusionDrive（84.5 EPDMS）', 'ipad（84.1 EPDMS）', 'DriveSuprim（83.1 EPDMS）']
- **可复现性**:   - **code_available**: no
  - **limitations**: 安全优化导致自车进度（EP）相比基线下降 0.8 个百分点；需要预筛选的轨迹词汇表（空间约束）防止幻觉；依赖底层视频生成模型（Epona）的质量；训练资源需求大（32 块 H20 GPU）。
- **provenance**:   - **_sources**: ['https://arxiv.org/abs/2603.24587', 'https://arxiv.org/html/2603.24587']
  - **_evidence**: {'NAVSIM_v2': 'Table 1', 'NAVSIM_v1': 'Table 2', '组件消融': 'Table 3', '推理步数消融': 'Table 4', '数据效率消融': 'Table 5', '可视化': 'Figure 1 (奖励可视化), Figure 2 (PCA 潜特征), Figure 3 (RL 训练架构), Figure 4 (1步 vs 16步推理), Figure 5 (RL 前后定性对比)'}
- **rl_method**:   - **rl_paradigm**: model-based RL
  - **policy_type**: GRPO（Group Relative Policy Optimization，带高斯词汇表采样）
  - **reward_design**: learned reward（自回归稠密奖励模型在潜空间中预测多维奖励）
  - **reward_components**: {'NC（No Collisions）': '无碰撞', 'DAC（Drivable Area Compliance）': '可行驶区域合规', 'DDC（Driving Direction Compliance）': '行驶方向合规', 'TLC（Traffic Light Compliance）': '交通信号灯合规', 'EP（Ego Progress）': '自车行进进度', 'TTC（Time-to-Collision）': '碰撞时间', 'LK（Lane Keeping）': '车道保持', 'HC（History Comfort）': '历史舒适度', '聚合方式': '安全 L = Σ w_i * log(sigmoid(r_i))，任务 S = log(Σ w_j * r_j)，总奖励 r_total = L + S'}
  - **reward_conflict_handling**: decomposed（安全指标和任务指标分别用对数 sigmoid 和对数线性聚合后相加）
  - **curriculum_design**: 未提及
  - **exploration_strategy**: 高斯词汇表采样：混合 softmax 判别采样（g₁ 条轨迹）+ 高斯邻域局部探索（g₂ 条轨迹），Mahalanobis 距离度量，约束探索在物理可行轨迹空间内
- **driving_specific**:   - **action_space**: trajectory（3D 轨迹输出 τ ∈ R^(B×T×3)，包含 x, y, θ 位姿）
  - **observation_space**: 环视图像：8 相机 512×1024 分辨率，3 帧历史上下文，DCAE 编码至 L=512 空间 token
  - **expert_data_source**: none（在潜空间世界模型想象中训练，不使用专家数据）
  - **simulator_or_real_world**: NAVSIM（基于 nuPlan 的非反应式模拟评测）
- **driving_metrics**:   - **closed_loop_eval**: yes（NAVSIM 非反应式闭环评测）
  - **driving_score**: EPDMS 87.7（NAVSIM v2，Table 1）/ PDMS 88.7（NAVSIM v1，Table 2）
  - **route_completion**: EP（Ego Progress）87.8（NAVSIM v2）
  - **collision_rate**: NC（No Collisions）98.0（NAVSIM v2）
  - **intervention_rate**: 未提及
  - **long_horizon_planning**: yes（8 个时间窗口 0-4.0s 的自回归稠密奖励预测）
- **planning_specific**:   - **planning_paradigm**: end-to-end
  - **input_representation**: 环视多相机图像（8 相机 512×1024）+ 历史帧序列
  - **output_representation**: trajectory（3D 轨迹 x, y, θ）
  - **action_space**: trajectory（从 K=256 物理可行候选中采样）
  - **safety_mechanism**: learned constraint（高斯词汇表采样约束轨迹在物理可行空间 ΔY≤5m, ΔX≤10m, Δθ≤20°）
  - **interpretability**: intermediate representation（潜空间 PCA 可视化展示空间/语义一致性，Figure 2）
  - **simulator_or_real_world**: NAVSIM（基于 nuPlan）
  - **closed_loop_eval**: yes
  - **driving_score**: EPDMS 87.7
  - **route_completion**: EP 87.8
  - **collision_rate**: NC 98.0
- **world_model_specific**:   - **model_type**: latent dynamics（基于 Epona 的自回归扩散潜空间模型）
  - **generation_modality**: latent（DCAE 编码的潜空间 token，L=512 空间 token）
  - **conditioning**: action-conditioned（轨迹 + 历史帧条件生成）
  - **rollout_horizon**: 自回归多步展开，奖励模型覆盖 8 个时间窗口（0-4.0s，0.5s 间隔）
  - **controllability**: trajectory（通过轨迹条件控制潜空间生成）
  - **downstream_use**: RL training（在潜空间想象中训练 GRPO 策略）
  - **fidelity_metrics**: Shortcut Forcing 1 步推理保持与 16 步相同 EPDMS（87.7 vs 87.7），Figure 4 定性对比显示 SF-WM 维持清晰度
  - **architecture**: autoregressive + diffusion（Epona 自回归扩散模型 + rectified flow + Shortcut Forcing 压缩）
  - **temporal_consistency**: yes（自回归生成维护时序一致性，历史帧条件约束）
- **il_method**:   - **il_paradigm**: 其他（SFT 初始化后 RL 微调，非纯 IL）
  - **expert_data_source**: none（纯 RL 在潜空间训练）
  - **distribution_shift_handling**: none
  - **policy_architecture**: Transformer（Epona 骨干的轨迹预测头）
  - **temporal_modeling**: autoregressive（自回归时序建模，3 帧历史上下文）


---

## 7. DriveVLM-RL: Neuroscience-Inspired Reinforcement Learning with Vision-Language Models for Safe and Deployable Autonomous Driving {#drivevlm-rl}

### 论文基本信息

- **title**: DriveVLM-RL: Neuroscience-Inspired Reinforcement Learning with Vision-Language Models for Safe and Deployable Autonomous Driving
- **authors**:   - Zilin Huang
  - Zihao Sheng
  - Zhengyang Wan
  - Yansong Qu
  - Junwei You
  - Sicong Jiang
  - Sikai Chen
- **year**: 2026
- **venue**: arXiv preprint
- **venue_tier**: tier_4
- **arxiv_id**: 2603.18315
- **url**: https://arxiv.org/abs/2603.18315
- **project_page**: https://zilin-huang.github.io/DriveVLM-RL-website/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（端到端安全驾驶，含行人/自行车/摩托车等复杂交通参与者）
- **key_contribution**: 受神经科学启发，提出双通路架构将 VLM 语义奖励学习分解为静态通路（CLIP 空间安全评估）和动态通路（注意力门控多帧语义风险推理），通过分层奖励合成整合双通路信号。关键创新在于 VLM 组件仅在离线训练阶段使用，部署时完全移除，消除推理延迟。在 CARLA 中对比 13 个 baseline 方法，即使在移除碰撞惩罚的极端设置下，agent 仍通过语义风险推理学会避碰，碰撞率较 VLM-RL 前作降低 69%。
- **research_question**: 如何将视觉语言模型的语义理解能力整合到 RL 训练中以学习安全驾驶策略，同时避免 VLM 的高推理延迟和幻觉问题影响实时部署？

### 方法概述

- **learning_paradigm**: RL
- **modality**: multi-modal（BEV 语义分割 + 前视相机图像 + 自车状态 + 导航路点）
- **method_summary**: DriveVLM-RL 受人脑习惯性与审慎性视觉处理的启发，将语义奖励学习分解为双通路架构。静态通路（类比背侧视觉流/顶叶皮层）使用冻结的 OpenCLIP ViT-bigG-14 持续评估 BEV 语义分割图（224x224）与正/负语言目标的余弦相似度，提供空间安全奖励。动态通路（类比选择性注意网络/前额叶皮层）由 YOLOv8-small 检测 11 类安全关键对象（行人、自行车等），触发注意力门控后调用 Qwen3-VL-4B-Instruct 进行多帧（K=3）语义风险推理，捕捉时序动态威胁。分层奖励合成将双通路信号融合（R_combined = R_static + R_dynamic），归一化至 [0,1]（θ_min=-0.1, θ_max=0.2），再与车辆状态因子（速度/车道中心/航向/稳定性）乘法合成最终奖励。训练采用三线程异步架构（交互线程、奖励线程、学习线程），奖励线程每 Δ=10 步批处理一次（约 1Hz），使用 SAC 算法。部署时仅保留学到的策略网络 π_φ，CLIP、LVLM、检测器全部移除。

### 评估与结果

- **dataset**: CARLA 仿真器自生成数据（Town 2 训练，含 20 辆车 + 20 行人 + 20 摩托车 + 20 自行车）
- **metrics**:   - **Table_1_training_performance**: {'DriveVLM-RL': {'AS_kmh': '25.10±3.59', 'RC_routes': '4.61±0.54', 'TD_m': '1282.7±104.19', 'CS_kmh': '0.005±0.01', 'CR': '0.126±0.09', 'DCF_per_km': '0.33±0.51', 'TCF_per_1000steps': '0.065±0.11'}, 'VLM-RL': {'AS_kmh': '22.53±0.57', 'RC_routes': '2.77±0.33', 'TD_m': '806.97±190.56', 'CS_kmh': '0.008±0.01', 'CR': '0.407±0.01', 'DCF_per_km': '1.50±0.48', 'TCF_per_1000steps': '0.404±0.05'}, 'ChatScene-SAC': {'AS_kmh': '18.00±0.07', 'RC_routes': '5.54±2.14', 'TD_m': '2116.2±777.70', 'CS_kmh': '0.33±0.30', 'CR': '0.800±0.11', 'DCF_per_km': '0.62±0.06', 'TCF_per_1000steps': '0.287±0.01'}, 'Revolve-auto': {'AS_kmh': '17.92±2.06', 'RC_routes': '3.65±0.44', 'TD_m': '1283.8±313.86', 'CS_kmh': '0.50±0.25', 'CR': '0.930±0.03', 'DCF_per_km': '0.81±0.19', 'TCF_per_1000steps': '0.281±0.17'}, 'Chen-SAC': {'AS_kmh': '25.06±0.20', 'RC_routes': '2.28±0.76', 'TD_m': '560.92±265.32', 'CS_kmh': '3.02±1.25', 'CR': '0.293±0.05', 'DCF_per_km': '2.71±0.75', 'TCF_per_1000steps': '1.833±0.75'}, 'TIRL-SAC': {'AS_kmh': '15.20±5.11', 'RC_routes': '0.26±0.25', 'TD_m': '14.18±6.51', 'CS_kmh': '4.02±5.48', 'CR': '0.083±0.07', 'DCF_per_km': '130.77±28.73', 'TCF_per_1000steps': '3.028±2.15'}, 'ASAP-RL-PPO': {'AS_kmh': '18.66±3.37', 'RC_routes': '0.75±0.39', 'TD_m': '67.17±46.87', 'CS_kmh': '0.04±0.05', 'CR': '0.403±0.16', 'DCF_per_km': '34.71±25.75', 'TCF_per_1000steps': '0.426±0.25'}, 'Revolve': {'AS_kmh': '18.46±0.71', 'RC_routes': '2.78±0.63', 'TD_m': '910.12±283.56', 'CS_kmh': '0.53±0.56', 'CR': '0.767±0.13', 'DCF_per_km': '1.18±0.39', 'TCF_per_1000steps': '0.493±0.10'}, 'VLM-SR': {'AS_kmh': '1.49±1.54', 'RC_routes': '0.51±0.36', 'TD_m': '53.44±61.79', 'CS_kmh': '0.02±0.02', 'CR': '0.024±0.04', 'DCF_per_km': '42.73±30.12', 'TCF_per_1000steps': '0.192±0.14'}, 'RoboCLIP': {'AS_kmh': '11.05±5.74', 'RC_routes': '0.73±0.51', 'TD_m': '130.17±67.78', 'CS_kmh': '0.008±0.01', 'CR': '0.097±0.10', 'DCF_per_km': '47.17±46.46', 'TCF_per_1000steps': '0.391±0.21'}, 'VLM-RM': {'AS_kmh': '10.86±4.57', 'RC_routes': '0.66±0.24', 'TD_m': '61.81±48.32', 'CS_kmh': '0.14±0.19', 'CR': '0.067±0.06', 'DCF_per_km': '35.26±24.13', 'TCF_per_1000steps': '0.211±0.05'}, 'LORD': {'AS_kmh': '15.77±8.13', 'RC_routes': '0.72±0.32', 'TD_m': '111.10±130.47', 'CS_kmh': '0.56±0.91', 'CR': '0.063±0.03', 'DCF_per_km': '60.92±74.85', 'TCF_per_1000steps': '0.398±0.21'}, 'metric_definitions': {'AS': '平均速度 (km/h)', 'RC': '路线完成数（routes completed per episode）', 'TD': '总行驶距离 (m)', 'CS': '碰撞速度 (km/h)', 'CR': '碰撞率（collision ratio）', 'DCF': '基于距离的碰撞频率（collisions per km）', 'TCF': '基于时间的碰撞频率（collisions per 1000 steps）'}, 'source': 'Table 1'}
  - **key_improvements_vs_VLM-RL**: {'collision_rate_reduction': '69%（CR 从 0.407 降至 0.126）', 'route_completion_improvement': '66%（RC 从 2.77 升至 4.61）', 'total_distance_improvement': '59%（TD 从 806.97m 升至 1282.7m）', 'source': 'Table 1 对比计算'}
  - **no_reward_after_collision**: 在移除碰撞惩罚的极端设置下，累积碰撞次数比依赖惩罚的 baseline 低 67%
  - **collision_rate_vs_ChatScene**: 碰撞率降低 84%（CR 从 0.800 降至 0.126）
- **baselines**:   - TIRL-SAC（二值碰撞惩罚）
  - TIRL-PPO（二值碰撞惩罚）
  - Chen-SAC（加权碰撞+速度+车道中心+转向平滑）
  - ASAP-RL-PPO（技能基础+路线进度激励）
  - ChatScene-SAC（平滑性导向：加速度/横向加速度/转向惩罚）
  - ChatScene-PPO
  - Revolve（LLM 进化生成奖励代码）
  - Revolve-auto（Revolve 的自动化版本）
  - VLM-SR（CLIP 二值阈值）
  - RoboCLIP（episode 级平均相似度）
  - VLM-RM（方向投影）
  - LORD（仅负向语言目标惩罚）
  - VLM-RL（前作：对比语言目标）

### 可复现性

- **code_available**: yes（项目主页声称代码可用）
- **limitations**: 当安全关键对象不在预定义的 11 类检测集合 C_critical 中时，系统优雅退化至仅静态通路但语义理解能力下降（Remark 1）；检测模型在遮挡、恶劣天气或域迁移条件下可能失效；仅在 CARLA 仿真环境中评测，未进行实车部署验证。

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: SAC（同时验证 PPO 的兼容性）
- **reward_design**: VLM-evaluated + 混合（双通路 CLIP/LVLM 语义评估 + 车辆状态因子的分层合成）
- **reward_components**: 静态通路奖励 R_static（CLIP BEV 图像与正/负语言目标余弦相似度差，α=β=0.5）；动态通路奖励 R_dynamic（注意力门控触发后，Qwen3-VL 多帧语义风险推理生成动态语言描述，再与 CLIP 计算相似度）；合并奖励 R_combined = R_static + R_dynamic；归一化至 [0,1]（θ_min=-0.1, θ_max=0.2）；车辆状态因子：f_speed（速度匹配）、f_center（车道中心偏差）、f_angle（航向角对齐）、f_stability（横向振荡惩罚）；最终奖励 R_final = R_penalty（碰撞时）or R_shaping = f_speed * f_center * f_angle * f_stability
- **reward_conflict_handling**: multiplicative + decomposed（双通路分解处理不同时间尺度的安全威胁：静态通路连续评估空间安全，动态通路事件触发评估时序风险；车辆状态因子采用乘法组合确保联合约束满足）
- **curriculum_design**: 无显式课程设计，但训练环境包含多样化交通参与者（车辆+行人+摩托车+自行车）和动态路线生成（101 出生点，A* 规划，3000m/episode）
- **exploration_strategy**: SAC 的最大熵探索机制

### 驾驶特化

- **action_space**: 连续（2D，[-1,1]²）—— 转向（-1=最大左转, +1=最大右转）+ 油门/刹车（-1=全刹车, +1=全油门）
- **observation_space**: BEV 语义分割图像（224x224）+ 前视相机图像（动态通路用）+ 自车状态（转向角、油门/刹车值、瞬时速度 km/h）+ 未来 15 个导航路点（2m 间隔，约 30m 前瞻，自车坐标系）
- **expert_data_source**: none（纯 RL 学习，奖励信号来自 VLM 语义评估）
- **simulator_or_real_world**: CARLA（Town 2 训练，含 20 车 + 20 行人 + 20 摩托 + 20 自行车的密集交通）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **route_completion**: 4.61±0.54 routes/episode (Table 1)
- **collision_rate**: 0.126±0.09 (CR, Table 1); DCF 0.33±0.51 collisions/km; TCF 0.065±0.11 collisions/1000steps
- **long_horizon_planning**: yes（每 episode 3000m 路线规划，15 路点前瞻约 30m）

### 规划特化

- **planning_paradigm**: end-to-end（传感器到控制的端到端学习）
- **input_representation**: BEV 语义分割 + 前视相机 + 自车状态向量 + 导航路点
- **output_representation**: control commands（连续转向 + 油门/刹车）
- **action_space**: 连续（2D，[-1,1]²）—— 转向（-1=最大左转, +1=最大右转）+ 油门/刹车（-1=全刹车, +1=全油门）
- **safety_mechanism**: 双通路语义奖励隐式引导安全行为（动态通路专注安全关键对象检测与风险推理）+ 注意力门控机制（YOLOv8 检测触发 LVLM 风险推理）
- **interpretability**: language explanation（正/负语言目标 + LVLM 生成的动态风险描述提供可解释的奖励语义）+ intermediate representation（BEV 语义分割提供中间可视化表示）
- **simulator_or_real_world**: CARLA（Town 2 训练，含 20 车 + 20 行人 + 20 摩托 + 20 自行车的密集交通）
- **closed_loop_eval**: yes
- **route_completion**: 4.61±0.54 routes/episode (Table 1)
- **collision_rate**: 0.126±0.09 (CR, Table 1); DCF 0.33±0.51 collisions/km; TCF 0.065±0.11 collisions/1000steps

### 世界模型特化

- **model_type**: 不适用（非世界模型论文）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用
- **controllability**: 不适用
- **downstream_use**: 不适用
- **fidelity_metrics**: 不适用
- **architecture**: 不适用（策略网络为 6 层 CNN + MLP 混合架构）
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: 不适用（纯 RL 方法）
- **expert_data_source**: none（纯 RL 学习，奖励信号来自 VLM 语义评估）
- **distribution_shift_handling**: 不适用
- **policy_architecture**: hybrid（6 层 CNN 处理 BEV 语义分割 + MLP 处理自车状态和导航路点 + 拼接后全连接策略头）
- **temporal_modeling**: 多帧推理（动态通路使用 K=3 帧的时间窗口进行 LVLM 语义风险推理，但策略网络本身为单帧输入）

### Reward 设计深度

- **reward_type**: VLM-evaluated + hybrid（双通路 CLIP/LVLM 语义评估 + 手工状态因子）
- **reward_granularity**: adaptive-density（静态通路 dense 每步评估；动态通路 event-triggered 仅在检测到安全关键对象时激活）
- **reward_aggregation**: decomposed + multiplicative（双通路分解加和 + 车辆状态因子乘法合成）
- **reward_source**: VLM-feedback（OpenCLIP ViT-bigG-14 + Qwen3-VL-4B-Instruct 的语义评估信号）
- **reward_space**: latent-space（CLIP 共享嵌入空间的余弦相似度）+ language-space（LVLM 生成的自然语言风险描述）
- **reward_automation_level**: semi-auto（双通路语义奖励全自动，车辆状态因子的选择仍需人工指定；正/负语言目标跨实验固定无需调整）
- **reward_robustness**: reward-hacking-mitigation（移除碰撞惩罚后仍能学会避碰，说明语义奖励本身足以引导安全行为）+ dense-sparse-generalization（跨城镇和交通密度泛化良好）

### 基础模型相关

- **foundation_model_role**: reward-evaluator + safety-teacher
- **foundation_model_used**: OpenCLIP ViT-bigG-14（静态通路）+ Qwen3-VL-4B-Instruct（动态通路语义风险推理）+ YOLOv8-small（注意力门控检测器）
- **vlm_inference_mode**: training-only（所有 VLM 组件仅在离线训练阶段使用，部署时完全移除：CLIP 编码器、LVLM、检测器全部丢弃，仅保留学到的策略网络 π_φ，零 VLM 推理延迟）

### 参考来源

- https://arxiv.org/abs/2603.18315
- https://arxiv.org/html/2603.18315v1
- https://zilin-huang.github.io/DriveVLM-RL-website/


---

## 8. Game-Theoretic Risk-Shaped Reinforcement Learning for Safe Autonomous Driving {#game-theoretic-rl}

### 论文基本信息

- **title**: Game-Theoretic Risk-Shaped Reinforcement Learning for Safe Autonomous Driving
- **authors**:   - Dong Hu
  - Fenqing Hu
  - Lidong Yang
  - Chao Huang
- **year**: 2025
- **venue**: arXiv preprint (under review)
- **venue_tier**: tier_4
- **arxiv_id**: 2510.10960
- **doi**: 10.48550/arXiv.2510.10960
- **url**: https://arxiv.org/abs/2510.10960
- **code_repo**: https://github.com/DanielHu197/GTR2L（代码尚未发布，待论文接收后公开）

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶安全决策（无保护左转、交叉路口穿越、连续信号灯路口、复合场景、行人混合场景、高速紧急事件）
- **key_contribution**: 提出 GTR2L 框架，整合四大核心组件：(1) 多层博弈论世界模型（K-level 递归推理）联合预测周围车辆交互行为及风险；(2) 基于预测不确定性的自适应 rollout horizon，高不确定性缩短、低不确定性延伸；(3) 不确定性感知的屏障机制（barrier mechanism）动态调节安全边界；(4) 风险约束策略优化。在 SUMO 和 CARLA 共 6 个场景中显著超越 SOTA 基线，包括人类驾驶员。
- **research_question**: 如何在高度动态和复杂的交通环境中，使 RL 智能体同时平衡安全性、效率和适应性，尤其是在多智能体交互和突发危险频繁出现的场景？

### 方法概述

- **learning_paradigm**: model-based RL + safe RL
- **modality**: 状态向量（车辆相对距离、方向、速度、航向角等 26 维 + 目标信息 + 交通信号）
- **method_summary**: GTR2L 框架包含四个关键模块。(1) 多层博弈论世界模型：使用对角高斯模型集成（ensemble），通过 K-level 递归推理预测下一状态和代价，Level-0 直接预测，Level-k 递归整合前一层预测以捕捉交互效应。同时量化认知不确定性（ensemble 预测方差）和随机不确定性（模型本身方差），总不确定性 σ̂(s,a)=κ·√(σ²_a+σ²_e)，其中 κ 根据速度差动态放大以捕捉高风险交互。(2) 自适应预测 horizon：m*=clip(-u₂·σ̂+m_base, m_min, m_max)，高不确定性时缩短 horizon 限制误差累积，低不确定性时延长以深度推理。(3) 势能风险建模：f(s,a)=β·ĉ(s,a)+(1-β)·σ̂(s,a)（β=0.90），融合预测代价与不确定性。(4) 不确定性感知屏障机制：神经网络输出标量 b∈[0,1] 调节安全约束强度，调整后的相对距离 d̃'_i=max(d'_i - b̄, 0)。最终通过 Lagrangian 对偶变量 λ 进行风险约束策略优化。

### 评估与结果

- **dataset**: SUMO 仿真 4 个城市场景（Scenario 1-4）+ CARLA 仿真 2 个安全关键场景（Scenario 5-6）。Scenario 1: 无保护左转（四向无信号灯路口）；Scenario 2: 直行穿越无信号灯路口；Scenario 3: 间隔 470m 的两个连续信号灯路口（Flow-1: 0.5 veh/s, Flow-2: 0.8 veh/s）；Scenario 4: 长距离复合场景（无信号灯路口→环岛→无信号灯路口→信号灯路口→高速匝道）；Scenario 5: CARLA 无保护左转含行人（10-15 辆车 20-50km/h，行人 1-1.5m/s）；Scenario 6: CARLA 高速紧急事件（15-25 辆车 40-70km/h，随机急停或变道切入）
- **metrics**: Driving Score (DS)=η·SR+(1-η)·v/v_max (η=0.8)、Success Rate (SR)、Collision Rate (CR)、Violation Rate (VR)、Total Number of Collisions (TNC)、Mean Absolute Acceleration。代表性结果（来源：Table II, Table III）：Scenario 2 Flow-1 GTR2L DS=1.00(0.00) SR=1.00(0.00) CR=0.00(0.00) vs FNI-RL DS=0.96(0.04) SR=0.96(0.05) CR=0.04(0.04)；Scenario 4 混合流量 GTR2L DS=0.87(0.05) SR=0.94(0.06) CR=0.06(0.06) vs FNI-RL DS=0.79(0.08) SR=0.85(0.10) CR=0.14(0.09) vs SAC DS=0.72(0.12) SR=0.72(0.14) CR=0.25(0.13)；测试集 Scenario 4 GTR2L DS=0.90(0.06) SR=0.95(0.07) CR=0.05(0.07) vs IDM DS=0.45(0.17) SR=0.46(0.22) CR=0.32(0.19)。消融实验（Scenario 4）：完整方法碰撞率 6.0%，去除自适应 horizon +5%（11.0%），去除博弈推理 +5%（11.0%），两者均去除 +7.5%（13.5%），去除可达性约束 +3.5%（9.5%）。CARLA Scenario 5-6 中 GTR2L 成功率统计显著高于人类驾驶员（p<0.001）。
- **baselines**: IDM（智能驾驶员模型，规则基线）、SAC（无约束 RL）、SAC-Lag（Lagrangian 约束 SAC）、SMBPO（安全模型基策略优化）、FNI-RL（恐惧神经启发 RL，SOTA 安全驾驶方法）、10 名持证人类驾驶员（高保真模拟器 + 方向盘踏板控制）

### 可复现性

- **code_available**: no（仓库已创建但代码待论文接收后公开）

### RL 方法特化

- **rl_paradigm**: model-based RL + safe RL
- **policy_type**: actor-critic（Lagrangian 对偶约束优化 + 模型生成数据联合训练）
- **reward_design**: hybrid（手工设计奖励 + 博弈论世界模型预测风险塑形）
- **reward_components**: 速度奖励 r_v=v_ego/ω₁（ω₁=10 简单场景，ω₁=5 复杂场景）；导航奖励（到达目标 +100.0，未到达 -log(1+d_goal/d_max)）；代价函数 c=c_collision+c_violation（碰撞代价 1.0，闯红灯代价 1.0）；最终奖励 r̃=r-c。风险塑形项 f(s,a)=β·ĉ+(1-β)·σ̂ 作为约束信号引导策略优化。
- **reward_conflict_handling**: 约束优化方式（constrained）：效率奖励为优化目标，安全风险为约束条件 E[f(s^m,a^m)]<=f₀（f₀=0.5），通过 Lagrangian 对偶变量 λ 自适应平衡
- **curriculum_design**: 未显式提及课程学习，但自适应 rollout horizon 隐含从简单（短 horizon）到复杂（长 horizon）的渐进策略
- **exploration_strategy**: 模型基 rollout 生成虚拟经验 + 真实交互经验联合训练；不确定性感知屏障机制在高不确定区域收紧安全边界，隐式限制危险探索

### 驾驶特化

- **action_space**: 连续（Scenario 1-2: 单维加速度/减速度；Scenario 3-6: [加速度, 车道决策]，车道决策∈{左变道, 保持, 右变道}）
- **observation_space**: vectorized（26 维车辆信息：最近 6 辆邻居车的相对距离 d_i、方向 φ_i、速度 v_i、航向角 θ_i + 自车速度 v_ego 和航向 θ_ego；目标距离信息；交通信号灯距离和相位）
- **expert_data_source**: none（纯 RL 训练）
- **simulator_or_real_world**: SUMO（Scenario 1-4 城市交通）+ CARLA（Scenario 5-6 安全关键场景）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: Scenario 2 Flow-1: 1.00(0.00)；Scenario 4 混合流量: 0.87(0.05)；测试集 Scenario 4: 0.90(0.06)（来源：Table II, Table III）
- **collision_rate**: Scenario 2 Flow-1: 0.00(0.00)；Scenario 4 混合流量: 0.06(0.06)；测试集 Scenario 4: 0.05(0.07)（来源：Table II, Table III）
- **long_horizon_planning**: yes（自适应 rollout horizon 根据不确定性动态调整预测深度；Scenario 4 为长距离复合场景）

### 规划特化

- **planning_paradigm**: end-to-end（RL 策略结合博弈论世界模型直接输出驾驶动作）
- **input_representation**: vectorized scene（26 维状态向量 + 目标/信号灯信息）
- **output_representation**: control commands（加速度 + 车道决策）
- **action_space**: 连续（Scenario 1-2: 单维加速度/减速度；Scenario 3-6: [加速度, 车道决策]，车道决策∈{左变道, 保持, 右变道}）
- **safety_mechanism**: learned constraint（不确定性感知屏障机制 + Lagrangian 风险约束 + 可达性建模）
- **interpretability**: 风险场可视化（势能风险 f(s,a) 和不确定性分布提供决策依据的可解释性）
- **simulator_or_real_world**: SUMO（Scenario 1-4 城市交通）+ CARLA（Scenario 5-6 安全关键场景）
- **closed_loop_eval**: yes
- **driving_score**: Scenario 2 Flow-1: 1.00(0.00)；Scenario 4 混合流量: 0.87(0.05)；测试集 Scenario 4: 0.90(0.06)（来源：Table II, Table III）
- **collision_rate**: Scenario 2 Flow-1: 0.00(0.00)；Scenario 4 混合流量: 0.06(0.06)；测试集 Scenario 4: 0.05(0.07)（来源：Table II, Table III）

### 世界模型特化

- **model_type**: latent dynamics（多层博弈论世界模型，ensemble 对角高斯模型）
- **generation_modality**: latent（预测下一状态和代价的 latent 表示）
- **conditioning**: action-conditioned（基于当前状态和动作预测下一状态/代价）
- **rollout_horizon**: 自适应 horizon m*=clip(-u₂·σ̂+m_base, m_min, m_max)，高不确定性缩短、低不确定性延伸
- **controllability**: actor behavior（通过 K-level 博弈推理建模周围车辆的交互行为）
- **downstream_use**: RL training（模型生成虚拟经验用于策略训练 + 风险评估引导约束优化）
- **fidelity_metrics**: 未报告标准生成质量指标（FID/FVD 等），主要通过下游驾驶性能间接评估世界模型质量
- **architecture**: ensemble 对角高斯模型，K-level 递归推理结构
- **temporal_consistency**: yes（K-level 递归推理跨时间步保持交互行为预测的一致性；自适应 horizon 根据不确定性动态调整时序范围）

### IL 方法特化

- **il_paradigm**: 不涉及 IL
- **expert_data_source**: none（纯 RL 训练）
- **distribution_shift_handling**: 不涉及
- **policy_architecture**: MLP（actor-critic 网络 + 屏障网络 B(ψ)）
- **temporal_modeling**: K-level 博弈推理提供隐式时序建模（多步递归预测）

### Reward 设计深度

- **reward_type**: hybrid（手工设计基础奖励 + 世界模型预测风险塑形）
- **reward_granularity**: dense（每步速度奖励 + 代价信号 + 风险约束信号）
- **reward_aggregation**: constrained（效率奖励为目标函数，安全风险为约束条件）
- **reward_source**: hand-crafted（基础奖励）+ physics-model（博弈论世界模型预测的风险信号）
- **reward_space**: observation-space（基于状态向量计算奖励和风险）
- **reward_automation_level**: semi-auto（基础奖励手工设计，风险塑形由世界模型自动生成）
- **reward_robustness**: sim-to-real（SUMO 到 CARLA 跨仿真器验证）；reward-hacking-mitigation（屏障机制和约束优化防止智能体为追求奖励而忽视安全）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: Game-Theoretic Risk-Shaped Reinforcement Learning for Safe Autonomous Driving
  - **authors**: ['Dong Hu', 'Fenqing Hu', 'Lidong Yang', 'Chao Huang']
  - **year**: 2025
  - **venue**: arXiv preprint (under review)
  - **venue_tier**: tier_4
  - **arxiv_id**: 2510.10960
  - **doi**: 10.48550/arXiv.2510.10960
  - **url**: https://arxiv.org/abs/2510.10960
  - **code_repo**: https://github.com/DanielHu197/GTR2L（代码尚未发布，待论文接收后公开）
  - **project_page**: None
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 城市自动驾驶安全决策（无保护左转、交叉路口穿越、连续信号灯路口、复合场景、行人混合场景、高速紧急事件）
  - **key_contribution**: 提出 GTR2L 框架，整合四大核心组件：(1) 多层博弈论世界模型（K-level 递归推理）联合预测周围车辆交互行为及风险；(2) 基于预测不确定性的自适应 rollout horizon，高不确定性缩短、低不确定性延伸；(3) 不确定性感知的屏障机制（barrier mechanism）动态调节安全边界；(4) 风险约束策略优化。在 SUMO 和 CARLA 共 6 个场景中显著超越 SOTA 基线，包括人类驾驶员。
  - **research_question**: 如何在高度动态和复杂的交通环境中，使 RL 智能体同时平衡安全性、效率和适应性，尤其是在多智能体交互和突发危险频繁出现的场景？
- **method_overview**:   - **learning_paradigm**: model-based RL + safe RL
  - **modality**: 状态向量（车辆相对距离、方向、速度、航向角等 26 维 + 目标信息 + 交通信号）
  - **method_summary**: GTR2L 框架包含四个关键模块。(1) 多层博弈论世界模型：使用对角高斯模型集成（ensemble），通过 K-level 递归推理预测下一状态和代价，Level-0 直接预测，Level-k 递归整合前一层预测以捕捉交互效应。同时量化认知不确定性（ensemble 预测方差）和随机不确定性（模型本身方差），总不确定性 σ̂(s,a)=κ·√(σ²_a+σ²_e)，其中 κ 根据速度差动态放大以捕捉高风险交互。(2) 自适应预测 horizon：m*=clip(-u₂·σ̂+m_base, m_min, m_max)，高不确定性时缩短 horizon 限制误差累积，低不确定性时延长以深度推理。(3) 势能风险建模：f(s,a)=β·ĉ(s,a)+(1-β)·σ̂(s,a)（β=0.90），融合预测代价与不确定性。(4) 不确定性感知屏障机制：神经网络输出标量 b∈[0,1] 调节安全约束强度，调整后的相对距离 d̃'_i=max(d'_i - b̄, 0)。最终通过 Lagrangian 对偶变量 λ 进行风险约束策略优化。
- **evaluation**:   - **dataset**: SUMO 仿真 4 个城市场景（Scenario 1-4）+ CARLA 仿真 2 个安全关键场景（Scenario 5-6）。Scenario 1: 无保护左转（四向无信号灯路口）；Scenario 2: 直行穿越无信号灯路口；Scenario 3: 间隔 470m 的两个连续信号灯路口（Flow-1: 0.5 veh/s, Flow-2: 0.8 veh/s）；Scenario 4: 长距离复合场景（无信号灯路口→环岛→无信号灯路口→信号灯路口→高速匝道）；Scenario 5: CARLA 无保护左转含行人（10-15 辆车 20-50km/h，行人 1-1.5m/s）；Scenario 6: CARLA 高速紧急事件（15-25 辆车 40-70km/h，随机急停或变道切入）
  - **metrics**: Driving Score (DS)=η·SR+(1-η)·v/v_max (η=0.8)、Success Rate (SR)、Collision Rate (CR)、Violation Rate (VR)、Total Number of Collisions (TNC)、Mean Absolute Acceleration。代表性结果（来源：Table II, Table III）：Scenario 2 Flow-1 GTR2L DS=1.00(0.00) SR=1.00(0.00) CR=0.00(0.00) vs FNI-RL DS=0.96(0.04) SR=0.96(0.05) CR=0.04(0.04)；Scenario 4 混合流量 GTR2L DS=0.87(0.05) SR=0.94(0.06) CR=0.06(0.06) vs FNI-RL DS=0.79(0.08) SR=0.85(0.10) CR=0.14(0.09) vs SAC DS=0.72(0.12) SR=0.72(0.14) CR=0.25(0.13)；测试集 Scenario 4 GTR2L DS=0.90(0.06) SR=0.95(0.07) CR=0.05(0.07) vs IDM DS=0.45(0.17) SR=0.46(0.22) CR=0.32(0.19)。消融实验（Scenario 4）：完整方法碰撞率 6.0%，去除自适应 horizon +5%（11.0%），去除博弈推理 +5%（11.0%），两者均去除 +7.5%（13.5%），去除可达性约束 +3.5%（9.5%）。CARLA Scenario 5-6 中 GTR2L 成功率统计显著高于人类驾驶员（p<0.001）。
  - **baselines**: IDM（智能驾驶员模型，规则基线）、SAC（无约束 RL）、SAC-Lag（Lagrangian 约束 SAC）、SMBPO（安全模型基策略优化）、FNI-RL（恐惧神经启发 RL，SOTA 安全驾驶方法）、10 名持证人类驾驶员（高保真模拟器 + 方向盘踏板控制）
- **可复现性**:   - **code_available**: no（仓库已创建但代码待论文接收后公开）
  - **limitations**: 论文目前为 arXiv preprint，处于审稿阶段；代码尚未公开，可复现性待验证；K-level 推理的 K 值选择未明确说明 [uncertain]；SUMO 和 CARLA 场景设计为特定交通情境，对长尾分布外场景的泛化能力未充分讨论；人类驾驶员对比实验仅 10 人，样本量有限；观测空间依赖最近 6 辆邻居车辆（200m 范围），对更密集或更复杂交通场景的扩展性未测试。
- **rl_method**:   - **rl_paradigm**: model-based RL + safe RL
  - **policy_type**: actor-critic（Lagrangian 对偶约束优化 + 模型生成数据联合训练）
  - **reward_design**: hybrid（手工设计奖励 + 博弈论世界模型预测风险塑形）
  - **reward_components**: 速度奖励 r_v=v_ego/ω₁（ω₁=10 简单场景，ω₁=5 复杂场景）；导航奖励（到达目标 +100.0，未到达 -log(1+d_goal/d_max)）；代价函数 c=c_collision+c_violation（碰撞代价 1.0，闯红灯代价 1.0）；最终奖励 r̃=r-c。风险塑形项 f(s,a)=β·ĉ+(1-β)·σ̂ 作为约束信号引导策略优化。
  - **reward_conflict_handling**: 约束优化方式（constrained）：效率奖励为优化目标，安全风险为约束条件 E[f(s^m,a^m)]<=f₀（f₀=0.5），通过 Lagrangian 对偶变量 λ 自适应平衡
  - **curriculum_design**: 未显式提及课程学习，但自适应 rollout horizon 隐含从简单（短 horizon）到复杂（长 horizon）的渐进策略
  - **exploration_strategy**: 模型基 rollout 生成虚拟经验 + 真实交互经验联合训练；不确定性感知屏障机制在高不确定区域收紧安全边界，隐式限制危险探索
- **driving_specific**:   - **action_space**: 连续（Scenario 1-2: 单维加速度/减速度；Scenario 3-6: [加速度, 车道决策]，车道决策∈{左变道, 保持, 右变道}）
  - **observation_space**: vectorized（26 维车辆信息：最近 6 辆邻居车的相对距离 d_i、方向 φ_i、速度 v_i、航向角 θ_i + 自车速度 v_ego 和航向 θ_ego；目标距离信息；交通信号灯距离和相位）
  - **expert_data_source**: none（纯 RL 训练）
  - **simulator_or_real_world**: SUMO（Scenario 1-4 城市交通）+ CARLA（Scenario 5-6 安全关键场景）
  - **closed_loop_eval**: yes
  - **driving_score**: Scenario 2 Flow-1: 1.00(0.00)；Scenario 4 混合流量: 0.87(0.05)；测试集 Scenario 4: 0.90(0.06)（来源：Table II, Table III）
  - **route_completion**: None
  - **collision_rate**: Scenario 2 Flow-1: 0.00(0.00)；Scenario 4 混合流量: 0.06(0.06)；测试集 Scenario 4: 0.05(0.07)（来源：Table II, Table III）
  - **intervention_rate**: None
  - **long_horizon_planning**: yes（自适应 rollout horizon 根据不确定性动态调整预测深度；Scenario 4 为长距离复合场景）
- **planning_specific**:   - **planning_paradigm**: end-to-end（RL 策略结合博弈论世界模型直接输出驾驶动作）
  - **input_representation**: vectorized scene（26 维状态向量 + 目标/信号灯信息）
  - **output_representation**: control commands（加速度 + 车道决策）
  - **action_space**: 连续加速度 + 离散车道决策（hybrid）
  - **safety_mechanism**: learned constraint（不确定性感知屏障机制 + Lagrangian 风险约束 + 可达性建模）
  - **interpretability**: 风险场可视化（势能风险 f(s,a) 和不确定性分布提供决策依据的可解释性）
  - **simulator_or_real_world**: SUMO + CARLA
  - **closed_loop_eval**: yes
  - **driving_score**: 测试集 Scenario 4: 0.90(0.06)（来源：Table III）
  - **route_completion**: None
  - **collision_rate**: 测试集 Scenario 4: 0.05(0.07)（来源：Table III）
- **world_model_specific**:   - **model_type**: latent dynamics（多层博弈论世界模型，ensemble 对角高斯模型）
  - **generation_modality**: latent（预测下一状态和代价的 latent 表示）
  - **conditioning**: action-conditioned（基于当前状态和动作预测下一状态/代价）
  - **rollout_horizon**: 自适应 horizon m*=clip(-u₂·σ̂+m_base, m_min, m_max)，高不确定性缩短、低不确定性延伸
  - **controllability**: actor behavior（通过 K-level 博弈推理建模周围车辆的交互行为）
  - **downstream_use**: RL training（模型生成虚拟经验用于策略训练 + 风险评估引导约束优化）
  - **fidelity_metrics**: 未报告标准生成质量指标（FID/FVD 等），主要通过下游驾驶性能间接评估世界模型质量
  - **architecture**: ensemble 对角高斯模型，K-level 递归推理结构
  - **temporal_consistency**: yes（K-level 递归推理跨时间步保持交互行为预测的一致性；自适应 horizon 根据不确定性动态调整时序范围）
- **il_method**:   - **il_paradigm**: 不涉及 IL
  - **expert_data_source**: none
  - **distribution_shift_handling**: 不涉及
  - **policy_architecture**: MLP（actor-critic 网络 + 屏障网络 B(ψ)）
  - **temporal_modeling**: K-level 博弈推理提供隐式时序建模（多步递归预测）

### 参考来源

- https://arxiv.org/abs/2510.10960
- https://arxiv.org/html/2510.10960v1
- https://arxiv.org/pdf/2510.10960
- https://github.com/DanielHu197/GTR2L


---

## 9. GPUDrive: Data-driven, Multi-agent Driving Simulation at 1 Million FPS {#gpudrive}

### 论文基本信息

- **title**: GPUDrive: Data-driven, Multi-agent Driving Simulation at 1 Million FPS
- **authors**:   - Saman Kazemkhani (New York University)
  - Aarav Pandya (New York University)
  - Daphne Cornelisse (New York University)
  - Brennan Shacklett (Stanford University)
  - Eugene Vinitsky (New York University)
- **year**: 2025
- **venue**: ICLR 2025
- **venue_tier**: tier_1
- **arxiv_id**: 2408.01584
- **url**: https://arxiv.org/abs/2408.01584
- **code_repo**: https://github.com/Emerge-Lab/gpudrive
- **project_page**: https://sites.google.com/view/gpudrive/

### 研究定位

- **problem_type**: 系统论文 / benchmark
- **task**: 城市驾驶多智能体模拟 (urban driving multi-agent simulation)
- **key_contribution**: 基于 Madrona 游戏引擎构建的 GPU 加速多智能体驾驶模拟器，在消费级 GPU 上实现每秒超过 100 万步模拟，较 Nocturne 提速 25-40 倍。支持自定义观测、奖励和动力学函数，用 C++ 编写后编译为高性能 CUDA 内核，同时通过 Python 接口无缝访问。
- **research_question**: 如何突破多智能体强化学习在驾驶领域的算力瓶颈，使大规模多 agent 训练在分钟级别内完成？

### 方法概述

- **learning_paradigm**: RL
- **modality**: multi-modal (lidar / 人类视锥 / 径向滤波)
- **method_summary**: GPUDrive 是构建于 Madrona 游戏引擎之上的 GPU 加速多智能体模拟器。其核心思路是将观测函数、奖励函数和动力学函数直接用 C++ 实现，然后编译为高性能 CUDA 内核，在 GPU 上批量并行执行数百个驾驶场景。模拟器支持三种观测模式（径向、LiDAR、人类视锥），动作空间基于 Ackermann 自行车运动学模型，包含转向角和加速度控制。通过 Independent PPO (IPPO) 算法训练多智能体，在 Waymo Open Motion Dataset 的 10 万+ 场景上，10 个场景的训练可在 15 分钟内完成，1024 个场景约 200 分钟。

### 评估与结果

- **dataset**: Waymo Open Motion Dataset (WOMD)，包含超过 103,354 个多智能体交通场景
- **metrics**: 目标到达率 (Goal-reaching rate): 在 500 个训练场景子集上达到 95%，在特定场景子集上达到 97% (Figure 3-4)；模拟速度 (ASPS): 消费级 GPU 上 512 个世界时超过 100 万步/秒 (Figure 2)；训练效率: 10 个场景 < 15 分钟 vs Nocturne 约 10 小时 (Figure 3)；吞吐量: 每小时约 20.2 亿步 RL 经验
- **baselines**: Nocturne (CPU 版 + Pufferlib 16 核 CPU 加速版)、Waymax (JAX GPU 加速模拟器，因显存不足最多并行 32 个环境)

### 可复现性

- **code_available**: yes
- **limitations**: 不适用

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: PPO (Independent PPO / IPPO)
- **reward_design**: 手工设计，以目标到达为核心的稀疏奖励：agent 到达目标点（距离 < 可配置阈值 δ）获得奖励 1，否则为 0。可选配置碰撞惩罚、agent-vehicle 距离惩罚、agent-road 距离惩罚，但主实验中未使用。
- **reward_components**: 核心: 目标到达奖励 (reward=1 当 agent 距目标 < δ，否则 0)；可选（实验未启用）: 碰撞惩罚、agent-vehicle 距离惩罚、agent-road 距离惩罚
- **reward_conflict_handling**: 单目标设计，无冲突处理需求（主实验仅使用目标到达奖励）
- **curriculum_design**: 未涉及显式课程学习；通过逐步增加并行场景数量实现隐式扩展（从 10 场景到 1024 场景）
- **exploration_strategy**: PPO 内置的熵正则化 (entropy coefficient = 0.001)

### 驾驶特化

- **action_space**: 连续 (转向角 + 加速度)，基于 Ackermann 自行车运动学模型；也支持离散动作空间；另有简化双积分模型（来自 Waymax）支持完全可逆的模仿学习
- **observation_space**: 三种模式: 1) 径向滤波 (radius observation) — 固定半径内所有 agent 和道路对象；2) LiDAR — GPU 加速，360 度 3000 条射线；3) 人类视锥 — 120 度 FOV 内 3000 条射线，可通过动作旋转观测角度
- **expert_data_source**: human driving (Waymo Open Motion Dataset 真实人类驾驶日志)
- **simulator_or_real_world**: GPUDrive (自研 GPU 模拟器，基于 Madrona 引擎)

### 驾驶评测指标

- **closed_loop_eval**: yes
- **route_completion**: 目标到达率: 95% (500 个训练场景子集, Figure 3-4)；97% (特定已训练场景子集)
- **collision_rate**: 未直接报告碰撞率数值
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end (RL 直接学习策略)
- **input_representation**: vectorized scene (LiDAR 射线 / 径向观测 / 人类视锥)
- **output_representation**: control commands (转向角 + 加速度)
- **action_space**: 连续 (转向角 + 加速度)，基于 Ackermann 自行车运动学模型；也支持离散动作空间；另有简化双积分模型（来自 Waymax）支持完全可逆的模仿学习
- **safety_mechanism**: 碰撞时可配置终止 episode (collision-based episode termination)
- **interpretability**: none
- **simulator_or_real_world**: GPUDrive (自研 GPU 模拟器，基于 Madrona 引擎)
- **closed_loop_eval**: yes
- **route_completion**: 目标到达率: 95% (500 个训练场景子集, Figure 3-4)；97% (特定已训练场景子集)
- **collision_rate**: 未直接报告碰撞率数值

### 世界模型特化

- **model_type**: neural simulator (GPU 加速数据驱动模拟器)
- **generation_modality**: BEV (鸟瞰视角场景抽象)
- **conditioning**: action-conditioned (agent 动作驱动场景演化)
- **rollout_horizon**: 92 步 rollout (训练时)；基于 Waymo 场景长度
- **controllability**: trajectory / actor behavior (可控多 agent 行为，支持异构 agent 策略)
- **downstream_use**: RL training / closed-loop simulation
- **fidelity_metrics**: 目标到达率 95-97%；模拟速度 > 1M steps/sec
- **architecture**: C++/CUDA 原生实现 + Madrona 游戏引擎 (非神经网络世界模型)
- **temporal_consistency**: yes (基于物理运动学模型的时序一致性)

### IL 方法特化

- **il_paradigm**: BC (论文提及支持模仿学习，通过简化双积分模型实现完全可逆性)
- **expert_data_source**: human driving (Waymo Open Motion Dataset 真实人类驾驶日志)
- **distribution_shift_handling**: 未详述
- **policy_architecture**: MLP (IPPO 中使用的策略网络)
- **temporal_modeling**: 未详述

### Reward 设计深度

- **reward_type**: rule-based
- **reward_granularity**: dense
- **reward_aggregation**: weighted-sum
- **reward_source**: hand-crafted
- **reward_space**: observation-space
- **reward_automation_level**: semi-auto
- **reward_robustness**: 不适用（基准平台，reward 可自定义）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: GPUDrive: Data-driven, Multi-agent Driving Simulation at 1 Million FPS
  - **authors**: ['Saman Kazemkhani (New York University)', 'Aarav Pandya (New York University)', 'Daphne Cornelisse (New York University)', 'Brennan Shacklett (Stanford University)', 'Eugene Vinitsky (New York University)']
  - **year**: 2025
  - **venue**: ICLR 2025
  - **venue_tier**: tier_1
  - **arxiv_id**: 2408.01584
  - **doi**: None
  - **url**: https://arxiv.org/abs/2408.01584
  - **code_repo**: https://github.com/Emerge-Lab/gpudrive
  - **project_page**: https://sites.google.com/view/gpudrive/
- **research_positioning**:   - **problem_type**: 系统论文 / benchmark
  - **task**: 城市驾驶多智能体模拟 (urban driving multi-agent simulation)
  - **key_contribution**: 基于 Madrona 游戏引擎构建的 GPU 加速多智能体驾驶模拟器，在消费级 GPU 上实现每秒超过 100 万步模拟，较 Nocturne 提速 25-40 倍。支持自定义观测、奖励和动力学函数，用 C++ 编写后编译为高性能 CUDA 内核，同时通过 Python 接口无缝访问。
  - **research_question**: 如何突破多智能体强化学习在驾驶领域的算力瓶颈，使大规模多 agent 训练在分钟级别内完成？
- **method_overview**:   - **learning_paradigm**: RL
  - **modality**: multi-modal (lidar / 人类视锥 / 径向滤波)
  - **method_summary**: GPUDrive 是构建于 Madrona 游戏引擎之上的 GPU 加速多智能体模拟器。其核心思路是将观测函数、奖励函数和动力学函数直接用 C++ 实现，然后编译为高性能 CUDA 内核，在 GPU 上批量并行执行数百个驾驶场景。模拟器支持三种观测模式（径向、LiDAR、人类视锥），动作空间基于 Ackermann 自行车运动学模型，包含转向角和加速度控制。通过 Independent PPO (IPPO) 算法训练多智能体，在 Waymo Open Motion Dataset 的 10 万+ 场景上，10 个场景的训练可在 15 分钟内完成，1024 个场景约 200 分钟。
- **evaluation**:   - **dataset**: Waymo Open Motion Dataset (WOMD)，包含超过 103,354 个多智能体交通场景
  - **metrics**: 目标到达率 (Goal-reaching rate): 在 500 个训练场景子集上达到 95%，在特定场景子集上达到 97% (Figure 3-4)；模拟速度 (ASPS): 消费级 GPU 上 512 个世界时超过 100 万步/秒 (Figure 2)；训练效率: 10 个场景 < 15 分钟 vs Nocturne 约 10 小时 (Figure 3)；吞吐量: 每小时约 20.2 亿步 RL 经验
  - **baselines**: Nocturne (CPU 版 + Pufferlib 16 核 CPU 加速版)、Waymax (JAX GPU 加速模拟器，因显存不足最多并行 32 个环境)
- **rl_method**:   - **rl_paradigm**: online RL
  - **policy_type**: PPO (Independent PPO / IPPO)
  - **reward_design**: 手工设计，以目标到达为核心的稀疏奖励：agent 到达目标点（距离 < 可配置阈值 δ）获得奖励 1，否则为 0。可选配置碰撞惩罚、agent-vehicle 距离惩罚、agent-road 距离惩罚，但主实验中未使用。
  - **reward_components**: 核心: 目标到达奖励 (reward=1 当 agent 距目标 < δ，否则 0)；可选（实验未启用）: 碰撞惩罚、agent-vehicle 距离惩罚、agent-road 距离惩罚
  - **reward_conflict_handling**: 单目标设计，无冲突处理需求（主实验仅使用目标到达奖励）
  - **curriculum_design**: 未涉及显式课程学习；通过逐步增加并行场景数量实现隐式扩展（从 10 场景到 1024 场景）
  - **exploration_strategy**: PPO 内置的熵正则化 (entropy coefficient = 0.001)
- **driving_specific**:   - **action_space**: 连续 (转向角 + 加速度)，基于 Ackermann 自行车运动学模型；也支持离散动作空间；另有简化双积分模型（来自 Waymax）支持完全可逆的模仿学习
  - **observation_space**: 三种模式: 1) 径向滤波 (radius observation) — 固定半径内所有 agent 和道路对象；2) LiDAR — GPU 加速，360 度 3000 条射线；3) 人类视锥 — 120 度 FOV 内 3000 条射线，可通过动作旋转观测角度
  - **expert_data_source**: human driving (Waymo Open Motion Dataset 真实人类驾驶日志)
  - **simulator_or_real_world**: GPUDrive (自研 GPU 模拟器，基于 Madrona 引擎)
- **driving_metrics**:   - **closed_loop_eval**: yes
  - **driving_score**: None
  - **route_completion**: 目标到达率: 95% (500 个训练场景子集, Figure 3-4)；97% (特定已训练场景子集)
  - **collision_rate**: 未直接报告碰撞率数值
  - **intervention_rate**: None
  - **long_horizon_planning**: 未提及
- **planning_specific**:   - **planning_paradigm**: end-to-end (RL 直接学习策略)
  - **input_representation**: vectorized scene (LiDAR 射线 / 径向观测 / 人类视锥)
  - **output_representation**: control commands (转向角 + 加速度)
  - **action_space**: 连续控制 (转向角 + 加速度) / 可选离散
  - **safety_mechanism**: 碰撞时可配置终止 episode (collision-based episode termination)
  - **interpretability**: none
  - **simulator_or_real_world**: GPUDrive (自研模拟器)
  - **closed_loop_eval**: yes
  - **driving_score**: None
  - **route_completion**: 95-97% 目标到达率
  - **collision_rate**: None
- **world_model_specific**:   - **model_type**: neural simulator (GPU 加速数据驱动模拟器)
  - **generation_modality**: BEV (鸟瞰视角场景抽象)
  - **conditioning**: action-conditioned (agent 动作驱动场景演化)
  - **rollout_horizon**: 92 步 rollout (训练时)；基于 Waymo 场景长度
  - **controllability**: trajectory / actor behavior (可控多 agent 行为，支持异构 agent 策略)
  - **downstream_use**: RL training / closed-loop simulation
  - **fidelity_metrics**: 目标到达率 95-97%；模拟速度 > 1M steps/sec
  - **architecture**: C++/CUDA 原生实现 + Madrona 游戏引擎 (非神经网络世界模型)
  - **temporal_consistency**: yes (基于物理运动学模型的时序一致性)
- **il_method**:   - **il_paradigm**: BC (论文提及支持模仿学习，通过简化双积分模型实现完全可逆性)
  - **expert_data_source**: human (Waymo Open Motion Dataset)
  - **distribution_shift_handling**: 未详述
  - **policy_architecture**: MLP (IPPO 中使用的策略网络)
  - **temporal_modeling**: 未详述

### 参考来源

- https://arxiv.org/abs/2408.01584
- https://arxiv.org/html/2408.01584v1
- https://github.com/Emerge-Lab/gpudrive
- https://sites.google.com/view/gpudrive/
- https://huggingface.co/papers/2408.01584


---

## 10. Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies {#imagine-2-drive}

### 论文基本信息

- **title**: Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies
- **authors**: Anant Garg, K. Madhava Krishna
- **year**: 2025
- **venue**: IROS 2025
- **venue_tier**: tier_1
- **arxiv_id**: 2411.10171
- **url**: https://arxiv.org/abs/2411.10171
- **code_repo**: 未公开
- **project_page**: https://imagine-2-drive.github.io/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（高速公路多车道场景）
- **key_contribution**: 提出 Imagine-2-Drive 框架，包含基于 Stable Video Diffusion 的高保真世界模型 DiffDreamer 和多模态扩散策略执行器 DPA（Diffusion Policy Actor）。DiffDreamer 通过单次前向传播同时生成所有未来帧以减少误差累积，DPA 建模多模态轨迹分布以处理复杂驾驶决策。
- **research_question**: 如何构建高保真世界模型克服现有模型低预测保真度和累积误差问题，同时设计多模态策略网络捕捉驾驶决策的多模态特性？

### 方法概述

- **learning_paradigm**: model-based RL
- **modality**: camera（前视 RGB 单目相机）
- **method_summary**: Imagine-2-Drive 包含两个核心组件：(1) DiffDreamer 世界模型，基于 Stable Video Diffusion（SVD）预训练的 Vista 模型微调，用前 P 帧真实观测替换噪声帧并与当前观测重复拼接作为条件，通过单次前向传播同时预测 H 帧未来观测，损失函数包含扩散重建损失、动态增强损失和结构保持损失，并附加 MLP 奖励预测头。(2) DPA 扩散策略执行器，采用 U-Net 架构和 DDIM 50 步去噪采样，将去噪过程建模为 K 步 MDP，仅在最终去噪步分配奖励。状态编码器使用 EfficientNet-B0 + 4 层 Transformer 生成 32 维嵌入。策略在冻结世界模型的想象空间中用 PPO 训练，迭代交替更新世界模型和策略。

### 评估与结果

- **dataset**: CARLA v0.9.11 模拟器（Town04，10 条多样化路线）
- **metrics**:   - **主要对比（Table I）**: {'Imagine-2-Drive': {'成功率': '83.33%', '违规次数/km': '0.70', '路线完成率': '82.13%'}, 'Dreamer-V3': {'成功率': '63.33%', '违规次数/km': '1.52', '路线完成率': '67.53%'}, 'Iso-Dreamer': {'成功率': '56.66%', '违规次数/km': '1.65', '路线完成率': '60.33%'}, 'PPO': {'成功率': '16.66%', '违规次数/km': '4.61', '路线完成率': '50.02%'}, 'DQN': {'成功率': '0.0%', '违规次数/km': '6.27', '路线完成率': '27.63%'}}
  - **世界模型预测保真度（Table III）**: {'DiffDreamer_FID': '17.09', 'DiffDreamer_FVD': '130.39', 'DreamerV3_FID': '89.29', 'DreamerV3_FVD': '324.07', 'IsoDreamer_FID': '102.24', 'IsoDreamer_FVD': '421.56', 'DriveGAN_FID': '67.1', 'DriveGAN_FVD': '281.9'}
  - **消融实验（Table II）**: {'DPA+IsoDreamer': {'成功率': '73.33%', '违规次数/km': '1.17', '路线完成率': '70.87%'}, 'DPA+DreamerV3': {'成功率': '83.33%', '违规次数/km': '0.97', '路线完成率': '75.09%'}}
- **baselines**:   - DreamerV3（RSSM 状态空间模型）
  - Iso-Dreamer（可控/不可控场景分解）
  - DQN（无模型深度 Q 网络）
  - PPO（无模型近端策略优化）
  - DriveGAN（生成对抗世界模型）

### 可复现性

- **code_available**: no
- **limitations**: 仅在 CARLA 模拟器 Town04 单一场景评测；使用单目前视 RGB 输入；固定自车速度 7 km/h（PID 控制器）；动作空间简化为 11 个离散横向位移 bin；训练需要 4 块 A100 GPU 28 小时；未在真实世界数据上验证。

### RL 方法特化

- **rl_paradigm**: model-based RL
- **policy_type**: diffusion policy（U-Net 架构 DDIM 50 步去噪）+ PPO 策略优化
- **reward_design**: 手工设计 + learned reward（MLP 奖励预测头）
- **reward_components**:   - **速度奖励**: 自车速度沿道路方向投影 * Δt
  - **碰撞惩罚**: ξ₁=1, 碰撞代价=10
  - **横向偏移惩罚**: ξ₂=1, |ΔY|
  - **常数奖励**: c=1（每步存活奖励）
  - **完整公式**: r_t = v_ego^T * û_h * Δt - ξ₁|Collision_Cost| - ξ₂|ΔY| + c
- **reward_conflict_handling**: weighted-sum（安全惩罚与进度奖励的加权组合）
- **curriculum_design**: 未提及
- **exploration_strategy**: DPA 扩散策略本身建模多模态轨迹分布，提供隐式探索能力

### 驾驶特化

- **action_space**: 离散 waypoint：横向位移 ΔY ∈ (-0.5, 0.5) 米离散化为 11 个 bin，纵向固定 ΔX=1 米/步，one-hot 编码
- **observation_space**: 前视 RGB 图像，EfficientNet-B0 编码 + 4 层 Transformer（4 头，2048 FF 维度）→ 32 维嵌入，上下文长度 P=5 帧
- **expert_data_source**: none（纯 RL，随机策略生成初始数据后在想象空间训练）
- **simulator_or_real_world**: CARLA v0.9.11

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 未使用标准 driving score
- **route_completion**: 82.13%（Table I）
- **collision_rate**: 违规次数 0.70 次/km（Table I）
- **intervention_rate**: 未提及
- **long_horizon_planning**: yes（通过世界模型 H 步未来预测实现长视野规划）

### 规划特化

- **planning_paradigm**: end-to-end
- **input_representation**: 前视 RGB 图像 + 历史帧序列
- **output_representation**: waypoints（局部坐标系下的横向位移序列）
- **action_space**: 离散 waypoint：横向位移 ΔY ∈ (-0.5, 0.5) 米离散化为 11 个 bin，纵向固定 ΔX=1 米/步，one-hot 编码
- **safety_mechanism**: none
- **interpretability**: intermediate representation（世界模型生成的未来观测帧可用于可解释性）
- **simulator_or_real_world**: CARLA v0.9.11
- **closed_loop_eval**: yes
- **driving_score**: 未使用标准 driving score
- **route_completion**: 82.13%（Table I）
- **collision_rate**: 违规次数 0.70 次/km（Table I）

### 世界模型特化

- **model_type**: video prediction（基于 Stable Video Diffusion 的高保真视频预测）
- **generation_modality**: video（未来 RGB 帧序列）
- **conditioning**: action-conditioned（通过 Fourier 轨迹编码注入动作条件）
- **controllability**: trajectory（通过轨迹条件控制未来场景生成）
- **downstream_use**: RL training（在冻结世界模型想象空间中训练 DPA 策略）
- **fidelity_metrics**: FID 17.09 / FVD 130.39（Table III，远优于 DreamerV3 的 89.29/324.07）
- **architecture**: diffusion（基于 Stable Video Diffusion / Vista 模型微调，损失 = 扩散重建 + 动态增强 + 结构保持 + 奖励预测）
- **temporal_consistency**: yes（通过真实历史帧替换噪声帧 + 结构保持损失维护时空一致性）

### IL 方法特化

- **il_paradigm**: 其他（非 IL 方法，纯 model-based RL）
- **expert_data_source**: none（纯 RL，随机策略生成初始数据后在想象空间训练）
- **distribution_shift_handling**: none（纯 RL）
- **policy_architecture**: diffusion（U-Net 架构 + DDIM 50 步去噪采样）
- **temporal_modeling**: history stacking（P=5 帧历史上下文通过 EfficientNet-B0 + Transformer 编码）

### Reward 设计深度

- **reward_type**: world-model-predicted
- **reward_granularity**: dense
- **reward_aggregation**: weighted-sum
- **reward_source**: hand-crafted
- **reward_space**: latent-space
- **reward_automation_level**: fully-manual
- **reward_robustness**: 不适用

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: Stable Video Diffusion (世界模型骨干)
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies
  - **authors**: ['Anant Garg', 'K. Madhava Krishna']
  - **year**: 2025
  - **venue**: IROS 2025
  - **venue_tier**: tier_1
  - **arxiv_id**: 2411.10171
  - **doi**: 未确认
  - **url**: https://arxiv.org/abs/2411.10171
  - **code_repo**: 未公开
  - **project_page**: https://imagine-2-drive.github.io/
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 城市自动驾驶（高速公路多车道场景）
  - **key_contribution**: 提出 Imagine-2-Drive 框架，包含基于 Stable Video Diffusion 的高保真世界模型 DiffDreamer 和多模态扩散策略执行器 DPA（Diffusion Policy Actor）。DiffDreamer 通过单次前向传播同时生成所有未来帧以减少误差累积，DPA 建模多模态轨迹分布以处理复杂驾驶决策。
  - **research_question**: 如何构建高保真世界模型克服现有模型低预测保真度和累积误差问题，同时设计多模态策略网络捕捉驾驶决策的多模态特性？
- **method_overview**:   - **learning_paradigm**: model-based RL
  - **modality**: camera（前视 RGB 单目相机）
  - **method_summary**: Imagine-2-Drive 包含两个核心组件：(1) DiffDreamer 世界模型，基于 Stable Video Diffusion（SVD）预训练的 Vista 模型微调，用前 P 帧真实观测替换噪声帧并与当前观测重复拼接作为条件，通过单次前向传播同时预测 H 帧未来观测，损失函数包含扩散重建损失、动态增强损失和结构保持损失，并附加 MLP 奖励预测头。(2) DPA 扩散策略执行器，采用 U-Net 架构和 DDIM 50 步去噪采样，将去噪过程建模为 K 步 MDP，仅在最终去噪步分配奖励。状态编码器使用 EfficientNet-B0 + 4 层 Transformer 生成 32 维嵌入。策略在冻结世界模型的想象空间中用 PPO 训练，迭代交替更新世界模型和策略。
- **evaluation**:   - **dataset**: CARLA v0.9.11 模拟器（Town04，10 条多样化路线）
  - **metrics**: {'主要对比（Table I）': {'Imagine-2-Drive': {'成功率': '83.33%', '违规次数/km': '0.70', '路线完成率': '82.13%'}, 'Dreamer-V3': {'成功率': '63.33%', '违规次数/km': '1.52', '路线完成率': '67.53%'}, 'Iso-Dreamer': {'成功率': '56.66%', '违规次数/km': '1.65', '路线完成率': '60.33%'}, 'PPO': {'成功率': '16.66%', '违规次数/km': '4.61', '路线完成率': '50.02%'}, 'DQN': {'成功率': '0.0%', '违规次数/km': '6.27', '路线完成率': '27.63%'}}, '世界模型预测保真度（Table III）': {'DiffDreamer_FID': '17.09', 'DiffDreamer_FVD': '130.39', 'DreamerV3_FID': '89.29', 'DreamerV3_FVD': '324.07', 'IsoDreamer_FID': '102.24', 'IsoDreamer_FVD': '421.56', 'DriveGAN_FID': '67.1', 'DriveGAN_FVD': '281.9'}, '消融实验（Table II）': {'DPA+IsoDreamer': {'成功率': '73.33%', '违规次数/km': '1.17', '路线完成率': '70.87%'}, 'DPA+DreamerV3': {'成功率': '83.33%', '违规次数/km': '0.97', '路线完成率': '75.09%'}}}
  - **baselines**: ['DreamerV3（RSSM 状态空间模型）', 'Iso-Dreamer（可控/不可控场景分解）', 'DQN（无模型深度 Q 网络）', 'PPO（无模型近端策略优化）', 'DriveGAN（生成对抗世界模型）']
- **可复现性**:   - **code_available**: no
  - **limitations**: 仅在 CARLA 模拟器 Town04 单一场景评测；使用单目前视 RGB 输入；固定自车速度 7 km/h（PID 控制器）；动作空间简化为 11 个离散横向位移 bin；训练需要 4 块 A100 GPU 28 小时；未在真实世界数据上验证。
- **provenance**:   - **_sources**: ['https://arxiv.org/abs/2411.10171', 'https://arxiv.org/html/2411.10171', 'https://imagine-2-drive.github.io/']
  - **_evidence**: {'metrics': 'Table I (主要对比), Table II (消融), Table III (预测保真度), Figure 7 (上下文长度分析)', 'method_details': 'Section III (DiffDreamer + DPA 架构), Section III-A (世界模型), Section III-B (策略网络)', 'reward_function': 'Section III-C (Equation 10)', 'venue': '项目主页确认 IROS 2025 Accepted'}
- **rl_method**:   - **rl_paradigm**: model-based RL
  - **policy_type**: diffusion policy（U-Net 架构 DDIM 50 步去噪）+ PPO 策略优化
  - **reward_design**: 手工设计 + learned reward（MLP 奖励预测头）
  - **reward_components**: {'速度奖励': '自车速度沿道路方向投影 * Δt', '碰撞惩罚': 'ξ₁=1, 碰撞代价=10', '横向偏移惩罚': 'ξ₂=1, |ΔY|', '常数奖励': 'c=1（每步存活奖励）', '完整公式': 'r_t = v_ego^T * û_h * Δt - ξ₁|Collision_Cost| - ξ₂|ΔY| + c'}
  - **reward_conflict_handling**: weighted-sum（安全惩罚与进度奖励的加权组合）
  - **curriculum_design**: 未提及
  - **exploration_strategy**: DPA 扩散策略本身建模多模态轨迹分布，提供隐式探索能力
- **driving_specific**:   - **action_space**: 离散 waypoint：横向位移 ΔY ∈ (-0.5, 0.5) 米离散化为 11 个 bin，纵向固定 ΔX=1 米/步，one-hot 编码
  - **observation_space**: 前视 RGB 图像，EfficientNet-B0 编码 + 4 层 Transformer（4 头，2048 FF 维度）→ 32 维嵌入，上下文长度 P=5 帧
  - **expert_data_source**: none（纯 RL，随机策略生成初始数据后在想象空间训练）
  - **simulator_or_real_world**: CARLA v0.9.11
- **driving_metrics**:   - **closed_loop_eval**: yes
  - **driving_score**: 未使用标准 driving score
  - **route_completion**: 82.13%（Table I）
  - **collision_rate**: 违规次数 0.70 次/km（Table I）
  - **intervention_rate**: 未提及
  - **long_horizon_planning**: yes（通过世界模型 H 步未来预测实现长视野规划）
- **planning_specific**:   - **planning_paradigm**: end-to-end
  - **input_representation**: 前视 RGB 图像 + 历史帧序列
  - **output_representation**: waypoints（局部坐标系下的横向位移序列）
  - **action_space**: 离散 waypoint（11 个 bin）
  - **safety_mechanism**: none
  - **interpretability**: intermediate representation（世界模型生成的未来观测帧可用于可解释性）
  - **simulator_or_real_world**: CARLA v0.9.11
  - **closed_loop_eval**: yes
  - **driving_score**: 未使用
  - **route_completion**: 82.13%（Table I）
  - **collision_rate**: 0.70 次/km（Table I）
- **world_model_specific**:   - **model_type**: video prediction（基于 Stable Video Diffusion 的高保真视频预测）
  - **generation_modality**: video（未来 RGB 帧序列）
  - **conditioning**: action-conditioned（通过 Fourier 轨迹编码注入动作条件）
  - **rollout_horizon**: H 帧未来预测（单次前向传播同时生成）
  - **controllability**: trajectory（通过轨迹条件控制未来场景生成）
  - **downstream_use**: RL training（在冻结世界模型想象空间中训练 DPA 策略）
  - **fidelity_metrics**: FID 17.09 / FVD 130.39（Table III，远优于 DreamerV3 的 89.29/324.07）
  - **architecture**: diffusion（基于 Stable Video Diffusion / Vista 模型微调，损失 = 扩散重建 + 动态增强 + 结构保持 + 奖励预测）
  - **temporal_consistency**: yes（通过真实历史帧替换噪声帧 + 结构保持损失维护时空一致性）
- **il_method**:   - **il_paradigm**: 其他（非 IL 方法，纯 model-based RL）
  - **expert_data_source**: none
  - **distribution_shift_handling**: none（纯 RL）
  - **policy_architecture**: diffusion（U-Net 架构 + DDIM 50 步去噪采样）
  - **temporal_modeling**: history stacking（P=5 帧历史上下文通过 EfficientNet-B0 + Transformer 编码）


---

## 11. InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement {#indrive}

### 论文基本信息

- **title**: InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement
- **authors**: Feeza Khan Khanzada, Jaerock Kwon
- **year**: 2025
- **venue**: arXiv preprint
- **venue_tier**: tier_4
- **arxiv_id**: 2512.18850
- **url**: https://arxiv.org/abs/2512.18850
- **code_repo**: 未公开
- **project_page**: 无

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（车道跟随、碰撞避免）
- **key_contribution**: 提出 InDRiVE，一种基于 DreamerV3 的 MBRL 框架，利用潜空间集成不一致（latent ensemble disagreement）作为内在动机信号进行无奖励预训练，实现零样本迁移至未见城镇，少样本适配下游驾驶任务（车道跟随、碰撞避免）。
- **research_question**: 能否仅通过内在动机（不依赖任务特定奖励信号）预训练世界模型和探索策略，使其习得可泛化的驾驶表征，并在未见环境中实现零样本/少样本迁移？

### 方法概述

- **learning_paradigm**: model-based RL
- **modality**: camera（语义分割图像）
- **method_summary**: InDRiVE 采用 DreamerV3 架构的循环状态空间模型（RSSM）作为世界模型骨干，训练 K=8 个轻量级预测器集成，通过计算 1024 维离散潜空间（32 个分类变量 x 32 个类别）上的集成方差作为内在奖励信号。第一阶段在 CARLA Town01 中进行 500k 步无奖励预训练，探索策略通过想象空间中的 actor-critic 最大化内在回报。第二阶段冻结动力学模型和内在模块，仅用 10k 步少量任务奖励微调任务策略和价值网络，实现车道跟随和碰撞避免等下游任务的快速适配。

### 评估与结果

- **dataset**: CARLA 模拟器（Town01 训练，Town02 零样本测试）
- **metrics**:   - **零样本迁移成功率（Table III）**: {'InDRiVE_Town01': '75.65%', 'InDRiVE_Town02': '73.20%', '泛化差距': '2.45 个百分点', 'ICM_Town01': '62.58%', 'ICM_Town02': '48.61%', 'ICM_泛化差距': '13.97 个百分点', 'RND_Town01': '68.58%', 'RND_Town02': '55.83%', 'RND_泛化差距': '12.75 个百分点'}
  - **少样本车道跟随成功率（Table IV）**: {'InDRiVE_Town01': '97.59%', 'InDRiVE_Town02': '93.67%', 'DreamerV3_Town01': '100.00%', 'DreamerV3_Town02': '89.01%'}
  - **少样本碰撞避免成功率（Table V）**: {'InDRiVE_Town01': '96.43%', 'InDRiVE_Town02': '94.78%', 'DreamerV3_Town01': '92.12%', 'DreamerV3_Town02': '88.38%'}
- **baselines**: DreamerV3（任务特定训练，510k 步）, DreamerV3+ICM（预测误差好奇心）, DreamerV3+RND（随机网络蒸馏）

### 可复现性

- **code_available**: no
- **limitations**: 仅限于 CARLA Town01→Town02 迁移、语义分割观测和简化离散控制空间；结果是城镇/布局迁移的受控实验证据，非完整驾驶栈；未在 RGB 观测、连续控制、更多城镇或天气变化上评测；未进行 sim-to-real 迁移验证。

### RL 方法特化

- **rl_paradigm**: model-based RL
- **policy_type**: actor-critic（想象空间中的独立探索策略和任务策略）
- **reward_design**: intrinsic-motivation（内在动机：潜空间集成不一致）+ 手工设计（下游任务奖励）
- **reward_components**:   - **内在奖励**: K=8 集成预测器在 1024 维离散潜空间上的均值方差
  - **车道跟随外部奖励（Table I）**: 路点进度权重 1.0、目标速度 5.0 m/s、速度奖励缩放 0.05、车道保持惩罚 2.0、碰撞惩罚 30.0、到达奖励 100、时间惩罚 0.01
  - **碰撞避免外部奖励（Table I）**: 路点进度权重 0.5、目标速度 3.0 m/s、速度奖励缩放 0.03、车道保持惩罚 1.0、碰撞惩罚 80.0、到达奖励 100、时间惩罚 0.01
- **reward_conflict_handling**: 两阶段分离：预训练阶段纯内在奖励（α=1.0），微调阶段纯外部奖励（α=0.0），无需多目标冲突处理
- **curriculum_design**: 流量密度课程：每 10k 步从 {5, 10, 20} 辆车中重新采样交通密度
- **exploration_strategy**: 潜空间集成不一致（ensemble disagreement）驱动的好奇心探索，K=8 个轻量级预测器的均值方差作为内在奖励

### 驾驶特化

- **action_space**: 离散控制，9 个动作组合：油门 {0.0, 0.2, 0.3} x 转向 {-0.3, 0.0, 0.3}，制动固定为 0.0
- **observation_space**: 128x128 前视语义分割图像，归一化至 [0,1]
- **expert_data_source**: none（无奖励预训练，不使用专家数据）
- **simulator_or_real_world**: CARLA 0.9.15

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 未使用标准 driving score
- **route_completion**: 未单独报告
- **collision_rate**: 碰撞避免成功率 InDRiVE: Town01 96.43% / Town02 94.78%（Table V）
- **intervention_rate**: 未提及
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end
- **input_representation**: 语义分割图像（128x128）
- **output_representation**: 离散控制命令（油门+转向）
- **action_space**: 离散控制，9 个动作组合：油门 {0.0, 0.2, 0.3} x 转向 {-0.3, 0.0, 0.3}，制动固定为 0.0
- **safety_mechanism**: none（依赖学习到的策略）
- **interpretability**: none
- **simulator_or_real_world**: CARLA 0.9.15
- **closed_loop_eval**: yes
- **driving_score**: 未使用标准 driving score
- **route_completion**: 未单独报告
- **collision_rate**: 碰撞避免成功率 InDRiVE: Town01 96.43% / Town02 94.78%（Table V）

### 世界模型特化

- **model_type**: latent dynamics（RSSM 循环状态空间模型）
- **generation_modality**: latent（离散随机潜空间 + 确定性隐状态）
- **conditioning**: action-conditioned
- **rollout_horizon**: 想象轨迹 H=15 步
- **controllability**: 动作条件生成
- **downstream_use**: RL training（想象空间中训练 actor-critic）
- **fidelity_metrics**: 未报告生成质量指标
- **architecture**: RSSM（DreamerV3 骨干）：32 个分类变量 x 32 个类别的离散随机潜空间
- **temporal_consistency**: yes（通过 RSSM 循环结构维护时序一致性）

### IL 方法特化

- **il_paradigm**: 其他（非 IL 方法，纯 RL）
- **expert_data_source**: none（无奖励预训练，不使用专家数据）
- **distribution_shift_handling**: none（纯 RL，无需处理 IL 分布偏移）
- **policy_architecture**: MLP（想象空间中的 actor-critic）
- **temporal_modeling**: RSSM 循环状态维护时序信息

### Reward 设计深度

- **reward_type**: hybrid
- **reward_granularity**: dense
- **reward_aggregation**: single
- **reward_source**: intrinsic-motivation
- **reward_space**: latent-space
- **reward_automation_level**: fully-auto
- **reward_robustness**: reward-hacking-mitigation

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: InDRiVE: Reward-Free World-Model Pretraining for Autonomous Driving via Latent Disagreement
  - **authors**: ['Feeza Khan Khanzada', 'Jaerock Kwon']
  - **year**: 2025
  - **venue**: arXiv preprint
  - **venue_tier**: tier_4
  - **arxiv_id**: 2512.18850
  - **doi**: 10.48550/arXiv.2512.18850
  - **url**: https://arxiv.org/abs/2512.18850
  - **code_repo**: 未公开
  - **project_page**: 无
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 城市自动驾驶（车道跟随、碰撞避免）
  - **key_contribution**: 提出 InDRiVE，一种基于 DreamerV3 的 MBRL 框架，利用潜空间集成不一致（latent ensemble disagreement）作为内在动机信号进行无奖励预训练，实现零样本迁移至未见城镇，少样本适配下游驾驶任务（车道跟随、碰撞避免）。
  - **research_question**: 能否仅通过内在动机（不依赖任务特定奖励信号）预训练世界模型和探索策略，使其习得可泛化的驾驶表征，并在未见环境中实现零样本/少样本迁移？
- **method_overview**:   - **learning_paradigm**: model-based RL
  - **modality**: camera（语义分割图像）
  - **method_summary**: InDRiVE 采用 DreamerV3 架构的循环状态空间模型（RSSM）作为世界模型骨干，训练 K=8 个轻量级预测器集成，通过计算 1024 维离散潜空间（32 个分类变量 x 32 个类别）上的集成方差作为内在奖励信号。第一阶段在 CARLA Town01 中进行 500k 步无奖励预训练，探索策略通过想象空间中的 actor-critic 最大化内在回报。第二阶段冻结动力学模型和内在模块，仅用 10k 步少量任务奖励微调任务策略和价值网络，实现车道跟随和碰撞避免等下游任务的快速适配。
- **evaluation**:   - **dataset**: CARLA 模拟器（Town01 训练，Town02 零样本测试）
  - **metrics**: {'零样本迁移成功率（Table III）': {'InDRiVE_Town01': '75.65%', 'InDRiVE_Town02': '73.20%', '泛化差距': '2.45 个百分点', 'ICM_Town01': '62.58%', 'ICM_Town02': '48.61%', 'ICM_泛化差距': '13.97 个百分点', 'RND_Town01': '68.58%', 'RND_Town02': '55.83%', 'RND_泛化差距': '12.75 个百分点'}, '少样本车道跟随成功率（Table IV）': {'InDRiVE_Town01': '97.59%', 'InDRiVE_Town02': '93.67%', 'DreamerV3_Town01': '100.00%', 'DreamerV3_Town02': '89.01%'}, '少样本碰撞避免成功率（Table V）': {'InDRiVE_Town01': '96.43%', 'InDRiVE_Town02': '94.78%', 'DreamerV3_Town01': '92.12%', 'DreamerV3_Town02': '88.38%'}}
  - **baselines**: ['DreamerV3（任务特定训练，510k 步）', 'DreamerV3+ICM（预测误差好奇心）', 'DreamerV3+RND（随机网络蒸馏）']
- **可复现性**:   - **code_available**: no
  - **limitations**: 仅限于 CARLA Town01→Town02 迁移、语义分割观测和简化离散控制空间；结果是城镇/布局迁移的受控实验证据，非完整驾驶栈；未在 RGB 观测、连续控制、更多城镇或天气变化上评测；未进行 sim-to-real 迁移验证。
- **provenance**:   - **_sources**: ['https://arxiv.org/abs/2512.18850', 'https://arxiv.org/html/2512.18850']
  - **_evidence**: {'metrics': 'Table III (零样本), Table IV (车道跟随), Table V (碰撞避免), Table VI (泛化差距)', 'hyperparameters': 'Table II', 'reward_weights': 'Table I', 'method_details': 'Section III, Section IV', 'limitations': 'Section VI'}
- **rl_method**:   - **rl_paradigm**: model-based RL
  - **policy_type**: actor-critic（想象空间中的独立探索策略和任务策略）
  - **reward_design**: intrinsic-motivation（内在动机：潜空间集成不一致）+ 手工设计（下游任务奖励）
  - **reward_components**: {'内在奖励': 'K=8 集成预测器在 1024 维离散潜空间上的均值方差', '车道跟随外部奖励（Table I）': '路点进度权重 1.0、目标速度 5.0 m/s、速度奖励缩放 0.05、车道保持惩罚 2.0、碰撞惩罚 30.0、到达奖励 100、时间惩罚 0.01', '碰撞避免外部奖励（Table I）': '路点进度权重 0.5、目标速度 3.0 m/s、速度奖励缩放 0.03、车道保持惩罚 1.0、碰撞惩罚 80.0、到达奖励 100、时间惩罚 0.01'}
  - **reward_conflict_handling**: 两阶段分离：预训练阶段纯内在奖励（α=1.0），微调阶段纯外部奖励（α=0.0），无需多目标冲突处理
  - **curriculum_design**: 流量密度课程：每 10k 步从 {5, 10, 20} 辆车中重新采样交通密度
  - **exploration_strategy**: 潜空间集成不一致（ensemble disagreement）驱动的好奇心探索，K=8 个轻量级预测器的均值方差作为内在奖励
- **driving_specific**:   - **action_space**: 离散控制，9 个动作组合：油门 {0.0, 0.2, 0.3} x 转向 {-0.3, 0.0, 0.3}，制动固定为 0.0
  - **observation_space**: 128x128 前视语义分割图像，归一化至 [0,1]
  - **expert_data_source**: none（无奖励预训练，不使用专家数据）
  - **simulator_or_real_world**: CARLA 0.9.15
- **driving_metrics**:   - **closed_loop_eval**: yes
  - **driving_score**: 未使用标准 driving score
  - **route_completion**: 未单独报告
  - **collision_rate**: 碰撞避免成功率 InDRiVE: Town01 96.43% / Town02 94.78%（Table V）
  - **intervention_rate**: 未提及
  - **long_horizon_planning**: 未提及
- **planning_specific**:   - **planning_paradigm**: end-to-end
  - **input_representation**: 语义分割图像（128x128）
  - **output_representation**: 离散控制命令（油门+转向）
  - **action_space**: 离散：9 个动作组合
  - **safety_mechanism**: none（依赖学习到的策略）
  - **interpretability**: none
  - **simulator_or_real_world**: CARLA 0.9.15
  - **closed_loop_eval**: yes
  - **driving_score**: 未使用
  - **route_completion**: 未单独报告
  - **collision_rate**: Town02 碰撞避免成功率 94.78%（Table V）
- **world_model_specific**:   - **model_type**: latent dynamics（RSSM 循环状态空间模型）
  - **generation_modality**: latent（离散随机潜空间 + 确定性隐状态）
  - **conditioning**: action-conditioned
  - **rollout_horizon**: 想象轨迹 H=15 步
  - **controllability**: 动作条件生成
  - **downstream_use**: RL training（想象空间中训练 actor-critic）
  - **fidelity_metrics**: 未报告生成质量指标
  - **architecture**: RSSM（DreamerV3 骨干）：32 个分类变量 x 32 个类别的离散随机潜空间
  - **temporal_consistency**: yes（通过 RSSM 循环结构维护时序一致性）
- **il_method**:   - **il_paradigm**: 其他（非 IL 方法，纯 RL）
  - **expert_data_source**: none
  - **distribution_shift_handling**: none（纯 RL，无需处理 IL 分布偏移）
  - **policy_architecture**: MLP（想象空间中的 actor-critic）
  - **temporal_modeling**: RSSM 循环状态维护时序信息


---

## 12. IRL-DAL: Safe and Adaptive Trajectory Planning for Autonomous Driving via Energy-Guided Diffusion Models {#irl-dal}

### 论文基本信息

- **title**: IRL-DAL: Safe and Adaptive Trajectory Planning for Autonomous Driving via Energy-Guided Diffusion Models
- **authors**: Seyed Ahmad Hosseini Miangoleh, Amin Jalal Aghdasian, Farzaneh Abdollahi
- **year**: 2026
- **venue**: arXiv 2026
- **venue_tier**: tier_4
- **arxiv_id**: 2601.23266
- **url**: https://arxiv.org/abs/2601.23266

### 研究定位

- **problem_type**: 方法论文
- **task**: urban driving（自动驾驶轨迹规划，含多车道弯道、移动障碍物、不同光照条件）
- **key_contribution**: 提出统一 IRL + 扩散模型 + on-policy RL 的四组件框架（混合 IL-IRL-RL 训练 + 扩散安全规划器 DAL + 可学习自适应掩码 LAM + 安全感知经验修正 SAEC），实现安全自适应的自动驾驶轨迹规划。
- **research_question**: 如何在自动驾驶中统一逆强化学习的意图恢复、扩散模型的安全轨迹生成和在线 RL 的策略优化，同时保证安全性和自适应性？

### 方法概述

- **learning_paradigm**: hybrid
- **modality**: camera / lidar
- **method_summary**: IRL-DAL 包含四个核心组件：(1) 混合 IL-IRL-RL 训练流程——首先通过 FSM 专家控制器的行为克隆进行 20,000 步模仿预训练，然后进行 30,000 步 IRL-PPO 微调，使用混合奖励 r_t = 0.7*r_env + 0.3*r_irl（环境反馈 + GAIL 判别器信号）；(2) 扩散自适应前瞻规划器（DAL）——条件 1D U-Net 扩散规划器，在高风险状态（d_min < 3.0m 或偏离车道 > 120px）激活，通过五项能量函数（车道保持、LiDAR 避障、控制平滑性、稳定性、专家对齐）进行能量引导采样生成安全轨迹；(3) 可学习自适应掩码（LAM）——基于归一化车速和危险等级动态调制视觉空间注意力，作为第四通道拼接到 RGB 输入；(4) 安全感知经验修正（SAEC）——扩散动作执行防止碰撞的同时，FSM 专家标注边界情况的正确恢复动作存入经验池用于策略学习。

### 评估与结果

- **dataset**: Webots 仿真器自生成环境数据（多车道弯道、移动障碍物、不同光照条件），FSM 专家控制器生成示范数据
- **metrics**: 成功率 96.3%（±1.2%），碰撞率 0.05/千步（±0.03），平均奖励 180.7（±2.9），平均位移误差 ADE 2.45m（±0.18），最终位移误差 FDE 5.1m（±0.41）—— 来源：论文实验结果表
- **baselines**: 四个消融变体：(1) PPO+均匀采样基线（奖励 85.2, 碰撞 0.63/千步, 成功率 78.1%）；(2) +FSM 结构化回放（奖励 120.4, 碰撞 0.30, 成功率 88.4%）；(3) +扩散规划器（奖励 155.1, 碰撞 0.15, 成功率 92.0%）；(4) 完整 IRL-DAL（奖励 180.7, 碰撞 0.05, 成功率 96.3%）。未与外部方法对比

### 可复现性

- **code_available**: no
- **limitations**: 仅在 Webots 仿真器中评估，未涉及真实世界部署；未与外部 baseline 方法（如 CARLA 上的主流方法）进行对比；论文未明确讨论 sim-to-real 迁移、计算成本或向物理车辆的扩展；仿真环境相对简单（64x64 图像分辨率）

### RL 方法特化

- **rl_paradigm**: inverse RL + online RL（混合范式：IRL 恢复意图奖励 + PPO 在线优化）
- **policy_type**: actor-critic / PPO
- **reward_design**: 混合（环境手工奖励 + IRL 学习奖励）
- **reward_components**: 两大组成：(1) 环境奖励 r_env——车道保持、碰撞避免等任务反馈；(2) IRL 奖励 r_irl——GAIL 判别器信号 r_irl = -log(1-D_ψ(s_t,a_t)+ε)，提供稠密的行为对齐奖励
- **reward_conflict_handling**: 加权求和：r_t = 0.7*r_env + 0.3*r_irl，权重在不同训练阶段可调
- **curriculum_design**: 两阶段课程：Phase 1 模仿预训练（20,000步，纯 BC）→ Phase 2 IRL-PPO 微调（30,000步，混合奖励）；判别器每 2,000 步更新一次
- **exploration_strategy**: FSM 分区回放缓冲（按驾驶模式均衡采样解决稀有事件欠采样问题）+ PPO 策略熵正则化

### 驾驶特化

- **action_space**: 连续（二维连续向量 [steering, speed]）
- **observation_space**: raw sensor（多模态：64×64 RGB 前向摄像头 + 180 束 LiDAR 扫描 + 自车运动学信息，融合后经 MLP 编码为 512 维状态向量）
- **expert_data_source**: rule-based planner（FSM 有限状态机专家控制器）
- **simulator_or_real_world**: Webots

### 驾驶评测指标

- **closed_loop_eval**: yes
- **route_completion**: 96.3%（成功率，论文实验结果表）
- **collision_rate**: 0.05/千步（论文实验结果表）
- **long_horizon_planning**: yes（扩散规划器生成安全轨迹序列用于前瞻规划）

### 规划特化

- **planning_paradigm**: hybrid（模仿学习初始化 + 强化学习优化 + 扩散安全规划器监督）
- **input_representation**: raw sensor（64×64 RGB + 180 束 LiDAR + 运动学，LAM 自适应掩码作为第四通道拼接到 RGB）
- **output_representation**: control commands（二维连续控制信号 [steering, speed]）
- **action_space**: 连续（二维连续向量 [steering, speed]）
- **safety_mechanism**: learned constraint（多层安全机制：(1) DAL 扩散规划器在 d_min<3.0m 或 |d_lane|>120px 时激活生成安全轨迹；(2) 动态权重 w_b 混合 PPO 输出与扩散安全动作；(3) SAEC 用 FSM 专家标签修正边界经验）
- **interpretability**: attention map（LAM 可学习自适应掩码提供视觉注意力可视化）
- **simulator_or_real_world**: Webots
- **closed_loop_eval**: yes
- **route_completion**: 96.3%（成功率，论文实验结果表）
- **collision_rate**: 0.05/千步（论文实验结果表）

### 世界模型特化

- **model_type**: latent dynamics（扩散模型用于安全轨迹规划，非用于世界模型预测）
- **generation_modality**: 轨迹序列（条件 1D U-Net 生成安全运动序列）
- **conditioning**: action-conditioned / multi-conditional（条件输入包括当前观测、危险等级、车道信息）
- **rollout_horizon**: 短期前瞻（扩散规划器生成短视野安全轨迹，具体步数未明确）
- **controllability**: trajectory（通过五项能量函数控制轨迹生成的安全性和平滑性）
- **downstream_use**: planning（扩散模型直接用于安全轨迹规划，非数据增强或 RL 训练）
- **architecture**: diffusion（条件 1D U-Net 扩散规划器 + 能量引导采样）
- **temporal_consistency**: yes（控制平滑性能量项 E_jerk 惩罚连续动作间的大幅变化）

### IL 方法特化

- **il_paradigm**: BC + inverse RL / GAIL
- **expert_data_source**: rule-based planner（FSM 有限状态机专家控制器）
- **distribution_shift_handling**: SAEC 安全感知经验修正（扩散动作物理执行防碰撞，FSM 专家标注边界情况正确恢复动作）+ FSM 分区回放均衡采样
- **policy_architecture**: MLP（RGB+LiDAR+运动学融合后经 MLP 编码为 512 维状态，actor-critic MLP 输出）

### Reward 设计深度

- **reward_type**: hybrid（环境规则奖励 + IRL-recovered GAIL 判别器奖励）
- **reward_granularity**: dense（GAIL 判别器提供逐步稠密行为对齐信号 + 环境奖励提供任务反馈）
- **reward_aggregation**: weighted-sum（r_t = 0.7*r_env + 0.3*r_irl）
- **reward_source**: hand-crafted + expert-demo（环境奖励手工设计 + IRL 奖励从 FSM 专家示范中学习）
- **reward_space**: observation-space（奖励在状态-动作空间中计算）
- **reward_automation_level**: semi-auto（环境奖励手工设计，IRL 奖励自动从示范中学习）
- **reward_robustness**: reward-hacking-mitigation（SAEC 机制通过 FSM 专家标签修正边界经验，防止策略利用奖励漏洞；扩散安全规划器作为硬约束防止危险行为）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 参考来源

- https://arxiv.org/abs/2601.23266
- https://arxiv.org/html/2601.23266


---

## 13. IRL-VLA: Training an Vision-Language-Action Policy via Reward World Model {#irl-vla}

### 论文基本信息

- **title**: IRL-VLA: Training an Vision-Language-Action Policy via Reward World Model
- **authors**:   - Anqing Jiang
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
- **year**: 2025
- **venue**: arXiv 2025
- **venue_tier**: tier_4
- **arxiv_id**: 2508.06571
- **url**: https://arxiv.org/abs/2508.06571
- **code_repo**: https://github.com/IRL-VLA/IRL-VLA
- **project_page**: https://peterjaq.github.io/IRLVLA/

### 研究定位

- **problem_type**: 方法论文
- **task**: urban driving（端到端自动驾驶，NAVSIM v2 基准测试）
- **key_contribution**: 提出三阶段范式：VLA 模仿学习预训练 -> 逆强化学习构建轻量级奖励世界模型（RWM）-> PPO 强化学习闭环微调。通过 IRL 从多样化策略中学习 RWM，绕过高保真传感器仿真的领域差距问题，实现无仿真器的闭环奖励计算。CVPR2025 自动驾驶大挑战赛亚军，NAVSIM v2 端到端驾驶 SOTA。
- **research_question**: 如何在不依赖高保真传感器仿真的情况下，将 VLA 策略从开环模仿学习提升到闭环强化学习？如何构建轻量级奖励世界模型实现高效闭环奖励计算？

### 方法概述

- **learning_paradigm**: hybrid（IL 预训练 + IRL 奖励学习 + RL 闭环微调）
- **modality**: camera / multi-modal（多视角摄像头为主 + 融合 LiDAR + 语言指令语义推理）
- **method_summary**: IRL-VLA 采用三阶段训练范式。第一阶段（模仿策略学习）：设计 VLA 架构包含三个模块——(a) 基于 Senna-VLM 框架的语义推理模块提供多视角语言指令，(b) 基于 V2-99 骨干 + BEV 视觉编码器的 3D 几何推理模块提取检测/地图 token，(c) 统一扩散轨迹规划器输出未来航路点序列 P={p_0,...,p_L}（每个 p_i=(x_i,y_i,θ_i)）；在人类示范数据上进行模仿学习预训练。第二阶段（逆环境学习）：通过 IRL 从多样化策略中构建轻量级奖励世界模型 RWM，架构镜像主智能体，以多视角摄像头输入和预测轨迹为输入，通过八个独立 MLP 头分别预测 EPDMS 八项指标（NC/DAC/DDC/TLC/EP/TTC/LK/HC），训练损失为预测与真实仿真器分数的 L2 距离。第三阶段（闭环强化学习）：使用 PPO（ε=0.2, γ=0.99, λ_GAE=0.95）进行策略微调，损失函数为 L=L_RL + w_IL*L_IL（最优 w_IL=0.5），加入 KL 散度正则化防止灾难性遗忘，组标准化优势值稳定训练。

### 评估与结果

- **dataset**: NAVSIM v2（navtrain 1,192 场景用于训练，navhard 136 场景用于评估）
- **metrics**: NAVSIM v2 navhard 上 IRL-VLA-RL：EPDMS 74.9, NC 96.9, DAC 91.3, DDC 99.1, TLC 99.6, EP 96.2, TTC 96.2, LK 98.0, HC 97.3, EC 72.4。IRL-VLA-PT（仅预训练）：EPDMS 74.4, EP 83.9, EC 76.0。CVPR2025 自动驾驶大挑战赛 EPDMS 45.0 获亚军 —— 来源：论文 Table 1 + CVPR2025 Grand Challenge 结果
- **baselines**: DiffusionDrive (EPDMS 63.2), WOTE (66.7), Hydra-MDP (73.1), GTRS-Dense (73.1), GTRS-Aug (74.3), LTF (23.1), PDM-Closed (51.3) —— 来源：论文 Table 1

### 可复现性

- **code_available**: partial（GitHub 仓库已创建但代码尚未完整发布，截至 2025-08 标注 'Code/Models are coming soon'）
- **limitations**: 论文隐含讨论的局限：(1) RWM 基于数据驱动学习，其泛化性依赖训练数据分布的多样性；(2) 仅在 NAVSIM v2 非反应式伪仿真上评估，未在真实世界或全反应式仿真器中验证；(3) 代码尚未完全开源影响可复现性；(4) 计算资源需求较高（8 张 A100 GPU）

### RL 方法特化

- **rl_paradigm**: inverse RL + online RL（IRL 构建奖励世界模型 + PPO 闭环微调）
- **policy_type**: diffusion policy / PPO（VLA 架构中的扩散轨迹规划器 + PPO 策略优化）
- **reward_design**: inverse RL / learned reward（通过 IRL 从多样化策略中学习轻量级奖励世界模型 RWM）
- **reward_components**: EPDMS 八项指标：安全性——NC（无责碰撞）、DAC（可行驶区域合规）、DDC（行驶方向合规）、TLC（交通灯合规）；效率/舒适性——EP（自车进展）、TTC（碰撞时间）、LK（车道保持）、HC（历史舒适度）；加上 EC（自车连贯性）
- **reward_conflict_handling**: 分解（EPDMS 将安全指标作为乘性惩罚项、效率/舒适指标作为加权平均项，安全优先的层次化结构）
- **curriculum_design**: 三阶段递进课程：Stage 1 模仿学习预训练 → Stage 2 IRL 奖励模型构建 → Stage 3 PPO 闭环微调
- **exploration_strategy**: PPO 策略熵 + KL 散度正则化（防止偏离参考策略过远）

### 驾驶特化

- **action_space**: trajectory（未来航路点序列 P={p_0,...,p_L}，每个 p_i=(x_i,y_i,θ_i) 包含坐标和航向角）
- **observation_space**: BEV / raw sensor（多视角摄像头图像经 BEV 编码器转为鸟瞰特征图 + 检测/地图 token）
- **expert_data_source**: human（NAVSIM v2 中的人类驾驶数据）
- **simulator_or_real_world**: NAVSIM v2（基于 nuPlan 数据的伪仿真，非反应式闭环评测）

### 驾驶评测指标

- **closed_loop_eval**: yes（NAVSIM v2 非反应式伪仿真闭环评测 + CVPR2025 Grand Challenge 闭环评测）
- **driving_score**: EPDMS 74.9（navhard）/ EPDMS 45.0（CVPR2025 Grand Challenge）
- **route_completion**: EP (Ego Progress) 96.2（论文 Table 1, navhard）
- **collision_rate**: NC (No At-Fault Collision) 96.9（论文 Table 1, navhard, 即无责碰撞率 96.9%）
- **long_horizon_planning**: yes（扩散规划器输出未来多步航路点序列）

### 规划特化

- **planning_paradigm**: end-to-end（端到端 VLA 架构，从多视角摄像头直接到轨迹输出）
- **input_representation**: language + sensor（多视角摄像头 + BEV 特征 + VLM 语义推理指令）
- **output_representation**: trajectory（未来航路点序列 P={p_0,...,p_L}，p_i=(x_i,y_i,θ_i)）
- **action_space**: trajectory（未来航路点序列 P={p_0,...,p_L}，每个 p_i=(x_i,y_i,θ_i) 包含坐标和航向角）
- **safety_mechanism**: learned constraint（EPDMS 安全指标 NC/DAC/DDC/TLC 作为乘性惩罚项 + KL 散度正则化防止策略退化）
- **interpretability**: intermediate representation（BEV 特征图 + 检测/地图 token 提供中间表示可视化）+ language explanation（VLM 语义推理模块提供语言解释）
- **simulator_or_real_world**: NAVSIM v2（基于 nuPlan 数据的伪仿真，非反应式闭环评测）
- **closed_loop_eval**: yes（NAVSIM v2 非反应式伪仿真闭环评测 + CVPR2025 Grand Challenge 闭环评测）
- **driving_score**: EPDMS 74.9（navhard）/ EPDMS 45.0（CVPR2025 Grand Challenge）
- **route_completion**: EP (Ego Progress) 96.2（论文 Table 1, navhard）
- **collision_rate**: NC (No At-Fault Collision) 96.9（论文 Table 1, navhard, 即无责碰撞率 96.9%）

### 世界模型特化

- **model_type**: latent dynamics（轻量级奖励世界模型 RWM 在潜空间中预测驾驶质量指标）
- **generation_modality**: BEV（基于 BEV 空间特征进行奖励预测）
- **conditioning**: action-conditioned（以预测轨迹为条件输入 RWM 进行奖励计算）
- **controllability**: trajectory（通过调整 EPDMS 各项权重控制安全/效率/舒适度平衡）
- **downstream_use**: RL training（RWM 作为奖励函数直接用于 PPO 闭环训练，替代传感器仿真器）
- **fidelity_metrics**: RWM 预测与真实仿真器分数的 L2 距离（训练损失）
- **architecture**: diffusion（VLA 中的扩散轨迹规划器）+ MLP（RWM 中八个独立 MLP 头）
- **temporal_consistency**: yes（通过聚合当前帧 + 3 个历史帧实现时序一致性，HC 历史舒适度指标监督时序平滑性）

### IL 方法特化

- **il_paradigm**: BC + diffusion policy（第一阶段通过行为克隆 + 扩散策略进行模仿学习预训练）
- **expert_data_source**: human（NAVSIM v2 中的人类驾驶数据）
- **distribution_shift_handling**: 强化学习闭环微调（通过 PPO 在 RWM 闭环奖励下微调缓解开环 IL 的分布偏移）+ KL 散度正则化（防止偏离 IL 预训练策略过远导致灾难性遗忘）
- **policy_architecture**: Transformer / diffusion / hybrid（V2-99 骨干 + BEV Transformer 编码器 + 扩散轨迹规划器，整体为混合架构）
- **temporal_modeling**: history stacking（聚合当前帧 + 3 个历史帧的多视角图像和 LiDAR 点云）

### Reward 设计深度

- **reward_type**: IRL-recovered / world-model-predicted（通过 IRL 从多样化策略中学习 RWM，RWM 预测 EPDMS 各项指标作为奖励）
- **reward_granularity**: dense（RWM 对每步轨迹预测提供多维度稠密奖励信号）
- **reward_aggregation**: decomposed（八项指标分解为安全惩罚项和效率/舒适加权平均项，按 EPDMS 公式聚合）
- **reward_source**: expert-demo（从人类驾驶示范和多样化策略中通过 IRL 学习奖励世界模型）
- **reward_space**: latent-space（RWM 在 BEV 潜空间中从特征图和轨迹特征计算奖励）
- **reward_automation_level**: fully-auto（RWM 通过 IRL 全自动从数据中学习，无需手工设计奖励函数）
- **reward_robustness**: sim-to-real（通过数据驱动 RWM 替代传感器仿真器，绕过 Sim2Real 领域差距）+ reward-hacking-mitigation（KL 散度正则化 + IL 损失约束防止策略过拟合奖励漏洞）

### 基础模型相关

- **foundation_model_role**: none（VLM 用于语义推理辅助规划，非直接用于奖励生成/评估）

### 参考来源

- https://arxiv.org/abs/2508.06571
- https://arxiv.org/html/2508.06571v2
- https://github.com/IRL-VLA/IRL-VLA
- https://peterjaq.github.io/IRLVLA/
- https://huggingface.co/papers/2508.06571


---

## 14. LA-RL: Language Action-guided Reinforcement Learning with Safety Guarantees for Autonomous Highway Driving {#la-rl}

### 论文基本信息

- **title**: LA-RL: Language Action-guided Reinforcement Learning with Safety Guarantees for Autonomous Highway Driving
- **authors**: Yiming Shu, Jiahui Xu, Jiwei Tang, Ruiyang Gao, Chen Sun (香港大学数据与系统工程系)
- **year**: 2025
- **venue**: arXiv
- **venue_tier**: tier_4
- **arxiv_id**: 2512.05686
- **url**: https://arxiv.org/abs/2512.05686
- **code_repo**: https://github.com/YimingShu-teay/LA-RL

### 研究定位

- **problem_type**: 方法论文
- **task**: 高速公路自动驾驶（多车道换道决策与安全控制）
- **key_contribution**: 将大语言模型（LLM）语义推理能力融入 actor-critic RL 架构，结合 MPC+DCBF 安全层实现形式化安全保障。在高密度交通场景中成功率比基线高 20-30%，低密度场景达到 100% 成功率。
- **research_question**: 如何将 LLM 的语义理解能力与 RL 策略学习相结合，同时通过形式化安全约束保证自动驾驶的安全性？

### 方法概述

- **learning_paradigm**: RL
- **modality**: language（结构化文本输入描述交通场景）
- **method_summary**: LA-RL 以 SmolLM2-135M-Instruct 为 actor-critic 共享骨干，将交通场景编码为结构化自然语言 prompt 输入 LLM。冻结底层保留预训练知识，仅微调顶层适配驾驶任务。Actor 头输出离散动作（左换道/保持/右换道）的概率分布，Critic 头输出状态价值。使用 PPO 算法训练。安全层采用 MPC+DCBF 组合，将 RL 策略的高层决策转化为满足安全约束的低层控制指令，slack 机制防止过度保守。

### 评估与结果

- **dataset**: highway-env 模拟器（highway-v0 场景），三车道与多车道场景，低/中/高密度交通
- **metrics**: 成功率 (S.R.)、平均行驶距离 (Avg. Pro.)、最大行驶距离 (Max. Pro.)、平均速度 (Avg. Vel)、平均加加速度 (Avg. Jerk)、平均加速度 (Avg. Acc.)、平均换道次数 (Avg. L.C.)、TTC 安全评分、控制效率 (s/command)。低密度: 100% S.R. / 1322.27m 行驶距离 / 22.44 m/s (Table II)；中密度: 98% S.R. / 1113.34m (Table II)；高密度: 84% S.R. / 956m (Table II)；4车道密度2.0: 97.5% S.R. (Figure 6)；5车道密度3.0: 80% S.R. (Figure 6)；控制效率: 0.0279-0.0288 s/command (Table V)
- **baselines**: DQN(MLP), DQN(CNN), PPO(MLP), PPO(Attention), SO-DM, DRB-FSM, DiLu, GRAD, Hybrid-Driving, ADRD

### 可复现性

- **code_available**: yes
- **limitations**: 仅在 highway-env 简化模拟器中验证，缺少真实世界或高保真模拟器（如 CARLA）评测；动作空间限制为 3 个离散动作（换道/保持），未涉及连续控制；LLM prompt 设计需要人工工程；与部分基线的训练配置不完全一致

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: actor-critic (PPO)
- **reward_design**: 手工设计 + language-guided（LLM 骨干辅助决策，但 reward 本身为手工设计多分量组合）
- **reward_components**: 效率类: 速度奖励 R_speed (基于阈值 20m/s 和上限 30m/s)、探索奖励 R_exploration (鼓励战略换道，系数 0.4)、超车奖励 R_overtake (基于超越车辆数比例，正系数 5，负系数 0.5)；安全类: 碰撞惩罚 R_collision (-2)、TTC 奖励 R_ttc (纵向 TTC + 横向 TTC + 距离惩罚，含目标车道/本车道/邻车/最小距离分项)
- **reward_conflict_handling**: 加权求和后缩放至 [-1,1] 区间，乘以道路可行驶区域掩码 δ_road: R = δ_scal(R_efficiency + R_safety) * δ_road
- **exploration_strategy**: PPO 固有探索 + 探索奖励 R_exploration 鼓励换道探索 + DCBF slack 机制允许更大探索空间

### 驾驶特化

- **action_space**: 离散（3 个动作: 左换道 LC / 车道保持 LK / 右换道 RC）
- **observation_space**: 结构化文本 prompt（含任务定义、交通偏好、可用动作、当前场景描述），原始数据为自车与周围 HDV 的位置和速度 S_t = {X_t, Y_t, V_{x,t}, V_{y,t}}
- **expert_data_source**: none（无专家数据，纯 RL 训练）
- **simulator_or_real_world**: highway-env (highway-v0)

### 驾驶评测指标

- **closed_loop_eval**: yes
- **collision_rate**: 低密度 0%（100% 成功率），中密度 2%，高密度 16% (Table II)

### 规划特化

- **planning_paradigm**: hierarchical（LLM+RL 高层决策 → MPC+DCBF 低层控制）
- **input_representation**: language + sensor（结构化文本 prompt 编码交通场景）
- **output_representation**: control commands（通过 MPC 将离散换道决策转化为加速度和转向角控制指令）
- **action_space**: 离散（3 个动作: 左换道 LC / 车道保持 LK / 右换道 RC）
- **safety_mechanism**: MPC + DCBF（纵向 DCBF 保持安全车距，横向 DCBF 保持侧向安全距离，slack 变量 ε_lon/ε_lat 防止过度保守，MPC 预测步长 N=10，时间间隔 Δt=0.2s）
- **interpretability**: language explanation（LLM 骨干提供语义级可解释性）
- **simulator_or_real_world**: highway-env (highway-v0)
- **closed_loop_eval**: yes
- **collision_rate**: 低密度 0%（100% 成功率），中密度 2%，高密度 16% (Table II)

### 世界模型特化

- **model_type**: 不适用（非世界模型方法）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **downstream_use**: 不适用
- **architecture**: 不适用（非世界模型方法）

### IL 方法特化

- **il_paradigm**: 不适用（非 IL 方法）
- **expert_data_source**: none（无专家数据，纯 RL 训练）
- **policy_architecture**: MLP (actor-critic)

### Reward 设计深度

- **reward_type**: hybrid
- **reward_granularity**: dense
- **reward_aggregation**: weighted-sum
- **reward_source**: LLM-code
- **reward_space**: observation-space
- **reward_automation_level**: semi-auto
- **reward_robustness**: 不适用

### 基础模型相关

- **foundation_model_role**:   - **foundation_model_role**: reward-evaluator（LLM 作为 actor-critic 骨干参与决策，而非直接生成 reward）
  - **foundation_model_used**: SmolLM2-135M-Instruct
  - **vlm_inference_mode**: runtime（LLM 在训练和推理时均参与决策）
- **foundation_model_used**: GPT-4
- **vlm_inference_mode**: runtime

### 其他信息

- **paper_info**:   - **title**: LA-RL: Language Action-guided Reinforcement Learning with Safety Guarantees for Autonomous Highway Driving
  - **authors**: Yiming Shu, Jiahui Xu, Jiwei Tang, Ruiyang Gao, Chen Sun (香港大学数据与系统工程系)
  - **year**: 2025
  - **venue**: arXiv
  - **venue_tier**: tier_4
  - **arxiv_id**: 2512.05686
  - **doi**: None
  - **url**: https://arxiv.org/abs/2512.05686
  - **code_repo**: https://github.com/YimingShu-teay/LA-RL
  - **project_page**: None
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 高速公路自动驾驶（多车道换道决策与安全控制）
  - **key_contribution**: 将大语言模型（LLM）语义推理能力融入 actor-critic RL 架构，结合 MPC+DCBF 安全层实现形式化安全保障。在高密度交通场景中成功率比基线高 20-30%，低密度场景达到 100% 成功率。
  - **research_question**: 如何将 LLM 的语义理解能力与 RL 策略学习相结合，同时通过形式化安全约束保证自动驾驶的安全性？
- **method_overview**:   - **learning_paradigm**: RL
  - **modality**: language（结构化文本输入描述交通场景）
  - **method_summary**: LA-RL 以 SmolLM2-135M-Instruct 为 actor-critic 共享骨干，将交通场景编码为结构化自然语言 prompt 输入 LLM。冻结底层保留预训练知识，仅微调顶层适配驾驶任务。Actor 头输出离散动作（左换道/保持/右换道）的概率分布，Critic 头输出状态价值。使用 PPO 算法训练。安全层采用 MPC+DCBF 组合，将 RL 策略的高层决策转化为满足安全约束的低层控制指令，slack 机制防止过度保守。
- **evaluation**:   - **dataset**: highway-env 模拟器（highway-v0 场景），三车道与多车道场景，低/中/高密度交通
  - **metrics**: 成功率 (S.R.)、平均行驶距离 (Avg. Pro.)、最大行驶距离 (Max. Pro.)、平均速度 (Avg. Vel)、平均加加速度 (Avg. Jerk)、平均加速度 (Avg. Acc.)、平均换道次数 (Avg. L.C.)、TTC 安全评分、控制效率 (s/command)。低密度: 100% S.R. / 1322.27m 行驶距离 / 22.44 m/s (Table II)；中密度: 98% S.R. / 1113.34m (Table II)；高密度: 84% S.R. / 956m (Table II)；4车道密度2.0: 97.5% S.R. (Figure 6)；5车道密度3.0: 80% S.R. (Figure 6)；控制效率: 0.0279-0.0288 s/command (Table V)
  - **baselines**: DQN(MLP), DQN(CNN), PPO(MLP), PPO(Attention), SO-DM, DRB-FSM, DiLu, GRAD, Hybrid-Driving, ADRD
- **可复现性**:   - **code_available**: yes
  - **limitations**: 仅在 highway-env 简化模拟器中验证，缺少真实世界或高保真模拟器（如 CARLA）评测；动作空间限制为 3 个离散动作（换道/保持），未涉及连续控制；LLM prompt 设计需要人工工程；与部分基线的训练配置不完全一致
- **provenance**:   - **_sources**: ['https://arxiv.org/abs/2512.05686', 'https://arxiv.org/html/2512.05686v1', 'https://github.com/YimingShu-teay/LA-RL']
  - **_evidence**: {'metrics': 'Table II (三车道场景完整指标), Figure 6 (挑战性场景成功率), Table V (控制效率对比)', 'method': 'Section III (系统架构), Section IV-A (reward 设计), Section IV-B (MPC+DCBF 安全层)', 'authors': 'arXiv 论文首页'}
- **rl_method**:   - **rl_paradigm**: online RL
  - **policy_type**: actor-critic (PPO)
  - **reward_design**: 手工设计 + language-guided（LLM 骨干辅助决策，但 reward 本身为手工设计多分量组合）
  - **reward_components**: 效率类: 速度奖励 R_speed (基于阈值 20m/s 和上限 30m/s)、探索奖励 R_exploration (鼓励战略换道，系数 0.4)、超车奖励 R_overtake (基于超越车辆数比例，正系数 5，负系数 0.5)；安全类: 碰撞惩罚 R_collision (-2)、TTC 奖励 R_ttc (纵向 TTC + 横向 TTC + 距离惩罚，含目标车道/本车道/邻车/最小距离分项)
  - **reward_conflict_handling**: 加权求和后缩放至 [-1,1] 区间，乘以道路可行驶区域掩码 δ_road: R = δ_scal(R_efficiency + R_safety) * δ_road
  - **curriculum_design**: 未提及
  - **exploration_strategy**: PPO 固有探索 + 探索奖励 R_exploration 鼓励换道探索 + DCBF slack 机制允许更大探索空间
- **driving_specific**:   - **action_space**: 离散（3 个动作: 左换道 LC / 车道保持 LK / 右换道 RC）
  - **observation_space**: 结构化文本 prompt（含任务定义、交通偏好、可用动作、当前场景描述），原始数据为自车与周围 HDV 的位置和速度 S_t = {X_t, Y_t, V_{x,t}, V_{y,t}}
  - **expert_data_source**: none（无专家数据，纯 RL 训练）
  - **simulator_or_real_world**: highway-env (highway-v0)
- **driving_metrics**:   - **closed_loop_eval**: yes
  - **driving_score**: None
  - **route_completion**: None
  - **collision_rate**: 低密度 0%（100% 成功率），中密度 2%，高密度 16% (Table II)
  - **intervention_rate**: None
  - **long_horizon_planning**: 未提及
- **planning_specific**:   - **planning_paradigm**: hierarchical（LLM+RL 高层决策 → MPC+DCBF 低层控制）
  - **input_representation**: language + sensor（结构化文本 prompt 编码交通场景）
  - **output_representation**: control commands（通过 MPC 将离散换道决策转化为加速度和转向角控制指令）
  - **action_space**: hybrid（高层离散决策 + 低层连续控制）
  - **safety_mechanism**: MPC + DCBF（纵向 DCBF 保持安全车距，横向 DCBF 保持侧向安全距离，slack 变量 ε_lon/ε_lat 防止过度保守，MPC 预测步长 N=10，时间间隔 Δt=0.2s）
  - **interpretability**: language explanation（LLM 骨干提供语义级可解释性）
  - **simulator_or_real_world**: highway-env
  - **closed_loop_eval**: yes
  - **driving_score**: None
  - **route_completion**: None
  - **collision_rate**: 低密度 0%，中密度 2%，高密度 16% (Table II)


---

## 15. Latent-WAM: Latent World Action Modeling for End-to-End Autonomous Driving {#latent-wam}

### 论文基本信息

- **title**: Latent-WAM: Latent World Action Modeling for End-to-End Autonomous Driving
- **authors**: Linbo Wang, Yupeng Zheng, Qiang Chen, Shiwei Li, Yichen Zhang, Zebin Xing, Qichao Zhang, Xiang Li, Deheng Qian, Pengxuan Yang, Yihang Dong, Ce Hao, Xiaoqing Ye, Junyu Han, Yifeng Pan, Dongbin Zhao
- **year**: 2026
- **venue**: arXiv 2026
- **venue_tier**: tier_4
- **arxiv_id**: 2603.24581
- **doi**: 10.48550/arXiv.2603.24581
- **url**: https://arxiv.org/abs/2603.24581

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（urban driving）——端到端轨迹规划
- **key_contribution**: 提出空间感知压缩世界编码器 (SCWE) 和动态潜世界模型 (DLWM) 两个核心模块：SCWE 从几何基础模型蒸馏知识并压缩多视角图像为紧凑场景 token，DLWM 使用因果 Transformer 自回归预测未来世界状态。仅 104M 参数在 NAVSIM v2 达到 89.3 EPDMS SOTA，超过最佳无感知方法 3.2 EPDMS。
- **research_question**: 如何通过空间感知的场景压缩和动态感知的潜世界模型，在有限数据和计算预算下实现高效的端到端自动驾驶轨迹规划？

### 方法概述

- **learning_paradigm**: supervised（模仿学习 + 自监督世界模型预训练，无 RL）
- **modality**: camera（多视角相机，3 个视角：左/前/右）
- **method_summary**: Latent-WAM 包含两个核心模块：(1) SCWE（空间感知压缩世界编码器）使用可学习场景查询 Q_scene 通过 DINOv2-Base 编码器压缩多视角图像为紧凑场景 token，并从冻结的几何基础模型 WorldMirror 蒸馏空间几何知识（余弦相似度对齐损失）；(2) DLWM（动态潜世界模型）使用因果 Transformer 配合 3D-RoPE 位置编码，以 teacher forcing 方式自回归预测未来世界状态（由 EMA 更新的目标编码器提供监督）。轨迹规划 decoder 基于当前世界状态和驾驶命令生成 K 条候选轨迹。推理时仅需编码器和轨迹 decoder，107ms 延迟。

### 评估与结果

- **dataset**: NAVSIM v2（103k 训练 + 12k 评测场景，基于 OpenScene/nuPlan）；HUGSIM（436 个场景，4 个难度级别，基于 KITTI-360/nuScenes/PandaSet/Waymo 的 3D 重建环境）
- **metrics**: NAVSIM v2 EPDMS=89.3（NC=98.1, DAC=97.3, DDC=99.6, TLC=99.8, EP=87.7, TTC=97.3, LK=97.6, HC=98.1, EC=87.3，Table 1）；HUGSIM RC=45.9, HD-Score=28.9（Table 2）
- **baselines**: NAVSIM v2: TransFuser (76.7), DriveSuprim (83.1), ReCogDrive (83.6), DiffusionDrive (84.5), WorldRFT (86.7), Drive-JEPA (87.8), World4Drive (84.8), Epona (85.1), DriveVLA-W0 (86.1)（Table 1）；HUGSIM: UniAD, VAD, LTF, GTRS-Dense（Table 2）

### 可复现性

- **code_available**: no
- **limitations**: 论文未设专门的 limitations 小节。可推断的局限性：(1) 舒适性指标 EC=87.3 略逊于部分方法；(2) 自车进展 EP=87.7 低于 Epona (88.6)，安全优先策略牺牲了部分积极性；(3) HUGSIM 困难/极端场景性能大幅下降（Hard RC=30.6, Extreme RC=35.5）；(4) 依赖 DINOv2-Base 骨干，更小模型（DINO-Small）性能显著下降；(5) 推理延迟 107ms 对某些实时应用可能偏高

### RL 方法特化

- **rl_paradigm**: 不适用（非 RL 方法，为监督学习 + 自监督世界模型）
- **policy_type**: 模仿学习轨迹预测（Transformer decoder，非 RL 策略）
- **reward_design**: 不适用（使用 L1 轨迹模仿损失 + MSE 世界模型损失 + 自车状态监督损失，非 reward 信号）
- **reward_components**: 不适用
- **reward_conflict_handling**: 不适用
- **curriculum_design**: 未明确提及
- **exploration_strategy**: 不适用（监督学习无探索机制）

### 驾驶特化

- **action_space**: trajectory（K 条候选轨迹，每条含 n_p 个 pose，4 秒预测视野，每个 pose 为 (x, y, θ)）
- **observation_space**: raw sensor（多视角相机图像 T=4 帧，M=3 视角，448x224 分辨率）+ 自车状态（驾驶命令、速度、加速度）
- **expert_data_source**: human driving（NAVSIM v2 / OpenScene / nuPlan 中的人类驾驶轨迹）
- **simulator_or_real_world**: NAVSIM v2（真实数据非反应式评测）/ HUGSIM（3D 重建闭环仿真）

### 驾驶评测指标

- **closed_loop_eval**: yes（HUGSIM 闭环评测: RC=45.9, HD-Score=28.9）
- **driving_score**: EPDMS=89.3（NAVSIM v2, Table 1）；HD-Score=28.9（HUGSIM, Table 2）
- **route_completion**: RC=45.9（HUGSIM 平均, Easy=84.2, Medium=42.5, Hard=30.6, Extreme=35.5, Table 2）
- **collision_rate**: NC=98.1（NAVSIM v2 无碰撞率指标, Table 1）；HUGSIM 未单独报告碰撞率
- **intervention_rate**: 未报告
- **long_horizon_planning**: yes（4 秒预测视野 + 世界模型多步预测）

### 规划特化

- **planning_paradigm**: end-to-end
- **input_representation**: raw sensor（多视角相机图像经 DINOv2-Base 编码 + 几何蒸馏 → 压缩场景 token）+ 自车状态嵌入
- **output_representation**: trajectory（K 条候选轨迹，每条含 n_p 个 pose (x, y, θ)，基于驾驶命令条件选择）
- **action_space**: trajectory（K 条候选轨迹，每条含 n_p 个 pose，4 秒预测视野，每个 pose 为 (x, y, θ)）
- **safety_mechanism**: none（无显式安全机制，安全性隐含在轨迹模仿学习和世界模型预测中）
- **interpretability**: intermediate representation（场景 token、世界模型预测的未来状态、自车状态预测可作为中间表示）
- **simulator_or_real_world**: NAVSIM v2（真实数据非反应式评测）/ HUGSIM（3D 重建闭环仿真）
- **closed_loop_eval**: yes（HUGSIM 闭环评测: RC=45.9, HD-Score=28.9）
- **driving_score**: EPDMS=89.3（NAVSIM v2, Table 1）；HD-Score=28.9（HUGSIM, Table 2）
- **route_completion**: RC=45.9（HUGSIM 平均, Easy=84.2, Medium=42.5, Hard=30.6, Extreme=35.5, Table 2）
- **collision_rate**: NC=98.1（NAVSIM v2 无碰撞率指标, Table 1）；HUGSIM 未单独报告碰撞率

### 世界模型特化

- **model_type**: latent dynamics（潜空间动态预测模型）
- **generation_modality**: latent（在 DINOv2 编码的潜空间中预测未来世界状态）
- **conditioning**: action-conditioned + multi-conditional（条件化于历史视觉表示 + 自车运动表示 + 驾驶命令）
- **rollout_horizon**: T-1=3 步未来预测（从 T=4 帧历史输入预测 3 帧未来），时间步距 stride=4
- **controllability**: trajectory（自车轨迹条件化的未来状态预测）
- **downstream_use**: planning（世界模型预测作为辅助训练信号增强规划性能，推理时不使用世界模型预测模块）
- **fidelity_metrics**: MSE 潜空间损失（自监督，由 EMA 目标编码器提供真值）
- **architecture**: autoregressive（因果 Transformer decoder + 3D-RoPE 位置编码，4 层 Transformer，8 头注意力，256 隐藏维度，1024 FFN 维度）
- **temporal_consistency**: yes（帧内双向注意力 + 跨帧因果注意力的 teacher forcing 机制，3D-RoPE 编码时间/相机/token 三维位置）

### IL 方法特化

- **il_paradigm**: BC（行为克隆，L1 轨迹模仿损失）
- **expert_data_source**: human driving（NAVSIM v2 / OpenScene / nuPlan 中的人类驾驶轨迹）
- **distribution_shift_handling**: none（纯 BC 训练，无显式分布偏移处理；世界模型预测可能隐含缓解作用）
- **policy_architecture**: Transformer（轨迹 decoder: 4 层 Transformer，8 头注意力，256 隐藏维度，8.4M 参数）
- **temporal_modeling**: history stacking（T=4 帧历史输入）+ Transformer 注意力（因果 Transformer 建模时序依赖）

### Reward 设计深度

- **reward_type**: 不适用（非 RL 方法，使用监督损失：L_traj + αL_align + βL_wm + γL_ego，α=0.1, β=0.2, γ=0.1）
- **reward_granularity**: 不适用
- **reward_aggregation**: 不适用（损失函数加权和：L = L_traj + 0.1*L_align + 0.2*L_wm + 0.1*L_ego）
- **reward_source**: 不适用
- **reward_space**: 不适用
- **reward_automation_level**: 不适用
- **reward_robustness**: 不适用

### 基础模型相关

- **foundation_model_role**: none（但使用 DINOv2-Base 作为视觉骨干，WorldMirror 作为几何知识蒸馏源）
- **foundation_model_used**: DINOv2-Base（视觉编码器，86.6M 参数）+ WorldMirror/VGGT（冻结几何基础模型，用于蒸馏空间几何知识）
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: Latent-WAM: Latent World Action Modeling for End-to-End Autonomous Driving
  - **authors**: Linbo Wang, Yupeng Zheng, Qiang Chen, Shiwei Li, Yichen Zhang, Zebin Xing, Qichao Zhang, Xiang Li, Deheng Qian, Pengxuan Yang, Yihang Dong, Ce Hao, Xiaoqing Ye, Junyu Han, Yifeng Pan, Dongbin Zhao
  - **year**: 2026
  - **venue**: arXiv 2026
  - **venue_tier**: tier_4
  - **arxiv_id**: 2603.24581
  - **doi**: 10.48550/arXiv.2603.24581
  - **url**: https://arxiv.org/abs/2603.24581
  - **code_repo**: None
  - **project_page**: None
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 城市自动驾驶（urban driving）——端到端轨迹规划
  - **key_contribution**: 提出空间感知压缩世界编码器 (SCWE) 和动态潜世界模型 (DLWM) 两个核心模块：SCWE 从几何基础模型蒸馏知识并压缩多视角图像为紧凑场景 token，DLWM 使用因果 Transformer 自回归预测未来世界状态。仅 104M 参数在 NAVSIM v2 达到 89.3 EPDMS SOTA，超过最佳无感知方法 3.2 EPDMS。
  - **research_question**: 如何通过空间感知的场景压缩和动态感知的潜世界模型，在有限数据和计算预算下实现高效的端到端自动驾驶轨迹规划？
- **method_overview**:   - **learning_paradigm**: supervised（模仿学习 + 自监督世界模型预训练，无 RL）
  - **modality**: camera（多视角相机，3 个视角：左/前/右）
  - **method_summary**: Latent-WAM 包含两个核心模块：(1) SCWE（空间感知压缩世界编码器）使用可学习场景查询 Q_scene 通过 DINOv2-Base 编码器压缩多视角图像为紧凑场景 token，并从冻结的几何基础模型 WorldMirror 蒸馏空间几何知识（余弦相似度对齐损失）；(2) DLWM（动态潜世界模型）使用因果 Transformer 配合 3D-RoPE 位置编码，以 teacher forcing 方式自回归预测未来世界状态（由 EMA 更新的目标编码器提供监督）。轨迹规划 decoder 基于当前世界状态和驾驶命令生成 K 条候选轨迹。推理时仅需编码器和轨迹 decoder，107ms 延迟。
- **evaluation**:   - **dataset**: NAVSIM v2（103k 训练 + 12k 评测场景，基于 OpenScene/nuPlan）；HUGSIM（436 个场景，4 个难度级别，基于 KITTI-360/nuScenes/PandaSet/Waymo 的 3D 重建环境）
  - **metrics**: NAVSIM v2 EPDMS=89.3（NC=98.1, DAC=97.3, DDC=99.6, TLC=99.8, EP=87.7, TTC=97.3, LK=97.6, HC=98.1, EC=87.3，Table 1）；HUGSIM RC=45.9, HD-Score=28.9（Table 2）
  - **baselines**: NAVSIM v2: TransFuser (76.7), DriveSuprim (83.1), ReCogDrive (83.6), DiffusionDrive (84.5), WorldRFT (86.7), Drive-JEPA (87.8), World4Drive (84.8), Epona (85.1), DriveVLA-W0 (86.1)（Table 1）；HUGSIM: UniAD, VAD, LTF, GTRS-Dense（Table 2）
- **rl_method**:   - **rl_paradigm**: 不适用（非 RL 方法，为监督学习 + 自监督世界模型）
  - **policy_type**: 模仿学习轨迹预测（Transformer decoder，非 RL 策略）
  - **reward_design**: 不适用（使用 L1 轨迹模仿损失 + MSE 世界模型损失 + 自车状态监督损失，非 reward 信号）
  - **reward_components**: 不适用
  - **reward_conflict_handling**: 不适用
  - **curriculum_design**: 未明确提及
  - **exploration_strategy**: 不适用（监督学习无探索机制）
- **driving_specific**:   - **action_space**: trajectory（K 条候选轨迹，每条含 n_p 个 pose，4 秒预测视野，每个 pose 为 (x, y, θ)）
  - **observation_space**: raw sensor（多视角相机图像 T=4 帧，M=3 视角，448x224 分辨率）+ 自车状态（驾驶命令、速度、加速度）
  - **expert_data_source**: human driving（NAVSIM v2 / OpenScene / nuPlan 中的人类驾驶轨迹）
  - **simulator_or_real_world**: NAVSIM v2（真实数据非反应式评测）/ HUGSIM（3D 重建闭环仿真）
- **driving_metrics**:   - **closed_loop_eval**: yes（HUGSIM 闭环评测: RC=45.9, HD-Score=28.9）
  - **driving_score**: EPDMS=89.3（NAVSIM v2, Table 1）；HD-Score=28.9（HUGSIM, Table 2）
  - **route_completion**: RC=45.9（HUGSIM 平均, Easy=84.2, Medium=42.5, Hard=30.6, Extreme=35.5, Table 2）
  - **collision_rate**: NC=98.1（NAVSIM v2 无碰撞率指标, Table 1）；HUGSIM 未单独报告碰撞率
  - **intervention_rate**: 未报告
  - **long_horizon_planning**: yes（4 秒预测视野 + 世界模型多步预测）
- **planning_specific**:   - **planning_paradigm**: end-to-end
  - **input_representation**: raw sensor（多视角相机图像经 DINOv2-Base 编码 + 几何蒸馏 → 压缩场景 token）+ 自车状态嵌入
  - **output_representation**: trajectory（K 条候选轨迹，每条含 n_p 个 pose (x, y, θ)，基于驾驶命令条件选择）
  - **action_space**: trajectory（多候选轨迹生成 + 命令条件选择）
  - **safety_mechanism**: none（无显式安全机制，安全性隐含在轨迹模仿学习和世界模型预测中）
  - **interpretability**: intermediate representation（场景 token、世界模型预测的未来状态、自车状态预测可作为中间表示）
  - **simulator_or_real_world**: NAVSIM v2 / HUGSIM
  - **closed_loop_eval**: yes（HUGSIM）
  - **driving_score**: EPDMS=89.3（NAVSIM v2）
  - **route_completion**: RC=45.9（HUGSIM）
  - **collision_rate**: NC=98.1（NAVSIM v2）
- **world_model_specific**:   - **model_type**: latent dynamics（潜空间动态预测模型）
  - **generation_modality**: latent（在 DINOv2 编码的潜空间中预测未来世界状态）
  - **conditioning**: action-conditioned + multi-conditional（条件化于历史视觉表示 + 自车运动表示 + 驾驶命令）
  - **rollout_horizon**: T-1=3 步未来预测（从 T=4 帧历史输入预测 3 帧未来），时间步距 stride=4
  - **controllability**: trajectory（自车轨迹条件化的未来状态预测）
  - **downstream_use**: planning（世界模型预测作为辅助训练信号增强规划性能，推理时不使用世界模型预测模块）
  - **fidelity_metrics**: MSE 潜空间损失（自监督，由 EMA 目标编码器提供真值）
  - **architecture**: autoregressive（因果 Transformer decoder + 3D-RoPE 位置编码，4 层 Transformer，8 头注意力，256 隐藏维度，1024 FFN 维度）
  - **temporal_consistency**: yes（帧内双向注意力 + 跨帧因果注意力的 teacher forcing 机制，3D-RoPE 编码时间/相机/token 三维位置）
- **il_method**:   - **il_paradigm**: BC（行为克隆，L1 轨迹模仿损失）
  - **expert_data_source**: human（NAVSIM v2 / OpenScene / nuPlan 数据集中的人类驾驶轨迹）
  - **distribution_shift_handling**: none（纯 BC 训练，无显式分布偏移处理；世界模型预测可能隐含缓解作用）
  - **policy_architecture**: Transformer（轨迹 decoder: 4 层 Transformer，8 头注意力，256 隐藏维度，8.4M 参数）
  - **temporal_modeling**: history stacking（T=4 帧历史输入）+ Transformer 注意力（因果 Transformer 建模时序依赖）

### 参考来源

- https://arxiv.org/abs/2603.24581
- https://arxiv.org/html/2603.24581


---

## 16. LearningFlow: Automated Policy Learning Workflow for Urban Driving with Large Language Models {#learningflow}

### 论文基本信息

- **title**: LearningFlow: Automated Policy Learning Workflow for Urban Driving with Large Language Models
- **authors**:   - Zengqi Peng
  - Yubin Wang
  - Xu Han
  - Lei Zheng
  - Jun Ma
- **year**: 2025
- **venue**: arXiv preprint
- **venue_tier**: tier_4
- **arxiv_id**: 2501.05057
- **url**: https://arxiv.org/abs/2501.05057

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（多车道超车、匝道汇入）
- **key_contribution**: 提出 LearningFlow 框架，利用多个 LLM agent（GPT-4o）协作自动生成课程序列和奖励函数，替代人工奖励设计。框架包含课程分析/生成 agent 和奖励分析/生成 agent 四个专用 LLM agent，通过记忆模块实现闭环反馈，在 CARLA 仿真器中高密度交通场景下显著提升 RL 训练的成功率和样本效率。
- **research_question**: 如何利用 LLM 的广泛知识库自动化 RL 训练中的课程设计和奖励函数生成，从而避免人工设计奖励的繁琐过程并提升复杂城市驾驶场景下的策略学习效率？

### 方法概述

- **learning_paradigm**: RL
- **modality**: vectorized state（运动学状态向量，无相机/激光雷达）
- **method_summary**: LearningFlow 采用四个专用 LLM agent（均基于 GPT-4o）协作完成 RL 训练流程：(1) 课程分析 agent 评估训练进展和课程适配性；(2) 课程生成 agent 通过 epsilon-greedy 策略从两层课程集（交通密度 x 周围车辆运动模式）中选取训练场景；(3) 奖励分析 agent 检查策略表现并给出奖励组件调整建议；(4) 奖励生成 agent 设计可执行的奖励函数代码。所有 agent 共享记忆模块存储推理结果、课程记录、奖励函数和训练指标，形成闭环反馈。RL 策略（PPO）在离散动作空间中输出路点选择、参考速度和换道决策，由底层 MPC 控制器（CasADi + IPOPT）将决策转换为执行轨迹和控制命令。

### 评估与结果

- **dataset**: CARLA 仿真器自生成数据（无离线数据集）
- **metrics**:   - **success_rate**: {'description': '任务完成率（%）', 'LearningFlow_overtaking_high': '85%', 'LearningFlow_merging_high': '87%', 'Vanilla_PPO_overtaking_high': '62%', 'Vanilla_PPO_merging_high': '68%', 'AutoReward_iter5_overtaking_high': '70%', 'AutoReward_iter5_merging_high': '71%', 'source': 'Table I'}
  - **collision_rate**: {'description': '碰撞率（%）', 'LearningFlow_overtaking_high': '15%', 'LearningFlow_merging_high': '13%', 'Vanilla_PPO_overtaking_high': '38%', 'Vanilla_PPO_merging_high': '32%', 'AutoReward_iter5_overtaking_high': '30%', 'AutoReward_iter5_merging_high': '29%', 'source': 'Table I'}
  - **algorithm_generalization**: {'description': '不同 RL 算法的泛化性能（超车任务 High 密度）', 'LearningFlow_DQN_success': '81%', 'Vanilla_DQN_success': '59%', 'LearningFlow_SAC_success': '79%', 'Vanilla_SAC_success': '63%', 'source': 'Table II'}
- **baselines**:   - Vanilla PPO
  - AutoReward (iter=0)
  - AutoReward (iter=5)
  - LearningFlow w/o AP（消融：移除分析 agent）
  - Vanilla DQN
  - Vanilla SAC

### 可复现性

- **code_available**: no
- **limitations**: 成功率随周围车辆数量增加而下降；DQN 在多维离散动作空间中表现不佳；SAC 在多维离散动作空间中固有受限；LLM 可能误解交通密度对奖励函数的影响方向（反转运算符）或不当加权导致累积值超过任务完成奖励；未来工作计划引入扩散模型以增强多模态决策能力。

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: PPO（同时验证 DQN 和 SAC 的适配性）
- **reward_design**: LLM-generated（GPT-4o 自动生成奖励函数代码）
- **reward_components**: 由 LLM 动态生成，示例包括：任务完成奖励、速度对齐奖励（与参考速度匹配）、换道惩罚（事件触发）、碰撞避免惩罚、交通密度依赖的缩放因子。具体组件在每次训练迭代中由奖励生成 agent 自适应设计。
- **reward_conflict_handling**: LLM 奖励分析 agent 自动检查并调整各分量权重，但论文指出存在失败案例——agent 可能误设权重使子奖励累积值超过任务完成奖励（Figure 6 示例）
- **curriculum_design**: 两层课程结构：第一层为交通密度（空/低/中/高，对应 0/2/4/8 辆周围车辆用于汇入场景；1/2/3 辆用于超车场景），第二层为周围车辆运动模式（CARLA autopilot 随机分配不同驾驶风格）。课程选择采用 epsilon-greedy 策略：以概率 1-epsilon 使用 LLM 选择，概率 epsilon 随机选取，epsilon 在训练过程中逐渐衰减。课程更新频率 NC=100。
- **exploration_strategy**: epsilon-greedy 课程选择策略（epsilon 随训练衰减），结合 PPO 自身的策略梯度探索机制

### 驾驶特化

- **action_space**: 离散（多维离散：3 个子动作空间）—— 路点选择（5 个最近路点）、参考速度（5 档：0, vlimit/4, vlimit/2, 3vlimit/4, vlimit）、换道（左/保持/右）
- **observation_space**: vectorized（运动学状态向量）—— 自车坐标(X,Y)、速度、航向角；周围车辆相对差值(δx, δy, δv, δψ)；与目标位置的相对差值
- **expert_data_source**: none
- **simulator_or_real_world**: CARLA

### 驾驶评测指标

- **closed_loop_eval**: yes
- **collision_rate**: 15%（超车任务 High 密度）/ 13%（汇入任务 High 密度）(Table I)
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: hierarchical（RL 高层决策 + MPC 低层控制）
- **input_representation**: vectorized scene（运动学状态向量）
- **output_representation**: waypoints + 参考速度 + 换道指令（由 MPC 转换为控制命令）
- **action_space**: 离散（多维离散：3 个子动作空间）—— 路点选择（5 个最近路点）、参考速度（5 档：0, vlimit/4, vlimit/2, 3vlimit/4, vlimit）、换道（左/保持/右）
- **safety_mechanism**: MPC 控制器（CasADi + IPOPT 求解，保证车辆动力学约束）
- **interpretability**: language explanation（LLM agent 的推理过程提供可解释的课程/奖励设计理由）
- **simulator_or_real_world**: CARLA
- **closed_loop_eval**: yes
- **collision_rate**: 15%（超车任务 High 密度）/ 13%（汇入任务 High 密度）(Table I)

### 世界模型特化

- **model_type**: 不适用（非世界模型论文）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用
- **controllability**: 不适用
- **downstream_use**: 不适用
- **fidelity_metrics**: 不适用
- **architecture**: 不适用（策略网络为 Actor-Critic MLP，2 隐藏层 256+128 单元）
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: 不适用（纯 RL 方法，无模仿学习）
- **expert_data_source**: none
- **distribution_shift_handling**: 不适用
- **policy_architecture**: MLP（Actor-Critic，2 隐藏层 256+128 单元，PyTorch 实现）
- **temporal_modeling**: 无显式时序建模（单步状态观测）

### Reward 设计深度

- **reward_type**: LLM-generated
- **reward_granularity**: dense（每步计算奖励信号）
- **reward_aggregation**: weighted-sum（由 LLM 自动设计权重，但存在权重失衡的失败案例）
- **reward_source**: LLM-code（GPT-4o 生成可执行的 Python 奖励函数代码）
- **reward_space**: observation-space（基于运动学状态变量计算）
- **reward_automation_level**: fully-auto（训练全程由 LLM agent 自动迭代生成和调整奖励函数）
- **reward_robustness**: reward-hacking-mitigation（奖励分析 agent 检查异常模式并建议修正，但论文承认仍存在 LLM 误解导致的奖励设计失败案例）

### 基础模型相关

- **foundation_model_role**: reward-generator + curriculum-designer
- **foundation_model_used**: GPT-4o
- **vlm_inference_mode**: training-only（LLM 仅在训练阶段用于生成课程和奖励函数，部署时仅执行学到的 RL 策略）

### 参考来源

- https://arxiv.org/abs/2501.05057
- https://arxiv.org/html/2501.05057v1
- https://www.themoonlight.io/en/review/learningflow-automated-policy-learning-workflow-for-urban-driving-with-large-language-models


---

## 17. Generating and Evolving Reward Functions for Highway Driving with Large Language Models {#llm-reward-gen}

### 论文基本信息

- **title**: Generating and Evolving Reward Functions for Highway Driving with Large Language Models
- **authors**:   - Xu Han
  - Qiannan Yang
  - Xianda Chen
  - Xiaowen Chu
  - Meixin Zhu
- **year**: 2025
- **venue**: IEEE IV 2025
- **venue_tier**: tier_3
- **arxiv_id**: 2406.10540
- **doi**: 10.48550/arXiv.2406.10540
- **url**: https://arxiv.org/abs/2406.10540

### 研究定位

- **problem_type**: 方法论文
- **task**: 高速公路自动驾驶（highway driving）
- **key_contribution**: 提出 LLM 驱动的 reward 函数自动生成与迭代进化框架：LLM 根据驾驶环境代码和任务描述生成初始 reward 函数代码，然后通过 RL 训练 + LLM 反思的迭代循环不断改进。精心设计的 prompt 模板显著提升 LLM 对 Highway-env 的理解。平均成功率比专家手工 reward 高 22%。
- **research_question**: 如何利用 LLM 的代码生成能力自动设计和迭代优化自动驾驶 RL 的 reward 函数，减少人工试错成本？

### 方法概述

- **learning_paradigm**: RL（在线强化学习）
- **modality**: language（LLM 生成 reward 代码）+ 数值观测（RL 训练时）
- **method_summary**: 框架分三阶段迭代运行：(1) 环境理解——向 LLM 提供任务描述和仿真环境源代码（不含 reward 函数），LLM 通过代码理解环境变量和动力学；(2) RL 训练——将 LLM 生成的 reward 函数代码嵌入 Highway-env 仿真器，每轮迭代生成 C 个独立 reward 候选进行并行 DQN 训练（20000 步/轮），评估选出最优；(3) 反思与改进——将训练性能指标（碰撞率等）以自然语言反馈给 LLM，LLM 据此修改 reward 代码（从全面重设计到局部微调）。初始实验用 GPT-4，后发现 Claude 3 Haiku 更有效且更经济，成为主要 LLM。经过约 5 轮迭代后，LLM 生成的 reward 超越人类专家设计并快速收敛至全局最优。

### 评估与结果

- **dataset**: Highway-env 仿真环境（三种交通配置各 100 个不同种子场景）
- **metrics**: 成功率 (Success Rate) 和成功步数 (Success Steps)。成功定义: 40 个决策帧内无碰撞。LLM 生成 reward 在三种场景平均成功率比人类专家设计高 22% (Figure 5)。LLM reward 在不同场景间的成功步数分布显示更好的泛化能力 (Figure 6)。Figure 4 显示经过 5 轮迭代后 LLM reward 超越人类 reward 并快速收敛。
- **baselines**: Human（Highway-env 官方仓库中由 RL 专家手工设计的 reward 函数）

### 可复现性

- **code_available**: no
- **limitations**: 1. 仅在 Highway-env 高速公路场景测试，未验证交叉路口、环岛等复杂场景；2. 未使用 Chain of Thought、RAG 等高级 prompt 技术；3. 论文未报告精确的分场景成功率数值（仅以图表展示）；4. DQN 超参数沿用 Highway-env 默认设置，未针对 LLM reward 专门调优。

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: DQN（Deep Q-Network）
- **reward_design**: LLM-generated（LLM 编码生成可执行 Python reward 函数）
- **reward_components**: 由 LLM 自动设计（论文未展示具体生成的 reward 函数代码组成），基于环境变量动态生成
- **curriculum_design**: 隐式课程学习：reward 函数通过迭代进化逐步改进，从初始版本到优化版本

### 驾驶特化

- **expert_data_source**: none（人类专家仅提供 baseline reward 函数设计，非驾驶数据）
- **simulator_or_real_world**: Highway-env

### 驾驶评测指标

- **closed_loop_eval**: yes
- **collision_rate**: 成功率隐含碰撞率信息（成功=40 帧内无碰撞），LLM reward 平均成功率比人类高 22%，即碰撞率显著降低 (Figure 5)
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end（DQN 策略直接输出离散动作）
- **output_representation**: control commands（离散动作选择）
- **safety_mechanism**: none（安全性通过 reward 函数隐式编码，无显式安全机制）
- **interpretability**: language explanation（LLM 生成的 reward 函数为可理解的 Python 代码，比 IRL 恢复的 reward 更可解释）
- **simulator_or_real_world**: Highway-env
- **closed_loop_eval**: yes
- **collision_rate**: 成功率隐含碰撞率信息（成功=40 帧内无碰撞），LLM reward 平均成功率比人类高 22%，即碰撞率显著降低 (Figure 5)

### IL 方法特化

- **expert_data_source**: none（人类专家仅提供 baseline reward 函数设计，非驾驶数据）

### Reward 设计深度

- **reward_type**: LLM-generated（LLM 编码生成可执行 reward 函数）
- **reward_source**: LLM-code（LLM 生成 Python reward 函数代码）
- **reward_space**: observation-space（reward 函数基于环境观测变量计算）
- **reward_automation_level**: fully-auto（从生成到迭代优化全自动，仅需初始 prompt）
- **reward_robustness**: dense-sparse-generalization（Figure 6 显示 LLM reward 在不同场景间泛化性优于人类 reward）

### 基础模型相关

- **foundation_model_role**: reward-generator（LLM 作为 reward 函数代码生成器和迭代优化器）
- **foundation_model_used**: Claude 3 Haiku（主要），GPT-4（初始实验）
- **vlm_inference_mode**: training-only（LLM 仅在 reward 生成/进化阶段调用，RL 训练和部署时不需要 LLM）

### 参考来源

- https://arxiv.org/abs/2406.10540
- https://arxiv.org/html/2406.10540v1
- https://ieeexplore.ieee.org/document/10919977/


---

## 18. LORD: Large Models based Opposite Reward Design for Autonomous Driving {#lord}

### 论文基本信息

- **title**: LORD: Large Models based Opposite Reward Design for Autonomous Driving
- **authors**:   - Xin Ye
  - Feng Tao
  - Abhirup Mallik
  - Burhaneddin Yaman
  - Liu Ren
- **year**: 2025
- **venue**: WACV 2025
- **venue_tier**: tier_3
- **arxiv_id**: 2403.18965
- **url**: https://arxiv.org/abs/2403.18965

### 研究定位

- **problem_type**: 方法论文
- **task**: 高速公路自动驾驶（lane change + speed control）
- **key_contribution**: 提出'反向奖励设计'（Opposite Reward Design）：利用大规模预训练模型（CLIP/S3D/SentenceBERT）通过不期望目标（如'碰撞'）的语言描述进行零样本奖励建模。核心洞察是负面目标（collision）比正面目标（drive safely）更具体、可操作，更容易被预训练模型理解。
- **research_question**: 在自动驾驶中，期望目标（如'安全驾驶'）对大模型而言模糊不可解，如何利用更具体的不期望目标（如'碰撞'）来实现有效的零样本奖励建模？

### 方法概述

- **learning_paradigm**: RL（在线强化学习）
- **modality**: multi-modal（图像/视频/文本三种模态分别测试）
- **method_summary**: LORD 将观测状态 o_t 和反向语言目标（opposite linguistic goal）通过预训练大模型映射到同一嵌入空间，计算余弦距离作为奖励：r_t = 1 - cosine_similarity(LM^o(o_t), LM^g(goal))。针对不同观测模态分别使用：图像观测用 CLIP（ViT，LAION-2B 预训练），视频观测用 S3D（HowTo100M 预训练），文本观测用 SentenceBERT。反向语言目标设计为'White car collides with a blue car'（图像/视频）或 'A collision will be happening in {ttc} seconds'（文本，TTC<5 秒时触发）。不对大模型进行微调，实现零样本奖励。

### 评估与结果

- **dataset**: Highway-env 仿真环境（训练场景: lane-4-density-2）
- **metrics**: 成功率 (SR)、行驶距离 (TD)、累计奖励 (RE)。主要结果 (Table 1): 训练环境 lane-4-density-2 中所有 LORD 变体 SR=100%，比 GRAD 高 5.88%，比 DiLu 高 30%。域外泛化 lane-5-density-3: LORD(video) SR=82.35% 为最优，LORD(image) SR=64.71%，LORD(text) SR=58.82%。反向 vs 正向目标消融 (Table 3): image 反向 64.71% vs 正向 29.41%（lane-5-density-3），video 反向 82.35% vs 正向 58.82%，text 反向 58.82% vs 正向 23.53%。
- **baselines**: GRAD（PPO + 手工 reward，图+速度奖励 0.2）, Const.（仅常数 0.2 生存奖励）, DiLu（GPT 逐步决策，无前向奖励）

### 可复现性

- **code_available**: no
- **limitations**: 1. 实验仅限于 Highway-env 仿真环境，因 baseline 仅报告该环境结果；2. 大模型能力未被充分利用，因输入为仿真图像/视频而非真实场景；3. 仅测试了'碰撞'一种不期望目标，未涉及闯红灯、占用紧急车道等交通规则违规；4. 未对大模型进行 Highway-env 域内微调。

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: PPO
- **reward_design**: language-guided（零样本，基于大模型嵌入空间的余弦距离）
- **reward_components**: 主要: 反向语言目标余弦距离（碰撞避免）；可选: 速度奖励（Table 2 中测试了加入速度奖励的变体）
- **curriculum_design**: 未提及

### 驾驶特化

- **action_space**: 离散元动作（meta-actions）：3 种车道变化（左、右、保持）× 5 种目标速度（20/25/30/35/40 km/h），共 15 个离散动作
- **observation_space**: 运动学观测: V×F 数组（V=5 辆临近车辆，F=8 维特征：位置、速度、朝向等）。奖励计算另用：图像观测（224×224 修改版仿真截图）/ 视频观测 / 文本观测（TTC 描述）
- **expert_data_source**: none（纯在线 RL 训练，无专家数据）
- **simulator_or_real_world**: Highway-env

### 驾驶评测指标

- **closed_loop_eval**: yes
- **collision_rate**: 成功率间接反映碰撞率：lane-4-density-2 LORD 所有变体 SR=100%（即 0% 碰撞）；lane-5-density-3 最优 LORD(video) SR=82.35%（即约 17.65% 碰撞）(Table 1)
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end（RL 策略直接输出离散动作）
- **input_representation**: vectorized scene（运动学观测 V×F 数组）+ 图像/视频/文本（仅用于奖励计算）
- **output_representation**: control commands（离散元动作: 车道变化 + 速度选择）
- **action_space**: 离散元动作（meta-actions）：3 种车道变化（左、右、保持）× 5 种目标速度（20/25/30/35/40 km/h），共 15 个离散动作
- **safety_mechanism**: learned constraint（反向奖励隐式编码碰撞避免）
- **interpretability**: language explanation（反向语言目标提供可解释的奖励信号来源）
- **simulator_or_real_world**: Highway-env
- **closed_loop_eval**: yes
- **collision_rate**: 成功率间接反映碰撞率：lane-4-density-2 LORD 所有变体 SR=100%（即 0% 碰撞）；lane-5-density-3 最优 LORD(video) SR=82.35%（即约 17.65% 碰撞）(Table 1)

### IL 方法特化

- **expert_data_source**: none（纯在线 RL 训练，无专家数据）

### Reward 设计深度

- **reward_type**: VLM-evaluated（CLIP/S3D/SentenceBERT 零样本评估）
- **reward_granularity**: dense（每步计算余弦距离奖励）
- **reward_aggregation**: single（单一余弦距离）
- **reward_source**: VLM-feedback（预训练大模型嵌入空间余弦距离）
- **reward_space**: language-space（视觉-语言对齐嵌入空间）
- **reward_automation_level**: semi-auto（反向语言目标需人工设计，奖励计算自动零样本）
- **reward_robustness**: sim-to-real（论文承认仿真图像限制了大模型能力发挥，真实场景可能更好）

### 基础模型相关

- **foundation_model_role**: zero-shot-reward（大模型作为零样本奖励模型）
- **foundation_model_used**: CLIP（ViT, LAION-2B）/ S3D（HowTo100M）/ SentenceBERT
- **vlm_inference_mode**: runtime（训练过程中每步调用大模型计算奖励）

### 参考来源

- https://arxiv.org/abs/2403.18965
- https://arxiv.org/html/2403.18965v1
- https://openaccess.thecvf.com/content/WACV2025/papers/Ye_LORD_Large_Models_Based_Opposite_Reward_Design_for_Autonomous_Driving_WACV_2025_paper.pdf
- https://ieeexplore.ieee.org/document/10943854/


---

## 19. NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking {#navsim}

### 论文基本信息

- **title**: NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking
- **authors**:   - Daniel Dauner (University of Tübingen / Tübingen AI Center)
  - Marcel Hallgarten (University of Tübingen / Robert Bosch GmbH)
  - Tianyu Li (OpenDriveLab, Shanghai AI Lab)
  - Xinshuo Weng (NVIDIA Research)
  - Zhiyu Huang (NVIDIA Research / Nanyang Technological University)
  - Zetong Yang (OpenDriveLab, Shanghai AI Lab)
  - Hongyang Li (OpenDriveLab, Shanghai AI Lab)
  - Igor Gilitschenski (University of Toronto / Vector Institute)
  - Boris Ivanovic (NVIDIA Research)
  - Marco Pavone (NVIDIA Research / Stanford University)
  - Andreas Geiger (University of Tübingen / Tübingen AI Center)
  - Kashyap Chitta (University of Tübingen / Tübingen AI Center)
- **year**: 2024
- **venue**: NeurIPS 2024 (Datasets and Benchmarks Track) + CoRL 2025 (v2 Pseudo-Simulation 扩展)
- **venue_tier**: tier_1
- **arxiv_id**: 2406.15349
- **url**: https://arxiv.org/abs/2406.15349
- **code_repo**: https://github.com/autonomousvision/navsim

### 研究定位

- **problem_type**: benchmark
- **task**: 自动驾驶规划评测 (autonomous driving planning evaluation)
- **key_contribution**: 提出介于开环评测和闭环评测之间的非反应式伪模拟方法论 NAVSIM，设计 PDMScore (PDMS) 综合评估指标，整合 progress/safety/comfort 等维度。在大规模真实数据上实现模拟级指标计算，PDMS 与闭环评测分数的相关性显著优于传统位移误差指标。CVPR 2024 挑战赛吸引 143 支团队。
- **research_question**: 如何在保持开环评测效率的同时获得接近闭环评测的鲁棒性，避免传统位移误差指标对规划性能的误导？

### 方法概述

- **learning_paradigm**: supervised (评测框架本身；被评测方法涵盖多种范式)
- **modality**: multi-modal (camera + lidar)
- **method_summary**: NAVSIM 提出非反应式伪模拟方法：驾驶策略仅在每个场景的初始帧执行一次推理，产出 4 秒规划轨迹（10Hz，共 40 个时间步），然后通过 LQR 控制器在 BEV 抽象中展开轨迹，计算模拟级指标。核心指标 PDMScore 由两个乘性惩罚（无过错碰撞 NC、可行驶区域合规 DAC）和三个加权分量（目标进度 EP 权重 5、碰撞时间 TTC 权重 5、舒适度 C 权重 2）组成。v2 版本 (CoRL 2025) 扩展为 EPDMS，新增车道保持 LK、行驶方向合规 DDC、交通信号灯合规 TLC、历史舒适度 HC、扩展舒适度 EC 等指标，并引入人类过滤机制消除假阳性惩罚。

### 评估与结果

- **dataset**: OpenScene (nuPlan 数据集重新分发版)：120 小时驾驶数据 @ 2Hz，8 个相机 (1920x1080)，5 组合并 LiDAR。划分: navtrain 103k 样本、navtest 12k 样本、navmini 396 场景。总量约 450GB (较原 nuPlan 20TB 缩减 10 倍)。
- **metrics**: PDMScore (PDMS) v1: NC × DAC × (5×TTC + 2×C + 5×EP) / 12；各 baseline 分数 (Table 1 / navtest): TransFuser 84.0, LTF 83.8, UniAD 83.4, PARA-Drive 84.0, Ego Status MLP 65.6, Constant Velocity 21.6, Human 94.8；NC/DAC/TTC/EP/Comfort 各子分数见 Table 1
- **baselines**: TransFuser (camera+LiDAR+video) 84.0 PDMS, Latent TransFuser (camera-only) 83.8, UniAD (BEVFormer) 83.4, PARA-Drive (并行架构) 84.0, Ego Status MLP 65.6, Constant Velocity 21.6, Human 94.8 (Table 1)

### 可复现性

- **code_available**: yes
- **limitations**: 不适用

### RL 方法特化

- **rl_paradigm**: offline RL [uncertain — NAVSIM 本身是评测框架而非 RL 方法；此处描述其可用于评测 RL/IL 策略]
- **policy_type**: 其他 (评测框架，不限定策略类型；已评测 BC 和规则式策略)
- **reward_design**: 手工设计的多目标评估指标 PDMScore，虽然不是传统 RL reward，但其设计理念等效于 multi-objective reward 聚合：乘性惩罚 (NC, DAC) 作为硬约束 + 加权求和 (EP, TTC, C) 作为软目标
- **reward_components**: 安全性: NC (无过错碰撞, 乘性, {0, 0.5, 1}) + TTC (碰撞时间, 权重 5, {0,1})；效率: EP (目标进度, 权重 5, [0,1])；舒适性: C (加速度/jerk 约束, 权重 2, {0,1})；合规性: DAC (可行驶区域, 乘性, {0,1})
- **reward_conflict_handling**: 乘性-加权混合聚合: 安全硬约束 (NC, DAC) 使用乘法（违反则清零），软目标 (EP, TTC, C) 使用加权平均。权重分配: EP=5, TTC=5, C=2，归一化分母=12
- **curriculum_design**: 未涉及
- **exploration_strategy**: 不适用 (评测框架)

### 驾驶特化

- **action_space**: trajectory (4 秒轨迹 @ 10Hz = 40 个 waypoints)
- **observation_space**: raw sensor (8 个相机 1920×1080 + 5 组合并 LiDAR) + BEV 抽象 (用于指标计算)
- **expert_data_source**: human driving (nuPlan/OpenScene 真实驾驶数据)
- **simulator_or_real_world**: NAVSIM (非反应式伪模拟) / nuPlan (闭环对比验证)

### 驾驶评测指标

- **closed_loop_eval**: no (非反应式伪模拟，非严格闭环；但设计目标是近似闭环指标)
- **driving_score**: PDMScore: TransFuser 84.0, Human 94.8 (Table 1, navtest)
- **route_completion**: EP (Ego Progress): TransFuser 79.2%, Human 87.5% (Table 1)
- **collision_rate**: NC (No Collision): TransFuser 97.7%, Human 100% (Table 1)
- **long_horizon_planning**: no (4 秒固定规划窗口)

### 规划特化

- **planning_paradigm**: end-to-end (评测框架支持 modular 和 e2e 方法评测)
- **input_representation**: raw sensor (cameras + LiDAR) + BEV (指标计算用)
- **output_representation**: trajectory (4 秒 @ 10Hz 轨迹，通过 LQR 控制器执行)
- **action_space**: trajectory (4 秒轨迹 @ 10Hz = 40 个 waypoints)
- **safety_mechanism**: rule-based fallback (PDMScore 中 NC/DAC 作为安全硬约束乘性惩罚)
- **interpretability**: intermediate representation (PDMScore 分解为可解释子分数: NC, DAC, TTC, EP, C)
- **simulator_or_real_world**: NAVSIM (非反应式伪模拟) / nuPlan (闭环对比验证)
- **closed_loop_eval**: no (非反应式伪模拟，非严格闭环；但设计目标是近似闭环指标)
- **driving_score**: PDMScore: TransFuser 84.0, Human 94.8 (Table 1, navtest)
- **route_completion**: EP (Ego Progress): TransFuser 79.2%, Human 87.5% (Table 1)
- **collision_rate**: NC (No Collision): TransFuser 97.7%, Human 100% (Table 1)

### 世界模型特化

- **model_type**: neural simulator [uncertain — 非传统世界模型，而是基于真实数据的非反应式伪模拟]
- **generation_modality**: BEV (鸟瞰视角抽象用于指标计算)
- **conditioning**: action-conditioned (策略输出轨迹驱动 BEV 展开)
- **rollout_horizon**: 4 秒 (40 步 @ 10Hz)；实验表明 4 秒与 15 秒闭环评测有良好相关性
- **controllability**: trajectory (评测单一策略轨迹)
- **downstream_use**: evaluation (自动驾驶规划策略评测)
- **fidelity_metrics**: PDMS 与闭环 CLS 的 Spearman/Pearson 相关性显著高于 OLS (Section 4.1)；151 个 planner (37 rule-based + 114 learned) 对比验证
- **architecture**: 运动学自行车模型 + LQR 控制器 (非神经网络世界模型)
- **temporal_consistency**: yes (基于运动学模型的时序一致展开)

### IL 方法特化

- **il_paradigm**: BC (评测的 baseline 方法如 TransFuser、UniAD 使用 BC)
- **expert_data_source**: human driving (nuPlan/OpenScene 真实驾驶数据)
- **distribution_shift_handling**: none (评测框架本身不处理分布偏移；非反应式设计回避了闭环误差累积)
- **policy_architecture**: Transformer (TransFuser) / hybrid (UniAD BEVFormer) 等多种被评测架构
- **temporal_modeling**: history stacking (当前帧 + 3 历史帧 = 1.5s @ 2Hz)

### Reward 设计深度

- **reward_type**: rule-based
- **reward_granularity**: dense
- **reward_aggregation**: multiplicative
- **reward_source**: hand-crafted
- **reward_space**: observation-space
- **reward_automation_level**: fully-manual
- **reward_robustness**: 不适用（评测基准，非训练 reward）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking
  - **authors**: ['Daniel Dauner (University of Tübingen / Tübingen AI Center)', 'Marcel Hallgarten (University of Tübingen / Robert Bosch GmbH)', 'Tianyu Li (OpenDriveLab, Shanghai AI Lab)', 'Xinshuo Weng (NVIDIA Research)', 'Zhiyu Huang (NVIDIA Research / Nanyang Technological University)', 'Zetong Yang (OpenDriveLab, Shanghai AI Lab)', 'Hongyang Li (OpenDriveLab, Shanghai AI Lab)', 'Igor Gilitschenski (University of Toronto / Vector Institute)', 'Boris Ivanovic (NVIDIA Research)', 'Marco Pavone (NVIDIA Research / Stanford University)', 'Andreas Geiger (University of Tübingen / Tübingen AI Center)', 'Kashyap Chitta (University of Tübingen / Tübingen AI Center)']
  - **year**: 2024
  - **venue**: NeurIPS 2024 (Datasets and Benchmarks Track) + CoRL 2025 (v2 Pseudo-Simulation 扩展)
  - **venue_tier**: tier_1
  - **arxiv_id**: 2406.15349
  - **doi**: None
  - **url**: https://arxiv.org/abs/2406.15349
  - **code_repo**: https://github.com/autonomousvision/navsim
  - **project_page**: None
- **research_positioning**:   - **problem_type**: benchmark
  - **task**: 自动驾驶规划评测 (autonomous driving planning evaluation)
  - **key_contribution**: 提出介于开环评测和闭环评测之间的非反应式伪模拟方法论 NAVSIM，设计 PDMScore (PDMS) 综合评估指标，整合 progress/safety/comfort 等维度。在大规模真实数据上实现模拟级指标计算，PDMS 与闭环评测分数的相关性显著优于传统位移误差指标。CVPR 2024 挑战赛吸引 143 支团队。
  - **research_question**: 如何在保持开环评测效率的同时获得接近闭环评测的鲁棒性，避免传统位移误差指标对规划性能的误导？
- **method_overview**:   - **learning_paradigm**: supervised (评测框架本身；被评测方法涵盖多种范式)
  - **modality**: multi-modal (camera + lidar)
  - **method_summary**: NAVSIM 提出非反应式伪模拟方法：驾驶策略仅在每个场景的初始帧执行一次推理，产出 4 秒规划轨迹（10Hz，共 40 个时间步），然后通过 LQR 控制器在 BEV 抽象中展开轨迹，计算模拟级指标。核心指标 PDMScore 由两个乘性惩罚（无过错碰撞 NC、可行驶区域合规 DAC）和三个加权分量（目标进度 EP 权重 5、碰撞时间 TTC 权重 5、舒适度 C 权重 2）组成。v2 版本 (CoRL 2025) 扩展为 EPDMS，新增车道保持 LK、行驶方向合规 DDC、交通信号灯合规 TLC、历史舒适度 HC、扩展舒适度 EC 等指标，并引入人类过滤机制消除假阳性惩罚。
- **evaluation**:   - **dataset**: OpenScene (nuPlan 数据集重新分发版)：120 小时驾驶数据 @ 2Hz，8 个相机 (1920x1080)，5 组合并 LiDAR。划分: navtrain 103k 样本、navtest 12k 样本、navmini 396 场景。总量约 450GB (较原 nuPlan 20TB 缩减 10 倍)。
  - **metrics**: PDMScore (PDMS) v1: NC × DAC × (5×TTC + 2×C + 5×EP) / 12；各 baseline 分数 (Table 1 / navtest): TransFuser 84.0, LTF 83.8, UniAD 83.4, PARA-Drive 84.0, Ego Status MLP 65.6, Constant Velocity 21.6, Human 94.8；NC/DAC/TTC/EP/Comfort 各子分数见 Table 1
  - **baselines**: TransFuser (camera+LiDAR+video) 84.0 PDMS, Latent TransFuser (camera-only) 83.8, UniAD (BEVFormer) 83.4, PARA-Drive (并行架构) 84.0, Ego Status MLP 65.6, Constant Velocity 21.6, Human 94.8 (Table 1)
- **rl_method**:   - **rl_paradigm**: offline RL [uncertain — NAVSIM 本身是评测框架而非 RL 方法；此处描述其可用于评测 RL/IL 策略]
  - **policy_type**: 其他 (评测框架，不限定策略类型；已评测 BC 和规则式策略)
  - **reward_design**: 手工设计的多目标评估指标 PDMScore，虽然不是传统 RL reward，但其设计理念等效于 multi-objective reward 聚合：乘性惩罚 (NC, DAC) 作为硬约束 + 加权求和 (EP, TTC, C) 作为软目标
  - **reward_components**: 安全性: NC (无过错碰撞, 乘性, {0, 0.5, 1}) + TTC (碰撞时间, 权重 5, {0,1})；效率: EP (目标进度, 权重 5, [0,1])；舒适性: C (加速度/jerk 约束, 权重 2, {0,1})；合规性: DAC (可行驶区域, 乘性, {0,1})
  - **reward_conflict_handling**: 乘性-加权混合聚合: 安全硬约束 (NC, DAC) 使用乘法（违反则清零），软目标 (EP, TTC, C) 使用加权平均。权重分配: EP=5, TTC=5, C=2，归一化分母=12
  - **curriculum_design**: 未涉及
  - **exploration_strategy**: 不适用 (评测框架)
- **driving_specific**:   - **action_space**: trajectory (4 秒轨迹 @ 10Hz = 40 个 waypoints)
  - **observation_space**: raw sensor (8 个相机 1920×1080 + 5 组合并 LiDAR) + BEV 抽象 (用于指标计算)
  - **expert_data_source**: human driving (nuPlan/OpenScene 真实驾驶数据)
  - **simulator_or_real_world**: NAVSIM (非反应式伪模拟) / nuPlan (闭环对比验证)
- **driving_metrics**:   - **closed_loop_eval**: no (非反应式伪模拟，非严格闭环；但设计目标是近似闭环指标)
  - **driving_score**: PDMScore: TransFuser 84.0, Human 94.8 (Table 1, navtest)
  - **route_completion**: EP (Ego Progress): TransFuser 79.2%, Human 87.5% (Table 1)
  - **collision_rate**: NC (No Collision): TransFuser 97.7%, Human 100% (Table 1)
  - **intervention_rate**: None
  - **long_horizon_planning**: no (4 秒固定规划窗口)
- **planning_specific**:   - **planning_paradigm**: end-to-end (评测框架支持 modular 和 e2e 方法评测)
  - **input_representation**: raw sensor (cameras + LiDAR) + BEV (指标计算用)
  - **output_representation**: trajectory (4 秒 @ 10Hz 轨迹，通过 LQR 控制器执行)
  - **action_space**: trajectory
  - **safety_mechanism**: rule-based fallback (PDMScore 中 NC/DAC 作为安全硬约束乘性惩罚)
  - **interpretability**: intermediate representation (PDMScore 分解为可解释子分数: NC, DAC, TTC, EP, C)
  - **simulator_or_real_world**: NAVSIM (非反应式伪模拟)
  - **closed_loop_eval**: no (非反应式伪模拟；与 nuPlan 闭环进行相关性验证)
  - **driving_score**: PDMScore (PDMS): 见 Table 1
  - **route_completion**: EP: TransFuser 79.2% (Table 1)
  - **collision_rate**: NC: TransFuser 97.7% (Table 1)
- **world_model_specific**:   - **model_type**: neural simulator [uncertain — 非传统世界模型，而是基于真实数据的非反应式伪模拟]
  - **generation_modality**: BEV (鸟瞰视角抽象用于指标计算)
  - **conditioning**: action-conditioned (策略输出轨迹驱动 BEV 展开)
  - **rollout_horizon**: 4 秒 (40 步 @ 10Hz)；实验表明 4 秒与 15 秒闭环评测有良好相关性
  - **controllability**: trajectory (评测单一策略轨迹)
  - **downstream_use**: evaluation (自动驾驶规划策略评测)
  - **fidelity_metrics**: PDMS 与闭环 CLS 的 Spearman/Pearson 相关性显著高于 OLS (Section 4.1)；151 个 planner (37 rule-based + 114 learned) 对比验证
  - **architecture**: 运动学自行车模型 + LQR 控制器 (非神经网络世界模型)
  - **temporal_consistency**: yes (基于运动学模型的时序一致展开)
- **il_method**:   - **il_paradigm**: BC (评测的 baseline 方法如 TransFuser、UniAD 使用 BC)
  - **expert_data_source**: human (nuPlan/OpenScene 真实驾驶数据)
  - **distribution_shift_handling**: none (评测框架本身不处理分布偏移；非反应式设计回避了闭环误差累积)
  - **policy_architecture**: Transformer (TransFuser) / hybrid (UniAD BEVFormer) 等多种被评测架构
  - **temporal_modeling**: history stacking (当前帧 + 3 历史帧 = 1.5s @ 2Hz)

### 参考来源

- https://arxiv.org/abs/2406.15349
- https://arxiv.org/html/2406.15349v1
- https://proceedings.neurips.cc/paper_files/paper/2024/file/32768f7faf1995026ef9821c696f3404-Paper-Datasets_and_Benchmarks_Track.pdf
- https://github.com/autonomousvision/navsim
- https://github.com/autonomousvision/navsim/blob/main/docs/metrics.md
- https://openreview.net/forum?id=FXTeJvHE0k


---

## 20. Neuro-Cognitive Reward Modeling for Human-Centered Autonomous Vehicle Control {#neuro-cognitive}

### 论文基本信息

- **title**: Neuro-Cognitive Reward Modeling for Human-Centered Autonomous Vehicle Control
- **authors**:   - Zhuoli Zhuang
  - Yu-Cheng Chang
  - Yu-Kai Wang
  - Thomas Do
  - Chin-Teng Lin
- **year**: 2026
- **venue**: CVPR 2026（IEEE/CVF Conference on Computer Vision and Pattern Recognition，主会议）
- **venue_tier**: tier_1
- **arxiv_id**: 2603.25968
- **doi**: 未公开
- **url**: https://arxiv.org/abs/2603.25968
- **code_repo**: 未公开（项目主页标注 'Coming Soon'）
- **project_page**: https://alex95gogo.github.io/Cognitive-Reward/

### 研究定位

- **problem_type**: 方法论文
- **task**: 自动驾驶碰撞避免（紧急制动 + 左转避让场景）
- **key_contribution**: 提出基于 EEG 脑电信号的 reward 建模框架：收集 20 名被试在 VR 驾驶模拟器中的 EEG 数据，分析事件相关电位（ERP）响应，训练轻量 CNN 从语义分割图像预测 ERP 强度作为认知 reward 信号，融入 RL 训练循环。推理时无需 EEG 设备，实现了从神经认知信号到视觉模型的知识蒸馏。
- **research_question**: 能否利用人类大脑的事件相关电位（ERP）作为自然的认知反馈信号来构建 reward model，从而替代传统 RLHF 中耗时的人工偏好排序？

### 方法概述

- **learning_paradigm**: RL（结合 EEG 认知信号作为 reward）
- **modality**: camera（语义分割图像）+ EEG 脑电信号（训练阶段）
- **method_summary**: 框架分为三个阶段：(1) 数据收集——20 名被试在 VR 驾驶模拟器中驾驶，同步记录 64 通道 EEG（1000Hz）、眼动追踪和驾驶行为，共收集 720,000 帧数据；(2) ERP 分析与认知预测器训练——分析 300-500ms 时间窗内的 ERP 响应，以 1.7μV 峰-峰值为阈值将试次分为高/低 ERP 两类，训练轻量 3 层 CNN 从语义分割图像序列预测 ERP 强度（5 折交叉验证准确率 82%，204 FPS）；(3) RL 训练——将认知预测器输出作为 reward 分量（β=-1 惩罚高认知负荷），结合碰撞惩罚、怠速惩罚和时间间距奖励训练策略网络（浅层 CNN + 自注意力 + 双 MLP 头，辅助 TTC 预测任务）。

### 评估与结果

- **dataset**: 自建 VR 驾驶 EEG 数据集（20 名被试，720,000 帧，包含 RGB/深度/语义分割/EEG/眼动/驾驶行为多模态数据）；CARLA 仿真器用于 RL 训练和评估
- **metrics**: EEG 预测器：5 折交叉验证平均准确率 82%，204 FPS（Table 2）。驾驶性能（Table 3）：紧急制动场景——route completion 85±43%，driving score 79±31，infraction score 0.84±0.14；左转场景——route completion 67±8%，driving score 57±10，infraction score 0.77±0.05。所有指标均为最优（来源：论文 Table 3）。
- **baselines**: Vanilla RL（TD3）、Behavior Cloning（BC）、PHIL（优先经验回放 + 人类引导）、RLHF（Bradley-Terry 偏好学习，3 名标注者约 2000 对查询，约 10 小时标注）、TD3-lag（拉格朗日约束安全 RL）

### 可复现性

- **code_available**: no（Coming Soon）
- **limitations**: 样本量有限（初始招募 32 人，12 人因晕动症或注意力不足被排除，最终仅 20 人）；EEG 预测器具有场景特异性，尚未验证跨场景泛化能力；仅覆盖紧急制动和左转两个场景，场景多样性有限。

### RL 方法特化

- **rl_paradigm**: online RL（off-policy，基于 TD3 架构）
- **policy_type**: actor-critic（浅层 CNN 编码器 + 自注意力层 + 双 MLP 头，辅助 TTC 预测）
- **reward_design**: hybrid（EEG 认知信号 learned reward + 手工设计环境 reward）
- **reward_components**: 认知 reward r_cog（ERP 预测器输出，β=-1 惩罚）、碰撞惩罚 r_collide=-100、怠速惩罚 r_idle=-1（速度 <0.2m/s 时）、时间间距奖励 r_gap（鼓励保持安全跟车距离）
- **reward_conflict_handling**: weighted-sum（r_t = βr_cog + r_collide + ωr_idle + δr_gap），各分量通过固定权重系数线性组合
- **curriculum_design**: 未提及显式课程学习设计
- **exploration_strategy**: TD3 标准探索（目标策略噪声 + 动作噪声）

### 驾驶特化

- **action_space**: 连续（纵向控制 a_t ∈ [-1,1]，-1 为最大制动，1 为全油门）
- **observation_space**: raw sensor（语义分割图像序列）：s_t = {I_{t-2}, I_{t-1}, I_t}，每帧 I ∈ R^{h×w×1}，前向摄像头 90° FOV，CARLA 语义分割输出
- **expert_data_source**: human driving（VR 驾驶模拟器中的人类驾驶 EEG 数据，用于训练认知预测器，非直接作为专家演示）
- **simulator_or_real_world**: CARLA（训练：Town07/Town01；测试：Town04/Town05）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 紧急制动场景 79±31；左转场景 57±10（来源：Table 3）
- **route_completion**: 紧急制动场景 85±43%；左转场景 67±8%（来源：Table 3）
- **collision_rate**: 通过 infraction score 衡量（越高越好）：紧急制动场景 0.84±0.14；左转场景 0.77±0.05（来源：Table 3）
- **intervention_rate**: 不适用
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end（从语义分割图像直接到纵向控制指令）
- **input_representation**: raw sensor（语义分割图像序列，3 帧堆叠）
- **output_representation**: control commands（连续纵向控制 [-1,1]）+ TTC 辅助预测
- **action_space**: 连续（纵向控制 a_t ∈ [-1,1]，-1 为最大制动，1 为全油门）
- **safety_mechanism**: learned constraint（TTC 辅助预测头提供隐式安全约束，α=0.1 权重正则化）
- **interpretability**: attention map（自注意力机制可视化显示模型关注前方车辆区域，Figure 5）
- **simulator_or_real_world**: CARLA（训练：Town07/Town01；测试：Town04/Town05）
- **closed_loop_eval**: yes
- **driving_score**: 紧急制动场景 79±31；左转场景 57±10（来源：Table 3）
- **route_completion**: 紧急制动场景 85±43%；左转场景 67±8%（来源：Table 3）
- **collision_rate**: 通过 infraction score 衡量（越高越好）：紧急制动场景 0.84±0.14；左转场景 0.77±0.05（来源：Table 3）

### 世界模型特化

- **model_type**: 不适用（非世界模型论文）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **downstream_use**: 不适用
- **architecture**: 不适用

### IL 方法特化

- **il_paradigm**: 不适用（非 IL 方法；BC 仅作为 baseline 对比）
- **expert_data_source**: human driving（VR 驾驶模拟器中的人类驾驶 EEG 数据，用于训练认知预测器，非直接作为专家演示）
- **distribution_shift_handling**: 不适用
- **policy_architecture**: CNN + self-attention + MLP（浅层 3 层 CNN 编码器 → 自注意力层 → 双 MLP 头：动作预测 + TTC 预测）
- **temporal_modeling**: history stacking（连续 3 帧语义分割图像堆叠作为输入）

### Reward 设计深度

- **reward_type**: hybrid（EEG-signal learned + hand-crafted environment reward）
- **reward_granularity**: dense（每步计算所有 reward 分量）
- **reward_aggregation**: weighted-sum（r_t = βr_cog + r_collide·1_{collide} + ωr_idle·1_{idle} + δr_gap）
- **reward_source**: EEG-signal（事件相关电位 ERP 作为认知反馈）+ hand-crafted（碰撞/怠速/时间间距）
- **reward_space**: pixel-space（认知 reward 基于语义分割图像预测）+ observation-space（环境 reward 基于状态）
- **reward_automation_level**: semi-auto（需要前期 EEG 数据采集和标注，但之后认知预测器可自动生成 reward 信号，无需在线人类参与）
- **reward_robustness**: 认知预测器在 5 折交叉验证中表现稳定（准确率 77-86%），但场景泛化性尚未验证

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **expert_data_source_il**: 不适用

### 参考来源

- https://arxiv.org/abs/2603.25968
- https://arxiv.org/html/2603.25968v2
- https://alex95gogo.github.io/Cognitive-Reward/


---

## 21. nuPlan-R: A Closed-Loop Planning Benchmark for Autonomous Driving via Reactive Multi-Agent Simulation {#nuplan-r}

### 论文基本信息

- **title**: nuPlan-R: A Closed-Loop Planning Benchmark for Autonomous Driving via Reactive Multi-Agent Simulation
- **authors**:   - Mingxing Peng (HKUST (Guangzhou), Intelligent Transportation Thrust)
  - Ruoyu Yao (HKUST (Guangzhou), Robotics and Autonomous Systems Thrust)
  - Xusen Guo (HKUST (Guangzhou), Intelligent Transportation Thrust)
  - Jun Ma (HKUST (Guangzhou) / HKUST Hong Kong, Senior Member IEEE)
- **year**: 2025
- **venue**: arXiv 2025 (预印本)
- **venue_tier**: tier_4
- **arxiv_id**: 2511.10403
- **url**: https://arxiv.org/abs/2511.10403
- **code_repo**: 计划开源 (论文声称 will open-source)

### 研究定位

- **problem_type**: benchmark
- **task**: 自动驾驶闭环规划评测 (closed-loop planning evaluation)
- **key_contribution**: 在 nuPlan 框架中用噪声解耦扩散模型替代传统规则式 IDM 反应式 agent，引入交互感知 agent 选择机制和两个新评测指标 (Success Rate 和 All-Core Pass Rate)，构建更真实的闭环规划 benchmark。实验表明学习型规划器在反应式环境中表现更优，而规则型规划器在 IDM 简化动态中的优势无法泛化。
- **research_question**: 现有闭环评测基准依赖规则式反应 agent (如 IDM)，缺乏行为多样性和真实人类交互，如何构建更公平、更真实的闭环规划评测环境？

### 方法概述

- **learning_paradigm**: hybrid (扩散模型训练反应式 agent + 评测多种 IL/规则型规划器)
- **modality**: multi-modal (vectorized scene representation: agent 状态 + 地图特征)
- **method_summary**: nuPlan-R 在 nuPlan 闭环模拟框架中集成学习型反应式多 agent 模拟。核心创新包括：1) 采用 Diffusion Transformer (DiT) 架构的反应式 agent 模型，通过交叉注意力处理向量化场景表示（agent token + 地图特征），使用噪声解耦扩散方法为每个 agent-时间 token 独立分配噪声水平；2) 交互感知 agent 选择机制，综合距离衰减、相对速度和航向差异为每个周围车辆评分，选择 top-k agent 作为反应式 agent，其余使用日志回放；3) 引入 Success Rate (SR) 和 All-Core Pass Rate (PR) 两个新指标补充原有 CLS。ego 车辆和反应式 agent 以 10Hz 同步更新。

### 评估与结果

- **dataset**: nuPlan 数据集，使用 Test14-Random 和 Test14-Hard 两个测试集
- **metrics**: 反应式 agent 质量评估 (Table II): TTC JSD (×10⁻²) 本方法=1.49 vs IDM=6.15; Cluster-Traj. FID 本方法=1.84 vs IDM=2.52; Shannon Entropy 本方法=0.987 vs IDM=0.841; Off-Road 4.79% vs IDM=0.0%; 规划器评测 (Table III, Test14-Random): Diffusion-Planner CLS 88.46 (IDM-R-CLS: 83.21), PlanTF CLS 84.98 (IDM-R-CLS: 78.86), PDM-Closed CLS 90.62 (IDM-R-CLS: 91.64); (Table III, Test14-Hard): Diffusion-Planner CLS 75.70 (IDM-R-CLS: 68.83), PlanTF CLS 73.41 (IDM-R-CLS: 60.34)
- **baselines**: 反应式 agent 对比: IDM, FDM-N, Nexus, Log-Replay; 规划器评测: Log-Replay, IDM, PDM-Closed, GC-PGP, UrbanDriverOL, RasterModel, PlanTF, Diffusion-Planner, PDM-Hybrid

### 可复现性

- **code_available**: yes
- **limitations**: 不适用

### RL 方法特化

- **rl_paradigm**: model-based RL [uncertain — nuPlan-R 本身是评测框架，反应式 agent 使用扩散模型训练，评测的规划器包含 RL 和 IL 方法]
- **policy_type**: diffusion policy (反应式 agent 使用 Diffusion Transformer) / 其他 (被评测的规划器涵盖多种类型)
- **reward_design**: 手工设计的多目标评估体系：Closed-Loop Score (CLS) 聚合安全性、舒适度、碰撞时间、进度效率等子指标；新增 Success Rate (SR) 和 All-Core Pass Rate (PR)
- **reward_components**: 安全性: 碰撞检测 (ego-other collision, other-other collision)；舒适度: 加速度/jerk 约束；效率: 进度效率 (progress efficiency)；碰撞时间: TTC；合规性: off-road 检测、wrong-way 检测
- **reward_conflict_handling**: CLS 使用多子指标聚合（加权求和方式继承自 nuPlan 原始框架）；SR 和 PR 提供补充视角
- **curriculum_design**: 未涉及
- **exploration_strategy**: 不适用 (评测框架)

### 驾驶特化

- **action_space**: trajectory (规划器输出轨迹)
- **observation_space**: vectorized (向量化场景表示: agent 状态 [位置、速度、航向、尺寸] + 地图特征 [车道、交叉口])
- **expert_data_source**: human driving (nuPlan 真实驾驶数据) + rule-based planner (IDM / PDM-Closed)
- **simulator_or_real_world**: nuPlan (闭环模拟框架，集成学习型反应式 agent)

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: CLS (Test14-Random): Diffusion-Planner 88.46, PDM-Closed 90.62, PlanTF 84.98, Log-Replay 94.25; CLS (Test14-Hard): Diffusion-Planner 75.70, PDM-Closed 67.33, PlanTF 73.41, Log-Replay 85.85 (Table III)
- **collision_rate**: Ego-Other Collision (Table II, 反应式 agent 评估): 本方法 1.45% vs IDM 2.33% vs Log-Replay 1.53%
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: 评测框架支持 modular / end-to-end / hybrid 规划器
- **input_representation**: vectorized scene (agent 状态 + 地图特征)
- **output_representation**: trajectory
- **action_space**: trajectory (规划器输出轨迹)
- **safety_mechanism**: CLS 中的碰撞/off-road 惩罚子指标
- **interpretability**: none (基础框架不提供可解释性机制)
- **simulator_or_real_world**: nuPlan (闭环模拟框架，集成学习型反应式 agent)
- **closed_loop_eval**: yes
- **driving_score**: CLS (Test14-Random): Diffusion-Planner 88.46, PDM-Closed 90.62, PlanTF 84.98, Log-Replay 94.25; CLS (Test14-Hard): Diffusion-Planner 75.70, PDM-Closed 67.33, PlanTF 73.41, Log-Replay 85.85 (Table III)
- **collision_rate**: Ego-Other Collision (Table II, 反应式 agent 评估): 本方法 1.45% vs IDM 2.33% vs Log-Replay 1.53%

### 世界模型特化

- **model_type**: neural simulator (学习型反应式 agent 实现的多 agent 模拟)
- **generation_modality**: BEV (鸟瞰视角轨迹生成)
- **conditioning**: action-conditioned (ego planner 动作影响反应式 agent 行为)
- **rollout_horizon**: 闭环模拟持续整个场景长度 (nuPlan 标准场景)
- **controllability**: actor behavior (反应式 agent 行为可通过噪声调度和 agent 选择机制控制)
- **downstream_use**: evaluation / closed-loop simulation
- **fidelity_metrics**: TTC JSD (×10⁻²): 1.49 (vs IDM 6.15); Cluster-Trajectory FID: 1.84 (vs IDM 2.52); Shannon Entropy: 0.987 (vs IDM 0.841) — Table II
- **architecture**: Diffusion Transformer (DiT) + cross-attention + 噪声解耦扩散 (基于 Nexus 框架)
- **temporal_consistency**: yes (噪声解耦设计: 逐帧替换机制，低噪声 token 替换为新高噪声帧以适应环境变化)

### IL 方法特化

- **il_paradigm**: BC (被评测的学习型规划器如 GC-PGP, UrbanDriverOL, PlanTF, Diffusion-Planner 使用 IL/BC)
- **expert_data_source**: human driving (nuPlan 真实驾驶数据) + rule-based planner (IDM / PDM-Closed)
- **distribution_shift_handling**: 未详述（评测框架层面关注反应式环境对分布偏移的影响）
- **policy_architecture**: Transformer (PlanTF) / diffusion (Diffusion-Planner) / GNN (GC-PGP) / CNN (RasterModel) 等多种
- **temporal_modeling**: 未统一详述

### Reward 设计深度

- **reward_type**: rule-based
- **reward_granularity**: dense
- **reward_aggregation**: multiplicative
- **reward_source**: hand-crafted
- **reward_space**: observation-space
- **reward_automation_level**: fully-manual
- **reward_robustness**: 不适用（评测基准）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: nuPlan-R: A Closed-Loop Planning Benchmark for Autonomous Driving via Reactive Multi-Agent Simulation
  - **authors**: ['Mingxing Peng (HKUST (Guangzhou), Intelligent Transportation Thrust)', 'Ruoyu Yao (HKUST (Guangzhou), Robotics and Autonomous Systems Thrust)', 'Xusen Guo (HKUST (Guangzhou), Intelligent Transportation Thrust)', 'Jun Ma (HKUST (Guangzhou) / HKUST Hong Kong, Senior Member IEEE)']
  - **year**: 2025
  - **venue**: arXiv 2025 (预印本)
  - **venue_tier**: tier_4
  - **arxiv_id**: 2511.10403
  - **doi**: None
  - **url**: https://arxiv.org/abs/2511.10403
  - **code_repo**: 计划开源 (论文声称 will open-source)
  - **project_page**: None
- **research_positioning**:   - **problem_type**: benchmark
  - **task**: 自动驾驶闭环规划评测 (closed-loop planning evaluation)
  - **key_contribution**: 在 nuPlan 框架中用噪声解耦扩散模型替代传统规则式 IDM 反应式 agent，引入交互感知 agent 选择机制和两个新评测指标 (Success Rate 和 All-Core Pass Rate)，构建更真实的闭环规划 benchmark。实验表明学习型规划器在反应式环境中表现更优，而规则型规划器在 IDM 简化动态中的优势无法泛化。
  - **research_question**: 现有闭环评测基准依赖规则式反应 agent (如 IDM)，缺乏行为多样性和真实人类交互，如何构建更公平、更真实的闭环规划评测环境？
- **method_overview**:   - **learning_paradigm**: hybrid (扩散模型训练反应式 agent + 评测多种 IL/规则型规划器)
  - **modality**: multi-modal (vectorized scene representation: agent 状态 + 地图特征)
  - **method_summary**: nuPlan-R 在 nuPlan 闭环模拟框架中集成学习型反应式多 agent 模拟。核心创新包括：1) 采用 Diffusion Transformer (DiT) 架构的反应式 agent 模型，通过交叉注意力处理向量化场景表示（agent token + 地图特征），使用噪声解耦扩散方法为每个 agent-时间 token 独立分配噪声水平；2) 交互感知 agent 选择机制，综合距离衰减、相对速度和航向差异为每个周围车辆评分，选择 top-k agent 作为反应式 agent，其余使用日志回放；3) 引入 Success Rate (SR) 和 All-Core Pass Rate (PR) 两个新指标补充原有 CLS。ego 车辆和反应式 agent 以 10Hz 同步更新。
- **evaluation**:   - **dataset**: nuPlan 数据集，使用 Test14-Random 和 Test14-Hard 两个测试集
  - **metrics**: 反应式 agent 质量评估 (Table II): TTC JSD (×10⁻²) 本方法=1.49 vs IDM=6.15; Cluster-Traj. FID 本方法=1.84 vs IDM=2.52; Shannon Entropy 本方法=0.987 vs IDM=0.841; Off-Road 4.79% vs IDM=0.0%; 规划器评测 (Table III, Test14-Random): Diffusion-Planner CLS 88.46 (IDM-R-CLS: 83.21), PlanTF CLS 84.98 (IDM-R-CLS: 78.86), PDM-Closed CLS 90.62 (IDM-R-CLS: 91.64); (Table III, Test14-Hard): Diffusion-Planner CLS 75.70 (IDM-R-CLS: 68.83), PlanTF CLS 73.41 (IDM-R-CLS: 60.34)
  - **baselines**: 反应式 agent 对比: IDM, FDM-N, Nexus, Log-Replay; 规划器评测: Log-Replay, IDM, PDM-Closed, GC-PGP, UrbanDriverOL, RasterModel, PlanTF, Diffusion-Planner, PDM-Hybrid
- **rl_method**:   - **rl_paradigm**: model-based RL [uncertain — nuPlan-R 本身是评测框架，反应式 agent 使用扩散模型训练，评测的规划器包含 RL 和 IL 方法]
  - **policy_type**: diffusion policy (反应式 agent 使用 Diffusion Transformer) / 其他 (被评测的规划器涵盖多种类型)
  - **reward_design**: 手工设计的多目标评估体系：Closed-Loop Score (CLS) 聚合安全性、舒适度、碰撞时间、进度效率等子指标；新增 Success Rate (SR) 和 All-Core Pass Rate (PR)
  - **reward_components**: 安全性: 碰撞检测 (ego-other collision, other-other collision)；舒适度: 加速度/jerk 约束；效率: 进度效率 (progress efficiency)；碰撞时间: TTC；合规性: off-road 检测、wrong-way 检测
  - **reward_conflict_handling**: CLS 使用多子指标聚合（加权求和方式继承自 nuPlan 原始框架）；SR 和 PR 提供补充视角
  - **curriculum_design**: 未涉及
  - **exploration_strategy**: 不适用 (评测框架)
- **driving_specific**:   - **action_space**: trajectory (规划器输出轨迹)
  - **observation_space**: vectorized (向量化场景表示: agent 状态 [位置、速度、航向、尺寸] + 地图特征 [车道、交叉口])
  - **expert_data_source**: human driving (nuPlan 真实驾驶数据) + rule-based planner (IDM / PDM-Closed)
  - **simulator_or_real_world**: nuPlan (闭环模拟框架，集成学习型反应式 agent)
- **driving_metrics**:   - **closed_loop_eval**: yes
  - **driving_score**: CLS (Test14-Random): Diffusion-Planner 88.46, PDM-Closed 90.62, PlanTF 84.98, Log-Replay 94.25; CLS (Test14-Hard): Diffusion-Planner 75.70, PDM-Closed 67.33, PlanTF 73.41, Log-Replay 85.85 (Table III)
  - **route_completion**: None
  - **collision_rate**: Ego-Other Collision (Table II, 反应式 agent 评估): 本方法 1.45% vs IDM 2.33% vs Log-Replay 1.53%
  - **intervention_rate**: None
  - **long_horizon_planning**: 未提及
- **planning_specific**:   - **planning_paradigm**: 评测框架支持 modular / end-to-end / hybrid 规划器
  - **input_representation**: vectorized scene (agent 状态 + 地图特征)
  - **output_representation**: trajectory
  - **action_space**: trajectory
  - **safety_mechanism**: CLS 中的碰撞/off-road 惩罚子指标
  - **interpretability**: none (基础框架不提供可解释性机制)
  - **simulator_or_real_world**: nuPlan (闭环模拟)
  - **closed_loop_eval**: yes
  - **driving_score**: CLS: 见 Table III
  - **route_completion**: None
  - **collision_rate**: 见 Table II 和 Table III
- **world_model_specific**:   - **model_type**: neural simulator (学习型反应式 agent 实现的多 agent 模拟)
  - **generation_modality**: BEV (鸟瞰视角轨迹生成)
  - **conditioning**: action-conditioned (ego planner 动作影响反应式 agent 行为)
  - **rollout_horizon**: 闭环模拟持续整个场景长度 (nuPlan 标准场景)
  - **controllability**: actor behavior (反应式 agent 行为可通过噪声调度和 agent 选择机制控制)
  - **downstream_use**: evaluation / closed-loop simulation
  - **fidelity_metrics**: TTC JSD (×10⁻²): 1.49 (vs IDM 6.15); Cluster-Trajectory FID: 1.84 (vs IDM 2.52); Shannon Entropy: 0.987 (vs IDM 0.841) — Table II
  - **architecture**: Diffusion Transformer (DiT) + cross-attention + 噪声解耦扩散 (基于 Nexus 框架)
  - **temporal_consistency**: yes (噪声解耦设计: 逐帧替换机制，低噪声 token 替换为新高噪声帧以适应环境变化)
- **il_method**:   - **il_paradigm**: BC (被评测的学习型规划器如 GC-PGP, UrbanDriverOL, PlanTF, Diffusion-Planner 使用 IL/BC)
  - **expert_data_source**: human (nuPlan 真实驾驶数据)
  - **distribution_shift_handling**: 未详述（评测框架层面关注反应式环境对分布偏移的影响）
  - **policy_architecture**: Transformer (PlanTF) / diffusion (Diffusion-Planner) / GNN (GC-PGP) / CNN (RasterModel) 等多种
  - **temporal_modeling**: 未统一详述

### 参考来源

- https://arxiv.org/abs/2511.10403
- https://arxiv.org/html/2511.10403v1
- https://www.alphaxiv.org/overview/2511.10403
- https://www.themoonlight.io/en/review/nuplan-r-a-closed-loop-planning-benchmark-for-autonomous-driving-via-reactive-multi-agent-simulation


---

## 22. Pseudo-Expert Regularized Offline RL for End-to-End Autonomous Driving in Photorealistic Closed-Loop Environments {#offline-rl-e2e}

### 论文基本信息

- **title**: Pseudo-Expert Regularized Offline RL for End-to-End Autonomous Driving in Photorealistic Closed-Loop Environments
- **authors**: Chihiro Noguchi, Takaki Yamamoto
- **year**: 2025
- **venue**: CVPR Findings 2026
- **venue_tier**: tier_1
- **arxiv_id**: 2512.18662
- **url**: https://arxiv.org/abs/2512.18662
- **code_repo**: https://github.com/ToyotaInfoTech/PEBC

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶 (urban driving)，端到端轨迹规划，安全关键场景处理
- **key_contribution**: 提出纯相机端到端 offline RL 框架 (PEBC)，仅在固定模拟器数据集上训练，不需要额外在线探索。核心创新是伪专家正则化 (Pseudo-Expert Behavior Cloning): 动态构建伪真值轨迹作为行为正则化信号，解决 offline RL 中 OOD 动作过估计问题。在 NeuroNCAP 神经渲染闭环环境中，安全关键场景碰撞率 29.9% vs IL baseline 65.9%，SRC 指标达 37.0。
- **research_question**: 如何在不需要在线交互的前提下，利用 offline RL 突破端到端自动驾驶模仿学习的固有失败模式，同时解决 offline RL 的 OOD 过估计不稳定性？

### 方法概述

- **learning_paradigm**: offline RL
- **modality**: camera (纯相机输入 + 自车状态)
- **method_summary**: 基于 VADv2 架构构建行为正则化 actor-critic 框架。方法包含三个关键组件: (1) 伪专家构建 — 对每个训练状态 s，找到最近的两个真值路点进行线性插值，选择欧氏距离最小的离散动作作为伪专家动作 a_E(s)；(2) Actor 损失 = RL 策略梯度目标 - α·伪专家 BC 正则化项，α 控制正则化强度；(3) Reward 设计 = w_imitation·r_imitation + w_event·r_event，其中 r_imitation=-D(a, a_E) 为密集信号，r_event 为碰撞/出界等终止事件稀疏惩罚 (C=-10)。使用 4096 个离散动作原型 (k-means 聚类专家轨迹)，EMA 目标网络 (τ=1e-4) 和 actor 损失权重调度稳定训练。

### 评估与结果

- **dataset**: nuScenes (训练数据通过行为策略在 NeuroNCAP 中收集; 评测使用 nuScenes 验证集 137 场景 + 20 个安全关键场景)
- **metrics**: 一般驾驶 (Table 1): Collision Rate 51.1%, Route Completion 52.8%, Longitudinal Jerk 0.75, Lateral Jerk 0.27 (VADv2* 最佳配置)。安全关键场景 (Table 1): Collision Rate 29.9%, SRC 37.0, JSR 34.3。VADv2† 变体: 一般驾驶 CR 35.8% RC 72.0%, 安全场景 CR 74.7%。消融实验 BC 权重 α (Table 2): α=0 时 CR 87.3%; α=0.1 最优 SRC 37.0。Reward 分量消融 (Table 3): 无 imitation reward 时 RC 降至 26.5%。行为策略消融 (Table 4): VAD(σ=0.2)+VAD(σ=0.4) 混合最优。
- **baselines**: UniAD (IL, CR 61.3%), VAD (IL, CR 67.2%), SparseDrive (IL, CR 81.8%), VADv2 (IL, CR 73.0%), VADv2 w/ Expert BC (IL, CR 66.4%), VADv2 w/ std. BC (Offline RL, CR 69.3%)

### 可复现性

- **code_available**: partial (代码仓库已创建但标注为 'currently under preparation', 待审批后发布)
- **limitations**: 论文承认 offline RL 中行为策略的原则性选择是一个关键但未充分探索的问题 ('we do not yet establish comprehensive criteria for behavior policy selection')。Jerk 指标未被显式优化，IL baseline 在舒适性指标上优于 offline RL 方法。仅在 nuScenes 规模数据集上验证，未在更大规模数据上测试。

### RL 方法特化

- **rl_paradigm**: offline RL
- **policy_type**: actor-critic (行为正则化 actor-critic, 基于 VADv2 架构)，离散动作空间 K=4096 个动作原型
- **reward_design**: 混合: 手工设计的密集模仿 reward + 稀疏事件 reward。r = w_imitation · r_imitation + w_event · r_event。r_imitation = -D(a_π_β, a_E(s))，为策略动作与伪专家动作的欧氏距离负值 (密集信号)。r_event = 终止事件惩罚 (碰撞/出路边/偏离路线各 C=-10)。默认参数 w_imitation=0.1, w_event=1.0。
- **reward_components**: 两个分量: (1) r_imitation — 密集模仿信号，衡量当前策略动作与伪专家动作的距离，引导策略保持在安全分布附近；(2) r_event — 稀疏终止事件惩罚，包含碰撞、驶出可行驶区域、偏离路线三种终止条件，惩罚值 C=-10。
- **reward_conflict_handling**: 加权求和: r = 0.1·r_imitation + 1.0·r_event，通过固定权重平衡密集引导与稀疏安全惩罚
- **curriculum_design**: 未明确提及课程学习。行为策略通过不同噪声水平 (σ∈{0.1, 0.2, 0.4}) 和策略组合隐式提供难度梯度。
- **exploration_strategy**: offline RL 无在线探索。通过行为策略多样性 (不同噪声水平 VAD(σ=0.2)+VAD(σ=0.4) 混合) 和伪专家正则化实现离线数据的有效利用。

### 驾驶特化

- **action_space**: 离散动作原型 (K=4096, k-means 聚类 nuScenes 专家轨迹)，每个原型代表完整的未来自车轨迹路点序列
- **observation_space**: raw sensor + BEV: 多视角相机图像 (exteroceptive) + 自车状态 (速度、转向角, proprioceptive)，通过可变形交叉注意力编码为 BEV 特征 (H×W×D 空间表示)
- **expert_data_source**: rule-based planner (VAD/VADv2 IL 策略加高斯噪声作为行为策略，在 NeuroNCAP 模拟器中收集数据; 伪专家从原始 nuScenes 专家日志插值构建)
- **simulator_or_real_world**: NeuroNCAP (基于 NeuRAD 神经渲染引擎, 从 nuScenes 公开数据学习的光真实感闭环模拟环境)

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 未使用标准 driving score 指标
- **route_completion**: 一般驾驶: 52.8% (VADv2* 最佳配置, Table 1); 72.0% (VADv2† 变体)
- **collision_rate**: 一般驾驶: 51.1% (VADv2*), 35.8% (VADv2†); 安全关键场景: 29.9% (VADv2*), 74.7% (VADv2†) (Table 1)

### 规划特化

- **planning_paradigm**: end-to-end
- **input_representation**: raw sensor (多视角相机图像 + 自车状态, 编码为 BEV 特征)
- **output_representation**: trajectory (从 4096 个离散动作原型中选择, 每个原型代表完整轨迹路点)
- **action_space**: 离散动作原型 (K=4096, k-means 聚类 nuScenes 专家轨迹)，每个原型代表完整的未来自车轨迹路点序列
- **safety_mechanism**: learned constraint (伪专家正则化作为隐式安全约束, 防止策略偏离专家行为分布; 事件惩罚 C=-10 对碰撞/出界进行显式惩罚)
- **interpretability**: none (无显式可解释性机制)
- **simulator_or_real_world**: NeuroNCAP (基于 NeuRAD 神经渲染引擎, 从 nuScenes 公开数据学习的光真实感闭环模拟环境)
- **closed_loop_eval**: yes
- **driving_score**: 未使用标准 driving score 指标
- **route_completion**: 一般驾驶: 52.8% (VADv2* 最佳配置, Table 1); 72.0% (VADv2† 变体)
- **collision_rate**: 一般驾驶: 51.1% (VADv2*), 35.8% (VADv2†); 安全关键场景: 29.9% (VADv2*), 74.7% (VADv2†) (Table 1)

### 世界模型特化

- **model_type**: 不适用 — 本文不包含世界模型组件
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用
- **controllability**: 不适用
- **downstream_use**: 不适用
- **fidelity_metrics**: 不适用
- **architecture**: 不适用
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: BC (VADv2 IL 预训练作为初始化; 伪专家 BC 作为 offline RL 正则化项)
- **expert_data_source**: rule-based planner (VAD/VADv2 IL 策略加高斯噪声作为行为策略，在 NeuroNCAP 模拟器中收集数据; 伪专家从原始 nuScenes 专家日志插值构建)
- **distribution_shift_handling**: offline RL 伪专家正则化 (α 权重控制 BC 正则化强度, 防止 OOD 动作过估计)
- **policy_architecture**: hybrid (VADv2 backbone: 多视角编码器 + BEV 可变形交叉注意力解码器 + 离散动作分类头)

### Reward 设计深度

- **reward_type**: rule-based
- **reward_granularity**: dense
- **reward_aggregation**: weighted-sum
- **reward_source**: hand-crafted
- **reward_space**: observation-space
- **reward_automation_level**: fully-manual
- **reward_robustness**: dense-sparse-generalization

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: Pseudo-Expert Regularized Offline RL for End-to-End Autonomous Driving in Photorealistic Closed-Loop Environments
  - **authors**: ['Chihiro Noguchi', 'Takaki Yamamoto']
  - **year**: 2025
  - **venue**: CVPR Findings 2026
  - **venue_tier**: tier_1
  - **arxiv_id**: 2512.18662
  - **doi**: None
  - **url**: https://arxiv.org/abs/2512.18662
  - **code_repo**: https://github.com/ToyotaInfoTech/PEBC
  - **project_page**: None
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 城市自动驾驶 (urban driving)，端到端轨迹规划，安全关键场景处理
  - **key_contribution**: 提出纯相机端到端 offline RL 框架 (PEBC)，仅在固定模拟器数据集上训练，不需要额外在线探索。核心创新是伪专家正则化 (Pseudo-Expert Behavior Cloning): 动态构建伪真值轨迹作为行为正则化信号，解决 offline RL 中 OOD 动作过估计问题。在 NeuroNCAP 神经渲染闭环环境中，安全关键场景碰撞率 29.9% vs IL baseline 65.9%，SRC 指标达 37.0。
  - **research_question**: 如何在不需要在线交互的前提下，利用 offline RL 突破端到端自动驾驶模仿学习的固有失败模式，同时解决 offline RL 的 OOD 过估计不稳定性？
- **method_overview**:   - **learning_paradigm**: offline RL
  - **modality**: camera (纯相机输入 + 自车状态)
  - **method_summary**: 基于 VADv2 架构构建行为正则化 actor-critic 框架。方法包含三个关键组件: (1) 伪专家构建 — 对每个训练状态 s，找到最近的两个真值路点进行线性插值，选择欧氏距离最小的离散动作作为伪专家动作 a_E(s)；(2) Actor 损失 = RL 策略梯度目标 - α·伪专家 BC 正则化项，α 控制正则化强度；(3) Reward 设计 = w_imitation·r_imitation + w_event·r_event，其中 r_imitation=-D(a, a_E) 为密集信号，r_event 为碰撞/出界等终止事件稀疏惩罚 (C=-10)。使用 4096 个离散动作原型 (k-means 聚类专家轨迹)，EMA 目标网络 (τ=1e-4) 和 actor 损失权重调度稳定训练。
- **evaluation**:   - **dataset**: nuScenes (训练数据通过行为策略在 NeuroNCAP 中收集; 评测使用 nuScenes 验证集 137 场景 + 20 个安全关键场景)
  - **metrics**: 一般驾驶 (Table 1): Collision Rate 51.1%, Route Completion 52.8%, Longitudinal Jerk 0.75, Lateral Jerk 0.27 (VADv2* 最佳配置)。安全关键场景 (Table 1): Collision Rate 29.9%, SRC 37.0, JSR 34.3。VADv2† 变体: 一般驾驶 CR 35.8% RC 72.0%, 安全场景 CR 74.7%。消融实验 BC 权重 α (Table 2): α=0 时 CR 87.3%; α=0.1 最优 SRC 37.0。Reward 分量消融 (Table 3): 无 imitation reward 时 RC 降至 26.5%。行为策略消融 (Table 4): VAD(σ=0.2)+VAD(σ=0.4) 混合最优。
  - **baselines**: UniAD (IL, CR 61.3%), VAD (IL, CR 67.2%), SparseDrive (IL, CR 81.8%), VADv2 (IL, CR 73.0%), VADv2 w/ Expert BC (IL, CR 66.4%), VADv2 w/ std. BC (Offline RL, CR 69.3%)
- **可复现性**:   - **code_available**: partial (代码仓库已创建但标注为 'currently under preparation', 待审批后发布)
  - **limitations**: 论文承认 offline RL 中行为策略的原则性选择是一个关键但未充分探索的问题 ('we do not yet establish comprehensive criteria for behavior policy selection')。Jerk 指标未被显式优化，IL baseline 在舒适性指标上优于 offline RL 方法。仅在 nuScenes 规模数据集上验证，未在更大规模数据上测试。
- **rl_method**:   - **rl_paradigm**: offline RL
  - **policy_type**: actor-critic (行为正则化 actor-critic, 基于 VADv2 架构)，离散动作空间 K=4096 个动作原型
  - **reward_design**: 混合: 手工设计的密集模仿 reward + 稀疏事件 reward。r = w_imitation · r_imitation + w_event · r_event。r_imitation = -D(a_π_β, a_E(s))，为策略动作与伪专家动作的欧氏距离负值 (密集信号)。r_event = 终止事件惩罚 (碰撞/出路边/偏离路线各 C=-10)。默认参数 w_imitation=0.1, w_event=1.0。
  - **reward_components**: 两个分量: (1) r_imitation — 密集模仿信号，衡量当前策略动作与伪专家动作的距离，引导策略保持在安全分布附近；(2) r_event — 稀疏终止事件惩罚，包含碰撞、驶出可行驶区域、偏离路线三种终止条件，惩罚值 C=-10。
  - **reward_conflict_handling**: 加权求和: r = 0.1·r_imitation + 1.0·r_event，通过固定权重平衡密集引导与稀疏安全惩罚
  - **curriculum_design**: 未明确提及课程学习。行为策略通过不同噪声水平 (σ∈{0.1, 0.2, 0.4}) 和策略组合隐式提供难度梯度。
  - **exploration_strategy**: offline RL 无在线探索。通过行为策略多样性 (不同噪声水平 VAD(σ=0.2)+VAD(σ=0.4) 混合) 和伪专家正则化实现离线数据的有效利用。
- **driving_specific**:   - **action_space**: 离散动作原型 (K=4096, k-means 聚类 nuScenes 专家轨迹)，每个原型代表完整的未来自车轨迹路点序列
  - **observation_space**: raw sensor + BEV: 多视角相机图像 (exteroceptive) + 自车状态 (速度、转向角, proprioceptive)，通过可变形交叉注意力编码为 BEV 特征 (H×W×D 空间表示)
  - **expert_data_source**: rule-based planner (VAD/VADv2 IL 策略加高斯噪声作为行为策略，在 NeuroNCAP 模拟器中收集数据; 伪专家从原始 nuScenes 专家日志插值构建)
  - **simulator_or_real_world**: NeuroNCAP (基于 NeuRAD 神经渲染引擎, 从 nuScenes 公开数据学习的光真实感闭环模拟环境)
- **driving_metrics**:   - **closed_loop_eval**: yes
  - **driving_score**: 未使用标准 driving score 指标
  - **route_completion**: 一般驾驶: 52.8% (VADv2* 最佳配置, Table 1); 72.0% (VADv2† 变体)
  - **collision_rate**: 一般驾驶: 51.1% (VADv2*), 35.8% (VADv2†); 安全关键场景: 29.9% (VADv2*), 74.7% (VADv2†) (Table 1)
  - **intervention_rate**: 未提及
  - **long_horizon_planning**: 未提及
- **planning_specific**:   - **planning_paradigm**: end-to-end
  - **input_representation**: raw sensor (多视角相机图像 + 自车状态, 编码为 BEV 特征)
  - **output_representation**: trajectory (从 4096 个离散动作原型中选择, 每个原型代表完整轨迹路点)
  - **action_space**: 离散轨迹原型 (K=4096, k-means 聚类)
  - **safety_mechanism**: learned constraint (伪专家正则化作为隐式安全约束, 防止策略偏离专家行为分布; 事件惩罚 C=-10 对碰撞/出界进行显式惩罚)
  - **interpretability**: none (无显式可解释性机制)
  - **simulator_or_real_world**: NeuroNCAP (神经渲染闭环模拟, 基于 nuScenes 数据)
  - **closed_loop_eval**: yes
  - **driving_score**: SRC 37.0, JSR 34.3 (统一指标, Table 1)
  - **route_completion**: 52.8% (VADv2*, Table 1)
  - **collision_rate**: 51.1% 一般驾驶, 29.9% 安全关键场景 (VADv2*, Table 1)
- **world_model_specific**:   - **model_type**: 不适用 — 本文不包含世界模型组件
  - **generation_modality**: 不适用
  - **conditioning**: 不适用
  - **rollout_horizon**: 不适用
  - **controllability**: 不适用
  - **downstream_use**: 不适用
  - **fidelity_metrics**: 不适用
  - **architecture**: 不适用
  - **temporal_consistency**: 不适用
- **il_method**:   - **il_paradigm**: BC (VADv2 IL 预训练作为初始化; 伪专家 BC 作为 offline RL 正则化项)
  - **expert_data_source**: human (nuScenes 原始专家驾驶日志用于构建伪专家) + privileged planner (VADv2 IL 策略加噪声生成行为策略数据)
  - **distribution_shift_handling**: offline RL 伪专家正则化 (α 权重控制 BC 正则化强度, 防止 OOD 动作过估计)
  - **policy_architecture**: hybrid (VADv2 backbone: 多视角编码器 + BEV 可变形交叉注意力解码器 + 离散动作分类头)
  - **temporal_modeling**: 未明确说明 [uncertain]

### 参考来源

- https://arxiv.org/abs/2512.18662
- https://arxiv.org/html/2512.18662
- https://github.com/ToyotaInfoTech/PEBC


---

## 23. Learning the Pareto Space of Multi-Objective Autonomous Driving: A Modular, Data-Driven Approach {#pareto-space}

### 论文基本信息

- **title**: Learning the Pareto Space of Multi-Objective Autonomous Driving: A Modular, Data-Driven Approach
- **authors**: Mohammad Elayan, Wissam Kontar
- **year**: 2026
- **venue**: arXiv (投稿至 IEEE Intelligent Vehicles Symposium 2026)
- **venue_tier**: tier_4
- **arxiv_id**: 2601.18913
- **doi**: 10.48550/arXiv.2601.18913
- **url**: https://arxiv.org/abs/2601.18913
- **code_repo**: https://github.com/wissamkontar/Learning-the-Pareto-Space-of-Multi-Objective-Autonomous-Driving
- **project_page**: https://wissamkontar.github.io/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市与高速场景下自动驾驶多目标行为评估（safety/efficiency/interaction 的 Pareto 分析）
- **key_contribution**: 提出模块化、数据驱动框架，从自然主义轨迹数据中构建统一目标空间（安全性、效率、交互性），通过 Pareto 优势分析识别非支配状态，并用高斯过程回归（GPR）学习连续 Pareto 前沿面，为后续奖励设计和端到端驾驶模型提供参考基准。
- **research_question**: 如何从真实自动驾驶轨迹数据中系统地量化安全性、效率和交互性之间的多目标权衡关系，并学习其 Pareto 最优前沿？

### 方法概述

- **learning_paradigm**: supervised（高斯过程回归拟合 Pareto 前沿面；非 RL/IL 训练策略，而是后验行为分析框架）
- **modality**: 运动学数据（车辆位置、速度、加速度等，无感知传感器输入）
- **method_summary**: 该方法分三个模块：(1) 目标量化模块——基于广义替代安全度量（GSSM）计算安全性得分，基于车头时距和弦稳定性增益计算效率得分，基于急动度(jerk)和减速事件计算交互性得分；(2) Pareto 分析模块——将每个 AV 时间步表示为三维目标空间中的点，通过 Pareto 优势关系识别非支配状态集合；(3) 前沿学习模块——对 Pareto 最优点用 RBF 核的高斯过程回归拟合连续光滑的 Pareto 前沿面，抑制噪声和分割伪影。该框架仅需运动学和位置数据，不依赖传感器信息。

### 评估与结果

- **dataset**: TGSIM（Third Generation Simulation）数据集，包含两个子集：(1) Foggy Bottom（华盛顿特区城市交叉口，混合交通，SAE L3 级 AV 执行连续四个左转）；(2) I-395（华盛顿特区 0.5km 高速路段，含主要匝道合流区域，21 辆 SAE L2 级 AV 在单车道运行）。数据由美国交通部 ITS 联合项目办于 2025 年 1 月发布。
- **metrics**: 核心评估指标：(1) Pareto 最优比例：仅 0.23%（43/18680 个时间步）为 Pareto 最优（全数据集统计）；(2) 平均复合得分对比——Pareto 最优 vs 非最优：安全性 0.920 vs 0.760，效率 0.944 vs 0.798，交互性 0.756 vs 0.502（Table I）；(3) 前沿距离中位数（headroom）：交互性 0.45、安全性 0.19、效率 0.15；(4) GPR 平滑性验证：最大过冲 0.0124、均值 0.0061，3.4% 网格点超过 1.0；(5) 子指标模型性能：GSSM 神经网络 MAE = 6.4m、弦稳定性 GAM Pseudo-R² = 0.44
- **baselines**: 与凸包（convex hull）方法对比，展示 GPR 在连续性和可微性方面的优势；批判传统替代安全指标（TTC、PET）不适用于 AV 场景

### 可复现性

- **code_available**: yes
- **limitations**: 作者明确指出：(1) 观测到的 AV 数量和场景范围有限；(2) Foggy Bottom 数据仅包含左转操纵；(3) I-395 的 AV 基本在单车道运行；(4) 上下文多样性不足限制了泛化能力；(5) 当前框架为后验分析，尚未集成到闭环控制或仿真中

### RL 方法特化

- **rl_paradigm**: 非 RL 方法（数据驱动的后验多目标分析框架，未训练策略；但论文明确提出将 Pareto 前沿作为 RL 奖励结构的未来方向）
- **policy_type**: 无策略输出（分析框架而非控制方法）
- **reward_design**: multi-objective（提出统一目标空间作为潜在奖励结构：安全性+效率+交互性三目标，通过 Pareto 前沿定义最优权衡）
- **reward_components**: 三个复合分量：(1) 安全性（Safety）——基于 GSSM 的碰撞风险概率，使用极值理论建模尾部风险；(2) 效率（Efficiency）——车头时距和弦稳定性增益的综合；(3) 交互性（Interaction）——急动度和减速事件频率的综合
- **reward_conflict_handling**: Pareto 优势分析（非加权聚合）：通过识别三维目标空间中的非支配解集定义最优权衡面，避免了传统加权求和对权重敏感的问题；GPR 学习连续 Pareto 前沿面作为参考基准

### 驾驶特化

- **action_space**: 无（该框架为行为分析工具，不输出控制动作）
- **observation_space**: 运动学数据：车辆 x-y 坐标、速度分量(vx,vy)、加速度分量(ax,ay)、车道标识、道路几何
- **expert_data_source**: 无专家数据（分析对象为真实 AV 的自然主义驾驶轨迹，非用于模仿学习）
- **simulator_or_real_world**: real-world（分析来自真实道路的 TGSIM 数据集）

### 驾驶评测指标

- **closed_loop_eval**: no
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: 非规划方法（后验行为评估框架）
- **input_representation**: vectorized scene（车辆运动学状态向量 + 相对距离/角度/速度）
- **output_representation**: 三维目标向量 (Safety, Efficiency, Interaction) + Pareto 最优分类 + 相对前沿面的距离（headroom）
- **action_space**: 无（该框架为行为分析工具，不输出控制动作）
- **safety_mechanism**: Pareto 前沿面提供安全性基准参考（可作为 rule-based fallback 的判据，但论文本身未实现闭环安全机制）
- **interpretability**: intermediate representation（三维目标空间可视化、Pareto 前沿面 3D 可视化、各子指标分布图，均可解释 AV 行为的多目标权衡）
- **simulator_or_real_world**: real-world（分析来自真实道路的 TGSIM 数据集）
- **closed_loop_eval**: no

### 世界模型特化

- **model_type**: 非世界模型（数据分析框架）
- **generation_modality**: 无生成（分析方法）
- **conditioning**: 无
- **downstream_use**: evaluation（当前用于评估 AV 行为的多目标表现）；作者提出未来用作 RL training 的奖励结构
- **architecture**: 高斯过程回归（RBF 核）用于学习 Pareto 前沿面；神经网络用于 GSSM 间距分布建模；广义加性模型（GAM）用于反应延迟估计
- **temporal_consistency**: 未提及

### IL 方法特化

- **il_paradigm**: 非 IL 方法
- **expert_data_source**: 无专家数据（分析对象为真实 AV 的自然主义驾驶轨迹，非用于模仿学习）
- **policy_architecture**: 无策略网络（分析框架）
- **temporal_modeling**: 逐时间步独立计算目标分数（Δt = 0.1s），无显式时序建模

### Reward 设计深度

- **reward_type**: rule-based（基于物理量和运动学指标的确定性计算，非学习型奖励）
- **reward_granularity**: dense（逐时间步 per-timestep 计算三维复合分数）
- **reward_aggregation**: decomposed（三目标独立计算，通过 Pareto 优势关系而非加权求和进行聚合分析）
- **reward_source**: physics-model（安全性来自 GSSM 碰撞风险模型 + 极值理论；效率来自车头时距和弦稳定性物理量；交互性来自急动度和减速物理量）
- **reward_space**: observation-space（所有指标基于可观测的运动学量计算）
- **reward_automation_level**: semi-auto（指标定义为手工设计，但数值计算和 Pareto 前沿学习完全自动化）
- **reward_robustness**: 该框架本身不涉及奖励鲁棒性问题；作者指出场景多样性不足可能限制 Pareto 前沿的泛化性

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 参考来源

- https://arxiv.org/abs/2601.18913
- https://arxiv.org/html/2601.18913
- https://github.com/wissamkontar/Learning-the-Pareto-Space-of-Multi-Objective-Autonomous-Driving
- https://wissamkontar.github.io/


---

## 24. Trustworthy Human-AI Collaboration: Reinforcement Learning with Human Feedback and Physics Knowledge for Safe Autonomous Driving {#pe-rlhf}

### 论文基本信息

- **title**: Trustworthy Human-AI Collaboration: Reinforcement Learning with Human Feedback and Physics Knowledge for Safe Autonomous Driving
- **authors**: Zilin Huang, Zihao Sheng, Sikai Chen
- **year**: 2025
- **venue**: Transportation Research Part C: Emerging Technologies
- **venue_tier**: tier_2
- **arxiv_id**: 2409.00858
- **doi**: 10.1016/S0968-090X(25)00266-9
- **url**: https://arxiv.org/abs/2409.00858
- **code_repo**: https://github.com/zilin-huang/PE-RLHF
- **project_page**: https://www.huang-zilin.com/PE-RLHF-website/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市/高速公路自动驾驶（含车道保持、换道、避障等多场景）
- **key_contribution**: 提出 PE-RLHF 框架，首次将物理模型（IDM+MOBIL 交通流模型）与人类反馈协同融入 RL 训练循环，采用 reward-free 的代理价值函数捕获人类偏好，并通过动态动作选择机制在人类反馈质量退化时提供可信的安全性能下界。
- **research_question**: 如何在人类反馈质量不完美甚至退化的条件下，仍能学到安全、高效、可泛化的自动驾驶策略？

### 方法概述

- **learning_paradigm**: RL + human-in-the-loop（hybrid）
- **modality**: multi-modal（结构化状态向量：自车信息 + 周围车辆信息 + 道路环境信息）
- **method_summary**: PE-RLHF 框架包含三个核心组件：(1) 物理增强人机协作范式（PE-HAI），在人类介入时通过集成 Q 网络动态选择人类动作或物理模型（IDM+MOBIL）动作中 Q 值更高者；(2) Reward-free 价值网络学习，使用代理 Q 函数从混合行为策略中捕获人类偏好而非手动设计奖励函数；(3) 最小干预机制，显式优化以降低人类认知负担。理论上证明了混合行为策略回报的界以及人机共控下状态分布偏移的约束。

### 评估与结果

- **dataset**: MetaDrive 仿真环境（50 个不同训练地图），专家演示数据集约 49,000 个 transition（100% 成功率，episodic return 388.16，safety violation rate 0.03）
- **metrics**: 主要指标：episodic return（回合回报）、episodic safety cost（回合安全代价）、success rate（成功率）、safety violation rate（安全违规率）。PE-RLHF 在所有指标上达到 SOTA 表现，训练数据需求减少 74%，训练时间仅需 1 小时（对比传统 RL 的 30+ 小时）。episodic safety cost 为 0.47（来源：项目主页）。
- **baselines**: RL 方法：SAC、PPO；Safe RL 方法：PPO-Lag、SAC-Lag；离线 RL/IL 方法：BC、CQL；示范学习方法：GAIL、IWR、HG-DAgger；在线 RLHF 方法：HACO

### 可复现性

- **code_available**: yes
- **limitations**: 物理模型（IDM+MOBIL）能处理大部分常规驾驶场景但对长尾事件的覆盖有限；安全性保证受限于物理模型本身的精度范围；当前框架专注于驾驶策略学习，尚未扩展到更广泛的安全关键领域。

### RL 方法特化

- **rl_paradigm**: online RL（human-in-the-loop）
- **policy_type**: actor-critic（集成 Q 网络 + 策略网络）
- **reward_design**: reward-free（代理价值函数）+ 物理模型约束
- **reward_components**: 无显式 reward 分量——采用 reward-free 方法，通过代理 Q 函数直接从混合行为策略（人类介入 + 物理模型 + 智能体探索）中学习价值估计，隐式涵盖安全性、效率、人类偏好对齐等目标。
- **reward_conflict_handling**: 通过动态动作选择机制（集成 Q 网络投票）实现人类反馈与物理模型之间的冲突消解：当人类动作的集成 Q 值均值超过物理动作的集成 Q 值均值达到阈值 ε_select 时才采纳人类动作，否则回退到物理模型动作，确保安全性下界。
- **curriculum_design**: 三阶段评估策略：(1) Warmup 阶段（专家演示或人类演示热启动）；(2) 联合训练阶段（人类介入协同训练）；(3) 部署评估阶段。支持专家策略热启动和人类演示热启动两种方式。
- **exploration_strategy**: 熵正则化探索（entropy regularization），在维持探索多样性的同时保持安全约束。

### 驾驶特化

- **action_space**: 连续（油门/转向控制命令）
- **observation_space**: 结构化向量（vectorized）：包含自车状态、周围车辆信息、道路环境信息
- **expert_data_source**: human driving + rule-based planner（物理模型 IDM+MOBIL 作为规则规划器）
- **simulator_or_real_world**: MetaDrive

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 未直接报告 driving score；报告 episodic return（专家基准 388.16）和 episodic safety cost（PE-RLHF 为 0.47）
- **route_completion**: 未直接报告
- **collision_rate**: 通过 safety violation rate 衡量（专家基准 0.03），PE-RLHF 显著低于传统 RL 和 Safe RL baselines
- **intervention_rate**: 框架显式优化最小化人类干预率，具体数值在敏感性分析中随干预频率参数变化
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end（直接从观测到控制）
- **input_representation**: vectorized scene（结构化状态向量）
- **output_representation**: control commands（油门、转向等连续控制指令）
- **action_space**: 连续（油门/转向控制命令）
- **safety_mechanism**: rule-based fallback（物理模型 IDM+MOBIL 作为安全兜底）+ learned constraint（集成 Q 网络动态选择机制提供安全下界）
- **interpretability**: 集成 Q 网络的动作选择过程提供一定可解释性（可观察何时人类动作被物理模型动作替代），但无显式注意力图或语言解释
- **simulator_or_real_world**: MetaDrive
- **closed_loop_eval**: yes
- **driving_score**: 未直接报告 driving score；报告 episodic return（专家基准 388.16）和 episodic safety cost（PE-RLHF 为 0.47）
- **route_completion**: 未直接报告
- **collision_rate**: 通过 safety violation rate 衡量（专家基准 0.03），PE-RLHF 显著低于传统 RL 和 Safe RL baselines

### 世界模型特化

- **model_type**: 不适用（非世界模型论文）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **downstream_use**: 不适用
- **architecture**: 不适用（RL actor-critic 架构，非生成模型）

### IL 方法特化

- **il_paradigm**: 不适用（非纯 IL 方法，但 warmup 阶段使用 BC 热启动）
- **expert_data_source**: human driving + rule-based planner（物理模型 IDM+MOBIL 作为规则规划器）
- **distribution_shift_handling**: 不适用（在线 RL 方法无 IL 分布偏移问题）
- **policy_architecture**: MLP（集成 Q 网络 + 策略网络，具体架构细节参见代码实现）
- **temporal_modeling**: 未明确提及时序建模方式

### Reward 设计深度

- **reward_type**: learned（reward-free proxy value function）
- **reward_granularity**: dense（代理 Q 函数在每步提供价值估计）
- **reward_aggregation**: single（统一的代理价值函数，无需显式分量聚合）
- **reward_source**: human-preference + physics-model（人类介入反馈 + IDM/MOBIL 物理模型共同塑造价值函数）
- **reward_space**: observation-space（基于状态-动作对的 Q 值估计）
- **reward_automation_level**: semi-auto（需要人类在线介入提供反馈信号，但无需手动设计奖励函数）
- **reward_robustness**: reward-hacking-mitigation（集成 Q 网络减少价值估计偏差/方差）+ domain-shift（在 50 个不同地图上训练测试泛化性）+ 对人类反馈质量退化的鲁棒性（测试了 60%、80%、100% 三种人类导师熟练度水平）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **expert_data_source_il**: human + privileged planner（warmup 阶段）

### 参考来源

- https://arxiv.org/abs/2409.00858
- https://arxiv.org/html/2409.00858v2
- https://github.com/zilin-huang/PE-RLHF
- https://www.huang-zilin.com/PE-RLHF-website/
- https://www.sciencedirect.com/science/article/abs/pii/S0968090X25002669


---

## 25. RAD: Training an End-to-End Driving Policy via Large-Scale 3DGS-based Reinforcement Learning {#rad}

### 论文基本信息

- **title**: RAD: Training an End-to-End Driving Policy via Large-Scale 3DGS-based Reinforcement Learning
- **authors**: Hao Gao, Shaoyu Chen, Bo Jiang, Bencheng Liao, Yiang Shi, Xiaoyang Guo, Yuechuan Pu, Haoran Yin, Xiangyu Li, Xinbang Zhang, Ying Zhang, Wenyu Liu, Qian Zhang, Xinggang Wang
- **year**: 2025
- **venue**: NeurIPS 2025
- **venue_tier**: tier_1
- **arxiv_id**: 2502.13144
- **doi**: 10.48550/arXiv.2502.13144
- **url**: https://arxiv.org/abs/2502.13144
- **code_repo**: https://github.com/hustvl/RAD
- **project_page**: https://hgao-cv.github.io/RAD/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（urban driving）——端到端闭环策略学习
- **key_contribution**: 提出基于 3D Gaussian Splatting (3DGS) 的闭环 RL 训练框架，构建真实世界的光真实数字孪生环境，设计针对安全关键事件的专用 reward，并将 IL 作为正则化融入 RL 训练。在闭环评测中碰撞率比 IL 方法低约 3 倍。
- **research_question**: 如何利用真实世界重建的光真实仿真环境进行大规模强化学习，使端到端驾驶策略学会因果碰撞避免，克服模仿学习的因果混淆和开环-闭环差距？

### 方法概述

- **learning_paradigm**: hybrid（IL 预训练 + RL 后训练，IL 作为 RL 正则化）
- **modality**: camera（多视角相机）
- **method_summary**: RAD 分三阶段训练：(1) 感知预训练，使用地图和交通参与者的真值监督初始化实例级 token；(2) 规划预训练，通过大规模真实驾驶示范的模仿学习初始化动作分布；(3) 强化后训练，在 3DGS 重建的光真实闭环环境中，使用 PPO 算法结合专用安全奖励进行策略优化，同时将 IL 作为正则化项（RL:IL = 4:1 交替训练）防止策略偏离人类驾驶行为。动作空间被解耦为横向和纵向离散位移，通过运动学自行车模型转换为转向角和速度。

### 评估与结果

- **dataset**: Horizon Robotics 内部真实世界驾驶数据集：4305 个场景用于 3DGS 重建（含密集交通和风险场景），其中 3968 个用于 RL 训练，337 个用于闭环评测；2000 小时专家驾驶示范用于 IL 预训练
- **metrics**: 碰撞率 CR=0.089（动态碰撞 DCR=0.080，静态碰撞 SCR=0.009），偏离率 DR=0.063（位置偏离 PDR=0.042，航向偏离 HDR=0.021），平均偏离距离 ADD=0.257m，纵向 Jerk=4.495，横向 Jerk=0.082（Table 4）
- **baselines**: TransFuser（CR=0.320）、VAD（CR=0.335）、GenAD（CR=0.341）、VADv2（CR=0.270）（Table 4）

### 可复现性

- **code_available**: yes
- **limitations**: 3DGS 渲染效果仍有提升空间，尤其在非刚体行人渲染、未观测视角合成和低光照场景方面存在不足。未来工作将聚焦解决这些问题并将 RL 扩展到更大规模。

### RL 方法特化

- **rl_paradigm**: online RL（PPO，在 3DGS 闭环环境中在线交互）
- **policy_type**: PPO（Proximal Policy Optimization），横向和纵向维度独立 clipping
- **reward_design**: 手工设计 + 多目标分解：将 reward 分解为四个分量（动态碰撞 r_dc、静态碰撞 r_sc、位置偏离 r_pd、航向偏离 r_hd），进一步将其分组为横向维度（r_sc + r_pd + r_hd）和纵向维度（r_dc），各维度独立计算优势函数和 PPO clipping
- **reward_components**: 四个分量：(1) 动态碰撞奖励 r_dc — 自车包围盒与动态障碍物重叠时触发；(2) 静态碰撞奖励 r_sc — 自车与 Gaussian 表示的静态障碍物重叠时触发；(3) 位置偏离惩罚 r_pd — 与专家轨迹欧氏距离超过 d_max=2.0m 时触发；(4) 航向偏离惩罚 r_hd — 角度差超过 ψ_max=40° 时触发（Equation 4-5）
- **reward_conflict_handling**: 维度解耦（decomposed）：将奖励分量分组为横向维度和纵向维度，各维度独立训练 PPO 的 clipping 目标（横向 ε_x=0.1，纵向 ε_y=0.2），使用独立的价值函数 V_x(s) 和 V_y(s) 估计各维度优势（Equation 7）
- **curriculum_design**: 未明确提及课程学习；场景选取为从真实驾驶中筛选的高风险密集交通片段
- **exploration_strategy**: PPO 策略的 softmax 输出天然提供随机性探索；横向 61 个离散选项、纵向 61 个离散选项

### 驾驶特化

- **action_space**: 离散解耦：横向位移 61 个选项（-0.75m 到 +0.75m，等间距），纵向位移 61 个选项（0 到 15m，等间距），时间步长 0.5 秒，通过运动学自行车模型转换为转向角 δ_t 和速度 v_t
- **observation_space**: BEV 特征图（由 BEVFormer 从多视角相机编码）+ 矢量化地图元素（MapTRv2 token）+ 交通参与者运动预测 token + 导航嵌入 E_navi + 自车状态嵌入 E_state
- **expert_data_source**: human driving（2000 小时真实世界驾驶示范 + 4305 个场景的风险密集交通片段）
- **simulator_or_real_world**: 混合（3DGS 重建的真实世界数字孪生用于训练，337 个未见 3DGS 环境用于闭环评测）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 未单独报告统一 driving score
- **route_completion**: 未报告
- **collision_rate**: CR=0.089（vs IL-only 0.229、VADv2 0.270），动态碰撞率 DCR=0.080，静态碰撞率 SCR=0.009（Table 4）
- **intervention_rate**: 未报告
- **long_horizon_planning**: 未提及（每步 0.5 秒短视野，场景为 8 秒固定长度片段）

### 规划特化

- **planning_paradigm**: end-to-end
- **input_representation**: BEV 特征（多视角相机经 BEVFormer 编码）+ 矢量化地图 + 交通参与者 token + 导航 / 自车状态嵌入
- **output_representation**: 离散位移（横向 + 纵向），通过自行车模型转换为 control commands（转向角 + 速度）
- **action_space**: 离散解耦：横向位移 61 个选项（-0.75m 到 +0.75m，等间距），纵向位移 61 个选项（0 到 15m，等间距），时间步长 0.5 秒，通过运动学自行车模型转换为转向角 δ_t 和速度 v_t
- **safety_mechanism**: learned constraint（IL 正则化 + 安全导向 reward 设计 + 辅助碰撞预测损失）
- **interpretability**: intermediate representation（BEV 地图 + 交通参与者检测 + 运动预测可视化）
- **simulator_or_real_world**: 混合（3DGS 重建的真实世界数字孪生用于训练，337 个未见 3DGS 环境用于闭环评测）
- **closed_loop_eval**: yes
- **driving_score**: 未单独报告统一 driving score
- **route_completion**: 未报告
- **collision_rate**: CR=0.089（vs IL-only 0.229、VADv2 0.270），动态碰撞率 DCR=0.080，静态碰撞率 SCR=0.009（Table 4）

### 世界模型特化

- **model_type**: neural simulator（3D Gaussian Splatting 重建的光真实数字孪生）
- **generation_modality**: 视觉渲染（3DGS 多视角图像渲染）
- **conditioning**: action-conditioned（基于自车动作渲染新视角）
- **rollout_horizon**: 8 秒固定长度片段
- **controllability**: trajectory（自车轨迹控制渲染视角）
- **downstream_use**: RL training（作为闭环 RL 训练的交互环境）
- **fidelity_metrics**: 未报告具体 FID/FVD 等指标，但强调光真实性（photorealistic），使用 mesh 建模道路表面、天空建模、姿态优化和深度/法线一致性增强
- **architecture**: 3DGS（3D Gaussian Splatting，非传统生成模型架构）
- **temporal_consistency**: yes（场景中的动态物体通过独立前景 3DGS 建模并进行轨迹驱动）

### IL 方法特化

- **il_paradigm**: BC（行为克隆，作为 RL 训练的正则化项和预训练）
- **expert_data_source**: human driving（2000 小时真实世界驾驶示范 + 4305 个场景的风险密集交通片段）
- **distribution_shift_handling**: RL 闭环训练天然解决分布偏移问题（在 3DGS 环境中在线探索）
- **policy_architecture**: Transformer（级联 Transformer decoder 融合规划嵌入与场景表示，输出横向/纵向 softmax 分布）
- **temporal_modeling**: history stacking（多帧 BEV 特征和交通参与者历史轨迹）

### Reward 设计深度

- **reward_type**: rule-based
- **reward_granularity**: dense（每个 0.5 秒时间步均有奖励信号）
- **reward_aggregation**: decomposed（横向维度 r^x = r_sc + r_pd + r_hd，纵向维度 r^y = r_dc，各维度独立 PPO 优化，Equation 5-7）
- **reward_source**: hand-crafted（基于碰撞检测、轨迹偏离和航向偏离的规则设计）
- **reward_space**: observation-space（基于自车包围盒与障碍物重叠、与专家轨迹距离等可观测量计算）
- **reward_automation_level**: fully-manual
- **reward_robustness**: sim-to-real（在 3DGS 重建的真实世界数字孪生中训练，缩小仿真-真实差距）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: RAD: Training an End-to-End Driving Policy via Large-Scale 3DGS-based Reinforcement Learning
  - **authors**: Hao Gao, Shaoyu Chen, Bo Jiang, Bencheng Liao, Yiang Shi, Xiaoyang Guo, Yuechuan Pu, Haoran Yin, Xiangyu Li, Xinbang Zhang, Ying Zhang, Wenyu Liu, Qian Zhang, Xinggang Wang
  - **year**: 2025
  - **venue**: NeurIPS 2025
  - **venue_tier**: tier_1
  - **arxiv_id**: 2502.13144
  - **doi**: 10.48550/arXiv.2502.13144
  - **url**: https://arxiv.org/abs/2502.13144
  - **code_repo**: https://github.com/hustvl/RAD
  - **project_page**: https://hgao-cv.github.io/RAD/
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 城市自动驾驶（urban driving）——端到端闭环策略学习
  - **key_contribution**: 提出基于 3D Gaussian Splatting (3DGS) 的闭环 RL 训练框架，构建真实世界的光真实数字孪生环境，设计针对安全关键事件的专用 reward，并将 IL 作为正则化融入 RL 训练。在闭环评测中碰撞率比 IL 方法低约 3 倍。
  - **research_question**: 如何利用真实世界重建的光真实仿真环境进行大规模强化学习，使端到端驾驶策略学会因果碰撞避免，克服模仿学习的因果混淆和开环-闭环差距？
- **method_overview**:   - **learning_paradigm**: hybrid（IL 预训练 + RL 后训练，IL 作为 RL 正则化）
  - **modality**: camera（多视角相机）
  - **method_summary**: RAD 分三阶段训练：(1) 感知预训练，使用地图和交通参与者的真值监督初始化实例级 token；(2) 规划预训练，通过大规模真实驾驶示范的模仿学习初始化动作分布；(3) 强化后训练，在 3DGS 重建的光真实闭环环境中，使用 PPO 算法结合专用安全奖励进行策略优化，同时将 IL 作为正则化项（RL:IL = 4:1 交替训练）防止策略偏离人类驾驶行为。动作空间被解耦为横向和纵向离散位移，通过运动学自行车模型转换为转向角和速度。
- **evaluation**:   - **dataset**: Horizon Robotics 内部真实世界驾驶数据集：4305 个场景用于 3DGS 重建（含密集交通和风险场景），其中 3968 个用于 RL 训练，337 个用于闭环评测；2000 小时专家驾驶示范用于 IL 预训练
  - **metrics**: 碰撞率 CR=0.089（动态碰撞 DCR=0.080，静态碰撞 SCR=0.009），偏离率 DR=0.063（位置偏离 PDR=0.042，航向偏离 HDR=0.021），平均偏离距离 ADD=0.257m，纵向 Jerk=4.495，横向 Jerk=0.082（Table 4）
  - **baselines**: TransFuser（CR=0.320）、VAD（CR=0.335）、GenAD（CR=0.341）、VADv2（CR=0.270）（Table 4）
- **rl_method**:   - **rl_paradigm**: online RL（PPO，在 3DGS 闭环环境中在线交互）
  - **policy_type**: PPO（Proximal Policy Optimization），横向和纵向维度独立 clipping
  - **reward_design**: 手工设计 + 多目标分解：将 reward 分解为四个分量（动态碰撞 r_dc、静态碰撞 r_sc、位置偏离 r_pd、航向偏离 r_hd），进一步将其分组为横向维度（r_sc + r_pd + r_hd）和纵向维度（r_dc），各维度独立计算优势函数和 PPO clipping
  - **reward_components**: 四个分量：(1) 动态碰撞奖励 r_dc — 自车包围盒与动态障碍物重叠时触发；(2) 静态碰撞奖励 r_sc — 自车与 Gaussian 表示的静态障碍物重叠时触发；(3) 位置偏离惩罚 r_pd — 与专家轨迹欧氏距离超过 d_max=2.0m 时触发；(4) 航向偏离惩罚 r_hd — 角度差超过 ψ_max=40° 时触发（Equation 4-5）
  - **reward_conflict_handling**: 维度解耦（decomposed）：将奖励分量分组为横向维度和纵向维度，各维度独立训练 PPO 的 clipping 目标（横向 ε_x=0.1，纵向 ε_y=0.2），使用独立的价值函数 V_x(s) 和 V_y(s) 估计各维度优势（Equation 7）
  - **curriculum_design**: 未明确提及课程学习；场景选取为从真实驾驶中筛选的高风险密集交通片段
  - **exploration_strategy**: PPO 策略的 softmax 输出天然提供随机性探索；横向 61 个离散选项、纵向 61 个离散选项
- **driving_specific**:   - **action_space**: 离散解耦：横向位移 61 个选项（-0.75m 到 +0.75m，等间距），纵向位移 61 个选项（0 到 15m，等间距），时间步长 0.5 秒，通过运动学自行车模型转换为转向角 δ_t 和速度 v_t
  - **observation_space**: BEV 特征图（由 BEVFormer 从多视角相机编码）+ 矢量化地图元素（MapTRv2 token）+ 交通参与者运动预测 token + 导航嵌入 E_navi + 自车状态嵌入 E_state
  - **expert_data_source**: human driving（2000 小时真实世界驾驶示范 + 4305 个场景的风险密集交通片段）
  - **simulator_or_real_world**: 混合（3DGS 重建的真实世界数字孪生用于训练，337 个未见 3DGS 环境用于闭环评测）
- **driving_metrics**:   - **closed_loop_eval**: yes
  - **driving_score**: 未单独报告统一 driving score
  - **route_completion**: 未报告
  - **collision_rate**: CR=0.089（vs IL-only 0.229、VADv2 0.270），动态碰撞率 DCR=0.080，静态碰撞率 SCR=0.009（Table 4）
  - **intervention_rate**: 未报告
  - **long_horizon_planning**: 未提及（每步 0.5 秒短视野，场景为 8 秒固定长度片段）
- **planning_specific**:   - **planning_paradigm**: end-to-end
  - **input_representation**: BEV 特征（多视角相机经 BEVFormer 编码）+ 矢量化地图 + 交通参与者 token + 导航 / 自车状态嵌入
  - **output_representation**: 离散位移（横向 + 纵向），通过自行车模型转换为 control commands（转向角 + 速度）
  - **action_space**: hybrid（离散位移选择 → 运动学模型 → 连续控制指令）
  - **safety_mechanism**: learned constraint（IL 正则化 + 安全导向 reward 设计 + 辅助碰撞预测损失）
  - **interpretability**: intermediate representation（BEV 地图 + 交通参与者检测 + 运动预测可视化）
  - **simulator_or_real_world**: 混合（3DGS 数字孪生环境）
  - **closed_loop_eval**: yes
  - **driving_score**: 未单独报告
  - **route_completion**: 未报告
  - **collision_rate**: CR=0.089（Table 4）
- **world_model_specific**:   - **model_type**: neural simulator（3D Gaussian Splatting 重建的光真实数字孪生）
  - **generation_modality**: 视觉渲染（3DGS 多视角图像渲染）
  - **conditioning**: action-conditioned（基于自车动作渲染新视角）
  - **rollout_horizon**: 8 秒固定长度片段
  - **controllability**: trajectory（自车轨迹控制渲染视角）
  - **downstream_use**: RL training（作为闭环 RL 训练的交互环境）
  - **fidelity_metrics**: 未报告具体 FID/FVD 等指标，但强调光真实性（photorealistic），使用 mesh 建模道路表面、天空建模、姿态优化和深度/法线一致性增强
  - **architecture**: 3DGS（3D Gaussian Splatting，非传统生成模型架构）
  - **temporal_consistency**: yes（场景中的动态物体通过独立前景 3DGS 建模并进行轨迹驱动）
- **il_method**:   - **il_paradigm**: BC（行为克隆，作为 RL 训练的正则化项和预训练）
  - **expert_data_source**: human（2000 小时真实世界专家驾驶示范）
  - **distribution_shift_handling**: RL 闭环训练天然解决分布偏移问题（在 3DGS 环境中在线探索）
  - **policy_architecture**: Transformer（级联 Transformer decoder 融合规划嵌入与场景表示，输出横向/纵向 softmax 分布）
  - **temporal_modeling**: history stacking（多帧 BEV 特征和交通参与者历史轨迹）

### 参考来源

- https://arxiv.org/abs/2502.13144
- https://arxiv.org/html/2502.13144v2
- https://hgao-cv.github.io/RAD/
- https://github.com/hustvl/RAD
- https://openreview.net/forum?id=9V3crVSPH7


---

## 26. READ: End-to-End Autonomous Driving Made Safer with Efficient Reinforcement Learning {#read}

### 论文基本信息

- **title**: READ: End-to-End Autonomous Driving Made Safer with Efficient Reinforcement Learning
- **authors**: 匿名（ICLR 2026 双盲评审提交，后撤稿）
- **year**: 2025
- **venue**: OpenReview 2025（ICLR 2026 withdrawn submission）
- **venue_tier**: tier_4
- **url**: https://openreview.net/forum?id=UOYkiemcUP

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（urban driving）——端到端驾驶策略的 RL 微调
- **key_contribution**: 提出基于 reward decomposition 的 GRPO 强化学习微调框架，将复合奖励信号分解为语义清晰的子分量，为每个分量计算独立的策略梯度损失并优化加权和。在 DiffusionDrive 基线上仅 2 epoch 训练即将 NAVSIM PDMScore 从 87.7 提升至 88.8，nuScenes 碰撞率降低超 60%。
- **research_question**: 如何高效地使用强化学习微调预训练的端到端驾驶模型，解决复合奖励信号导致的训练低效问题，同时避免灾难性遗忘？

### 方法概述

- **learning_paradigm**: hybrid（IL 预训练 + RL 微调）
- **modality**: camera（多视角相机，继承 DiffusionDrive 架构）
- **method_summary**: READ 是一个轻量级 RL 微调框架，应用于已训练好的 DiffusionDrive 端到端驾驶模型。核心创新是 reward decomposition 策略：不使用单一的复合奖励信号构建 GRPO 策略梯度目标，而是将奖励分解为多个语义清晰的子分量（如碰撞安全、可行驶区域合规、自车进展、舒适性等），为每个子分量计算独立的策略梯度损失，最终优化这些损失的加权和。总损失将分解的 GRPO 策略梯度损失与原始 DiffusionDrive 的模仿学习损失相结合，实现高效微调且避免灾难性遗忘。仅需 2 epoch 训练（学习率 4.5e-5）即可显著提升性能。

### 评估与结果

- **dataset**: NAVSIM（NavSim benchmark）用于 PDMScore 评测；nuScenes 用于开环 L2 误差和碰撞率评测
- **metrics**: NAVSIM PDMScore: 87.7→88.8（+1.1，Table 未确认具体编号）；Ego Progress EP: 81.8→83.4；nuScenes 碰撞率: 0.088%→0.031%（降低超 60%）；nuScenes L2 误差: 58.56→58.32（基本持平）
- **baselines**: DiffusionDrive（IL-only 基线，PDMScore 87.7）；消融对比：单一复合奖励 GRPO（几乎无提升）vs 分解奖励 GRPO（显著提升）

### 可复现性

- **code_available**: no

### RL 方法特化

- **rl_paradigm**: online RL（GRPO，基于 NAVSIM 的非反应式伪仿真环境）
- **policy_type**: GRPO（Group Relative Policy Optimization）微调 DiffusionDrive 的截断扩散策略
- **reward_design**: 手工设计 + reward decomposition：将 PDMScore 的复合奖励分解为多个语义清晰的子分量，为每个分量计算独立的 GRPO 策略梯度损失
- **reward_components**: 基于 PDMScore 指标分解的子分量，包括但不限于：(1) No-Collision (NC) — 无碰撞安全；(2) Drivable Area Compliance (DAC) — 可行驶区域合规；(3) Ego Progress (EP) — 自车进展；(4) Time-to-Collision (TTC) — 碰撞时间安全余量；(5) Comfort — 舒适性指标 [uncertain: 完整分量列表未在可获取内容中确认]
- **reward_conflict_handling**: decomposed（每个 reward 子分量独立计算策略梯度损失，通过加权和聚合，使策略能独立学习和平衡不同目标）
- **curriculum_design**: 未明确提及
- **exploration_strategy**: GRPO 固有的组内相对排序探索（从锚定高斯分布中采样多条轨迹，计算组内相对优势）

### 驾驶特化

- **action_space**: trajectory（继承 DiffusionDrive：从锚定高斯分布去噪生成多模态轨迹）
- **observation_space**: BEV + raw sensor（继承 DiffusionDrive：多视角相机输入经视觉骨干网络编码为 BEV 特征，级联扩散 decoder 与场景上下文交互）
- **expert_data_source**: human driving / rule-based planner（继承 DiffusionDrive 的训练数据）
- **simulator_or_real_world**: NAVSIM（非反应式伪仿真）/ nuScenes（开环评测）

### 驾驶评测指标

- **closed_loop_eval**: no（NAVSIM 为非反应式伪闭环评测，nuScenes 为开环评测）
- **driving_score**: PDMScore: 88.8（NAVSIM，DiffusionDrive 基线 87.7）
- **route_completion**: 未报告
- **collision_rate**: nuScenes 开环碰撞率: 0.031%（DiffusionDrive 基线 0.088%，降低超 60%）
- **intervention_rate**: 未报告
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end
- **input_representation**: BEV 特征（多视角相机经视觉骨干编码）+ 场景上下文
- **output_representation**: trajectory（多模态轨迹，由截断扩散模型生成）
- **action_space**: trajectory（继承 DiffusionDrive：从锚定高斯分布去噪生成多模态轨迹）
- **safety_mechanism**: learned constraint（reward decomposition 中安全相关分量 NC/DAC/TTC 提供显式安全优化目标）
- **interpretability**: none（未明确提及可解释性机制）
- **simulator_or_real_world**: NAVSIM（非反应式伪仿真）/ nuScenes（开环评测）
- **closed_loop_eval**: no（NAVSIM 为非反应式伪闭环评测，nuScenes 为开环评测）
- **driving_score**: PDMScore: 88.8（NAVSIM，DiffusionDrive 基线 87.7）
- **route_completion**: 未报告
- **collision_rate**: nuScenes 开环碰撞率: 0.031%（DiffusionDrive 基线 0.088%，降低超 60%）

### 世界模型特化

- **model_type**: 不适用（READ 不使用世界模型）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用
- **controllability**: 不适用
- **downstream_use**: 不适用
- **fidelity_metrics**: 不适用
- **architecture**: 不适用（READ 为 RL 微调框架，无世界模型组件）
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: diffusion policy（继承 DiffusionDrive 的截断扩散策略）
- **expert_data_source**: human driving / rule-based planner（继承 DiffusionDrive 的训练数据）
- **distribution_shift_handling**: RL 微调（GRPO）重新校准动作空间概率分布，从模仿偏向转向最优偏向
- **policy_architecture**: diffusion（截断扩散模型 + 级联 Transformer decoder，继承 DiffusionDrive）

### Reward 设计深度

- **reward_type**: rule-based（基于 PDMScore 指标体系的规则化 reward）
- **reward_granularity**: dense（每条轨迹均有多维度评分）
- **reward_aggregation**: decomposed（将复合 PDMScore 分解为独立子分量，各自计算 GRPO 策略梯度损失，加权求和优化）
- **reward_source**: hand-crafted（基于 NAVSIM PDMScore 评测指标体系）
- **reward_space**: observation-space（基于轨迹与场景的几何关系计算碰撞、可行驶区域、进展等）
- **reward_automation_level**: semi-auto（reward 分量来自 PDMScore 标准化指标，但权重需手动调整）
- **reward_robustness**: reward-hacking-mitigation（分解策略避免单一复合 reward 导致的奖励黑客行为，消融实验表明单一 reward 几乎无提升而分解 reward 显著有效）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: READ: End-to-End Autonomous Driving Made Safer with Efficient Reinforcement Learning
  - **authors**: 匿名（ICLR 2026 双盲评审提交，后撤稿）
  - **year**: 2025
  - **venue**: OpenReview 2025（ICLR 2026 withdrawn submission）
  - **venue_tier**: tier_4
  - **arxiv_id**: None
  - **doi**: None
  - **url**: https://openreview.net/forum?id=UOYkiemcUP
  - **code_repo**: None
  - **project_page**: None
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 城市自动驾驶（urban driving）——端到端驾驶策略的 RL 微调
  - **key_contribution**: 提出基于 reward decomposition 的 GRPO 强化学习微调框架，将复合奖励信号分解为语义清晰的子分量，为每个分量计算独立的策略梯度损失并优化加权和。在 DiffusionDrive 基线上仅 2 epoch 训练即将 NAVSIM PDMScore 从 87.7 提升至 88.8，nuScenes 碰撞率降低超 60%。
  - **research_question**: 如何高效地使用强化学习微调预训练的端到端驾驶模型，解决复合奖励信号导致的训练低效问题，同时避免灾难性遗忘？
- **method_overview**:   - **learning_paradigm**: hybrid（IL 预训练 + RL 微调）
  - **modality**: camera（多视角相机，继承 DiffusionDrive 架构）
  - **method_summary**: READ 是一个轻量级 RL 微调框架，应用于已训练好的 DiffusionDrive 端到端驾驶模型。核心创新是 reward decomposition 策略：不使用单一的复合奖励信号构建 GRPO 策略梯度目标，而是将奖励分解为多个语义清晰的子分量（如碰撞安全、可行驶区域合规、自车进展、舒适性等），为每个子分量计算独立的策略梯度损失，最终优化这些损失的加权和。总损失将分解的 GRPO 策略梯度损失与原始 DiffusionDrive 的模仿学习损失相结合，实现高效微调且避免灾难性遗忘。仅需 2 epoch 训练（学习率 4.5e-5）即可显著提升性能。
- **evaluation**:   - **dataset**: NAVSIM（NavSim benchmark）用于 PDMScore 评测；nuScenes 用于开环 L2 误差和碰撞率评测
  - **metrics**: NAVSIM PDMScore: 87.7→88.8（+1.1，Table 未确认具体编号）；Ego Progress EP: 81.8→83.4；nuScenes 碰撞率: 0.088%→0.031%（降低超 60%）；nuScenes L2 误差: 58.56→58.32（基本持平）
  - **baselines**: DiffusionDrive（IL-only 基线，PDMScore 87.7）；消融对比：单一复合奖励 GRPO（几乎无提升）vs 分解奖励 GRPO（显著提升）
- **rl_method**:   - **rl_paradigm**: online RL（GRPO，基于 NAVSIM 的非反应式伪仿真环境）
  - **policy_type**: GRPO（Group Relative Policy Optimization）微调 DiffusionDrive 的截断扩散策略
  - **reward_design**: 手工设计 + reward decomposition：将 PDMScore 的复合奖励分解为多个语义清晰的子分量，为每个分量计算独立的 GRPO 策略梯度损失
  - **reward_components**: 基于 PDMScore 指标分解的子分量，包括但不限于：(1) No-Collision (NC) — 无碰撞安全；(2) Drivable Area Compliance (DAC) — 可行驶区域合规；(3) Ego Progress (EP) — 自车进展；(4) Time-to-Collision (TTC) — 碰撞时间安全余量；(5) Comfort — 舒适性指标 [uncertain: 完整分量列表未在可获取内容中确认]
  - **reward_conflict_handling**: decomposed（每个 reward 子分量独立计算策略梯度损失，通过加权和聚合，使策略能独立学习和平衡不同目标）
  - **curriculum_design**: 未明确提及
  - **exploration_strategy**: GRPO 固有的组内相对排序探索（从锚定高斯分布中采样多条轨迹，计算组内相对优势）
- **driving_specific**:   - **action_space**: trajectory（继承 DiffusionDrive：从锚定高斯分布去噪生成多模态轨迹）
  - **observation_space**: BEV + raw sensor（继承 DiffusionDrive：多视角相机输入经视觉骨干网络编码为 BEV 特征，级联扩散 decoder 与场景上下文交互）
  - **expert_data_source**: human driving / rule-based planner（继承 DiffusionDrive 的训练数据）
  - **simulator_or_real_world**: NAVSIM（非反应式伪仿真）/ nuScenes（开环评测）
- **driving_metrics**:   - **closed_loop_eval**: no（NAVSIM 为非反应式伪闭环评测，nuScenes 为开环评测）
  - **driving_score**: PDMScore: 88.8（NAVSIM，DiffusionDrive 基线 87.7）
  - **route_completion**: 未报告
  - **collision_rate**: nuScenes 开环碰撞率: 0.031%（DiffusionDrive 基线 0.088%，降低超 60%）
  - **intervention_rate**: 未报告
  - **long_horizon_planning**: 未提及
- **planning_specific**:   - **planning_paradigm**: end-to-end
  - **input_representation**: BEV 特征（多视角相机经视觉骨干编码）+ 场景上下文
  - **output_representation**: trajectory（多模态轨迹，由截断扩散模型生成）
  - **action_space**: trajectory（多候选轨迹采样 + 选择）
  - **safety_mechanism**: learned constraint（reward decomposition 中安全相关分量 NC/DAC/TTC 提供显式安全优化目标）
  - **interpretability**: none（未明确提及可解释性机制）
  - **simulator_or_real_world**: NAVSIM / nuScenes
  - **closed_loop_eval**: no（非反应式伪闭环）
  - **driving_score**: PDMScore 88.8
  - **route_completion**: 未报告
  - **collision_rate**: 0.031%（nuScenes 开环）
- **world_model_specific**:   - **model_type**: 不适用（READ 不使用世界模型）
  - **generation_modality**: 不适用
  - **conditioning**: 不适用
  - **rollout_horizon**: 不适用
  - **controllability**: 不适用
  - **downstream_use**: 不适用
  - **fidelity_metrics**: 不适用
  - **architecture**: 不适用（READ 为 RL 微调框架，无世界模型组件）
  - **temporal_consistency**: 不适用
- **il_method**:   - **il_paradigm**: diffusion policy（继承 DiffusionDrive 的截断扩散策略）
  - **expert_data_source**: human（NAVSIM/nuScenes 数据集中的人类驾驶轨迹）
  - **distribution_shift_handling**: RL 微调（GRPO）重新校准动作空间概率分布，从模仿偏向转向最优偏向
  - **policy_architecture**: diffusion（截断扩散模型 + 级联 Transformer decoder，继承 DiffusionDrive）
  - **temporal_modeling**: 未明确提及 [uncertain]

### 参考来源

- https://openreview.net/forum?id=UOYkiemcUP
- https://openreview.net/pdf?id=UOYkiemcUP


---

## 27. Rethinking Adversarial Inverse Reinforcement Learning: Policy Imitation, Transferable Reward Recovery and Algebraic Equilibrium Proof {#rethinking-airl}

### 论文基本信息

- **title**: Rethinking Adversarial Inverse Reinforcement Learning: Policy Imitation, Transferable Reward Recovery and Algebraic Equilibrium Proof
- **authors**:   - Yangchun Zhang
  - Qiang Liu
  - Weiming Li
  - Yirui Zhou
- **year**: 2024
- **venue**: arXiv preprint (已被作者撤回，注明需大幅修订)
- **venue_tier**: tier_4
- **arxiv_id**: 2403.14593
- **doi**: 10.48550/arXiv.2403.14593
- **url**: https://arxiv.org/abs/2403.14593
- **code_repo**: https://github.com/Garyzyr001/rethinking-airl

### 研究定位

- **problem_type**: 方法论文
- **task**: 连续控制环境下的逆强化学习（迷宫导航、四足locomotion）
- **key_contribution**: 系统分析了 SAC-AIRL 与 PPO-AIRL 在策略模仿和可迁移奖励恢复两方面的根本差异：SAC-AIRL 在策略模仿阶段效率显著更高，但由于最大熵正则项导致无法完全解耦奖励函数；PPO-AIRL 虽然训练更慢但能恢复可迁移奖励。基于此分析提出 PPO-AIRL+SAC 混合框架，先用 PPO-AIRL 在源环境提取解耦奖励，再用 SAC 在目标环境训练策略。
- **research_question**: SAC-AIRL 与 PPO-AIRL 在策略模仿效率和可迁移奖励恢复能力上存在怎样的本质差异？能否设计混合框架兼顾两者优势？

### 方法概述

- **learning_paradigm**: inverse RL
- **modality**: 状态向量（state-based）
- **method_summary**: 论文首先从理论上证明（Theorem 1），对于仅依赖状态的真实奖励，SAC-AIRL 恢复的奖励中包含额外的熵项 γα E[log π*(a'|s')]，导致奖励无法从环境动态中完全解耦。PPO-AIRL 则不引入熵项，能产生满足传统 Bellman 方程的解耦奖励。基于此理论发现，论文提出 PPO-AIRL+SAC 混合框架：第一阶段在源环境使用 PPO-AIRL 训练以提取解耦奖励函数；第二阶段将恢复的奖励迁移到目标环境，使用 SAC 的高采样效率快速训练新策略。此外论文从代数理论角度重新分析了 AIRL 的均衡证明，给出奖励可解耦的充分条件（状态转移矩阵的秩条件）。

### 评估与结果

- **dataset**: 自定义 MuJoCo 连续控制环境：PointMaze-Right、PointMaze-Double、PointMaze-Left、PointMaze-Multi、Ant、Ant-Disabled、Ant-Lengthened
- **metrics**: 策略模仿阶段：与专家平均回报的收敛速度对比（PointMaze-Right 专家回报 -7.73，PointMaze-Double -10.61，Ant 2519.14）；奖励迁移阶段：目标环境策略的回报曲线与使用真实奖励训练的基线对比。SAC-AIRL 在 PointMaze 上仅需 1.5×10^6 步收敛，PPO-AIRL 需 5×10^6 步；Ant 上 SAC-AIRL 需 3×10^6 步，PPO-AIRL 需 1×10^7 步。迁移实验中 PPO-AIRL+SAC 性能接近真实奖励训练的 SAC 基线，而 SAC-AIRL+SAC 和 SAC-AIRL+PPO 在结构变化和动力学变化场景中均表现明显较差。（来源：Figure 3, Figure 7）
- **baselines**: PPO-AIRL+SAC（提出的混合框架）、PPO-AIRL+PPO、SAC-AIRL+SAC、SAC-AIRL+PPO、真实奖励 SAC 训练基线、随机策略基线

### 可复现性

- **code_available**: yes
- **limitations**: 论文已被作者撤回（2024年10月），注明需大幅修订。理论分析局限于仅依赖状态的奖励函数假设；理论推导假设有限状态空间但实验使用连续状态；奖励解耦能力依赖环境满足特定秩条件 rank(P-I)=|S|-1；PPO-AIRL 训练时间为 SAC-AIRL 的 3-4 倍；迁移实验仅在迷宫导航和连续控制两类领域验证，未在高维图像观测环境测试。

### RL 方法特化

- **rl_paradigm**: inverse RL
- **policy_type**: SAC（策略模仿阶段及混合框架第二阶段）、PPO（混合框架第一阶段奖励恢复）
- **reward_design**: inverse RL（通过 AIRL 判别器恢复奖励）
- **reward_components**: AIRL 判别器分解为奖励近似器 g_φ(s,a) 和势函数整形项 γh_Φ(s')-h_Φ(s)；恢复的奖励 r=log D - log(1-D)。SAC-AIRL 恢复的奖励额外包含熵项 γα E[log π*(a'|s')]。
- **reward_conflict_handling**: 不涉及多目标冲突（单一奖励函数）
- **curriculum_design**: 未提及
- **exploration_strategy**: SAC 使用最大熵探索；PPO 使用标准 on-policy 探索

### 驾驶特化

- **action_space**: 连续（MuJoCo 关节力矩/速度控制）
- **observation_space**: 状态向量（state-based，非像素输入）
- **expert_data_source**: 使用 SAC 训练的专家策略生成演示数据（buffer 大小 10^6，噪声标准差 0.01）
- **simulator_or_real_world**: MuJoCo（PointMaze 系列 + Ant 系列）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end（RL 策略直接输出动作）
- **input_representation**: 状态向量
- **output_representation**: 连续控制动作
- **action_space**: 连续（MuJoCo 关节力矩/速度控制）
- **safety_mechanism**: none
- **interpretability**: none（但奖励函数本身提供了一定可解释性）
- **simulator_or_real_world**: MuJoCo（PointMaze 系列 + Ant 系列）
- **closed_loop_eval**: yes

### 世界模型特化

- **model_type**: 不涉及世界模型
- **generation_modality**: 不涉及
- **conditioning**: 不涉及
- **downstream_use**: 不涉及
- **architecture**: 不涉及
- **temporal_consistency**: 未提及

### IL 方法特化

- **il_paradigm**: inverse RL（AIRL 框架）
- **expert_data_source**: 使用 SAC 训练的专家策略生成演示数据（buffer 大小 10^6，噪声标准差 0.01）
- **distribution_shift_handling**: AIRL 的对抗训练机制隐式处理分布偏移
- **policy_architecture**: MLP（标准 SAC/PPO 网络架构）
- **temporal_modeling**: 未提及

### Reward 设计深度

- **reward_type**: IRL-recovered
- **reward_granularity**: dense
- **reward_aggregation**: single
- **reward_source**: expert-demo（通过 AIRL 从专家演示中恢复奖励）
- **reward_space**: observation-space（state-only reward）
- **reward_automation_level**: fully-auto（AIRL 自动从演示恢复奖励）
- **reward_robustness**: domain-shift（论文核心关注奖励在不同环境间的可迁移性；发现 SAC-AIRL 恢复的奖励因熵项耦合导致跨域迁移失败）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **paper_info**:   - **title**: Rethinking Adversarial Inverse Reinforcement Learning: Policy Imitation, Transferable Reward Recovery and Algebraic Equilibrium Proof
  - **authors**: ['Yangchun Zhang', 'Qiang Liu', 'Weiming Li', 'Yirui Zhou']
  - **year**: 2024
  - **venue**: arXiv preprint (已被作者撤回，注明需大幅修订)
  - **venue_tier**: tier_4
  - **arxiv_id**: 2403.14593
  - **doi**: 10.48550/arXiv.2403.14593
  - **url**: https://arxiv.org/abs/2403.14593
  - **code_repo**: https://github.com/Garyzyr001/rethinking-airl
  - **project_page**: None
- **research_positioning**:   - **problem_type**: 方法论文
  - **task**: 连续控制环境下的逆强化学习（迷宫导航、四足locomotion）
  - **key_contribution**: 系统分析了 SAC-AIRL 与 PPO-AIRL 在策略模仿和可迁移奖励恢复两方面的根本差异：SAC-AIRL 在策略模仿阶段效率显著更高，但由于最大熵正则项导致无法完全解耦奖励函数；PPO-AIRL 虽然训练更慢但能恢复可迁移奖励。基于此分析提出 PPO-AIRL+SAC 混合框架，先用 PPO-AIRL 在源环境提取解耦奖励，再用 SAC 在目标环境训练策略。
  - **research_question**: SAC-AIRL 与 PPO-AIRL 在策略模仿效率和可迁移奖励恢复能力上存在怎样的本质差异？能否设计混合框架兼顾两者优势？
- **method_overview**:   - **learning_paradigm**: inverse RL
  - **modality**: 状态向量（state-based）
  - **method_summary**: 论文首先从理论上证明（Theorem 1），对于仅依赖状态的真实奖励，SAC-AIRL 恢复的奖励中包含额外的熵项 γα E[log π*(a'|s')]，导致奖励无法从环境动态中完全解耦。PPO-AIRL 则不引入熵项，能产生满足传统 Bellman 方程的解耦奖励。基于此理论发现，论文提出 PPO-AIRL+SAC 混合框架：第一阶段在源环境使用 PPO-AIRL 训练以提取解耦奖励函数；第二阶段将恢复的奖励迁移到目标环境，使用 SAC 的高采样效率快速训练新策略。此外论文从代数理论角度重新分析了 AIRL 的均衡证明，给出奖励可解耦的充分条件（状态转移矩阵的秩条件）。
- **evaluation**:   - **dataset**: 自定义 MuJoCo 连续控制环境：PointMaze-Right、PointMaze-Double、PointMaze-Left、PointMaze-Multi、Ant、Ant-Disabled、Ant-Lengthened
  - **metrics**: 策略模仿阶段：与专家平均回报的收敛速度对比（PointMaze-Right 专家回报 -7.73，PointMaze-Double -10.61，Ant 2519.14）；奖励迁移阶段：目标环境策略的回报曲线与使用真实奖励训练的基线对比。SAC-AIRL 在 PointMaze 上仅需 1.5×10^6 步收敛，PPO-AIRL 需 5×10^6 步；Ant 上 SAC-AIRL 需 3×10^6 步，PPO-AIRL 需 1×10^7 步。迁移实验中 PPO-AIRL+SAC 性能接近真实奖励训练的 SAC 基线，而 SAC-AIRL+SAC 和 SAC-AIRL+PPO 在结构变化和动力学变化场景中均表现明显较差。（来源：Figure 3, Figure 7）
  - **baselines**: PPO-AIRL+SAC（提出的混合框架）、PPO-AIRL+PPO、SAC-AIRL+SAC、SAC-AIRL+PPO、真实奖励 SAC 训练基线、随机策略基线
- **可复现性**:   - **code_available**: yes
  - **limitations**: 论文已被作者撤回（2024年10月），注明需大幅修订。理论分析局限于仅依赖状态的奖励函数假设；理论推导假设有限状态空间但实验使用连续状态；奖励解耦能力依赖环境满足特定秩条件 rank(P-I)=|S|-1；PPO-AIRL 训练时间为 SAC-AIRL 的 3-4 倍；迁移实验仅在迷宫导航和连续控制两类领域验证，未在高维图像观测环境测试。
- **rl_method**:   - **rl_paradigm**: inverse RL
  - **policy_type**: SAC（策略模仿阶段及混合框架第二阶段）、PPO（混合框架第一阶段奖励恢复）
  - **reward_design**: inverse RL（通过 AIRL 判别器恢复奖励）
  - **reward_components**: AIRL 判别器分解为奖励近似器 g_φ(s,a) 和势函数整形项 γh_Φ(s')-h_Φ(s)；恢复的奖励 r=log D - log(1-D)。SAC-AIRL 恢复的奖励额外包含熵项 γα E[log π*(a'|s')]。
  - **reward_conflict_handling**: 不涉及多目标冲突（单一奖励函数）
  - **curriculum_design**: 未提及
  - **exploration_strategy**: SAC 使用最大熵探索；PPO 使用标准 on-policy 探索
- **driving_specific**:   - **action_space**: 连续（MuJoCo 关节力矩/速度控制）
  - **observation_space**: 状态向量（state-based，非像素输入）
  - **expert_data_source**: 使用 SAC 训练的专家策略生成演示数据（buffer 大小 10^6，噪声标准差 0.01）
  - **simulator_or_real_world**: MuJoCo（PointMaze 系列 + Ant 系列）
  - **closed_loop_eval**: yes
  - **driving_score**: None
  - **route_completion**: None
  - **collision_rate**: None
  - **intervention_rate**: None
  - **long_horizon_planning**: 未提及
- **planning_specific**:   - **planning_paradigm**: end-to-end（RL 策略直接输出动作）
  - **input_representation**: 状态向量
  - **output_representation**: 连续控制动作
  - **action_space**: 连续动作空间
  - **safety_mechanism**: none
  - **interpretability**: none（但奖励函数本身提供了一定可解释性）
  - **simulator_or_real_world**: MuJoCo
  - **closed_loop_eval**: yes
  - **driving_score**: None
  - **route_completion**: None
  - **collision_rate**: None
- **world_model_specific**:   - **model_type**: 不涉及世界模型
  - **generation_modality**: 不涉及
  - **conditioning**: 不涉及
  - **rollout_horizon**: None
  - **controllability**: None
  - **downstream_use**: 不涉及
  - **fidelity_metrics**: None
  - **architecture**: 不涉及
  - **temporal_consistency**: 未提及
- **il_method**:   - **il_paradigm**: inverse RL（AIRL 框架）
  - **expert_data_source**: SAC 训练的专家策略
  - **distribution_shift_handling**: AIRL 的对抗训练机制隐式处理分布偏移
  - **policy_architecture**: MLP（标准 SAC/PPO 网络架构）
  - **temporal_modeling**: 未提及

### 参考来源

- https://arxiv.org/abs/2403.14593
- https://arxiv.org/html/2403.14593v1
- https://github.com/Garyzyr001/rethinking-airl
- https://openreview.net/forum?id=qRXCgL13oh


---

## 28. Reward Models in Deep Reinforcement Learning: A Survey {#reward-models-survey}

### 论文基本信息

- **title**: Reward Models in Deep Reinforcement Learning: A Survey
- **authors**:   - Rui Yu
  - Shenghua Wan
  - Yucen Wang
  - Chen-Xiao Gao
  - Le Gan
  - Zongzhang Zhang
  - De-Chuan Zhan
- **year**: 2025
- **venue**: IJCAI 2025 Survey Track
- **venue_tier**: tier_1
- **arxiv_id**: 2506.15421
- **url**: https://arxiv.org/abs/2506.15421

### 研究定位

- **problem_type**: 综述
- **task**: 深度强化学习中的奖励模型系统性综述
- **key_contribution**: 提出三维分类框架（来源、机制、学习范式）对深度 RL 中的奖励模型进行系统分类，覆盖从人工设计到 AI 生成的完整奖励建模谱系，并总结了奖励模型的评估方法与未来研究方向。
- **research_question**: 如何系统性地组织和理解深度强化学习中多样化的奖励模型技术？不同来源、机制和学习范式的奖励模型各有何优劣？

### 方法概述

- **learning_paradigm**: hybrid
- **modality**: multi-modal
- **method_summary**: 本文提出一个三维分类体系对深度 RL 中的奖励模型进行组织。第一维度按来源分为人工提供奖励（手工设计、人在环中学习）和 AI 生成奖励（LLM/VLM 零样本或微调）。第二维度按机制分为外在奖励（任务目标驱动）和内在动机（探索驱动如好奇心/不确定性/计数、赋能、知识驱动）。第三维度按学习范式分为从示范学习（MaxEnt-IRL、AIRL 等对抗式奖励学习）、从目标学习（空间距离、时间距离、语义相似度如 CLIP）和从偏好学习（Bradley-Terry 模型、Preference Transformer、遗憾模型、列表式比较）。综述还系统讨论了奖励模型的评估方法，包括策略性能、距离度量（EPIC、DARD）和可解释性表示。

### 评估与结果

- **dataset**: 综述论文，未使用特定数据集进行实验。讨论的应用领域涵盖 MuJoCo 控制任务、Minecraft、机器人操作、自动驾驶、LLM 对齐（InstructGPT）等
- **metrics**: 综述论文，未报告自身实验指标。讨论的评估方法包括：(1) 策略性能评估（累积奖励、任务成功率、训练效率）；(2) 奖励距离度量（EPIC 使用规范化奖励的 Pearson 系数、DARD 引入动力学感知、STARC 提供性能差异可证明上界）；(3) 可解释性表示（势函数奖励塑形可视化、诱导策略行为分析）

### 可复现性

- **code_available**: no
- **limitations**: 作为综述论文，作者指出当前奖励建模领域的四大挑战：(1) 标量奖励的局限性，需要向量化奖励实现多目标动态平衡；(2) 奖励模型的可解释性不足；(3) 伦理对齐问题，需量化原则并嵌入约束同时避免副作用；(4) 缺乏通用的奖励基础模型。此外隐含挑战包括奖励欺骗（reward hacking）、稀疏二值奖励的低效、人工标注的高成本

### RL 方法特化

- **rl_paradigm**: 综述覆盖多种范式：online RL、offline RL、inverse RL、safe RL、goal-conditioned RL、preference-based RL (PbRL)、RLHF
- **policy_type**: 综述覆盖多种策略类型，不限于特定策略架构
- **reward_design**: 综述覆盖所有奖励设计方式：手工设计、learned reward、inverse RL、language-guided（LLM/VLM）、preference-based、intrinsic motivation、混合
- **reward_components**: 综述讨论的奖励组成维度：(1) 外在奖励——任务目标相关的稀疏/稠密信号；(2) 内在动机——探索奖励（好奇心、不确定性、不一致性、计数、熵）、赋能奖励（互信息最大化）、知识驱动奖励（结构化推理、LLM 驱动）；(3) 偏好信号——Bradley-Terry 建模、Preference Transformer、遗憾模型
- **reward_conflict_handling**: 综述讨论的冲突处理方式包括：向量化奖励的多目标动态平衡、势函数奖励塑形（potential-based reward shaping）保持最优策略不变性、STARC 框架提供性能差异可证明上界
- **exploration_strategy**: 综述讨论的探索策略：随机网络蒸馏（RND）、UCB 计数式探索、熵最大化、技能发现（skill discovery via empowerment）

### 驾驶特化

- **action_space**: 综述覆盖多种动作空间，非特定
- **observation_space**: 综述覆盖多种观测空间，非特定
- **expert_data_source**: 综述覆盖多种来源：human demonstrations、privileged planner、mixed
- **simulator_or_real_world**: 综述覆盖多种环境：MuJoCo、Minecraft、CARLA、机器人仿真等

### 驾驶评测指标

- **closed_loop_eval**: 综述覆盖含闭环评测和开环评测的方法
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: 综述覆盖多种规划范式
- **input_representation**: 综述覆盖多种输入表示
- **output_representation**: 综述覆盖多种输出表示
- **action_space**: 综述覆盖多种动作空间，非特定
- **safety_mechanism**: 综述讨论了安全约束、伦理对齐、reward hacking 缓解等安全机制
- **interpretability**: 综述将可解释性列为四大未来方向之一，讨论了势函数奖励塑形可视化、诱导策略行为分析等方法
- **simulator_or_real_world**: 综述覆盖多种环境：MuJoCo、Minecraft、CARLA、机器人仿真等
- **closed_loop_eval**: 综述覆盖含闭环评测和开环评测的方法

### 世界模型特化

- **model_type**: 综述论文，非世界模型方法
- **generation_modality**: 综述论文，非生成式方法
- **conditioning**: 综述论文，非条件生成方法
- **downstream_use**: 综述覆盖 RL 训练、data augmentation、LLM 对齐等多种下游用途
- **architecture**: 综述覆盖多种架构：discriminator (GAIL/AIRL)、Bradley-Terry 模型、Preference Transformer、CLIP-based 语义相似度模型等
- **temporal_consistency**: 未提及

### IL 方法特化

- **il_paradigm**: 综述讨论：BC、DAgger、inverse RL（MaxEnt-IRL）、GAIL/AIRL
- **expert_data_source**: 综述覆盖多种来源：human demonstrations、privileged planner、mixed
- **distribution_shift_handling**: 综述讨论了 DAgger、对抗训练等分布偏移处理方法
- **policy_architecture**: 综述覆盖多种策略架构

### Reward 设计深度

- **reward_type**: 综述覆盖所有类型：rule-based、learned、IRL-recovered、LLM-generated、VLM-evaluated、preference-based、intrinsic-motivation、hybrid
- **reward_granularity**: 综述讨论了 dense、sparse、semi-sparse 等多种粒度
- **reward_aggregation**: 综述讨论了 weighted-sum、constrained、decomposed 等聚合方式
- **reward_source**: 综述覆盖所有来源：hand-crafted、expert-demo、human-preference、LLM-code、VLM-feedback、intrinsic-motivation
- **reward_space**: 综述讨论了 observation-space、latent-space、language-space 等奖励空间
- **reward_automation_level**: 综述覆盖从 fully-manual 到 fully-auto 的完整自动化谱系
- **reward_robustness**: 综述讨论了 reward-hacking-mitigation（奖励欺骗缓解）、奖励塑形不变性（EPIC/DARD/STARC）

### 基础模型相关

- **foundation_model_role**: 综述讨论了基础模型作为 reward-generator（LLM 代码生成奖励函数）、reward-evaluator（VLM 评估）、zero-shot-reward 等多种角色
- **foundation_model_used**: 综述讨论了 GPT-4、CLIP、InternVL 等基础模型在奖励建模中的应用
- **vlm_inference_mode**: 综述讨论了 training-only、offline-annotation 等多种 VLM 推理模式

### 参考来源

- https://arxiv.org/abs/2506.15421
- https://arxiv.org/html/2506.15421v1
- https://www.ijcai.org/proceedings/2025/1199


---

## 29. A Review of Reward Functions for Reinforcement Learning in the context of Autonomous Driving {#reward-review}

### 论文基本信息

- **title**: A Review of Reward Functions for Reinforcement Learning in the context of Autonomous Driving
- **authors**: Ahmed Abouelazm, Jonas Michel, J. Marius Zöllner
- **year**: 2024
- **venue**: IEEE Intelligent Vehicles Symposium (IV 2024)
- **venue_tier**: tier_3
- **arxiv_id**: 2405.01440
- **url**: https://arxiv.org/abs/2405.01440

### 研究定位

- **problem_type**: 综述
- **task**: 自动驾驶（全场景: 城市驾驶、高速合流、换道、交叉路口、赛车等）
- **key_contribution**: 系统综述自动驾驶 RL 奖励函数文献（70+ 篇论文），将驾驶目标分为 Safety/Comfort/Progress/Traffic Rules 四大类，识别出当前奖励设计的关键缺陷（聚合方式不当、缺乏上下文感知、标准化缺失），并提出 Rulebook、Reward Machine、奖励验证框架三个未来方向。
- **research_question**: 自动驾驶 RL 领域中奖励函数的设计现状如何？存在哪些系统性缺陷？未来改进方向是什么？

### 方法概述

- **learning_paradigm**: RL（综述覆盖: DQN, DDPG, PPO 等多种 RL 算法的奖励设计）
- **modality**: multi-modal（综述覆盖多种输入模态的工作）
- **method_summary**: 本文是一篇系统综述而非方法论文。核心工作包括：(1) 将自动驾驶奖励函数目标分为 Safety（碰撞惩罚、TTC、近碰撞评估、距离度量、严重性加权）、Comfort（加速度/急动度/转向平滑性惩罚）、Progress（目标到达延迟奖励、行驶距离代理、速度奖励、时间步惩罚）、Traffic Rules（车道保持、限速遵守、车头时距、路权遵守）四大类；(2) 分析奖励聚合方式的三种范式——简单求和（无优先级）、加权求和（需手动调参）、字典序排列（需严格排序与阈值）；(3) 识别关键缺陷：上下文不敏感（无场景切换机制）、经济因素忽视、安全-进度冲突（等待惩罚可能超过碰撞惩罚）、舒适性建模不完整；(4) 提出三个未来方向：Rulebook 替代加权函数、Reward Machine 实现上下文感知、自动化奖励验证框架。

### 评估与结果

- **dataset**: N/A（综述论文，无实验数据集）
- **metrics**:   - **说明**: 本文为综述论文，不包含自有实验结果
  - **综述覆盖**: 70+ 篇论文的奖励函数设计方案
  - **典型公式**: {'简单碰撞惩罚_Eq1': 'r_safety = x (if collision), 0 (otherwise)', '速度相关碰撞惩罚_Eq2': 'r_safety = -x * (velocity^2 + 0.5)', 'TTC_安全_Eq3': 'r_safety = f(TTC) if TTC < t, else 0', '简单求和_Eq4': 'r = r_safety + r_progress + r_comfort + r_rules', '加权求和_Eq5': 'r = w_safety*r_safety + w_progress*r_progress + w_comfort*r_comfort + w_rules*r_rules'}
- **baselines**: N/A（综述论文）

### 可复现性

- **code_available**: no
- **limitations**: 1) 综述范围局限于自动驾驶 RL 的奖励函数，不涵盖模块化架构中的目标函数设计（虽承认局限性可推广）；2) 缺乏定量元分析，以定性综合为主；3) 未系统覆盖 2024 年后出现的 LLM/VLM 辅助奖励设计新范式；4) 未提供跨论文的标准化性能对比表

### RL 方法特化

- **rl_paradigm**: N/A（综述覆盖 online RL / offline RL / model-based RL 等多种范式）
- **policy_type**: N/A（综述覆盖 DQN / DDPG / PPO 等多种策略类型）
- **reward_design**: 综述分类: 手工设计为主（绝大多数被综述论文），少数使用 IRL 从专家数据恢复权重
- **reward_components**:   - **Safety**: ['碰撞惩罚（二值/速度相关/严重性分级: 行人 vs 车辆 vs 障碍物）', 'TTC 监测（优于车头时距/距离度量）', '近碰撞评估', '与车辆/障碍物距离']
  - **Progress**: ['目标到达延迟奖励', '行驶距离代理', '速度奖励', '时间步惩罚', '目标速度偏差', '超车奖励', '道路距离（非欧氏距离）到目的地']
  - **Comfort**: ['加速度/减速度惩罚', '急动度（jerk）惩罚', '转向平滑性', '急刹车惩罚', '车头时距']
  - **Traffic_Rules**: ['车道保持奖励', '限速遵守', '最小车头时距', '路权遵守', '转弯正确车道']
- **reward_conflict_handling**: 综述识别的三种范式: (1) 简单求和——无优先级机制，隐式产生冲突；(2) 加权求和——需手动调参或 IRL 学习，缺乏直觉指导；(3) 字典序排列——消除显式权重但需严格排序与阈值设定
- **curriculum_design**: 综述中提及 Reward Machine 作为未来方向——通过有限状态机分解复杂驾驶任务为子任务序列，每个子任务有独立奖励与转换机制
- **exploration_strategy**: N/A（综述论文）

### 驾驶特化

- **action_space**: N/A（综述覆盖离散/连续/轨迹多种动作空间的工作）
- **observation_space**: N/A（综述覆盖多种观测空间）
- **expert_data_source**: 综述中提及部分工作使用 IRL 从 human driving 数据恢复奖励权重
- **simulator_or_real_world**: 综述覆盖: CARLA（最常见）、城市驾驶、高速公路、交叉路口、合流、赛道等多种环境

### 驾驶评测指标

- **closed_loop_eval**: N/A（综述论文）
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: N/A（综述覆盖 modular / end-to-end 等多种范式）
- **input_representation**: N/A（综述论文）
- **output_representation**: N/A（综述论文）
- **action_space**: N/A（综述覆盖离散/连续/轨迹多种动作空间的工作）
- **safety_mechanism**: 综述中讨论: 碰撞惩罚、TTC 监测、RSS 概念、距离度量等安全机制
- **interpretability**: 综述中未专门讨论可解释性
- **simulator_or_real_world**: 综述覆盖: CARLA（最常见）、城市驾驶、高速公路、交叉路口、合流、赛道等多种环境
- **closed_loop_eval**: N/A（综述论文）

### 世界模型特化

- **model_type**: N/A（综述论文，非世界模型方法）
- **generation_modality**: N/A
- **conditioning**: N/A
- **downstream_use**: N/A
- **architecture**: N/A（综述论文）

### IL 方法特化

- **il_paradigm**: N/A（综述论文）
- **expert_data_source**: 综述中提及部分工作使用 IRL 从 human driving 数据恢复奖励权重
- **policy_architecture**: N/A（综述覆盖多种架构: DQN / DDPG / PPO 等）

### Reward 设计深度

- **reward_type**: 综述分类: 绝大多数为 rule-based，少数涉及 IRL-recovered
- **reward_granularity**: 综述覆盖: dense（多数工作使用逐步密集奖励）和 sparse（目标到达延迟奖励）
- **reward_aggregation**: 综述识别三种范式: weighted-sum（最常见, 9+ 篇）/ summation（13+ 篇）/ lexicographic（少数，如 Li & Czarnecki 的字典序 DQN）
- **reward_source**: 综述覆盖: hand-crafted（绝大多数）/ expert-demo（通过 IRL 恢复权重）
- **reward_space**: observation-space（综述中所有工作均基于观测空间状态变量计算奖励）
- **reward_automation_level**: 综述发现: 绝大多数为 fully-manual，少数通过 IRL 实现 semi-auto
- **reward_robustness**: 综述识别的关键鲁棒性问题: (1) 上下文不敏感——场景特定奖励缺乏泛化性；(2) 安全-进度冲突——长时间等待的累积进度惩罚可能超过碰撞惩罚；(3) 标准化缺失——无统一安全/舒适性定义

### 基础模型相关

- **foundation_model_role**: none（综述时间范围内 LLM/VLM 辅助奖励设计尚未成为主流）
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 参考来源

- https://arxiv.org/abs/2405.01440
- https://arxiv.org/html/2405.01440
- https://ieeexplore.ieee.org/document/10588385/


---

## 30. Balancing Progress and Safety: A Novel Risk-Aware Objective for RL in Autonomous Driving {#risk-aware-obj}

### 论文基本信息

- **title**: Balancing Progress and Safety: A Novel Risk-Aware Objective for RL in Autonomous Driving
- **authors**:   - Ahmed Abouelazm
  - Jonas Michel
  - Helen Gremmelmaier
  - Tim Joseph
  - Philip Schörner
  - J. Marius Zöllner
- **year**: 2025
- **venue**: IEEE Intelligent Vehicles Symposium (IV 2025)
- **venue_tier**: tier_3
- **arxiv_id**: 2505.06737
- **doi**: 10.1109/IV64158.2025.11097688
- **url**: https://arxiv.org/abs/2505.06737

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（无信号灯交叉路口场景）
- **key_contribution**: 提出层次化、归一化的奖励目标框架，并引入基于二维椭球函数与扩展 RSS（Responsibility-Sensitive Safety）概念的风险感知目标函数，将碰撞前的风险行为也纳入奖励信号。在无信号灯交叉路口场景中碰撞率平均降低 21%。
- **research_question**: 如何设计奖励函数使 RL agent 不仅在碰撞时受到惩罚，还能在碰撞前的风险行为阶段就获得安全引导信号？

### 方法概述

- **learning_paradigm**: RL
- **modality**: multi-modal（前视 RGB 摄像头 + LiDAR 点云栅格图 + 车辆状态量 + 导航指令）
- **method_summary**: 提出分层奖励架构，将驾驶目标按优先级分为终端条件（碰撞/出路/成功）、L0 交通规则遵守、L1 进度、L1* 风险感知（核心创新）、L2 驾驶风格、L3 舒适性六个层次，层间权重用指数衰减 beta^(i-1) 分配。核心创新是 L1* 层的二维椭球风险函数，建模几何安全余量（固定间距）和动态安全余量（基于速度/加速度的最坏情况停车距离分析，扩展 RSS 概念）。针对同向跟车、对向驶来、交叉路口、静态障碍物四类交互场景分别设计椭球参数。使用 DQN + TransFuser 骨干网络，离散动作空间输出期望速度与横向偏移，经 Frenet 规划器生成轨迹后由 PID 控制器跟踪。

### 评估与结果

- **dataset**: CARLA 仿真器自生成数据（Town04 无信号灯交叉路口）
- **metrics**:   - **交通密度_0.5**: {'L_complete（本文方法）': {'success_rate': '73.1%', 'collision_rate': '19.6%', 'off_road_rate': '7.3%', 'cumulative_reward': '0.78 ± 1.53', 'route_progress': '0.79 ± 0.25', 'avg_velocity_m_s': '3.47 ± 0.67'}, 'L0-3（无风险感知）': {'success_rate': '64.0%', 'collision_rate': '35.5%', 'off_road_rate': '0.2%', 'cumulative_reward': '0.21 ± 1.98', 'route_progress': '0.72 ± 0.30', 'avg_velocity_m_s': '3.26 ± 0.67'}, 'L0-1（仅规则+进度）': {'success_rate': '34.2%', 'collision_rate': '42.5%', 'off_road_rate': '23.2%', 'cumulative_reward': '-1.07 ± 2.86', 'route_progress': '0.57 ± 0.34', 'avg_velocity_m_s': '2.75 ± 0.77'}, '来源': 'Table I'}
  - **交通密度_0.75**: {'L_complete（本文方法）': {'success_rate': '60.6%', 'collision_rate': '30.5%', 'cumulative_reward': '0.32 ± 1.69', 'route_progress': '0.71 ± 0.30'}, 'L0-3（无风险感知）': {'success_rate': '45.5%', 'collision_rate': '53.9%', 'cumulative_reward': '-0.49 ± 2.23', 'route_progress': '0.60 ± 0.34'}, '来源': 'Table I'}
  - **交通密度_1.0**: {'L_complete（本文方法）': {'success_rate': '48.4%', 'collision_rate': '38.8%', 'cumulative_reward': '-0.10 ± 1.82', 'route_progress': '0.63 ± 0.32'}, 'L0-3（无风险感知）': {'success_rate': '36.3%', 'collision_rate': '62.7%', 'cumulative_reward': '-1.04 ± 2.43', 'route_progress': '0.52 ± 0.35'}, '来源': 'Table I'}
  - **关键提升**: 碰撞率平均降低 21%（across 三种交通密度）；成功率在所有密度下均最高（73.1%/60.6%/48.4%）；路径完成度在所有密度下均最优
- **baselines**: L0-1（仅交通规则遵守 + 进度奖励，无驾驶风格/舒适性/风险感知）, L0-3（交通规则 + 进度 + 驾驶风格 + 舒适性，无风险感知目标）

### 可复现性

- **code_available**: no
- **limitations**: 1) 评估仅限于无信号灯交叉路口场景；2) 使用离散动作空间（DQN）限制了连续控制精度；3) 无真实世界验证；4) 未讨论参数敏感性与迁移学习；5) L_complete 在高密度时出路率（off-road 12.8%）高于 L0-3（0.0%），风险回避可能导致过度保守

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: DQN（Deep Q-Network）+ TransFuser 骨干网络
- **reward_design**: 手工设计 + 层次化 + multi-objective
- **reward_components**:   - **终端条件**: ['碰撞惩罚（速度相关: -1 * (0.5 + 0.5*v/v_max)）', '成功奖励（横向偏移 < 阈值: 1.0，否则 0.5）', '出路惩罚（-1）']
  - **L0_交通规则**: ['车速限制遵守', '红灯停车']
  - **L1_进度**: ['行驶距离 / (v_max * dt)']
  - **L1*_风险感知（核心创新）**: ['几何风险（固定安全余量椭球函数）', '动态风险（基于速度/加速度的 RSS 扩展停车距离椭球函数）', '交叉路口 TTC 对数风险: -log(max(0.1, min(TTC/TTC_max, 1)))']
  - **L2_驾驶风格**: ['速度偏差惩罚: |v - v_desired|/v_desired', '车道偏移惩罚: |offset|/lane_width']
  - **L3_舒适性**: ['加速度归一化惩罚', '转向率惩罚', '急动度（jerk）惩罚']
- **reward_conflict_handling**: lexicographic（层次化指数衰减权重: w_Li = beta^(i-1), beta=0.25，低优先级层贡献被指数级衰减；终端条件绝对优先）

### 驾驶特化

- **action_space**: 离散（输出期望速度 v_f 与横向偏移 d_f 作为边界条件，经 Frenet 空间规划器生成轨迹 + PID 跟踪）
- **observation_space**: multi-modal: 前视 RGB 128x128 + LiDAR 128x128 栅格图（2 层高度 bin）+ 车辆纵向/角速度 + 纵向/横向加速度 + 离散导航指令
- **expert_data_source**: none（无专家数据）
- **simulator_or_real_world**: CARLA（Town04）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **route_completion**: 路径完成度: 密度 0.5 时 0.79；密度 0.75 时 0.71；密度 1.0 时 0.63（Table I）
- **collision_rate**: 密度 0.5: 19.6%；密度 0.75: 30.5%；密度 1.0: 38.8%（Table I）
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: hybrid（RL 输出期望速度/偏移 → Frenet 规划器生成轨迹 → PID 跟踪）
- **input_representation**: raw sensor（RGB + LiDAR 栅格图 + 车辆状态量）
- **output_representation**: hybrid（RL 输出离散边界条件 → 规划器生成 trajectory → PID 控制）
- **action_space**: 离散（输出期望速度 v_f 与横向偏移 d_f 作为边界条件，经 Frenet 空间规划器生成轨迹 + PID 跟踪）
- **safety_mechanism**: learned constraint（风险感知目标函数本身即为学习到的安全约束信号，基于 RSS 概念设计的椭球安全区域）
- **interpretability**: intermediate representation（风险椭球函数提供可解释的安全余量可视化）
- **simulator_or_real_world**: CARLA（Town04）
- **closed_loop_eval**: yes
- **route_completion**: 路径完成度: 密度 0.5 时 0.79；密度 0.75 时 0.71；密度 1.0 时 0.63（Table I）
- **collision_rate**: 密度 0.5: 19.6%；密度 0.75: 30.5%；密度 1.0: 38.8%（Table I）

### 世界模型特化

- **model_type**: N/A（本文非世界模型方法）
- **generation_modality**: N/A
- **conditioning**: N/A
- **downstream_use**: N/A
- **architecture**: TransFuser（Transformer-based 多尺度传感器融合骨干 + DQN 头）

### IL 方法特化

- **il_paradigm**: N/A（本文非 IL 方法）
- **expert_data_source**: none（无专家数据）
- **policy_architecture**: TransFuser + DQN（跨注意力融合 RGB 与 LiDAR 特征，输出离散 Q 值）

### Reward 设计深度

- **reward_type**: rule-based（手工设计的层次化规则奖励 + RSS 扩展）
- **reward_granularity**: dense（每步计算层次化奖励 + 风险惩罚）
- **reward_aggregation**: lexicographic（层次化: 终端绝对优先 → 其余层指数衰减加权和）
- **reward_source**: hand-crafted（基于 RSS 安全概念与驾驶领域知识手工设计）+ physics-model（椭球函数基于物理模型的最坏情况停车距离分析）
- **reward_space**: observation-space（基于车辆状态、相对位置、速度等观测量计算）
- **reward_automation_level**: fully-manual

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 参考来源

- https://arxiv.org/abs/2505.06737
- https://arxiv.org/html/2505.06737
- https://api.semanticscholar.org/graph/v1/paper/ArXiv:2505.06737


---

## 31. Reinforcement Learning from Human Feedback for Lane Changing of Autonomous Vehicles in Mixed Traffic {#rlhf-lane-change}

### 论文基本信息

- **title**: Reinforcement Learning from Human Feedback for Lane Changing of Autonomous Vehicles in Mixed Traffic
- **authors**:   - Yuting Wang
  - Lu Liu
  - Maonan Wang
  - Xi Xiong
- **year**: 2024
- **venue**: arXiv preprint
- **venue_tier**: tier_4
- **arxiv_id**: 2408.04447
- **doi**: 10.48550/arXiv.2408.04447
- **url**: https://arxiv.org/abs/2408.04447
- **code_repo**: 未公开
- **project_page**: 无

### 研究定位

- **problem_type**: 方法论文
- **task**: 自动驾驶换道决策（障碍物避让 + 混合交通流场景）
- **key_contribution**: 将 RLHF 范式应用于自动驾驶换道场景，通过人类偏好标注训练 LSTM-based reward model 区分保守/激进换道风格，实现可定制的类人换道行为。
- **research_question**: 如何通过人类反馈引导 RL 策略学习不同风格（保守/激进）的换道行为，使自动驾驶车辆在混合交通流中表现出更类人的驾驶特征？

### 方法概述

- **learning_paradigm**: RL + RLHF（hybrid）
- **modality**: 结构化状态向量（自车速度/加速度 + 前方车辆信息 + 车道级统计信息）
- **method_summary**: 采用三阶段 RLHF 流程：(1) 使用 PPO 预训练初始换道策略，reward 包含安全（碰撞惩罚 -10）、舒适（换道惩罚 -1）和效率（速度归一化奖励）三个分量；(2) 收集 6,000 组可视化轨迹片段，由人类标注者进行成对偏好比较，训练 LSTM 网络作为 reward model 区分保守/激进风格；(3) 用学习到的 reward model 替代手工 reward，通过 PPO 微调策略（仅优化最后两层线性层，冻结 LSTM 特征提取层）。

### 评估与结果

- **dataset**: SUMO 仿真器生成的驾驶数据；6,000 组轨迹片段用于人类偏好标注；每个场景 1,000 次仿真评估
- **metrics**: 换道距离分布作为主要评估指标——以 40 米为阈值区分保守/激进风格。障碍物避让场景：激进 RLHF 在 0-40m 范围换道增加 49.1%，保守 RLHF 在 >40m 范围换道增加 6.7%。混合交通场景：激进 RLHF 在 0-40m 范围增加 27.4%，保守 RLHF 在 >40m 范围增加 35.5%（来源：论文评估章节，1,000 次仿真统计）。
- **baselines**: PPO 预训练基准模型（使用手工设计 reward 的 RL 策略）

### 可复现性

- **code_available**: no
- **limitations**: 仅在 SUMO 仿真器中验证，缺乏真实车辆实验；场景局限于直道换道（障碍物避让和混合交通流），未覆盖交叉口、环岛等复杂场景；人类标注者数量和标注一致性未详细报告；baselines 仅有预训练基准模型，未与其他 RLHF 或 IRL 方法对比。

### RL 方法特化

- **rl_paradigm**: online RL（PPO 预训练 + RLHF 微调）
- **policy_type**: PPO（LSTM + 线性层）
- **reward_design**: learned reward（LSTM reward model 从人类偏好学习）
- **reward_components**: 预训练阶段：安全性（碰撞惩罚 r_s = -10）、舒适性（换道惩罚 r_lc = -1）、效率（速度归一化奖励 r_e）。RLHF 阶段：学习到的 reward model 替代上述手工分量，直接从轨迹对输出偏好概率。
- **reward_conflict_handling**: 预训练阶段采用 weighted-sum（r = r_s + r_lc + r_e，等权相加）；RLHF 阶段由学习的 reward model 隐式处理多目标权衡。
- **curriculum_design**: 两阶段课程：先用手工 reward 预训练安全换道能力，再用人类偏好 reward model 微调风格。微调时冻结特征提取层仅训练最后两层，防止灾难性遗忘。
- **exploration_strategy**: PPO 标准探索（clipping range 0.2），微调阶段通过冻结特征提取层限制策略偏移幅度。

### 驾驶特化

- **action_space**: 离散（5 个动作：左换道、右换道、保持车道、加速 2m/s^2、减速 2m/s^2）
- **observation_space**: vectorized：自车速度 v_e 和加速度 a_e（2 维）+ 3 辆前方车辆各自的速度 v_i、加速度 a_i、横向偏移 Δy_i（9 维）+ K 条车道各自的车辆数 n_j 和平均速度 v̄_j（2K 维），总维度 11+2K
- **expert_data_source**: none（无专家数据，仅有人类偏好标注）
- **simulator_or_real_world**: SUMO（Simulation of Urban Mobility）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 未报告
- **route_completion**: 未报告
- **collision_rate**: 预训练 reward 中碰撞惩罚 r_s = -10，但未报告具体碰撞率数值
- **intervention_rate**: 不适用
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end（直接从状态到离散动作）
- **input_representation**: vectorized scene（结构化状态向量）
- **output_representation**: control commands（离散换道/加减速动作）
- **action_space**: 离散（5 个动作：左换道、右换道、保持车道、加速 2m/s^2、减速 2m/s^2）
- **safety_mechanism**: none（除预训练 reward 中的碰撞惩罚外无显式安全机制）
- **interpretability**: 通过换道距离分布可视化提供行为级可解释性，可观察保守/激进风格差异
- **simulator_or_real_world**: SUMO（Simulation of Urban Mobility）
- **closed_loop_eval**: yes
- **driving_score**: 未报告
- **route_completion**: 未报告
- **collision_rate**: 预训练 reward 中碰撞惩罚 r_s = -10，但未报告具体碰撞率数值

### 世界模型特化

- **model_type**: 不适用（非世界模型论文）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **downstream_use**: 不适用
- **architecture**: 不适用

### IL 方法特化

- **il_paradigm**: 不适用（非 IL 方法）
- **expert_data_source**: none（无专家数据，仅有人类偏好标注）
- **distribution_shift_handling**: 不适用
- **policy_architecture**: LSTM + MLP（LSTM 特征提取 + 两层线性层输出动作）
- **temporal_modeling**: LSTM（用于捕获轨迹时序依赖）

### Reward 设计深度

- **reward_type**: hybrid（手工设计预训练 reward + learned RLHF reward model）
- **reward_granularity**: dense（每步提供奖励信号）
- **reward_aggregation**: weighted-sum（预训练阶段 r = r_s + r_lc + r_e）→ single（RLHF 阶段统一 learned reward）
- **reward_source**: hand-crafted（预训练阶段）+ human-preference（RLHF 阶段，成对偏好比较）
- **reward_space**: observation-space（基于轨迹片段的状态序列）
- **reward_automation_level**: semi-auto（需要人类标注 6,000 组轨迹对，但 reward model 自动从标注中学习）
- **reward_robustness**: 未显式讨论 reward robustness；通过冻结特征提取层微调防止策略偏移过大

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **expert_data_source_il**: 不适用

### 参考来源

- https://arxiv.org/abs/2408.04447
- https://arxiv.org/html/2408.04447v1


---

## 32. ROAD: Responsibility-Oriented Reward Design for Reinforcement Learning in Autonomous Driving {#road}

### 论文基本信息

- **title**: ROAD: Responsibility-Oriented Reward Design for Reinforcement Learning in Autonomous Driving
- **authors**: Yongming Chen, Miner Chen, Liewen Liao, Mingyang Jiang, Xiang Zuo, Hengrui Zhang, Yuchen Xi, Songan Zhang
- **year**: 2025
- **venue**: arXiv 2025 (预印本)
- **venue_tier**: tier_4
- **arxiv_id**: 2505.24317
- **url**: https://arxiv.org/abs/2505.24317
- **code_repo**: 未找到
- **project_page**: 未找到

### 研究定位

- **problem_type**: 方法论文
- **task**: 自动驾驶决策与责任归属 (autonomous driving decision-making with responsibility attribution)
- **key_contribution**: 提出面向责任归属的奖励设计方法 ROAD：构建交通法规知识图谱 (TRKG)，利用 VLM (GPT-4o) + RAG 自动化责任推断，将事故责任比例动态编码为碰撞惩罚，使 RL 智能体在遵守交通法规的同时降低事故责任比例。
- **research_question**: 如何将交通法规知识和责任归属机制集成到 RL 奖励函数中，使自动驾驶智能体在发生事故时承担更低的法律责任？

### 方法概述

- **learning_paradigm**: RL
- **modality**: multi-modal（MetaDrive 默认观测 + VLM 碰撞图像分析用于离线标注）
- **method_summary**: ROAD 提出四阶段责任导向奖励设计流程：(1) 基于中国《道路交通安全法实施条例》构建交通法规知识图谱 (TRKG)，含 93 个驾驶场景节点、92 个法规标准节点、93 个事故信息节点，存储于 Neo4j 数据库；(2) 使用 GPT-4o 分析碰撞图像进行场景识别和信息提取；(3) 通过 RAG 从 TRKG 检索相关法规和场景信息，结合 LLM 链式推理进行责任推断（主要责任=1.0，同等=0.5，次要=0）；(4) 训练 ViT 分类器替代 VLM 进行运行时推理以降低成本。最终碰撞惩罚公式为 r_crash = λ × P_baseline × 事故责任比例。步进奖励包括距离、居中和速度三个分量。

### 评估与结果

- **dataset**: MetaDrive 生成的仿真场景（2000 个场景，交通密度 0.5）；碰撞图像数据集（交叉路口: 7696 张，环形路口: 5930 张）
- **metrics**: 交叉路口 (Table 5): 成功率 73.2% (基线 65.0%), 碰撞率 26.8% (基线 33.2%), 主要责任比例 43.5% (基线 57.0%); 环形路口 (Table 5): 成功率 54.0% (基线 42.8%), 碰撞率 45.6% (基线 55.0%), 主要责任比例 50.8% (基线 56.5%); 责任分配准确率 (Table 6 RAG方法): 交叉路口 79.21%, 环形路口 78.03% (GPT-4o 直接推断: 63.37%, 68.61%)
- **baselines**: MetaDrive 标准奖励函数（固定碰撞惩罚 -20）; GPT-4o 直接责任推断 (无 RAG, 消融基线)

### 可复现性

- **code_available**: no
- **limitations**: 验证集不平衡（交叉路口仅 9 个同等责任、32 个次要责任样本），导致验证指标不稳定；模型泛化能力受预测分布偏移影响；仅在中国交通法框架下验证，对其他司法管辖区的适用性未知；ViT 分类器在交叉路口场景存在过拟合（Figure 6）；整体数据集规模有限

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: PPO (via Stable-Baselines3)
- **reward_design**: hybrid（手工设计步进奖励 + VLM/RAG 自动化责任推断生成动态碰撞惩罚）
- **reward_components**: 步进奖励: (1) 距离奖励 r_distance = 0.1 × distance_forward, (2) 居中奖励 r_centering = 0.01 × (1 - deviation_dist/road_width), (3) 速度奖励 r_speed = 0.1 × speed/speed_max; 终止奖励: (1) 到达奖励 R_arrival = 40, (2) 动态碰撞惩罚 r_crash = λ × (-20) × 事故责任比例, (3) 提前终止惩罚 P_early_termination = -20
- **reward_conflict_handling**: weighted-sum（步进奖励各分量加权求和；碰撞惩罚通过责任比例动态调整权重）
- **curriculum_design**: 未提及
- **exploration_strategy**: PPO 默认 on-policy 探索

### 驾驶特化

- **expert_data_source**: none（纯 RL，不使用专家演示数据）
- **simulator_or_real_world**: MetaDrive

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: 未使用标准 driving score 指标
- **route_completion**: 成功率: 交叉路口 73.2%, 环形路口 54.0% (Table 5)
- **collision_rate**: 交叉路口 26.8%, 环形路口 45.6% (Table 5)
- **intervention_rate**: 未提及
- **long_horizon_planning**: 未提及

### 规划特化

- **planning_paradigm**: end-to-end (RL 直接输出控制指令)
- **input_representation**: raw sensor（MetaDrive 默认观测）+ 碰撞图像 (用于离线责任标注)
- **output_representation**: control commands (加速/制动 + 转向)
- **safety_mechanism**: learned constraint（通过责任导向碰撞惩罚间接编码安全约束；惩罚力度与法律责任成正比）
- **interpretability**: language explanation（VLM + RAG 链式推理提供责任归属的可解释推断过程）
- **simulator_or_real_world**: MetaDrive
- **closed_loop_eval**: yes
- **driving_score**: 未使用标准 driving score 指标
- **route_completion**: 成功率: 交叉路口 73.2%, 环形路口 54.0% (Table 5)
- **collision_rate**: 交叉路口 26.8%, 环形路口 45.6% (Table 5)

### 世界模型特化

- **model_type**: 不适用（非世界模型论文）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用
- **controllability**: 不适用
- **downstream_use**: 不适用
- **fidelity_metrics**: 不适用
- **architecture**: 不适用
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: 不适用（纯 RL 方法）
- **expert_data_source**: none（纯 RL，不使用专家演示数据）
- **distribution_shift_handling**: 不适用
- **temporal_modeling**: 未提及

### Reward 设计深度

- **reward_type**: hybrid（rule-based 步进奖励 + VLM-evaluated 责任推断 + LLM-generated 碰撞惩罚）
- **reward_granularity**: semi-sparse（步进奖励 dense + 碰撞/到达奖励 sparse）
- **reward_aggregation**: weighted-sum（步进分量加权求和 + 终止条件奖励）
- **reward_source**: hand-crafted + VLM-feedback（步进奖励手工设计；碰撞惩罚通过 VLM+RAG 自动推断责任比例后动态生成）
- **reward_space**: observation-space + language-space（步进奖励基于观测空间；责任推断通过语言空间的知识图谱检索和 LLM 推理）
- **reward_automation_level**: semi-auto（步进奖励手工设计；碰撞惩罚通过 TRKG+VLM+RAG 自动推断责任后生成；ViT 分类器替代 VLM 实现运行时自动化）
- **reward_robustness**: reward-hacking-mitigation（通过交通法规知识图谱约束责任推断，减少 VLM 幻觉；RAG 方法准确率 79.21% 显著优于 GPT-4o 直接推断 63.37%）

### 基础模型相关

- **foundation_model_role**: reward-evaluator（GPT-4o 用于分析碰撞场景并推断责任归属，生成动态碰撞惩罚）
- **foundation_model_used**: GPT-4o
- **vlm_inference_mode**: offline-annotation（GPT-4o 在数据标注阶段使用；运行时由 ViT 分类器替代以降低 API 成本）

### 其他信息

- **expert_data_source_il**: 不适用

### 参考来源

- https://arxiv.org/abs/2505.24317
- https://arxiv.org/html/2505.24317v1


---

## 33. SafeDreamer: Safe Reinforcement Learning with World Models {#safedreamer}

### 论文基本信息

- **title**: SafeDreamer: Safe Reinforcement Learning with World Models
- **authors**:   - Weidong Huang
  - Jiaming Ji
  - Borong Zhang
  - Chunhe Xia
  - Yaodong Yang
- **year**: 2024
- **venue**: ICLR 2024
- **venue_tier**: tier_1
- **arxiv_id**: 2307.07176
- **url**: https://openreview.net/forum?id=tsE5HLYtYg
- **code_repo**: https://github.com/PKU-Alignment/SafeDreamer
- **project_page**: https://sites.google.com/view/safedreamer

### 研究定位

- **problem_type**: 方法论文
- **task**: 安全强化学习（Safe RL），涵盖导航（Goal）、按钮交互（Button）、推箱子（Push）等连续控制任务
- **key_contribution**: 首次将 Lagrangian 约束方法融入世界模型（DreamerV3）的规划过程，提出三种变体（OSRP / OSRP-Lag / BSRP-Lag），在 Safety-Gymnasium 视觉任务上首次实现近零 cost 性能，同时维持与无约束 DreamerV3 相当的 reward 水平。
- **research_question**: 如何在世界模型框架中有效融合安全约束，使得 Safe RL 算法在视觉观测任务上既能满足安全性（近零 cost）又能保持高任务奖励？

### 方法概述

- **learning_paradigm**: RL
- **modality**: camera（视觉任务）/ 低维向量（vector 任务）
- **method_summary**: SafeDreamer 基于 DreamerV3 框架，核心创新在于将 Lagrangian 方法引入世界模型的规划流程。世界模型使用 RSSM（GRU 循环 + 离散 VAE 潜变量）学习环境动态，并额外训练独立的 cost 解码器 C_ϕ 和 cost 值函数 V_ψc。提出三种变体：(1) OSRP 使用约束交叉熵方法（CCEM）在线规划，对采样轨迹执行硬安全约束过滤后最大化 reward；(2) OSRP-Lag 在 OSRP 基础上引入 PID-Lagrangian 乘子动态调节 reward-cost 权衡；(3) BSRP-Lag 使用增广 Lagrangian 方法在后台通过想象 rollout（T=15 步）离线训练安全 actor，避免在线规划的时间开销。训练 2M 环境步数，单块 3090Ti GPU 即可完成。

### 评估与结果

- **dataset**: Safety-Gymnasium（PKU-Alignment 团队发布的 SafeRL 基准环境，NeurIPS 2023）
- **metrics**: reward（任务奖励）和 cost（安全代价）两个主要指标。SafeDreamer BSRP-Lag 相比 LAMBDA 基线实现 94.3% 的 cost 降低（论文 Figure 3），在 SafetyPointGoal1 等任务上达到近零 cost 同时 reward 与无约束 DreamerV3 相当。具体评估 5 个视觉任务和 2 个低维任务，使用 cost rate ρ_c = (∑c_t)/T 跟踪训练全程安全性。（来源：论文 Figure 3, Section 5）
- **baselines**:   - PPO-Lag
  - TRPO-Lag
  - CPO
  - Sauté PPO
  - Sauté TRPO
  - Safe SLAC
  - LAMBDA
  - MBPPO-Lag
  - DreamerV3（无约束基线）
  - MPC:sim（使用真实模拟器的 CCEM）

### 可复现性

- **code_available**: yes
- **limitations**: 1. 每个任务独立训练，跨任务迁移成本高；2. OSRP 在线规划的时间开销限制了实时部署可行性；3. 有限规划视野（finite horizon）导致局部最优和潜在不安全解；4. 世界模型的预测误差在复杂场景下阻碍真正零 cost 的实现；5. OSRP 在需要精巧操控策略的场景中轨迹搜索能力不足。（来源：论文 Section 6 Limitations）

### RL 方法特化

- **rl_paradigm**: model-based RL / safe RL
- **policy_type**: actor-critic（BSRP-Lag 变体训练安全 actor）+ 在线规划（OSRP/OSRP-Lag 变体使用 CCEM）
- **reward_design**: multi-objective（reward 和 cost 分离建模）
- **reward_components**: reward（任务目标导航奖励）和 cost（安全代价，与障碍物碰撞、违规等）两个独立信号，分别由独立解码器 R_ϕ 和 C_ϕ 预测，使用独立值函数 V_ψr 和 V_ψc 估计
- **reward_conflict_handling**: Lagrangian 约束优化：将安全约束 CMDP 转化为无约束对偶问题 max_π min_{λ≥0} J^R(π) - λ(J^C(π) - b)。OSRP 使用硬约束过滤（安全轨迹集 |A_s| 阈值判断）；OSRP-Lag 使用 PID-Lagrangian 动态调节乘子 λ_p；BSRP-Lag 使用增广 Lagrangian 惩罚项 Ψ(C^λ, λ_p, μ)。当安全轨迹不足时优先最小化 cost，充足时切换为最大化 reward。（来源：论文 Section 3, Algorithm 1）
- **curriculum_design**: 未提及
- **exploration_strategy**: OSRP 从高斯分布和 reward-driven actor 双重采样轨迹，CCEM 跨迭代精炼采样分布；BSRP-Lag actor 损失中包含熵正则项 η*H[π_θ] 鼓励探索

### 驾驶特化

- **action_space**: 连续控制（Safety-Gymnasium 环境的连续动作空间）
- **observation_space**: 视觉任务：图像观测 o_t，经 VAE 编码为离散潜变量 z_t；低维任务：向量观测。模型状态 s_t = {h_t, z_t}（GRU 隐状态 + 潜变量拼接）
- **expert_data_source**: none
- **simulator_or_real_world**: Safety-Gymnasium（仿真环境）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **long_horizon_planning**: 未提及（非驾驶任务）

### 规划特化

- **planning_paradigm**: end-to-end（世界模型内部规划）
- **input_representation**: raw sensor（图像）/ 低维向量，经 RSSM 编码为 latent
- **output_representation**: control commands（连续控制动作）
- **action_space**: 连续控制（Safety-Gymnasium 环境的连续动作空间）
- **safety_mechanism**: learned constraint（Lagrangian 约束优化 + cost 值函数 + 硬安全过滤）
- **interpretability**: intermediate representation（RSSM 潜空间状态 + cost/reward 解码器可分别可视化）
- **simulator_or_real_world**: Safety-Gymnasium（仿真环境）
- **closed_loop_eval**: yes

### 世界模型特化

- **model_type**: latent dynamics
- **generation_modality**: latent
- **conditioning**: action-conditioned
- **rollout_horizon**: H=15 步想象 rollout（BSRP-Lag）；OSRP 的规划视野 H 可调
- **controllability**: action（通过动作条件生成潜空间轨迹）
- **downstream_use**: RL training（在潜空间中训练安全 actor 和进行在线规划）
- **fidelity_metrics**: 世界模型通过重建损失（观测解码器）、reward/cost 预测损失、KL 散度损失训练；未报告 FID/FVD 等生成质量指标
- **architecture**: RSSM（GRU 循环模型 + 离散 VAE 编码器/解码器 + reward 解码器 + cost 解码器）
- **temporal_consistency**: yes（GRU 循环状态 h_t 维持时序一致性）

### IL 方法特化

- **il_paradigm**: 不适用（纯 RL 方法）
- **expert_data_source**: none
- **distribution_shift_handling**: 不适用
- **policy_architecture**: MLP（actor 和 critic 均为 MLP 网络，在 RSSM 潜空间状态上操作）
- **temporal_modeling**: GRU 循环模型（RSSM 的序列模型组件）

### Reward 设计深度

- **reward_type**: rule-based（Safety-Gymnasium 环境内置的 reward 和 cost 信号）
- **reward_granularity**: dense（每步都有 reward 和 cost 信号）
- **reward_aggregation**: constrained（reward 最大化受 cost 约束限制，通过 Lagrangian 对偶方法聚合）
- **reward_source**: hand-crafted（Safety-Gymnasium 环境定义的 reward 和 cost 函数）
- **reward_space**: observation-space（基于环境状态计算）
- **reward_automation_level**: fully-manual（使用环境预定义的 reward/cost）
- **reward_robustness**: reward-hacking-mitigation（通过 cost 约束防止 agent 以牺牲安全性换取高 reward；Lagrangian 乘子动态调整防止约束松弛）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 参考来源

- https://arxiv.org/abs/2307.07176
- https://arxiv.org/html/2307.07176
- https://openreview.net/forum?id=tsE5HLYtYg
- https://github.com/PKU-Alignment/SafeDreamer
- https://sites.google.com/view/safedreamer
- https://proceedings.iclr.cc/paper_files/paper/2024/file/ece182f93af26c64187ba3f7dfd4309a-Paper-Conference.pdf


---

## 34. Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2) {#think2drive}

### 论文基本信息

- **title**: Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)
- **authors**:   - Qifeng Li
  - Xiaosong Jia
  - Shaobo Wang
  - Junchi Yan
- **year**: 2024
- **venue**: ECCV 2024
- **venue_tier**: tier_1
- **arxiv_id**: 2402.16720
- **doi**: 10.1007/978-3-031-72995-9_9
- **url**: https://arxiv.org/abs/2402.16720
- **code_repo**: https://github.com/Thinklab-SJTU/CornerCaseRepo
- **project_page**: https://thinklab-sjtu.github.io/CornerCaseRepo/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（urban driving），覆盖 CARLA v2 的 39 种交互场景（施工区、变道、让行、紧急制动等）
- **key_contribution**: 首个用于自动驾驶的 model-based RL 方法，基于 DreamerV3 在潜空间中进行 '思考'（想象 rollout），将世界模型作为神经模拟器训练规划器。在 CARLA v2 上首次实现 100% 路线完成率，仅需单张 A6000 GPU 训练 3 天即达到专家水平。同时提出 CornerCase-Repository 场景化评估基准和加权驾驶分数（WDS）新指标。
- **research_question**: 如何利用 model-based RL 在潜空间中高效训练自动驾驶规划器，以应对 CARLA v2 中 39 种复杂交互场景的挑战？

### 方法概述

- **learning_paradigm**: RL
- **modality**: multi-modal（BEV 语义分割图 + 速度/控制等向量信息；使用特权信息包括包围盒、高精地图、交通灯状态）
- **method_summary**: Think2Drive 采用 model-based RL 架构，核心包含两个模块：(1) 世界模型基于 RSSM（GRU 循环 + 离散随机变量），在低维潜空间中学习环境转移、奖励和终止预测，作为神经模拟器替代 CARLA 仿真器进行并行张量运算（数百条 rollout vs 串行仿真器）；(2) 规划器使用 actor-critic 框架在潜空间中训练，critic 使用 symlog loss + bucket 排序 + two-hot 编码。提出 7 项关键技术（Bricks）：随机规划器重置逃逸局部最优、自动场景生成器增加覆盖、终止优先采样捕获有价值转移、转向代价函数稳定控制、课程学习从简单到复杂、递增训练比率（规划器:世界模型 = 4:1）、异步 CARLA 封装器减少重置时间。

### 评估与结果

- **dataset**: CARLA v2 Leaderboard（官方路线 7-10km，每条约 60 个场景）+ CornerCaseRepo（自定义基准：1600 条训练路线 + 390 条测试路线，每条 <300m，覆盖 39 种场景）+ CARLA v1 Leaderboard
- **metrics**: CornerCaseRepo（论文 Table 1, 3 runs 平均）：Think2Drive 驾驶分数 83.8±1，加权驾驶分数 WDS 89.0±0.2，路线完成率 99.6±0.1%，违规惩罚 0.84±0.01。CARLA v2 Leaderboard（论文 Table 3）：驾驶分数 56.8，WDS 91.7，路线完成率 98.6%。CARLA v1 Leaderboard：驾驶分数 90.2，完成率 99.7%。对比 Roach 基线：CornerCaseRepo 驾驶分数 57.5±9，完成率 96.4±1.1%。
- **baselines**:   - Roach（model-free RL, PPO-based）
  - TCP（端到端模仿学习，使用原始传感器）
  - PPO Expert（直接 model-free RL）
  - PDM-lite（基于规则的规划器，后发表）

### 可复现性

- **code_available**: partial（CornerCaseRepo 评估代码开源，Bench2Drive/Bench2DriveZoo 提供基于 Think2Drive 教师模型的学生模型训练代码，但 Think2Drive 核心训练代码未完全开源）
- **limitations**: 1. 不同场景的矛盾策略需求导致策略退化（通过随机重置缓解）；2. 稀疏路线中长尾分布的 corner case 覆盖不足（通过自动场景生成器缓解）；3. 有价值转移的非均匀分布（通过终止优先采样缓解）；4. 直线道路上的转向抖动（通过转向代价函数缓解）；5. 场景难度差异导致局部最优（通过课程学习缓解）；6. 世界模型与规划器训练比率相等时收敛缓慢（通过递增比率缓解）；7. CARLA 重置时间过长（>40 秒，通过异步封装器缓解）。（来源：论文 Section 3, 7 Bricks）

### RL 方法特化

- **rl_paradigm**: model-based RL
- **policy_type**: actor-critic（actor 在潜空间中输出动作，critic 使用 symlog 分布式值函数）
- **reward_design**: 手工设计（多分量加权和）
- **reward_components**: r = r_speed（基于周围物体距离/类型的速度奖励）+ α_tr × r_travel（路线进度奖励）+ α_de × p_deviation（偏离惩罚，归一化至最大偏离阈值）+ α_st × c_steer（转向代价，连续帧转向差异惩罚）
- **reward_conflict_handling**: weighted-sum（各分量通过权重系数 α_tr、α_de、α_st 加权求和）+ 课程学习（先简单车道跟随后复杂场景，隐式缓解多目标冲突）
- **curriculum_design**: 先在简单车道跟随和基本转弯场景上预热训练，再过渡到复杂交互场景训练（Brick 5: Curriculum Learning）
- **exploration_strategy**: 随机规划器重置（Brick 1: 训练中期随机重初始化规划器参数同时保留世界模型，强制重新探索以逃逸局部最优）+ 自动场景生成器增加场景多样性覆盖

### 驾驶特化

- **action_space**: 离散（30 个离散动作，组合 throttle {0, 0.3, 0.7} × brake {0, 0.1-1.0} × steer {-1 到 1} 的离散化，论文 Table 6）
- **observation_space**: BEV 语义分割（128×128 像素，C=34 通道：静态 C_s=1 道路/路线/车道/标线 + 动态 C_d=4 车辆/行人/紧急车/障碍物）+ 4 帧时序历史掩码（时间步 [-16, -11, -6, -1]）+ 向量输入（速度、控制动作、自车相对高度）
- **expert_data_source**: none
- **simulator_or_real_world**: CARLA（v1 和 v2 Leaderboard）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: CornerCaseRepo: 83.8±1（论文 Table 1）；CARLA v2: 56.8（论文 Table 3）；CARLA v1: 90.2
- **route_completion**: CornerCaseRepo: 99.6±0.1%（论文 Table 1）；CARLA v2: 98.6%（论文 Table 3）；CARLA v1: 99.7%
- **collision_rate**: CornerCaseRepo: 碰撞行人 0.16±0.01，碰撞车辆 1.2±0.5（论文 Table 1）
- **long_horizon_planning**: yes（世界模型 15 步想象 rollout + 长路线 7-10km 的端到端规划）

### 规划特化

- **planning_paradigm**: end-to-end（世界模型潜空间内直接输出控制命令）
- **input_representation**: BEV（语义分割 + 时序历史掩码）+ 向量化场景信息
- **output_representation**: control commands（油门、转向、刹车的离散化控制命令）
- **action_space**: 离散（30 个离散动作，组合 throttle {0, 0.3, 0.7} × brake {0, 0.1-1.0} × steer {-1 到 1} 的离散化，论文 Table 6）
- **safety_mechanism**: none（无显式安全机制，依赖 reward 中的偏离惩罚和碰撞终止信号隐式约束安全性）
- **interpretability**: intermediate representation（BEV 语义分割的编码器-解码器架构可重建可解释的 BEV 表示）
- **simulator_or_real_world**: CARLA（v1 和 v2 Leaderboard）
- **closed_loop_eval**: yes
- **driving_score**: CornerCaseRepo: 83.8±1（论文 Table 1）；CARLA v2: 56.8（论文 Table 3）；CARLA v1: 90.2
- **route_completion**: CornerCaseRepo: 99.6±0.1%（论文 Table 1）；CARLA v2: 98.6%（论文 Table 3）；CARLA v1: 99.7%
- **collision_rate**: CornerCaseRepo: 碰撞行人 0.16±0.01，碰撞车辆 1.2±0.5（论文 Table 1）

### 世界模型特化

- **model_type**: latent dynamics
- **generation_modality**: latent（+ BEV 解码器可重建 BEV 语义分割）
- **conditioning**: action-conditioned
- **rollout_horizon**: T=15 步想象 rollout，超出部分由 critic 估计剩余回报
- **controllability**: action（通过离散动作条件生成潜空间轨迹）
- **downstream_use**: RL training（作为神经模拟器训练规划器）+ data augmentation（后续 Bench2Drive 使用 Think2Drive 收集 200 万帧标注训练数据）
- **fidelity_metrics**: 世界模型通过预测损失（观测重建 + 奖励预测 + 终止预测）和 KL 散度损失训练，使用 free bits 技术（max(1, KL)）防止 KL 坍塌；未报告 FID/FVD 等生成质量指标
- **architecture**: RSSM（GRU 循环单元 512 维 + 离散随机变量 VAE 编码器/解码器 + CNN 96 倍率 + 5 层 MLP 512 维隐藏单元，总参数量 104M）
- **temporal_consistency**: yes（GRU 循环状态 h_t 维持时序一致性 + 4 帧时序历史掩码提供时序上下文）

### IL 方法特化

- **il_paradigm**: 不适用（纯 RL 方法）
- **expert_data_source**: none
- **distribution_shift_handling**: 不适用
- **policy_architecture**: MLP（actor 和 critic 均为 5 层 MLP，在 RSSM 潜空间状态上操作；critic 输出 softmax 分布用于 symlog 分桶估计）
- **temporal_modeling**: GRU 循环模型（RSSM 序列模型）+ 4 帧 BEV 时序掩码（时间步 [-16, -11, -6, -1]）

### Reward 设计深度

- **reward_type**: rule-based（手工设计的多分量奖励函数）
- **reward_granularity**: dense（每步计算速度奖励、进度奖励、偏离惩罚和转向代价）
- **reward_aggregation**: weighted-sum（r = r_speed + α_tr × r_travel + α_de × p_deviation + α_st × c_steer）
- **reward_source**: hand-crafted（基于 CARLA 仿真器提供的特权信息手工设计）
- **reward_space**: observation-space（基于 BEV 场景状态和车辆状态计算）
- **reward_automation_level**: fully-manual（所有奖励分量和权重均为人工设计）
- **reward_robustness**: reward-hacking-mitigation（symlog loss 处理奖励值范围差异大的问题，防止 critic 过拟合极端奖励值；课程学习防止过早优化复杂场景的奖励信号）

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 参考来源

- https://arxiv.org/abs/2402.16720
- https://arxiv.org/html/2402.16720
- https://thinklab-sjtu.github.io/CornerCaseRepo/
- https://dl.acm.org/doi/10.1007/978-3-031-72995-9_9
- https://github.com/Thinklab-SJTU/CornerCaseRepo
- https://github.com/Thinklab-SJTU/Bench2Drive
- https://github.com/Thinklab-SJTU/Bench2DriveZoo


---

## 35. V-Max: A Reinforcement Learning Framework for Autonomous Driving {#v-max}

### 论文基本信息

- **title**: V-Max: A Reinforcement Learning Framework for Autonomous Driving
- **authors**: Valentin Charraut, Waël Doulazmi, Thomas Tournaire, Thibault Buhet
- **year**: 2025
- **venue**: RLC 2025 (Reinforcement Learning Conference) / Reinforcement Learning Journal, vol. 6, pp. 2427-2451
- **arxiv_id**: 2503.08388
- **url**: https://arxiv.org/abs/2503.08388
- **code_repo**: https://github.com/valeoai/v-max
- **project_page**: https://rlj.cs.umass.edu/2025/papers/Paper295.html

### 研究定位

- **problem_type**: 系统论文 (研究框架)
- **task**: 自动驾驶运动规划 (autonomous driving motion planning)
- **key_contribution**: 构建首个基于 Waymax 的开放 RL 研究框架 V-Max，集成观测/奖励函数、多种 transformer 编码器、完整训练流水线（SAC/PPO/BC），并通过 ScenarioMax 实现跨数据集（WOMD/nuPlan/Argoverse 2）的统一加速仿真；引入对抗评估机制，证明 RL 策略在对抗场景中显著优于规则方法。
- **research_question**: 如何构建一个全面的、可扩展的 RL 研究框架，使强化学习在自动驾驶中变得实用，并系统地研究网络架构、观测函数、训练数据和奖励塑形对 RL 性能的影响？

### 方法概述

- **learning_paradigm**: RL / IL / hybrid
- **modality**: multi-modal（vectorized scene: 轨迹特征 + 路网特征 + 信号灯特征 + 路径目标特征）
- **method_summary**: V-Max 是基于 Waymax 的即插即用扩展框架，全部使用 JAX 实现，使训练和仿真在同一计算图中运行。框架提供分层奖励函数（safety → navigation → behavior 三层递进），多种 transformer 编码器（Latent-Query, LQH, MTR, Wayformer, MLP），以及 SAC/PPO/BC 训练流水线。通过 ScenarioMax 将 WOMD/nuPlan/Argoverse 2 转换为统一 TfRecord 格式，并重新实现 nuPlan 评测指标。支持多智能体控制和基于 ReGentS 的对抗评估。

### 评估与结果

- **dataset**: WOMD (Waymo Open Motion Dataset); nuPlan; Argoverse 2（通过 ScenarioMax 统一格式）
- **metrics**: 标准评估 (WOMD Valid, Table 5): SAC 准确率 97.86%, 碰撞率 0.89, 离路率 0.65, 进度 170.85, V-Max score 0.892; 编码器对比 (Table 2): LQ 97.45±0.22% (最优); 奖励对比 (Table 3): Navigation 97.45%, Behavior 97.25%, Safety-only 96.73%; 跨数据集 (Table 4): WOMD→nuPlan 87.73%; 对抗评估 (Table 7 ReGentS): SAC 76% vs PDM 53% vs IDM 43%
- **baselines**: IDM (智能驾驶员模型, 规则), PDM (规则规划器), BC (Wayformer 编码器), BC+SAC (混合), PPO, Expert 轨迹 (上界)

### 可复现性

- **code_available**: yes
- **limitations**: RL 策略在舒适性指标上表现较差 (18.69 vs 专家 96.92)；非反应式评估在智能体偏离专家行为时不够真实；驾驶难度呈长尾分布，当前 benchmark 对所有场景取平均；MARL 功能有限；SDC 路径重建不完美，wrapper 方式存在潜在错误

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: SAC (主要) / PPO / actor-critic
- **reward_design**: 手工设计 (分层结构化)
- **reward_components**: 三层递进奖励：(1) Safety: -碰撞 -离路 -闯红灯；(2) Navigation: safety + 0.2×进度奖励 - 0.2×偏离路线惩罚；(3) Behavior: navigation + 0.2×舒适性 - 0.1×超速惩罚
- **reward_conflict_handling**: decomposed（分层递进设计：safety → navigation → behavior，每层在前层基础上叠加新分量，通过网格搜索确定权重）
- **curriculum_design**: 未提及显式课程学习
- **exploration_strategy**: SAC 的最大熵探索 (entropy coefficient α=0.2); PPO 的 on-policy 探索

### 驾驶特化

- **action_space**: 连续 (加速度 + 转向角，通过自行车动力学模型执行，10 Hz 控制频率，9 秒场景)
- **observation_space**: vectorized（最近 16 个物体含路点/速度/偏航/尺寸；200 个路网元素（50m 前/5m 后/20m 侧）；5 个最近信号灯含状态；10 条重建 SDC 路径）
- **expert_data_source**: WOMD 专家轨迹（用于 BC 基线和评测参考）
- **simulator_or_real_world**: Waymax（硬件加速仿真器）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **driving_score**: V-Max score (自定义综合指标): SAC 0.892 (Table 5); Expert 0.945
- **route_completion**: SAC 进度分数 170.85 (Table 5); 准确率（场景完成率）97.86%
- **collision_rate**: SAC 碰撞率 0.89 (Table 5); 对抗评估 at-fault 碰撞: vs IDM 1.8, vs PDM 0.1 (Table 6)
- **intervention_rate**: 未提及
- **long_horizon_planning**: 未提及（场景长度为 9 秒）

### 规划特化

- **planning_paradigm**: end-to-end (RL 直接输出控制指令)
- **input_representation**: vectorized scene（轨迹 + 路网 + 信号灯 + 路径目标的向量化表示）
- **output_representation**: control commands (加速度 + 转向角)
- **action_space**: 连续 (加速度 + 转向角，通过自行车动力学模型执行，10 Hz 控制频率，9 秒场景)
- **safety_mechanism**: rule-based fallback（奖励函数中包含安全惩罚项；对抗评估检测安全性；但无显式安全护盾）
- **interpretability**: none（未提供可解释性机制）
- **simulator_or_real_world**: Waymax（硬件加速仿真器）
- **closed_loop_eval**: yes
- **driving_score**: V-Max score (自定义综合指标): SAC 0.892 (Table 5); Expert 0.945
- **route_completion**: SAC 进度分数 170.85 (Table 5); 准确率（场景完成率）97.86%
- **collision_rate**: SAC 碰撞率 0.89 (Table 5); 对抗评估 at-fault 碰撞: vs IDM 1.8, vs PDM 0.1 (Table 6)

### 世界模型特化

- **model_type**: 不适用（非世界模型论文）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用
- **controllability**: 不适用
- **downstream_use**: 不适用
- **fidelity_metrics**: 不适用
- **architecture**: 不适用
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: BC（作为框架支持的基线之一）
- **expert_data_source**: WOMD 专家轨迹（用于 BC 基线和评测参考）
- **distribution_shift_handling**: 不适用（RL 为主方法；BC 仅作基线对比）
- **policy_architecture**: Transformer（Latent-Query 编码器最优, 97.45%；另支持 MTR, Wayformer, MLP）
- **temporal_modeling**: 轨迹特征包含 1-5 步时序历史

### Reward 设计深度

- **reward_type**: rule-based
- **reward_granularity**: dense（每步计算分层奖励）
- **reward_aggregation**: weighted-sum（分层加权: 各层指标函数乘以权重后求和）
- **reward_source**: hand-crafted（人工设计分层奖励结构 + 网格搜索权重）
- **reward_space**: observation-space
- **reward_automation_level**: semi-auto（奖励结构人工设计，权重通过网格搜索自动确定）
- **reward_robustness**: 未明确讨论 reward hacking; 论文指出 RL 策略在舒适性上的 reward 优化不足

### 基础模型相关

- **foundation_model_role**: none
- **foundation_model_used**: none
- **vlm_inference_mode**: none

### 其他信息

- **expert_data_source_il**: WOMD 专家轨迹日志

### 参考来源

- https://arxiv.org/abs/2503.08388
- https://arxiv.org/html/2503.08388v3
- https://github.com/valeoai/v-max
- https://rlj.cs.umass.edu/2025/papers/Paper295.html
- https://rlj.cs.umass.edu/2025/papers/RLJ_RLC_2025_295.pdf


---

## 36. VLM-SAFE: Vision-Language Model-Guided Safety-Aware Reinforcement Learning with World Models for Autonomous Driving {#vl-safe}

### 论文基本信息

- **title**: VLM-SAFE: Vision-Language Model-Guided Safety-Aware Reinforcement Learning with World Models for Autonomous Driving
- **authors**:   - Yansong Qu
  - Zilin Huang
  - Zihao Sheng
  - Jiancong Chen
  - Yue Leng
  - Samuel Labi
  - Sikai Chen
- **year**: 2025
- **venue**: arXiv
- **venue_tier**: tier_4
- **arxiv_id**: 2505.16377
- **url**: https://arxiv.org/abs/2505.16377
- **code_repo**: https://github.com/ys-qu/vlm-safe
- **project_page**: https://ys-qu.github.io/vlsafe-website/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（含四车道直行、左转、导航、右转等场景）
- **key_contribution**: 首个将 VLM 引导的语义安全信号与世界模型结合的离线安全 RL 框架，提出 observe-imagine-evaluate-act 认知循环：CLIP 为每个状态生成安全评分，DreamerV3 世界模型在想象回合中预测安全分数，安全感知的 actor-critic 在高安全分时优化奖励、低安全分时最小化代价。
- **research_question**: 如何在离线安全 RL 中引入视觉-语言模型的语义安全理解，使自动驾驶策略在不进行真实环境交互的情况下同时实现高性能与高安全性？

### 方法概述

- **learning_paradigm**: offline RL + 世界模型（model-based）
- **modality**: camera（BEV 图像） + language（安全文本提示）
- **method_summary**: VLM-SAFE 遵循 observe-imagine-evaluate-act 的人类认知循环。首先，利用预训练 CLIP 模型计算 BEV 观测图像与安全文本提示（如 'the ego vehicle is driving safely with no car accidents'）之间的余弦相似度，生成每个状态的安全评分。然后将安全评分标注到离线数据集中，训练改进版 DreamerV3 世界模型，使其能在想象回合中同时预测奖励、代价和安全分数。最后，基于安全评分的策略加权机制进行 actor-critic 学习：安全分高时优先最大化奖励（w = ĥ_p(s)·exp(β₁A_r(s,a))），安全分低时优先最小化代价（(1-ĥ_p(s))·exp(-β₂A_c(s,a))），并通过拉格朗日乘子处理代价约束。

### 评估与结果

- **dataset**: CarDreamer 平台（基于 CARLA）生成的离线驾驶数据集
- **metrics**: Return（累计奖励）、Cost（累计代价）、CR（碰撞率）、TCF（交通冲突频率）、DCF（危险冲突频率）、CS（碰撞严重度）。VLM-SAFE 在大部分任务上取得最优的 Return-Cost 平衡：相比激进型 baseline（高 Return 但高 Cost/CR），VLM-SAFE 显著降低安全指标；相比保守型 baseline（低 Cost 但极低速度），VLM-SAFE 维持合理机动性。消融实验表明完整模型优于去除 VLM 引导（VL-SAFE-NC）和去除代价约束（VL-SAFE-NCNL）的变体。更大的 CLIP 模型（bigG）在复杂场景中表现更优。[来源: themoonlight.io 文献综述]
- **baselines**:   - PPO（在线 RL）
  - SAC（在线 RL）
  - DQN（在线 RL）
  - BC（离线 RL）
  - CQL（离线 RL）
  - IQL（离线 RL）
  - DreamerV3（世界模型）
  - FSOP（世界模型安全 RL）

### 可复现性

- **code_available**: partial
- **limitations**: 1. 目前仅在 CarDreamer/CARLA 仿真环境中验证，尚未在真实世界数据集上测试；2. 代码仓库为占位状态，标注'代码将在论文接收后公开'；3. CLIP 安全评分依赖于文本提示的设计，不同提示可能影响安全引导效果；4. 离线数据集的多样性和质量直接影响世界模型的想象准确性。

### RL 方法特化

- **rl_paradigm**: offline RL + model-based RL（世界模型想象训练）
- **policy_type**: actor-critic（安全感知加权策略）
- **reward_design**: 混合：世界模型预测的环境奖励 + VLM 引导的安全约束代价
- **reward_components**: 环境奖励（driving reward）和安全代价（cost），两者通过安全评分动态加权：安全分高时侧重奖励最大化，安全分低时侧重代价最小化
- **reward_conflict_handling**: 安全评分加权 + 拉格朗日约束：通过 VLM 安全分 ĥ_p(s) 动态调节奖励优势函数 A_r 和代价优势函数 A_c 的权重，同时用拉格朗日乘子 λ_p 和 μ_k 处理代价约束上限
- **curriculum_design**: 未提及
- **exploration_strategy**: 离线学习，无在线探索（通过世界模型想象回合进行隐式探索）

### 驾驶特化

- **observation_space**: BEV 图像（供 CLIP 安全评分和世界模型编码）+ latent（DreamerV3 隐状态）
- **simulator_or_real_world**: CarDreamer（基于 CARLA）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **long_horizon_planning**: yes（世界模型支持多步想象回合）

### 规划特化

- **planning_paradigm**: end-to-end（世界模型想象 + 安全感知策略直接输出动作）
- **input_representation**: BEV 图像 + latent 状态
- **safety_mechanism**: learned constraint（VLM 安全评分 + 拉格朗日代价约束 + 双重优势函数加权）
- **interpretability**: language explanation（VLM 安全评分提供语义级安全理解）+ intermediate representation（世界模型想象的 BEV 图像）
- **simulator_or_real_world**: CarDreamer（基于 CARLA）
- **closed_loop_eval**: yes

### 世界模型特化

- **model_type**: latent dynamics（改进版 DreamerV3）
- **generation_modality**: BEV + latent
- **conditioning**: action-conditioned（动作条件下的状态转移预测）
- **controllability**: trajectory（通过安全评分引导想象轨迹的安全性）
- **downstream_use**: RL training（离线安全策略学习）
- **architecture**: DreamerV3 改进版：包含观测编码器 q_θ(z|h,x)、动态预测器 p_θ(z'|h)、序列模型 f_θ(h,z,a)、解码器 p_θ(x|h,z)、以及奖励/代价/安全分数预测头
- **temporal_consistency**: yes（序列模型 f_θ 维护隐状态跨时间步一致性）

### IL 方法特化

- **il_paradigm**: BC（作为 baseline 之一，非本文方法）
- **distribution_shift_handling**: 世界模型想象回合隐式缓解分布偏移
- **temporal_modeling**: RNN / GRU（DreamerV3 序列模型 f_θ）

### Reward 设计深度

- **reward_type**: VLM-evaluated + world-model-predicted
- **reward_granularity**: dense（每步安全评分）
- **reward_aggregation**: constrained（拉格朗日乘子约束 + 安全分加权）
- **reward_source**: VLM-feedback（CLIP 余弦相似度安全评分）
- **reward_space**: language-space（CLIP 文本-图像对齐空间）
- **reward_automation_level**: semi-auto（安全文本提示需人工设计，评分计算自动）
- **reward_robustness**: domain-shift（更大 CLIP 模型 bigG 在复杂场景中更鲁棒）

### 基础模型相关

- **foundation_model_role**: safety-teacher（VLM 作为安全评分教师指导世界模型和策略学习）
- **foundation_model_used**: CLIP（测试了多种变体，bigG 表现最佳）
- **vlm_inference_mode**: offline-annotation（离线为数据集标注安全评分，训练时由世界模型预测）

### 其他信息

- **expert_data_source_il**: 离线数据集

### 参考来源

- https://arxiv.org/abs/2505.16377
- https://github.com/ys-qu/vlm-safe
- https://www.themoonlight.io/en/review/vl-safe-vision-language-guided-safety-aware-reinforcement-learning-with-world-models-for-autonomous-driving
- https://ys-qu.github.io/vlsafe-website/


---

## 37. VLM-RL: A Unified Vision Language Models and Reinforcement Learning Framework for Safe Autonomous Driving {#vlm-rl}

### 论文基本信息

- **title**: VLM-RL: A Unified Vision Language Models and Reinforcement Learning Framework for Safe Autonomous Driving
- **authors**:   - Zilin Huang
  - Zihao Sheng
  - Yansong Qu
  - Junwei You
  - Sikai Chen
- **year**: 2025
- **venue**: Transportation Research Part C: Emerging Technologies
- **venue_tier**: tier_2
- **arxiv_id**: 2412.15544
- **url**: https://arxiv.org/abs/2412.15544
- **code_repo**: https://github.com/zihaosheng/VLM-RL
- **project_page**: https://www.huang-zilin.com/VLM-RL-website/

### 研究定位

- **problem_type**: 方法论文
- **task**: 城市自动驾驶（端到端驾驶策略学习）
- **key_contribution**: 提出首个将视觉语言模型（VLM）与强化学习统一用于 CARLA 端到端驾驶策略学习的框架 VLM-RL。核心创新为对比语言目标（CLG）即奖励范式：利用正向和负向语言目标与 CLIP（ViT-bigG-14）的余弦相似度生成语义奖励信号，结合分层奖励合成整合车辆状态信息。通过批处理优化解耦 VLM 推理与 RL 训练循环，实现碰撞率降低 10.5%、路线完成率提升 104.6%。
- **research_question**: 如何利用预训练视觉语言模型生成驾驶奖励信号以替代人工设计的奖励函数，同时保证安全性和对未知场景的泛化能力？

### 方法概述

- **learning_paradigm**: RL
- **modality**: multi-modal（BEV 语义分割图像 + 自车状态 + 导航路点）
- **method_summary**: VLM-RL 使用预训练的 OpenCLIP ViT-bigG-14 模型作为奖励信号来源。核心是对比语言目标（CLG）即奖励范式：定义正向语言目标（'the road is clear with no car accidents'）和负向语言目标（'two cars have collided'），将 BEV 语义分割图像通过视觉编码器映射到共享潜在空间，计算与正/负语言编码的余弦相似度之差作为语义奖励。分层奖励合成分两阶段：Phase I 将语义奖励归一化到 [0,1]（阈值 θ_min=-0.03, θ_max=0.0），Phase II 将归一化语义奖励与车辆状态因子（速度匹配、车道中心偏差、航向角对齐、横向稳定性）相乘得到最终奖励。采用 SAC 算法训练，策略网络包含 6 层 CNN（处理 BEV 图像）+ MLP（处理自车状态和导航路点）+ 拼接后的策略头。批处理优化将 VLM 推理与主 RL 循环解耦：CLG 嵌入在训练开始时一次性计算，BEV 图像奖励通过异步批处理定期更新。

### 评估与结果

- **dataset**: CARLA 仿真器自生成数据（Town 2 训练，Towns 1/3/4/5 泛化测试）
- **metrics**:   - **collision_rate_reduction**: 10.5%（相对最优 baseline）
  - **route_completion_increase**: 104.6%（相对最优 baseline）
  - **average_speed**: 17.4 km/h [uncertain]
  - **collision_speed**: 2.6 km/h [uncertain]
  - **route_completion_score**: 4.4 [uncertain]
  - **source**: 论文 Section 5 实验结果
- **baselines**:   - 标准 SAC（手工设计奖励）
  - PPO（手工设计奖励）
  - LORD（Language-based Opposite Reward Design，仅使用负向语言目标）
  - LLM-RL（LLM 生成奖励函数代码）
  - 仅正向语言目标方法

### 可复现性

- **code_available**: yes
- **limitations**: 依赖 VLM 的零样本语义理解能力（假设 CLIP 能正确判断驾驶场景安全性）；归一化阈值（θ_min=-0.03, θ_max=0.0）为经验设定；车辆状态奖励组件仍需手动指定（虽比完全手工设计奖励更具泛化性）；仅在 CARLA 仿真环境中评测，未进行实车验证。

### RL 方法特化

- **rl_paradigm**: online RL
- **policy_type**: SAC（同时验证 PPO 兼容性）
- **reward_design**: VLM-evaluated + 混合（CLIP 语义评估 + 车辆状态手工因子的分层合成）
- **reward_components**: 语义奖励（CLG 正向-负向余弦相似度差值）、速度匹配因子（r_speed = 1 - |v - v_target|/v_max）、车道中心偏差因子（f_center）、航向角对齐因子（f_angle）、横向稳定性因子（f_stability），最终奖励 r'_t = r_t^task + ρ * r_t^synthesis
- **reward_conflict_handling**: multiplicative（Phase II 中车辆状态因子采用乘法组合：r_synthesis = r_speed * f_center * f_angle * f_stability，确保各约束联合满足无需大量权重调优）
- **curriculum_design**: 无显式课程设计，训练中动态随机生成路线（101 个出生点，A* 路径规划，每 episode 累计 3000m）
- **exploration_strategy**: SAC 自带的最大熵探索（entropy-regularized objective）

### 驾驶特化

- **action_space**: 连续（2D，[-1,1]²）—— 转向角（-1=最大左转, +1=最大右转）+ 油门/刹车（-1=全刹车, +1=全油门）
- **observation_space**: BEV 语义分割图像 + 自车状态（转向角、油门值、车速）+ 未来 15 个导航路点（相对自车坐标系的 (x,y) 坐标）
- **expert_data_source**: none（不使用专家数据，奖励信号完全来自 VLM 语义评估）
- **simulator_or_real_world**: CARLA（0.9.13 版本）

### 驾驶评测指标

- **closed_loop_eval**: yes
- **route_completion**: 4.4 routes/episode [uncertain，来源为项目主页]
- **collision_rate**: 相对 baseline 降低 10.5%（论文 Section 5）
- **long_horizon_planning**: yes（每 episode 规划 3000m 路线，15 路点前瞻约 30m）

### 规划特化

- **planning_paradigm**: end-to-end（传感器到控制的端到端学习）
- **input_representation**: BEV 语义分割 + 自车状态向量 + 导航路点
- **output_representation**: control commands（连续转向 + 油门/刹车）
- **action_space**: 连续（2D，[-1,1]²）—— 转向角（-1=最大左转, +1=最大右转）+ 油门/刹车（-1=全刹车, +1=全油门）
- **safety_mechanism**: VLM 语义奖励隐式引导安全行为（通过负向语言目标'碰撞'的低相似度惩罚），无显式安全约束或回退机制
- **interpretability**: language explanation（正/负语言目标提供可解释的奖励语义）
- **simulator_or_real_world**: CARLA（0.9.13 版本）
- **closed_loop_eval**: yes
- **route_completion**: 4.4 routes/episode [uncertain，来源为项目主页]
- **collision_rate**: 相对 baseline 降低 10.5%（论文 Section 5）

### 世界模型特化

- **model_type**: 不适用（非世界模型论文）
- **generation_modality**: 不适用
- **conditioning**: 不适用
- **rollout_horizon**: 不适用
- **controllability**: 不适用
- **downstream_use**: 不适用
- **fidelity_metrics**: 不适用
- **architecture**: 不适用（策略网络为 6 层 CNN + MLP 混合架构）
- **temporal_consistency**: 不适用

### IL 方法特化

- **il_paradigm**: 不适用（纯 RL 方法）
- **expert_data_source**: none（不使用专家数据，奖励信号完全来自 VLM 语义评估）
- **distribution_shift_handling**: 不适用
- **policy_architecture**: hybrid（6 层 CNN 处理 BEV 语义分割 + MLP 处理自车状态和导航路点 + 拼接后全连接策略头）
- **temporal_modeling**: 无显式时序建模（单帧 BEV 输入）

### Reward 设计深度

- **reward_type**: VLM-evaluated + hybrid（CLIP 语义评估 + 手工状态因子）
- **reward_granularity**: dense（每步计算奖励）
- **reward_aggregation**: multiplicative（车辆状态因子相乘）+ weighted-sum（语义奖励与合成奖励加权求和 r' = r^task + ρ * r^synthesis）
- **reward_source**: VLM-feedback（OpenCLIP ViT-bigG-14 的余弦相似度作为主要奖励信号）
- **reward_space**: latent-space（CLIP 共享嵌入空间中的余弦相似度）
- **reward_automation_level**: semi-auto（语义奖励全自动来自 CLIP，但车辆状态因子的选择和组合仍需人工指定）
- **reward_robustness**: dense-sparse-generalization（CLG 范式在未见场景中泛化良好，无需场景特定调优）

### 基础模型相关

- **foundation_model_role**: reward-evaluator
- **foundation_model_used**: OpenCLIP ViT-bigG-14（预训练于 LAION-2B 数据集，23.2 亿图文对）
- **vlm_inference_mode**: training-only（VLM 仅在训练阶段计算奖励信号，通过批处理异步优化；CLG 嵌入一次性计算后复用）

### 参考来源

- https://arxiv.org/abs/2412.15544
- https://arxiv.org/html/2412.15544v1
- https://github.com/zihaosheng/VLM-RL
- https://www.huang-zilin.com/VLM-RL-website/
- https://www.sciencedirect.com/science/article/abs/pii/S0968090X25003250
