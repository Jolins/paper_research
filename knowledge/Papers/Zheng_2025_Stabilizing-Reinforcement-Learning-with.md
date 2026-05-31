---
type: paper
title: 'Stabilizing Reinforcement Learning with LLMs: Formulation and Practices'
authors:
- Chujie Zheng
- Kai Dang
- Bowen Yu
- Mingze Li
- Huiqiang Jiang
- Junrong Lin
- Yuqiong Liu
- Hao Lin
- Chencan Wu
- Feng Hu
- An Yang
- Jingren Zhou
- Junyang Lin
year: 2025
venue: arXiv preprint (2025-12)
venue_tier: tier_4
url: https://arxiv.org/abs/2512.01374
arxiv_id: '2512.01374'
status: extracted
---

## Claim
从一阶近似角度重新推导 token-level surrogate 对 sequence-level reward 的合理性条件：该近似仅在 training-inference discrepancy 和 policy staleness 同时最小化时成立。以此原理解释为何 importance sampling correction、clipping、以及 MoE 专用的 Routing Replay (R2/R3) 是稳定 RL 训练所必需的三要素。用 30B MoE 模型在数十万 GPU 小时上系统验证这套 recipe，并提出极简基线算法 MiniRL。

## Research question
在 LLM RL 中，为什么使用 token-level surrogate 优化 sequence-level reward 是合理的？在什么条件下合理？不同稳定化技巧（IS 校正、clipping、Routing Replay）为何必要且如何协同？

## Method
提出新的 RL with LLMs 理论框架：把 token-level IS-weighted REINFORCE 视为 sequence-level 目标的一阶 Taylor 展开。一阶近似的有效性依赖于 π_θ 与 μ_θ_old 差距足够小，该差距可分解为 training-inference discrepancy（训练/推理引擎数值差）与 policy staleness（rollout 策略与目标策略之差）。基于此提出 MiniRL：对 REINFORCE 加两处最小修改——(1) group-normalization 作为 advantage 估计；(2) decoupled PPO-style asymmetric clipping (ε_high=0.27, ε_low=0.2, 使用 π_θ_old 作为 proximal policy)。同时保留 token-level IS 校正 π_θ(y_t|x,y<t)/μ_θ_old(y_t|x,y<t) 与 Truncated IS (阈值 5)。对 MoE 模型，引入 Vanilla Routing Replay (R2) 与 Rollout Routing Replay (R3) 以固定推理期专家路由，恢复一阶近似的有效性。

## Evidence
- title: arXiv 2512.01374 title page
- authors: arXiv HTML page, 13 作者均来自 Qwen Team, Alibaba Inc
- year: arXiv submission 2025-12-03 (v1), v3 latest
- venue: arXiv preprint cs.CL/cs.LG
- arxiv_id: 2512.01374
- author_lab: arXiv HTML 作者单位行 'Qwen Team, Alibaba Inc'
- key_contribution: Abstract + §1 Introduction + §5 Conclusion，两条 contribution 明确列出
- method_summary: §2 Formulation, §3 Routing Replay, §4.1 MiniRL 定义 Eq (7)
- advantage_computation: §4.1 Â(x,y) = R(x,y) − E[R(x,y')]，脚注 3 明确 mean-only；§4.3 长度归一化为次优
- importance_ratio_level: Eq (3) token-level IS weight；§2.3 首次给出 token-level 作为 sequence-level 一阶近似的推导
- clip_strategy: §4.1 decoupled PPO，使用 π_θ_old 为 proximal policy；§4.2 ε_high=0.27, ε_low=0.2
- loss_aggregation: §4.3 Figure 1 证明无 length-norm 最优
- kl_handling: §4.2 报告 D_KL[μ_θ_old || π_θ_old] 作为诊断指标
- sampling_strategy: §4.2 B=64, G=16, mbs=1024; §4.4 N=2/4/8 off-policy
- critic_used: §2.1 明确不考虑 value-based setting
- reward_source: §4.2 4096 verified 数学题，binary reward R∈{0,1}
- base_model: §4.2 Qwen3-30B-A3B-Base
- benchmark_suite: §4.2 HMMT25/AIME25/AIME24, 30 题 each, avg@32
- headline_metric: §4.3 Figure 1 on-policy, §4.4 Figures 2-4 off-policy, §4.5 Figure 5 cold-start
- vs_grpo_delta: Appendix A GRPO/CISPO 对比；§4.3 ablation 结论
- compute_cost: §4.2 '5∼6 GPU 小时 per gradient step'，'hundreds of thousands of GPU hours'
- effective_tricks: §4.3 on-policy 结论 + §4.4 off-policy 结论
- ineffective_tricks: §4.3 Figure 1 length-norm 劣化；§4.3 footnote 5 R3 on-policy 无增益，与 Ma et al. 2025 结论相反；§4.5 Figure 5 cold-start 收敛
- stability_issue_addressed: §2.4 两大根源 (training-inference discrepancy + policy staleness)；§3.1 MoE expert routing 放大两者

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR
- base_model: Qwen3-30B-A3B-Base (30B MoE, 3B active)；Section 4.5 另用早期小型 Qwen3Next MoE 做 cold-start ablation

## Sources
- https://arxiv.org/abs/2512.01374
- https://arxiv.org/html/2512.01374
- https://arxiv.org/html/2512.01374v3
- https://arxiv.org/pdf/2512.01374
- https://huggingface.co/papers/2512.01374
- https://www.alphaxiv.org/resources/2512.01374v3
- https://chujiezheng.github.io/
