---
type: paper
title: 'ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy'
authors:
- ConRFT Team
year: 2025
venue: RSS 2025
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss21/p019.html
arxiv_id: '2502.05450'
status: extracted
---

## Claim
用 reinforced fine-tuning 与 consistency policy 结合，让 VLA 在任务反馈下提升成功率并保持动作一致性。

## Research question
VLA 能否像 LLM 一样通过 RL-style fine-tuning 从任务反馈中提升，而不破坏已有行为分布？

## Method
ConRFT 将 RL fine-tuning 用于 VLA，并引入 consistency policy 来缓解强化更新导致的策略不稳定。它是机器人 VLA 后训练从 BC 走向 RL feedback 的代表。

## Evidence
- RSS 摘要报告 ConRFT 在 LIBERO benchmark 达到 96.3% 成功率，在 SimplerEnv 比 OpenVLA-OFT 提升约 144%，真实机器人效率提升约 1.9x。
- venue: https://www.roboticsproceedings.org/rss21/p019.html
- method_summary: https://www.roboticsproceedings.org/rss21/p019.html
- metrics: https://www.roboticsproceedings.org/rss21/p019.html
- code_repo: https://www.roboticsproceedings.org/rss21/p019.html

## Strengths
(待填写)

## Limitation
RL fine-tuning 的奖励/成功信号和探索成本仍限制真实机器人规模化。

## Key fields
- learning_paradigm: reinforcement learning fine-tuning / consistency policy
- action_space: VLA continuous actions
- observation_space: RGB, language
- embodiment_type: robot arm
- task_type: manipulation
- base_model: VLA / OpenVLA-style model
- model_role: policy

## Sources
- https://www.roboticsproceedings.org/rss21/p019.html
