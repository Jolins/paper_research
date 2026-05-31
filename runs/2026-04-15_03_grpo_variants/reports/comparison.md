# GRPO 变体横向对比矩阵

**Run**: `2026-04-15_03_grpo_variants`
**Topic**: GRPO 变体与改进——哪些后续工作被证明有效
**论文总数**: 15
**时间跨度**: 2024-02 ~ 2026-02（v6 修订）
**生成时间**: 2026-04-15

---

## 1. 论文速览（按 arXiv 时序）

| # | 论文 | arXiv | 时间 | 作者团队 | 一句话定位 |
|---|------|-------|------|---------|----------|
| 1 | **DeepSeekMath** | 2402.03300 | 2024-02 | DeepSeek | 首次提出 GRPO，移除 critic 用 group-relative mean-std 归一化作 baseline |
| 2 | **VinePPO** | 2410.01679 | 2024-10 | McGill NLP | PPO 变体：value network 在推理任务近似随机，MC vine 估计替代 critic |
| 3 | **REINFORCE++** | 2501.03262 | 2025-01 | OpenRLHF (Jian Hu) | critic-free 全局 advantage 归一化基线，稳定性优于 GRPO |
| 4 | **Kimi k1.5** | 2501.12599 | 2025-01 | Moonshot AI | 不基于 PPO/GRPO，采用 online mirror descent + partial rollouts |
| 5 | **DeepSeek-R1** | 2501.12948 | 2025-01 | DeepSeek | 首次大规模 pure RL + rule-based reward 诱导长 CoT，AIME24 15.6→71.0 |
| 6 | **PRIME** | 2502.01456 | 2025-02 | Tsinghua C3I | 隐式 PRM 在线更新，可接入 GRPO/RLOO/REINFORCE/PPO |
| 7 | **DAPO** | 2503.14476 | 2025-03 | ByteDance Seed + Tsinghua | 4-trick 集大成 (Clip-Higher + Dynamic Sampling + Token-Level Loss + Overlong Shaping) |
| 8 | **SimpleRL-Zoo** | 2503.18892 | 2025-03 | HKUST-NLP | 跨 10 个 base model 复现 zero RL，format reward + difficulty filter 是跨 setup 稳健杠杆 |
| 9 | **Dr. GRPO** | 2503.20783 | 2025-03 | Sea AI Lab | 减法路线：移除 length 归一化与 std 归一化两项偏置 |
| 10 | **ORZ** | 2503.24290 | 2025-03 | StepFun + Tsinghua | vanilla PPO + GAE(λ=1,γ=1) + 无 KL 即可复现 R1-Zero，训练步数仅 1/10 |
| 11 | **VAPO** | 2504.05118 | 2025-04 | ByteDance Seed | 反向路线：7 项技巧证明 value network 对长 CoT 仍有效 |
| 12 | **GSPO** | 2507.18071 | 2025-07 | Qwen Team | sequence-level importance ratio 几何平均，解决 MoE 训练不稳定 |
| 13 | **GTPO/GRPO-S** | 2508.04349 | 2025-08 | 匿名国内团队 | entropy-aware reward shaping，高熵 token 获更大信号 |
| 14 | **LitePPO** | 2508.08221 | 2025-08 | Alibaba ROLL | 系统 ablation 证明"两项最简 trick" 优于堆叠 DAPO |
| 15 | **DCPO** | 2509.02333 | 2025-09 | Baichuan | 动态 clipping 解决 zero-gradient 问题，AIME24 46.7 超 DAPO/GRPO/GSPO |

---

## 2. 核心设计维度对比矩阵

按 GRPO 核心九维（critic / advantage 归一化 / importance ratio / clipping / loss 聚合 / KL / sampling / reward / entropy）展开：

