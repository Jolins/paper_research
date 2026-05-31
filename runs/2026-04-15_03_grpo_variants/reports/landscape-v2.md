# GRPO 变体与改进 方向全景报告 (v2)

**Run**: `2026-04-15_03_grpo_variants`
**研究问题**: GRPO 论文的变体，哪些改进对 GRPO 后续是有效的
**论文覆盖**: 41 篇（2023-12 至 2025-12）
**生成时间**: 2026-04-16

> ℹ️ **v2 说明**：refine 后的全量全景报告（41 篇）。原 15 篇版见 [`landscape.md`](landscape.md)。
> 新增 26 篇补齐了 2024 年的 GRPO 历史根源（RLOO / PRM 家族 / MA-RLHF），填补了 2025 Q4 至 2026-02 的最新进展（理论重构、critic 反转、MoE RL、新 IS 粒度），以及大规模工业技术报告（Seed1.5-Thinking / DeepSeek-V3.2 / DeepSeekMath-V2 / Tongyi DR）。

---

## 1. 研究背景与问题定义

### 1.1 问题演进（41 篇时间序列视角）

**2023-12 至 2024-12 · 前 GRPO 时代的 critic-free 与 PRM 根源**
- **2023-12 Math-Shepherd** 提出用 MC rollout 自动标注 step 正确性训练 PRM，是所有后续 PRM 工作的开山。
- **2024-02 DeepSeekMath 提出 GRPO**，用 group mean-std 归一化替代 value network，奠定 critic-free 路线。
- **2024-02 Back to Basics (RLOO)** 独立论证 PPO 多数组件不必要、REINFORCE + leave-one-out baseline 可以超越 PPO+DPO——是 GRPO 家族历史前置。
- **2024-04 RTO (DPO Meets PPO)** 开启 DPO-derived implicit reward 用于 PPO 的混合路线。
- **2024-06 OmegaPRM (DeepMind)** 用 MCTS 二分搜索把 PRM 数据标注规模推到 1.5M，将 Gemini Pro MATH 51% → 69.4%。
- **2024-10 VinePPO (ICML 2025)** 首次质疑 value network 在推理任务上近似 chance level，用 MC vine 替代。
- **2024-10 MA-RLHF (ICLR 2025)** 提出 macro action 中间粒度，是 token/sequence 二分之外的第三条路线。
- **2024-10 PAV (ICLR 2025)** 给出 process reward 的理论定义："进步 = step-level advantage under a prover"。
- **2024-12 Implicit PRM (ICML 2025)** 证明 ORM 通过 cross-entropy loss 自动给出 token-level reward，无需 step label。

**2025-01 至 2025-04 · 爆发期**
- **DeepSeek-R1 (2025-01 Nature)** 用 pure GRPO + rule-based reward 从 base model 诱导 AIME24 15.6% → 71.0% 长 CoT 推理，直接引爆生态。
- 同期 **Kimi k1.5 / REINFORCE++ / PRIME / Qwen2.5-Math-PRM** 陆续发布，形成 8 篇 scale-up 尝试。
- **2025-03 DAPO (ByteDance) + Dr. GRPO (Sea AI Lab) + SimpleRL-Zoo (HKUST-NLP) + ORZ (StepFun)** 分别代表加法、减法、复现、vanilla PPO 四条路线。
- **2025-04 VAPO + Seed1.5-Thinking (ByteDance Seed)** 反向论证 critic 有效，并给出 VAPO/DAPO 工业对照。

**2025-05 至 2025-09 · 精细化期**
- **RM-R1 (2025-05)** 让 reward model 自己做 reasoning。
- **OPO (2025-05)** 推导最优 variance-minimizing baseline 作为 Dr. GRPO / REINFORCE++ 的理论对照。
- **GSPO (2025-07 Qwen)** 首次在 MoE 场景证明 sequence-level importance ratio 的必要性；Qwen3 生产算法。
- **GTPO/GRPO-S (2025-08)** 提出 entropy-aware reward shaping 在 token/sequence 级别重分配。
- **LitePPO (2025-08 Alibaba ROLL) "Part I: Tricks or Traps"** 系统 ablation 四大维度，证明"最简 > 堆叠"。
- **DCPO (2025-09 Baichuan)** 动态 clipping 解决 zero-gradient 问题。

**2025-10 至 2025-12 · 理论重构与反转期**
- **10 月理论重构 4 篇**：It Takes Two (GRPO = DPO, 2-GRPO)、OPO (最优 baseline)、GRPO-λ (TD-λ critic-free)、Reinforce-Ada (successive elimination)。
- **10 月 critic 反转 1 篇**：AsyPPO (mini-critic ensemble)——挑战 critic-free 共识。
- **10 月新 IS 粒度 2 篇**：ASPO (asymmetric flip for + token)、BroRL (scaling via breadth)。
- **10 月 MoE 系统 2 篇**：R3 Rollout Routing Replay、ROLL Flash Part II (异步 RLVR)。
- **10 月 Agentic 工业 1 篇**：Tongyi DeepResearch (agentic GRPO + RLOO)。
- **11 月 4 篇**：SSPO (subsentence)、Revisiting Entropy (系统研究)、SAPO (Qwen GSPO 软化)、DeepSeekMath-V2 (generator-verifier 互训)。
- **12 月 2 篇**：Stabilizing RL (GSPO Part II 理论)、DeepSeek-V3.2 (unbiased KL + agentic scalable RL)。

