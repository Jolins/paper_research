# ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy

## 核心结论

用 reinforced fine-tuning 与 consistency policy 结合，让 VLA 在任务反馈下提升成功率并保持动作一致性。

## 方法

ConRFT 将 RL fine-tuning 用于 VLA，并引入 consistency policy 来缓解强化更新导致的策略不稳定。它是机器人 VLA 后训练从 BC 走向 RL feedback 的代表。

## 预训练与 RL 创新

- 预训练信号：pretrained VLA + task feedback
- RL 创新：reinforced fine-tuning with consistency policy
- 动作接口：VLA action
- 模型角色：policy

## 评测

- 任务：VLA 模型的强化微调和一致性策略学习
- 数据/benchmark：LIBERO and real robot tasks [uncertain]
- 指标摘要：RSS 摘要报告 ConRFT 在 LIBERO benchmark 达到 96.3% 成功率，在 SimplerEnv 比 OpenVLA-OFT 提升约 144%，真实机器人效率提升约 1.9x。
- baseline：OpenVLA, OpenVLA-OFT, Diffusion Policy [uncertain exact set]

## 局限

RL fine-tuning 的奖励/成功信号和探索成本仍限制真实机器人规模化。

## 来源

- https://www.roboticsproceedings.org/rss21/p019.html
