---
type: paper
title: The Lessons of Developing Process Reward Models in Mathematical Reasoning (Qwen2.5-Math-PRM)
authors:
- Zhenru Zhang
- Chujie Zheng
- Yangzhen Wu
- Beichen Zhang
- Runji Lin
- Bowen Yu
- Dayiheng Liu
- Jingren Zhou
- Junyang Lin
year: 2025
venue: arXiv 预印本 2025-01（Qwen Team, Alibaba Group），v2 更新于 2025-06
venue_tier: tier_4
url: https://arxiv.org/abs/2501.07301
arxiv_id: '2501.07301'
code_repo: https://github.com/QwenLM/ProcessBench（Qwen Team 的 ProcessBench 评测代码与数据；PRM
  本身通过 HuggingFace 发布）；模型权重 https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B 与 https://huggingface.co/Qwen/Qwen2.5-Math-PRM-72B
status: extracted
---

## Claim
系统性总结 Math-Shepherd/OmegaPRM 式 MC 估计 PRM 的两大问题：(1) 纯 MC 估计的 label noise 会让 PRM 在 ProcessBench step 级评测上表现极差（MC-hard-trained PRM 在 MATH 的 step error 识别 F1 仅约 35.2% vs 人工标注训练的 48.0%）；(2) BoN 评测本身有三类偏差（policy 答案对但推理错、PRM 对 flawed process 的宽容、score shift 到 final step）会掩盖 PRM 的真实能力。提出两阶段清洗：MC 估计 + LLM-as-judge 共识过滤（retain instances where MC and LLM-judge agree on first error step），仅保留约 40% 数据即可匹敌纯 LLM-judge 训练质量。发布 Qwen2.5-Math-PRM-7B / 72B，在 ProcessBench 平均 F1 达 73.5% / 78.3%，大幅领先 Math-Shepherd-PRM-7B (28.9%) 和 Skywork-PRM-7B (42.1%)；在 BoN @ 8 的 Qwen2.5-Math-7B-Instruct policy 上 7 benchmark 平均 67.6% / 69.3%，均超过 maj@8 (66.2%)。

## Research question
为什么 Math-Shepherd 和 OmegaPRM 式 MC 估计训练的 PRM 在 BoN 评测中看似有效，但在真正的 step-level error identification 上表现糟糕？根源是什么（completer model 的 bias），如何修复？BoN 评测指标本身是否可靠？

## Method
围绕两大贡献展开：(1) 数据构造——用 Qwen2.5-Math-{7B/72B}-Instruct 作为 policy 对约 500K queries 各生成 6-8 条 diverse responses，对每条 solution 分别做 MC 估计（每个 step 后的 completion 是否能到正确答案）和 LLM-as-judge 步骤判分（用 Qwen2.5-72B-Instruct 作 critic）；consensus filtering 只保留'MC 和 LLM-judge 都一致认为同一 step 是首个错误'的样本，约 40% 数据通过筛选。实验显示 MC-only 训练的 PRM 在 ProcessBench 上几近崩溃（MATH F1 35.2%），加入 consensus filtering 后恢复到与纯 LLM-judge 相当水平，且数据效率更高。(2) PRM 架构——从 Qwen2.5-Math-{7B/72B}-Instruct 初始化，把 LM head 替换为 scalar-value head（2 层 linear），在每个 step 的最后一个 token 上做 cross-entropy 训练。使用 hard label（MC 值为 0 视为 negative，MC 值 > 0 即只要有一次 completion 到正确答案就算 positive），因为 consensus filtering 后 hard label 与 soft label 的差距被放大，hard label 更优。(3) 评测——除了 BoN @ 8 的 response-level 指标，还强调 ProcessBench 的 step-level F1（识别首个错误 step）；论文证明只看 BoN 会掩盖 PRM 的 process 验证能力缺失，因为：(i) policy 有时候答案对但过程错 (GSM8K 7 case, MATH 94 case, OlympiadBench 161 case)，(ii) PRM 对 flawed process 过于宽容，(iii) PRM 的 minimum step-score 集中在 final answer step，说明它学的是 outcome 而非 process。(4) 评分策略依数据构造方式而定：MC-estimation 训练的 PRM 用'最后一个 step 的 score'最优（MC 估计代表未来概率，forward-looking），而 LLM-judge 或人工标注训练的 PRM 用 product/minimum 聚合最优。(5) 消融证明：纯 LLM-judge 训练 > 纯 MC 训练，consensus filtering 用约 40% 数据达到与纯 LLM-judge 训练相当的 ProcessBench F1，对 BoN 也有提升。

