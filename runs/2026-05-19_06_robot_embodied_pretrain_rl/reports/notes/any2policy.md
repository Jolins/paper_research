# Any2Policy: Learning Visuomotor Policies with Any-Modality Prompts

## 核心结论

把语言、图像、轨迹等不同 prompt 形式统一为 policy conditioning，使机器人策略能用任意模态指定任务。

## 方法

Any2Policy 将不同模态 prompt 对齐到共享表示，再条件化 visuomotor policy 输出动作。它关注任务接口而不是机器人硬件，使同一策略可由多种提示驱动。

## 预训练与 RL 创新

- 预训练信号：multi-modal prompts + robot trajectories
- RL 创新：none；核心是多模态条件策略预训练
- 动作接口：continuous action
- 模型角色：policy

## 评测

- 任务：多模态 prompt 条件下的机器人视觉运动策略
- 数据/benchmark：multi-modal robot manipulation datasets [uncertain]
- 指标摘要：论文报告在多种 prompt modality 和操作任务中优于单模态或任务特化 baseline；具体结果见 NeurIPS/OpenReview。
- baseline：language-only policy, goal-image policy, behavior cloning baselines

## 局限

依赖 prompt 表示质量；真实开放环境泛化仍需更多验证。

## 来源

- https://openreview.net/forum?id=8lcW9ltJx9
