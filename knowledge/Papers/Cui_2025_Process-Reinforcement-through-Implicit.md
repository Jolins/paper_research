---
type: paper
title: Process Reinforcement through Implicit Rewards (PRIME)
authors:
- Ganqu Cui
- Lifan Yuan
- Zefan Wang
- Hanbin Wang
- Yuchen Zhang
- Jiacheng Chen
- Wendi Li
- Bingxiang He
- Yuchen Fan
- Tianyu Yu
- Qixin Xu
- Weize Chen
- Jiarui Yuan
- Huayu Chen
- Kaiyan Zhang
- Xingtai Lv
- Shuo Wang
- Yuan Yao
- Xu Han
- Hao Peng
- Yu Cheng
- Zhiyuan Liu
- Maosong Sun
- Bowen Zhou
- Ning Ding
year: 2025
venue: arXiv 预印本 2025-02（Shanghai AI Lab / Tsinghua C3I / UIUC）
venue_tier: tier_4
url: https://arxiv.org/abs/2502.01456
arxiv_id: '2502.01456'
code_repo: https://github.com/PRIME-RL/PRIME
status: extracted
---

## Claim
提出 PRIME：利用 implicit PRM——基于 DPO 理论，r_φ(y_t) := β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)] 可在仅有 outcome label 情况下训练得到，无需显式 process label。并把 PRM 作为 RL 训练中的 online 组件，与 policy 同步更新；避免 reward hacking（Figure 5 显示 offline PRM 准确率随训练下降，online PRM 反向上升）。PRIME 与 RLOO/REINFORCE/GRPO/PPO 任意 advantage function 组合，并能省掉独立 reward model 训练阶段。在 Qwen2.5-Math-7B-Base 上训练得到 Eurus-2-7B-PRIME，AIME 2024 达到 26.7% pass@1、MATH-500 达到 79.2%，平均 7 项 reasoning benchmark 超越 Qwen2.5-Math-7B-Instruct，且仅用 10% 的训练数据。

## Research question
RL for LLM reasoning 中稠密 process reward 的潜力因训练 PRM 成本高、易 reward hacking 而未被释放；能否在仅有 outcome label 的条件下即时训练 PRM、并与 policy 同步 online 更新，从而把 dense reward 带入主流 RL pipeline 而无需额外 reward model 训练阶段？

## Method
PRIME 的核心创新在 reward 与 advantage 两端：(1) Implicit PRM：把 token-level process reward 定义为 r_φ(y_t) = β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)]，其中 π_φ 是从 SFT 模型初始化的 reward LM、π_ref 是 frozen reference。根据 Rafailov et al. (2024) 的结论，用 cross-entropy 只在 outcome label (正确 / 错误) 上训练 π_φ 即可使 r_φ 自然成为有效的 process reward（DPO 学的是 Q 函数）。(2) Online PRM 更新：在 RL 每一步，先对 batch rollout 做 forward 计算 token-level r_φ(y_t) 作为 process reward 送入 advantage 计算；再以同一 batch 的 outcome label 做 cross-entropy 更新 π_φ——使 PRM 永远跟随 policy 分布，避免 overoptimization。(3) Advantage 计算：最终 advantage 同时包含 process 项和 outcome 项。论文默认用 RLOO 作为 baseline：A_t^i = Σ_{s=t}^{|y^i|} γ^{s-t}[r_φ(y_s^i) − (1/(K-1))Σ_{j≠i} r̄_φ(y^j)] + [r_o(y^i) − (1/(K-1))Σ_{j≠i} r_o(y^j)]，process 项带 discounted return + leave-one-out baseline，outcome 项直接 LOO baseline。(4) 保留 PPO clip surrogate loss（ε 较紧，约 0.01）以保证更新稳定。(5) Online prompt filtering：仅保留当前 policy 正确率在 [0.2, 0.8] 的 prompt，平衡 PRM online 训练数据分布，降低 RL 方差。(6) KL coefficient 设为 0（完全不做显式 KL 正则）。(7) 用 veRL 框架，rollout 256 prompt × 4 samples/prompt；policy lr 5e-7，PRM lr 1e-6，β=0.05。

## Evidence
- reward_source: arXiv 2502.01456 Section 3.1 + Eq. (3)：r_φ(y_t) = β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)]，β=0.05 见 Section 4.1
- advantage_computation: arXiv 2502.01456 Section 3.2：process 项 discounted LOO + outcome 项 LOO；RLOO 为默认 advantage 估计
- critic_used: arXiv 2502.01456 Section 5.4 / Figure 8：'an additional value model does not benefit policy performance'；用 Implicit PRM 作 reward 优于作 value
- kl_handling: arXiv 2502.01456 Section 4.1 原文：'We set KL coefficient to 0 in all experiments'
- headline_metric: arXiv 2502.01456 Section 4.2 + Figure 12 + Table 1：AIME 2024 26.7%, MATH-500 79.2%, AMC 57.8%, Minerva 38.6%, OlympiadBench 42.1%；Eurus-2-7B-SFT → PRIME 平均 +16.7%
- vs_grpo_delta: arXiv 2502.01456 Section 4.3 Figure 3：PRIME vs RLOO-OV 相同 240 步，training reward +6.9%，sample efficiency 2.5×；Section 5.3 Figure 7：PRIME 对 RLOO/REINFORCE/GRPO/PPO 均一致增强
- stability_issue_addressed: arXiv 2502.01456 Section 5.1 Figure 5：offline PRM classification accuracy 随训练下降，online PRM 反而上升
- sampling_strategy: arXiv 2502.01456 Algorithm 1 + Appendix：online prompt filter 保留正确率 ∈ [0.2, 0.8] 的 prompt
- training_steps: arXiv 2502.01456 Section 4.3 + 5.2：240 steps RLOO vs 592 steps PRIME 同等 reward；Scaling 到 800 steps / 16 samples
- compute_cost: arXiv 2502.01456 Section 4 + Section 4.3：8×A800 GPU；PRIME 单步比 RLOO 慢 24% 但总 steps 降至 40%；230K SFT + 150K queries × 4 samples RL
- base_model: arXiv 2502.01456 Abstract + Section 4：Qwen2.5-Math-7B-Base 作主实验 base
- reproducibility: github.com/PRIME-RL/PRIME：完整 veRL 训练代码；huggingface.co/PRIME-RL/Eurus-2-7B-PRIME：模型权重
- ineffective_tricks: arXiv 2502.01456 Section 5.4 Figure 8 (value model variants) + Section 5.1 Figure 4 (EurusPRM vs 直接 SFT 初始化)

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT+RL（RLVR）——先在 230K 开源样本上做 SFT 得到 Eurus-2-7B-SFT，再进入 PRIME RL 阶段；另有 RL-zero setting 从 Qwen2.5-Math-7B-Base 直接起步
- base_model: Qwen2.5-Math-7B-Base（主实验）；也做过从 Eurus-2-7B-SFT (230K SFT 过的 Qwen2.5-Math-7B) 出发的 SFT+RL 配置。两种 setting 下 PRIME 均优于 outcome-only RLOO

## Sources
- https://arxiv.org/abs/2502.01456
- https://arxiv.org/html/2502.01456v1
- https://arxiv.org/html/2502.01456v2
- https://github.com/PRIME-RL/PRIME
- https://huggingface.co/papers/2502.01456
- https://huggingface.co/PRIME-RL/Eurus-2-7B-PRIME
- https://www.semanticscholar.org/paper/e23379a9752f57732d311f7a97af2c69af6fae7b
