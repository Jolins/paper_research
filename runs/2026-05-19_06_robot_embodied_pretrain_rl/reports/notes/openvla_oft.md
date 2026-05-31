# Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success

## 核心结论

系统研究 VLA fine-tuning 策略，强调不仅要优化成功率，还要优化机器人执行速度和控制效率。

## 方法

该工作围绕 OpenVLA 等模型设计微调策略和评测，比较不同 fine-tuning choices 对成功率、速度和部署成本的影响。它把 VLA 从 foundation model 训练推进到实际任务适配问题。

## 预训练与 RL 创新

- 预训练信号：OpenVLA pretrained robot trajectories
- RL 创新：fine-tuning for speed-success tradeoff; primarily supervised/policy fine-tuning
- 动作接口：VLA action / continuous action chunk
- 模型角色：policy

## 评测

- 任务：VLA 模型微调、执行速度和成功率优化
- 数据/benchmark：LIBERO / real robot fine-tuning tasks [uncertain exact mix]
- 指标摘要：RSS 摘要和论文报告 fine-tuning 可改善速度-成功率权衡；具体数值见 RSS 论文和代码仓库。
- baseline：OpenVLA zero-shot, standard fine-tuning, specialist policies

## 局限

仍主要依赖任务级示教/微调数据；不是完全在线 RL。

## 来源

- https://www.roboticsproceedings.org/rss21/p017.html
- https://github.com/moojink/openvla-oft
