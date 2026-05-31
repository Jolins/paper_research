---
type: paper
title: 'MA-RLHF: Reinforcement Learning from Human Feedback with Macro Actions'
authors:
- Yekun Chai
- Haoran Sun
- Huang Fang
- Shuohuan Wang
- Yu Sun
- Hua Wu
year: 2024
venue: ICLR 2025 (accepted as conference paper); arXiv 2410.02743 (v1 2024-10-03,
  v2 2025-02-14)
venue_tier: tier_1
url: https://arxiv.org/abs/2410.02743
arxiv_id: '2410.02743'
code_repo: https://github.com/ernie-research/MA-RLHF
status: extracted
---

## Claim
把 RLHF 的 action 粒度从单 token 提升到 macro action (token 块),形成 Semi-MDP 框架: 每个 macro action 作为一次决策,使 reward 到 action 的时间距离显著缩短,缓解 token-level 长序列 credit assignment 的方差放大问题。在 summarization / dialogue / QA / code 四类任务上一致超过 vanilla RLHF,并且训练速度快 1.7-2 倍,不增加推理开销

## Research question
token-level PPO 在 RLHF 中受长距离 credit assignment 之苦,gradient 方差大且收敛慢;能否用 macro action (token 块) 作为中间粒度,在保留细粒度信用分配的同时降低 episode 有效长度?哪种 segmentation 方法 (n-gram / perplexity / parsing) 效果最好?

## Method
方法在 Semi-MDP 框架下工作: state s_τ={s_0,a_0,...,a_{t_τ-1}},macro action ω_τ={a_{t_τ},a_{t_τ+1},...,a_{t_{τ+1}-1}} 是一段连续 tokens。Macro advantage A^π(s_τ,ω_τ)=Q^π(s_τ,ω_τ)-V^π(s_τ),macro reward R_τ=Σ ρ^i r_{t_τ+i} (ρ=1)。重要性比在 macro action 级聚合: π_θ(ω_τ|s_τ)/π_θ_old(ω_τ|s_τ)=Π_t π_θ(a_t|a_<t)/π_θ_old(a_t|a_<t) (即 macro 内每 token 概率的连乘)。MA-PPO loss: E_τ[min(ratio·Â_τ, clip(ratio,1-ε,1+ε)·Â_τ)],clipping 发生在 macro action 粒度。核心 trick 是 segmentation: 提供 n-gram (固定长度 n∈{3,5,10,∞})、perplexity-based (PBS: 加入 token 使 ppl 上升即终止)、parsing-based (constituency parser DFS,每非终端节点阈值 C=5) 三种 segmenter。与 GSPO (sequence-level) 和 DAPO (token-level clip-higher) 构成 granularity 光谱的完整三点 (sequence / macro / token)

## Evidence
- title/authors/venue: arXiv 2410.02743 v2; ICLR 2025 poster page; Yekun Chai 个人主页
- semi_mdp_formalism: arxiv html v2 Section 3: state s_τ={s_0,a_0,...,a_{t_τ-1}}, macro action ω_τ={a_{t_τ},...,a_{t_{τ+1}-1}}
- advantage_computation: v2 Eq: A^π(s_τ,ω_τ)=Q^π(s_τ,ω_τ)-V^π(s_τ), R_τ=Σ ρ^i r_{t_τ+i} with ρ=1
- importance_ratio: π_θ(ω_τ|s_τ)/π_θ_old(ω_τ|s_τ)=Π_t π_θ(a_t|a_<t)/π_θ_old(a_t|a_<t)
- clip_strategy: L^MA-PPO(θ)=E_τ[min(ratio·Â_τ, clip(ratio,1-ε,1+ε)·Â_τ)] macro action level clipping
- segmentation: (1) n-gram 固定 n; (2) perplexity-based ppl(ω_τ)∝-1/|ω_τ|·Σ log p_a; (3) parsing-based DFS with threshold C=5
- base_model: Gemma-2B/7B/2-27B + CodeGemma-1.1-2B/7B
- headline_metric: Arxiv html v2 Table 1-4: TL;DR RM 2.47, GPT-4 win 86%, human 69%; HH RM 1.24, win 72%/56%; WebGPT RM -0.56, win 64%; APPS pass@1 6.22 vs 4.26
- training_speedup: Section 5: 'reaches parity with vanilla RLHF 1.7-2x faster', Gemma-2B TL;DR 1.7k vs 3.7k steps
- kl_handling: Section 3: R(x,y)=r_φ(x,y)-β·D_KL(π_θ||π_sft) reshaping reward, standard RLHF-PPO formulation
- code_repo: https://github.com/ernie-research/MA-RLHF (ERNIE Research)

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLHF (标准 SFT → Reward Model → PPO 三段式,与 MA 改动只在 PPO 阶段)
- base_model: Gemma-2B 与 Gemma-7B (TL;DR / HH-RLHF / WebGPT);CodeGemma-1.1-2B 与 CodeGemma-1.1-7B (APPS);Gemma-2-27B (部分扩展实验) — 全部走 SFT → RM → PPO 标准流程

## Sources
- https://arxiv.org/abs/2410.02743
- https://arxiv.org/html/2410.02743v2
- https://openreview.net/forum?id=WWXjMYZxfH
- https://openreview.net/pdf?id=WWXjMYZxfH
- https://github.com/ernie-research/MA-RLHF
- https://iclr.cc/virtual/2025/poster/29359
- https://www.semanticscholar.org/paper/MA-RLHF:-Reinforcement-Learning-from-Human-Feedback-Chai-Sun/0d49552b54a1c2e064047d332018a898fcf6d9cb
- https://cyk1337.github.io/
