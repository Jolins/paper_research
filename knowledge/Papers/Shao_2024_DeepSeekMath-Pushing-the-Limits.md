---
type: paper
title: 'DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language
  Models'
authors:
- Zhihong Shao
- Peiyi Wang
- Qihao Zhu
- Runxin Xu
- Junxiao Song
- Xiao Bi
- Haowei Zhang
- Mingchuan Zhang
- Y.K. Li
- Y. Wu
- Daya Guo
year: 2024
venue: arXiv preprint (2024)
venue_tier: tier_4
url: https://arxiv.org/abs/2402.03300
arxiv_id: '2402.03300'
code_repo: https://github.com/deepseek-ai/DeepSeek-Math
status: extracted
---

## Claim
提出 Group Relative Policy Optimization (GRPO)：PPO 的一种 critic-free 变体,通过在同一 prompt 下采样 G 个输出,用组内均值-方差对 reward 做归一化作为 baseline,从而省去价值网络、大幅降低 RL 训练的内存开销。同时构建了 120B tokens 数学预训练语料,训练出 7B 规模的 DeepSeekMath,在 MATH benchmark 上达到 51.7% (不用工具),接近 Gemini-Ultra / GPT-4 水平。

## Research question
如何在保持数学推理能力增益的同时,大幅削减 PPO 式 RLHF 的计算/内存成本(特别是 critic 网络)?如何结合数据工程与 RL 让 7B 级开源模型逼近闭源前沿模型的数学推理能力?

## Method
DeepSeekMath 分三步:(1) 基于 DeepSeek-Coder-Base-v1.5 7B 继续预训练 120B 数学 tokens 得到 DeepSeekMath-Base;(2) 用 776K 数学指令数据做 SFT 得到 DeepSeekMath-Instruct;(3) 用新提出的 GRPO 算法做 RL 得到 DeepSeekMath-RL。GRPO 相对 PPO 的核心修改:去掉 value/critic 网络,对每个 prompt 采样 G 个输出,将组内 reward 做 (r_i - mean)/std 归一化后作为每个 token 的 advantage;importance ratio 仍是 token-level 的 π_θ/π_old;保留对称 clipping;KL 作为惩罚直接加到 loss(非 reward),采用 Schulman 的无偏估计器 k3 = π_ref/π_θ - log(π_ref/π_θ) - 1。奖励来自在 DeepSeekMath-Instruct 基础上训练的 outcome reward model。

## Evidence
- advantage_computation: DeepSeekMath paper Section 4.1.2, Equation for outcome supervision: Ã_i = (r_i - mean(r)) / std(r), applied uniformly to all tokens in sequence i
- clip_strategy: DeepSeekMath paper Section 4.1.2, PPO-style objective with clip(ratio, 1-ε, 1+ε), symmetric epsilon
- kl_handling: DeepSeekMath paper Section 4.1.2, KL added directly to loss with coefficient β=0.04, using unbiased estimator D_KL[π_θ||π_ref] = π_ref/π_θ - log(π_ref/π_θ) - 1 (Schulman k3)
- sampling_strategy: DeepSeekMath paper Section 4.2.2, training config: G=64 samples per prompt, max_length=1024, batch_size=1024
- reward_source: DeepSeekMath paper Section 5.2, outcome/process reward model trained following Wang et al. 2023b, with 10% historical replay during iterative training
- headline_metric: DeepSeekMath paper Table 5, DeepSeekMath-RL 7B: MATH 51.7% (maj@1), 60.9% (maj@64); GSM8K 88.2%; CMATH 88.8%
- vs_grpo_delta: DeepSeekMath paper Table 5, DeepSeekMath-Instruct → DeepSeekMath-RL: MATH 46.8→51.7 (+4.9), GSM8K 82.9→88.2 (+5.3), CMATH 84.6→88.8 (+4.2)
- training_steps: DeepSeekMath paper Section 5.2.2, learning rate 1e-6, batch 1024, KL β=0.04, G=64, max length 1024, training on ~144K GSM8K+MATH CoT prompts
- critic_used: DeepSeekMath paper Section 4.1.2, 'GRPO foregoes the critic model, instead estimating the baseline from group scores'

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT+RL
- base_model: DeepSeekMath-Instruct 7B（由 DeepSeek-Coder-Base-v1.5 7B 继续预训练 120B 数学 tokens 再 SFT 得到）

## Sources
- https://arxiv.org/abs/2402.03300
- https://arxiv.org/pdf/2402.03300
- https://arxiv.org/html/2402.03300v3
- https://github.com/deepseek-ai/DeepSeek-Math
- https://huggingface.co/papers/2402.03300
- https://cameronrwolfe.substack.com/p/grpo
- https://www.oxen.ai/blog/how-deepseek-r1-grpo-and-previous-deepseek-models-work
