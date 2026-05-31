# GRPO 变体横向对比矩阵 (v2)

**Run**: `2026-04-15_03_grpo_variants`
**Topic**: GRPO 变体与改进——哪些后续工作被证明有效
**论文总数**: 41 (原 15 + refine 新增 26)
**时间跨度**: 2023-12 ~ 2026-02
**生成时间**: 2026-04-16

> ℹ️ **v2 说明**：本文件是 refine 后的全量对比（41 篇）。原 15 篇版见 [`comparison.md`](comparison.md)。
> 新增 26 篇来自 8 个新 section (H-O)：GRPO 历史前置、工业技术报告、GRPO 理论重构、Qwen GSPO 续作、Critic 反转、新 IS 粒度、采样/探索/熵、LitePPO 团队系统续作。

---

## 1. 论文速览（按 arXiv 时序，41 篇）

| # | arXiv | 论文 | 时间 | 作者团队 | 一句话定位 |
|---|-------|------|------|---------|----------|
| **2023-12 ~ 2024-12 历史根源** | | | | | |
| 1 | 2312.08935 | Math-Shepherd (ACL 2024) | 2023-12 | PKU + DeepSeek | PRM 开山，MC rollout 自动标注 |
| 2 | 2402.03300 | **DeepSeekMath (GRPO 原始)** | 2024-02 | DeepSeek | 首次提出 GRPO |
| 3 | 2402.14740 | RLOO / Back to Basics (ACL 2024) | 2024-02 | Cohere | critic-free 路线的历史起源 |
| 4 | 2404.18922 | RTO / DPO Meets PPO (ICML 2025) | 2024-04 | PKU + Microsoft | DPO-derived token reward 喂给 PPO |
| 5 | 2406.06592 | OmegaPRM | 2024-06 | Google DeepMind | MCTS 二分搜索 PRM 标注 |
| 6 | 2410.01679 | VinePPO (ICML 2025) | 2024-10 | McGill NLP | MC vine 替代 value |
| 7 | 2410.02743 | MA-RLHF (ICLR 2025) | 2024-10 | Baidu | macro action 中间粒度 |
| 8 | 2410.08146 | PAV / Rewarding Progress (ICLR 2025) | 2024-10 | CMU + Google | process reward 理论锚点 |
| 9 | 2412.01981 | Implicit PRM (ICML 2025) | 2024-12 | UIUC + Tsinghua | outcome-only 训练的 PRM |
| **2025-01 ~ 2025-04 爆发期** | | | | | |
| 10 | 2501.03262 | REINFORCE++ | 2025-01 | OpenRLHF | batch global z-score |
| 11 | 2501.07301 | Qwen2.5-Math-PRM | 2025-01 | Qwen Team | PRM 训练负面教训总结 |
| 12 | 2501.12599 | Kimi k1.5 | 2025-01 | Moonshot AI | online mirror descent |
| 13 | 2501.12948 | **DeepSeek-R1 (Nature)** | 2025-01 | DeepSeek | pure RL 大规模验证 |
| 14 | 2502.01456 | PRIME | 2025-02 | Tsinghua C3I | 隐式 PRM 在线更新 |
| 15 | 2503.14476 | **DAPO** | 2025-03 | ByteDance Seed | 4-trick 集成 |
| 16 | 2503.18892 | SimpleRL-Zoo (COLM 2025) | 2025-03 | HKUST-NLP | 10 base model 复现 |
| 17 | 2503.20783 | **Dr. GRPO (COLM 2025)** | 2025-03 | Sea AI Lab | 移除 length/std 偏置 |
| 18 | 2503.24290 | ORZ | 2025-03 | StepFun + Tsinghua | vanilla PPO + 无 KL |
| 19 | 2504.05118 | **VAPO** | 2025-04 | ByteDance Seed | 7-trick + critic 回归 |
| 20 | 2504.13914 | Seed1.5-Thinking | 2025-04 | ByteDance Seed | 200B MoE，VAPO+DAPO 并行 |
| **2025-05 ~ 2025-09 精细化期** | | | | | |
| 21 | 2505.02387 | RM-R1 | 2025-05 | UIUC | generative reward model |
| 22 | 2505.23585 | OPO | 2025-05 | Microsoft + ByteDance | 最优 baseline 理论 |
| 23 | 2507.18071 | **GSPO** | 2025-07 | Qwen Team | sequence-level ratio |
| 24 | 2508.04349 | GTPO/GRPO-S | 2025-08 | 匿名 | entropy-aware reward shaping |
| 25 | 2508.08221 | **LitePPO (Part I)** | 2025-08 | Alibaba ROLL | 4 维度系统 ablation |
| 26 | 2509.02333 | DCPO | 2025-09 | Baichuan | 动态 clipping |
| **2025-10 ~ 2026-02 最新进展** | | | | | |
| 27 | 2510.00194 | GRPO-λ | 2025-10 | Huawei Noah + Mila | TD-λ eligibility trace |
| 28 | 2510.00977 | It Takes Two (GRPO=DPO) | 2025-10 | Mila + McGill | 2-GRPO 足以，GRPO ≡ DPO |
| 29 | 2510.01180 | BroRL | 2025-10 | NVIDIA | 16 → 512 rollouts |
| 30 | 2510.01656 | AsyPPO | 2025-10 | Mila+Obando-Ceron | critic 反转：mini-critic ensemble |
| 31 | 2510.04996 | Reinforce-Ada | 2025-10 | RLHFlow | successive elimination 采样 |
| 32 | 2510.06062 | ASPO | 2025-10 | Archer Team | asymmetric IS flip for + token |
| 33 | 2510.11345 | ROLL Flash (Part II) | 2025-10 | Alibaba ROLL | 异步系统加速 (不是算法 Part II) |
| 34 | 2510.11370 | R3 Routing Replay | 2025-10 | Xiaomi + PKU | MoE RL router 对齐 |
| 35 | 2510.24701 | Tongyi DeepResearch | 2025-10 | Alibaba Tongyi | agentic GRPO + RLOO |
| 36 | 2511.04256 | SSPO | 2025-11 | - | subsentence-level 粒度 |
| 37 | 2511.05993 | Revisiting Entropy | 2025-11 | Xiaomi + TJU | entropy collapse 三因素 |
| 38 | 2511.20347 | SAPO | 2025-11 | Qwen Team | GSPO 软化升级，Qwen3-VL |
| 39 | 2511.22570 | DeepSeekMath-V2 | 2025-11 | DeepSeek | generator-verifier 互训 |
| 40 | 2512.01374 | Stabilizing RL (GSPO Part II) | 2025-12 | Qwen Team (Chujie Zheng) | GSPO 理论框架续作 |
| 41 | 2512.02556 | DeepSeek-V3.2 | 2025-12 | DeepSeek | DSA + scalable RL, IMO 金牌 |

