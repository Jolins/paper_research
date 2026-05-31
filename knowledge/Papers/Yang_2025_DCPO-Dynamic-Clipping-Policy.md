---
type: paper
title: 'DCPO: Dynamic Clipping Policy Optimization'
authors:
- Shihui Yang
- Chengfeng Dou
- Peidong Guo
- Kai Lu
- Qiang Ju
- Fei Deng
- Rihui Xin
year: 2025
venue: arXiv preprint
venue_tier: tier_4
url: https://arxiv.org/abs/2509.02333
arxiv_id: '2509.02333'
code_repo: https://github.com/lime-RL/DCPO
status: extracted
---

## Claim
揭示 GRPO/DAPO 存在严重的零梯度问题（固定 clipping 边界 + 相同 reward 的组内标准化导致大量样本无梯度），提出两项改进：(1) 基于 token 先验概率的动态自适应 clipping (DAC)，对低概率 token 放宽 clipping 窗口以促进探索；(2) 跨累计训练步的平滑优势标准化 (SAS)，改善响应层面的有效利用率。Qwen2.5-Math-7B 上 AIME24 Avg@1 达 46.7，超越 DAPO (36.7)、GRPO (36.7) 与 GSPO (40.0)，非零优势平均提升 28%，训练效率比 DAPO 翻倍。

## Research question
为什么 GRPO/DAPO 在 RLVR 训练中大量样本贡献零梯度？如何通过改造 clipping 与 advantage 标准化来最大化每个 rollout 的有效利用率？

## Method
DCPO 在 GRPO 框架上做三处关键修改。(1) Dynamic Adaptive Clipping (DAC)：clipping 边界不再固定，而是根据旧策略对 token 的先验概率 q(x) 自适应确定，上界为 0.5+0.5·sqrt(1+4ε_high/q(x))，下界为 0.5+0.5·sqrt(max(1-4ε_low/q(x),0))，使低概率 token 获得更宽的 clipping 空间以鼓励探索，比值上限统一截断到 10。(2) Smooth Advantage Standardization (SAS)：在每一步既计算当前 batch 的 (μ_new,σ_new)，也维护跨累计步的 (μ_total,σ_total)，将两套标准化加权混合（step-specific 权重 (i-1)/i，cumulative 权重 1/i），再取绝对值较小者作为最终 advantage，缓解相同 reward 被标准化后失效的问题。(3) OTM (Optimal Token Matching) 损失聚合。三项组合使 RUR（Response Utilization Ratio）显著上升并提升整体表现。

## Evidence
- title: arXiv 2509.02333 abstract page
- authors: arXiv 2509.02333 author list, 通讯邮箱 yangshihui@baichuan-inc.com
- author_lab: 作者邮箱域名 @baichuan-inc.com
- clip_strategy: arXiv 2509.02333 HTML Eq. for dynamic clip bounds: 0.5+0.5·sqrt(1±4ε/q(x))，ε_low≈0.16, ε_high≈0.2, ratio cap=10
- advantage_computation: arXiv 2509.02333 HTML, SAS formulation: 加权混合 step-specific 与 cumulative 标准化，取绝对值较小者
- headline_metric: arXiv 2509.02333 Table (Qwen2.5-Math-7B AIME24): DCPO 46.7/38.8 vs DAPO 36.7/31.6 vs GRPO 36.7/32.1 vs GSPO 40.0/34.9
- vs_grpo_delta: arXiv 2509.02333 摘要: '28% average improvement in nonzero advantage over GRPO across four models, doubled the training efficiency over DAPO'
- stability_issue_addressed: arXiv 2509.02333: Response Utilization Ratio (RUR) 分析，GRPO 平均 43.8% → DCPO 71.8% (+28 绝对点)，Qwen2.5-Math-7B 的 GRPO RUR 在第 200 步降至 30%
- training_steps: arXiv 2509.02333: 400 训练步, generation batch 512, G=16
- compute_cost: arXiv 2509.02333: 32×H20 GPU, ~25k 训练集
- code_repo: https://github.com/lime-RL/DCPO (官方仓库，paper 引用)
- effective_tricks: arXiv 2509.02333 Ablation Table (Qwen2.5-Math-7B, Avg@32): GRPO 32.1 → +OTM 34.5 → +SAS 35.0 → +DAC 35.8 → DCPO 38.8

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR
- base_model: Qwen2.5-Math-7B (主结果)、Qwen2.5-14B、另外两个模型（共 4 个）

## Sources
- https://arxiv.org/abs/2509.02333
- https://arxiv.org/html/2509.02333v1
- https://github.com/lime-RL/DCPO
- https://huggingface.co/papers/2509.02333
- https://www.alphaxiv.org/resources/2509.02333v2
