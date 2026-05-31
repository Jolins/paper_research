# Language to Rewards for Robotic Skill Synthesis

## 核心结论

将自然语言任务说明转换为 reward functions，再通过 RL 合成机器人技能，是 LLM reward design 的早期代表。

## 方法

方法用 LLM 根据语言指令生成 reward code，并在仿真或机器人环境中用 RL 训练策略。它把 LLM 的语义理解用于 reward specification，而不是直接输出动作。

## 预训练与 RL 创新

- 预训练信号：LLM code/language pretraining + simulator rollouts
- RL 创新：language-to-reward translation for downstream RL
- 动作接口：continuous control optimized by RL
- 模型角色：reward_model / planner

## 评测

- 任务：从自然语言合成机器人技能和奖励函数
- 数据/benchmark：robot manipulation simulation and real-world task setups [uncertain]
- 指标摘要：论文报告 LLM-generated rewards 可在多个机器人技能上训练出有效策略；具体成功率见 CoRL/arXiv。
- baseline：hand-designed rewards, sparse rewards, direct prompting

## 局限

reward code 的安全性和可迁移性依赖环境 API；复杂接触任务仍需人工检查。

## 来源

- https://arxiv.org/abs/2306.08647
- https://language-to-reward.github.io/
