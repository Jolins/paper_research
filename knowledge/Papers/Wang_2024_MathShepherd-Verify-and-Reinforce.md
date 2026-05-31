---
type: paper
title: 'Math-Shepherd: Verify and Reinforce LLMs Step-by-step without Human Annotations'
authors:
- Peiyi Wang
- Lei Li
- Zhihong Shao
- R.X. Xu
- Damai Dai
- Yifei Li
- Deli Chen
- Y. Wu
- Zhifang Sui
year: 2024
venue: ACL 2024 (Long Papers)
venue_tier: tier_1
url: https://arxiv.org/abs/2312.08935
arxiv_id: '2312.08935'
code_repo: https://huggingface.co/peiyi9979/math-shepherd-mistral-7b-prm (PRM 权重);
  https://huggingface.co/datasets/peiyi9979/Math-Shepherd (数据集)
status: extracted
---

## Claim
提出 Math-Shepherd: 首个无需人工标注即可训练的 process reward model (PRM)。核心思想是利用 Monte Carlo rollout 自动生成步骤正确性标签 —— 对每一步用 completer 模型采样 N 条后续推理路径, 根据最终答案是否正确统计该步的 potential。PRM 训练后用于 (1) Best-of-N reranking (在 MATH/GSM8K 上显著超越 ORM 与人标 PRM800K); (2) 步骤级 PPO 训练生成器。是整个 PRM 路线的起源文献。

## Research question
能否在不依赖昂贵人工步骤标注的前提下, 训练高质量的 process reward model? 这样的 PRM 是否可以同时用于验证 (reranking) 和强化学习 (step-level PPO) 以提升 LLM 数学推理能力?

## Method
(1) 数据构造: 用 LLemma-7B 等 completer 对 GSM8K/MATH 题目的 SFT 生成器输出的每一个中间步骤进行 N=8 次 Monte Carlo rollout, 得到 N 条后续推理路径; (2) 步骤标签: Hard Estimation (HE) 将步骤标为 1 当且仅当 N 条 rollout 中至少一条得到正确答案; Soft Estimation (SE) 则取 (正确路径数 / N) 作为软标签; (3) PRM 训练: 以步骤级 cross-entropy loss (HE) 或 MSE (SE) 在自动标注数据上微调 PRM (基于 Mistral-7B / DeepSeekMath-7B / LLaMA2-70B); (4) 用途 A: Best-of-N reranking, 对生成器采样的 N 个解按 PRM 各步打分聚合后取最高; (5) 用途 B: 步骤级 PPO, 将 PRM 每步的输出作为 dense process reward 送入 PPO 训练生成器。

## Evidence
- authors: arXiv 2312.08935 页面作者列表, ACL 2024 long.510
- key_contribution: 论文 Abstract: '敬请自动构造 process-wise supervision 突破人工标注瓶颈'
- advantage_computation: 论文 Section 4 (Step-level PPO): 沿用标准 PPO 的 GAE + value network, 核心贡献在于 PRM 提供的 dense per-step reward
- headline_metric: 论文 Abstract 与 Table 4: Mistral-7B 77.9→84.1 (GSM8K PPO), 28.6→33.0 (MATH PPO), +verification 89.1/43.5
- reward_source: 论文 Section 3: MC rollout + HE/SE 自动生成 step label, 训练 PRM
- ablation_dimensions: 论文 Section 5 Ablation: N=4/8/16 对比, HE vs SE, 不同 PRM 基座
- reproducibility: HuggingFace peiyi9979/Math-Shepherd 数据集与 mistral-7b-prm 权重公开
- base_model: 论文 Experiments 章节: Mistral-7B, DeepSeekMath-7B, LLaMA2-70B; completer LLemma-7B
- author_lab: 论文作者信息: Peiyi Wang (PKU), Zhihong Shao/Damai Dai/Deli Chen (DeepSeek-AI) 联合
- vs_grpo_delta: Table 2/4: Math-Shepherd PRM 在 Best-of-N 上超越 OpenAI PRM800K; 相对 ORM 提升 2-4pp

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT+RL (先 SFT 生成器, 再用 PRM 反馈的 step-level PPO 进一步强化)
- base_model: 生成器 / policy: Mistral-7B, DeepSeekMath-7B, LLaMA2-70B (SFT on MetaMATH); PRM: 同上规模; MC completer: LLemma-7B (在 MetaMATH 上微调)

## Sources
- https://arxiv.org/abs/2312.08935
- https://arxiv.org/html/2312.08935v1
- https://arxiv.org/pdf/2312.08935
- https://aclanthology.org/2024.acl-long.510/
- https://huggingface.co/papers/2312.08935
- https://huggingface.co/datasets/peiyi9979/Math-Shepherd
- https://ritvik19.medium.com/papers-explained-366-math-shepherd-234b1bdfbcae
- https://www.alphaxiv.org/overview/2312.08935
