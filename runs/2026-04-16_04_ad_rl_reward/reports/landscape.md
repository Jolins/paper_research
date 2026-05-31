# 论文 方向全景报告

## 1. 研究背景与问题定义

(基于以下统计数据，请补充分析文本)

- 本次调研覆盖论文: 37 篇
- 时间跨度: 2024 - 2026

## 2. 方法分类与演进

### unknown (15 篇)
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )
- **Unknown** ( )

### RL (8 篇)
- **CaRL: Learning Scalable Planning Policies with Simple Rewards** (CoRL 2025 (Conference on Robot Learning) 2025)
  - 发现 PPO 在使用复杂多分量加权奖励时无法随 mini-batch 增大而扩展；提出基于单一路线完成率 (route completion) 的简洁奖励设计，辅以违规乘性惩罚和终止机制；在 CARLA 和 nuPlan 上将 PPO 扩展至 3-5 亿样本规模，达到学习方法的 SOTA。
- **DriveVLM-RL: Neuroscience-Inspired Reinforcement Learning with Vision-Language Models for Safe and Deployable Autonomous Driving** (arXiv preprint 2026)
  - 受神经科学启发，提出双通路架构将 VLM 语义奖励学习分解为静态通路（CLIP 空间安全评估）和动态通路（注意力门控多帧语义风险推理），通过分层奖励合成整合双通路信号。关键创新在于 VLM 组件仅在离线训练阶段使用，部署时完全移除，消除推理延迟。在 CARLA 中对比 13 个 baseline 方法，即使在移除碰撞惩罚的极端设置下，agent 仍通过语义风险推理学会避碰，碰撞率较 VLM-RL 前作降低 69%。
- **LearningFlow: Automated Policy Learning Workflow for Urban Driving with Large Language Models** (arXiv preprint 2025)
  - 提出 LearningFlow 框架，利用多个 LLM agent（GPT-4o）协作自动生成课程序列和奖励函数，替代人工奖励设计。框架包含课程分析/生成 agent 和奖励分析/生成 agent 四个专用 LLM agent，通过记忆模块实现闭环反馈，在 CARLA 仿真器中高密度交通场景下显著提升 RL 训练的成功率和样本效率。
- **Balancing Progress and Safety: A Novel Risk-Aware Objective for RL in Autonomous Driving** (IEEE Intelligent Vehicles Symposium (IV 2025) 2025)
  - 提出层次化、归一化的奖励目标框架，并引入基于二维椭球函数与扩展 RSS（Responsibility-Sensitive Safety）概念的风险感知目标函数，将碰撞前的风险行为也纳入奖励信号。在无信号灯交叉路口场景中碰撞率平均降低 21%。
- **ROAD: Responsibility-Oriented Reward Design for Reinforcement Learning in Autonomous Driving** (arXiv 2025 (预印本) 2025)
  - 提出面向责任归属的奖励设计方法 ROAD：构建交通法规知识图谱 (TRKG)，利用 VLM (GPT-4o) + RAG 自动化责任推断，将事故责任比例动态编码为碰撞惩罚，使 RL 智能体在遵守交通法规的同时降低事故责任比例。
- **SafeDreamer: Safe Reinforcement Learning with World Models** (ICLR 2024 2024)
  - 首次将 Lagrangian 约束方法融入世界模型（DreamerV3）的规划过程，提出三种变体（OSRP / OSRP-Lag / BSRP-Lag），在 Safety-Gymnasium 视觉任务上首次实现近零 cost 性能，同时维持与无约束 DreamerV3 相当的 reward 水平。
- **Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)** (ECCV 2024 2024)
  - 首个用于自动驾驶的 model-based RL 方法，基于 DreamerV3 在潜空间中进行 '思考'（想象 rollout），将世界模型作为神经模拟器训练规划器。在 CARLA v2 上首次实现 100% 路线完成率，仅需单张 A6000 GPU 训练 3 天即达到专家水平。同时提出 CornerCase-Repository 场景化评估基准和加权驾驶分数（WDS）新指标。
