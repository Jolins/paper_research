---
type: knowledge
direction: LLM RL / GRPO variants
last_updated: 2026-04-15
runs:
  - 2026-04-15_03_grpo_variants
---

# Method Families — LLM RL / GRPO 变体方法族

GRPO 及其变体按 **改进维度 × 底层算法** 分成以下 8 个方法族。

---

## A. GRPO 加法路线（trick stacking）

**思路**: 在 GRPO 基础上叠加多项 trick，追求 SOTA 数字。

| 代表 | 关键 trick | 主要数据 |
|------|-----------|---------|
| **DAPO** (2503.14476) | Clip-Higher + Dynamic Sampling + Token-Level Loss + Overlong Shaping | Qwen2.5-32B AIME24 50, 少 50% 步数 |
| **VAPO** (2504.05118) | Value Pretraining + Decoupled GAE + Length-adaptive GAE + Clip-Higher + 4 项 | Qwen2.5-32B AIME24 60.4 |
| **DCPO** (2509.02333) | Dynamic clipping + Smooth Advantage + Outer Token Moment | Qwen2.5-Math-7B AIME24 46.7 (Avg@1) |
| **GTPO/GRPO-S** (2508.04349) | Entropy-aware reward shaping at token/sequence level | Qwen2.5-7B AIME24 64.89 (Pass@32) |

**优势**: SOTA 数字高；论文易发表。
**劣势**: 多 trick 交互罕有 joint ablation；超参敏感。

---

## B. GRPO 减法路线（trick removal）

**思路**: 认为多数 trick 是 artifact，移除不必要的部分。

| 代表 | 关键移除 | 主要数据 |
|------|---------|---------|
| **Dr. GRPO** (2503.20783) | 移除 response length 归一化 (1/\|o_i\|) + 移除 std 归一化 | Qwen2.5-Math-7B AIME24 43.3 |
| **LitePPO** (2508.08221) | 移除 Clip-Higher / Dynamic Sampling / Overlong，仅保留 hybrid normalization + token loss | Qwen3-4B/8B 学习曲线优于 DAPO |
| **ORZ** (2503.24290) | 移除 KL / advantage clipping / format reward / entropy bonus | Qwen2.5-32B AIME24 48.1, 1/10 步数 |

**优势**: 简洁、易复现、挑战 trick 堆叠思维。
**劣势**: SOTA 数字通常略低于加法路线。

---

## C. Critic / Value 回归路线

**思路**: 重新审视 critic 对长 CoT 的 credit assignment 价值。

| 代表 | critic 设计 | 主要结论 |
|------|------------|---------|
| **VAPO** (2504.05118) | 独立 critic + Value Pretraining + Decoupled GAE | critic 对长 CoT 有效，与 GAE 解耦后稳定 |
| **VinePPO** (2410.01679) | 不用 value net，改用 K=9 MC rollouts/step | value net 在推理任务接近随机 |
| **ORZ** (2503.24290) | 标准 PPO critic + GAE(λ=1,γ=1) 退化为 MC | vanilla PPO critic 足够复现 R1-Zero |

**核心辩论**: VAPO (有效) vs VinePPO (失败) vs Dr. GRPO (不用)——可能取决于 base model scale 与 reasoning 长度。

---

## D. Advantage / Normalization 重设计

**思路**: GRPO 的 group-std 归一化不是唯一选择。

| 代表 | 归一化方案 |
|------|----------|
| **REINFORCE++** (2501.03262) | batch-level global z-score (跨 batch 归一化) |
| **Dr. GRPO** (2503.20783) | group-mean 减中心化，移除 std |
| **LitePPO** (2508.08221) | **group-mean + batch-std (hybrid)** — 推荐 |
| **DCPO** (2509.02333) | 跨 gradient step 平滑 advantage (SAS) |

**关键观察**: group-std 在 easy dataset 上因 reward 集中导致 gradient explosion (std→0)；batch-std 或 hybrid 更稳健。

---

## E. Importance Ratio 粒度重定义

**思路**: token-level ratio 对 sequence-level reward 是 misapplication。

