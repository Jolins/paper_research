---
type: knowledge
direction: LLM RL / GRPO variants
last_updated: 2026-04-16
runs:
  - 2026-04-15_03_grpo_variants (v2 refined 41 papers)
version: v2
---

# Method Families — LLM RL / GRPO 变体方法族 (v2)

> ℹ️ **v2 说明**：41 篇版本。原 8 族（15 篇）见 [`Method-Families.md`](Method-Families.md)。v2 新增 4 个新兴方法族 (I/J/K/L)。

GRPO 及其变体按 **改进维度 × 底层算法** 分成以下 **12 个方法族**（原 8 + 新兴 4）。

---

## A. GRPO 加法路线（trick stacking）

**代表**: DAPO, VAPO, DCPO, GTPO/GRPO-S

**2025 Q4 演进**: 被 LitePPO、It Takes Two、OPO 从不同角度质疑堆叠假设。

---

## B. GRPO 减法路线（trick removal + 理论简化）

**代表**: Dr. GRPO, LitePPO, ORZ, **It Takes Two (2-GRPO)**, **OPO (optimal baseline)**

**2025 Q4 演进**: 从 "移除具体 trick" 深入到 "理论最简"：It Takes Two 证明 2-GRPO 可行 → OPO 推导 variance-minimizing 最优 baseline → Stabilizing RL 给出一阶近似理论。

---

## C. Critic / Value 路线（+2025 Q4 反转）

**代表**: VAPO, VinePPO, ORZ (vanilla PPO critic), MA-RLHF, **AsyPPO (mini-critic ensemble)**, **GRPO-λ (TD-λ critic-free)**

**2025 Q4 反转**: 
- **AsyPPO (2510.01656)** — lightweight mini-critics ensemble 超越 PPO/GRPO
- **GRPO-λ (2510.00194)** — critic-free 下用 eligibility trace 获得 critic 级 credit assignment
- **MA-RLHF (2410.02743, ICLR 2025)** — 保留 value function 做 segment-level
- **RTO (2404.18922)** — DPO-derived token reward + PPO value

**核心辩论**：
- Pro-critic: VAPO / ORZ / AsyPPO / MA-RLHF / RTO (5 篇)
- Anti-critic: Dr. GRPO / VinePPO / LitePPO / It Takes Two (4 篇)
- Critic-replacement: GRPO-λ (TD-λ approximation)

---

## D. Advantage / Normalization 重设计

**代表**: REINFORCE++, Dr. GRPO, LitePPO, DCPO, **OPO (理论最优)**, **RLOO (历史根源)**, **Tongyi DR (leave-one-out)**

**归一化方案光谱**:
- group mean-std (DeepSeek-R1, DAPO, GRPO 原始)
- group mean only (Dr. GRPO, DeepSeek-V3.2)
- batch global z-score (REINFORCE++)
- RLOO leave-one-out (RLOO, Tongyi DR)
- group-mean + batch-std hybrid (LitePPO)
- smooth advantage across steps (DCPO)
- variance-minimizing optimal (OPO, 理论推导)

---

## E. Importance Ratio 粒度重定义（2024-2025 光谱完整）

**2024 年空白 → 2025 年出现 5 条并行光谱**：

| 粒度 | 代表 | 时间 |
|------|------|------|
| **token-level** (主流) | DAPO / Dr. GRPO / 多数 | 2024-02 起 |
| **sequence-level** (长度归一化几何平均) | **GSPO** (2025-07) | 2025-07 |
| **sequence-level** (log-ratio L2) | Kimi k1.5 | 2025-01 |
| **subsentence-level** | **SSPO** (2025-11) | 2025-11 |
| **macro-action level** (segment/token-block) | **MA-RLHF** (2024-10, ICLR 2025) | 2024-10 |
| **soft gate** (温度平滑连续 trust region) | **SAPO** (2025-11, Qwen) | 2025-11 |
| **asymmetric flip for positive token** | **ASPO** (2025-10) | 2025-10 |

