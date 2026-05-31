---
type: paper
title: Group Sequence Policy Optimization
authors:
- Chujie Zheng
- Shixuan Liu
- Mingze Li
- Xiong-Hui Chen
- Bowen Yu
- Chang Gao
- Kai Dang
- Yuqiong Liu
- Rui Men
- An Yang
- Jingren Zhou
- Junyang Lin
year: 2025
venue: arXiv preprint (2507.18071)
venue_tier: tier_4
url: https://arxiv.org/abs/2507.18071
arxiv_id: '2507.18071'
code_repo: '[uncertain]（论文与 Qwen 官方博客均未给出独立代码仓库；算法已用于 Qwen3 系列的大规模 RL 训练，但 GSPO 专用
  repo 未公开）'
status: extracted
---

## Claim
指出 GRPO 训练不稳定的根源在于 token-level importance ratio 与 sequence-level reward 的 unit 不匹配——重要性采样理论要求在 behavior 分布上对多个样本求期望以校正权重，但 GRPO 在每个 token 位置只用单样本做 off-policy 校正，引入高方差噪声并在长序列上累积。GSPO 提出以 sequence likelihood 的长度归一化几何平均作为 importance ratio，在 sequence 级别做 clipping / rewarding / optimization，使优化单位与奖励单位对齐。该设计特别解决了 MoE 模型在 GRPO 下因 expert routing 漂移导致 token-level ratio 剧烈波动的不收敛问题，从而无需 Routing Replay hack，并直接支撑了 Qwen3（Instruct/Coder/Thinking）的大规模 RL 训练。

## Research question
GRPO 类方法在大模型特别是 MoE 架构上出现的训练不稳定和 routing 漂移问题，是否来自 token-level importance ratio 的理论滥用？若在 sequence 级别做重要性校正与 clipping 是否能同时提升稳定性与效率？

## Method
GSPO 把 importance ratio 从 token-level 重定义为 sequence-level：对每个响应 y_i，ratio 为 s_i(θ) = (π_θ(y_i|x)/π_θ_old(y_i|x))^(1/|y_i|)，等价于 token 对数比的长度归一化几何平均 exp(1/|y_i| Σ_t log π_θ(y_i,t|...)/π_θ_old(y_i,t|...))。优化目标为 J_GSPO(θ) = E[1/G Σ_i min(s_i(θ)·Â_i, clip(s_i(θ), 1-ε, 1+ε)·Â_i)]，其中 Â_i = (r(x,y_i) - mean({r}))/std({r}) 沿用 GRPO 的 group-relative 归一化。clipping 在整条 response 上进行（而非逐 token）。论文还提出 GSPO-token 变体，允许 token 粒度的 advantage 定制但保持 sequence-level 的 ratio 骨架，通过 stop-gradient 实现（s_{i,t}(θ) = sg[s_i(θ)]·π_θ(y_i,t)/sg[π_θ(y_i,t)]）。KL 项在论文中被显式省略以简化叙述（not the focus）。

## Evidence
- title: arXiv abs 2507.18071
- authors: arXiv abs 2507.18071 (12 authors, Qwen Team)
- author_lab: Qwen Team, Alibaba Inc. (arXiv html v2 author list)
- key_contribution: arXiv v2 HTML §1 Introduction + §3 Method motivation + Qwen blog
- advantage_computation: arXiv v2 HTML §3, Â_i 公式（group mean-std 归一化）
- importance_ratio_level: arXiv v2 HTML §3, s_i(θ) 长度归一化几何平均公式（sequence-level）
- clip_strategy: arXiv v2 HTML §3-4, sequence-level clipping + §5.2 clipping fraction 观测，ε 阈值 3e-4/4e-4
- loss_aggregation: arXiv v2 HTML §3, J_GSPO 公式 1/G Σ_i
- kl_handling: arXiv v2 HTML §3 末注: 'omit the KL regularization term hereinafter for brevity'
- sampling_strategy: arXiv v2 HTML §3, G=4 responses per query, 4 mini-batch 切分
- critic_used: 继承 GRPO，arXiv v2 HTML §3 未引入 value head
- base_model: arXiv v2 HTML §4 Experiments: Qwen3-30B-A3B-Base (48 layers) + Qwen3 系列 (Qwen 官方博客)
- benchmark_suite: arXiv v2 HTML §4: AIME'24 (Pass@1 over 32), LiveCodeBench (Pass@1 over 8), CodeForces Elo
- headline_metric: arXiv v2 HTML Figure 1 (GSPO vs GRPO 训练曲线), Figure 3 (MoE Routing Replay 依赖), §5.2 clipping fraction 观测
- vs_grpo_delta: Figure 1 曲线对比 + §3 MoE expert 10% 漂移数据
- stability_issue_addressed: arXiv v2 HTML §3 MoE expert routing 分析 + Figure 3 Routing Replay 对比
- effective_tricks: arXiv v2 HTML §3 公式 + §5.2 clipping fraction 观测
- reproducibility: Qwen 官方博客 (https://qwenlm.github.io/blog/gspo/) 确认用于 Qwen3 Instruct/Coder/Thinking

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR（可验证奖励的强化学习；用于数学推理与编程任务的大规模 post-training）
- base_model: Qwen3-30B-A3B-Base（MoE 模型，48 层）cold-start 微调后作为 RL 起点；GSPO 同时用于 Qwen3 系列（Instruct / Coder / Thinking）的大规模 RL post-training

## Sources
- https://arxiv.org/abs/2507.18071
- https://arxiv.org/html/2507.18071v2
- https://arxiv.org/pdf/2507.18071
- https://qwenlm.github.io/blog/gspo/
- https://huggingface.co/papers/2507.18071
- https://x.com/Alibaba_Qwen/status/1949412072942612873
