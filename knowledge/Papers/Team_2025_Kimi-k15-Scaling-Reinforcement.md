---
type: paper
title: 'Kimi k1.5: Scaling Reinforcement Learning with LLMs'
authors:
- Kimi Team
- Angang Du
- Bofei Gao
- Bowei Xing
- Changjiu Jiang
- Cheng Chen
- Cheng Li
- Chenjun Xiao
- Chenzhuang Du
- Chonghua Liao
- Chuning Tang
- Congcong Wang
- Dehao Zhang
- Enming Yuan
- Enzhe Lu
- Fengxiang Tang
- Flood Sung
- Guangda Wei
- Guokun Lai
- Haiqing Guo
- Han Zhu
- Hao Ding
- Hao Hu
- Hao Yang
- Hao Zhang
- Haotian Yao
- Haotian Zhao
- Haoyu Lu
- Haoze Li
- Haozhen Yu
- '... 等 95 位共同作者 (完整列表见 arXiv 2501.12599)'
year: 2025
venue: arXiv 2501.12599 (2025-01)
venue_tier: tier_4
url: https://arxiv.org/abs/2501.12599
arxiv_id: '2501.12599'
code_repo: https://github.com/MoonshotAI/Kimi-k1.5 (仅含技术报告 PDF/图片，未发布训练代码与模型权重)
status: extracted
---

## Claim
提出 Kimi k1.5 —— 多模态大模型的大规模 RL 训练系统。核心贡献: (1) 推导 long-CoT RL 的 online mirror descent 变体作为策略优化方法，在不使用 MCTS/value function/PRM 的情况下实现 SOTA reasoning；(2) 将 RL context window 扩展到 128k，观察到随 context 增长持续涨点；(3) partial rollouts 机制，将超长轨迹切段跨 iteration 续写，大幅提升长 CoT 训练效率；(4) long2short 技术 (模型融合 / 最短拒采 / DPO / long2short RL) 将长推理能力蒸馏到短 CoT；(5) 联合训练文本与视觉达到 multi-modal reasoning 能力。

## Research question
能否在不依赖 MCTS、value function、process reward model 等复杂技术的前提下，仅通过 long context scaling 与改进的 policy optimization 就让 LLM 达到与 OpenAI o1 同级的 reasoning 能力？

## Method
Kimi k1.5 不属于 GRPO 系派也不使用 PPO clipped surrogate，而是从相对熵正则化目标 max E[r] - τ·KL(π‖π_ref) 推导出 online mirror descent 的闭式解 π*(y,z|x) ∝ π_ref · exp(r/τ)，并在每个 iteration 将 π_ref 更新为当前策略 π_θi 实现迭代镜像下降。训练目标为 surrogate loss，其梯度形式类似 policy gradient 但带有 (1) 基于组内平均奖励 r̄ 的 baseline 去除方差；(2) log-probability ratio 的 L2 regularization 项（而非标准 forward KL 惩罚）。另外四个关键工程创新: (a) 长上下文 RL 扩至 128k，验证长度即 scaling；(b) Partial Rollouts——把长推理轨迹切段跨 iteration 续写，未完成片段存 replay buffer 下次由异步 worker 接续，从而摊销长轨迹生成成本；(c) Length Penalty——对正确答案按长度线性打分（鼓励更短），对错误答案给负惩罚；(d) Curriculum + Prioritized Sampling——按 grade 由易到难加权采样，同时按失败率 1-sᵢ 加权难题。明确声明不使用 MCTS、value function、process reward model，与 VAPO 的 value-based 路线恰好相反。

## Evidence
- key_contribution: arXiv 2501.12599 Abstract: '...long context scaling and improved policy optimization ... we achieve strong performance without relying on more complex techniques such as Monte Carlo tree search, value functions, and process reward models.'
- base_algorithm: arXiv 2501.12599 §Policy Optimization: 从相对熵正则化目标 max E[r] - τ·KL(π‖π_ref) 推导 OMD 闭式解 π* ∝ π_ref·exp(r/τ)，surrogate gradient 含 L2 on log-ratio 正则
- critic_used: arXiv 2501.12599 §Policy Optimization 明确: 'without relying on more complex techniques such as ... value functions'
- reward_source: arXiv 2501.12599 §Reward Model: Classic RM 准确率 84.4%，Chain-of-Thought RM 准确率 98.5%；数学/代码用 rule-based verifier
- headline_metric: arXiv 2501.12599 Abstract 与 Table 1-2: Long-CoT AIME 2024 pass@1 77.5 / MATH-500 96.2 / Codeforces 94th / LiveCodeBench 62.5 / MathVista 74.9；Short-CoT AIME 60.8 / MATH-500 94.6 / LiveCodeBench 47.3 / MathVista 70.1
- sampling_strategy: arXiv 2501.12599 §Training Infrastructure / §Sampling Strategies: Partial Rollouts (固定 token 预算 + replay buffer 续写 + repeat detection)，Curriculum Sampling (grade-based), Prioritized Sampling (1 - sᵢ)
- kl_handling: arXiv 2501.12599 §Policy Optimization Equation: surrogate gradient 含 (τ/2) ∇θ (log[π_θ/π_θi])² 项 (L2 on log-ratio)
- effective_tricks: arXiv 2501.12599 §Long Context Scaling / §Length Penalty / §Long2Short (模型融合/拒采/DPO/long2short RL)
- long_context: arXiv 2501.12599 Abstract: 'We scale the context window of RL to 128k and observe continued improvement of performance'

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT+RL (先做 long-CoT SFT warm-up 再做大规模 RL，prompt 选择与 long-CoT 激活依赖 SFT 阶段；RL 阶段为 RLVR + 部分 model-based reward 混合)
- base_model: Kimi k1.5 base 模型 (规模未公开披露，论文与 README 均未给出参数量)。论文通过对比 Kimi k1.5 long-CoT 与 short-CoT、不同 context 长度的 ablation 验证 scaling

## Sources
- https://arxiv.org/abs/2501.12599
- https://arxiv.org/pdf/2501.12599
- https://arxiv.org/html/2501.12599
- https://github.com/MoonshotAI/Kimi-k1.5
- https://github.com/MoonshotAI/Kimi-k1.5/blob/main/README.md
- https://huggingface.co/papers/2501.12599
- https://www.themoonlight.io/en/review/kimi-k15-scaling-reinforcement-learning-with-llms
- https://deep-diver.github.io/ai-paper-reviewer/paper-reviews/2501.12599/