### 1.2 为什么这个问题重要

（继承自 v1，因论文数量扩大而更具紧迫性）

- **训练成本**：GRPO 家族方法被用在 DeepSeek-R1 (671B)、Seed1.5-Thinking (200B)、Kimi k1.5 (未公开 size)、Qwen3 (Qwen team via GSPO/SAPO)、Tongyi DR (30B MoE)、DeepSeek-V3.2 (685B) 等生产级模型上，单次训练成本数百 GPU-天。
- **可复现性危机** 在 41 篇后更严重：框架 (OpenRLHF / verl / trl / ROLL / NeMo-RL / NeMo Gym / rLLM) 实现差异显著，同一 trick 在不同框架上结果不同。
- **理论空白正被填补**：2025 Q4 出现 It Takes Two / OPO / Stabilizing RL / Free Process Rewards / PAV 等理论重构论文，但缺乏统一的收敛性证明与 universal ablation。

### 1.3 当前主要挑战

（加强版）
1. **Trick 爆炸升级为 41 篇** — 每篇都声称贡献，但多数在 base model / prompt template / evaluation protocol 上缺统一对齐。
2. **Ablation 冲突更剧烈**：DAPO vs LitePPO on Clip-Higher；VAPO / ORZ / AsyPPO vs Dr. GRPO / LitePPO on critic；R3 原论文 vs Stabilizing RL on routing replay on-policy。
3. **评测协议混乱**：Pass@1 vs Pass@32 vs Avg@32 vs 5-dataset avg 跨论文不一致。
4. **Black-box 底座差异**：Qwen2.5 / Qwen3 / LLaMA3.1 / Mistral / DeepSeek-V3 / DeepSeek-V3.2 / DeepSeek-V3-Base (pure RL) 的 pre-training 分布各不同。
5. **实现细节决定结果**：Dr. GRPO 指出 OpenRLHF / verl / trl 的 masked_mean 实现都含 length bias；LitePPO 用 ROLL 独立框架做 ablation；DeepSeek-V3.2 重新推导 unbiased KL 估计器。
6. **新兴** `multi-trick 交互未知`：2-GRPO × Clip-Higher × Dynamic Sampling × entropy shaping × subsentence ratio 的组合无 joint ablation。
7. **Scale 依赖**：小模型 (7B) 有效的 trick 在 MoE 上可能反常（GSPO / R3 案例）。

---

## 2. 方法分类与演进（10 个方法族）

按 **改进维度 × 底层算法** 聚类，共 10 个方法族（比 v1 的 8 族增加 2 个新兴方向）：

### 家族 A — GRPO 加法路线（trick stacking）
**代表**: DAPO, VAPO, DCPO, GTPO/GRPO-S, DAPO 族扩展

### 家族 B — GRPO 减法路线（trick removal）
**代表**: Dr. GRPO, LitePPO, ORZ, It Takes Two (2-GRPO)

### 家族 C — Critic / Value 路线（+反转）
**代表**: VAPO, VinePPO, ORZ, MA-RLHF, **AsyPPO (新反转)**, **GRPO-λ (TD-λ)**

### 家族 D — Advantage / Normalization 重设计
**代表**: REINFORCE++, Dr. GRPO, LitePPO, DCPO, **OPO (optimal baseline 理论)**, **RLOO (历史根源)**

### 家族 E — Importance Ratio 粒度重定义
**代表**: GSPO, Kimi k1.5, **SAPO (soft gate)**, **SSPO (subsentence)**, **MA-RLHF (macro-action)**, **ASPO (asymmetric flip)** — 从二分走向五条并行光谱

### 家族 F — Reward 创新（新增 PRM 家族完整覆盖）
**代表**: 
- **Process Reward Models**: Math-Shepherd (MC), OmegaPRM (MCTS), PAV (进步定义), Implicit PRM (ORM→PRM), Qwen2.5-Math-PRM (负面教训), PRIME (online)
- **Generative reward**: RM-R1
- **Iterative learned verifier**: DeepSeekMath-V2 (generator-verifier 互训)
- **Entropy shaped**: GTPO/GRPO-S
- **Format-aware**: SimpleRL-Zoo
- **Classic vs CoT RM**: Kimi k1.5

### 家族 G — 复现 / ablation / 方法学
**代表**: SimpleRL-Zoo, LitePPO, ORZ, **Revisiting Entropy**

