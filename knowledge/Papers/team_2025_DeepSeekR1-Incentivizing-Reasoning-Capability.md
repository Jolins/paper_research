---
type: paper
title: 'DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement
  Learning'
authors:
- DeepSeek-AI team
- Daya Guo
- Dejian Yang
- Haowei Zhang
- Junxiao Song
- Ruoyu Zhang
- Runxin Xu
- Qihao Zhu
- Shirong Ma
- Peiyi Wang
- Xiao Bi
- Zhihong Shao
- Wenfeng Liang
year: 2025
venue: Nature (2025) / arXiv 2501.12948
venue_tier: tier_1
url: https://arxiv.org/abs/2501.12948
arxiv_id: '2501.12948'
code_repo: https://github.com/deepseek-ai/DeepSeek-R1
status: extracted
---

## Claim
首次开源证明:无需任何 SFT 冷启动,仅用 GRPO + rule-based verifiable rewards 对 base model (DeepSeek-V3-Base, 671B MoE/37B active) 做 pure RL,就能自发涌现出 self-verification、反思、超长 CoT 等复杂推理行为(DeepSeek-R1-Zero)。进一步提出 R1 的四阶段 pipeline(cold-start SFT → reasoning RL → rejection-sampled SFT → multi-task RL),在 AIME 2024 上达到 79.8% pass@1,MATH-500 达到 97.3%,与 OpenAI o1-1217 相当。并公开释放 R1、R1-Zero 及基于 Qwen/Llama 蒸馏的 1.5B-70B 小模型。

## Research question
(1) 是否可以完全跳过 SFT,仅用 RL 就从 base model 诱导出复杂的长 CoT 推理能力? (2) 如果可以,这个过程中推理行为(反思、自我验证、超长 CoT)是否能自发涌现? (3) 如何用最小的冷启动数据与多阶段 RL 得到既有强推理又可读的最终模型? (4) 能否通过蒸馏将这些能力迁移到更小的模型?

## Method
R1-Zero:直接在 DeepSeek-V3-Base 上运行 GRPO,reward 仅由 rule-based 的 accuracy reward (数学答案匹配、代码 compile/unit test)和 format reward (强制 <think>...</think><answer>...</answer> 标签)组成,无任何 SFT 冷启动、无神经 reward model、无 process reward。训练中 pass@1 从 15.6%(AIME24) 自发上升到 71.0%,并伴随 response length 随 step 单调增长 + 反思行为自发涌现。R1:针对 R1-Zero 可读性差、语言混杂问题,采用四阶段 pipeline:(1) 用数千条长 CoT 数据做 cold-start SFT;(2) 在冷启动模型上做推理 RL(同 R1-Zero,再加语言一致性 reward 抑制多语混杂);(3) 用训练好的 reasoning 模型配合 DeepSeek-V3 做 rejection sampling,得到 600K 推理 + 200K 通用样本,再做 SFT;(4) 最后做全任务 RL 对齐(helpfulness、harmlessness、reasoning)。全程使用 GRPO,不使用 value network,不使用神经 reward model(作者明确警示神经 RM 在大规模 RL 下易 reward hacking)。

## Evidence
- advantage_computation: DeepSeek-R1 paper Section 2.2 (Algorithm), inherits GRPO from DeepSeekMath with group-relative (r-mean)/std normalization
- clip_strategy: DeepSeek-R1 paper Section 2.2, standard GRPO symmetric PPO clipping (no clip-higher modification)
- kl_handling: DeepSeek-R1 paper Section 2.2, KL penalty against reference policy (V3-Base for R1-Zero; SFT checkpoints for R1 stages)
- sampling_strategy: Third-party analysis (Philipp Schmid blog, Oxen.ai): G=16 rollouts per question × 32 unique questions per step = 512 batch, max_length 32768
- reward_source: DeepSeek-R1 paper Section 2.2.2 (R1-Zero) and 2.3.2 (R1): rule-based accuracy reward (math boxed matching, code compile/unit test) + format reward; explicit rejection of neural reward models due to reward hacking concerns
- headline_metric: DeepSeek-R1 paper Table 3/4/5 and Figure 2: R1 AIME24=79.8% pass@1, MATH-500=97.3%, Codeforces Elo=2029, LiveCodeBench=65.9%, GPQA-Diamond=71.5%, MMLU=90.8%; R1-Zero AIME24 trajectory 15.6% → 71.0% (Figure 2)
- vs_grpo_delta: DeepSeek-R1 paper Figure 2 (R1-Zero AIME24 learning curve), Table 3 (R1 vs o1-1217 comparison)
- stability_issue_addressed: DeepSeek-R1 paper Section 2.2.4 (R1-Zero limitations: poor readability, language mixing), Section 4 (unsuccessful attempts: MCTS, PRM)
- effective_tricks: DeepSeek-R1 paper Section 2.3 (cold-start + multi-stage pipeline), Section 3 (distillation vs RL on small models, Table 6)
- ineffective_tricks: DeepSeek-R1 paper Section 4 (Unsuccessful Attempts: explicit negative results on MCTS and PRM)
- base_model: DeepSeek-R1 paper Section 2.1, base = DeepSeek-V3-Base (671B MoE, 37B activated per token)

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RL-zero（R1-Zero）/ SFT+RL 多阶段（R1）；核心创新在 RLVR (RL from Verifiable Rewards)
- base_model: DeepSeek-V3-Base（671B 参数 MoE, 37B 活跃参数/token);蒸馏版本使用 Qwen2.5-Math-1.5B/7B/14B/32B 和 Llama-3.1-8B/3.3-70B

## Sources
- https://arxiv.org/abs/2501.12948
- https://arxiv.org/pdf/2501.12948
- https://arxiv.org/html/2501.12948v1
- https://www.nature.com/articles/s41586-025-09422-z
- https://github.com/deepseek-ai/DeepSeek-R1
- https://huggingface.co/deepseek-ai/DeepSeek-R1-Zero
- https://deepwiki.com/deepseek-ai/DeepSeek-R1/2.1-deepseek-r1-zero
- https://www.interconnects.ai/p/deepseek-r1-recipe-for-o1
- https://www.oxen.ai/blog/how-deepseek-r1-grpo-and-previous-deepseek-models-work
- https://galileo.ai/blog/deepseek-reinforcement-learning