- **VLM-RL: A Unified Vision Language Models and Reinforcement Learning Framework for Safe Autonomous Driving** (Transportation Research Part C: Emerging Technologies 2025)
  - 提出首个将视觉语言模型（VLM）与强化学习统一用于 CARLA 端到端驾驶策略学习的框架 VLM-RL。核心创新为对比语言目标（CLG）即奖励范式：利用正向和负向语言目标与 CLIP（ViT-bigG-14）的余弦相似度生成语义奖励信号，结合分层奖励合成整合车辆状态信息。通过批处理优化解耦 VLM 推理与 RL 训练循环，实现碰撞率降低 10.5%、路线完成率提升 104.6%。

### hybrid (2 篇)
- **IRL-DAL: Safe and Adaptive Trajectory Planning for Autonomous Driving via Energy-Guided Diffusion Models** (arXiv 2026 2026)
  - 提出统一 IRL + 扩散模型 + on-policy RL 的四组件框架（混合 IL-IRL-RL 训练 + 扩散安全规划器 DAL + 可学习自适应掩码 LAM + 安全感知经验修正 SAEC），实现安全自适应的自动驾驶轨迹规划。
- **Reward Models in Deep Reinforcement Learning: A Survey** (IJCAI 2025 Survey Track 2025)
  - 提出三维分类框架（来源、机制、学习范式）对深度 RL 中的奖励模型进行系统分类，覆盖从人工设计到 AI 生成的完整奖励建模谱系，并总结了奖励模型的评估方法与未来研究方向。

### RL（在线强化学习） (2 篇)
- **Generating and Evolving Reward Functions for Highway Driving with Large Language Models** (IEEE IV 2025 2025)
  - 提出 LLM 驱动的 reward 函数自动生成与迭代进化框架：LLM 根据驾驶环境代码和任务描述生成初始 reward 函数代码，然后通过 RL 训练 + LLM 反思的迭代循环不断改进。精心设计的 prompt 模板显著提升 LLM 对 Highway-env 的理解。平均成功率比专家手工 reward 高 22%。
- **LORD: Large Models based Opposite Reward Design for Autonomous Driving** (WACV 2025 2025)
  - 提出'反向奖励设计'（Opposite Reward Design）：利用大规模预训练模型（CLIP/S3D/SentenceBERT）通过不期望目标（如'碰撞'）的语言描述进行零样本奖励建模。核心洞察是负面目标（collision）比正面目标（drive safely）更具体、可操作，更容易被预训练模型理解。

### hybrid（IL + RL 混合） (1 篇)
- **CIMRL: Combining IMitation and Reinforcement Learning for Safe Autonomous Driving** (CVPR 2024 Workshop on Data-Driven Autonomous Driving Simulation (DDASD) 2024)
  - 提出基于 Recovery-RL 的约束安全 RL 框架 CIMRL，同时训练任务策略和恢复策略（recovery policy），在安全状态下最大化任务奖励、在危险状态下切换至风险最小化策略。在 Waymax 仿真器上超越纯 RL 和纯 IL 基线，并成功部署到 Nuro 实车自动驾驶车队，是少数实现 sim-to-real 迁移的 IL+RL 混合方法。

### RL（model-based RL + 知识蒸馏） (1 篇)
- **Driving Beyond Privilege: Distilling Dense-Reward Knowledge into Sparse-Reward Policies** (arXiv preprint 2025)
  - 提出 reward-privileged world model distillation 两阶段框架：教师用稠密特权奖励训练 DreamerV3 世界模型，仅将其隐空间动力学蒸馏到学生中，学生从零开始仅用稀疏任务奖励训练策略。解耦了特权信息进入点（教师训练阶段的奖励）与部署策略的优化目标（稀疏任务奖励），避免了行为偏置的继承。

### hybrid（IL 预训练 + IRL 奖励学习 + RL 闭环微调） (1 篇)
- **IRL-VLA: Training an Vision-Language-Action Policy via Reward World Model** (arXiv 2025 2025)
  - 提出三阶段范式：VLA 模仿学习预训练 -> 逆强化学习构建轻量级奖励世界模型（RWM）-> PPO 强化学习闭环微调。通过 IRL 从多样化策略中学习 RWM，绕过高保真传感器仿真的领域差距问题，实现无仿真器的闭环奖励计算。CVPR2025 自动驾驶大挑战赛亚军，NAVSIM v2 端到端驾驶 SOTA。

