# 论文清单 — AD RL Reward 研究综述

> Run: 2026-04-16_04_ad_rl_reward | 37 篇 | 2024.06-2026.04

| # | ID | Title | Venue | Year | Reward Type | Category |
|---|---|---|---|---|---|---|
| 1 | autovla | autovla | ? | ? | hybrid | ? |
| 2 | c-morl | c-morl | ? | ? | rule-based（每个环境预定义的多目标向量奖励） | ? |
| 3 | carl | CaRL: Learning Scalable Planning Policies with Sim | CoRL 2025 (Conferenc | 2025 | rule-based | 城市自动驾驶规划 (urban driv |
| 4 | cimrl | CIMRL: Combining IMitation and Reinforcement Learn | CVPR 2024 Workshop o | 2024 | rule-based（路线进度 + 碰撞/off-road 安全违规） | 城市自动驾驶（urban driving |
| 5 | dense-to-sparse | Driving Beyond Privilege: Distilling Dense-Reward  | arXiv preprint | 2025 | hybrid（教师: rule-based 稠密 / 学生: rule-based 稀疏） | 城市自动驾驶（车道保持与超车） |
| 6 | dreamerad | dreamerad | ? | ? | world-model-predicted | ? |
| 7 | drivevlm-rl | DriveVLM-RL: Neuroscience-Inspired Reinforcement L | arXiv preprint | 2026 | VLM-evaluated + hybrid（双通路 CLIP/LVLM 语义评估 + 手工状态因子） | 城市自动驾驶（端到端安全驾驶，含行人/自 |
| 8 | game-theoretic-rl | game-theoretic-rl | ? | ? | hybrid（手工设计基础奖励 + 世界模型预测风险塑形） | ? |
| 9 | gpudrive | gpudrive | ? | ? | rule-based | ? |
| 10 | imagine-2-drive | imagine-2-drive | ? | ? | world-model-predicted | ? |
| 11 | indrive | indrive | ? | ? | hybrid | ? |
| 12 | irl-dal | IRL-DAL: Safe and Adaptive Trajectory Planning for | arXiv 2026 | 2026 | hybrid（环境规则奖励 + IRL-recovered GAIL 判别器奖励） | urban driving（自动驾驶轨迹 |
| 13 | irl-vla | IRL-VLA: Training an Vision-Language-Action Policy | arXiv 2025 | 2025 | IRL-recovered / world-model-predicted（通过 IRL 从多样化策略中学习 RWM，RWM 预测 EPDMS 各项指标作为奖励） | urban driving（端到端自动驾 |
| 14 | la-rl | la-rl | ? | ? | hybrid | ? |
| 15 | latent-wam | latent-wam | ? | ? | 不适用（非 RL 方法，使用监督损失：L_traj + αL_align + βL_wm + γL_ego，α=0.1, β=0.2, γ=0.1） | ? |
| 16 | learningflow | LearningFlow: Automated Policy Learning Workflow f | arXiv preprint | 2025 | LLM-generated | 城市自动驾驶（多车道超车、匝道汇入） |
| 17 | llm-reward-gen | Generating and Evolving Reward Functions for Highw | IEEE IV 2025 | 2025 | LLM-generated（LLM 编码生成可执行 reward 函数） | 高速公路自动驾驶（highway dri |
| 18 | lord | LORD: Large Models based Opposite Reward Design fo | WACV 2025 | 2025 | VLM-evaluated（CLIP/S3D/SentenceBERT 零样本评估） | 高速公路自动驾驶（lane change |
| 19 | navsim | navsim | ? | ? | rule-based | ? |
| 20 | neuro-cognitive | Neuro-Cognitive Reward Modeling for Human-Centered | CVPR 2026（IEEE/CVF C | 2026 | hybrid（EEG-signal learned + hand-crafted environment reward） | 自动驾驶碰撞避免（紧急制动 + 左转避让 |
| 21 | nuplan-r | nuplan-r | ? | ? | rule-based | ? |
| 22 | offline-rl-e2e | offline-rl-e2e | ? | ? | rule-based | ? |
| 23 | pareto-space | Learning the Pareto Space of Multi-Objective Auton | arXiv (投稿至 IEEE Inte | 2026 | rule-based（基于物理量和运动学指标的确定性计算，非学习型奖励） | 城市与高速场景下自动驾驶多目标行为评估（ |
| 24 | pe-rlhf | Trustworthy Human-AI Collaboration: Reinforcement  | Transportation Resea | 2025 | learned（reward-free proxy value function） | 城市/高速公路自动驾驶（含车道保持、换道 |
| 25 | rad | rad | ? | ? | rule-based | ? |
| 26 | read | read | ? | ? | rule-based（基于 PDMScore 指标体系的规则化 reward） | ? |
| 27 | rethinking-airl | rethinking-airl | ? | ? | IRL-recovered | ? |
| 28 | reward-models-survey | Reward Models in Deep Reinforcement Learning: A Su | IJCAI 2025 Survey Tr | 2025 | 综述覆盖所有类型：rule-based、learned、IRL-recovered、LLM-generated、VLM-evaluated、preference-based、intrinsic-motivation、hybrid | 深度强化学习中的奖励模型系统性综述 |
| 29 | reward-review | A Review of Reward Functions for Reinforcement Lea | IEEE Intelligent Veh | 2024 | 综述分类: 绝大多数为 rule-based，少数涉及 IRL-recovered | 自动驾驶（全场景: 城市驾驶、高速合流、 |
| 30 | risk-aware-obj | Balancing Progress and Safety: A Novel Risk-Aware  | IEEE Intelligent Veh | 2025 | rule-based（手工设计的层次化规则奖励 + RSS 扩展） | 城市自动驾驶（无信号灯交叉路口场景） |
| 31 | rlhf-lane-change | Reinforcement Learning from Human Feedback for Lan | arXiv preprint | 2024 | hybrid（手工设计预训练 reward + learned RLHF reward model） | 自动驾驶换道决策（障碍物避让 + 混合交 |
| 32 | road | ROAD: Responsibility-Oriented Reward Design for Re | arXiv 2025 (预印本) | 2025 | hybrid（rule-based 步进奖励 + VLM-evaluated 责任推断 + LLM-generated 碰撞惩罚） | 自动驾驶决策与责任归属 (autonom |
| 33 | safedreamer | SafeDreamer: Safe Reinforcement Learning with Worl | ICLR 2024 | 2024 | rule-based（Safety-Gymnasium 环境内置的 reward 和 cost 信号） | 安全强化学习（Safe RL），涵盖导航 |
| 34 | think2drive | Think2Drive: Efficient Reinforcement Learning by T | ECCV 2024 | 2024 | rule-based（手工设计的多分量奖励函数） | 城市自动驾驶（urban driving |
| 35 | v-max | V-Max: A Reinforcement Learning Framework for Auto | RLC 2025 (Reinforcem | 2025 | rule-based | 自动驾驶运动规划 (autonomous |
| 36 | vl-safe | VLM-SAFE: Vision-Language Model-Guided Safety-Awar | arXiv | 2025 | VLM-evaluated + world-model-predicted | 城市自动驾驶（含四车道直行、左转、导航、 |
| 37 | vlm-rl | VLM-RL: A Unified Vision Language Models and Reinf | Transportation Resea | 2025 | VLM-evaluated + hybrid（CLIP 语义评估 + 手工状态因子） | 城市自动驾驶（端到端驾驶策略学习） |