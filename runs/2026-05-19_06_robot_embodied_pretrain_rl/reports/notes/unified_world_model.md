# Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets

## 核心结论

耦合 video diffusion 与 action diffusion，在同一个 transformer 中统一表示 policy、forward dynamics、inverse dynamics 和 video generator。

## 方法

UWM 使用共享 transformer 结合视觉扩散和动作扩散，使模型既能生成视频也能生成动作。统一建模让 action-free video pretraining 可以帮助机器人策略学习，是 video pretraining 和 control 的交叉路线。

## 预训练与 RL 创新

- 预训练信号：video prediction + action diffusion + dynamics
- RL 创新：none；核心是 world model pretraining
- 动作接口：diffusion action
- 模型角色：world_model / policy

## 评测

- 任务：大规模机器人数据上的世界模型预训练和策略/动力学统一建模
- 数据/benchmark：large robotic datasets + action-free videos [uncertain exact mix]
- 指标摘要：RSS 摘要报告 UWM 在 policy、inverse dynamics、forward dynamics 和 video generation 等多种 downstream 设置中有效；具体数值见 RSS 论文。
- baseline：separate policy models, inverse dynamics models, video diffusion baselines

## 局限

多目标训练复杂；大模型预训练成本较高。

## 来源

- https://www.roboticsproceedings.org/rss21/p015.html
- https://weirdlabuw.github.io/uwm/