### RL（结合 EEG 认知信号作为 reward） (1 篇)
- **Neuro-Cognitive Reward Modeling for Human-Centered Autonomous Vehicle Control** (CVPR 2026（IEEE/CVF Conference on Computer Vision and Pattern Recognition，主会议） 2026)
  - 提出基于 EEG 脑电信号的 reward 建模框架：收集 20 名被试在 VR 驾驶模拟器中的 EEG 数据，分析事件相关电位（ERP）响应，训练轻量 CNN 从语义分割图像预测 ERP 强度作为认知 reward 信号，融入 RL 训练循环。推理时无需 EEG 设备，实现了从神经认知信号到视觉模型的知识蒸馏。

### supervised（高斯过程回归拟合 Pareto 前沿面；非 RL/IL 训练策略，而是后验行为分析框架） (1 篇)
- **Learning the Pareto Space of Multi-Objective Autonomous Driving: A Modular, Data-Driven Approach** (arXiv (投稿至 IEEE Intelligent Vehicles Symposium 2026) 2026)
  - 提出模块化、数据驱动框架，从自然主义轨迹数据中构建统一目标空间（安全性、效率、交互性），通过 Pareto 优势分析识别非支配状态，并用高斯过程回归（GPR）学习连续 Pareto 前沿面，为后续奖励设计和端到端驾驶模型提供参考基准。

### RL + human-in-the-loop（hybrid） (1 篇)
- **Trustworthy Human-AI Collaboration: Reinforcement Learning with Human Feedback and Physics Knowledge for Safe Autonomous Driving** (Transportation Research Part C: Emerging Technologies 2025)
  - 提出 PE-RLHF 框架，首次将物理模型（IDM+MOBIL 交通流模型）与人类反馈协同融入 RL 训练循环，采用 reward-free 的代理价值函数捕获人类偏好，并通过动态动作选择机制在人类反馈质量退化时提供可信的安全性能下界。

### RL（综述覆盖: DQN, DDPG, PPO 等多种 RL 算法的奖励设计） (1 篇)
- **A Review of Reward Functions for Reinforcement Learning in the context of Autonomous Driving** (IEEE Intelligent Vehicles Symposium (IV 2024) 2024)
  - 系统综述自动驾驶 RL 奖励函数文献（70+ 篇论文），将驾驶目标分为 Safety/Comfort/Progress/Traffic Rules 四大类，识别出当前奖励设计的关键缺陷（聚合方式不当、缺乏上下文感知、标准化缺失），并提出 Rulebook、Reward Machine、奖励验证框架三个未来方向。

### RL + RLHF（hybrid） (1 篇)
- **Reinforcement Learning from Human Feedback for Lane Changing of Autonomous Vehicles in Mixed Traffic** (arXiv preprint 2024)
  - 将 RLHF 范式应用于自动驾驶换道场景，通过人类偏好标注训练 LSTM-based reward model 区分保守/激进换道风格，实现可定制的类人换道行为。

### RL / IL / hybrid (1 篇)
- **V-Max: A Reinforcement Learning Framework for Autonomous Driving** (RLC 2025 (Reinforcement Learning Conference) / Reinforcement Learning Journal, vol. 6, pp. 2427-2451 2025)
  - 构建首个基于 Waymax 的开放 RL 研究框架 V-Max，集成观测/奖励函数、多种 transformer 编码器、完整训练流水线（SAC/PPO/BC），并通过 ScenarioMax 实现跨数据集（WOMD/nuPlan/Argoverse 2）的统一加速仿真；引入对抗评估机制，证明 RL 策略在对抗场景中显著优于规则方法。

### offline RL + 世界模型（model-based） (1 篇)
- **VLM-SAFE: Vision-Language Model-Guided Safety-Aware Reinforcement Learning with World Models for Autonomous Driving** (arXiv 2025)
  - 首个将 VLM 引导的语义安全信号与世界模型结合的离线安全 RL 框架，提出 observe-imagine-evaluate-act 认知循环：CLIP 为每个状态生成安全评分，DreamerV3 世界模型在想象回合中预测安全分数，安全感知的 actor-critic 在高安全分时优化奖励、低安全分时最小化代价。

