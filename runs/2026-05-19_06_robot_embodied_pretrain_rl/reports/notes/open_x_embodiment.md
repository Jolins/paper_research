# Open X-Embodiment: Robotic Learning Datasets and RT-X Models

## 核心结论

汇聚多机构跨 embodiment 数据集并训练 RT-X 模型，验证跨机器人数据合训可提升策略泛化。

## 方法

Open X-Embodiment 标准化多来源机器人数据，并训练 RT-1-X/RT-2-X 等模型。核心价值是证明数据多样性和跨 embodiment 合训能让策略在多个机器人与任务上具备更好迁移能力。

## 预训练与 RL 创新

- 预训练信号：robot trajectories across embodiments
- RL 创新：none；核心是大规模多任务策略预训练
- 动作接口：heterogeneous normalized action / action token
- 模型角色：policy

## 评测

- 任务：跨机器人、跨任务真实机器人操作策略学习
- 数据/benchmark：Open X-Embodiment dataset：多实验室、多机器人、多任务真实轨迹
- 指标摘要：论文报告 RT-X 系列在多机器人评测中相对单数据集模型取得更好平均成功率；具体结果见 ICRA/arXiv 表格。
- baseline：RT-1, RT-2, single-dataset specialist policies

## 局限

数据标准化成本高；跨 embodiment 动作空间仍需工程映射。

## 来源

- https://arxiv.org/abs/2310.08864
- https://robotics-transformer-x.github.io/
- https://github.com/google-deepmind/open_x_embodiment
