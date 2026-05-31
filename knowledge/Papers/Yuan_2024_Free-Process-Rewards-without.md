---
type: paper
title: Free Process Rewards without Process Labels
authors:
- Lifan Yuan
- Wendi Li
- Huayu Chen
- Ganqu Cui
- Ning Ding
- Kaiyan Zhang
- Bowen Zhou
- Zhiyuan Liu
- Hao Peng
year: 2024
venue: ICML 2025
venue_tier: tier_1
url: https://arxiv.org/abs/2412.01981
arxiv_id: '2412.01981'
code_repo: https://github.com/PRIME-RL/ImplicitPRM
status: extracted
---

## Claim
提出 Implicit PRM：证明只用 response 级 outcome label 训练的 ORM，只要将 reward 参数化为 log π_φ/π_ref，即可在 token 级天然得到 process reward，无需任何 step 级标注或 MCTS rollout。是 PRIME (2502.01456) 作为 GRPO reward 源的直接理论前置，将 PRM 从 '昂贵标注 / MCTS 构造' 解放为 '零新增数据成本'。

## Research question
能否不依赖 step 级标注或 MCTS 搜索构造的 process supervision，仅用 outcome label 就训练出有效的 process reward model？

## Method
把 outcome reward 参数化为策略与参考模型的 log 似然比 r_φ(y) = β·log[π_φ(y)/π_ref(y)]（DPO 视角）。命题 3.1 证明该参数化下 Q^t_φ(y_<t, y_t) = β·log E[exp(r_φ(y)/β)]，是 outcome reward 在 prefix 下的精确期望。因而 q^t_φ − q^(t-1)_φ = β·log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)] 就是 token 级 process reward——无需 step label 即可获得。作者在 CE / DPO / KTO / NCA 四种 loss 下均验证有效。作为 RL 的 reward 源时（PRIME 使用），只需用 CE loss 训 ORM，前向两次（policy + ref）即可得 token 级密集 reward。

## Evidence
- title: arxiv 2412.01981 标题 + ICML 2025 proceedings 标题一致
- authors: arxiv abs 页 + Tsinghua C3I 官方页 + ICML 作者列表交叉确认
- venue: icml.cc/virtual/2025/poster/46278 + proceedings.mlr.press/v267/yuan25c.html 确认 ICML 2025
- reward_formula: arxiv html v1 Proposition 3.1 与 PRIME (2502.01456) 交叉引用，两文公式一致: r_φ(y_t) = β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)]
- base_model_and_data: GitHub PRIME-RL/ImplicitPRM README 明示 Llama-3.1-8B-Instruct + 33K UltraInteract math rollouts
- headline_metric: arxiv html v1 Table 1: DPO 50.4% / CE 48.4% / NCA 49.4% / KTO 45.7% / Math-Shepherd 47.8% (三 generator 平均 Best-of-64 MATH-500)
- efficiency_gains: arxiv html v1 Table / 讨论: 38.6-38.8× FLOPs 节约 (CE)，146.5× (DPO @ 8 responses)
- loss_functions: arxiv abs + html v1 讨论 CE/DPO/KTO/NCA 四种
- ineffective_tricks: arxiv html v1 Section 5 讨论：添加 Math-Shepherd step label 无增益；off-domain instruction 有害；KTO 作为 PRM 最弱但 policy 提升最佳
- reproducibility: GitHub PRIME-RL/ImplicitPRM 与 lifan-yuan/ImplicitPRM README
- prime_integration: arxiv html 2502.01456v1 PRIME 方法节明示采用 r_φ = β log(π_φ/π_ref) 作为 GRPO reward 源

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: PRM training (非 RL 本身，而是作为 RL reward 的来源)
- base_model: Llama-3.1-8B-Instruct (PRM 的起点与 reference model)；下游 generator 评估使用三个模型（具体列表见原文 Table 1）

## Sources
- https://arxiv.org/abs/2412.01981
- https://arxiv.org/html/2412.01981v1
- https://icml.cc/virtual/2025/poster/46278
- https://proceedings.mlr.press/v267/yuan25c.html
- https://openreview.net/forum?id=8ThnPFhGm8
- https://github.com/PRIME-RL/ImplicitPRM
- https://github.com/lifan-yuan/ImplicitPRM
- https://deep-diver.github.io/ai-paper-reviewer/paper-reviews/2412.01981/
- https://c3i.ee.tsinghua.edu.cn/en/publication/lifan_yuan_free-process-rewards-without-process-labels_arxiv2024/
- https://arxiv.org/html/2502.01456v1 (PRIME 交叉验证)