**关键观察**: MoE 场景 GSPO / SAPO / R3 组合成 Qwen3 生产标准；dense 场景 token-level 仍主流，subsentence / macro-action 为待验证新兴方向。

---

## F. Reward 设计创新（扩展版，包含完整 PRM 家族）

**PRM 三大流派（2023-2025）**
- **Math-Shepherd (2023-12)** — MC rollout 自动标注，开山作
- **OmegaPRM (2024-06, DeepMind)** — MCTS 二分搜索标注，效率更高
- **Qwen2.5-Math-PRM (2025-01)** — 揭示 MC 估计 PRM 的 label noise，提出共识过滤 + LLM-judge

**理论化 reward**
- **PAV / Rewarding Progress (2024-10, ICLR 2025)** — process reward = step-level advantage under prover
- **Free Process Rewards / Implicit PRM (2024-12, ICML 2025)** — ORM 自动给出 token-level reward

**Online PRM**
- **PRIME (2025-02)** — implicit PRM 在线更新接入 GRPO

**Rule-based 扩展**
- **DeepSeek-R1 / DAPO / GSPO / DCPO / LitePPO 等 20+** — rule-based verifiable reward 事实标准

**Generator-verifier 互训**
- **DeepSeekMath-V2 (2025-11)** — verifier 作为 reward model 迭代优化 generator

**Generative RM / Reasoning RM**
- **RM-R1 (2025-05)** — Chain-of-Rubrics reasoning RM

**Entropy-aware shaping**
- **GTPO/GRPO-S (2025-08)** — token/sequence 级 entropy 重分配

**Format-aware**
- **SimpleRL-Zoo (2025-03)** — format reward 跨 base model 调权

**Classic vs CoT reward**
- **Kimi k1.5 (2025-01)** — Classic RM 84.4 vs CoT RM 98.5 对比

---

## G. 复现 / ablation / 方法学

**代表**: SimpleRL-Zoo, LitePPO, ORZ, **Revisiting Entropy (2025-11)**

**Revisiting Entropy 独特贡献**: 系统分析 entropy collapse 三因素（clipping thresholds / off-policy update 次数 / data diversity），发现 600 精选 prompts ≈ 17000 prompts 的训练效果。

---

## H. 大规模工业 reasoning 技术报告

**2025 Q1-Q2 工业爆发 (5 篇)**
- **DeepSeek-R1 (Nature 2025)** — 671B MoE pure RL
- **Kimi k1.5** — Moonshot 内部 multi-modal 128k
- **DAPO** — Qwen2.5-32B 开源系统
- **Seed1.5-Thinking (2025-04, ByteDance)** — 200B MoE, VAPO+DAPO 并行
- **DeepSeekMath-V2 (2025-11)** — 685B, generator-verifier

**2025 Q4 工业续作 (4 篇)**
- **DeepSeek-V3.2 (2025-12)** — 685B + DSA + unbiased KL + IMO 2025 金牌
- **Tongyi DeepResearch (2025-10)** — 30B MoE agentic
- **Seed1.5-Thinking (2025-04)** — 同上

**关键意义**: 工业验证 = 最高 credibility；这些论文的方法选择（rule-based reward, token-level loss, β=0 KL）成为事实标准。

---

## I. **【新】GRPO 理论重构与机理解释**

**2025 Q4 爆发的新方法族** — 3 篇核心论文：

- **It Takes Two (2510.00977)** — GRPO ≡ DPO 的 MC 形式；2-GRPO 与 16-GRPO 等效
- **OPO (2505.23585)** — 最小化 policy gradient variance 的最优 baseline 推导
- **Stabilizing RL / GSPO Part II (2512.01374)** — token-level surrogate 作为 sequence-level reward 的一阶近似，证明 IS correction / clipping / Routing Replay 三者必要性

**价值**: 把 GRPO 家族的各种 heuristic trick 统一到理论框架，是走向 "universal understanding" 的关键一步。

---

## J. **【新】MoE RL 稳定性**

**2025 年 MoE-specific 方法族** — 3 篇核心论文：

