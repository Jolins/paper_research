---
type: paper
title: Language to Rewards for Robotic Skill Synthesis
authors:
- Wenlong Huang
- Fei Xia
- Ted Xiao
- Harris Chan
- Jacky Liang
- Pete Florence
- Andy Zeng
year: 2023
venue: CoRL 2023
venue_tier: tier_1
url: https://arxiv.org/abs/2306.08647
arxiv_id: '2306.08647'
status: extracted
---

## Claim
将自然语言任务说明转换为 reward functions，再通过 RL 合成机器人技能，是 LLM reward design 的早期代表。

## Research question
语言模型能否把人类任务描述转为足够可优化的机器人 reward，从而减少人工 reward engineering？

## Method
方法用 LLM 根据语言指令生成 reward code，并在仿真或机器人环境中用 RL 训练策略。它把 LLM 的语义理解用于 reward specification，而不是直接输出动作。

## Evidence
- 论文报告 LLM-generated rewards 可在多个机器人技能上训练出有效策略；具体成功率见 CoRL/arXiv。
- venue: https://arxiv.org/abs/2306.08647
- method_summary: https://arxiv.org/abs/2306.08647
- metrics: https://arxiv.org/abs/2306.08647
- code_repo: https://language-to-reward.github.io/

## Strengths
(待填写)

## Limitation
reward code 的安全性和可迁移性依赖环境 API；复杂接触任务仍需人工检查。

## Key fields
- learning_paradigm: LLM reward synthesis + reinforcement learning
- action_space: continuous control via RL policy
- observation_space: simulator state, robot state, language
- embodiment_type: robot arm
- task_type: manipulation
- base_model: LLM / code model
- model_role: reward_model / planner

## Sources
- https://arxiv.org/abs/2306.08647
- https://language-to-reward.github.io/
