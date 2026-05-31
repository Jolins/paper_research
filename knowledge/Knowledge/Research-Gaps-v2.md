---
type: knowledge
direction: LLM RL / GRPO variants
last_updated: 2026-04-16
runs:
  - 2026-04-15_03_grpo_variants (v2 refined 41 papers)
version: v2
---

# Research Gaps — LLM RL / GRPO 变体研究空白 (v2)

> ℹ️ **v2 说明**：基于 41 篇论文的研究空白更新。v1 见 [`Research-Gaps.md`](Research-Gaps.md)。

## 1. v1 中被部分填补的空白（更新）

| v1 空白 | v2 覆盖情况 | 剩余 gap |
|---------|-----------|---------|
| Long context (128k+) RL scaling | ✅ DeepSeek-V3.2 (128K), Seed1.5-Thinking, Kimi k1.5 | 仍缺 256K+ 训练、内存 tradeoff |
| MoE 模型 RL | ✅ GSPO / SAPO / R3 / Stabilizing RL 4 篇 | dense vs MoE 的算法选择尚未系统对比 |
| GRPO 家族历史前置缺失 | ✅ RLOO / Math-Shepherd / PAV / Implicit PRM / OmegaPRM 5 篇补齐 | 跨论文统一理论仍然零散 |
| DPO ↔ PPO 混合 | ✅ RTO / It Takes Two / Implicit PRM | implicit reward 的 adversarial robustness 未测 |
| Adaptive sampling | ✅ Reinforce-Ada / BroRL | 二者 pareto 未画清 |
| Agentic RL | ✅ Tongyi DR / DeepSeek-V3.2 / ROLL Flash | 实时 tool use / web interaction 的稳定性 |
| Critic 反转路线 | ✅ AsyPPO / GRPO-λ / MA-RLHF | 尚无 32B+ scale 验证 |
| GRPO 理论基础 | 🟡 It Takes Two / OPO / Stabilizing RL 初步 | 收敛性证明、universal bound 仍缺 |

## 2. v1 矛盾问题（仍未解决）

| 矛盾 | v1 描述 | v2 现状 |
|------|--------|--------|
| **Clip-Higher 在 base 模型有效性** | DAPO (有效) vs LitePPO (无效) | 仍未解决；SAPO 用 soft gate 绕过此辩论 |
| **Critic vs critic-free for long CoT** | VAPO vs Dr. GRPO | 进一步复杂化：AsyPPO / GRPO-λ / RTO / MA-RLHF 加入 pro-critic 阵营 |
| **Token vs sequence importance ratio** | GSPO (MoE) vs token-level 主流 | 进一步 splinter：SSPO / MA-RLHF / SAPO / ASPO 构成 5 条光谱 |
| **KL β=0 的 scaling 假设** | Qwen2.5-32B 有效，70B+ 未知 | **DeepSeek-V3.2 反转**: 提出 unbiased K3 estimate，KL 被重新严格推导 |

## 3. v1 空白中的新进展

### 3.1 Trick 之间的交互 (v1 问题)
**v2 进展**: 
- LitePPO 做了 4 维度 one-at-a-time ablation
- **仍未实现 joint ablation**：例如 2-GRPO × Clip-Higher × Dynamic Sampling × subsentence ratio 的组合效应未知
- 建议：2^k 全因子或 Plackett-Burman 筛选

### 3.2 Pass@1 vs Pass@K 的 reward 偏好
**v2 进展**: 
- It Takes Two 发现 2-GRPO 在某些 Pass@32 上反而 **超过** 16-GRPO
- **暗示**: 不同 group size 可能对应不同 Pass@K 偏好
- 仍无系统研究

### 3.3 Reward hacking 的边界
**v2 进展**:
- DeepSeekMath-V2 的 generator-verifier 互训范式 **部分回答** — verifier 在每轮被更新
- Meta-verifier (二级评估) 压制 verifier 幻觉，质量从 0.85 → 0.96
- **仍未做**: adversarial robustness 测试

### 3.4 Safety / truthfulness 的训练-时退化
**v2 进展**: 仍然**完全未覆盖** — 41 篇中没有一篇跟踪 RL 训练过程中的 safety/truthfulness 退化。是最重要的未解空白。

### 3.5 多语言 reasoning
**v2 进展**: 
- DeepSeek-V3.2 在 BrowseCompZh 等中文 benchmark 上有数值
- 但仍缺系统的多语言 RL transfer 研究

### 3.6 Compute-optimal scaling law
**v2 进展**: 
- BroRL 提出 rollouts × steps tradeoff
- DeepSeek-V3.2 post-training 算力占 pre-training 10% 的数据点
- **仍无**: 固定 compute 下 trick 级的 pareto frontier

### 3.7 Training-time safety / calibration
**v2 进展**: 
- Revisiting Entropy (2025-11) 发现 entropy collapse 与 miscalibration 强相关
- **新线索**: calibration 作为 safety proxy
- 仍缺专门 safety benchmark 跟踪

### 3.8 Real-world 任务迁移
**v2 进展**: 
- Tongyi DR 与 DeepSeek-V3.2 引入 agentic benchmarks (BrowseComp / GAIA / SWE-bench / τ²-bench / MCP-Universe)
- 但 robotic / game / physical world 仍未覆盖

## 4. **v2 新浮现的空白**

### 4.1 GRPO 家族统一理论框架
- **It Takes Two (GRPO ≡ DPO)** 、**OPO (optimal baseline)**、**Stabilizing RL (一阶近似)** 三篇理论重构
- **仍缺**: 
  - 统一收敛性证明（现有证明散落在各论文附录）
  - 不同 trick 的 universal bound (何时 Clip-Higher 有效 / 何时 entropy shaping 有效)
  - **社区级 ablation framework**（类似 HELM-RL）

