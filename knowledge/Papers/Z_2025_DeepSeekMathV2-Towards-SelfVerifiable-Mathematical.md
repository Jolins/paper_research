---
type: paper
title: 'DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning'
authors: Zhihong Shao, Yuxiang Luo, Chengda Lu, Z.Z. Ren, Jiewen Hu, Tian Ye, Zhibin
  Gou, Shirong Ma, Xiaokang Zhang 等（DeepSeek-AI 团队；Zhihong Shao 与 Zhibin Gou 为原始 DeepSeekMath
  / GRPO 论文 arXiv:2402.03300 的核心作者）
year: 2025
venue: arXiv preprint (2025-11)
venue_tier: tier_4
url: https://arxiv.org/abs/2511.22570
arxiv_id: '2511.22570'
code_repo: https://github.com/deepseek-ai/DeepSeek-Math-V2 ; 模型权重 https://huggingface.co/deepseek-ai/DeepSeek-Math-V2
  （Apache 2.0，开源权重）
status: extracted
---

## Claim
DeepSeekMath 原团队（GRPO 起源团队）对自己 GRPO 路线的 v2 答卷。核心创新：将“静态规则奖励（final answer rule-based）”升级为“动态可验证奖励（LLM verifier + meta-verifier 联合打分）”，用 generator ↔ verifier 双模型迭代 GRPO 训练。首次在 685B MoE 规模实现开源权重的金牌级自然语言定理证明：Putnam 2024 118/120（超过人类最高 90 分）、IMO 2025 gold（6 题中做对 5 题）、CMO 2024 gold；并把 IMO-ProofBench 等 proof-based benchmark 作为核心评测。

## Research question
当最终答案奖励（rule-based final-answer reward）饱和后，如何继续提升模型的严格推理 / 证明能力？是否可以用 LLM 本身充当 reward model，用可扩展的 verifier + meta-verifier 联合为 proof-based 问题提供可靠奖励，并通过 generator ↔ verifier 的迭代优化实现“自可验证”的数学推理？

## Method
基于 DeepSeek-V3.2-Exp-Base（685B 总参 MoE）。训练分为：(1) 用人类专家标注的 17,503 道 Art of Problem Solving + 奥数题（带 0/0.5/1 质量分）训练 LLM-based verifier（读题 + 候选证明 → 自然语言分析 + 离散分数）；(2) 训练 meta-verifier，读题 + 证明 + verifier 分析，评估 verifier 的分析是否忠实、是否真正指出了缺陷，使 meta-evaluated 平均分从 ≈0.85 提升到 ≈0.96；(3) 用 verifier + meta-verifier 的联合信号作为 reward，对 generator 做 GRPO 训练，奖励 = α·verifier_score + (1−α)·自评/meta 一致性，报告中 α=0.76 / β=0.24；(4) 用新 generator 产出的证明 + 自动化 meta 验证生成新的训练数据，进入下一轮 GRPO 迭代——“verifier 先行 → generator 跟进 → 数据自洽 → rejection fine-tune → 下一轮”；(5) 测试时对每题采 64 条候选证明 + 每条 64 份验证分析，保留 top-64 候选并进行 16 轮 refine 或直至通过全部 64 份验证。verifier 与 generator 共享同一 685B 基座权重，交替训练。

## Evidence
- base_model: HuggingFace deepseek-ai/DeepSeek-Math-V2 README + MarkTechPost: '685B parameter mixture of experts built on DeepSeek-V3.2-Exp-Base'
- verifier_training: arXiv 2511.22570 abstract + MarkTechPost: verifier trained with GRPO, reads problem + candidate proof, outputs natural language analysis + discrete score (0/0.5/1); 17,503 AoPS/olympiad problems with human expert labels
- meta_verifier: arXiv 2511.22570 + MarkTechPost: meta-verifier raises average meta-evaluated quality from ~0.85 to ~0.96
- reward_weighting: MarkTechPost: 'α = 0.76 for proof quality and β = 0.24 for self-analysis components'
- putnam_score: arXiv 2511.22570 abstract: '118/120 on Putnam 2024 with scaled test-time compute' (human max 90)
- imo_cmo: arXiv 2511.22570 abstract: 'gold-level scores on IMO 2025 and CMO 2024'; MarkTechPost: '5 of 6 problems on IMO 2025'
- test_time_compute: arXiv 2511.22570 HTML + MarkTechPost: 64 initial proofs × 64 verifications, iteratively refined top-64 over 16 iterations
- vs_deepseek_r1: arXiv 2511.22570: R1-style final-answer RL saturated on AIME/HMMT, does not develop proof-verification ability, motivates V2
- open_weights: HuggingFace deepseek-ai/DeepSeek-Math-V2: Apache 2.0 license; GitHub deepseek-ai/DeepSeek-Math-V2

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR（verifiable reward）+ RL with learned LLM verifier（非静态 rule）+ 迭代自训练（generator/verifier 轮换）
- base_model: DeepSeek-V3.2-Exp-Base（685B 总参数 MoE；官方 Hugging Face page 列出 Apache 2.0）

## Sources
- https://arxiv.org/abs/2511.22570
- https://arxiv.org/pdf/2511.22570
- https://arxiv.org/html/2511.22570v1
- https://huggingface.co/deepseek-ai/DeepSeek-Math-V2
- https://huggingface.co/papers/2511.22570
- https://github.com/deepseek-ai/DeepSeek-Math-V2
- https://www.marktechpost.com/2025/11/28/deepseek-ai-releases-deepseekmath-v2-the-open-weights-maths-model-that-scored-118-120-on-putnam-2024/
- https://www.emergentmind.com/papers/2511.22570
- https://zhihongshao.github.io/
