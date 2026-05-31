# FAST: Efficient Action Tokenization for Vision-Language-Action Models

## 核心结论

提出面向 VLA 的高效动作 tokenization，降低连续动作表示的序列长度和训练/推理成本。

## 方法

FAST 针对 VLA 中 action token 过长、离散化粗糙或控制低效的问题，设计更紧凑的动作 tokenizer。它是模型结构组件论文，但直接影响 VLA 的可扩展训练和部署。

## 预训练与 RL 创新

- 预训练信号：robot action trajectories
- RL 创新：none；核心是 action tokenizer
- 动作接口：language-tokenized action / efficient action tokens
- 模型角色：policy

## 评测

- 任务：VLA 连续动作序列的高效 tokenization
- 数据/benchmark：VLA robot trajectory datasets [uncertain]
- 指标摘要：论文报告 FAST 在保持任务成功率的同时提升动作 tokenization/推理效率；具体效率和成功率见 RSS 论文。
- baseline：standard action discretization, continuous regression heads, prior VLA tokenizers

## 局限

主要解决动作接口，不单独提供完整通用策略训练范式。

## 来源

- https://www.roboticsproceedings.org/rss21/p012.html
