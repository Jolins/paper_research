---
type: paper
title: 'It Takes Two: Your GRPO Is Secretly DPO'
authors:
- Yihong Wu
- Liheng Ma
- Lei Ding
- Muzhi Li
- Xinyu Wang
- Kejia Chen
- Zhan Su
- Zhanguang Zhang
- Chenyang Huang
- Yingxue Zhang
- Mark Coates
- Jian-Yun Nie
year: 2025
venue: arXiv 2510.00977 (v1 2025-10-01, v2 2026-01-30)
venue_tier: tier_4
url: https://arxiv.org/abs/2510.00977
arxiv_id: '2510.00977'
code_repo: 未披露 (论文正文与 HuggingFace Paper 页均未提供官方代码链接)
status: extracted
---

## Claim
从 contrastive learning 视角重新诠释 GRPO：证明 GRPO 的目标函数在 RLVR 二元奖励下本质上是一个 N-vs-M 对比损失的 Monte Carlo 估计，其与 DPO 的 1-vs-1 对比损失共享相同的梯度结构，group size G 只影响 MC 估计方差而非 bias。在此洞察上提出 2-GRPO (group size=2 的极小配置)：仅在一个 pair 中 r₁≠r₂ 时给出 ±1 的离散 advantage，同时按线性 lr-batch 规则放大 batch size 与学习率以补偿单步梯度方差。实验中 2-GRPO 仅用 12.5% 的 rollout (0.15M vs 1.2M) 和少于 21% 的训练时间 (降幅 >70%)，就在五项数学 benchmark 上与 16-GRPO 达成 98.1% 的平均性能留存，彻底挑战 'GRPO 需要大 group 才能稳定' 的主流假设。

## Research question
GRPO 的效用是否真的来自 'large group size 支撑的精确 reward 标准化'？还是其本质是一个隐式对比目标、只要保留正负样本配对即可？如果是后者，那么类似 DPO 的单对 (1-vs-1) 样本是否足够？即 G=2 的 2-GRPO 能否在理论与经验上与 16-GRPO 持平，从而大幅节省 rollout 成本？

## Method
2-GRPO 通过两步改造把 GRPO 化简为 DPO 式的对比目标：(1) 理论侧 —— 论文 §3 Proposition 3.2/3.3 证明 GRPO 的 true objective 等价于一个 N-vs-M contrastive loss，其梯度可写成 ∇J = E_q[(1/G⁺) Σ c(o⁺)∇log π(o⁺) - (1/G⁻) Σ c(o⁻)∇log π(o⁻)]，与 DPO 梯度 -β·E[σ(r̂(o⁻)-r̂(o⁺))·(∇log π(o⁺)-∇log π(o⁻))] 共享相同的 positive-negative 对比结构，区别仅在 GRPO 用 importance sampling 而 DPO 用 log-likelihood。在 RLVR 二元 reward 下 advantage 退化为 A⁺=√((1-p̂)/p̂)、A⁻=-√(p̂/(1-p̂))。(2) 算法侧 —— 取 G=2，仅在两条 rollout 奖励不同 (r₁≠r₂) 时计入指示函数，advantage 简化为 ±1 的离散值 (另一个替换：把 2-GRPO 的 std √(p(1-p)) 替换为常量 1/2，等价于 proposition 4.1 的形式)，此时目标可写为 J_{2-GRPO}=E[𝟙(r₁≠r₂)·½·(clip(IR⁺)-clip(IR⁻))]。为补偿单步梯度方差，batch 规模从 Q=32 × G=16 调整为 Q=256 × G=2（每 mini-batch 仍为 512 rollouts），学习率按 Goyal et al. 2017 的线性 lr-batch 规则由 1e-6 提升到 8e-6。Proposition 4.1 证明 2-GRPO advantage 在极限下 unbiased；Proposition 4.4 证明在相同总 rollouts 预算下 2-GRPO 在难题上的 coverage 概率不低于 16-GRPO。

