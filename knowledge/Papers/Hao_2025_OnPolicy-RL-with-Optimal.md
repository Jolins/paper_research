---
type: paper
title: On-Policy RL with Optimal Reward Baseline
authors:
- Yaru Hao
- Li Dong
- Xun Wu
- Shaohan Huang
- Zewen Chi
- Furu Wei
year: 2025
venue: arXiv 2505.23585 (v1 2025-05-29, v2 2025-06-04)
venue_tier: tier_4
url: https://arxiv.org/abs/2505.23585
arxiv_id: '2505.23585'
code_repo: https://github.com/microsoft/LMOps/tree/main/opo (官方 Microsoft LMOps 实现，基于
  verl v0.2.0 修改 core_algos.py)；verl 主线文档 https://verl.readthedocs.io/en/latest/algo/opo.html
status: extracted
---

## Claim
OPO 指出当前 GRPO 类算法的两个系统性不稳定源头：(1) 为了省 rollout 而使用松弛 on-policy (多步更新同一批样本) → 策略与采样分布漂移，引发 entropy collapse 与 reward hacking；(2) group baseline 用 mean/std 归一，虽直觉但并非方差最小意义下的最优。OPO 的主张是：严格 on-policy (每步都用当前策略新采样) + 理论最优 baseline 就足以稳定 RL 训练，完全可以扔掉 value model、reference model、KL 正则与 entropy 正则。作者形式化最小化 policy gradient variance 的 b*=E[‖∇log π‖²·r]/E[‖∇log π‖²]，并在 token-gradient 近似正交、norm 同分布假设下化简为 '按响应长度加权的奖励平均' b* ≈ Σ l_{y_i}·r(x,y_i) / Σ l_{y_i}，从而将最优 baseline 以零额外成本集成进现有 critic-free pipeline。实验中 OPO 在 DeepSeek-R1-Distill-Qwen-7B 上相对 GRPO 得到 AIME24 +0.54、MATH500 +0.16、AIME25 -0.21 的小幅但一致的 pass@1 提升，在 pass@8/pass@16 上优势被放大 (AIME25 pass@16 85.33 vs GRPO 81.33，+4.0)，并且无需任何正则就实现更低的 KL drift 与更高的 entropy / 多样性。

## Research question
在 RLVR / LLM post-training 场景下，是否存在一种极简的 critic-free、reference-free、regularization-free 的 on-policy 目标，其唯一的设计自由度 (reward baseline) 由 'minimize policy gradient variance' 这一统计原理唯一确定？这种方案与 GRPO 的 mean-std group baseline、REINFORCE++ 的 batch-level z-score、Dr. GRPO 的 'mean-only' 相比会发生什么？

## Method
OPO 从最小化梯度方差的一阶条件出发 (d/db E[(∇log π(y|x)·(r-b))²]=0)，解出最优 baseline 的严格形式 b*=E_y[‖∇log π‖²·r]/E_y[‖∇log π‖²]。由于每个样本的梯度范数难以显式计算，作者在两条简化假设下得到可行形式：(i) 同一 prompt 内不同响应的 token-level 梯度近似正交；(ii) 每个 token 的梯度范数分布相同。在这两条下 ‖∇log π(y|x)‖² ≈ l_y · c（响应长度 × 常数），故 b*(x) ≈ Σ l_{y_i}·r(x,y_i) / Σ l_{y_i}，即 '响应长度加权的奖励平均'。OPO 目标为 J_OPO(θ)=E[(1/K) Σ log π_θ(y_i|x)·(r(x,y_i)-b*(x))]，不含 importance ratio、不含 clipping、不含 KL penalty、不含 entropy bonus、不含 ratio 之外的任何正则项。训练时每一 step 均用 π_θ 即时采样 K 条响应 (严格 on-policy)，batch=256 prompts × K=8 或 K=16，learning rate 1e-6。论文主张严格 on-policy 是稳定训练的必要条件：Table 1 对比显示松弛 off-policy 训练在 AIME24 pass@1 为 53.50 而严格 on-policy 为 55.42，off-policy 还伴随显著更高的 Rep-5 / Self-BLEU (重复 & 模板化)。