## 3. 时间线与趋势

### 2024 (5 篇)
- CIMRL: Combining IMitation and Reinforcement Learning for Safe Autonomous Driving (CVPR 2024 Workshop on Data-Driven Autonomous Driving Simulation (DDASD))
- A Review of Reward Functions for Reinforcement Learning in the context of Autonomous Driving (IEEE Intelligent Vehicles Symposium (IV 2024))
- Reinforcement Learning from Human Feedback for Lane Changing of Autonomous Vehicles in Mixed Traffic (arXiv preprint)
- SafeDreamer: Safe Reinforcement Learning with World Models (ICLR 2024)
- Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2) (ECCV 2024)

### 2025 (13 篇)
- CaRL: Learning Scalable Planning Policies with Simple Rewards (CoRL 2025 (Conference on Robot Learning))
- Driving Beyond Privilege: Distilling Dense-Reward Knowledge into Sparse-Reward Policies (arXiv preprint)
- IRL-VLA: Training an Vision-Language-Action Policy via Reward World Model (arXiv 2025)
- LearningFlow: Automated Policy Learning Workflow for Urban Driving with Large Language Models (arXiv preprint)
- Generating and Evolving Reward Functions for Highway Driving with Large Language Models (IEEE IV 2025)
- LORD: Large Models based Opposite Reward Design for Autonomous Driving (WACV 2025)
- Trustworthy Human-AI Collaboration: Reinforcement Learning with Human Feedback and Physics Knowledge for Safe Autonomous Driving (Transportation Research Part C: Emerging Technologies)
- Reward Models in Deep Reinforcement Learning: A Survey (IJCAI 2025 Survey Track)
- Balancing Progress and Safety: A Novel Risk-Aware Objective for RL in Autonomous Driving (IEEE Intelligent Vehicles Symposium (IV 2025))
- ROAD: Responsibility-Oriented Reward Design for Reinforcement Learning in Autonomous Driving (arXiv 2025 (预印本))
- V-Max: A Reinforcement Learning Framework for Autonomous Driving (RLC 2025 (Reinforcement Learning Conference) / Reinforcement Learning Journal, vol. 6, pp. 2427-2451)
- VLM-SAFE: Vision-Language Model-Guided Safety-Aware Reinforcement Learning with World Models for Autonomous Driving (arXiv)
- VLM-RL: A Unified Vision Language Models and Reinforcement Learning Framework for Safe Autonomous Driving (Transportation Research Part C: Emerging Technologies)

### 2026 (4 篇)
- DriveVLM-RL: Neuroscience-Inspired Reinforcement Learning with Vision-Language Models for Safe and Deployable Autonomous Driving (arXiv preprint)
- IRL-DAL: Safe and Adaptive Trajectory Planning for Autonomous Driving via Energy-Guided Diffusion Models (arXiv 2026)
- Neuro-Cognitive Reward Modeling for Human-Centered Autonomous Vehicle Control (CVPR 2026（IEEE/CVF Conference on Computer Vision and Pattern Recognition，主会议）)
- Learning the Pareto Space of Multi-Objective Autonomous Driving: A Modular, Data-Driven Approach (arXiv (投稿至 IEEE Intelligent Vehicles Symposium 2026))

### unknown (15 篇)
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()
- Unknown ()

## 4. 评测现状