## Evidence
- author_lab: arXiv 2510.00977 v1 首页作者脚注：1 Université de Montréal，2 McGill University，3 Mila - Quebec AI Institute，4 University of Manitoba，5 CUHK，6 Zhejiang University，7 Huawei Noah's Ark Lab，8 University of Alberta，9 Amii
- key_contribution: arXiv 2510.00977 v1 Abstract 与 §4.2：'2-GRPO retains 98.1% of the performance of 16-GRPO, while requiring only 12.5% of the rollouts and 21% of the training time'
- advantage_computation: arXiv 2510.00977 v1 §A.1 Equations A_q⁺=√((1-p̂)/p̂), A_q⁻=-√(p̂/(1-p̂))；§4.1 Proposition 4.1 (Case 2) lim E[Y_{i,j}|X_{i,j}=x]=x-p
- method_summary: arXiv 2510.00977 v1 §3.3 将 GRPO 目标写成 N-vs-M contrastive loss；§4 提出 2-GRPO 的 Q=256×G=2、lr=8e-6 配方
- headline_metric: arXiv 2510.00977 v1 §5.2 Table 1：完整的 2-GRPO vs 16-GRPO 数值矩阵，含训练时间与 Δ% 行
- training_steps: arXiv 2510.00977 v1 §5.1 Hyper-parameters：'All models are trained for 10 epochs. 16-GRPO is trained with batch sizes of 32 (32 prompts and 16 rollouts per prompt) and a learning rate 1e-6. 2-GRPO … batch size of 256 (256 prompts and 2 rollouts per prompt). Both case will have 512 rollouts in each mini-batch'
- compute_cost: arXiv 2510.00977 v1 §5.1：'All 1.5B models are trained on 4 GPUs. Qwen-7B is trained on 8 GPUs.'；Table 1 wall-clock 从 2.05h 到 38.40h
- base_model: arXiv 2510.00977 v1 §5.1 Dataset and Baselines：Qwen-2.5-Math-1.5B, Qwen-2.5-Math-7B, DeepSeek-R1-Distill-Qwen-1.5B
- reward_source: arXiv 2510.00977 v1 §A.1：'In the RLVR setting, rewards are binary, which leads to binary advantages given a prompt'
- ablation_dimensions: arXiv 2510.00977 v1 Appendix B.2：对 k-GRPO (k=4, 8) 做了 group size ablation；§5.1 与 §5.2 覆盖 3 个 base model × 2 个数据集 × 5 个 benchmark
- vs_grpo_delta: arXiv 2510.00977 v1 §5.2 Table 1 的 Δ 行；§5.3 Fig. 1/2 reward 与 eval-score 曲线显示 2-GRPO 与 16-GRPO 在 in-distribution 上基本重合
- venue: arXiv 2510.00977 v1 提交日期 2025-10-01，v2 更新 2026-01-30，分类 cs.LG; cs.CL

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: pure RL (RLVR)：从 Qwen2.5-Math base / DeepSeek-R1-Distill 出发，rule-based verifiable reward 的 group policy gradient 训练
- base_model: Qwen2.5-Math-1.5B (Qwen-1.5B)、Qwen2.5-Math-7B (Qwen-7B)、DeepSeek-R1-Distill-Qwen-1.5B (DS-1.5B)；1.5B 模型用 4 GPU 训练，7B 用 8 GPU 训练

## Sources
- https://arxiv.org/abs/2510.00977
- https://arxiv.org/html/2510.00977v1
- https://arxiv.org/html/2510.00977v2
- https://arxiv.org/pdf/2510.00977
- https://huggingface.co/papers/2510.00977
- https://www.semanticscholar.org/paper/It-Takes-Two:-Your-GRPO-Is-Secretly-DPO-Wu-Ma/6d3646d4ebe0c3ab7c9af63589a93e6c57d504dc
- https://openreview.net/forum?id=3axBqFqDgk
- https://www.alphaxiv.org/overview/2510.00977v1