## Evidence
- author_lab: arXiv 2505.23585 v2 Abstract & GitHub microsoft/LMOps/opo README：所有作者均标注 Microsoft Research，无二级单位
- key_contribution: arXiv 2505.23585 v2 Abstract：'exact on-policy training … integrates … a practically feasible formulation of the optimal reward baseline, which minimizes the variance of policy gradient estimators, eliminating the need for auxiliary models and regularization terms'
- advantage_computation: arXiv 2505.23585 v2 §3 Eq. 9：b*(x)=E[‖∇_θ log π_θ(y|x)‖²·r(x,y)]/E[‖∇_θ log π_θ(y|x)‖²]；Eq. 10 在 token-gradient 近似正交 + norm 同分布假设下化简为 b*(x)=Σ l_{y_i}·r(x,y_i)/Σ l_{y_i}
- method_summary: arXiv 2505.23585 v2 §2-3 推导与 §4 算法 1；§4.2 Ablation on-policy vs off-policy 与 Table 1 的 pass@k 数字
- headline_metric: arXiv 2505.23585 v2 Table 2：DeepSeek-R1-Distill-Qwen-7B 上 SFT/GRPO/OPO 在 MATH-500 / AIME 2024 / AIME 2025 的 pass@1-16 完整数值矩阵
- vs_grpo_delta: arXiv 2505.23585 v2 Table 2 (OPO vs GRPO) 与 Table 4 (Rep-5 / Self-BLEU 多样性指标)
- training_steps: arXiv 2505.23585 v2 §4 实验设置：on-policy vs off-policy 500 steps、batch 256、K=16、lr 1e-6、8k 长度；SFT-then-RL 主实验 batch 256、K=8、24k 长度
- code_repo: GitHub microsoft/LMOps/opo README 与 verl.readthedocs.io/en/latest/algo/opo.html 官方文档页
- kl_handling: GitHub microsoft/LMOps/opo README：'set kl_loss_coef=0, entropy_coeff=0' 明确关闭 KL 与 entropy 正则；论文 §4 声明 'without auxiliary models or regularization terms'
- reward_source: arXiv 2505.23585 v2 §4 Dataset：Skywork-OR1-RL-Data math subset；rule-based verifiable math reward
- stability_issue_addressed: arXiv 2505.23585 v2 Table 3 off-policy vs on-policy 的 Rep-5/Self-BLEU 与 Fig. 2 训练 entropy 曲线
- base_model: arXiv 2505.23585 v2 §4：DeepSeek-R1-Distill-Qwen-7B 为主实验，DeepSeek-R1-Distill-Qwen-1.5B 为附录对照
- base_algorithm: arXiv 2505.23585 v2 §3：OPO 的目标是 J=E[(1/K) Σ log π·A_i]，属于 critic-free REINFORCE 族；与 GRPO 区别在 advantage baseline

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT+RL / 严格 on-policy 的 RLVR：从 DeepSeek-R1-Distill-Qwen 模型出发，用 rule-based verifiable reward 做 on-policy policy gradient 训练
- base_model: DeepSeek-R1-Distill-Qwen-7B (主实验 SFT-then-RL)；DeepSeek-R1-Distill-Qwen-1.5B (Reinforce++ 对照实验与规模扫描)；base 模型本身是 DeepSeek-R1 从 Qwen-2.5 蒸馏而来，已具备基础的数学 reasoning 能力

## Sources
- https://arxiv.org/abs/2505.23585
- https://arxiv.org/html/2505.23585v2
- https://arxiv.org/pdf/2505.23585
- https://github.com/microsoft/LMOps/tree/main/opo
- https://verl.readthedocs.io/en/latest/algo/opo.html
- https://huggingface.co/papers/2505.23585
- https://www.alphaxiv.org/abs/2505.23585
- https://neurohive.io/en/state-of-the-art/strict-on-policy-training-with-optimal-baseline-microsoft-introduces-simplified-algorithm-for-rlhf/
- https://github.com/huggingface/trl/issues/3540
