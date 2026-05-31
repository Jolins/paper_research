---
type: paper
title: 'Learning the Pareto Space of Multi-Objective Autonomous Driving: A Modular,
  Data-Driven Approach'
authors:
- Mohammad Elayan
- Wissam Kontar
year: 2026
venue: arXiv (投稿至 IEEE Intelligent Vehicles Symposium 2026)
venue_tier: tier_4
doi: 10.48550/arXiv.2601.18913
url: https://arxiv.org/abs/2601.18913
arxiv_id: '2601.18913'
code_repo: https://github.com/wissamkontar/Learning-the-Pareto-Space-of-Multi-Objective-Autonomous-Driving
status: extracted
---

## Claim
提出模块化、数据驱动框架，从自然主义轨迹数据中构建统一目标空间（安全性、效率、交互性），通过 Pareto 优势分析识别非支配状态，并用高斯过程回归（GPR）学习连续 Pareto 前沿面，为后续奖励设计和端到端驾驶模型提供参考基准。

## Research question
如何从真实自动驾驶轨迹数据中系统地量化安全性、效率和交互性之间的多目标权衡关系，并学习其 Pareto 最优前沿？

## Method
该方法分三个模块：(1) 目标量化模块——基于广义替代安全度量（GSSM）计算安全性得分，基于车头时距和弦稳定性增益计算效率得分，基于急动度(jerk)和减速事件计算交互性得分；(2) Pareto 分析模块——将每个 AV 时间步表示为三维目标空间中的点，通过 Pareto 优势关系识别非支配状态集合；(3) 前沿学习模块——对 Pareto 最优点用 RBF 核的高斯过程回归拟合连续光滑的 Pareto 前沿面，抑制噪声和分割伪影。该框架仅需运动学和位置数据，不依赖传感器信息。

## Evidence
- 核心评估指标：(1) Pareto 最优比例：仅 0.23%（43/18680 个时间步）为 Pareto 最优（全数据集统计）；(2) 平均复合得分对比——Pareto 最优 vs 非最优：安全性 0.920 vs 0.760，效率 0.944 vs 0.798，交互性 0.756 vs 0.502（Table I）；(3) 前沿距离中位数（headroom）：交互性 0.45、安全性 0.19、效率 0.15；(4) GPR 平滑性验证：最大过冲 0.0124、均值 0.0061，3.4% 网格点超过 1.0；(5) 子指标模型性能：GSSM 神经网络 MAE = 6.4m、弦稳定性 GAM Pseudo-R² = 0.44
- metrics: Table I（Pareto 最优 vs 非最优的平均复合得分对比）；正文 Section IV（0.23% Pareto 最优比例）；Figure 7（3D Pareto 前沿面可视化）
- method_summary: Section III-A（GSSM 安全性计算）；Section III-B（效率指标）；Section III-C（交互性指标）；Section III-D（Pareto 分析）；Section III-E（GPR 前沿学习）
- dataset: Section IV-A（TGSIM 数据集描述：Foggy Bottom 城市交叉口 + I-395 高速路段）
- limitations: Section V（Discussion 中明确列出的局限性）
- code_available: 论文结尾声明 + GitHub 仓库（MIT 许可证，含 Jupyter Notebook）
- reward_components: Section III 各子节的公式推导
- key_contribution: Abstract + Section I Introduction

## Strengths
(待填写)

## Limitation
作者明确指出：(1) 观测到的 AV 数量和场景范围有限；(2) Foggy Bottom 数据仅包含左转操纵；(3) I-395 的 AV 基本在单车道运行；(4) 上下文多样性不足限制了泛化能力；(5) 当前框架为后验分析，尚未集成到闭环控制或仿真中

## Key fields
- learning_paradigm: supervised（高斯过程回归拟合 Pareto 前沿面；非 RL/IL 训练策略，而是后验行为分析框架）
- rl_paradigm: 非 RL 方法（数据驱动的后验多目标分析框架，未训练策略；但论文明确提出将 Pareto 前沿作为 RL 奖励结构的未来方向）
- il_paradigm: 非 IL 方法
- policy_type: 无策略输出（分析框架而非控制方法）
- policy_architecture: 无策略网络（分析框架）
- reward_design: multi-objective（提出统一目标空间作为潜在奖励结构：安全性+效率+交互性三目标，通过 Pareto 前沿定义最优权衡）
- action_space: 无（该框架为行为分析工具，不输出控制动作）
- observation_space: 运动学数据：车辆 x-y 坐标、速度分量(vx,vy)、加速度分量(ax,ay)、车道标识、道路几何
- simulator_or_real_world: real-world（分析来自真实道路的 TGSIM 数据集）
- closed_loop_eval: no
- model_type: 非世界模型（数据分析框架）
- generation_modality: 无生成（分析方法）
- downstream_use: evaluation（当前用于评估 AV 行为的多目标表现）；作者提出未来用作 RL training 的奖励结构

## Sources
- https://arxiv.org/abs/2601.18913
- https://arxiv.org/html/2601.18913
- https://github.com/wissamkontar/Learning-the-Pareto-Space-of-Multi-Objective-Autonomous-Driving
- https://wissamkontar.github.io/
