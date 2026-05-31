# 自动驾驶 RL Reward 研究空白与机会

> Run: 2026-04-16_04_ad_rl_reward | 37 篇 | 2024.06-2026.04

## Gap 1: Reward 标准化与可复现性

**现状**: 37 篇论文中 reward 设计各异，无统一基准。CaRL 证明简单 reward 可优于复杂 reward，但多数论文仍使用自定义多分量加权。
**机会**: 建立标准化 reward benchmark suite，类似 Safety-Gymnasium 但专注于 reward 设计对比。

## Gap 2: Real-world Reward Transfer

**现状**: 仅 CIMRL (Nuro) 实现了 sim-to-real 的 reward 迁移。绝大多数工作停留在 CARLA/Highway-env 仿真。
**机会**: reward 的 sim-to-real gap 研究严重不足，特别是 learned reward / VLM reward 在真实世界的鲁棒性。

## Gap 3: 上下文感知 Reward

**现状**: Reward Review 指出无论文做"上下文感知的奖励修改"——所有 reward 对场景类型（高速/城市/交叉口）使用相同权重。
**机会**: 场景条件化 reward (scenario-conditioned reward)，根据当前驾驶上下文动态调整 reward 分量权重。

## Gap 4: VLM Reward 的部署成本

**现状**: VLM-RL / VL-SAFE 依赖运行时 VLM 推理。DriveVLM-RL 提出训练时用 VLM、部署时移除，但信息损失未充分量化。
**机会**: 轻量化 VLM reward distillation，保留语义 reward 信号的同时消除推理延迟。

## Gap 5: 多 Agent Reward 交互

**现状**: Game-Theoretic 和 GPUDrive 涉及多 agent，但多 agent reward 设计（合作/竞争/混合）几乎空白。
**机会**: 多 agent reward 设计，特别是 AV 与人类驾驶员的混合交通 reward 协调。

## Gap 6: Reward Hacking 检测与缓解

**现状**: 37 篇中几乎无论文系统研究 AD 场景下的 reward hacking。CaRL 的简单 reward 思路间接缓解了 hacking，但未显式讨论。
**机会**: AD 专用的 reward hacking 检测方法 + 鲁棒 reward 设计指南。

## Gap 7: 长尾场景 Reward

**现状**: 多数论文在常见场景（直行、换道、简单交叉口）评测。长尾 safety-critical 场景的 reward 设计缺乏研究。
**机会**: 结合 CornerCase-Repository (Think2Drive) 和 adversarial 场景生成的 reward 鲁棒性研究。

## Gap 8: Reward 的可解释性

**现状**: LLM/VLM 生成的 reward 缺乏可解释性。Reward Models Survey 提出可解释性为未来方向但无具体方案。
**机会**: 可解释 reward 框架——能够追溯 reward 信号到具体的驾驶行为维度和交通规则。

## 最具潜力的 3 个研究方向

1. **VLM Reward Distillation**: 训练时用 VLM 丰富语义信号，部署时用轻量代理模型，系统量化信息保留率
2. **场景条件化 Reward**: 根据驾驶场景类型 (高速/城市/交叉口) 和交通密度动态调整 reward 函数
3. **Reward + World Model 联合优化**: 将 reward prediction 作为世界模型的核心组件而非附属（DreamerAD 已开始这一方向）