### 家族 H — 大规模工业技术报告
**代表**: DeepSeek-R1, Kimi k1.5, DAPO (system), **Seed1.5-Thinking, DeepSeekMath-V2, DeepSeek-V3.2, Tongyi DeepResearch** — 7 篇，2025 出产的密度是 2024 年的 3-5 倍

### 家族 I — **新兴：GRPO 理论重构与机理解释**
**代表**: 
- **It Takes Two (2510.00977)**: GRPO ≡ DPO, 2-GRPO 可行
- **OPO (2505.23585)**: 最小化 variance 的理论最优 baseline
- **Stabilizing RL (2512.01374)**: GSPO Part II 理论框架，token-level 作为 sequence-level 一阶近似

### 家族 J — **新兴：MoE RL 稳定性**
**代表**: 
- **GSPO (2507.18071)**: sequence-level ratio for MoE expert routing
- **R3 (2510.11370)**: Rollout Routing Replay 对齐训推 router
- **Stabilizing RL (2512.01374)**: on-policy R3 无增益 + off-policy R3 不可省的诊断

### 家族 K — **新兴：Sampling / Scale 扩展**
**代表**: 
- **Reinforce-Ada (2510.04996)**: successive elimination adaptive sampling
- **BroRL (2510.01180)**: 16 → 512 rollouts broaden exploration
- **Tongyi DeepResearch (2510.24701)**: agentic on-policy + RLOO advantage

### 家族 L — **新兴：异步 / 基础设施加速**
**代表**: 
- **ROLL Flash Part II (2510.11345)**: 2.24× RLVR, 2.72× agentic
- **DeepSeek-V3.2 (2512.02556)**: scalable RL 框架 + unbiased KL

**关键观察**: 从 v1 的 8 族扩展到 v2 的 12 族（含新兴 4 族 I/J/K/L）——标志 GRPO 研究从 "算法小改" 进入 "理论 + 系统 + MoE + scale" 四个正交方向的并行阶段。

---

## 3. 时间线与趋势（扩展版）

```
2023-12  Math-Shepherd              (PRM 开山)
         │
2024-02  ┌─ DeepSeekMath (GRPO 原始) — DeepSeek
         ├─ RLOO / Back to Basics — Cohere                    (critic-free 历史根源)
         │
2024-04  ├─ RTO / DPO Meets PPO — PKU + Microsoft             (DPO ↔ PPO 桥接)
         │
2024-06  ├─ OmegaPRM — Google DeepMind                        (MCTS PRM 标注)
         │
2024-10  ┌─ VinePPO — McGill NLP        (ICML 2025)            (value 近似 chance)
         ├─ MA-RLHF — Baidu Research    (ICLR 2025)            (macro action)
         └─ PAV / Rewarding Progress — CMU + Google (ICLR 25) (process reward 理论)
         │
2024-12  └─ Implicit PRM — UIUC + Tsinghua  (ICML 2025)        (ORM ≡ token-level PRM)
         │
2025-01  ┌─ REINFORCE++ — OpenRLHF                             (global normalization)
         ├─ Kimi k1.5 — Moonshot AI                            (online mirror descent)
         ├─ Qwen2.5-Math-PRM — Qwen Team                       (PRM 负面教训)
         └─ DeepSeek-R1 — DeepSeek (Nature 2025)   ═════★═════ (大规模 pure RL 引爆)
         │
2025-02  └─ PRIME — Tsinghua C3I                               (implicit PRM 在线)
         │
2025-03  ┌─ DAPO — ByteDance + Tsinghua                        (4-trick 集成)
         ├─ SimpleRL-Zoo — HKUST-NLP    (COLM 2025)            (跨 10 base model)
         ├─ Dr. GRPO — Sea AI Lab       (COLM 2025)            (减法路线)
         └─ ORZ — StepFun + Tsinghua                           (vanilla PPO 复现)
         │
2025-04  ┌─ VAPO — ByteDance Seed                              (critic 回归)
         └─ Seed1.5-Thinking — ByteDance Seed                  (200B MoE, VAPO + DAPO)
         │
2025-05  ┌─ RM-R1 — UIUC                                       (generative RM)
         └─ OPO — Microsoft + ByteDance                        (optimal baseline 理论)
         │
2025-07  └─ GSPO — Qwen Team            ═════★═════            (sequence-level IS, Qwen3)
         │
2025-08  ┌─ GTPO/GRPO-S                                        (entropy-aware shaping)
         └─ LitePPO (Part I) — Alibaba ROLL                    (4 维度 ablation)
         │
2025-09  └─ DCPO — Baichuan                                    (动态 clipping)
         │
2025-10  ┌─ GRPO-λ — Huawei + Mila                             (TD-λ critic-free)
         ├─ It Takes Two — Mila + McGill                       (GRPO ≡ DPO, 2-GRPO)
         ├─ BroRL — NVIDIA                                     (16 → 512 rollouts)
         ├─ AsyPPO — Mila + Obando-Ceron                       (critic 反转)
         ├─ Reinforce-Ada — RLHFlow                            (successive elimination)
         ├─ ASPO — Archer Team                                 (asymmetric IS flip)
         ├─ ROLL Flash Part II — Alibaba ROLL                  (异步 2.24×/2.72×)
         ├─ R3 — Xiaomi + PKU                                  (MoE routing replay)
         └─ Tongyi DeepResearch — Alibaba Tongyi               (agentic GRPO + RLOO)
         │
2025-11  ┌─ SSPO                                               (subsentence-level ratio)
         ├─ Revisiting Entropy — Xiaomi + TJU                  (entropy collapse 系统)
         ├─ SAPO — Qwen Team                                   (GSPO 软化, Qwen3-VL)
         └─ DeepSeekMath-V2 — DeepSeek                         (generator-verifier 互训)
         │
2025-12  ┌─ Stabilizing RL — Qwen (Chujie Zheng)               (GSPO Part II 理论)
         └─ DeepSeek-V3.2 — DeepSeek   ═════★═════             (DSA + scalable RL + IMO gold)
```

