---
type: paper
title: 'Understanding R1-Zero-Like Training: A Critical Perspective'
authors:
- Zichen Liu
- Changyu Chen
- Wenjun Li
- Penghui Qi
- Tianyu Pang
- Chao Du
- Wee Sun Lee
- Min Lin
year: 2025
venue: COLM 2025 / arXiv 2503.20783
venue_tier: tier_2
url: https://arxiv.org/abs/2503.20783
arxiv_id: '2503.20783'
code_repo: https://github.com/sail-sg/understand-r1-zero
status: extracted
---

## Claim
系统指出 GRPO 目标函数存在两个优化偏置——(1) response-level length bias 源于按 1/|o_i| 归一化，导致错答越来越长、正确响应偏好变短；(2) question-level difficulty bias 源于按 std({R_i}) 归一化，使低方差问题 (过易/过难) 获得更大权重。提出 Dr. GRPO (GRPO Done Right)：同时移除这两项归一化，即可恢复 unbiased PPO 目标 (advantage 用 MC return + 无偏 baseline)。用 Qwen2.5-Math-7B + Dr. GRPO + 27h 8×A100 训练，AIME 2024 达到 43.3% (7B 级别 SOTA)。同时给出对 R1-Zero 的批判性分析：base model 的 pretraining 偏差与 prompt template 对 RL 结果影响巨大，且许多开源 PPO 实现本身就含有 length bias。

## Research question
R1-Zero 式训练中观察到的 response length 增长与 'aha moment' 是真正的 reasoning 能力涌现，还是被 GRPO 优化目标自身的 bias 人为放大的伪现象？如何用最小修改得到无偏的 group-based RL 目标？

## Method
Dr. GRPO 通过 '减法' 修复 GRPO 的两个偏置：(1) 移除 loss 中的 1/|o_i| 长度归一化——GRPO 原目标是 (1/G) Σ_i (1/|o_i|) Σ_t [...]，Dr. GRPO 把它改为按常量 (如 generation budget / MAX_TOKENS) 归一化，等价于 per-batch-token mean；(2) 移除 advantage 中的 std 归一化——GRPO 用 Â = (R - mean(R))/std(R)，Dr. GRPO 只用 Ã = R - mean(R)。这两项修改使 Dr. GRPO 精确恢复 PPO 的无偏目标 (β=0)，其中 advantage 等价于 MC return 加无偏 baseline。论文进一步发现许多主流 PPO 实现 (OpenRLHF, trl, verl) 的 masked_mean 也隐含 length bias，需要同步修复。

## Evidence
- headline_metric: arXiv 2503.20783 v2 Table 4：Oat-Zero-7B (Dr. GRPO) AIME24=43.3, AMC=62.7, MATH500=80.0, Minerva=30.1, OlympiadBench=41.0, Avg=51.4
- vs_grpo_delta: arXiv 2503.20783 v2 Table 4：Qwen2.5-Math-7B base (16.7, 38.6, 50.6, 9.9, 16.6, 26.5) vs Oat-Zero-7B (43.3, 62.7, 80.0, 30.1, 41.0, 51.4)；Figure 5 展示 GRPO vs Dr. GRPO 训练动态对比 (Qwen2.5-1.5B on MATH)
- training_steps: arXiv 2503.20783 §1 Abstract/Introduction: '27 hours compute on 8× A100 GPUs'，与 GitHub README 一致
- advantage_computation: arXiv 2503.20783 v2 §3.2 Equation 4：Ã_i,t = R - mean(R)，std(R) 被红色 xcancel 删除
- loss_aggregation: arXiv 2503.20783 v2 §3.2 Listing 1：绿色行 'return (tensor*mask).sum(axis=-1)/MAX_TOKENS' 取代红色行的 mask.sum 归一
- stability_issue_addressed: arXiv 2503.20783 v2 §3.1 与 Figure 1 右图：Dr. GRPO 显示 'prevents the model from generating progressively longer incorrect responses'
- ineffective_tricks: arXiv 2503.20783 v2 §3.1 与 Table 2：length bias 存在于 OpenRLHF / trl / verl 的 PPO 实现；§3.3 Qwen2.5 + template 反而破坏 base 能力
- effective_tricks: arXiv 2503.20783 v2 §3.2 (Dr. GRPO)、§3.3 (template-model pairing)、§3.4 (domain-specific pretraining improves RL ceiling)
- venue: arXiv 2503.20783v2 第一页脚注 'Published as a conference paper at COLM 2025'
- base_model: arXiv 2503.20783 §1 Abstract：'achieves 43.3% accuracy on AIME 2024 with a 7B base model' + Table 4 第一列标注 Qwen2.5-Math-7B
- reward_source: arXiv 2503.20783 v2 §3.2：使用 Math-Verify 做 rule-based R=1/0

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RL-zero (pure RL from base model, RLVR，minimalist 无 SFT)
- base_model: 主实验: Qwen2.5-Math-7B (得到 Oat-Zero-7B)；附录/对比实验含 Qwen2.5-Math-1.5B、Qwen2.5-1.5B、Qwen2.5-Math-7B-Instruct、Llama-3.2-3B、Llama-3.2-3B-FineMath、DeepSeek-V3-Base

## Sources
- https://arxiv.org/abs/2503.20783
- https://arxiv.org/abs/2503.20783v2
- https://arxiv.org/html/2503.20783
- https://arxiv.org/html/2503.20783v2
- https://arxiv.org/pdf/2503.20783v2
- https://github.com/sail-sg/understand-r1-zero
- https://github.com/sail-sg/oat
- https://openreview.net/forum?id=5PAF7PAY2Y
- https://huggingface.co/papers/2503.20783
- https://www.marktechpost.com/2025/03/22/sea-ai-lab-researchers-introduce-dr-grpo-a-bias-free-reinforcement-learning-method-that-enhances-math-reasoning-accuracy-in-large-language-models-without-inflating-responses/
