---
type: paper
title: Improve Mathematical Reasoning in Language Models by Automated Process Supervision
  (OmegaPRM)
authors:
- Liangchen Luo
- Yinxiao Liu
- Rosanne Liu
- Samrat Phatale
- Harsh Lara
- Yunxuan Li
- Lei Shu
- Yun Zhu
- Lei Meng
- Jiao Sun
- Abhinav Rastogi
year: 2024
venue: arXiv 预印本 2024-06（Google DeepMind / Google Research），v2 更新于 2024-12
venue_tier: tier_4
url: https://arxiv.org/abs/2406.06592
arxiv_id: '2406.06592'
code_repo: 无官方代码发布；社区非官方实现 https://github.com/sanowl/OmegaPRM（标记为 'test implementation
  for educational purposes'）
status: extracted
---

## Claim
提出 OmegaPRM：一种基于 divide-and-conquer MCTS 的自动 process supervision 数据收集算法。核心创新有三：(1) 用二分搜索在 CoT 上快速定位第一个错误 step，把原本 O(kM) 的 per-step MC rollout 成本降为 O(k log M)；(2) 用 MCTS 树结构在多次 error-finding 迭代之间复用 rollout，自然平衡正负样本；(3) 无需任何人工标注，自动收集 1.5M 规模的 process supervision 数据，用于训练 PRM。把 fine-tuned Gemini Pro 在 MATH500 上从 51% 提升到 69.4%（weighted majority voting + PRM），并且在 Gemma2 27B 上也证明通用性（MATH500 42.3% → 58.2%，GSM8K 74.0% → 92.2%）。OmegaPRM PRM 的质量显著超越 PRM800K (人工) 和 Math-Shepherd (per-step MC) 训练的 PRM。

## Research question
在缺乏人工 process annotation 的前提下，能否以低成本、高质量地大规模收集 chain-of-thought 步骤级标注以训练 PRM？Math-Shepherd 式的 per-step MC rollout 成本过高，PRM800K 式的人工标注难以扩展——能否用 MCTS + 二分搜索在保留 PRM800K 质量的同时获得 Math-Shepherd 的自动化优势？

## Method
OmegaPRM 由数据收集（MCTS + 二分搜索）、PRM 训练（point-wise cross-entropy on soft MC labels）、推理时使用（weighted majority voting）三阶段组成。(1) 数据收集——对每道题，policy 先 sample k 条 solution；每条 solution 用二分搜索定位第一个错误 step：在 CoT 的 midpoint 做 rollout，若至少有一次 rollout 能到正确答案（MC(s)>0）则错误在后半；若全部失败（MC(s)=0）则错误在前半，递归二分直到定位到 single step，从而把原本需要 O(kM) 次 rollout 的 per-step Math-Shepherd 降到 O(k log M)。(2) MCTS 树结构把每个问题的二分搜索组织成一棵 state-action tree：每个 state 保存 (question, prefix solution)，rollout 统计 N(s) (访问次数)、MC(s) (MC 估计值)、Q(s,r)=α^(1-MC(s))·β^(len(r)/L) (value，α、β ∈ (0,1))——Q 值偏向奖励'看起来正确但 rollout 失败'的高不确定 state，鼓励探索；selection 用 PUCT: (s,r) = argmax [Q(s,r) + U(s)]；search limit 设为 100 次/题。(3) 所有经过的 state 带着它们的 MC(s) 值构成 1.5M 的 process annotation 数据集，step 的切分不受硬规则限制（任意 token 子序列都可作为 step）。(4) PRM 训练用 point-wise 交叉熵 ℒ = Σ ŷ_i log y_i + (1-ŷ_i) log(1-y_i)，ŷ_i = MC(s_i) 为 soft label，作者对比了 soft label (70.1%) / hard label (63.3%) / pairwise Bradley-Terry (64.2%) 三种训练目标，soft label 最优。(5) 推理时用 weighted self-consistency（weighted majority voting，把 PRM 给出的 step-wise 分数聚合成 solution-level weight）对 k=64 条 sampled solution 做加权多数投票，取最终答案。(6) policy 与 PRM 同 backbone（fine-tuned Gemini Pro 或 Gemma2 27B），PRM 训练数据来自 12K 个 MATH 训练问题的 1.5M process annotation。

## Evidence
- key_contribution: arXiv 2406.06592 Abstract + Section 3：divide-and-conquer MCTS + 二分搜索 + 1.5M annotation + Gemini Pro MATH500 51%→69.4%
- method_summary: arXiv 2406.06592 Section 3.1 (MCTS tree)、Section 3.2 (binary search)、Section 3.3 (training objective)，Algorithm 伪代码
- advantage_computation: Section 3.1 MCTS Q-value: Q(s,r) = α^(1-MC(s)) · β^(len(r)/L)，注意这是 exploration score，非 RL advantage
- sampling_strategy: arXiv 2406.06592 实验 setup：12K MATH questions × search_limit=100 → 1.5M annotations
- headline_metric: arXiv 2406.06592 Figure 3 / Table: Gemini Pro MATH500 51%→69.4%，GSM8K 86.4%→93.6%；Gemma2 27B MATH500 42.3%→58.2%，GSM8K 74.0%→92.2%
- base_model: Section 4 / 实验 setup：fine-tuned Gemini Pro (已从 Gemini Ultra distill) 和 pretrained Gemma2 27B
- effective_tricks: Table 1 (training objective ablation)：soft 70.1% / hard 63.3% / pairwise 64.2%
- benchmark_suite: Section 4 MATH500 + GSM8K 为主评测
- reward_source: Section 3.3 point-wise BCE + soft label from MCTS-derived MC(s)
- vs_grpo_delta: Figure 3 PRM 数据集对比 (PRM800K / Math-Shepherd / MiPS / OmegaPRM)；efficiency claim 来自 emergentmind 二手汇总: O(k log M) vs O(kM) 约 7.5× 数据效率
- reproducibility: arXiv 2406.06592 无 'code available' 声明；github.com/sanowl/OmegaPRM 是非官方第三方实现，自述为 'test implementation for educational purposes'

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT+RL（准确地说是 SFT 加 reward-guided inference）——先在自动收集的 1.5M process annotation 上 fine-tune PRM；policy model（Gemini Pro 或 Gemma2）保持不变（已 SFT），在推理时用 PRM 做 weighted majority voting / rerank。不是 online RL，不更新 policy
- base_model: Fine-tuned Gemini Pro（指令化的 Gemini Pro，已在数学数据上 distill 自 Gemini Ultra，MATH500 base 51%），以及 pretrained Gemma2 27B（MATH500 base 42.3%）。PRM 与 policy 共享 backbone，policy 冻结不更新，PRM 用 OmegaPRM 收集的 1.5M 数据做 fine-tune

## Sources
- https://arxiv.org/abs/2406.06592
- https://arxiv.org/html/2406.06592v2
- https://www.emergentmind.com/papers/2406.06592
- https://arxiv.org/html/2503.22233
- https://huggingface.co/papers/2501.07301
- https://github.com/sanowl/OmegaPRM