### 4.2 MoE RL 的完整理解
- GSPO / R3 / Stabilizing RL 三篇聚焦 MoE，但：
  - R3 原论文 (on-policy 有效) vs Stabilizing RL (on-policy 无增益) 的矛盾未解
  - dense vs MoE 的算法切换逻辑未系统化
  - Expert routing instability 的上界未知

### 4.3 Agentic RL 的稳定性
- Tongyi DR / DeepSeek-V3.2 已进入 agentic 训练
- **空白**:
  - Tool-use 失败如何影响 reward
  - Multi-turn rollout 的 credit assignment
  - Long-horizon (100+ tool calls) RL 的训练动态

### 4.4 2-GRPO 等极简配方的 safety / robustness
- It Takes Two 证明 2-GRPO 等效 16-GRPO
- **空白**:
  - 2-GRPO 是否更易 reward hacking？
  - 更少 rollouts 的 diversity 是否影响 safety？

### 4.5 Generator-verifier 互训的普适性
- DeepSeekMath-V2 的 verifier 范式目前只在数学证明任务
- **空白**:
  - 迁移到代码、科学推理是否有效？
  - Verifier 训练数据冷启动的成本

### 4.6 Reward Model 选择对最终 SOTA 的边际贡献
- RM-R1 generative RM vs rule-based reward 的 empirical 对比
- DeepSeekMath-V2 iterative verifier vs static rule 的对比
- **空白**: 没有论文系统对比 "5 种 reward source × 3 种 RL 算法" 的矩阵

### 4.7 框架实现差异的影响
- Dr. GRPO 指出 OpenRLHF / verl / trl masked_mean 都有 length bias
- LitePPO 用独立 ROLL 框架做 ablation
- **空白**: 
  - 没有论文系统对比 "同一算法 × 不同框架" 的结果差异
  - 社区级可复现性标准未建立

### 4.8 Entropy 动态的理论
- Revisiting Entropy 给出三因素 empirical 分析
- **空白**: entropy 随训练 step 演化的理论模型（类似 SGD 的 scaling law）

## 5. 方法族之间的新空白组合（v2 更新）

| 空白组合 | 理论依据 |
|---------|---------|
| **2-GRPO + DAPO 4-trick** | It Takes Two 的 2-GRPO + DAPO 的 trick 堆叠，joint ablation |
| **AsyPPO mini-critics + GRPO-λ TD-λ** | 两种 credit assignment 方案的组合效应 |
| **DeepSeekMath-V2 verifier + GSPO sequence ratio** | iterative learned verifier + MoE 稳定性 |
| **Reinforce-Ada + BroRL** | adaptive (精细) + broadened (暴力) pareto 比较 |
| **Revisiting Entropy + GTPO reward shaping** | entropy collapse 诊断 + entropy-aware shaping |
| **Implicit PRM + GSPO** | DPO-derived reward + sequence IS |
| **RLOO advantage + sequence-level ratio** | leave-one-out + 新 IS 粒度 |
| **SSPO subsentence + MA-RLHF macro-action** | 两种中间粒度的兼容性 |
| **SAPO soft gate + DCPO dynamic clipping** | 两种 clipping 创新的 pareto |

## 6. 可行的 follow-up research 建议（按优先级）

**高优先级** (2 个月内可完成)
1. **Clip-Higher 独立验证研究**: 3-4 个 base model (Qwen2.5-7B/32B, LLaMA3-8B, Qwen3-4B/8B) × 2 版本 (有/无 Clip-Higher)，固定其他超参
2. **2-GRPO × DAPO 4-trick joint ablation**: 测试 2^4 = 16 种组合
3. **AsyPPO mini-critic 在 32B 的扩展**: 验证 5000 样本结果是否 scale 到 32B
4. **Entropy collapse 跨论文统一诊断**: 用 Revisiting Entropy 方法论评估 GRPO/DAPO/Dr.GRPO/LitePPO/DCPO

**中优先级** (3-6 个月)
5. **Critic 反转 vs critic-free 的 scale 依赖**: 7B / 32B / 70B / 200B / 685B 6 档
6. **MoE dense 对比 Importance Ratio 粒度**: dense 场景是否应该用 sequence-level
7. **Safety regression tracking during RL**: 填补 safety 评测空白

**长期** (6-12 个月)
8. **Universal GRPO benchmark framework (HELM-RL)**: 社区级标准化
9. **Generator-verifier 范式迁移到代码 / 科学推理**
10. **Multi-lingual reasoning RL**: 中/英 / 日 / 韩 / 欧洲语言

## 7. 研究空白地图 (2026-04 快照)

```
✅ 基本解决（41 篇后）              🟡 部分解决                      ❌ 未解决
───────────────────────             ───────────────                  ──────────
critic-free 根源 (RLOO)             GRPO 理论重构 (3 篇)            trick joint ablation
PRM 家族历史 (5 篇)                 MoE RL 稳定性 (GSPO 家族)       scale 依赖的 universal law
DPO ↔ PPO 桥接 (RTO/PRIME)         Agentic long-horizon            safety regression
Macro-action 粒度 (MA-RLHF)         Entropy 机理 (Revisiting)        多语言 reasoning
大规模工业路径 (4 tech reports)    reward hacking 防御 (verifier)  compute-optimal scaling
Subsentence 粒度 (SSPO)             2-GRPO 理论 (It Takes Two)       universal benchmark
```
