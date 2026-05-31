# Octo: An Open-Source Generalist Robot Policy

## 核心结论

发布开放 generalist robot policy 和训练管线，为后续开放 VLA 和通用策略研究提供强基线。

## 方法

Octo 使用 transformer policy 从多来源机器人数据中学习，并支持多种任务条件输入。相比封闭 RT 系列，它的开源模型和训练代码让研究者可以复现实验、微调和作为后续 VLA baseline。

## 预训练与 RL 创新

- 预训练信号：robot trajectories
- RL 创新：none；后续可作为 RL fine-tuning backbone
- 动作接口：continuous action chunk
- 模型角色：policy

## 评测

- 任务：开放式多任务机器人操作和语言/目标条件策略
- 数据/benchmark：Open X-Embodiment / BridgeData 等开放机器人数据
- 指标摘要：论文报告在多种仿真和真实机器人任务上优于或接近 prior open policies；具体成功率见 RSS 论文。
- baseline：RT-1-style policies, BC baselines, data-specific specialist policies

## 局限

主要依赖示教数据；对高难长时序任务仍需后训练或 RL。

## 来源

- https://www.roboticsproceedings.org/rss20/p037.html
- https://octo-models.github.io/
- https://github.com/octo-models/octo
