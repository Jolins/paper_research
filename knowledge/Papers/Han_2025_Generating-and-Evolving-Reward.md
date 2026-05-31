---
type: paper
title: Generating and Evolving Reward Functions for Highway Driving with Large Language
  Models
authors:
- Xu Han
- Qiannan Yang
- Xianda Chen
- Xiaowen Chu
- Meixin Zhu
year: 2025
venue: IEEE IV 2025
venue_tier: tier_3
doi: 10.48550/arXiv.2406.10540
url: https://arxiv.org/abs/2406.10540
arxiv_id: '2406.10540'
status: extracted
---

## Claim
提出 LLM 驱动的 reward 函数自动生成与迭代进化框架：LLM 根据驾驶环境代码和任务描述生成初始 reward 函数代码，然后通过 RL 训练 + LLM 反思的迭代循环不断改进。精心设计的 prompt 模板显著提升 LLM 对 Highway-env 的理解。平均成功率比专家手工 reward 高 22%。

## Research question
如何利用 LLM 的代码生成能力自动设计和迭代优化自动驾驶 RL 的 reward 函数，减少人工试错成本？

## Method
框架分三阶段迭代运行：(1) 环境理解——向 LLM 提供任务描述和仿真环境源代码（不含 reward 函数），LLM 通过代码理解环境变量和动力学；(2) RL 训练——将 LLM 生成的 reward 函数代码嵌入 Highway-env 仿真器，每轮迭代生成 C 个独立 reward 候选进行并行 DQN 训练（20000 步/轮），评估选出最优；(3) 反思与改进——将训练性能指标（碰撞率等）以自然语言反馈给 LLM，LLM 据此修改 reward 代码（从全面重设计到局部微调）。初始实验用 GPT-4，后发现 Claude 3 Haiku 更有效且更经济，成为主要 LLM。经过约 5 轮迭代后，LLM 生成的 reward 超越人类专家设计并快速收敛至全局最优。

## Evidence
- 成功率 (Success Rate) 和成功步数 (Success Steps)。成功定义: 40 个决策帧内无碰撞。LLM 生成 reward 在三种场景平均成功率比人类专家设计高 22% (Figure 5)。LLM reward 在不同场景间的成功步数分布显示更好的泛化能力 (Figure 6)。Figure 4 显示经过 5 轮迭代后 LLM reward 超越人类 reward 并快速收敛。
- key_contribution: arXiv abs + HTML 全文 Abstract
- method_summary: arXiv HTML Section III + Algorithm 1: 三阶段框架（环境理解、RL 训练、反思改进）
- llm_selection: arXiv HTML Section IV-A: 初始用 GPT-4，后转 Claude 3 Haiku（更有效且更经济）
- training_details: arXiv HTML Section IV-B + Figure 4: DQN, 20000 步/轮, 约 5 轮迭代后超越人类 reward
- main_results: arXiv HTML Section IV-C + Figure 5: 平均成功率比人类高 22%
- generalization: arXiv HTML Figure 6: 成功步数分布显示更好泛化能力
- traffic_configs: arXiv HTML Section IV-C: lane-3-density-1, lane-3-density-1.5, lane-4-density-2, 每种 100 场景
- success_definition: arXiv HTML: 40 决策帧内无碰撞
- prompt_templates: arXiv HTML Appendix A (Initial Prompt) + Appendix B (Reflection Prompt)
- limitations: arXiv HTML Section V: 建议用 CoT/RAG 改进 prompt, 测试更复杂场景

## Strengths
(待填写)

## Limitation
1. 仅在 Highway-env 高速公路场景测试，未验证交叉路口、环岛等复杂场景；2. 未使用 Chain of Thought、RAG 等高级 prompt 技术；3. 论文未报告精确的分场景成功率数值（仅以图表展示）；4. DQN 超参数沿用 Highway-env 默认设置，未针对 LLM reward 专门调优。

## Key fields
- learning_paradigm: RL（在线强化学习）
- rl_paradigm: online RL
- policy_type: DQN（Deep Q-Network）
- policy_architecture: DQN 网络（具体架构未详述，沿用 Highway-env 默认）[uncertain]
- reward_design: LLM-generated（LLM 编码生成可执行 Python reward 函数）
- action_space: 离散（Highway-env 默认离散动作空间）[uncertain]
- observation_space: Highway-env 默认观测空间（运动学特征矩阵）[uncertain]
- simulator_or_real_world: Highway-env
- closed_loop_eval: yes

## Sources
- https://arxiv.org/abs/2406.10540
- https://arxiv.org/html/2406.10540v1
- https://ieeexplore.ieee.org/document/10919977/
