# Diffusion Policy: Visuomotor Policy Learning via Action Diffusion

## 核心结论

用条件扩散模型表示动作序列，解决机器人示教数据中多峰动作分布和动作序列一致性问题。

## 方法

Diffusion Policy 将 visuomotor policy 表示为条件 denoising diffusion process，对未来一段动作序列进行迭代去噪。相比单步回归，它能建模多峰分布并保持时序动作一致性，后续大量 VLA/robot policy 把 diffusion 或 flow 作为 action head。

## 预训练与 RL 创新

- 预训练信号：robot trajectories
- RL 创新：none；核心是动作扩散式 IL
- 动作接口：diffusion action
- 模型角色：policy

## 评测

- 任务：视觉运动控制、机器人操作和高维连续动作序列生成
- 数据/benchmark：Robomimic、Push-T、真实机器人操作任务等
- 指标摘要：论文报告在 12 个机器人 benchmark/real-world tasks 上平均成功率优于 LSTM-GMM、IBC、BET 等 baseline；具体成功率见 RSS 论文表格。
- baseline：LSTM-GMM, IBC, BET, behavioral cloning

## 局限

推理需要多步 denoising，实时控制开销高于直接回归；本身不解决语言泛化。

## 来源

- https://www.roboticsproceedings.org/rss19/p026.html
- https://diffusion-policy.cs.columbia.edu/
- https://github.com/real-stanford/diffusion_policy