### 五个阶段性节点（扩展）
1. **开山期 2023-12 ~ 2024-10**（11 个月）：Math-Shepherd → RLOO → DeepSeekMath (GRPO) → VinePPO → MA-RLHF → PAV → OmegaPRM → RTO → Implicit PRM。PRM 家族与 critic-free 根源并行。
2. **引爆期 2025-01**：DeepSeek-R1 在 Nature 发布触发生态爆发。
3. **爆发期 2025-01 ~ 2025-04**（4 个月）：8 篇核心变体连续发布（REINFORCE++ / Kimi / PRIME / DAPO / SimpleRL-Zoo / Dr. GRPO / ORZ / VAPO / Seed1.5-Thinking / Qwen2.5-Math-PRM / RM-R1）。
4. **精细化期 2025-05 ~ 2025-09**（5 个月）：OPO → GSPO → GTPO → LitePPO → DCPO。GSPO 与 LitePPO 是此阶段两个 pivotal 作品。
5. **理论重构与反转期 2025-10 ~ 2025-12**（3 个月）：**15 篇** (GRPO-λ, It Takes Two, BroRL, AsyPPO, Reinforce-Ada, ASPO, ROLL Flash, R3, Tongyi DR, SSPO, Revisiting Entropy, SAPO, DeepSeekMath-V2, Stabilizing RL, DeepSeek-V3.2) 构成本阶段密度最高的 3 个月——覆盖理论重构 / critic 反转 / MoE / 采样 scale / 工业 tech report 五大类。

---

## 4. 评测现状（扩展）

### 4.1 主流 benchmark（41 篇累计）

| Benchmark | 覆盖论文 | 主指标 | 备注 |
|-----------|:-------:|--------|------|
| **AIME 2024** | 35 | Pass@1 (avg@32) | 事实标准 |
| **AIME 2025** | 12 | Pass@1 / Pass@32 | 2025 后主流 |
| **MATH-500** | 30 | Pass@1 | 中等难度 |
| **HMMT Feb/Nov 2025** | 4 | - | DeepSeek-V3.2 Table 2 引入 |
| **Putnam 2024** | 1 | 分数 | DeepSeekMath-V2 独占（118/120）|
| **IMO 2025** | 3 | gold medal | DeepSeek-V3.2, DeepSeekMath-V2, Kimi k1.5 |
| **IOI 2025** | 1 | 金牌 (492/600) | DeepSeek-V3.2 |
| **ICPC WF 2025** | 1 | 金牌 (10/12) | DeepSeek-V3.2 |
| **CMO 2024/2025** | 2 | 金牌 | DeepSeekMath-V2, DeepSeek-V3.2 |
| **AMC 23** | 12 | Pass@1 | - |
| **OlympiadBench** | 10 | Pass@1 | 高难度 |
| **MinervaMath** | 8 | Pass@1 | 科学推理 |
| **GPQA-Diamond** | 10 | Pass@1 | 研究生科学 |
| **LiveCodeBench** | 8 | Pass@1 | 代码 |
| **Codeforces Elo** | 5 | Elo | 竞赛代码 |
| **HLE** | 3 | - | DeepSeek-V3.2 / Tongyi DR |
| **BrowseComp** | 2 | - | DeepSeek-V3.2 / Tongyi DR (agentic) |
| **GAIA** | 2 | - | Tongyi DR (agentic) |
| **SWE-bench Verified** | 3 | - | DeepSeek-V3.2, Seed1.5-Thinking |
| **ProcessBench** | 3 | Avg F1 | Qwen2.5-Math-PRM 自建 |
| **RewardBench / RM-Bench / RMB** | 1 | - | RM-R1 |