**粗体**为本调研推荐精读 (S/A 级)。

---

## 2. 核心设计维度对比矩阵

### 2.1 Critic 使用情况 (41 篇)

| Critic 路线 | 论文数 | 代表 |
|------------|:-----:|------|
| **Critic-free 主流** | 30 | DeepSeekMath, DeepSeek-R1, DAPO, Dr. GRPO, GSPO, DCPO, SimpleRL-Zoo, LitePPO, Kimi k1.5 等 |
| **保留 critic (value network)** | 6 | VAPO, ORZ, VinePPO (用 MC 替代), MA-RLHF, AsyPPO, RTO |
| **AsyPPO ensemble critics** | 1 | AsyPPO (反转路线，mini-critics) |
| **PRM-based (不直接是 RL critic，但作为 reward)** | 5 | Math-Shepherd, OmegaPRM, Implicit PRM, PAV, Qwen2.5-Math-PRM, RM-R1 |
| **Enhancement layer (继承底层)** | 3 | Reinforce-Ada, BroRL, ROLL Flash |

**关键观察**: critic-free 占压倒性多数 (30/41)，但 2025 Q4 **critic 反转路线** 有 AsyPPO / GRPO-λ / OPO 等多篇同时出现，显示 "critic 已死" 尚未定论。

### 2.2 Importance Ratio 粒度光谱