| 代表 | ratio 定义 | 核心场景 |
|------|-----------|---------|
| **GSPO** (2507.18071) | s_i(θ) = (π_θ/π_old)^(1/\|y\|) 长度归一化几何平均 | MoE expert routing instability，Qwen3 生产 |
| **Kimi k1.5** (2501.12599) | log π_θ(y,z\|x) 作为整条 sequence 目标，非 token clip | multi-modal 128k long context |
| **GRPO-S** (2508.04349) | sequence-level entropy shaping | 长 CoT 稳定性 |

**关键观察**: GSPO 在 MoE 模型上唯一验证有效；dense 模型尚无 token → sequence 明显优势证据。

---

## F. Reward 设计创新

**思路**: 跳出 rule-based outcome reward 的限制。

| 代表 | reward 类型 | 关键设计 |
|------|------------|---------|
| **PRIME** (2502.01456) | implicit PRM (online) | token-level DPO-style reward，在线更新避免 hacking |
| **GTPO** (2508.04349) | rule-based + entropy shaping | 高熵 token 获更强信号 |
| **SimpleRL-Zoo** (2503.18892) | rule-based + format reward (按模型调) | format reward 权重跨 base model 家族不通用 |
| **Kimi k1.5** (2501.12599) | Classic RM (84.4) vs CoT RM (98.5) | CoT reward modeling 大幅优于 classic |
| **DeepSeekMath** (2402.03300) | learned ORM (原始) | 后续被 rule-based 替代 |

**主流**: rule-based verifiable 占 13/15；PRM / implicit PRM 为少数派。

---

## G. 复现 / ablation / 方法学研究

**思路**: 独立可重复大规模实证，解决社区 conflicting conclusions。

| 代表 | 维度 | 主要贡献 |
|------|------|---------|
| **SimpleRL-Zoo** (2503.18892) | 跨 10 base model | format reward + difficulty filter 是跨 setup 稳健杠杆；length ≠ aha moment |
| **LitePPO** (2508.08221) | 4 维度 ablation | 证明最简组合优于堆叠；Clip-Higher 在 base 无效 |
| **ORZ** (2503.24290) | 全栈开源 | 首个完全开源大规模 RL reasoning 实现 |

**价值**: 这类论文不提新算法，但对社区的健康至关重要；建议 RL 算法研究者作为 sanity check 读。

---

## H. 大规模工业验证

**思路**: 把 GRPO 变体真正 scale 到生产级模型。

| 代表 | 底座 | 生产状态 |
|------|------|---------|
| **DeepSeek-R1** (2501.12948) | DeepSeek-V3 (671B MoE / 37B active) | Nature 2025，开源权重 |
| **Kimi k1.5** (2501.12599) | Moonshot 内部 multi-modal 128k | 生产部署 |
| **DAPO** (2503.14476) | Qwen2.5-32B | verl 开源，业界 baseline |
| **GSPO** (2507.18071) | Qwen3-30B-A3B MoE | Qwen3 Instruct/Coder/Thinking 生产算法 |

**关键意义**: 工业验证 = 最高 credibility；这些论文的方法选择（如 rule-based reward）成为事实标准。

---

## 方法族之间的空白地带

1. **Sequence-level importance ratio + critic**: GSPO + VAPO-style 7 trick 未被组合。
2. **Entropy-aware shaping + 动态 clipping**: GTPO + DCPO 可能协同。
3. **Implicit PRM + sequence-level ratio**: PRIME + GSPO 未被组合。
4. **Process reward 用于探索**: 当前 PRM 用于打分，未用于指导 partial rollouts 分支。

## 选方案决策树

```
需要最简可 work？        → LitePPO (ROLL) 或 Dr. GRPO
大规模 32B+ SOTA？       → VAPO (critic 路线) 或 DAPO
MoE 模型？               → GSPO (唯一验证 MoE 稳定性)
训练效率优先？           → DCPO (2× DAPO) 或 ORZ (1/10 R1-Zero 步数)
跨 base model 泛化？     → SimpleRL-Zoo 配方 + LitePPO
避免 reward hacking？    → PRIME (implicit PRM) 或 rule-based
有 seed 模型做对比？     → DAPO (业界 baseline)
```