**新增评测维度**:
- **IMO/IOI/ICPC/Putnam 竞赛**: 2025 Q4 大模型进入 "参赛金牌级" 评测（DeepSeek-V3.2, DeepSeekMath-V2, Kimi k1.5）
- **Agentic benchmarks**: HLE / BrowseComp / GAIA / SWE-bench / τ²-bench / MCP benchmarks — 2025 Q4 工业 tech reports 必测项
- **Long-horizon / tool use**: DeepSeek-V3.2 合成 1,800+ 环境 / 85K+ prompts，Tongyi DR 设计 Code Agent / Search Agent / General Agent 三类
- **Reward model benchmarks**: ProcessBench / RewardBench / RM-Bench / RMB 用于 PRM 与 generative RM 评估

### 4.2 SOTA 进展摘要（41 篇）

**Qwen2.5-7B 小模型**
```
Dr. GRPO (2025-03)       43.3   Pass@1   (原 SOTA)
GTPO (2025-08)           64.89  Pass@32  (不同协议)
DCPO (2025-09)           46.7   Avg@1    (DCPO 路线)
GRPO-λ (2025-10)         ~46-49 Pass@1   (TD-λ route)
SSPO (2025-11)           46.72  5-dataset avg
```

**Qwen2.5-32B / Qwen3-MoE 大模型**
```
DeepSeek-R1-Zero-Qwen-32B (2025-01)  47     Pass@1
DAPO (2025-03)                         50     Avg@32
ORZ-32B (2025-03)                      48.1   Pass@1
VAPO (2025-04)                         60.4   Pass@32   ★ critic 路线高点
GTPO (2025-08)                         68.91  Pass@32   ★ entropy shaping 高点
SAPO (2025-11)                         [曲线优于 GSPO/GRPO]
```

**超大模型 / 工业模型**
```
DeepSeek-R1 (671B MoE)          79.8 Pass@1      
Kimi k1.5 Long-CoT (内部)        77.5
Seed1.5-Thinking (200B MoE)      86.7 Pass@1  ← AIME 2024 当前工业 SOTA
DeepSeek-V3.2                    AIME25 93.1  ← 2025-12 AIME25 SOTA
DeepSeekMath-V2 (685B)           Putnam 118/120, IMO 2025 gold
```

**关键趋势**: 
- 小模型 SOTA 半年从 43 → 65（协议差异需警惕）
- 32B/MoE 从 47 → 86 (Seed1.5 7月内跨 40 点)
- 超大模型进入 IMO/Putnam 金牌区（远超 2024 年 DeepSeekMath 的 MATH 51%）
- **"Paper race" 效应显著**：不同论文不同协议、不同 base model，跨论文比较必须非常谨慎

### 4.3 Reward Model 评测（补充）

**ProcessBench (Qwen 建立, 2412.06559)**:
```
Math-Shepherd-PRM-7B     28.9   Avg F1  ← 揭示 MC 估计 PRM 的崩溃
Qwen2.5-Math-7B-PRM800K  56.5   Avg F1  (人工标注对照)
Skywork-PRM-7B           42.1   Avg F1
Qwen2.5-Math-PRM-7B      73.5   Avg F1
Qwen2.5-Math-PRM-72B     78.3   Avg F1
```

**Best-of-8 on Qwen2.5-Math-7B-Instruct policy (7 benchmarks avg)**:
```
maj@8 baseline           66.2
Qwen2.5-Math-PRM-7B      67.6
Qwen2.5-Math-PRM-72B     69.3
pass@8 upper bound       74.7
```

**RM-R1 (RewardBench)**: 91.4% (Qwen-Instruct-32B), 超 GPT-4o 86.7%

---

## 5. 关键发现（聚合分析，41 篇版）

### 5.1 方法类型分布

| 底层算法 | 论文数 | 说明 |
|---------|:-----:|------|
| GRPO 变体 (token-level) | 16 | 主流 |
| GRPO 变体 (sequence-level) | 2 | GSPO, Kimi |
| GRPO 变体 (subsentence / macro-action / soft-gate) | 4 | SSPO, MA-RLHF, SAPO, ASPO |
| PPO 变体 (critic-based) | 5 | VAPO, ORZ, VinePPO, RTO, MA-RLHF |
| critic ensemble (反转) | 1 | AsyPPO |
| REINFORCE 家族 (leave-one-out / global norm) | 3 | RLOO, REINFORCE++, Tongyi DR |
| Reward model 论文 (非 RL 算法) | 6 | Math-Shepherd, OmegaPRM, PAV, Implicit PRM, Qwen2.5-Math-PRM, RM-R1 |
| Tech report (多框架并行) | 5 | DeepSeek-R1, Kimi, Seed1.5-Thinking, DeepSeek-V3.2, DeepSeekMath-V2 |
| Enhancement / infra 层 | 5 | Reinforce-Ada, BroRL, ROLL Flash, R3, Stabilizing RL |
| Theory 重构 | 3 | It Takes Two, OPO, Stabilizing RL (兼) |

### 5.2 Venue 分布（41 篇）