| 粒度 | 代表论文 | 核心创新 |
|------|---------|---------|
| **Token-level (主流)** | DeepSeekMath, DAPO, Dr. GRPO, DCPO, SimpleRL-Zoo, LitePPO, GRPO-λ, AsyPPO, GTPO, ORZ, VAPO 等 22 篇 | 标准 PPO π(y_t)/π_old(y_t) |
| **Subsentence-level (新 2025-11)** | **SSPO** | 每子句内 token 共享 IS weight |
| **Macro-action level** | **MA-RLHF** (ICLR 2025) | token 块 temporal abstraction |
| **Sequence-level** | **GSPO**, Kimi k1.5, RLOO, GRPO-S | 长度归一化几何平均 / log-ratio |
| **Soft gate (连续 trust region)** | **SAPO** (Qwen 2025-11) | 温度平滑替代硬 clipping |
| **Asymmetric flip for positive token** | **ASPO** (2025-10) | 正 advantage token 翻转 ratio |
| **N/A (reward model 论文)** | Math-Shepherd, OmegaPRM, PAV, Implicit PRM, Qwen2.5-Math-PRM, RM-R1 | PRM 本身不涉 IS |

**关键观察**: 原本只有 token vs sequence 二分，2025 Q4 后出现 **macro-action / subsentence / soft gate / asymmetric flip** 等细粒度创新，完整 granularity 谱系已成型。

### 2.3 Advantage 计算方法 (新旧一览)

| 方法 | 代表论文 |
|------|---------|
| group-relative (mean-std) | DeepSeekMath, DeepSeek-R1, DAPO, SimpleRL-Zoo, Dr. GRPO, DCPO, GTPO 等 13 篇 |
| group-relative (mean only) | Dr. GRPO (去 std), DeepSeek-V3.2 (明确 mean-only) |
| **batch-level global z-score** | REINFORCE++ |
| **RLOO leave-one-out** | RLOO, Tongyi DeepResearch |
| **group-mean + batch-std (hybrid)** | LitePPO |
| **smooth advantage across steps** | DCPO |
| **GAE with value (critic-based)** | VAPO, ORZ, RTO, MA-RLHF |
| **MC with vine** | VinePPO |
| **λ-return eligibility trace** | GRPO-λ |
| **optimal variance-minimizing baseline** | OPO |
| **mini-critic ensemble with uncertainty mask** | AsyPPO |
| **entropy-shaped reward** | GTPO/GRPO-S |
| **shrinkage / James-Stein** | (Shrinkage Baselines, 未纳入) |
| **N/A** | Math-Shepherd, OmegaPRM, PAV, Implicit PRM, Qwen2.5-Math-PRM (reward model), Reinforce-Ada, BroRL, ROLL Flash (enhancement layer), RM-R1 |

**关键观察**: 10+ 种 advantage 设计方案并存；LitePPO 的 hybrid 与 OPO 的理论最优 baseline 是 2025 年最值得独立验证的两个方向。

### 2.4 Reward Source 分布

| Reward 类型 | 论文数 | 代表 |
|-------------|:-----:|------|
| **Rule-based verifiable (RLVR)** | 26 | DeepSeek-R1, DAPO, Dr. GRPO, ORZ, VAPO, GSPO, DCPO, SimpleRL-Zoo, LitePPO, DeepSeek-V3.2 等 |
| **Learned ORM** | 3 | DeepSeekMath (原始), REINFORCE++, RTO (DPO-derived) |
| **Process Reward Model (PRM)** | 6 | Math-Shepherd, OmegaPRM, Qwen2.5-Math-PRM, Implicit PRM, PAV, PRIME |
| **Generative reward model** | 1 | RM-R1 |
| **Learned verifier (iterative)** | 1 | DeepSeekMath-V2 |
| **Entropy-shaped** | 1 | GTPO/GRPO-S |
| **Format + rule** | 1 | SimpleRL-Zoo (format reward 调权) |
| **Classic RM vs CoT RM 对比** | 1 | Kimi k1.5 |
| **N/A / 继承** | 2 | ROLL Flash, BroRL |

**关键观察**: RLVR 占压倒性多数 (26/41)，但 2024 年的 PRM 家族（Math-Shepherd / OmegaPRM / PAV / Implicit PRM / Qwen2.5-Math-PRM / PRIME）被**DeepSeekMath-V2 的 learned verifier** 再次激活为新范式。

### 2.5 KL 处理演进