### 主流 Benchmark/Dataset
- CARLA 仿真器自生成数据（无离线数据集）: 2 篇使用
- CARLA longest6 v2 (36 条路线, 7 类场景); nuPlan Val14 (1118 个模拟): 1 篇使用
- Waymo Open Motion Dataset（通过 Waymax 仿真器进行闭环评估）+ Nuro 内部实车数据集（30k 场景）: 1 篇使用
- CARLA 仿真器自生成数据（Town 2 训练，含 20 辆车 + 20 行人 + 20 摩托车 + 20 自行车）: 1 篇使用
- Webots 仿真器自生成环境数据（多车道弯道、移动障碍物、不同光照条件），FSM 专家控制器生成示范数据: 1 篇使用
- NAVSIM v2（navtrain 1,192 场景用于训练，navhard 136 场景用于评估）: 1 篇使用
- Highway-env 仿真环境（三种交通配置各 100 个不同种子场景）: 1 篇使用
- Highway-env 仿真环境（训练场景: lane-4-density-2）: 1 篇使用
- 自建 VR 驾驶 EEG 数据集（20 名被试，720,000 帧，包含 RGB/深度/语义分割/EEG/眼动/驾驶行为多模态数据）；CARLA 仿真器用于 RL 训练和评估: 1 篇使用
- TGSIM（Third Generation Simulation）数据集，包含两个子集：(1) Foggy Bottom（华盛顿特区城市交叉口，混合交通，SAE L3 级 AV 执行连续四个左转）；(2) I-395（华盛顿特区 0.5km 高速路段，含主要匝道合流区域，21 辆 SAE L2 级 AV 在单车道运行）。数据由美国交通部 ITS 联合项目办于 2025 年 1 月发布。: 1 篇使用

- 闭环评测: 18/37 篇

## 5. 关键发现

### 方法类型分布
- unknown: 15 篇
- RL: 8 篇
- hybrid: 2 篇
- RL（在线强化学习）: 2 篇
- hybrid（IL + RL 混合）: 1 篇
- RL（model-based RL + 知识蒸馏）: 1 篇
- hybrid（IL 预训练 + IRL 奖励学习 + RL 闭环微调）: 1 篇
- RL（结合 EEG 认知信号作为 reward）: 1 篇
- supervised（高斯过程回归拟合 Pareto 前沿面；非 RL/IL 训练策略，而是后验行为分析框架）: 1 篇
- RL + human-in-the-loop（hybrid）: 1 篇
- RL（综述覆盖: DQN, DDPG, PPO 等多种 RL 算法的奖励设计）: 1 篇
- RL + RLHF（hybrid）: 1 篇
- RL / IL / hybrid: 1 篇
- offline RL + 世界模型（model-based）: 1 篇

### Venue 分布
- unknown: 15 篇
- arXiv preprint: 4 篇
- Transportation Research Part C: Emerging Technologies: 2 篇
- CoRL 2025 (Conference on Robot Learning): 1 篇
- CVPR 2024 Workshop on Data-Driven Autonomous Driving Simulation (DDASD): 1 篇
- arXiv 2026: 1 篇
- arXiv 2025: 1 篇
- IEEE IV 2025: 1 篇
- WACV 2025: 1 篇
- CVPR 2026（IEEE/CVF Conference on Computer Vision and Pattern Recognition，主会议）: 1 篇

### 代码开源率: 11/37

### Tier 分布
- unknown: 15 篇
- tier_4: 9 篇
- tier_1: 5 篇
- tier_3: 5 篇
- tier_2: 3 篇

## 6. 研究空白与机会

(基于以上数据分析，请补充研究空白)

## 7. 推荐精读列表

1. **Neuro-Cognitive Reward Modeling for Human-Centered Autonomous Vehicle Control** (CVPR 2026（IEEE/CVF Conference on Computer Vision and Pattern Recognition，主会议） 2026, tier_1)
   - 提出基于 EEG 脑电信号的 reward 建模框架：收集 20 名被试在 VR 驾驶模拟器中的 EEG 数据，分析事件相关电位（ERP）响应，训练轻量 CNN 从语义分割图像预测 ERP 强度作为认知 reward 信号，融入 RL 训练循环。推理时无需 EEG 设备，实现了从神经认知信号到视觉模型的知识蒸馏。
2. **CaRL: Learning Scalable Planning Policies with Simple Rewards** (CoRL 2025 (Conference on Robot Learning) 2025, tier_1)
   - 发现 PPO 在使用复杂多分量加权奖励时无法随 mini-batch 增大而扩展；提出基于单一路线完成率 (route completion) 的简洁奖励设计，辅以违规乘性惩罚和终止机制；在 CARLA 和 nuPlan 上将 PPO 扩展至 3-5 亿样本规模，达到学习方法的 SOTA。
   - 代码: https://github.com/autonomousvision/CaRL
