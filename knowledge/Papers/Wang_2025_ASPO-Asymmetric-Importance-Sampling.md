---
type: paper
title: 'ASPO: Asymmetric Importance Sampling Policy Optimization'
authors:
- Jiakang Wang
- '[其余作者 uncertain]'
year: 2025
venue: arXiv preprint (2510.06062)
venue_tier: tier_4
url: https://arxiv.org/abs/2510.06062
arxiv_id: '2510.06062'
code_repo: 'https://github.com/[Archer Team]/Archer2.0 [uncertain: 具体 URL 需查 PDF，但论文
  abstract 提及 Archer2.0]'
status: extracted
---

## Claim
指出 DAPO / GRPO 中存在的 **正优势 token 的 IS ratio mismatch** 问题：在标准 PPO clipping 下，高概率 token 的 ratio ≈ 1 从而正 advantage 更新被抑制，而低概率 token 的 ratio 可以很小导致过放大。提出 ASPO (Asymmetric Importance Sampling Policy Optimization)：对**正优势 token 的 IS ratio 做翻转**（用 π_old/π_θ 替代 π_θ/π_old）以对齐负优势 token 的更新动力学；辅以 **soft dual-clipping** 稳定极端更新同时保留梯度流。AIME24 与 LiveCodeBench 显著超越 GRPO；开源 Archer2.0。从 IS 粒度角度给 GRPO 打补丁，与 DAPO Clip-Higher、GSPO sequence-level 形成正交视角。

## Research question
为什么 GRPO / DAPO 中正 advantage token 的更新常常被抑制？IS ratio 在正负 advantage token 上是否应该不对称处理？

## Method
ASPO 核心结构：(1) **Asymmetric IS flip** — 诊断问题：在标准 PPO 目标中，正 advantage token 若已是高概率 (π_θ/π_old ≥ 1)，clipping 会抑制其进一步更新；相反负 advantage 的 token (π_θ/π_old < 1) 被常规处理。ASPO 对正优势 token 翻转 IS ratio，使用 π_old/π_θ 替代 π_θ/π_old 作为其梯度权重，让正负样本的学习动力学对齐；(2) **Soft dual-clipping** — 在两侧都引入软 clipping 保留梯度流，而非硬截断；(3) 保留 GRPO 的 group-relative baseline 和 token-level advantage，只改 IS / clipping 层。效果上：在 AIME24 和 LiveCodeBench 上显著超越 vanilla GRPO。

## Evidence
- key_contribution: arXiv 2510.06062 Abstract：'IS ratios of positive-advantage tokens are mismatched' + 'flips the IS ratios of positive-advantage tokens'
- clip_strategy: arXiv 2510.06062 Abstract：'soft dual-clipping mechanism to stabilize extreme updates while maintaining gradient flow'
- reproducibility: arXiv 2510.06062 Abstract：开源 Archer2.0

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR (rule-based verifiable reward, critic-free, on-policy)
- base_model: [uncertain: 具体 base model 未在 abstract 中披露，推测 Qwen2.5 系列]

## Sources
- https://arxiv.org/abs/2510.06062
- https://arxiv.org/pdf/2510.06062
- https://huggingface.co/papers/2510.06062
