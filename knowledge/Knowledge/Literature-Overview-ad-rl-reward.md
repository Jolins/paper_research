# 自动驾驶强化学习 Reward 研究文献总览

> Run: 2026-04-16_04_ad_rl_reward | 37 篇论文 | 2024.06-2026.04

## 覆盖范围

- **主题**: AD RL reward 设计与学习，覆盖规则奖励、学习型奖励、IRL、多目标、世界模型、LLM/VLM 驱动、端到端、评测基准 8 个子方向
- **交叉方向**: ad-reinforcement-learning, planning-e2e, world-model, ad-imitation-learning
- **时间**: 2024.06 - 2026.04

## 8 大分类分布

| 分类 | 数量 | 代表论文 |
|---|---|---|
| A. 规则奖励工程 | 6 | CaRL (CoRL'25), Reward Review (IV'24) |
| B. 学习型奖励模型 | 4 | PE-RLHF (TRC'25), Neuro-Cognitive (CVPR'26) |
| C. 逆强化学习 | 3 | IRL-VLA (CVPR Challenge 亚军) |
| D. 多目标/安全 | 4 | C-MORL (ICLR'25), SafeDreamer (ICLR'24) |
| E. 世界模型+奖励 | 5 | Think2Drive (ECCV'24), DreamerAD |
| F. 大模型驱动奖励 | 6 | LORD (WACV'25), VLM-RL (TRC'25) |
| G. 端到端 RL 奖励 | 5 | RAD (NeurIPS'25), AutoVLA (NeurIPS'25) |
| H. 评测基准 | 4 | GPUDrive (ICLR'25), NAVSIM (NeurIPS'24) |

## Reward 类型分布

| reward_type | 数量 |
|---|---|
| rule-based | 12 |
| hybrid | 8 |
| learned | 5 |
| LLM-generated | 3 |
| VLM-evaluated | 3 |
| world-model-predicted | 3 |
| IRL-recovered | 2 |

## 关键发现

1. **简洁 > 复杂**: CaRL 证明单一路线完成率奖励在 PPO 大 batch 下远优于复杂多分量加权奖励
2. **VLM-as-Reward 兴起**: VLM-RL / DriveVLM-RL / VL-SAFE 形成 VLM 驱动 reward 的完整技术线
3. **LLM 自动生成 reward**: LORD (反向目标) + LLM-Reward-Gen (代码迭代) + LearningFlow (课程+reward) 三种不同范式
4. **World Model + Reward**: Think2Drive → DreamerAD → InDRiVE 形成 latent reward prediction 的演进路径
5. **IRL 回归**: IRL-VLA 证明 IRL 恢复的 reward world model 可在 E2E 系统中发挥关键作用
6. **安全与 reward 分离**: SafeDreamer (Lagrangian) / CIMRL (Recovery-RL) 将安全约束与任务 reward 解耦
7. **Dense vs Sparse**: Dense-to-Sparse 证明稀疏 reward 学生可超越稠密 reward 教师
8. **评测标准化**: NAVSIM PDMScore / nuPlan CLS 成为 reward 设计效果的统一评测标准

## Venue 分布

- tier_1: 9 篇 (ICLR×2, ECCV, CoRL, NeurIPS×2, CVPR-W, CVPR'26, ICLR)
- tier_2: 3 篇 (TRC×2, RLC)
- tier_3: 3 篇 (IJCAI, WACV, IV)
- tier_4/arXiv: 22 篇
