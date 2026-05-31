---
type: paper
title: 'Back to Basics: Revisiting REINFORCE-Style Optimization for Learning from
  Human Feedback in LLMs'
authors:
- Arash Ahmadian
- Chris Cremer
- Matthias Gallé
- Marzieh Fadaee
- Julia Kreutzer
- Olivier Pietquin
- Ahmet Üstün
- Sara Hooker
year: 2024
venue: ACL 2024 (Long Papers)
venue_tier: tier_1
url: https://arxiv.org/abs/2402.14740
arxiv_id: '2402.14740'
code_repo: https://huggingface.co/collections/vwxyzjn/rloo-ppov2-tl-dr-summarize-checkpoints-66679a3bfd95ddf66c97420d
  (TRL 官方实现与检查点)
status: extracted
---

## Claim
论证 PPO 中的诸多组件 (value function、GAE、clipping 等) 在 RLHF 场景下并非必要; 提出 RLOO (REINFORCE Leave-One-Out), 使用 k 个同 prompt 采样中去除当前样本的其余 k-1 个样本的平均 reward 作为无偏 baseline, 以极简的 REINFORCE-style 目标同时击败 PPO 与 DPO; 是后续 critic-free / group-based advantage (GRPO 等) 路线的历史起源文献。

## Research question
在 RLHF 场景下, PPO 的哪些组件 (value function / GAE / clipping / token-level modeling) 是真正必需的? 是否可以用更简单的 REINFORCE-style 算法取得更好效果?

## Method
RLOO 将整条 completion 视为单个 action (sequence-level), 采用经典 REINFORCE 的 policy gradient ∇logπ(y|x) · (R-b)。关键创新在于 baseline b 的构造: 对同一 prompt 采样 k 个 completion, 第 i 个样本的 baseline 为其他 k-1 个样本 reward 的均值 (leave-one-out), 这是无偏且方差较低的估计。KL 惩罚作为 per-token reward 项加入到最终奖励中, 不再使用独立的 value network 与 GAE。相对 PPO, RLOO 去掉了 critic 与 clipping, 只保留 policy 与 reference 两个核心模型, vRAM 节省 50-70%, 在 Pythia 6.9B 上训练速度快约 3 倍。

## Evidence
- authors: arXiv 2402.14740 页面作者列表
- key_contribution: 论文 Abstract; Ahmadian et al. 2024 引言部分明确声明 PPO 的 motivational principles 在 RLHF 下不再关键
- advantage_computation: HuggingFace TRL 官方博客 putting_rl_back_in_rlhf_with_rloo 中给出 baseline = (rlhf_reward.sum(0) - rlhf_reward) / (rloo_k - 1) 的实现代码
- headline_metric: ACL 2024 Long Paper PDF Table 1: RLOO (k=4) TL;DR 77.9%, HH-Pythia 43.7%, HH-Llama 64.1%
- vs_grpo_delta: Table 1 计算: 77.9-67.6=10.3pp, 43.7-29.2=14.5pp, 64.1-32.0=32.1pp
- compute_cost: HuggingFace putting_rl_back_in_rlhf_with_rloo 博客: 50-70% vRAM 节省, 2-3× 速度提升
- kl_handling: HuggingFace TRL 代码: per_token_reward[-1] += score_from_rm, KL 作为 per-token reward 项
- effective_tricks: 论文 Ablation 章节: clipping 触发率 < 5%, 高方差无偏估计 (λ=1.0) 最佳
- base_model: 论文 Experimental Setup 章节: Pythia-1B/6.9B, LLaMA-7B
- benchmark_suite: 论文 Experimental Setup 章节: TL;DR Summarize (116k/93k), Anthropic HH (112k)

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLHF
- base_model: Pythia-6.9B, Pythia-1B, LLaMA-7B (SFT 后的 checkpoint 作为初始策略)

## Sources
- https://arxiv.org/abs/2402.14740
- https://arxiv.org/html/2402.14740
- https://aclanthology.org/2024.acl-long.662/
- https://aclanthology.org/2024.acl-long.662.pdf
- https://huggingface.co/blog/putting_rl_back_in_rlhf_with_rloo
- https://huggingface.co/papers/2402.14740