| 论文 | critic | advantage | importance ratio | clipping | loss agg | KL | sampling | reward | 核心差异化 |
|------|:------:|-----------|:----------------:|----------|----------|----|----------|--------|-----------|
| DeepSeekMath | ❌ | group (mean-std) | token | symmetric ε=0.2 | per-sequence-then-mean | KL loss β=0.04 (k3) | vanilla G=64 | **learned ORM** | GRPO 原始设计 |
| DeepSeek-R1 | ❌ | group (mean-std) | token | symmetric | per-sequence | per-token KL | vanilla | **rule-based** | 切换到 verifiable reward，首次大规模诱导 |
| DAPO | ❌ | group (mean-std) | token | **asymmetric (0.2, 0.28)** | **per-token mean** | **β=0** | **dynamic** | rule-based | 4-trick 集成 |
| Dr. GRPO | ❌ | **group (mean only)** | token | symmetric | **token-level (const normalizer)** | per-token KL | vanilla | rule-based | 减法：移除 length/std 归一化 |
| REINFORCE++ | ❌ | **batch (global z-score)** | token | symmetric | per-token | KL in reward β=0.001 | k≥1 (支持 k=1) | rule-based / RM | 全局归一化，两个变体 |
| GSPO | ❌ | group (mean-std) on shaped | **sequence (length-normalized)** | **sequence-level symmetric (ε~3e-4)** | per-sequence-then-group | ∅ | vanilla G=4 | rule-based | sequence 几何平均 importance ratio |
| DCPO | ❌ | group + **smooth across steps** | token | **dynamic (token-prior)** | token-level weighted (OTM) | [依底座] | dynamic | rule-based | 按 token prior 动态调 clip 边界 |
| VAPO | ✅ **(独立 critic)** | **GAE with value** | token | asymmetric | token-level | ∅ | group | rule-based | 7-trick 证明 value 对长 CoT 有效 |
| VinePPO | ❌ (MC vine) | **MC with vine** | token | symmetric | token-level | ∅ | **K=9 on-policy MC rollout** | rule-based | MC re-simulation 替代 value network |
| PRIME | ❌ | RLOO-like baseline | token | symmetric | token-level | β=0 | vanilla | **implicit PRM** (online) | token-level DPO-style reward, PRM 在线更新 |
| Kimi k1.5 | ❌ | relative-entropy regularized | **sequence (log-ratio)** | L2 on log-ratio (非 clip) | sequence-level | soft penalty | **partial rollouts** | Classic RM → CoT RM | online mirror descent 而非 PPO/GRPO |
| ORZ | ✅ **(standard PPO critic)** | **GAE(λ=1,γ=1) with value** | token | symmetric ε=0.2 | per-token | **∅ (强调无 KL)** | vanilla | rule-based | vanilla PPO 证明 R1-Zero 可复现 |
| SimpleRL-Zoo | ❌ | group (mean-std) | token | symmetric | per-sequence | per-token KL | **difficulty-filtered** | rule-based + **format** | 跨 10 base model 复现研究 |
| LitePPO | ❌ | **group-mean + batch-std (hybrid)** | token | symmetric | token-level | [默认] | vanilla | rule-based | 最简组合：混合归一化 + token loss |
| GTPO/GRPO-S | ❌ | group (mean-std) on **shaped** | token (GTPO) / sequence (GRPO-S) | symmetric | token-level / sequence-level | [未讨论] | vanilla G=16 | rule-based + **entropy-aware shaping** | reward 层嵌入 entropy 权重 |

**关键观察**：
- **critic-free 是主流但非共识**：15 篇中 13 篇无 critic；但 VAPO 与 ORZ 都保留 value network 并取得 SOTA，证明 critic vs critic-free 是开放辩论而非已决。
- **importance ratio 粒度分裂**：DeepSeek 一脉 (token) vs GSPO / Kimi (sequence) 是两条路线。
- **KL 处理高度分化**：保留 (DeepSeekMath/R1/REINFORCE++) vs 完全移除 (DAPO/ORZ/VAPO/GSPO/PRIME) 几乎对半分；移除派在 2025 年后占优势。
- **reward source 主流是 rule-based**：仅 DeepSeekMath (原始 learned ORM)、PRIME (implicit PRM) 与 Kimi (Classic/CoT RM 对比) 是例外。

---

## 3. 评估结果对比（AIME 2024 为主）

主要基座分层对比：

### Qwen2.5-7B / Qwen2.5-Math-7B 基座

| 论文 | base | AIME24 | MATH-500 | 备注 |
|------|------|:------:|:--------:|------|
| Dr. GRPO | Qwen2.5-Math-7B | **43.3** | 80.0 | Oat-Zero-7B, 8×A100 27h |
| PRIME | Qwen2.5-Math-7B | 26.7 | 79.2 | Eurus-2-7B-PRIME, 用 10% 训练数据 |
| GTPO | Qwen2.5-7B | **64.89** (Pass@32) | 80.16 | entropy-aware shaping |
| GRPO-S | Qwen2.5-7B | 64.76 (Pass@32) | 80.07 | 序列级 shaping |
| DCPO | Qwen2.5-Math-7B | **46.7** (Avg@1) | — | 超 DAPO/GRPO/GSPO |
| DAPO (@7B reported by GTPO) | Qwen2.5-7B | 54.16 (Pass@32) | 79.25 | - |
| vanilla GRPO (reported by GTPO) | Qwen2.5-7B | 46.01 (Pass@32) | 78.62 | - |

