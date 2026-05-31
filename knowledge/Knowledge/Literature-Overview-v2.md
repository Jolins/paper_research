---
type: knowledge
direction: LLM RL / GRPO variants
last_updated: 2026-04-16
runs:
  - 2026-04-15_03_grpo_variants (v2 refined 41 papers)
paper_count: 41
time_span: "2023-12 至 2025-12"
version: v2
---

# Literature Overview — LLM RL / GRPO 变体 (v2)

> ℹ️ **v2 说明**：refine 后的 41 篇版本。原 15 篇版见 [`Literature-Overview.md`](Literature-Overview.md)。

## 覆盖方向

LLM RL for reasoning 方向的 GRPO 家族、变体、前置与后续工作，聚焦 2023-12 至 2025-12 的 41 篇核心工作。覆盖 critic-free / critic-based 两条主线，12 个方法族。

## 论文清单分段

**第一段：历史前置 (2023-12 ~ 2024-12, 9 篇)**
| arXiv | 论文 | 团队 | 关键贡献 |
|-------|------|------|---------|
| 2312.08935 | Math-Shepherd | PKU + DeepSeek | PRM 开山，MC rollout 自动标注 |
| 2402.03300 | **DeepSeekMath (GRPO)** | DeepSeek | GRPO 原始算法 |
| 2402.14740 | RLOO / Back to Basics | Cohere | critic-free 路线起源 |
| 2404.18922 | RTO / DPO Meets PPO | PKU + Microsoft | DPO-derived token reward 用于 PPO |
| 2406.06592 | OmegaPRM | Google DeepMind | MCTS 二分搜索 PRM 标注 |
| 2410.01679 | VinePPO | McGill NLP | MC vine 替代 value network |
| 2410.02743 | MA-RLHF | Baidu | macro action 中间粒度 |
| 2410.08146 | PAV / Rewarding Progress | CMU + Google | process reward = "进步" 理论 |
| 2412.01981 | Free Process Rewards (Implicit PRM) | UIUC + Tsinghua | ORM ≡ token-level PRM |

**第二段：爆发期 (2025-01 ~ 2025-04, 11 篇)**
| arXiv | 论文 | 团队 | 关键贡献 |
|-------|------|------|---------|
| 2501.03262 | REINFORCE++ | OpenRLHF | batch global z-score 归一化 |
| 2501.07301 | Qwen2.5-Math-PRM | Qwen Team | PRM 训练负面教训 |
| 2501.12599 | Kimi k1.5 | Moonshot | online mirror descent + partial rollouts |
| 2501.12948 | **DeepSeek-R1 (Nature)** | DeepSeek | 引爆生态 |
| 2502.01456 | PRIME | Tsinghua C3I | 隐式 PRM 在线更新 |
| 2503.14476 | **DAPO** | ByteDance Seed | 4-trick 集成 |
| 2503.18892 | SimpleRL-Zoo | HKUST-NLP | 10 base model 复现 |
| 2503.20783 | **Dr. GRPO** | Sea AI Lab | 移除 length/std 偏置 |
| 2503.24290 | ORZ | StepFun + Tsinghua | vanilla PPO + 无 KL |
| 2504.05118 | **VAPO** | ByteDance Seed | 7-trick + critic |
| 2504.13914 | Seed1.5-Thinking | ByteDance Seed | VAPO+DAPO 工业对照 |

**第三段：精细化期 (2025-05 ~ 2025-09, 6 篇)**
| arXiv | 论文 | 团队 | 关键贡献 |
|-------|------|------|---------|
| 2505.02387 | RM-R1 | UIUC | generative reward model |
| 2505.23585 | OPO | Microsoft + ByteDance | 最优 baseline 理论 |
| 2507.18071 | **GSPO** | Qwen Team | sequence-level IS 几何平均 |
| 2508.04349 | GTPO/GRPO-S | 匿名 | entropy-aware reward shaping |
| 2508.08221 | **LitePPO (Part I)** | Alibaba ROLL | 4 维度系统 ablation |
| 2509.02333 | DCPO | Baichuan | 动态 clipping |

**第四段：理论重构与反转 (2025-10 ~ 2025-12, 15 篇)**
| arXiv | 论文 | 团队 | 关键贡献 |
|-------|------|------|---------|
| 2510.00194 | GRPO-λ | Huawei Noah + Mila | TD-λ critic-free |
| 2510.00977 | It Takes Two | Mila + McGill | GRPO ≡ DPO, 2-GRPO |
| 2510.01180 | BroRL | NVIDIA | 16 → 512 rollouts |
| 2510.01656 | AsyPPO | Mila + Obando-Ceron | critic 反转：mini-critic ensemble |
| 2510.04996 | Reinforce-Ada | RLHFlow | successive elimination |
| 2510.06062 | ASPO | Archer Team | asymmetric IS flip |
| 2510.11345 | ROLL Flash Part II | Alibaba ROLL | 异步 2.24×/2.72× |
| 2510.11370 | R3 Routing Replay | Xiaomi + PKU | MoE router 对齐 |
| 2510.24701 | Tongyi DeepResearch | Alibaba Tongyi | agentic GRPO + RLOO |
| 2511.04256 | SSPO | - | subsentence-level 粒度 |
| 2511.05993 | Revisiting Entropy | Xiaomi + TJU | entropy collapse 三因素 |
| 2511.20347 | SAPO | Qwen Team | GSPO 软化，Qwen3-VL |
| 2511.22570 | DeepSeekMath-V2 | DeepSeek | generator-verifier 互训 |
| 2512.01374 | Stabilizing RL (GSPO Part II) | Qwen (Chujie Zheng) | GSPO 理论框架 |
| 2512.02556 | DeepSeek-V3.2 | DeepSeek | DSA + unbiased KL + IMO 金牌 |

