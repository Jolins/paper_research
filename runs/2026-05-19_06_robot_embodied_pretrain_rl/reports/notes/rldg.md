# RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning

## 核心结论

先用任务级 RL 生成高质量数据，再蒸馏到 generalist policy，缓解通用策略在精细任务中缺少高质量示教的问题。

## 方法

RLDG 针对特定任务训练 RL expert 或数据生成策略，再将生成数据并入通用策略训练。它将 RL 的探索和优化能力作为数据引擎，而最终部署使用 generalist distilled policy。

## 预训练与 RL 创新

- 预训练信号：robot trajectories + RL-generated data
- RL 创新：reinforcement learning from generated data / policy distillation
- 动作接口：continuous action
- 模型角色：policy

## 评测

- 任务：用 RL 生成数据并蒸馏到通用机器人策略
- 数据/benchmark：Meta-World and real/sim manipulation tasks [uncertain exact mix]
- 指标摘要：RSS 摘要报告 RLDG 在精密操作上显著提升 generalist policy，相比仅 imitation 数据训练更稳健；具体成功率见 RSS 论文。
- baseline：behavior cloning generalist policy, task-specific RL, data mixing baselines

## 局限

生成高质量 RL 数据仍依赖可用奖励和仿真/环境；扩展到开放真实任务需要成本控制。

## 来源

- https://www.roboticsproceedings.org/rss21/p028.html
- https://generalist-distillation.github.io/
