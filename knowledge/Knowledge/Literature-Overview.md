---
type: knowledge
direction: LLM RL / GRPO variants
last_updated: 2026-04-15
runs:
  - 2026-04-15_03_grpo_variants
paper_count: 15
time_span: "2024-02 至 2026-02"
---

# Literature Overview — LLM RL / GRPO 变体

## 覆盖方向

**LLM RL for reasoning** 方向的 GRPO (Group Relative Policy Optimization) 变体与改进，聚焦 2024-02 至 2025-09 发布的 15 篇核心工作。不含跨模态 (VLM/VLA/driving) 变体与 training framework 论文 (veRL/OpenRLHF/TRL)。

## 论文清单（按时序）

| # | arXiv | 论文 | 年份 | 团队 | 核心贡献 |
|---|-------|------|-----:|------|--------|
| 1 | 2402.03300 | **DeepSeekMath (GRPO 原始)** | 2024 | DeepSeek | 提出 GRPO，critic-free group mean-std advantage |
| 2 | 2410.01679 | VinePPO (ICML 2025) | 2024 | McGill NLP | MC vine 替代 value network，value 在推理近似随机 |
| 3 | 2501.03262 | REINFORCE++ | 2025 | OpenRLHF | batch-level global advantage normalization |
| 4 | 2501.12599 | Kimi k1.5 | 2025 | Moonshot AI | online mirror descent + partial rollouts, multi-modal 128k |
| 5 | 2501.12948 | **DeepSeek-R1 (Nature)** | 2025 | DeepSeek | 首次 pure RL + rule-based reward 大规模诱导长 CoT，AIME24 15.6→71.0 |
| 6 | 2502.01456 | PRIME | 2025 | Tsinghua C3I | 隐式 PRM 在线更新，Eurus-2-7B-PRIME 仅用 10% 数据 |
| 7 | 2503.14476 | **DAPO** | 2025 | ByteDance Seed + Tsinghua | 4-trick 集成 (Clip-Higher + Dynamic Sampling + Token-Level Loss + Overlong Shaping) |
| 8 | 2503.18892 | SimpleRL-Zoo (COLM 2025) | 2025 | HKUST-NLP | 10 base model 复现，format reward + difficulty filter |
| 9 | 2503.20783 | **Dr. GRPO (COLM 2025)** | 2025 | Sea AI Lab | 移除 length/std 归一化偏置，Oat-Zero-7B AIME24 43.3 |
| 10 | 2503.24290 | ORZ | 2025 | StepFun + Tsinghua | vanilla PPO + 无 KL 复现 R1-Zero，训练步数仅 1/10 |
| 11 | 2504.05118 | **VAPO** | 2025 | ByteDance Seed | 7-trick + 独立 critic，Qwen2.5-32B AIME24 60.4 |
| 12 | 2507.18071 | **GSPO** | 2025 | Qwen Team | sequence-level importance ratio，Qwen3 生产算法 |
| 13 | 2508.04349 | GTPO/GRPO-S | 2025 | 匿名 | entropy-aware reward shaping |
| 14 | 2508.08221 | **LitePPO** | 2025 | Alibaba ROLL | 4 维度系统 ablation，Clip-Higher 在 base 无效 |
| 15 | 2509.02333 | DCPO | 2025 | Baichuan | 动态 clipping 解决 zero-gradient 问题 |

**粗体** 为 tier-1 / 高影响推荐精读。

## 时间与产出节奏

- **开山期** 2024-02 ~ 2024-12：DeepSeekMath 首提 GRPO；VinePPO 首次质疑 value network。11 个月内只有 2 篇核心工作。
- **爆发期** 2025-01 ~ 2025-04：DeepSeek-R1 发布引爆生态，3 个月内出现 9 篇核心变体，形成三条主路线（加法 / 减法 / critic 回归）。
- **精细化期** 2025-07 ~ 2025-09：GSPO / GTPO / LitePPO / DCPO 进入 fine-grained 改进与系统 ablation 阶段。

## 关键发现（跨论文共识）

1. **移除 KL 惩罚 (β=0)** 被 DAPO / ORZ / VAPO / PRIME / Kimi / GSPO 多篇独立验证有效；DeepSeekMath 的原始 β=0.04 为少数派。
2. **Token-level loss aggregation** 被 DAPO / Dr. GRPO / VAPO / LitePPO / DCPO / GTPO 验证优于 sample-level，但 LitePPO 观察到在 instruct 模型收益有限。
3. **Rule-based verifiable reward** 是事实标准 (13/15)；PRIME 的 implicit PRM 与 DeepSeekMath 的 learned ORM 为少数派。
4. **Response length 归一化 (1/|o_i|) 是 bug**：Dr. GRPO 诊断 + DAPO 独立修复，OpenRLHF/verl/trl 的 masked_mean 均存在 length bias。
5. **Query difficulty filtering / dynamic sampling** 被 DAPO / SimpleRL-Zoo / Kimi 独立验证有效。

## 跨论文矛盾（未解问题）

1. **Clip-Higher 在 base 模型是否有效**：DAPO (有效 +2 点) vs LitePPO (无效或负收益)，两篇独立 ablation 给出相反结论。
2. **Critic vs critic-free for long CoT**：VAPO (7-trick + critic) 60.4 / ORZ (vanilla PPO critic) 48.1 vs Dr. GRPO (critic-free) 43.3 / VinePPO (value 近随机)。
3. **Token-level vs sequence-level importance ratio**：GSPO (sequence 稳定 MoE) vs 多数派 token-level；Kimi 用 log-ratio 距离另走一路。
4. **KL β=0 的 scaling 假设**：在 Qwen2.5-32B 有效，未知 70B+ 是否成立。

## 评测现状

- **AIME 2024** 是事实标准 benchmark (15/15 覆盖)
- **协议分裂**：Pass@1 (Avg@1 or avg over 32) vs Pass@32 (cons@32) 差异 15-25 点，横向比较需对齐
- **Base model 多样化**：Qwen 家族占主导，非 Qwen 模型 (LLaMA/Mistral/DeepSeek-Math) 的 zero RL 效果显著较弱
- 缺失评测：training-time safety 退化、多语言 reasoning、compute-optimal scaling、agentic 任务迁移

## 开源完整度

13/15 完整开源；ORZ 是首个全栈开源大规模 RL reasoning 实现（代码 + 129k 数据 + 0.5B-32B 权重）。

## 团队分布

中国工业界/学术界主导：DeepSeek, ByteDance Seed, Qwen/Alibaba, Moonshot, StepFun, Tsinghua C3I, Baichuan, HKUST-NLP。对比 2023 年 RLHF 由美国 OpenAI/DeepMind/Anthropic 主导，这是一次研究话语权的结构性转移。

## 相关 Runs

- [2026-04-15_03_grpo_variants](/Users/han/claude/claude_research/runs/2026-04-15_03_grpo_variants) — 本调研的 run 目录
