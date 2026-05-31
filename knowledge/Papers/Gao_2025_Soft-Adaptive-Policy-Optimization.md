---
type: paper
title: Soft Adaptive Policy Optimization
authors:
- Chang Gao
- Chujie Zheng
- Xiong-Hui Chen
- Kai Dang
- Shixuan Liu
- Bowen Yu
- An Yang
- Shuai Bai
- Jingren Zhou
- Junyang Lin
year: 2025
venue: arXiv 2025
venue_tier: tier_4
url: https://arxiv.org/abs/2511.20347
arxiv_id: '2511.20347'
code_repo: 暂未公开代码仓库；SAPO 已集成到 Qwen3-VL 训练 pipeline，模型权重通过 Qwen3-VL 系列发布
status: extracted
---

## Claim
提出 Soft Adaptive Policy Optimization (SAPO)：用温度控制的平滑 sigmoid 门控 f_{i,t}(x) = (4/τ) · σ(τ(x-1)) 替代 GRPO 的 token-level hard clip 和 GSPO 的 sequence-level hard clip，形成连续 trust region；并采用不对称温度 (τ_pos=1.0 / τ_neg=1.05) 让负 advantage token 的梯度衰减更快以抑制负梯度扩散到大词表引起的不稳定。SAPO 在 Qwen3-30B-A3B MoE 与 Qwen3-4B Dense 上均比 GSPO / GRPO-R2 训练更稳、Pass@1 更高，且已实际用于训练 Qwen3-VL 系列。

## Research question
当少数 off-policy token 把整个 sequence 推出 GSPO 的 hard clip band 时，GSPO 会抹掉该 sequence 全部 (包含大量 near-on-policy token 的) 梯度，伤害样本效率。能否设计一个既保持 sequence 层级连贯 (sequence-coherent)、又能对单 token 精细降权 (token-adaptive) 的连续 trust region，取代 hard clipping 的脆弱性？

## Method
SAPO 的核心是把 PPO/GRPO/GSPO 里的 min(r·A, clip(r,1-ε,1+ε)·A) 硬剪裁替换为一个 sigmoid 平滑门：f_{i,t}(x) = σ(τ_{i,t}(x-1)) · (4/τ_{i,t})，其中 x = r_{i,t}(θ) 是 token 级重要性比，τ_{i,t} 按 advantage 正负分成 τ_pos 与 τ_neg (不对称设计)。其梯度权重 w_{i,t} = 4p(1-p) = sech²(τ/2 · (r-1))，在 r=1 处峰值为 1 (等价 unclipped)，偏离 1 时指数式平滑衰减，既防梯度消失也防大步更新。论文证明在小步 on-policy (A1) + 低序列内 log-ratio 方差 (A2) 假设下，SAPO 的 token 门会近似聚合为 sequence 门 sech²(τ/2 · log s_i(θ))，从而退化为一个带连续 trust region 的 GSPO-like 目标；当 A1/A2 被极端 token 破坏时，SAPO 退回 token 层面选择性降权，保留 near-on-policy token 的学习信号。不对称温度 τ_neg>τ_pos 的动机：正优势 token 梯度抬高自身 logit 而压低其他 token、局部化；负优势 token 则会扩散到整个大词表 (数十万 token)，大量无关 token logit 被抬高，在 off-policy 场景下极不稳定，故需更大 τ 让负梯度衰减更快。

## Evidence
- title: arXiv abs 2511.20347 标题 'Soft Adaptive Policy Optimization'
- authors: arXiv v2 作者列表：Chang Gao, Chujie Zheng, Xiong-Hui Chen, Kai Dang, Shixuan Liu, Bowen Yu, An Yang, Shuai Bai, Jingren Zhou, Junyang Lin (Qwen Team, Alibaba Inc.)
- key_contribution: 论文 Abstract + Section 3 完整 SAPO 目标函数 Equation (5)-(8)
- method_summary: 论文 Section 3 (核心公式) + Section 4 (与 GRPO/GSPO 的统一视角) + Section 4.1 (SAPO→GSPO 退化证明) + Section 4.2 (SAPO vs GRPO 硬剪裁)
- clip_strategy: 论文 Equation (6)：f_{i,t}(x) = σ(τ_{i,t}(x-1)) · 4/τ_{i,t}，τ_{i,t} 按 A_{i,t} 正负取 τ_pos / τ_neg
- base_model: 论文 Section 5.1：Qwen3-30B-A3B-Base cold-start 与 Figure 3 dense Qwen3-4B cold-start；Section 5.2：Qwen3-VL-30B-A3B preliminary cold-start
- benchmark_suite: 论文 Section 5.1：AIME25/HMMT25/BeyondAIME；Section 5.2：AIME25 (32 samples)、LiveCodeBench v6 (8 samples)、ZebraLogic、MathVision
- headline_metric: 论文 Figure 4 (Qwen3-30B-A3B-Base 上 SAPO vs GSPO/GRPO-R2)、Figure 5 (温度消融)、Figure 6 (Qwen3-VL-30B-A3B 四 benchmark 验证曲线)
- vs_grpo_delta: 论文 Section 5.1-5.2：'SAPO exhibits consistently stable learning and achieves higher final performance compared with GSPO and GRPO-R2, both of which experience early training collapse'；'SAPO does not rely on routing replay'
- stability_issue_addressed: 论文 Section 1-3：高方差 token importance ratio、MoE 路由异质性、硬剪裁脆弱性；Section 3 '负梯度扩散到大词表' 的推导 Equation (9)
- effective_tricks: Figure 5 温度消融 + Section 5.2 Qwen3-VL 跨 size/架构收益
- loss_aggregation: 论文 Equation (5) 即 1/G · Σ_i 1/|y_i| · Σ_t f_{i,t}·A_{i,t}
- advantage_computation: 论文 Equation (2) 与 GRPO 一致：A_i = (R_i - mean)/std

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: pure RL / RLVR (cold-start 后直接上 RL，数学与多模态推理)
- base_model: 控制实验: Qwen3-30B-A3B-Base (MoE，cold-start 后) 与 Qwen3-4B (dense，cold-start 后)；大规模应用: Qwen3-VL-30B-A3B (多模态 MoE，preliminary cold-start checkpoint) 以及 Qwen3-VL 系列多个 size / MoE+dense 架构

## Sources
- https://arxiv.org/abs/2511.20347
- https://arxiv.org/html/2511.20347v2
- https://huggingface.co/papers/2511.20347
- https://www.alphaxiv.org/overview/2511.20347
- https://x.com/Alibaba_Qwen/status/1998300361514500554
- https://qwen.ai/blog?id=sapo
