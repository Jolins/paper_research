# 论文 横向对比

## 对比矩阵

| 论文 | Venue | Year | reward_type | reward_source | reward_granularity | reward_aggregation | RL 范式 | 策略类型 | Reward 设计 | 环境 | 闭环评测 | Driving Score | foundation_model_role |
|------|------|------|------|------|------|------|------|------|------|------|------|------|------|
| DriveVLM-RL: Neuroscience-Inspired Reinforcemen... | arXiv preprint | 2026 | VLM-evaluated + hybrid（双通路 CLIP/LVLM 语义评估 + 手工状... | VLM-feedback（OpenCLIP ViT-bigG-14 + Qwen3-VL-4B... | adaptive-density（静态通路 dense 每步评估；动态通路 event-tri... | decomposed + multiplicative（双通路分解加和 + 车辆状态因子乘法合成） | online RL | SAC（同时验证 PPO 的兼容性） | VLM-evaluated + 混合（双通路 CLIP/LVLM 语义评估 + 车辆状态因子的... | CARLA（Town 2 训练，含 20 车 + 20 行人 + 20 摩托 + 20 自行车... | yes | - | reward-evaluator + safety-teacher |
| IRL-DAL: Safe and Adaptive Trajectory Planning ... | arXiv 2026 | 2026 | hybrid（环境规则奖励 + IRL-recovered GAIL 判别器奖励） | hand-crafted + expert-demo（环境奖励手工设计 + IRL 奖励从 F... | dense（GAIL 判别器提供逐步稠密行为对齐信号 + 环境奖励提供任务反馈） | weighted-sum（r_t = 0.7*r_env + 0.3*r_irl） | inverse RL + online RL（混合范式：IRL 恢复意图奖励 + PPO 在线优化） | actor-critic / PPO | 混合（环境手工奖励 + IRL 学习奖励） | Webots | yes | - | none |
| Neuro-Cognitive Reward Modeling for Human-Cente... | CVPR 2026（IEEE/CVF Conference on Computer Visio... | 2026 | hybrid（EEG-signal learned + hand-crafted enviro... | EEG-signal（事件相关电位 ERP 作为认知反馈）+ hand-crafted（碰撞/... | dense（每步计算所有 reward 分量） | weighted-sum（r_t = βr_cog + r_collide·1_{collid... | online RL（off-policy，基于 TD3 架构） | actor-critic（浅层 CNN 编码器 + 自注意力层 + 双 MLP 头，辅助 TT... | hybrid（EEG 认知信号 learned reward + 手工设计环境 reward） | CARLA（训练：Town07/Town01；测试：Town04/Town05） | yes | 紧急制动场景 79±31；左转场景 57±10（来源：Table 3） | none |
| Learning the Pareto Space of Multi-Objective Au... | arXiv (投稿至 IEEE Intelligent Vehicles Symposium ... | 2026 | rule-based（基于物理量和运动学指标的确定性计算，非学习型奖励） | physics-model（安全性来自 GSSM 碰撞风险模型 + 极值理论；效率来自车头时距... | dense（逐时间步 per-timestep 计算三维复合分数） | decomposed（三目标独立计算，通过 Pareto 优势关系而非加权求和进行聚合分析） | 非 RL 方法（数据驱动的后验多目标分析框架，未训练策略；但论文明确提出将 Pareto 前沿... | 无策略输出（分析框架而非控制方法） | multi-objective（提出统一目标空间作为潜在奖励结构：安全性+效率+交互性三目标，... | real-world（分析来自真实道路的 TGSIM 数据集） | no | - | none |
| CaRL: Learning Scalable Planning Policies with ... | CoRL 2025 (Conference on Robot Learning) | 2025 | rule-based | hand-crafted | dense（每步计算路线完成增量） | multiplicative（正向路线完成率 × 软惩罚因子乘积 - 终止惩罚） | online RL | PPO (Beta 分布输出) | 手工设计 (简洁单一目标) | CARLA 0.9.15 / nuPlan | yes | CARLA longest6 v2: 64±2 DS (Table 5) | none |
| Driving Beyond Privilege: Distilling Dense-Rewa... | arXiv preprint | 2025 | hybrid（教师: rule-based 稠密 / 学生: rule-based 稀疏） | hand-crafted（基于仿真器特权状态手工定义） | 教师: dense / 学生: sparse | 教师: weighted-sum / 学生: single | model-based RL（DreamerV3 + 世界模型蒸馏） | actor-critic（DreamerV3 式想象空间中的 actor-critic） | 两阶段：教师用手工设计稠密奖励 + 学生用稀疏二值奖励 | CARLA 0.9.15 | yes | - | none |
| IRL-VLA: Training an Vision-Language-Action Pol... | arXiv 2025 | 2025 | IRL-recovered / world-model-predicted（通过 IRL 从多... | expert-demo（从人类驾驶示范和多样化策略中通过 IRL 学习奖励世界模型） | dense（RWM 对每步轨迹预测提供多维度稠密奖励信号） | decomposed（八项指标分解为安全惩罚项和效率/舒适加权平均项，按 EPDMS 公式聚合） | inverse RL + online RL（IRL 构建奖励世界模型 + PPO 闭环微调） | diffusion policy / PPO（VLA 架构中的扩散轨迹规划器 + PPO 策略优化） | inverse RL / learned reward（通过 IRL 从多样化策略中学习轻量级... | NAVSIM v2（基于 nuPlan 数据的伪仿真，非反应式闭环评测） | yes（NAVSIM v2 非反应式伪仿真闭环评测 + CVPR2025 Grand Chal... | EPDMS 74.9（navhard）/ EPDMS 45.0（CVPR2025 Grand ... | none（VLM 用于语义推理辅助规划，非直接用于奖励生成/评估） |
| LearningFlow: Automated Policy Learning Workflo... | arXiv preprint | 2025 | LLM-generated | LLM-code（GPT-4o 生成可执行的 Python 奖励函数代码） | dense（每步计算奖励信号） | weighted-sum（由 LLM 自动设计权重，但存在权重失衡的失败案例） | online RL | PPO（同时验证 DQN 和 SAC 的适配性） | LLM-generated（GPT-4o 自动生成奖励函数代码） | CARLA | yes | - | reward-generator + curriculum-designer |
| Generating and Evolving Reward Functions for Hi... | IEEE IV 2025 | 2025 | LLM-generated（LLM 编码生成可执行 reward 函数） | LLM-code（LLM 生成 Python reward 函数代码） | dense（每步计算 reward，由 LLM 生成的函数决定）[uncertain] | 由 LLM 自动决定（LLM 生成的代码可能包含多种聚合方式）[uncertain] | online RL | DQN（Deep Q-Network） | LLM-generated（LLM 编码生成可执行 Python reward 函数） | Highway-env | yes | - | reward-generator（LLM 作为 reward 函数代码生成器和迭代优化器） |
| LORD: Large Models based Opposite Reward Design... | WACV 2025 | 2025 | VLM-evaluated（CLIP/S3D/SentenceBERT 零样本评估） | VLM-feedback（预训练大模型嵌入空间余弦距离） | dense（每步计算余弦距离奖励） | single（单一余弦距离） | online RL | PPO | language-guided（零样本，基于大模型嵌入空间的余弦距离） | Highway-env | yes | - | zero-shot-reward（大模型作为零样本奖励模型） |
| Trustworthy Human-AI Collaboration: Reinforceme... | Transportation Research Part C: Emerging Techno... | 2025 | learned（reward-free proxy value function） | human-preference + physics-model（人类介入反馈 + IDM/M... | dense（代理 Q 函数在每步提供价值估计） | single（统一的代理价值函数，无需显式分量聚合） | online RL（human-in-the-loop） | actor-critic（集成 Q 网络 + 策略网络） | reward-free（代理价值函数）+ 物理模型约束 | MetaDrive | yes | 未直接报告 driving score；报告 episodic return（专家基准 388... | none |
| Reward Models in Deep Reinforcement Learning: A... | IJCAI 2025 Survey Track | 2025 | 综述覆盖所有类型：rule-based、learned、IRL-recovered、LLM-g... | 综述覆盖所有来源：hand-crafted、expert-demo、human-prefere... | 综述讨论了 dense、sparse、semi-sparse 等多种粒度 | 综述讨论了 weighted-sum、constrained、decomposed 等聚合方式 | 综述覆盖多种范式：online RL、offline RL、inverse RL、safe R... | 综述覆盖多种策略类型，不限于特定策略架构 | 综述覆盖所有奖励设计方式：手工设计、learned reward、inverse RL、lan... | 综述覆盖多种环境：MuJoCo、Minecraft、CARLA、机器人仿真等 | 综述覆盖含闭环评测和开环评测的方法 | - | 综述讨论了基础模型作为 reward-generator（LLM 代码生成奖励函数）、rewa... |
| Balancing Progress and Safety: A Novel Risk-Awa... | IEEE Intelligent Vehicles Symposium (IV 2025) | 2025 | rule-based（手工设计的层次化规则奖励 + RSS 扩展） | hand-crafted（基于 RSS 安全概念与驾驶领域知识手工设计）+ physics-m... | dense（每步计算层次化奖励 + 风险惩罚） | lexicographic（层次化: 终端绝对优先 → 其余层指数衰减加权和） | online RL | DQN（Deep Q-Network）+ TransFuser 骨干网络 | 手工设计 + 层次化 + multi-objective | CARLA（Town04） | yes | - | none |
| ROAD: Responsibility-Oriented Reward Design for... | arXiv 2025 (预印本) | 2025 | hybrid（rule-based 步进奖励 + VLM-evaluated 责任推断 + L... | hand-crafted + VLM-feedback（步进奖励手工设计；碰撞惩罚通过 VLM... | semi-sparse（步进奖励 dense + 碰撞/到达奖励 sparse） | weighted-sum（步进分量加权求和 + 终止条件奖励） | online RL | PPO (via Stable-Baselines3) | hybrid（手工设计步进奖励 + VLM/RAG 自动化责任推断生成动态碰撞惩罚） | MetaDrive | yes | 未使用标准 driving score 指标 | reward-evaluator（GPT-4o 用于分析碰撞场景并推断责任归属，生成动态碰撞惩罚） |
| V-Max: A Reinforcement Learning Framework for A... | RLC 2025 (Reinforcement Learning Conference) / ... | 2025 | rule-based | hand-crafted（人工设计分层奖励结构 + 网格搜索权重） | dense（每步计算分层奖励） | weighted-sum（分层加权: 各层指标函数乘以权重后求和） | online RL | SAC (主要) / PPO / actor-critic | 手工设计 (分层结构化) | Waymax（硬件加速仿真器） | yes | V-Max score (自定义综合指标): SAC 0.892 (Table 5); Exp... | none |
| VLM-SAFE: Vision-Language Model-Guided Safety-A... | arXiv | 2025 | VLM-evaluated + world-model-predicted | VLM-feedback（CLIP 余弦相似度安全评分） | dense（每步安全评分） | constrained（拉格朗日乘子约束 + 安全分加权） | offline RL + model-based RL（世界模型想象训练） | actor-critic（安全感知加权策略） | 混合：世界模型预测的环境奖励 + VLM 引导的安全约束代价 | CarDreamer（基于 CARLA） | yes | - | safety-teacher（VLM 作为安全评分教师指导世界模型和策略学习） |
| VLM-RL: A Unified Vision Language Models and Re... | Transportation Research Part C: Emerging Techno... | 2025 | VLM-evaluated + hybrid（CLIP 语义评估 + 手工状态因子） | VLM-feedback（OpenCLIP ViT-bigG-14 的余弦相似度作为主要奖励信号） | dense（每步计算奖励） | multiplicative（车辆状态因子相乘）+ weighted-sum（语义奖励与合成奖... | online RL | SAC（同时验证 PPO 兼容性） | VLM-evaluated + 混合（CLIP 语义评估 + 车辆状态手工因子的分层合成） | CARLA（0.9.13 版本） | yes | - | reward-evaluator |
| CIMRL: Combining IMitation and Reinforcement Le... | CVPR 2024 Workshop on Data-Driven Autonomous Dr... | 2024 | rule-based（路线进度 + 碰撞/off-road 安全违规） | hand-crafted（人工定义的路线进度奖励和安全违规代价） | semi-sparse（任务奖励为密集的路线进度，风险反馈为稀疏的碰撞/off-road 事件） | constrained（CMDP 框架下任务奖励和风险约束分离优化，不直接加权聚合） | safe RL（基于 Recovery-RL 的约束强化学习） | actor-critic（双策略：任务策略 + 恢复策略，各自通过 KL 散度与 softma... | multi-objective（任务奖励 + 风险约束分离建模） | 混合（Waymax 仿真器训练/评估 + Nuro 实车验证） | yes | - | none |
| A Review of Reward Functions for Reinforcement ... | IEEE Intelligent Vehicles Symposium (IV 2024) | 2024 | 综述分类: 绝大多数为 rule-based，少数涉及 IRL-recovered | 综述覆盖: hand-crafted（绝大多数）/ expert-demo（通过 IRL 恢复权重） | 综述覆盖: dense（多数工作使用逐步密集奖励）和 sparse（目标到达延迟奖励） | 综述识别三种范式: weighted-sum（最常见, 9+ 篇）/ summation（13... | N/A（综述覆盖 online RL / offline RL / model-based R... | N/A（综述覆盖 DQN / DDPG / PPO 等多种策略类型） | 综述分类: 手工设计为主（绝大多数被综述论文），少数使用 IRL 从专家数据恢复权重 | 综述覆盖: CARLA（最常见）、城市驾驶、高速公路、交叉路口、合流、赛道等多种环境 | N/A（综述论文） | - | none（综述时间范围内 LLM/VLM 辅助奖励设计尚未成为主流） |
| Reinforcement Learning from Human Feedback for ... | arXiv preprint | 2024 | hybrid（手工设计预训练 reward + learned RLHF reward model） | hand-crafted（预训练阶段）+ human-preference（RLHF 阶段，成... | dense（每步提供奖励信号） | weighted-sum（预训练阶段 r = r_s + r_lc + r_e）→ singl... | online RL（PPO 预训练 + RLHF 微调） | PPO（LSTM + 线性层） | learned reward（LSTM reward model 从人类偏好学习） | SUMO（Simulation of Urban Mobility） | yes | 未报告 | none |
| SafeDreamer: Safe Reinforcement Learning with W... | ICLR 2024 | 2024 | rule-based（Safety-Gymnasium 环境内置的 reward 和 cost... | hand-crafted（Safety-Gymnasium 环境定义的 reward 和 co... | dense（每步都有 reward 和 cost 信号） | constrained（reward 最大化受 cost 约束限制，通过 Lagrangian... | model-based RL / safe RL | actor-critic（BSRP-Lag 变体训练安全 actor）+ 在线规划（OSRP/... | multi-objective（reward 和 cost 分离建模） | Safety-Gymnasium（仿真环境） | yes | - | none |
| Think2Drive: Efficient Reinforcement Learning b... | ECCV 2024 | 2024 | rule-based（手工设计的多分量奖励函数） | hand-crafted（基于 CARLA 仿真器提供的特权信息手工设计） | dense（每步计算速度奖励、进度奖励、偏离惩罚和转向代价） | weighted-sum（r = r_speed + α_tr × r_travel + α_... | model-based RL | actor-critic（actor 在潜空间中输出动作，critic 使用 symlog 分... | 手工设计（多分量加权和） | CARLA（v1 和 v2 Leaderboard） | yes | CornerCaseRepo: 83.8±1（论文 Table 1）；CARLA v2: 56... | none |
| - | - | - | hybrid | hand-crafted | dense | weighted-sum | - | - | - | - | - | - | none |
| - | - | - | rule-based（每个环境预定义的多目标向量奖励） | hand-crafted（各环境内置的多目标奖励定义） | dense | constrained（约束优化方式聚合多目标：最大化一目标、约束其余目标超过阈值） | - | - | - | - | - | - | none |
| - | - | - | world-model-predicted | hand-crafted | dense | weighted-sum | - | - | - | - | - | - | none |
| - | - | - | hybrid（手工设计基础奖励 + 世界模型预测风险塑形） | hand-crafted（基础奖励）+ physics-model（博弈论世界模型预测的风险信号） | dense（每步速度奖励 + 代价信号 + 风险约束信号） | constrained（效率奖励为目标函数，安全风险为约束条件） | - | - | - | - | - | - | none |
| - | - | - | rule-based | hand-crafted | dense | weighted-sum | - | - | - | - | - | - | none |
| - | - | - | world-model-predicted | hand-crafted | dense | weighted-sum | - | - | - | - | - | - | none |
| - | - | - | hybrid | intrinsic-motivation | dense | single | - | - | - | - | - | - | none |
| - | - | - | hybrid | LLM-code | dense | weighted-sum | - | - | - | - | - | - | {'foundation_model_role': 'reward-evaluator（LLM... |
| - | - | - | 不适用（非 RL 方法，使用监督损失：L_traj + αL_align + βL_wm + ... | 不适用 | 不适用 | 不适用（损失函数加权和：L = L_traj + 0.1*L_align + 0.2*L_wm... | - | - | - | - | - | - | none（但使用 DINOv2-Base 作为视觉骨干，WorldMirror 作为几何知识蒸馏源） |
| - | - | - | rule-based | hand-crafted | dense | multiplicative | - | - | - | - | - | - | none |
| - | - | - | rule-based | hand-crafted | dense | multiplicative | - | - | - | - | - | - | none |
| - | - | - | rule-based | hand-crafted | dense | weighted-sum | - | - | - | - | - | - | none |
| - | - | - | rule-based | hand-crafted（基于碰撞检测、轨迹偏离和航向偏离的规则设计） | dense（每个 0.5 秒时间步均有奖励信号） | decomposed（横向维度 r^x = r_sc + r_pd + r_hd，纵向维度 r... | - | - | - | - | - | - | none |
| - | - | - | rule-based（基于 PDMScore 指标体系的规则化 reward） | hand-crafted（基于 NAVSIM PDMScore 评测指标体系） | dense（每条轨迹均有多维度评分） | decomposed（将复合 PDMScore 分解为独立子分量，各自计算 GRPO 策略梯度... | - | - | - | - | - | - | none |
| - | - | - | IRL-recovered | expert-demo（通过 AIRL 从专家演示中恢复奖励） | dense | single | - | - | - | - | - | - | none |

## 维度分析

### year 分布
- 2025: 13 篇
- 2024: 5 篇
- 2026: 4 篇

### closed_loop_eval 分布
- yes: 18 篇
- no: 1 篇
- yes（NAVSIM v2 非反应式伪仿真闭环评测 + CVPR2025 Grand Challenge 闭环评测）: 1 篇
- 综述覆盖含闭环评测和开环评测的方法: 1 篇
- N/A（综述论文）: 1 篇

### driving_score 分布
- 紧急制动场景 79±31；左转场景 57±10（来源：Table 3）: 1 篇
- CARLA longest6 v2: 64±2 DS (Table 5): 1 篇
- EPDMS 74.9（navhard）/ EPDMS 45.0（CVPR2025 Grand Challenge）: 1 篇
- 未直接报告 driving score；报告 episodic return（专家基准 388.16）和 episodic safety cost（PE-RLHF 为 0.47）: 1 篇
- 未使用标准 driving score 指标: 1 篇
- V-Max score (自定义综合指标): SAC 0.892 (Table 5); Expert 0.945: 1 篇
- 未报告: 1 篇
- CornerCaseRepo: 83.8±1（论文 Table 1）；CARLA v2: 56.8（论文 Table 3）；CARLA v1: 90.2: 1 篇


## 统计概览
- 总论文数: 37
- 代码开源: 11/37
- 闭环评测: 18/37