### Qwen2.5-32B / Qwen3 系列基座

| 论文 | base | AIME24 | 备注 |
|------|------|:------:|------|
| VAPO | Qwen2.5-32B | **60.4** (Pass@32) | 7-trick 证明 critic 有效 |
| GTPO | Qwen2.5-32B | **68.91** (Pass@32) | entropy shaping 在大模型更强 |
| GRPO-S | Qwen2.5-32B | 67.19 (Pass@32) | - |
| DAPO | Qwen2.5-32B | 50 (Avg@32) | 4-trick 集成 |
| DeepSeek-R1-Zero-Qwen-32B (baseline) | Qwen2.5-32B | 47 | - |
| ORZ-32B | Qwen2.5-32B | 48.1 (Pass@1) | 训练步数仅 1/10 于 R1-Zero |
| LitePPO | Qwen3-4B/8B | [无表格，学习曲线优于 GRPO/DAPO] | - |

### DeepSeek-V3 / 超大模型

| 论文 | base | AIME24 | 备注 |
|------|------|:------:|------|
| DeepSeek-R1 | DeepSeek-V3-Base (671B MoE / 37B 激活) | **79.8** (Pass@1) / 86.7 (cons@64) | 4-stage pipeline |
| Kimi k1.5 (Long-CoT) | 内部模型 | **77.5** | 128k context |
| Kimi k1.5 (Short-CoT) | 内部模型 | 60.8 | - |

**关键观察**：
- **小模型 SOTA 争夺战**：Qwen2.5-7B 上 Dr. GRPO 43.3 → GTPO 64.89 → DCPO 46.7 (Avg@1 vs Pass@32 不能直比)，2025-03 至 09 半年内 AIME24 提升超 20 绝对点。
- **Pass@1 vs Pass@32 差异显著**：Dr. GRPO/DCPO 报告 Pass@1，GTPO/GRPO-S 报告 Pass@32——横向比较时必须对齐 evaluation protocol。
- **32B 大模型**：VAPO (critic-based) 60.4 与 GTPO (entropy shaping) 68.91 是两个高点，超越 DAPO/R1-Zero baseline 约 10-20 点。
- **训练效率维度**：ORZ 的 1/10 训练步数、DCPO 的 2× 于 DAPO、Dr. GRPO 的 27h/8×A100 是不同维度的效率声明。

---

## 4. 九个改进维度的覆盖热图

| 维度 | 覆盖论文 | 代表方法 |
|------|---------|---------|
| **采样策略** | DAPO, PRIME, SimpleRL-Zoo, Kimi, DCPO, VAPO, ORZ, DeepSeek-R1 | DAPO 动态采样、Kimi partial rollouts、SimpleRL-Zoo difficulty filter |
| **Clipping 策略** | DAPO, DCPO, GSPO, VAPO, LitePPO | DAPO clip-higher、DCPO 动态 clipping、GSPO sequence-level clipping |
| **Advantage 归一化** | Dr. GRPO, REINFORCE++, LitePPO, DCPO, VAPO, GTPO | Dr. GRPO 减 std、REINFORCE++ 全局、LitePPO hybrid |
| **KL 处理** | DAPO (移除), ORZ (强调无), Kimi, REINFORCE++ (β=0.001), DeepSeekMath (k3) | β=0 阵营 vs 小系数保留阵营 |
| **Loss 聚合** | DAPO (token-level), Dr. GRPO (const-norm), GSPO (sequence), LitePPO, VAPO, Kimi, GTPO, DCPO | token-level 派逐渐占上风 |
| **Reward 设计** | DeepSeek-R1 (rule-based), PRIME (implicit PRM), SimpleRL-Zoo (format), GTPO/GRPO-S (entropy shaping), Kimi (Classic vs CoT RM) | rule-based 主流，PRM 小众 |
| **Critic (value net)** | VAPO, ORZ (保留), VinePPO (MC 替代) | 辩论焦点：critic vs critic-free |
| **Importance Ratio 粒度** | GSPO (sequence), Kimi (sequence), DCPO (token-prior), LitePPO (token) | sequence-level 是少数派创新 |
| **基础设施/框架** | DAPO (verl), SimpleRL-Zoo (Ray+vLLM), LitePPO (ROLL), Kimi (partial rollouts), VinePPO (ICML reproducibility) | 基础设施质量正在成为论文主贡献之一 |

---

## 5. 有效 trick 的跨论文共识

按 "被多少篇独立论文 ablation 证实" 排序：

