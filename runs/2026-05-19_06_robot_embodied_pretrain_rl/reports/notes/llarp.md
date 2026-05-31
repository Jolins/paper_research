# LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks

## 核心结论

通过 RL 将 LLM 适配为可泛化具身策略，强调 LLM 可直接承担 policy 而不只是高层 planner。

## 方法

LLaRP 将 LLM 置于具身任务决策循环中，用强化学习微调其策略输出，使模型在语言描述任务上学习可执行行为。它连接 LLM planning 与 RL policy learning。

## 预训练与 RL 创新

- 预训练信号：LLM language pretraining
- RL 创新：RL fine-tuning transforms LLM into embodied policy
- 动作接口：language-tokenized high-level action
- 模型角色：policy

## 评测

- 任务：语言条件具身任务和泛化策略学习
- 数据/benchmark：embodied task environments [uncertain]
- 指标摘要：论文报告 LLM policy 经 RL 后在多种 embodied tasks 上泛化优于非 RL 或非 LLM baseline；具体指标见 ICLR/arXiv。
- baseline：prompted LLM planner, RL baselines, imitation baselines

## 局限

低层控制通常依赖离散/抽象动作空间；与真实机器人连续控制仍有差距。

## 来源

- https://arxiv.org/abs/2310.17722
