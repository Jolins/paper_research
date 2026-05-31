---
type: paper
title: 'Part I: Tricks or Traps? A Deep Dive into RL for LLM Reasoning'
authors:
- Zihe Liu
- Jiashun Liu
- Yancheng He
- Weixun Wang
- Jiaheng Liu
- Ling Pan
- Xinyu Hu
- Shaopan Xiong
- Ju Huang
- Jian Hu
- Shengyi Huang
- Johan Obando-Ceron
- Siran Yang
- Jiamang Wang
- Wenbo Su
- Bo Zheng
year: 2025
venue: arXiv 2508.08221
venue_tier: tier_4
url: https://arxiv.org/abs/2508.08221
arxiv_id: '2508.08221'
code_repo: https://github.com/alibaba/ROLL
status: extracted
---

## Claim
系统 ablation GRPO 变体四大设计维度 (Advantage Normalization / Clipping / Masking / Loss Aggregation) 在统一 ROLL 框架下的独立收益，发现多数 trick 在 base 与 instruct 两类模型上效果高度依赖 setup，提出 **LitePPO** — 只用两项最简 trick (group-mean + batch-std 的混合 advantage normalization + token-level loss aggregation) 叠加在 vanilla PPO loss 上，在 Qwen3-4B/8B 上超越 GRPO 与 DAPO 等堆叠多 trick 的方案，为社区提供 'less is more' 的经验基准。

## Research question
当前 LLM RL 文献中充斥的各类 trick (Clip-Higher / Dynamic Sampling / Token-Level Loss / Overlong Shaping 等) 哪些是真正有效的杠杆，哪些只是特定 setup 的 artifact？最简可 work 的组合是什么？

## Method
LitePPO 不提新算法，方法学贡献是在统一 ROLL 框架下对 4 个 GRPO 变体维度做可重复 ablation：(1) **Advantage Normalization** — 对比 group-level mean+std、batch-level mean+std、group-mean+batch-std (hybrid)、mean-only 四种；发现 hybrid (group-level mean 减中心化 + batch-level std 归一化) 在 base/instruct 上都稳健；(2) **Clipping** — 测试标准 PPO clip 与 Clip-Higher 上界 {0.20, 0.24, 0.28, 0.32}，发现 Clip-Higher 在 base 模型上收益甚微或为负，仅在 instruct + 小模型上偶尔有效；(3) **Masking/Filtering** — 测试 overlong filtering (8k/16k/20k 阈值) 与无过滤，20k 阈值收益递减；(4) **Loss Aggregation** — 对比 sequence-level 与 token-level 聚合，token-level 在 base 上有效但在 instruct 上收益有限。**LitePPO 的最终配方**：vanilla PPO loss + group-mean/batch-std advantage normalization + token-level loss aggregation，无 Clip-Higher、无 Dynamic Sampling、无 overlong 特殊处理。

## Evidence
- authors: arXiv 2508.08221 v3 作者列表 (16 人)
- author_lab: arXiv 2508.08221 作者单位列表，主要 Alibaba Group + BJTU/HKUST/NJU/PKU/OpenRLHF/CleanRL/Mila
- ablation_dimensions: arXiv 2508.08221 §3-4 明确 4 维 ablation: Normalization / Clipping / Masking / Loss Aggregation
- advantage_computation: arXiv 2508.08221 §4.1 Normalization 小节，hybrid group-mean + batch-std 为 LitePPO 推荐
- effective_tricks: arXiv 2508.08221 §5 LitePPO definition：vanilla PPO + group-mean/batch-std advantage normalization + token-level loss
- ineffective_tricks: arXiv 2508.08221 §4.2-4.4 负结果：Clip-Higher base 无增益；token-level instruct 收益有限；overlong 20k 递减；std explosion
- base_model: arXiv 2508.08221 §5 Experiments: Qwen3-4B base, Qwen3-8B base
- training_steps: arXiv 2508.08221 §5 setup: max 500 steps, global batch 1024, lr 1e-6, ppo epochs 1
- code_repo: arXiv 2508.08221 conclusion + github.com/alibaba/ROLL

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RL-zero / RLVR (critic-free vanilla PPO loss on base 与 instruct)
- base_model: Qwen3-4B base 与 Qwen3-8B base (不是 Qwen2.5 系列)

## Sources
- https://arxiv.org/abs/2508.08221
- https://arxiv.org/abs/2508.08221v3
- https://arxiv.org/pdf/2508.08221
- https://github.com/alibaba/ROLL
- https://huggingface.co/papers/2508.08221
