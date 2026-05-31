# pi0: A Vision-Language-Action Flow Model for General Robot Control

## 核心结论

用 flow matching/action chunking 构建 VLA policy，提升通用机器人控制中连续动作生成的表达力。

## 方法

pi0 将 VLA 表示与 flow model 动作生成结合，对未来动作 chunk 建模。相比逐 token 语言化动作，它更强调连续控制的平滑性和高频 action sequence 表达。

## 预训练与 RL 创新

- 预训练信号：multi-robot trajectories + vision-language data
- RL 创新：none in base model；action modeling innovation dominates
- 动作接口：flow action
- 模型角色：policy

## 评测

- 任务：通用机器人控制、多任务操作和高频连续动作生成
- 数据/benchmark：Physical Intelligence multi-robot data [uncertain exact public details]
- 指标摘要：RSS 页面和论文报告 pi0 在多种真实机器人任务上展示高成功率和跨任务泛化；具体任务结果见 RSS 论文。
- baseline：OpenVLA/Octo-style policies, specialist policies [uncertain]

## 局限

训练数据和部分实现细节未完全开放；大规模真实机器人数据门槛高。

## 来源

- https://www.roboticsproceedings.org/rss21/p010.html
- https://www.physicalintelligence.company/blog/pi0
