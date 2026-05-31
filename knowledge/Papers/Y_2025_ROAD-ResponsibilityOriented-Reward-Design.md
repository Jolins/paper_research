---
type: paper
title: 'ROAD: Responsibility-Oriented Reward Design for Reinforcement Learning in
  Autonomous Driving'
authors: Yongming Chen, Miner Chen, Liewen Liao, Mingyang Jiang, Xiang Zuo, Hengrui
  Zhang, Yuchen Xi, Songan Zhang
year: 2025
venue: arXiv 2025 (预印本)
venue_tier: tier_4
doi: 未找到
url: https://arxiv.org/abs/2505.24317
arxiv_id: '2505.24317'
code_repo: 未找到
status: extracted
---

## Claim
提出面向责任归属的奖励设计方法 ROAD：构建交通法规知识图谱 (TRKG)，利用 VLM (GPT-4o) + RAG 自动化责任推断，将事故责任比例动态编码为碰撞惩罚，使 RL 智能体在遵守交通法规的同时降低事故责任比例。

## Research question
如何将交通法规知识和责任归属机制集成到 RL 奖励函数中，使自动驾驶智能体在发生事故时承担更低的法律责任？

## Method
ROAD 提出四阶段责任导向奖励设计流程：(1) 基于中国《道路交通安全法实施条例》构建交通法规知识图谱 (TRKG)，含 93 个驾驶场景节点、92 个法规标准节点、93 个事故信息节点，存储于 Neo4j 数据库；(2) 使用 GPT-4o 分析碰撞图像进行场景识别和信息提取；(3) 通过 RAG 从 TRKG 检索相关法规和场景信息，结合 LLM 链式推理进行责任推断（主要责任=1.0，同等=0.5，次要=0）；(4) 训练 ViT 分类器替代 VLM 进行运行时推理以降低成本。最终碰撞惩罚公式为 r_crash = λ × P_baseline × 事故责任比例。步进奖励包括距离、居中和速度三个分量。

## Evidence
- 交叉路口 (Table 5): 成功率 73.2% (基线 65.0%), 碰撞率 26.8% (基线 33.2%), 主要责任比例 43.5% (基线 57.0%); 环形路口 (Table 5): 成功率 54.0% (基线 42.8%), 碰撞率 45.6% (基线 55.0%), 主要责任比例 50.8% (基线 56.5%); 责任分配准确率 (Table 6 RAG方法): 交叉路口 79.21%, 环形路口 78.03% (GPT-4o 直接推断: 63.37%, 68.61%)
- metrics: Table 5 (最终状态与责任分布) + Table 6 (责任分配准确率)
- route_completion: Table 5: 成功率 交叉路口 73.2%, 环形路口 54.0%
- collision_rate: Table 5: 交叉路口 26.8%, 环形路口 45.6%
- reward_components: Section 3.2 + 公式 r_crash = λ × P_baseline × Accident_liability_ratio
- responsibility_accuracy: Table 6: RAG 方法 交叉路口 79.21%, 环形路口 78.03%
- baselines: Table 5 + Table 6
- trkg_structure: Section 3.1: 93 驾驶场景 + 92 法规标准 + 93 事故信息节点

## Strengths
(待填写)

## Limitation
验证集不平衡（交叉路口仅 9 个同等责任、32 个次要责任样本），导致验证指标不稳定；模型泛化能力受预测分布偏移影响；仅在中国交通法框架下验证，对其他司法管辖区的适用性未知；ViT 分类器在交叉路口场景存在过拟合（Figure 6）；整体数据集规模有限

## Key fields
- learning_paradigm: RL
- rl_paradigm: online RL
- il_paradigm: 不适用（纯 RL 方法）
- policy_type: PPO (via Stable-Baselines3)
- policy_architecture: MLP（PPO via Stable-Baselines3 默认网络）[uncertain]
- reward_design: hybrid（手工设计步进奖励 + VLM/RAG 自动化责任推断生成动态碰撞惩罚）
- action_space: 连续 (MetaDrive 默认动作空间: 加速/制动 + 转向) [uncertain]
- observation_space: MetaDrive 默认观测空间 [uncertain]
- simulator_or_real_world: MetaDrive
- closed_loop_eval: yes
- model_type: 不适用（非世界模型论文）
- generation_modality: 不适用
- downstream_use: 不适用

## Sources
- https://arxiv.org/abs/2505.24317
- https://arxiv.org/html/2505.24317v1
