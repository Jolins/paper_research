---
type: paper
title: 'DPO Meets PPO: Reinforced Token Optimization for RLHF'
authors:
- Han Zhong
- Zikang Shan
- Guhao Feng
- Wei Xiong
- Xinle Cheng
- Li Zhao
- Di He
- Jiang Bian
- Liwei Wang
year: 2024
venue: ICML 2025 (Spotlight); arXiv 2404.18922 (v1 2024-04-29, v4 2025-05-21)
venue_tier: tier_1
url: https://arxiv.org/abs/2404.18922
arxiv_id: '2404.18922'
code_repo: https://github.com/zkshan2002/RTO
status: extracted
---

## Claim
首次把 RLHF 建模为 token-level MDP 而非 contextual bandit,理论证明 DPO 最优解隐式给出了 token-wise reward r_φ(s_t,a_t)=β·log(π_DPO(a_t|s_t)/π_ref(a_t|s_t));基于此提出 RTO,先用偏好数据跑 DPO 得到 token-level reward 函数,再用这一 dense reward 在 PPO 中做 token-level 优化,超越纯 DPO 和纯 PPO,并在 1/8 数据量即可达到 PPO 水平

## Research question
如何把 DPO 的离线偏好信号转化为 PPO 可用的 dense token-level reward 信号,从而同时享受 DPO 的稳定性和 PPO 的 on-policy 优化能力?RLHF 的正确粒度是 sentence-level bandit 还是 token-level MDP?

## Method
方法分两阶段: (1) 在偏好数据上先训练 DPO 得到 π_DPO,理论证明 DPO 最优解等价于在 token-level MDP 下解 KL-正则化 MDP,其隐含的 token 级 reward 为 β·log(π_DPO/π_ref);(2) 把该 token-level reward r_RTO 作为 dense reward 信号代入 PPO,对 SFT 模型做 on-policy token-level RL。实际形式 (eq 4.6): r_RTO(s_t,a_t)=β₁·log(π_DPO/π_ref) - β₂·log(π/π_ref),第一项是 DPO 隐式 reward,第二项是逐 token KL 正则(β₂=dpo_reward_scale 推荐 0.05)。不再使用显式 outcome reward model,用 DPO 的 log-ratio 直接充当 process reward。算法上是对原版 PPO 的 reward 源替换: 把 sparse sentence-level reward 换成 dense token-level implicit reward

## Evidence
- title/authors/venue: arxiv.org/abs/2404.18922 (ICML 2025 Spotlight)
- key_contribution: 论文 Abstract 与 Theorem 4.2 (token-wise reward 的 DPO 推导)
- reward_source: 论文 eq (4.6): r_RTO = β₁·log(π_DPO/π_ref) - β₂·log(π/π_ref)
- headline_metric (Llama-3-8B): GitHub README https://github.com/zkshan2002/RTO 的 AlpacaEval 2 / Arena-Hard 分数表
- headline_metric (Pythia-2.8B): 论文 Table 1 的 HH-RLHF Oracle Reward 与 GPT-4 胜率
- vs_grpo_delta: Abstract: 'outperforms PPO by 7.5 points on AlpacaEval 2 and by 4.1 points on Arena-Hard'; 'reaches PPO performance with 1/8 of the data'
- base_model: GitHub README 明确 Llama-3-8B-sft-mixture;论文正文早期实验用 Pythia-2.8B
- code_repo: GitHub zkshan2002/RTO README

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLHF (offline preference → online RL two-stage pipeline)
- base_model: (1) 学术实验: Pythia-2.8B(最早版本, HH-RLHF 单轮对话);(2) 工程化版本 (GitHub 与 ICML 2025 final): Llama-3-8B (OpenRLHF/Llama-3-8b-sft-mixture 作为 SFT 起点), 在 UltraFeedback 上训练

## Sources
- https://arxiv.org/abs/2404.18922
- https://arxiv.org/html/2404.18922v4
- https://arxiv.org/pdf/2404.18922
- https://ar5iv.labs.arxiv.org/html/2404.18922
- https://github.com/zkshan2002/RTO
- https://icml.cc/virtual/2025/poster/45726
- https://proceedings.mlr.press/v267/zhong25b.html
- https://huggingface.co/papers/2404.18922
- https://www.themoonlight.io/en/review/dpo-meets-ppo-reinforced-token-optimization-for-rlhf