| Tier | 论文数 | 论文 |
|------|:-----:|------|
| tier_1 (Nature) | 1 | DeepSeek-R1 |
| tier_2 (ICLR / ICML / COLM / NeurIPS / ACL) | 7 | VinePPO, Dr. GRPO, SimpleRL-Zoo, RTO (ICML 2025 Spotlight), Math-Shepherd (ACL 2024), RLOO (ACL 2024), MA-RLHF (ICLR 2025), PAV (ICLR 2025), Implicit PRM (ICML 2025) |
| tier_4 (arXiv only) | 33 | 其余 33 篇 |

**观察**: tier_4 arXiv 占 **80%**（33/41）——比 v1 的 73% 更高。2025 下半年的论文多数未及顶会 review cycle。

### 5.3 代码开源率

| 状态 | 数量 | 备注 |
|------|:---:|------|
| 完整开源 | 30 | 多数 GRPO 变体 + 工业 tech report (除 Kimi) |
| 部分开源 | 3 | Kimi k1.5, 部分 agentic 论文 |
| 未披露 | 8 | Revisiting Entropy, GTPO, Stabilizing RL, ASPO, SSPO, BroRL 等 2025 Q4 新论文（abstract 未披露） |

### 5.4 团队地域分布

| 区域 | 论文数 | 代表团队 |
|------|:-----:|---------|
| 中国 | 32+ | DeepSeek, ByteDance Seed, Qwen/Alibaba, Moonshot, StepFun, Tsinghua C3I, Baichuan, HKUST-NLP, Sea AI Lab, Xiaomi, Tongyi, Archer Team, PKU, Huawei Noah |
| 北美 / 欧洲学术 | 6 | McGill NLP, Mila, CMU, Microsoft Research, Cohere, OpenRLHF |
| 北美工业 | 3 | Google DeepMind (OmegaPRM, PAV), NVIDIA (BroRL, Nemotron refs) |

**观察**: 中国主导更显著（v1 的 12/15 → v2 的 32+/41）。NVIDIA / DeepMind 在 2024 年有 PRM 贡献，但 2025 年 GRPO 变体层面贡献有限。

### 5.5 定量趋势（AIME 2024 进化）

```
2024-02  DeepSeekMath-7B:              ~20%     (learned ORM GRPO)
2025-01  DeepSeek-R1 (V3 base):        79.8%   Pass@1
2025-03  Dr. GRPO (Qwen2.5-Math-7B):   43.3%   Pass@1     (减法路线)
2025-03  DAPO (Qwen2.5-32B):           50      Avg@32     (4-trick)
2025-04  VAPO (Qwen2.5-32B):           60.4    Pass@32    (critic)
2025-04  Seed1.5-Thinking (200B MoE):  86.7    Pass@1     (工业 SOTA)
2025-08  GTPO (Qwen2.5-32B):           68.91   Pass@32    (entropy)
2025-10  Tongyi DR (30B MoE):          ~80     Pass@1     (agentic)
2025-12  DeepSeek-V3.2 (685B):         AIME25 93.1      
```

---

## 6. 研究空白与机会（41 篇后的更新）

### 6.1 已被部分填补 (v2 相对 v1)

| v1 中的空白 | v2 覆盖情况 |
|------------|-----------|
| Long context (128k+) RL scaling | ✅ DeepSeek-V3.2 / Seed1.5-Thinking 部分覆盖 |
| MoE 模型 RL | ✅ GSPO / SAPO / R3 / Stabilizing RL 4 篇深度覆盖 |
| GRPO 家族历史前置缺失 | ✅ RLOO / Math-Shepherd / PAV / Implicit PRM / OmegaPRM 5 篇补齐 |
| DPO ↔ PPO 混合 loss | ✅ RTO / It Takes Two 覆盖 |
| Adaptive sampling 升级 | ✅ Reinforce-Ada / BroRL 2 篇 |
| Agentic RL | ✅ Tongyi DR / DeepSeek-V3.2 / ROLL Flash 覆盖 |
| Critic 反转路线 | ✅ AsyPPO / GRPO-λ 两篇独立质疑 critic-free 共识 |
| GRPO 理论基础 | 🟡 It Takes Two + OPO + Stabilizing RL 初步 (收敛性证明仍缺) |

### 6.2 仍未解决的空白

