---
type: paper
title: 'DAPO: An Open-Source LLM Reinforcement Learning System at Scale'
authors:
- Qiying Yu
- Zheng Zhang
- Ruofei Zhu
- Yufeng Yuan
- Xiaochen Zuo
- Yu Yue
- Weinan Dai
- Tiantian Fan
- Gaohong Liu
- Lingjun Liu
- Xin Liu
- Haibin Lin
- Zhiqi Lin
- Bole Ma
- Guangming Sheng
- Yuxuan Tong
- Chi Zhang
- Mofan Zhang
- Wang Zhang
- Hang Zhu
- Jinhua Zhu
- Jiaze Chen
- Jiangjie Chen
- Chengyi Wang
- Hongli Yu
- Yuxuan Song
- Xiangpeng Wei
- Hao Zhou
- Jingjing Liu
- Wei-Ying Ma
- Ya-Qin Zhang
- Lin Yan
- Mu Qiao
- Yonghui Wu
- Mingxuan Wang
year: 2025
venue: arXiv 2025 (March) / OpenReview 2a36EMSSTp
venue_tier: tier_4
url: https://arxiv.org/abs/2503.14476
arxiv_id: '2503.14476'
code_repo: https://github.com/BytedTsinghua-SIA/DAPO
status: extracted
---

## Claim
提出 DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization)，集成四项关键技术 (Clip-Higher、Dynamic Sampling、Token-Level Policy Gradient Loss、Overlong Reward Shaping)，在 Qwen2.5-32B base 上 AIME 2024 达到 50 分，仅用 DeepSeek-R1-Zero-Qwen-32B 一半的训练步数超越其 47 分；同时全面开源算法、代码 (基于 verl)、数据集 (DAPO-Math-17K)，为社区提供可复现的大规模 LLM RL 系统。

## Research question
如何在开源条件下稳定、高效地扩展 LLM 强化学习训练到大规模 reasoning 任务，让 naive GRPO 从 30 分提升到 SOTA 的 50 分？

## Method
DAPO 基于 GRPO 框架做四项关键修改：(1) Clip-Higher — 将对称 clipping 解耦为非对称 (ε_low=0.2, ε_high=0.28)，放大上界以保留低概率探索 token 的提升空间，缓解 entropy collapse；(2) Dynamic Sampling — 动态过采样，跳过 accuracy 全 0 或全 1 的 group，直到 batch 被有效梯度样本填满，约束为 0 < |correct| < G；(3) Token-Level Policy Gradient Loss — 将 GRPO 原本的 sample-level 平均 (先除以 |o_i| 再按样本平均) 改为按全部 token 总数归一化，使长序列得到与其 token 数成比例的梯度贡献；(4) Overlong Reward Shaping — 用 soft length penalty + overlong filtering 替代硬截断惩罚，降低 reward noise。同时完全移除 KL 散度项 (β=0)，使用 rule-based verifiable reward (+1/-1)。

## Evidence
- headline_metric: arXiv 2503.14476 Table 1 与 Figure 1：DAPO on Qwen2.5-32B AIME 2024 avg@32 = 50
- vs_grpo_delta: arXiv 2503.14476 Table 1：naive GRPO=30, +Overlong Filtering=36, +Clip-Higher=38, +Soft Overlong Punishment=41, +Token-level Loss=42, +Dynamic Sampling (Full DAPO)=50
- training_steps: arXiv 2503.14476 Figure 1: DAPO 以 ~50% 训练步数超越 DeepSeek-R1-Zero-Qwen-32B 的 47 分
- clip_strategy: arXiv 2503.14476 §3.1 Equation 10，明确 ε_low=0.2, ε_high=0.28
- kl_handling: arXiv 2503.14476 §2.3 Removing KL Divergence，明确 β=0
- reward_source: arXiv 2503.14476 §2.4 Equation 7：+1 if is_equivalent, -1 otherwise
- sampling_strategy: arXiv 2503.14476 §3.2 Equation 11：约束 0 < |{o_i | is_equivalent(a, o_i)}| < G
- loss_aggregation: arXiv 2503.14476 §3.3 Equation 12：loss = 1/Σ|o_i| Σ_i Σ_t (...)
- effective_tricks: arXiv 2503.14476 Table 1 逐项 ablation 的 AIME 2024 avg@32 增量 (30→36→38→41→42→50)
- base_model: arXiv 2503.14476 §1 Abstract：Qwen2.5-32B base

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RL-zero (pure RL from base model, RLVR)
- base_model: Qwen2.5-32B base (未经过 SFT)

## Sources
- https://arxiv.org/abs/2503.14476
- https://arxiv.org/html/2503.14476v1
- https://arxiv.org/html/2503.14476v2
- https://arxiv.org/pdf/2503.14476
- https://github.com/BytedTsinghua-SIA/DAPO
- https://dapo-sia.github.io/
- https://huggingface.co/papers/2503.14476
- https://openreview.net/forum?id=2a36EMSSTp
- https://seed.bytedance.com/en/public_papers/dapo-an-open-source-llm-reinforcement-learning-system-at-scale
- https://verl.readthedocs.io/en/v0.4.0/algo/dapo.html
- https://x.com/qiying_yu/status/1902405115082104875
