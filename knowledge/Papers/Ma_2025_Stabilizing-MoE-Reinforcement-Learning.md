---
type: paper
title: Stabilizing MoE Reinforcement Learning by Aligning Training and Inference Routers
authors:
- Wenhan Ma
- Hailin Zhang
- Liang Zhao
- Yifan Song
- Yudong Wang
- Zhifang Sui
- Fuli Luo
year: 2025
venue: arXiv preprint (2025-10) — 同步提交 OpenReview 6LORvHYkV3
venue_tier: tier_4
url: https://arxiv.org/abs/2510.11370
arxiv_id: '2510.11370'
status: extracted
---

## Claim
提出 Rollout Routing Replay (R3)：从推理引擎记录 MoE 专家路由决策，在训练前向过程中强制重放相同路由，从源头消除 MoE 模型在 RL 训练中 training-inference router 不一致问题。R3 可与 GRPO/GSPO/DAPO 正交组合，在 Qwen3-30B-A3B 上显著优于 GSPO 与 TIS，防止训练崩溃。被 Zheng et al. 2025 (arXiv 2512.01374, Qwen Team) 从一阶近似理论角度证明为 MoE off-policy RL 的必需组件之一。

## Research question
MoE 模型在 RL 训练中，推理引擎（SGLang/vLLM）与训练引擎（Megatron）的专家路由为何不一致？这种不一致如何导致 token-level IS 比率失效、训练崩溃？能否通过强制对齐路由来解决？

## Method
核心观察：对 Qwen3-30B-A3B 测量发现训练-推理引擎之间约 10% 的路由器选择不同专家，导致 94% 的 tokens 在至少一层 MoE 选择了不同专家，训练-推理 KL 散度 (1.535×10⁻³) 显著高于 Dense 基线 Qwen3-8B (6.4×10⁻⁴)。R3 机制：(1) 在 rollout 阶段推理引擎生成时记录每层每 token 的 TopK 路由掩码 I_infer；(2) 训练前向时 MoE 层不使用 I_train=TopKMask(s_train, K) 而改用 I_infer 作为硬 mask，softmax 仍在 s_train 上计算以保留梯度流：g_replay,i = I_infer,i·exp(s_train,i) / Σ_j I_infer,j·exp(s_train,j)，输出 y_replay = Σ g_replay,i · E_i(x_train)。路由掩码可与 KV cache 一同缓存，与 prefix cache 无缝集成，支持 multi-turn rollout。R3 在 MoE 层级操作，与 policy update 层级的 GRPO/GSPO/DAPO 正交，可即插即用。

## Evidence
- title: arXiv 2510.11370 标题页
- authors: arXiv HTML 作者列表, Xiaomi LLM-Core + Peking University 双单位
- year: arXiv v1 2025-10-13, v2 2025-10-21
- venue: arXiv preprint; 同步 OpenReview forum 6LORvHYkV3
- arxiv_id: 2510.11370
- author_lab: arXiv HTML 作者单位：'done during an internship at Xiaomi Corporation'，'Peking University, State Key Laboratory of Multimedia Information Processing'
- key_contribution: Abstract + §1 Introduction；R3 正式名 Rollout Routing Replay
- method_summary: §3 Method 部分 g_replay 公式；§3.x R3 vs R2 对比；Prefix caching 集成讨论
- advantage_computation: 沿用 GRPO/GSPO; R3 为 MoE 层级正交技术
- importance_ratio_level: §3 讨论与 GRPO (token-level) 与 GSPO (sequence-level) 的正交性
- clip_strategy: 实验节列出 GRPO/GSPO/TIS 的 ε 设置 (GRPO ε_low=0.2/ε_high=0.27; GSPO ε_low=3e-4/ε_high=4e-4; TIS C=2)
- sampling_strategy: §4 实验设置: SGLang/Megatron-LM/VeRL, batch 256, n=8, 2048 samples/round
- reward_source: §4 数据集: BigMath + ORZ 等公开可验证数学题约 10 万题
- base_model: §4 Qwen3-30B-A3B Base 与 SFT + Qwen3-8B Dense 对照
- benchmark_suite: Table 1 标题: AIME24/AIME25 (Avg@32), AMC23 (Avg@16), MATH500 L5 (Avg@4)
- headline_metric: Table 1 具体数字: GRPO=48.84, GSPO=66.76, GRPO+R3=68.05, GSPO+R3=69.00 (Multi Base)；GRPO+R3=71.83 (Single SFT); Single Base 数值类似
- vs_grpo_delta: Table 1 各行 delta 计算
- stability_issue_addressed: §2 Analysis: 10% routers differ, 94% tokens differ in at least one layer; KL 1.535e-3 → 7.5e-4; F(τ=2) > 0.1 → < 1e-4
- effective_tricks: §4 Experiments: 崩溃 step 对比 (GRPO step 60-120, TIS step 105, R3 no collapse)
- ineffective_tricks: Table 1: GRPO+TIS+R3 < GRPO+R3 证明 TIS+R3 冗余
- base_algorithm: §3 R3 形式化与 GRPO/GSPO 的正交叠加

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR
- base_model: Qwen3-30B-A3B-Base 与 Qwen3-30B-A3B-SFT (MoE, 30B 总参, 3B active)；Dense 对照组为 Qwen3-8B

## Sources
- https://arxiv.org/abs/2510.11370
- https://arxiv.org/html/2510.11370v1
- https://huggingface.co/papers/2510.11370
- https://openreview.net/forum?id=6LORvHYkV3
- https://openreview.net/pdf/4b6ae1cb9996eaa2f9b6ad66015bba402a1d7608.pdf
- https://www.researchgate.net/publication/396459237_Stabilizing_MoE_Reinforcement_Learning_by_Aligning_Training_and_Inference_Routers
- https://www.emergentmind.com/topics/rollout-routing-replay-r3
- https://arxiv.org/html/2512.01374v3
- https://huggingface.co/XiaomiMiMo/MiMo-V2-Flash