- **GSPO (2507.18071)** — sequence-level ratio for MoE expert routing instability
- **R3 Rollout Routing Replay (2510.11370)** — 记录推理 router 并训练时重放
- **Stabilizing RL (2512.01374)** — on-policy 下 R3 无增益 + off-policy 下 R3 不可省的诊断

**SAPO (2511.20347)** 可作为此族的 "softening" 分支。

**关键观察**: 这是唯一一个 MoE 特有的方法族；dense 模型基本沿用 token-level 路线。

---

## K. **【新】Sampling / Exploration / Scale 扩展**

**2025 Q4 新方法族** — 采样策略独立成族：

- **Reinforce-Ada (2510.04996)** — successive elimination 动态预算分配
- **BroRL (2510.01180)** — 16 → 512 rollouts broaden exploration
- **Tongyi DeepResearch (2510.24701)** — agentic long-horizon + RLOO leave-one-out advantage

**Pareto 选择**: 
- 精细化路线 → Reinforce-Ada (adaptive)
- 暴力 scale 路线 → BroRL (breadth)
- Long-horizon 路线 → Tongyi DR (agentic)

---

## L. **【新】Infrastructure / 异步训练加速**

**2025 Q4 新方法族** — 系统层面加速：

- **ROLL Flash Part II (2510.11345)** — 2.24× RLVR / 2.72× agentic 异步加速
- **DeepSeek-V3.2 (2512.02556)** — scalable RL 框架，post-training 算力 > pre-training 10%
- **R3 (as infra)** — 训推 router 对齐

**Alibaba ROLL 团队的 Part II**: 注意 **算法版 Part II 截至 2026-04 未发布**，社区期待的 "LitePPO 续集" 是系统而非算法。

---

## 方法族之间的新空白组合 (v2 更新)

| 空白 | 两个源方法 | 直觉 |
|------|-----------|------|
| 2-GRPO × DAPO 4-trick × GSPO sequence | It Takes Two + DAPO + GSPO | 三种 Q3-Q4 核心方案的 joint ablation |
| AsyPPO mini-critics × GRPO-λ TD-λ | 两种 credit assignment 方案的组合 |
| DeepSeekMath-V2 verifier × GSPO sequence | iterative verifier + MoE ratio |
| Reinforce-Ada × BroRL | adaptive + scale 两种采样路线并行 |
| Revisiting Entropy × GTPO reward shaping | entropy collapse 诊断 + entropy-aware reward |
| SSPO subsentence × MA-RLHF macro-action | 两种中间粒度 |
| Implicit PRM × GSPO | DPO-derived reward + sequence IS |

---

## 选方案决策树 (v2 更新)

```
小模型 (7B-8B) 快速实验     →  LitePPO (ROLL) 或 Dr. GRPO 或 2-GRPO (It Takes Two)
大模型 (32B+) dense          →  VAPO 或 DAPO + LitePPO hybrid
MoE 模型 (Qwen3 / V3)        →  GSPO + R3 + Stabilizing RL (+ SAPO for soft gate)
训练效率最优                  →  DCPO (2× DAPO) / ORZ (1/10 R1-Zero) / 2-GRPO (-87.5% rollouts)
Adaptive sampling             →  Reinforce-Ada
Scale sampling                →  BroRL (16 → 512)
Long-horizon / agentic        →  Tongyi DR 或 DeepSeek-V3.2 agentic stage
Light critic                  →  AsyPPO (mini-critic ensemble) 
Critic-free credit assign     →  GRPO-λ (TD-λ) 或 VinePPO (MC vine)
Optimal baseline              →  OPO
Reward hacking 防御           →  PRIME (implicit PRM online) 或 rule-based
Generator-verifier 互训       →  DeepSeekMath-V2 范式
PRM 需要                     →  Qwen2.5-Math-PRM (避 Math-Shepherd noise)
Entropy collapse 诊断         →  Revisiting Entropy
异步加速                      →  ROLL Flash (2.24× RLVR)
Unbiased KL                   →  DeepSeek-V3.2 K3 unbiased estimator
DPO-derived token reward      →  RTO (offline) / PRIME (online)
```