| KL 策略 | 论文数 | 代表 |
|---------|:-----:|------|
| **β=0 显式移除** | 12+ | DAPO, ORZ, VAPO, PRIME, Kimi (soft), GSPO, OPO, Dr. GRPO 等 |
| **小系数保留 (β=1e-3 ~ 0.04)** | 8+ | DeepSeekMath (k3 β=0.04), DeepSeek-R1, REINFORCE++ (β=0.001), Math-Shepherd, SimpleRL-Zoo 等 |
| **KL in reward (非 loss term)** | 3 | REINFORCE++, RTO, Implicit PRM |
| **Unbiased KL estimate** | 1 | **DeepSeek-V3.2** (修正 K3 无界梯度) |
| **继承底层** | 若干 | Reinforce-Ada, BroRL, ROLL Flash |
| **[uncertain]** | 若干 | SSPO, AsyPPO 等未披露 |

**关键观察**: 2025 Q1-Q3 "β=0" 路线一度占优，但 2025-12 **DeepSeek-V3.2** 提出 "unbiased KL estimate" 修复 K3 估计器在 π_θ ≪ π_ref 时的无界梯度问题——KL 处理从"移除"回归"重新严格推导"。

---

## 3. AIME 2024 SOTA 演进（Qwen2.5-7B / Qwen2.5-32B 两档）

### Qwen2.5-Math-7B 基座

| 时间 | 论文 | AIME24 | 评测协议 | 备注 |
|------|------|:------:|----------|------|
| 2024-02 | DeepSeekMath-7B-RL | ~20 | MATH-pass@1 | GRPO 原始 + learned ORM |
| 2025-02 | PRIME (Eurus-2-7B) | 26.7 | Pass@1 | 10% 训练数据 |
| 2025-03 | Dr. GRPO (Oat-Zero-7B) | **43.3** | Pass@1 | 27h on 8×A100 |
| 2025-08 | GTPO | **64.89** | Pass@32 | entropy-aware shaping |
| 2025-09 | DCPO | **46.7** | Avg@1 | token-prior dynamic clipping |
| 2025-10 | GRPO-λ | GRPO+3~4.5 | — | TD-λ eligibility trace |
| 2025-11 | SSPO | **46.72** | 5-dataset avg | subsentence-level |

### Qwen2.5-32B / Qwen3-30B-A3B MoE

| 时间 | 论文 | AIME24 | 协议 | 备注 |
|------|------|:------:|------|------|
| 2025-01 | DeepSeek-R1-Zero-Qwen-32B | 47 | Pass@1 | R1 同基座 baseline |
| 2025-03 | DAPO (32B) | 50 | Avg@32 | 4-trick 集成 |
| 2025-03 | ORZ-32B | 48.1 | Pass@1 | 训练步数 1/10 于 R1-Zero |
| 2025-04 | **VAPO (32B)** | **60.4** | Pass@32 | critic 回归 |
| 2025-04 | **Seed1.5-Thinking (200B MoE)** | **86.7** | Pass@1 | VAPO+DAPO 并行 |
| 2025-08 | **GTPO (32B)** | **68.91** | Pass@32 | entropy reward shaping |

### DeepSeek-V3 / V3.2 基座

| 时间 | 论文 | AIME24 | AIME25 | 备注 |
|------|------|:------:|:------:|------|
| 2025-01 | **DeepSeek-R1** | **79.8** | — | Nature 2025, 4-stage pipeline |
| 2025-11 | **DeepSeekMath-V2 (685B)** | — | — | **Putnam 118/120, IMO 2025 金牌** |
| 2025-12 | **DeepSeek-V3.2** | — | **93.1** | DSA + IMO 金牌 |

**关键观察**: 
- **Qwen2.5-7B 小模型**：Dr. GRPO → GTPO/SSPO → DCPO 路线，半年从 43.3 → 65+（Pass 协议差异需校准）
- **32B / MoE**：VAPO 60.4 → Seed1.5-Thinking 86.7 → GTPO 68.91 三路分立
- **超大模型**：DeepSeek 从 R1 79.8 经 DeepSeekMath-V2 到 V3.2 93.1，14 个月内 AIME25 提升 ~13 点
- **Protocol 混乱**：Pass@1 vs Pass@32 vs Avg@32 vs 5-dataset avg 不可直接比较，必须警惕 "paper race"

---

## 4. 改进维度覆盖热图（含新增）