1. **Trick 之间的 joint ablation**（仍然）— 所有 ablation 都是 one-at-a-time，没有 2^k 全因子实验。
2. **Base model 家族差异的根源**：非 Qwen 家族的 zero RL 效果较弱原因仍不明（SimpleRL-Zoo 诊断，但未解决）。
3. **Reward hacking 的对抗鲁棒性**：PRIME / Implicit PRM / DeepSeekMath-V2 generator-verifier 范式的 adversarial robustness 未测。
4. **Safety regression**：所有 41 篇都只测数学/代码/agentic 能力，未测 safety benchmark 是否退化。
5. **多语言 reasoning**：所有 benchmark 英文；中文只 DeepSeek/Qwen 小范围报告。
6. **Compute-optimal scaling law**：没有论文画出固定 compute 下各 trick 的 pareto frontier。
7. **Training-time safety / calibration**：Revisiting Entropy 初步分析 entropy 与 calibration 相关性，但缺系统评估。
8. **真实 interactive environment**：tool use / agentic 已开始，但 robotic / game / web 等 long-horizon 交互场景尚未被充分 RL 训练。
9. **跨论文对齐的 universal benchmark**：无社区级 framework（类似 HELM-RL）让所有论文用统一 base model + eval protocol 比较。

### 6.3 方法族之间的新空白组合

| 空白组合 | 两个源方法 |
|----------|-----------|
| 2-GRPO + Clip-Higher + Dynamic Sampling | It Takes Two + DAPO |
| AsyPPO mini-critics + GRPO-λ TD-λ | 两种 credit assignment 方案 |
| DeepSeekMath-V2 generator-verifier + GSPO sequence-level | iterative verifier + MoE ratio |
| Reinforce-Ada + BroRL | adaptive (精细) + scale (暴力) 两种采样路线 |
| Revisiting Entropy + GTPO reward shaping | entropy collapse 诊断 + entropy-aware reward |
| RLOO advantage + GSPO sequence ratio | 两种 sequence-level 方案 |
| SSPO subsentence + MA-RLHF macro-action | 两种中间粒度 |
| Tongyi DR agentic GRPO + DeepSeek-V3.2 scalable RL | 两种 long-horizon 工业实践 |

---

## 7. 推荐精读列表（v2 扩展版）

### Tier S（必读，7 篇）
1. **DeepSeek-R1** (2501.12948, Nature 2025) — 整个生态起点
2. **DAPO** (2503.14476) — 业界 baseline
3. **Dr. GRPO** (2503.20783, COLM 2025) — 偏置诊断
4. **GSPO** (2507.18071, Qwen) — MoE 标准，Qwen3 算法
5. **LitePPO / Part I: Tricks or Traps** (2508.08221) — 系统 ablation
6. **VAPO** (2504.05118) — critic 回归
7. **DeepSeek-V3.2** (2512.02556) — 2025-12 最新工业实践

### Tier A（强烈推荐，8 篇，原 S/A 基础上 +4）
8. **DeepSeekMath (GRPO 原始)** (2402.03300) — 历史锚点
9. **RLOO / Back to Basics** (2402.14740, ACL 2024) — **新：critic-free 根源**
10. **Seed1.5-Thinking** (2504.13914) — **新：VAPO + DAPO 工业对照**
11. **DeepSeekMath-V2** (2511.22570) — **新：generator-verifier 新范式**
12. **It Takes Two / GRPO ≡ DPO** (2510.00977) — **新：2-GRPO 理论**
13. **AsyPPO** (2510.01656) — **新：critic 反转代表**
14. **Stabilizing RL (GSPO Part II)** (2512.01374) — **新：GSPO 理论框架**
15. **PRIME + Implicit PRM** (2502.01456 + 2412.01981) — **新：隐式 PRM 完整理论**

### Tier B（按需读，15 篇）
16. **VinePPO** (2410.01679, ICML 2025) — MC vine
17. **ORZ** (2503.24290) — vanilla PPO 全栈开源
18. **SimpleRL-Zoo** (2503.18892, COLM 2025) — 跨 10 base model
19. **Kimi k1.5** (2501.12599) — online mirror descent
20. **DCPO** (2509.02333) — 动态 clipping
21. **GTPO/GRPO-S** (2508.04349) — entropy-aware
22. **SAPO** (2511.20347) — Qwen GSPO 软化, Qwen3-VL
23. **R3 Routing Replay** (2510.11370) — MoE RL router 对齐
24. **GRPO-λ** (2510.00194) — TD-λ critic-free
25. **OPO** (2505.23585) — 最优 baseline 理论
26. **MA-RLHF** (2410.02743, ICLR 2025) — macro action
27. **Reinforce-Ada** (2510.04996) — successive elimination
28. **Tongyi DeepResearch** (2510.24701) — agentic GRPO
29. **Math-Shepherd + OmegaPRM + Qwen2.5-Math-PRM** (2312.08935 + 2406.06592 + 2501.07301) — PRM 三段论（三选一精读 Qwen2.5-Math-PRM）
30. **PAV / Rewarding Progress** (2410.08146, ICLR 2025) — process reward 理论

### Tier C（选读，11 篇）
31. REINFORCE++
32. SSPO
33. Revisiting Entropy
34. BroRL
35. ASPO
36. ROLL Flash Part II
37. RTO (DPO Meets PPO)
38. RM-R1
39. OmegaPRM
40. Math-Shepherd
41. Implicit PRM (已在 Tier A 中与 PRIME 合并)

---

## 8. 路线选择建议（给不同读者）