3. **Reward Models in Deep Reinforcement Learning: A Survey** (IJCAI 2025 Survey Track 2025, tier_1)
   - 提出三维分类框架（来源、机制、学习范式）对深度 RL 中的奖励模型进行系统分类，覆盖从人工设计到 AI 生成的完整奖励建模谱系，并总结了奖励模型的评估方法与未来研究方向。
4. **SafeDreamer: Safe Reinforcement Learning with World Models** (ICLR 2024 2024, tier_1)
   - 首次将 Lagrangian 约束方法融入世界模型（DreamerV3）的规划过程，提出三种变体（OSRP / OSRP-Lag / BSRP-Lag），在 Safety-Gymnasium 视觉任务上首次实现近零 cost 性能，同时维持与无约束 DreamerV3 相当的 reward 水平。
   - 代码: https://github.com/PKU-Alignment/SafeDreamer
5. **Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)** (ECCV 2024 2024, tier_1)
   - 首个用于自动驾驶的 model-based RL 方法，基于 DreamerV3 在潜空间中进行 '思考'（想象 rollout），将世界模型作为神经模拟器训练规划器。在 CARLA v2 上首次实现 100% 路线完成率，仅需单张 A6000 GPU 训练 3 天即达到专家水平。同时提出 CornerCase-Repository 场景化评估基准和加权驾驶分数（WDS）新指标。
6. **Trustworthy Human-AI Collaboration: Reinforcement Learning with Human Feedback and Physics Knowledge for Safe Autonomous Driving** (Transportation Research Part C: Emerging Technologies 2025, tier_2)
   - 提出 PE-RLHF 框架，首次将物理模型（IDM+MOBIL 交通流模型）与人类反馈协同融入 RL 训练循环，采用 reward-free 的代理价值函数捕获人类偏好，并通过动态动作选择机制在人类反馈质量退化时提供可信的安全性能下界。
   - 代码: https://github.com/zilin-huang/PE-RLHF
7. **V-Max: A Reinforcement Learning Framework for Autonomous Driving** (RLC 2025 (Reinforcement Learning Conference) / Reinforcement Learning Journal, vol. 6, pp. 2427-2451 2025, tier_2)
   - 构建首个基于 Waymax 的开放 RL 研究框架 V-Max，集成观测/奖励函数、多种 transformer 编码器、完整训练流水线（SAC/PPO/BC），并通过 ScenarioMax 实现跨数据集（WOMD/nuPlan/Argoverse 2）的统一加速仿真；引入对抗评估机制，证明 RL 策略在对抗场景中显著优于规则方法。
   - 代码: https://github.com/valeoai/v-max
8. **VLM-RL: A Unified Vision Language Models and Reinforcement Learning Framework for Safe Autonomous Driving** (Transportation Research Part C: Emerging Technologies 2025, tier_2)
   - 提出首个将视觉语言模型（VLM）与强化学习统一用于 CARLA 端到端驾驶策略学习的框架 VLM-RL。核心创新为对比语言目标（CLG）即奖励范式：利用正向和负向语言目标与 CLIP（ViT-bigG-14）的余弦相似度生成语义奖励信号，结合分层奖励合成整合车辆状态信息。通过批处理优化解耦 VLM 推理与 RL 训练循环，实现碰撞率降低 10.5%、路线完成率提升 104.6%。
   - 代码: https://github.com/zihaosheng/VLM-RL
9. **Generating and Evolving Reward Functions for Highway Driving with Large Language Models** (IEEE IV 2025 2025, tier_3)
   - 提出 LLM 驱动的 reward 函数自动生成与迭代进化框架：LLM 根据驾驶环境代码和任务描述生成初始 reward 函数代码，然后通过 RL 训练 + LLM 反思的迭代循环不断改进。精心设计的 prompt 模板显著提升 LLM 对 Highway-env 的理解。平均成功率比专家手工 reward 高 22%。
10. **LORD: Large Models based Opposite Reward Design for Autonomous Driving** (WACV 2025 2025, tier_3)
   - 提出'反向奖励设计'（Opposite Reward Design）：利用大规模预训练模型（CLIP/S3D/SentenceBERT）通过不期望目标（如'碰撞'）的语言描述进行零样本奖励建模。核心洞察是负面目标（collision）比正面目标（drive safely）更具体、可操作，更容易被预训练模型理解。
