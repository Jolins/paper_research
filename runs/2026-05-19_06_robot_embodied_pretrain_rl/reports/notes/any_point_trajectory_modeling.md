# Any-Point Trajectory Modeling for Policy Learning

## 核心结论

提出任意点到任意点的 trajectory modeling，使策略学习能从轨迹中挖掘更密集、更灵活的监督信号。

## 方法

ATM 从演示轨迹中构造任意时间点之间的条件化预测问题，让模型学习可组合的时序动态和目标到达能力。该方式增强了 demonstration 数据的可用监督信号。

## 预训练与 RL 创新

- 预训练信号：robot trajectories
- RL 创新：none；核心是 trajectory pretraining / IL
- 动作接口：continuous action / trajectory segment
- 模型角色：policy

## 评测

- 任务：从演示轨迹学习可重用的机器人策略表征
- 数据/benchmark：robot manipulation demonstrations and simulation benchmarks [uncertain]
- 指标摘要：论文报告在多个 policy learning benchmarks 上相对标准 BC/trajectory baselines 提升；具体数值见 RSS 论文。
- baseline：behavior cloning, goal-conditioned BC, trajectory transformer baselines

## 局限

仍依赖示教轨迹质量；真实长时序泛化需要进一步验证。

## 来源

- https://www.roboticsproceedings.org/rss20/p023.html
- https://xingyu-lin.github.io/atm/