## Evidence
- key_contribution: arXiv 2501.07301 Abstract + Introduction + Section 2：Math-Shepherd MC 估计问题 + consensus filtering 40% retain + ProcessBench/BoN 两项 SOTA
- method_summary: arXiv 2501.07301 Section 2 (consensus filtering) + Section 3 (PRM architecture)：Qwen2.5-Math-Instruct 初始化 + scalar-value head + cross-entropy + 500K queries
- headline_metric: HuggingFace papers/2501.07301 页面汇总表：【ProcessBench F1】7B: GSM8K 72.0 / MATH 68.0 / Olympiad 55.7 / OmniMATH 55.2 / Avg 73.5；72B: 78.7 / 74.2 / 67.9 / 64.8 / Avg 78.3；Math-Shepherd-PRM-7B Avg 28.9；Skywork-PRM-7B Avg 42.1；PRM800K 56.5。【BoN @ 8】7B Avg 67.6；72B Avg 69.3；maj@8 66.2；pass@8 74.7
- effective_tricks: arXiv 2501.07301 Section 2 + Figure 2 (filtering retain ~40%)；Section 3 scoring strategy（last step 对 MC 最优，product/min 对 LLM-judge 最优）；consensus filtering + hard label + MC=0 threshold 组合最优
- ineffective_tricks: arXiv 2501.07301 Section 4 Biases in BoN evaluation (三类偏差) + Table 2 (MC-hard 在 MATH step F1 35.2% vs human 48.0%, OlympiadBench 13.2% vs 35.7%)；OmegaPRM 对比数据来自 arXiv 2503.22233 Table 1 (EDU-PRM 复现) - GSM8K 0.31 / MATH 0.295 / Olympiad 0.079
- reward_source: Section 2: MC + LLM-as-judge consensus filtering
- baselines: HuggingFace 页面汇总表明确列出 Math-Shepherd-PRM-7B / Skywork-PRM-7B / PRM800K 作为 ProcessBench 对比基线
- reproducibility: huggingface.co/Qwen/Qwen2.5-Math-PRM-7B (BF16 weights) + huggingface.co/Qwen/Qwen2.5-Math-PRM-72B + github.com/QwenLM/ProcessBench
- stability_issue_addressed: Section 4 Biases in BoN: 三类偏差（policy answer right / process wrong、PRM tolerance、score shift to final step）+ EurusPRM-Stage1 >40% min scores at final step 的 evidence
- benchmark_suite: Section 5 Evaluation：ProcessBench (step) + BoN 7 benchmark (response)

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: supervised PRM training（纯监督学习）——不是 RL 训练论文，但对所有使用 PRM 的 RL/rerank 工作都是重要 correction。policy 是冻结的 Qwen2.5-Math-7B-Instruct，PRM 独立训练后用于 inference 期 BoN 选择
- base_model: Qwen2.5-Math-7B-Instruct 和 Qwen2.5-Math-72B-Instruct 作为 PRM backbone（PRM 从 Instruct 初始化，替换 LM head 为 scalar-value head）；policy 用 Qwen2.5-Math-7B-Instruct；LLM-as-judge 用 Qwen2.5-72B-Instruct

## Sources
- https://arxiv.org/abs/2501.07301
- https://arxiv.org/pdf/2501.07301
- https://huggingface.co/papers/2501.07301
- https://qwenlm.github.io/blog/qwen2.5-math-prm/
- https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B
- https://huggingface.co/Qwen/Qwen2.5-Math-PRM-72B
- https://github.com/QwenLM/ProcessBench
- https://arxiv.org/abs/2412.06559
- https://arxiv.org/html/2503.22233
- https://openreview.net/forum?id=J4UOIrxcWy
