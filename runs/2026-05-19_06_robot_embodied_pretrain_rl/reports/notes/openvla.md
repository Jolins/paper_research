# OpenVLA: An Open-Source Vision-Language-Action Model

## 核心结论

训练并开源 7B 级 VLA 模型和微调栈，使研究社区拥有可复用的 vision-language-action baseline。

## 方法

OpenVLA 基于开放 VLM backbone，使用 Open X-Embodiment 等机器人数据训练 action-generating policy。它成为后续 VLA fine-tuning、RLFT 和 action tokenizer 研究的公共基线。

## 预训练与 RL 创新

- 预训练信号：open VLM + robot trajectories
- RL 创新：none in base paper；后续用于 RL fine-tuning
- 动作接口：language-tokenized / VLA action
- 模型角色：policy

## 评测

- 任务：开放源码 VLA 通用机器人操作
- 数据/benchmark：Open X-Embodiment and other robot trajectory data [uncertain exact mix]
- 指标摘要：论文报告在多任务机器人操作评测中优于或接近封闭/专用模型；具体成功率见 CoRL/arXiv。
- baseline：RT-1-X, RT-2-X, Octo, task-specific BC

## 局限

动作频率和推理延迟限制高频控制；需要任务数据微调达到最佳性能。

## 来源

- https://arxiv.org/abs/2406.09246
- https://openvla.github.io/
- https://github.com/openvla/openvla