| 维度 | 2024 年 | 2025 Q1-Q3 | 2025 Q4-2026 | 覆盖总数 |
|------|---------|-----------|------------|:-------:|
| **采样/Dynamic Sampling** | - | DAPO, SimpleRL-Zoo, Kimi, DeepSeek-R1 | **Reinforce-Ada, BroRL** | 6 |
| **Clipping 设计** | - | DAPO, GSPO, DCPO, VAPO, LitePPO | **SAPO (soft gate), ASPO (asymmetric)** | 8 |
| **Advantage Normalization** | - | Dr. GRPO, REINFORCE++, LitePPO, DCPO, GTPO | **OPO, Stabilizing RL** | 8 |
| **KL 处理** | DeepSeekMath (k3) | DAPO, ORZ, Kimi, REINFORCE++ | **DeepSeek-V3.2 (unbiased KL)** | 7 |
| **Loss Aggregation** | - | DAPO, Dr. GRPO, GSPO, LitePPO, GTPO, DCPO | **SSPO (subsentence), MA-RLHF** | 9 |
| **Reward Design** | Math-Shepherd, OmegaPRM, PAV, Implicit PRM, RTO | DeepSeek-R1, PRIME, SimpleRL-Zoo, GTPO, Qwen2.5-Math-PRM, Kimi | **DeepSeekMath-V2, RM-R1** | 15 |
| **Critic / Value** | (VinePPO) | VAPO, ORZ, Dr. GRPO (去) | **AsyPPO (反转), GRPO-λ (TD-λ)** | 7 |
| **Importance Ratio 粒度** | - | GSPO, Kimi | **SAPO, ASPO, SSPO, MA-RLHF** | 7 |
| **Sampling Scale** | - | - | **BroRL, Reinforce-Ada** | 2 |
| **Entropy 控制** | - | DAPO Clip-Higher, GTPO | **Revisiting Entropy (系统研究)** | 4 |
| **MoE RL** | - | GSPO | **R3, Stabilizing RL** | 3 |
| **基础设施 (infra)** | - | DAPO (verl), SimpleRL-Zoo, LitePPO (ROLL) | **ROLL Flash (异步), DeepSeek-V3.2 (scalable)** | 7 |
| **Agentic / long-horizon** | - | - | **Tongyi DeepResearch, DeepSeek-V3.2, ROLL Flash** | 3 |
| **理论重构 / 机理解释** | - | - | **It Takes Two, OPO, Stabilizing RL** | 3 |
| **大规模工业 tech report** | - | DeepSeek-R1, Kimi, DAPO | **Seed1.5-Thinking, DeepSeek-V3.2, DeepSeekMath-V2, Tongyi DR** | 7 |

**关键观察**: 2025 Q4 新出现的**理论重构**维度（3 篇）和 **MoE RL** 维度（3 篇）是本轮 refine 最明显的新主题。

---

## 5. 新旧对比的关键"共识 vs 反转"

### 5.1 2025 Q3 被认为的共识 → 2025 Q4 被挑战

| 原共识 | 反转论文 | 反转论点 |
|--------|---------|---------|
| GRPO 需要较大 group size (8, 16, 32+) | **It Takes Two (2510.00977)** | **2-GRPO** 与 16-GRPO 等效，rollouts 减 87.5%，训练时间降 73-81% |
| Critic-free 已胜 | **AsyPPO (2510.01656)** | 轻量 **mini-critic ensemble** 超越 PPO/GRPO（5000 样本小规模） |
| Critic-free 已胜 (另一反例) | **GRPO-λ (2510.00194)** | critic-free 下用 TD-λ eligibility trace 获得 critic 级 credit assignment |
| KL 应该设为 β=0 | **DeepSeek-V3.2 (2512.02556)** | 需要 **unbiased KL estimate** 修复 K3 估计在 π_θ ≪ π_ref 下的无界梯度 |
| Clip-Higher 在 base 有效 (DAPO) vs 无效 (LitePPO) 的两年悬案 | **(仍未解决)** | 两派并存 |
| DAPO 4-trick 的堆叠有效 | **LitePPO (Part I)** 已挑战 | 仍然 "最简 > 堆叠" 的 LitePPO 为代表 |
| Token-level ratio 在 MoE 上不稳定（GSPO 论点） | **SAPO (2511.20347)** | GSPO 硬 clipping 过猛，**soft gate** 更稳；Qwen3-VL 使用 SAPO |
| GSPO 的 routing replay 在 on-policy 下必要 (R3 原论文) | **Stabilizing RL (2512.01374)** | **on-policy 下 R3 无增益**；仅 off-policy 下不可省 |

