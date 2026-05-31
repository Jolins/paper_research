---
type: paper
title: 'Open-Reasoner-Zero: An Open Source Approach to Scaling Up Reinforcement Learning
  on the Base Model'
authors:
- Jingcheng Hu
- Yinmin Zhang
- Qi Han
- Daxin Jiang
- Xiangyu Zhang
- Heung-Yeung Shum
year: 2025
venue: arXiv 2503.24290 (2025-03) / NeurIPS 2025 (后被接收)
venue_tier: tier_4
url: https://arxiv.org/abs/2503.24290
arxiv_id: '2503.24290'
code_repo: https://github.com/Open-Reasoner-Zero/Open-Reasoner-Zero
status: extracted
---

## Claim
提出 Open-Reasoner-Zero (ORZ) —— 首个完全开源的大规模 reasoning RL 训练配方。核心发现: (1) vanilla PPO + GAE(λ=1,γ=1) + rule-based reward + **完全移除 KL regularization** 就能在 Qwen2.5-32B base 上复现 DeepSeek-R1-Zero 的 reasoning scaling 现象，无需任何复杂 trick；(2) PPO 明显优于 GRPO，GRPO 在约 240 step 发生训练崩溃而 PPO 保持稳定；(3) 在相同 base 模型 Qwen2.5-32B 上，ORZ 在 AIME 2024 / MATH 500 / GPQA Diamond 全面超过 DeepSeek-R1-Zero-Qwen-32B，且训练步数仅 1/10；(4) 完整开源代码、数据 (ORZ-57k/129k)、模型权重 (0.5B/1.5B/7B/32B)、critic 权重、训练配方，是目前最具可复现性的 RLVR baseline 之一。

## Research question
最简单的 RL 配方 (vanilla PPO + rule reward + 无 KL) 是否足以在 base model 上复现 R1-Zero 式 reasoning scaling？PPO 相对 GRPO 的稳定性优势来自何处？

## Method
ORZ 基于 vanilla PPO 但做若干关键简化以验证 minimalism 假设: (1) **完全移除 KL regularization**——不加 KL penalty 也不加 KL loss，对应 β=0；(2) **GAE λ=γ=1**，即优势退化为 Â_t = R - V_φ(s_t)，跨 token 等价于最终 reward 减去 per-state value 预测，避免 TD 误差累积；(3) **独立 critic 网络** (policy/value 不共享权重)，value head 从 U(-√5, √5) 随机初始化，每 iteration 做 12 步 mini-batch 优化；(4) **严格 on-policy**，一次 generation 对应一次 policy update，128 prompt × 64 response/prompt，temperature=top_p=1.0；(5) **对称 clipping ε=0.2** (PPO 标准，无 clip-higher)；(6) **rule-based binary reward** 从 <answer></answer> 标签抽取答案做 exact match (1/0)，无 format reward；(7) **无 entropy bonus / 无 adaptive clipping**。论文核心 ablation 证明: λ=0.95 会导致长度动力学坍塌；KL penalty 与 KL loss 都会降低稳定性；7.5k MATH-train 规模过小时训练早早 plateau，57k 数据持续改善。PPO vs GRPO 的差异归因于 learned critic 能识别 repetitive pattern 并给其低 value，GRPO 因缺乏 per-token value 难以区分 repetitive loop 中的 'correct' 样本与真正正确样本，导致 240 step 附近 reward collapse 与 repetition rate 飙升至 1.0。

## Evidence
- key_contribution: arXiv 2503.24290 Abstract: 'vanilla PPO with GAE (λ=1, γ=1) and straightforward rule-based rewards, without any KL regularization, is sufficient to scale up both benchmark performance and response length'
- base_algorithm: arXiv 2503.24290 §Method Equation 2: min(ρ_t(θ)Â_t, clip(ρ_t(θ), 1-ε, 1+ε)Â_t) — 标准 PPO clipped surrogate
- advantage_computation: arXiv 2503.24290 §Method Equation 4: Â_t = R - V_φ(s_t) (GAE 退化 λ=γ=1)
- kl_handling: arXiv 2503.24290 §Method 明确声明: 'We explicitly remove KL-penalty and KL-loss terms'
- headline_metric: arXiv 2503.24290 Table / Figure 3: ORZ-32B AIME 2024 = 48.1, MATH-500 = 92.2, GPQA Diamond = 55.5; ORZ-7B AIME 2024 = 17.9, MATH-500 = 81.4, GPQA Diamond = 36.6
- vs_grpo_delta: arXiv 2503.24290: ORZ-32B vs DeepSeek-R1-Zero-Qwen-32B: AIME 48.1 vs 47.0, MATH500 92.2 vs 91.6, GPQA-D 55.5 vs 55.0, 训练步数 1/10。Figure 7 展示 GRPO 在 ~240 step 发生 reward collapse 与 repetition rate → 1.0
- reward_source: arXiv 2503.24290: binary rule-based reward 从 <answer></answer> 标签抽取
- critic_used: arXiv 2503.24290: 'policy and critic networks do not share weights', 'value head randomly initialized from U(-√5, √5)', critic LR = 5e-6，12 mini-batch 优化
- sampling_strategy: arXiv 2503.24290: '128 unique prompts per generation step, 64 responses per prompt, temperature and top-p both 1.0, strict on-policy'
- ineffective_tricks_KL: arXiv 2503.24290 §Ablation: KL removal > KL-loss > KL-penalty 稳定性排序
- ineffective_tricks_lambda: arXiv 2503.24290 §Ablation: 'λ=1.0 outperforms λ=0.95, with latter showing collapsed length dynamics'
- effective_tricks_PPO_vs_GRPO: arXiv 2503.24290 §Method: 'PPO achieves notably more robust advantage estimation compared to GRPO. Lacking a dedicated value network, GRPO struggles to distinguish genuinely correct responses from those occurring within negative patterns'

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RL-zero (直接从 base model 开始的纯 RLVR，无 SFT warm-up，无 instruction tuning)
- base_model: Qwen2.5-32B base (主实验) + Qwen2.5-0.5B/1.5B/7B base (scaling 验证)

## Sources
- https://arxiv.org/abs/2503.24290
- https://arxiv.org/pdf/2503.24290
- https://arxiv.org/html/2503.24290
- https://arxiv.org/abs/2503.24290v1
- https://github.com/Open-Reasoner-Zero/Open-Reasoner-Zero
- https://huggingface.co/papers/2503.24290
- https://huggingface.co/datasets/Open-Reasoner-Zero/orz_math_72k_collection_extended
- https://huggingface.co/Open-Reasoner-Zero/Open-Reasoner-Zero-0.5B
- https://openreview.net/pdf?id=NFM8F5cV0V
- https://www.marktechpost.com/2025/02/24/open-reasoner-zero-an-open-source-implementation-of-large-scale-reasoning-oriented-reinforcement-learning-training/
