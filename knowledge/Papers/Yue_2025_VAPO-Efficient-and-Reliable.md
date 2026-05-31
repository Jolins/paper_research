---
type: paper
title: 'VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning
  Tasks'
authors:
- Yu Yue
- Yufeng Yuan
- Qiying Yu
- Xiaochen Zuo
- Ruofei Zhu
- Wenyuan Xu
- Jiaze Chen
- Chengyi Wang
- TianTian Fan
- Zhengyin Du
- Xiangpeng Wei
- Xiangyu Yu
year: 2025
venue: arXiv preprint
venue_tier: tier_4
url: https://arxiv.org/abs/2504.05118
arxiv_id: '2504.05118'
code_repo: https://github.com/verl-project/verl
status: extracted
---

## Claim
ByteDance Seed 提出 Value-based Augmented PPO (VAPO)，正面回应 critic-free 路线（DAPO/GRPO）并论证 value network 对长链式推理 (long CoT) 仍然有效。在 Qwen2.5-32B 上通过 7 项系统性改进（Value-Pretraining、Decoupled-GAE、Length-adaptive GAE、Clip-Higher、Token-level Policy Gradient Loss、Positive Example LM Loss、Group-Sampling），AIME24 达到 60.4 pass@32，超 DeepSeek-R1-Zero-Qwen-32B (47) 和 DAPO (50) 均 >10 点；5000 步内达到 SOTA，三次重复实验零崩溃。

## Research question
在 long-CoT 数学推理场景下，value network 真的像 critic-free 派系宣称的那样学不动吗？若能针对 value bias、异构序列长度、奖励稀疏这三大痛点对症下药，基于 value 的 PPO 能否反超无 critic 的 GRPO/DAPO？

## Method
VAPO 以 PPO 为基座，针对长 CoT 场景的三大挑战（value model bias、sequence 长度异构、奖励稀疏）引入 7 项修改。(1) Value-Pretraining：用固定策略采样，以 Monte-Carlo return 预训练 critic 直到 value loss 与 explained variance 充分低，解决 value collapse；(2) Decoupled-GAE：critic 用 λ=1.0（无偏），policy 用 λ=0.95（收敛更快）分别优化；(3) Length-adaptive GAE：policy 侧的 λ 按序列长度自适应，λ=1-1/(α·l), α=0.05，短/长序列均衡；(4) Clip-Higher：不对称 clipping ε_low=0.2、ε_high=0.28；(5) Token-level Policy Gradient Loss：对所有 token 均匀加权，长序列 token 不被稀释；(6) Positive Example LM Loss：对正确 rollout 额外加 NLL 项，μ=0.1 权重补偿奖励稀疏；(7) Group-Sampling：512 prompt × 16 samples/prompt 提供丰富对比信号。base model Qwen2.5-32B（无 SFT 数据）。

## Evidence
- title: arXiv 2504.05118 abstract page
- authors: arXiv 2504.05118 author list (Core Algorithm Team: Yu Yue et al.)
- author_lab: arXiv 2504.05118 affiliation footer: ByteDance Seed; Qiying Yu also SIA-Lab of Tsinghua AIR
- headline_metric: arXiv 2504.05118 Table 1 & Abstract: AIME24 60.4, 5000 steps, 三次重复 60-61
- vs_grpo_delta: arXiv 2504.05118 Table 1: Vanilla PPO 5, DeepSeek-R1-Zero-Qwen-32B 47, DAPO 50, VAPO 60
- effective_tricks: arXiv 2504.05118 Table 1 ablation: w/o Value-Pretraining 11, w/o Decoupled-GAE 33, w/o Length-adaptive GAE 45, w/o Clip-Higher 46, w/o Token-level Loss 53, w/o Positive Example LM Loss 54, w/o Group-Sampling 55, full VAPO 60
- clip_strategy: arXiv 2504.05118: Clip-Higher ε_low=0.2, ε_high=0.28
- advantage_computation: arXiv 2504.05118: Decoupled-GAE λ_critic=1.0 λ_policy=0.95；Length-adaptive GAE λ_policy=1-1/(α·l), α=0.05
- critic_used: arXiv 2504.05118: Value-Pretraining (MC return pretrain critic), actor lr 1e-6 critic lr 2e-6, value warmup 50 step
- loss_aggregation: arXiv 2504.05118: Token-level Policy Gradient Loss formula L=-1/Σ|o_i|·ΣΣmin(r·Â, clip(·))
- reward_source: arXiv 2504.05118: rule-based verifiable reward + Positive Example LM Loss (NLL on correct trajectories) with μ=0.1
- sampling_strategy: arXiv 2504.05118: Group-Sampling 512 prompts × 16 samples each
- base_model: arXiv 2504.05118: Qwen2.5-32B pre-trained, 无 SFT 数据
- training_steps: arXiv 2504.05118: 5000 steps, batch 8192 prompts, mini-batch 512, value warmup 50
- stability_issue_addressed: arXiv 2504.05118 摘要: 'reaches SOTA in 5000 steps with no training crashes', three repeated runs 60-61

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR
- base_model: Qwen2.5-32B (pre-trained, 无 SFT 数据)

## Sources
- https://arxiv.org/abs/2504.05118
- https://arxiv.org/html/2504.05118v2
- https://arxiv.org/pdf/2504.05118
- https://www.alphaxiv.org/overview/2504.05118v3
- https://www.marktechpost.com/2025/04/10/bytedance-introduces-vapo-a-novel-reinforcement-learning-framework-for-advanced-reasoning-tasks/
- https://github.com/verl-project/verl