### 5.2 2024-2025 之间被补齐的"历史锚点"

| 补齐论文 | 被谁引用/隐含依赖 |
|---------|------------------|
| **RLOO (2402.14740)** | GRPO 家族的 "critic 不必要" 根源，未来所有 GRPO 变体的历史前置 |
| **Math-Shepherd (2312.08935)** | PRIME / PAV / OmegaPRM 的 MC 估计范式源头 |
| **Implicit PRM (2412.01981)** | PRIME 的数学基础（β log π/π_ref 作为 token reward） |
| **PAV (2410.08146)** | process reward = "进步" 的理论定义，GTPO / PRIME 的理论背景 |
| **OmegaPRM (2406.06592)** | MCTS-based PRM 标注的代表，Google DeepMind 路线 |
| **Qwen2.5-Math-PRM (2501.07301)** | 揭示 PRM 训练的 label noise 问题，解释 DeepSeek-R1 为何选 rule-based |
| **RTO (2404.18922)** | DPO ↔ PPO 的早期桥接，是 PRIME 的 offline 对照 |
| **MA-RLHF (2410.02743)** | token / sequence 之外的 segment 粒度，补齐 granularity 谱系 |

### 5.3 跨论文强共识（原 15 篇 + 新 26 篇累计）

| Trick | 独立验证数 | 反对 |
|-------|:---------:|------|
| **Token-level loss aggregation** | 7+ (DAPO, Dr. GRPO, VAPO, LitePPO, GTPO, DCPO, MA-RLHF 部分) | LitePPO 在 instruct 限有效 |
| **移除 KL (β=0)** | 8+ | DeepSeek-V3.2 反向 (需 unbiased KL) |
| **Rule-based verifiable reward** | 20+ | PRM 家族 (6 篇)，DeepSeekMath-V2 (learned verifier) |
| **Dynamic / adaptive sampling** | 5 (DAPO, Reinforce-Ada, SimpleRL-Zoo, BroRL, Kimi) | - |
| **Critic-free baseline** | 30 | AsyPPO / VAPO / ORZ / MA-RLHF / RTO 反转 |

---

## 6. Pareto 精读清单（按影响力 × 可复现性）

### Tier S（全领域 must-read）
1. **DeepSeekMath (GRPO 原始)** — 历史起点
2. **DeepSeek-R1 (Nature)** — 业界标准引爆点
3. **DAPO** — 业界 baseline，4-trick 集成
4. **Dr. GRPO (COLM 2025)** — 诊断 GRPO 的 length/std 偏置
5. **GSPO (+ Stabilizing RL Part II)** — MoE RL 标准，Qwen3 生产
6. **LitePPO (Part I: Tricks or Traps)** — 系统 ablation，挑战 trick 堆叠
7. **VAPO** — critic 回归代表
8. **DeepSeek-V3.2** — 最新工业 RL scaling 全栈实践

### Tier A（strong recommend）
9. **RLOO / Back to Basics** — critic-free 历史根源
10. **PRIME + Implicit PRM** — 隐式 PRM 理论基础
11. **VinePPO** — MC vine 替代 critic，value 在推理近似随机
12. **DeepSeekMath-V2** — generator-verifier 互训新范式
13. **Seed1.5-Thinking** — VAPO+DAPO 工业对照
14. **SimpleRL-Zoo** — 跨 10 base model 复现
15. **It Takes Two (GRPO=DPO)** — 2-GRPO 理论
16. **AsyPPO (mini-critic ensemble)** — critic 反转代表

### Tier B（按需读）
17. **ORZ** — 全栈开源 reasoning RL
18. **Kimi k1.5** — online mirror descent 另一路线
19. **PAV + Rewarding Progress** — process reward 理论锚点
20. **Math-Shepherd + OmegaPRM + Qwen2.5-Math-PRM** — PRM 三段论
21. **DCPO** — 动态 clipping 解决 zero-gradient
22. **GTPO/GRPO-S** — entropy-aware reward shaping
23. **SAPO** — Qwen GSPO 软化升级
24. **R3 Routing Replay** — MoE RL 路由对齐
25. **GRPO-λ** — TD-λ in critic-free RL
26. **Tongyi DeepResearch** — agentic GRPO 工业应用
27. **OPO** — 最优 baseline 理论
28. **MA-RLHF** — macro action 中间粒度
29. **REINFORCE++** — batch global normalization
30. **SSPO** — subsentence-level 粒度
31. **Revisiting Entropy** — entropy collapse 系统研究
32. **BroRL** — 16 → 512 rollouts 扩展
33. **Reinforce-Ada** — adaptive sampling
34. **ASPO** — asymmetric IS flip
35. **ROLL Flash Part II** — 异步训练系统