### 强共识（3+ 篇支持）
| Trick | 支持论文 | 反对论文 |
|-------|---------|---------|
| **移除 KL 惩罚 (β=0 或极小)** | DAPO, ORZ, VAPO, PRIME, Kimi (soft), GSPO (省略) | DeepSeekMath (保留 β=0.04) |
| **Token-level loss aggregation** | DAPO, Dr. GRPO, LitePPO (base), VAPO, GTPO, DCPO | LitePPO 观察 instruct 模型收益有限 |
| **Rule-based verifiable reward** | DeepSeek-R1, DAPO, ORZ, Dr. GRPO, VAPO, DCPO, LitePPO, SimpleRL-Zoo, GTPO | DeepSeekMath (用 learned ORM), PRIME (用 implicit PRM) |
| **Dynamic / difficulty filtering** | DAPO (over-sample), SimpleRL-Zoo (offline filter), Kimi (prioritized) | - |

### 中等共识（2 篇支持）
| Trick | 支持论文 | 反对论文 |
|-------|---------|---------|
| **Clip-Higher (asymmetric)** | DAPO, VAPO | **LitePPO (在 base 模型无效/有害)**, Dr. GRPO (未采用) |
| **Critic network** (对长 CoT) | VAPO, ORZ | VinePPO (value 学不动), Dr. GRPO |
| **Overlong Reward Shaping** | DAPO, LitePPO (部分) | LitePPO (20k 阈值递减), SimpleRL-Zoo (未强调) |
| **Sequence-level importance ratio** | GSPO, Kimi, GRPO-S | 多数仍用 token-level |

### 单篇新 trick（待验证）
- **Token-prior dynamic clipping (DCPO)**: 1 篇，待交叉验证
- **Entropy-aware reward shaping (GTPO)**: 1 篇，待交叉验证
- **MC vine estimation (VinePPO)**: 1 篇，已有 2 篇（VAPO/VinePPO）正反辩论
- **Implicit PRM 在线更新 (PRIME)**: 1 篇
- **Online mirror descent (Kimi)**: 1 篇
- **Length-adaptive GAE (VAPO)**: 1 篇
- **Group-mean + batch-std hybrid normalization (LitePPO)**: 1 篇

---

## 6. 明确被证伪或警告的 trick（Negative Results）

| Trick | 被谁 / 在哪些 setup 证伪 | 原因 |
|-------|------------------------|------|
| **Response length 归一化 (1/\|o_i\|)** | Dr. GRPO (§3.1), DAPO (§3.3) | 导致错答越来越长 (length bias) |
| **Std 归一化** | Dr. GRPO (§3.2), LitePPO (easy dataset gradient explosion) | 低方差 group 被过权重；std→0 时梯度爆炸 |
| **硬 overlong truncation penalty** | DAPO (§2.5) | 引入巨大 reward noise |
| **对称 clipping ε=0.2** | DAPO (§3.1) | 抑制 exploration token 提升，entropy collapse |
| **KL penalty** | DAPO, ORZ, VAPO, Kimi | 限制模型向 long-CoT 分布漂移 |
| **Clip-Higher 在 base 模型** | **LitePPO (Figure 15)** | 收益甚微或为负——与 DAPO 结论冲突 |
| **Sample-level loss aggregation** | DAPO, LitePPO (base) | 长样本低质量 pattern 被稀释，无法有效惩罚 |
| **Length growth 作为 aha moment 代理** | SimpleRL-Zoo (§4) | 二者不强相关；长回答常是 repetition |
| **R1 template on Qwen2.5 base** | Dr. GRPO (§3.3) | 破坏预训练能力 before RL reconstructs |
| **PPO value network (在多步推理)** | VinePPO (§7) | 仅略优于随机 baseline，action identification 失败 |
| **Offline PRM** | PRIME (§5.4) | 被 reward hacking；online PRM 准确率反而上升 |
| **Entropy bonus (过大 β_2 > 0.1)** | GTPO (Figure 5) | 偏离主 reward 目标 |
| **Advantage clipping** | ORZ | Ablation 后性能下降 |
| **Format reward 过强** | SimpleRL-Zoo | 压制小模型探索 |

**关键观察**：
- **DAPO 与 LitePPO 对 Clip-Higher 的矛盾结论** 是当前 GRPO 文献最重要的未解问题之一——同一个 trick 在 base 模型上是否有效，两篇独立 ablation 给出相反答案。
- **Length bias 是跨论文共识**：Dr. GRPO 诊断 + DAPO 独立修复，二者机制一致（token-level loss 且去 length 归一化）。
- **PPO value network 的命运**：VinePPO 论证失败、VAPO 论证成功、ORZ 用 vanilla PPO 成功、Dr. GRPO 完全不用——这是 2024-2025 年 GRPO 文献的核心路线辩论。