## 时间与产出节奏

| 阶段 | 时间 | 论文数 | 节奏 |
|------|------|:-----:|------|
| 前 GRPO 时代 | 2023-12 ~ 2024-10 | 9 | 月 1 篇 (PRM + critic-free 根源并行) |
| 引爆前夜 | 2024-12 | 1 | Implicit PRM |
| 引爆期 | 2025-01 | 4 | 月 4 篇 (DeepSeek-R1 引爆) |
| 爆发期 | 2025-01 ~ 2025-04 | 11 | 月 3 篇 (DAPO/Dr.GRPO/VAPO 并行) |
| 精细化期 | 2025-05 ~ 2025-09 | 6 | 月 1 篇 (GSPO/LitePPO/DCPO) |
| **理论重构与反转期** | **2025-10 ~ 2025-12** | **15** | **月 5 篇** (最密集的 3 个月) |

## 跨论文关键共识（v2 更新）

1. **移除 KL (β=0)** 强共识 (8+ 篇)，但 **DeepSeek-V3.2** 提出 unbiased KL estimate 反转
2. **Token-level loss aggregation** (7+ 篇)，LitePPO 在 instruct 模型收益有限
3. **Rule-based verifiable reward** (20+ 篇)，但 **DeepSeekMath-V2 的 generator-verifier** 从 "静态 rule" 回到 "动态 learned verifier"
4. **Dynamic / adaptive sampling** (5+ 篇)：DAPO → Reinforce-Ada → BroRL 三条路线
5. **Critic-free baseline** (30 篇) 主流，但 **AsyPPO + GRPO-λ + MA-RLHF** 三篇同时在 2025 Q4 反转
6. **PRM 路线** (6 篇) 经 Qwen2.5-Math-PRM 诊断后，被 DeepSeekMath-V2 的 iterative verifier 重新激活

## 跨论文矛盾（未解问题）

1. **Clip-Higher 在 base 模型**：DAPO 有效 vs LitePPO 无效（2 年悬案）
2. **Critic vs critic-free for long CoT**：VAPO / ORZ / AsyPPO / GRPO-λ / MA-RLHF (5 篇) vs Dr. GRPO / VinePPO / LitePPO / It Takes Two (4 篇)
3. **Token / sequence / subsentence / macro-action / soft-gate 粒度**：5 条并行光谱，未达成共识
4. **KL β=0 vs unbiased K3**：DeepSeek 2025-Q1 用 K3 + 2025-Q4 用 unbiased K3
5. **Group size 需要多大**：It Takes Two 证明 2-GRPO 可行，与 DAPO 默认 G=16 矛盾
6. **R3 Routing Replay 在 on-policy 下是否必要**：R3 原论文有效 vs Stabilizing RL 称 on-policy 无增益

## 评测现状

- **AIME 2024** 事实标准 (35/41 覆盖)
- **协议分裂**：Pass@1 / Pass@32 / Avg@32 / 5-dataset avg 差异 15-25 点
- **2025 Q4 新兴评测**：IMO/IOI/ICPC/Putnam 竞赛金牌级 benchmark 出现
- **Agentic benchmarks**：HLE / BrowseComp / GAIA / SWE-bench / τ²-bench 进入工业 tech report 必测项
- **PRM benchmark**：ProcessBench / RewardBench / RM-Bench 用于 PRM 评估

## 开源完整度

30/41 完整开源，3/41 部分，8/41 未披露（2025 Q4 新论文比例较高，部分仅 abstract 可获取）

## 团队分布

中国主导更显著：32+/41 中国团队（DeepSeek, ByteDance Seed, Qwen/Alibaba, Moonshot, StepFun, Tsinghua, Baichuan, HKUST, Sea AI Lab, Xiaomi, Tongyi, Archer, PKU, Huawei）。Google DeepMind / NVIDIA / Microsoft 在历史前置与 infra 层面有贡献。

## 相关 Runs

- [2026-04-15_03_grpo_variants](/Users/han/claude/claude_research/runs/2026-04-15_03_grpo_variants) — refine 后的 41 篇 run
- v1 版本 [Literature-Overview.md](Literature-Overview.md) — 原 15 篇
