---
type: paper
title: 'RM-R1: Reward Modeling as Reasoning'
authors:
- Xiusi Chen
- Gaotang Li
- Ziqi Wang
- Bowen Jin
- Cheng Qian
- Yu Wang
- Hongru Wang
- Yu Zhang
- Denghui Zhang
- Tong Zhang
- Hanghang Tong
- Heng Ji
year: 2025
venue: arXiv 2025 (ICLR 2026 接收)
venue_tier: tier_1
url: https://arxiv.org/abs/2505.02387
arxiv_id: '2505.02387'
code_repo: https://github.com/RM-R1-UIUC/RM-R1
status: extracted
---

## Claim
提出 Reasoning Reward Model (ReasRM) 新范式：将 reward modeling 本身建模为 reasoning 任务——给定 query 和两个回答，RM 先生成 Chain-of-Rubrics (自发现评价维度或自己解题) 再打分。用 distillation + GRPO (RLVR) 两阶段训练这个 RM，最终在 RewardBench/RM-Bench/RMB 三项均值上相对 prior SOTA (含 GPT-4o / INF-ORM-Llama3.1-70B) 提升最高 4.9 个百分点，相对 baseline instruct 最高 13.8 个百分点。

## Research question
能否通过把 reward modeling 本身变成一个需要显式 reasoning 的任务 (先生成 rubric/solution 再打分)，让 RM 获得更强的可解释性与判别准确性？对比 DeepSeek-R1 '不要 RM、用 rule-based' 路线，反向让 RM 更会 reasoning 是否可行？

## Method
RM-R1 把 reward modeling 重新定义为 reasoning 任务 (ReasRM)：给定 query 和两个候选回答，RM 先判断任务类型 (Chat / Reasoning)，然后走 Chain-of-Rubrics 流程——对 Chat 任务在 <rubric> 标签内自生成带权重的评价维度再比对，对 Reasoning 任务在 <solution> 标签内自己解题再用该解评价两个回答，最后在 <answer>[[A/B]]</answer> 内输出偏好。训练分两阶段：(1) 从 Claude-3.7-Sonnet 和 OpenAI-o3 蒸馏约 9K 条高质量 reasoning trace 做 SFT 冷启动 (单 epoch)；(2) 在全量 64K 偏好数据上用 GRPO 做 RLVR，reward 为规则可验证的二元信号 (预测偏好对则 +1、错则 -1)。论文强调 RL alone (cold start) 会不稳定过拟合，必须 distillation warmstart 先行。

## Evidence
- title: arXiv abs page 2505.02387
- authors: arXiv abs page 2505.02387 author list
- venue: arXiv abs 显示 'Accepted to ICLR 2026'
- key_contribution: 论文 abstract：'outperforming much larger open-weight models (e.g., INF-ORM-Llama3.1-70B) and proprietary ones (e.g., GPT-4o) by up to 4.9%' + 'up to 13.8%' over baselines
- method_summary: 论文 html v4 Section 2-3 训练 pipeline 描述
- base_model: 论文释出 6 个变体：Qwen2.5-Instruct {7,14,32}B + DeepSeek-R1-Distill-Qwen {7,14,32}B
- headline_metric: 论文 html 表格：RM-R1-Qwen-32B RewardBench 91.4 / RMB 73.0；RM-R1-DSR-Distill-32B RM-Bench 83.9 (math 91.8, code 74.1)；三项均值 81.5 vs GPT-4o 77.7
- advantage_computation: 论文 Section 'GRPO Hyperparameters'：group of 7 rollouts，mean-std normalization
- kl_handling: 论文：KL coefficient 1e-3
- clip_strategy: 论文：clip ratio 0.2
- reward_source: 论文：'correctness-based reward: +1 if predicted preference matches ground truth, -1 otherwise'
- effective_tricks: 论文 ablation：distillation +3%，+rubric +0.7%，+task categorization +0.7%，total +5.6 pp over baseline
- vs_grpo_delta: 论文 abstract 宣称 'up to 4.9%' over prior SOTA，'up to 13.8%' over baselines
- reproducibility: GitHub README 确认代码与训练脚本开源；HuggingFace collection 6 个权重
- code_repo: https://github.com/RM-R1-UIUC/RM-R1

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT (distillation) + RLVR (用 GRPO 训练 RM 本身)
- base_model: Qwen2.5-Instruct 7B/14B/32B 与 DeepSeek-R1-Distill-Qwen 7B/14B/32B 共 6 个变体

## Sources
- https://arxiv.org/abs/2505.02387
- https://arxiv.org/html/2505.02387v4
- https://github.com/RM-R1-UIUC/RM-R1
- https://www.emergentmind.com/papers/2505.02387
- https://huggingface.co/collections/gaotang/rm-r1-681128cdab932701cad844c8
