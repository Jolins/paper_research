---
type: paper
title: 'Diffusion Policy: Visuomotor Policy Learning via Action Diffusion'
authors:
- Cheng Chi
- Zhenjia Xu
- Siyuan Feng
- Eric Cousineau
- Yilun Du
- Benjamin Burchfiel
- Russ Tedrake
- Shuran Song
year: 2023
venue: RSS 2023
venue_tier: tier_1
url: https://www.roboticsproceedings.org/rss19/p026.html
arxiv_id: '2303.04137'
code_repo: https://github.com/real-stanford/diffusion_policy
status: extracted
---

## Claim
用条件扩散模型表示动作序列，解决机器人示教数据中多峰动作分布和动作序列一致性问题。

## Research question
扩散模型能否比 Gaussian policy、IBC 或传统 BC 更稳定地生成连续多步机器人动作？

## Method
Diffusion Policy 将 visuomotor policy 表示为条件 denoising diffusion process，对未来一段动作序列进行迭代去噪。相比单步回归，它能建模多峰分布并保持时序动作一致性，后续大量 VLA/robot policy 把 diffusion 或 flow 作为 action head。

## Evidence
- 论文报告在 12 个机器人 benchmark/real-world tasks 上平均成功率优于 LSTM-GMM、IBC、BET 等 baseline；具体成功率见 RSS 论文表格。
- venue: https://www.roboticsproceedings.org/rss19/p026.html
- method_summary: https://www.roboticsproceedings.org/rss19/p026.html
- metrics: https://www.roboticsproceedings.org/rss19/p026.html
- code_repo: https://github.com/real-stanford/diffusion_policy

## Strengths
(待填写)

## Limitation
推理需要多步 denoising，实时控制开销高于直接回归；本身不解决语言泛化。

## Key fields
- learning_paradigm: imitation learning / behavior cloning with diffusion
- action_space: continuous end-effector / joint action sequence
- observation_space: RGB/RGB-D, proprioception
- embodiment_type: robot arm
- task_type: manipulation
- base_model: conditional diffusion model
- model_role: policy

## Sources
- https://www.roboticsproceedings.org/rss19/p026.html
- https://diffusion-policy.cs.columbia.edu/
- https://github.com/real-stanford/diffusion_policy
