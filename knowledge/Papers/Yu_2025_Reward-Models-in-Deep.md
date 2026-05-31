---
type: paper
title: 'Reward Models in Deep Reinforcement Learning: A Survey'
authors:
- Rui Yu
- Shenghua Wan
- Yucen Wang
- Chen-Xiao Gao
- Le Gan
- Zongzhang Zhang
- De-Chuan Zhan
year: 2025
venue: IJCAI 2025 Survey Track
venue_tier: tier_1
doi: 10.24963/ijcai.2025/1199
url: https://arxiv.org/abs/2506.15421
arxiv_id: '2506.15421'
status: extracted
---

## Claim
提出三维分类框架（来源、机制、学习范式）对深度 RL 中的奖励模型进行系统分类，覆盖从人工设计到 AI 生成的完整奖励建模谱系，并总结了奖励模型的评估方法与未来研究方向。

## Research question
如何系统性地组织和理解深度强化学习中多样化的奖励模型技术？不同来源、机制和学习范式的奖励模型各有何优劣？

## Method
本文提出一个三维分类体系对深度 RL 中的奖励模型进行组织。第一维度按来源分为人工提供奖励（手工设计、人在环中学习）和 AI 生成奖励（LLM/VLM 零样本或微调）。第二维度按机制分为外在奖励（任务目标驱动）和内在动机（探索驱动如好奇心/不确定性/计数、赋能、知识驱动）。第三维度按学习范式分为从示范学习（MaxEnt-IRL、AIRL 等对抗式奖励学习）、从目标学习（空间距离、时间距离、语义相似度如 CLIP）和从偏好学习（Bradley-Terry 模型、Preference Transformer、遗憾模型、列表式比较）。综述还系统讨论了奖励模型的评估方法，包括策略性能、距离度量（EPIC、DARD）和可解释性表示。

## Evidence
- 综述论文，未报告自身实验指标。讨论的评估方法包括：(1) 策略性能评估（累积奖励、任务成功率、训练效率）；(2) 奖励距离度量（EPIC 使用规范化奖励的 Pearson 系数、DARD 引入动力学感知、STARC 提供性能差异可证明上界）；(3) 可解释性表示（势函数奖励塑形可视化、诱导策略行为分析）
- venue: IJCAI 2025 proceedings page: https://www.ijcai.org/proceedings/2025/1199, pages 10807-10816
- taxonomy: 论文 Figure 1 (框架图) + Table 1 (算法分类表)
- evaluation_methods: 论文 Section 7: Evaluating Reward Models
- future_directions: 论文 Section 8: Conclusions & Future Directions

## Strengths
(待填写)

## Limitation
作为综述论文，作者指出当前奖励建模领域的四大挑战：(1) 标量奖励的局限性，需要向量化奖励实现多目标动态平衡；(2) 奖励模型的可解释性不足；(3) 伦理对齐问题，需量化原则并嵌入约束同时避免副作用；(4) 缺乏通用的奖励基础模型。此外隐含挑战包括奖励欺骗（reward hacking）、稀疏二值奖励的低效、人工标注的高成本

## Key fields
- learning_paradigm: hybrid
- rl_paradigm: 综述覆盖多种范式：online RL、offline RL、inverse RL、safe RL、goal-conditioned RL、preference-based RL (PbRL)、RLHF
- il_paradigm: 综述讨论：BC、DAgger、inverse RL（MaxEnt-IRL）、GAIL/AIRL
- policy_type: 综述覆盖多种策略类型，不限于特定策略架构
- policy_architecture: 综述覆盖多种策略架构
- reward_design: 综述覆盖所有奖励设计方式：手工设计、learned reward、inverse RL、language-guided（LLM/VLM）、preference-based、intrinsic motivation、混合
- action_space: 综述覆盖多种动作空间，非特定
- observation_space: 综述覆盖多种观测空间，非特定
- simulator_or_real_world: 综述覆盖多种环境：MuJoCo、Minecraft、CARLA、机器人仿真等
- closed_loop_eval: 综述覆盖含闭环评测和开环评测的方法
- model_type: 综述论文，非世界模型方法
- generation_modality: 综述论文，非生成式方法
- downstream_use: 综述覆盖 RL 训练、data augmentation、LLM 对齐等多种下游用途

## Sources
- https://arxiv.org/abs/2506.15421
- https://arxiv.org/html/2506.15421v1
- https://www.ijcai.org/proceedings/2025/1199
