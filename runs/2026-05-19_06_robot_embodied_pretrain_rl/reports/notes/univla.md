# UniVLA: Learning to Act Anywhere with Task-centric Latent Actions

## 核心结论

提出 task-centric latent actions，把不同机器人动作映射到共享任务动作空间，提升 VLA 跨 embodiment 泛化。

## 方法

UniVLA 将低层机器人动作抽象为任务中心 latent actions，使模型学习更接近任务语义的行动接口。它面向跨 embodiment 和跨场景行动能力，而非单一硬件控制器。

## 预训练与 RL 创新

- 预训练信号：robot trajectories + latent action abstraction
- RL 创新：none；核心是 latent action VLA
- 动作接口：latent action
- 模型角色：policy

## 评测

- 任务：跨机器人、跨场景任务中心 latent action VLA
- 数据/benchmark：Open X-Embodiment / LIBERO / CALVIN / real-world tasks [uncertain exact mix]
- 指标摘要：RSS 摘要报告 UniVLA 在多仿真和真实世界 benchmark 上用少于 1/20 的训练计算达到 SOTA，并在真实任务上相对 OpenVLA 提升约 20%。
- baseline：OpenVLA, $π_0$, Octo, Diffusion Policy-style baselines [uncertain exact set]

## 局限

latent action 的可解释性和跨机器人动作映射质量仍是关键风险。

## 来源

- https://www.roboticsproceedings.org/rss21/p014.html
- https://arxiv.org/abs/2505.06111