### RL 算法研究者
**2025 必读路线**：DeepSeekMath (历史) → DAPO / Dr. GRPO / LitePPO (主流三路线) → VAPO / ORZ / AsyPPO (critic 辩论) → GSPO + SAPO + Stabilizing RL (MoE 深挖) → It Takes Two / OPO (理论重构)
**follow-up 实验建议**：
- 独立复现 DAPO vs LitePPO on Clip-Higher 矛盾
- 2-GRPO × DAPO 4-trick joint ablation
- AsyPPO mini-critic ensemble on 32B MoE
- 多个 base model 下 KL β=0 vs unbiased KL 对比

### LLM 工程师
**开箱配方**：
- 小规模 (7B-8B) + 快速迭代 → LitePPO (ROLL) 或 Dr. GRPO
- 大规模 (32B+) dense → VAPO 或 DAPO + LitePPO hybrid
- MoE (Qwen3 / DeepSeek-V3) → GSPO + R3 + Stabilizing RL 框架
- 训练效率最优 → DCPO (2× DAPO) 或 ORZ (1/10 R1-Zero 步数)
- Agentic → Tongyi DeepResearch 配方 或 DeepSeek-V3.2 agentic stage
- 追求极致 SOTA (不在意成本) → Seed1.5-Thinking 风格 VAPO+DAPO 双路

### 学生 / 新手
**建议路径**（按难度递增）：
1. DeepSeekMath (GRPO 起源) + RLOO (critic-free 根源) — 理解为什么不要 critic
2. DeepSeek-R1 — 理解为什么 rule-based reward 胜 learned RM
3. Dr. GRPO — 理解 GRPO 的具体 bias
4. DAPO — 理解 trick 堆叠
5. LitePPO — 理解 trick 反思与最简组合
6. GSPO — 理解 MoE 的特殊性
7. VAPO + AsyPPO — 理解 critic 反辩
8. It Takes Two + OPO — 理解 GRPO 的理论本质

---

## 9. 总结

从 v1（15 篇）到 v2（41 篇），本研究完成了 **三个重要扩展**：

1. **补齐历史锚点**（+8 篇）：RLOO / Math-Shepherd / OmegaPRM / PAV / Implicit PRM / Qwen2.5-Math-PRM / RTO / MA-RLHF 为 GRPO 家族提供了完整的 2024 年前置文献，解释了 "为什么 GRPO 选 critic-free"、"为什么 R1 不用 PRM"、"为什么 implicit reward 等价于 PRM" 等基础问题。

2. **追加 2025 Q4 最新进展**（+15 篇）：2025-10 至 2025-12 是 GRPO 研究最密集的 3 个月，产生了 **理论重构 (It Takes Two / OPO / Stabilizing RL)**、**critic 反转 (AsyPPO / GRPO-λ)**、**MoE RL 稳定性 (R3 / Stabilizing RL / SAPO)**、**新 IS 粒度 (SSPO / ASPO / SAPO / MA-RLHF)**、**采样 scale (Reinforce-Ada / BroRL)**、**系统加速 (ROLL Flash)** 六大新主题。

3. **补齐大规模工业技术报告**（+4 篇）：Seed1.5-Thinking / DeepSeekMath-V2 / DeepSeek-V3.2 / Tongyi DeepResearch 揭示了 2025 年工业 RL scaling 的实际路径，特别是 **DeepSeek 从 R1 → DeepSeekMath-V2 → V3.2 的三部曲** 与 **Qwen 从 GSPO → SAPO → Stabilizing RL 的理论完善**。

**三条主线的 2025 年总结**：
- **加法路线** (DAPO / VAPO / DCPO / GTPO) 仍在主流地位，但 LitePPO / It Takes Two / OPO 从不同角度质疑"堆叠"假设
- **减法路线** (Dr. GRPO / LitePPO / ORZ / It Takes Two) 从 2-GRPO 到 optimal baseline 进入"理论最简"阶段
- **critic 路线** (VAPO / ORZ / MA-RLHF / AsyPPO / GRPO-λ) 从 "value 已死" 反转到 "lightweight value 仍有价值"

**下一步最有价值的研究方向**：
1. 解决 DAPO vs LitePPO 在 Clip-Higher 上的矛盾（第三方独立复现）
2. Joint ablation of DAPO 4 tricks + 2-GRPO + GSPO sequence ratio
3. AsyPPO mini-critics 在 32B+ MoE 上的扩展
4. DeepSeekMath-V2 generator-verifier 范式的社区级开源复现
5. 2026 年社区建立 universal benchmark (HELM-RL 风格) 使所有 GRPO 变体可对齐比较

---

*本报告基于 41 篇论文的结构化抽取与聚合分析，所有定量数字标注了原文 Table/Figure 来源（见各 JSON 的 `_evidence` 字段）。*
*v2 版本为 refine 后的全量；原 15 篇版本见 [landscape.md](landscape.md)。*
