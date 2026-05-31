---
type: paper
title: 'VinePPO: Unlocking RL Potential For LLM Reasoning Through Refined Credit Assignment'
authors:
- Amirhossein Kazemnejad
- Milad Aghajohari
- Eva Portelance
- Alessandro Sordoni
- Siva Reddy
- Aaron Courville
- Nicolas Le Roux
year: 2024
venue: ICML 2025 (arXiv 预印本 2024-10)
venue_tier: tier_1
url: https://arxiv.org/abs/2410.01679
arxiv_id: '2410.01679'
code_repo: https://github.com/McGill-NLP/VinePPO
status: extracted
---

## Claim
系统实证 PPO 中 value network 在多步推理任务上的信用分配能力显著弱，甚至与随机 baseline 接近（在识别正确 vs 错误 reasoning step 上表现近 chance level）。提出 VinePPO——利用语言环境可重置 (resettable) 的独特性质，对每个 reasoning step 做 K 条 MC rollout 并平均 return 作为无偏 value 估计，完全替代 critic 网络。在 RhoMath-1.1B 和 DeepSeekMath-7B 上，VinePPO 在 MATH/GSM8K 上 peak test accuracy 一致高于 PPO、RestEM、DPO-Positive、RLOO 等 baseline，且达到 PPO peak 所需梯度步数至多 9× 更少、wall-clock 时间至多 3.0× 更短。

## Research question
PPO 的 value network 真的能为 LLM 多步推理提供有效的 step 级信用分配吗？若 value network 其实做不到更好于随机，那么只要把 value 替换成更准的估计，PPO 能否解锁被低估的 RL 潜力？

## Method
VinePPO 保留 PPO 的 clip surrogate loss 与 per-token 重要性比框架，但把 GAE+value network 的 advantage 估计换为 Monte-Carlo Vine 估计：对生成轨迹按 reasoning step 切分（按换行或解题步骤边界分组），在每个 step 起始状态 s_t 利用语言环境可重置特性直接 re-feed partial context，并从当前 policy π_θ 采 K 条独立 rollout（默认 K=9），用平均终端 reward 作为 V̂_MC(s_t) = (1/K) Σ R(η_k)。Advantage 写为 Â(s_t, a_t) = V̂_MC(s_{t+1}) − V̂_MC(s_t)，并共享到该 reasoning step 内所有 token。训练完全不使用 value/critic 网络，因此省掉 ~N 参数的 critic 及其优化开销；KL 以 per-token KL penalty 形式出现在目标函数中（β·KL[π_θ‖π_ref]）；reward 为终端二值正确性奖励（1/0）。PPO 的其他组件（per-token ratio clipping ε=0.2、per-token loss 平均、on-policy sampling）均不变。

## Evidence
- advantage_computation: arXiv 2410.01679 Section 4 + Figure 4，V̂_MC 公式见 Section 4；K=9 默认值见 Section 5
- critic_used: arXiv 2410.01679 Abstract + Section 3：'without relying on a separate critic'，用 MC-based unbiased estimates 替代
- headline_metric: arXiv 2410.01679 Figure 4 (RhoMath-1.1B / DeepSeekMath-7B 在 MATH 与 GSM8K 上对 PPO/VinePPO 的 peak test accuracy 对比)；数值为从 Figure 读取的近似值
- vs_grpo_delta: arXiv 2410.01679 Abstract + README：'RhoMath 1.1B and DeepSeekMath 7B require about 3.0x and 1.51x less time and 9x and 2.8x fewer steps compared to PPO'
- reward_source: arXiv 2410.01679 Section 5：'We adopt a binary task reward ℛ that evaluates final answer correctness against ground truth'
- stability_issue_addressed: arXiv 2410.01679 Section 7 + 摘要：'value network performs near chance levels for most of the training'
- effective_tricks: arXiv 2410.01679 Section 4 (reasoning step 分组) + Section 5 (K=9 ablation) + McGill-NLP/VinePPO src/treetune/episode_generators/math_episode_generator_with_mc_advantages.py
- base_model: McGill-NLP/VinePPO README：'DeepSeekMath 7B (with SFT variants for GSM8K and MATH), RhoMath 1.1B (with SFT variants for GSM8K and MATH)'
- compute_cost: McGill-NLP/VinePPO README：'Rho models: 4x A100 80GB GPUs, DeepSeek models: 8x H100 80GB GPUs'
- reproducibility: McGill-NLP/VinePPO 完整 repo 含代码、configs (Jsonnet)、SFT checkpoint 于 HuggingFace

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT+RL（先在 GSM8K/MATH 训练集做 SFT，再进入 RL 阶段；任务为 RLVR 的数学推理）
- base_model: RhoMath-1.1B（SFT 于 GSM8K/MATH 子集）与 DeepSeekMath-7B（SFT 于 GSM8K/MATH 子集）两条模型家族；每个家族的 GSM8K 和 MATH 有独立 SFT checkpoint

## Sources
- https://arxiv.org/abs/2410.01679
- https://arxiv.org/html/2410.01679v2
- https://github.com/McGill-NLP/VinePPO
- https://github.com/McGill-NLP/VinePPO/blob/main/README.md
- https://icml.cc/virtual/2025/poster/45526
- https://proceedings.mlr.press/v267/kazemnejad25a.html
- https://openreview.net/forum?id=Myx2kJFzAn
- https://www.semanticscholar.org/paper/5652ec62eb6aee72e09f6c38704b3187972a0589
- https://www.themoonlight.io/en/review/vineppo-unlocking-rl-potential-for-llm-reasoning-through-refined-credit-assignment
