---
type: paper
title: 'SimpleRL-Zoo: Investigating and Taming Zero Reinforcement Learning for Open
  Base Models in the Wild'
authors:
- Weihao Zeng
- Yuzhen Huang
- Qian Liu
- Wei Liu
- Keqing He
- Zejun Ma
- Junxian He
year: 2025
venue: arXiv 2503.18892 / COLM 2025
venue_tier: tier_2
url: https://arxiv.org/abs/2503.18892
arxiv_id: '2503.18892'
code_repo: https://github.com/hkust-nlp/simpleRL-reason
status: extracted
---

## Claim
首次在 10 个不同家族/尺寸的 base model 上系统复现 DeepSeek-R1-Zero 式的 zero RL 训练，证明该范式的普适性但也指出其脆弱边界：(1) format reward 调整 + query difficulty 过滤是跨 setup 稳定有效的两个核心杠杆；(2) 首次在非 Qwen 家族的小模型（LLaMA3-8B、Mistral、DeepSeek-Math）上观察到 'cognitive verification' / aha moment；(3) 否定 'response length 增长 = reasoning 涌现' 的简化叙事——二者并不总相关；(4) 完整开源训练代码、10 个模型 checkpoint、分析工具，为社区提供 zero RL 的可重复实证基准。

## Research question
DeepSeek-R1-Zero 的 pure RL + rule-based reward 范式能否跨不同基座泛化？哪些设计决策跨 setup 稳健有效，哪些是 Qwen2.5 独有的 artifact？

## Method
SimpleRL-Zoo 不提新算法，采用标准 GRPO + rule-based verifiable reward 作为底座，在 10 个不同 base model 上做统一超参的大规模实证。核心方法学贡献在 reward 设计与数据控制：(1) Format reward 设计 — 针对不同 base model 调整对 <think> 标签/boxed 答案结构的格式奖励权重，过强的 format reward 会抑制小模型的推理涌现；(2) Query difficulty filtering — 过滤掉过易/过难的 prompt，让模型在梯度信号最丰富的中等难度区间训练；(3) 训练框架基于 Ray + vLLM 的高性能 rollout，支持长序列生成；(4) 消融 KL penalty、entropy bonus、Clip-Higher 等 trick，观察哪些在跨 base model 时稳健。作者明确不自称方法论文，定位为 'in-the-wild reproduction study'。

## Evidence
- author_lab: arXiv 2503.18892 作者列表 + GitHub hkust-nlp/simpleRL-reason，首作 Weihao Zeng 与通讯 Junxian He 均为 HKUST-NLP
- base_model: arXiv 2503.18892 §1 / Table 1：明确列出 10 个 base model 覆盖 LLaMA3 / Mistral / DeepSeek-Math / Qwen2.5 / Qwen2.5-Math 家族
- base_algorithm: arXiv 2503.18892 §方法部分：使用 GRPO + Ray + vLLM 训练栈
- effective_tricks: arXiv 2503.18892 §3-4 讨论：format reward 调整 + query difficulty 是跨 base model 稳健的杠杆
- ineffective_tricks: arXiv 2503.18892 §4 Observation：length 增长与 aha moment 不强相关 (Figure); format reward 过强有害
- venue: COLM 2025 accepted (OpenReview vSMCBUgrQj)
- reproducibility: GitHub hkust-nlp/simpleRL-reason + HuggingFace hkust-nlp/simplerl-zoo collection 完整开源

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RL-zero (pure RL from base model, RLVR)
- base_model: 10 个 base model 对比：Llama-3.1-8B、Mistral-7B、Mistral-Small-24B、DeepSeek-Math-7B、Qwen2.5-Math-7B、Qwen2.5-0.5B、Qwen2.5-1.5B、Qwen2.5-7B、Qwen2.5-14B、Qwen2.5-32B — 覆盖三个模型家族与 0.5B-32B 六个尺寸。

## Sources
- https://arxiv.org/abs/2503.18892
- https://arxiv.org/abs/2503.18892v3
- https://arxiv.org/pdf/2503.18892
- https://github.com/hkust-nlp/simpleRL-reason
- https://huggingface.co/collections/hkust-nlp/simplerl-zoo-67e0fd24c185423c1e3452d1
- https://openreview.net/forum?id=vSMCBUgrQj
- https://www.alphaxiv.org/overview/2503.18892v3
- https://www.semanticscholar.org/paper/SimpleRL-Zoo:-Investigating-and-Taming-Zero-for-in-Zeng-Huang