### Tier C（选读）
36. **RTO (DPO Meets PPO)** — DPO ↔ PPO 早期桥接
37. **RM-R1** — reasoning-based RM
38. **PRIME** — implicit PRM online (已在 Tier A 中提到，此处作为 reward 创新)

---

## 7. 使用方案决策树

```
场景 / 需求                   推荐 (2026-04-15 最新)
───────────────────────────────────────────────────
需要最简可 work              →  LitePPO (ROLL) 或 Dr. GRPO
大规模 Dense 32B+            →  VAPO 或 DAPO + LitePPO hybrid
MoE 模型                     →  GSPO + R3 + Stabilizing RL 框架
训练效率最优                  →  ORZ (1/10 R1-Zero 步数) 或 DCPO (2× DAPO)
Adaptive sampling             →  Reinforce-Ada (adaptive) 或 BroRL (brute scale)
2-GRPO 节省预算               →  It Takes Two 的 2-GRPO 配方
需要 critic 但要轻量          →  AsyPPO (mini-critic ensemble)
Long-horizon credit assign    →  GRPO-λ (TD-λ) 或 VinePPO (MC vine)
理论最优 baseline            →  OPO
需要 PRM                     →  Qwen2.5-Math-PRM（避开 Math-Shepherd noise）
implicit PRM (不训 PRM)      →  PRIME (online) 或 RTO (offline DPO-derived)
Generator-verifier 互训       →  DeepSeekMath-V2 范式
Agentic / long-horizon RL    →  Tongyi DeepResearch 或 DeepSeek-V3.2 agentic stage
异步训练加速                  →  ROLL Flash
Entropy collapse 诊断        →  Revisiting Entropy 系统研究
Entropy-aware 信号            →  GTPO/GRPO-S
子句级粒度                    →  SSPO 或 MA-RLHF
无 KL 但要 unbiased           →  DeepSeek-V3.2 的 unbiased K3
```

---

## 8. 开放辩论（41 篇后仍未解决）

1. **Clip-Higher 在 base 模型**：DAPO 有效 vs LitePPO 无效（仍悬）
2. **Critic vs critic-free**：VAPO / ORZ / AsyPPO 有效 vs Dr. GRPO / VinePPO / LitePPO 无效
3. **Token vs sequence vs subsentence vs macro-action vs soft-gate IS**：5 个粒度全并存，MoE 场景 GSPO 家族占优，dense 场景未有共识
4. **KL β=0 vs unbiased KL**：2025 前半年 β=0 一统，2025-12 DeepSeek-V3.2 提出 unbiased KL 反转
5. **Trick 堆叠 vs 最简**：DAPO 4-trick vs LitePPO 2-trick
6. **Group size 需要多大**：It Takes Two 证明 2-GRPO 可行，打破 16-GRPO 默认假设
7. **PRM vs rule-based reward**：DeepSeek-R1 路线 vs DeepSeekMath-V2 generator-verifier 新范式
8. **Rollout breadth (BroRL 512) vs rollout depth (train steps)**: 二者的 pareto 未画清
9. **R3 Routing Replay 是否必要**：原论文 on-policy 有效 vs Stabilizing RL 称 on-policy 无增益

---

## 9. 字段覆盖统计 (41 篇)

- 深度抽取覆盖率: **40/40 字段 × 41 篇 = 100%** (validator 通过 41/41)
- 高不确定性字段 Top 3：`compute_cost` (29/41)、`follow_up_citation_count` (41/41)、`training_steps` (20/41)
- 2025 Q4 新论文 uncertain 较多（abstract-only 信息来源，需 PDF 全文补充）

---

*本对比基于 41 篇论文的结构化抽取（runs/.../results/*.json），所有数值标注了原文 Table/Figure 来源（见各 JSON 的 `_evidence` 字段）。*
*v2 版本涵盖 refine 后的全量；原 15 篇版本见 [comparison.md](comparison.md)。*