---

## 7. Pareto 矩阵：效果 × 效率 × 可复现

仅取 AIME24 ≥ 40 的 Qwen2.5-7B 基座方案：

| 方案 | AIME24 (Pass@1) | 训练开销 | 开源完整度 | 推荐场景 |
|------|:---------------:|---------|-----------|---------|
| **Dr. GRPO** | 43.3 | 8×A100 27h | ✅ 完整 | 小规模学术实验，减法路线 |
| **DCPO** | 46.7 | 32×H20 400 步 | ✅ 完整 | 需训练效率，对 DAPO/GSPO 改进 |
| **GTPO (Pass@32)** | 64.89 | 64×GPU 210 步 | ⚠ 代码未披露 | 大 batch 训练，可接受 Pass@32 | 
| **PRIME (Eurus-2)** | 26.7 | — (10% 数据) | ✅ 完整 | 数据稀缺，想用 PRM |

**SOTA 候选 (32B)**：VAPO 60.4 (critic) vs GTPO 68.91 (entropy shaping)——两条路线的顶端。

---

## 8. 结论与使用建议

### 按需求选方案

| 需求 | 首选方案 | 次选 |
|------|---------|------|
| **开箱即用，最简可 work** | LitePPO (ROLL 框架) | Dr. GRPO |
| **大规模训练 (32B+)** | VAPO (critic 路线) 或 DAPO | GTPO |
| **MoE 模型** | GSPO（唯一验证过 MoE 稳定性） | - |
| **训练效率优先** | DCPO (2× DAPO) 或 ORZ (1/10 R1-Zero 步数) | DAPO (少 50% 步数) |
| **跨 base model 泛化** | SimpleRL-Zoo 配方 | LitePPO |
| **避免 reward hacking** | PRIME (implicit PRM) | rule-based |
| **有 seed 模型需要对比** | DAPO (业界 baseline) | vanilla GRPO |

### 文献路线总结

1. **主流化减法路线 (2025 Q1-Q2)**：Dr. GRPO / DAPO / Kimi 证明移除 KL、改 loss 聚合、用 rule-based reward 是核心改进。
2. **Critic 反辩 (2025 Q2)**：VAPO / ORZ 从两个方向论证 critic + GAE 仍然有效——打破"critic-free 已胜"的叙事。
3. **Importance ratio 重定义 (2025 Q3)**：GSPO 在 MoE 场景下首次证明 sequence-level ratio 的必要性。
4. **精细化 credit assignment (2025 Q3-Q4)**：GTPO / DCPO 开始挖掘 token 粒度的差异化学习信号（entropy / prior）。
5. **Ablation 整合 (2025 Q3)**：LitePPO / SimpleRL-Zoo 以系统性独立实验整理前期 trick，提供"less is more"的经验基准。

### 开放争论

1. **Clip-Higher 在 base 模型是否有效**：DAPO（有效）vs LitePPO（无效或负收益）——待第三方独立验证。
2. **Critic vs critic-free for long CoT**：VAPO（有效）vs VinePPO/Dr. GRPO（无效）——可能取决于 base model scale 与 reasoning 长度。
3. **Token-level vs sequence-level importance ratio**：GSPO（sequence 稳定）vs 多数派（token 工作良好）——MoE 与 dense 模型可能需要不同选择。
4. **Entropy 是 reward-shape (GTPO) 还是 bonus (传统)**：新路线待多篇验证。
5. **KL 处理的 scaling 假设**：β=0 在 Qwen2.5-32B 有效，未知是否在 70B+ 仍成立。

---

## 9. 字段覆盖统计

每篇 JSON 字段覆盖率 40/40 = **100%**（validator 通过 15/15）。

| 高不确定性字段 | 出现次数 | 主要原因 |
|--------------|:-------:|--------|
| `compute_cost` | 11 | 论文普遍不披露 GPU 时/节点数 |
| `follow_up_citation_count` | 15 | 引用数随时间变化，本研究不查询 |
| `training_steps` | 7 | 部分论文只给 epoch 或总 token 而非 step |
| `ineffective_tricks` | 5 | 部分论文不报告负结果 |

---

*本对比基于 15 篇 accepted 论文的结构化抽取，所有数值标注了原文 Table/Figure 来源（见各 JSON 的 `_evidence` 字段）。*
