---
type: inventory
run_id: 2026-04-15_03_grpo_variants
topic: GRPO 变体与改进
date: 2026-04-16
paper_count: 41
version: v2 (refined)
---

# Inventory — 2026-04-15_03_grpo_variants (v2)

> ℹ️ **v2 说明**：refine 后的 41 篇全量。原 15 篇 inventory 见 [`2026-04-15_03_grpo_variants-inventory.md`](2026-04-15_03_grpo_variants-inventory.md)。

## 统计

- **总数**: 41 篇 (原 15 + refine 新增 26)
- **时间范围**: 2023-12 ~ 2025-12
- **venue 分布**: 1 tier_1 (Nature), 7+ tier_2 (ICLR / ICML / COLM / ACL), 33+ tier_4 (arXiv)
- **代码开源率**: ≥30/41 完整开源
- **Deep extraction 覆盖率**: 40/40 字段 × 41 篇 = **100%** (validator 41/41 通过)

## 论文清单（按 arXiv 时序）

### 历史前置 (2023-12 ~ 2024-12)

| # | arXiv | 论文 | JSON |
|---|-------|------|------|
| 1 | 2312.08935 | Math-Shepherd (ACL 2024) | [math-shepherd.json](../../runs/2026-04-15_03_grpo_variants/results/math-shepherd.json) |
| 2 | 2402.03300 | DeepSeekMath (GRPO 原始) | [deepseekmath.json](../../runs/2026-04-15_03_grpo_variants/results/deepseekmath.json) |
| 3 | 2402.14740 | RLOO / Back to Basics (ACL 2024) | [rloo.json](../../runs/2026-04-15_03_grpo_variants/results/rloo.json) |
| 4 | 2404.18922 | RTO / DPO Meets PPO (ICML 2025) | [rto.json](../../runs/2026-04-15_03_grpo_variants/results/rto.json) |
| 5 | 2406.06592 | OmegaPRM | [omegaprm.json](../../runs/2026-04-15_03_grpo_variants/results/omegaprm.json) |
| 6 | 2410.01679 | VinePPO (ICML 2025) | [vineppo.json](../../runs/2026-04-15_03_grpo_variants/results/vineppo.json) |
| 7 | 2410.02743 | MA-RLHF (ICLR 2025) | [ma-rlhf.json](../../runs/2026-04-15_03_grpo_variants/results/ma-rlhf.json) |
| 8 | 2410.08146 | PAV / Rewarding Progress (ICLR 2025) | [pav.json](../../runs/2026-04-15_03_grpo_variants/results/pav.json) |
| 9 | 2412.01981 | Implicit PRM (ICML 2025) | [implicit-prm.json](../../runs/2026-04-15_03_grpo_variants/results/implicit-prm.json) |

### 爆发期 (2025-01 ~ 2025-04)

| # | arXiv | 论文 | JSON |
|---|-------|------|------|
| 10 | 2501.03262 | REINFORCE++ | [reinforce-plus-plus.json](../../runs/2026-04-15_03_grpo_variants/results/reinforce-plus-plus.json) |
| 11 | 2501.07301 | Qwen2.5-Math-PRM | [qwen25-math-prm.json](../../runs/2026-04-15_03_grpo_variants/results/qwen25-math-prm.json) |
| 12 | 2501.12599 | Kimi k1.5 | [kimi-k1-5.json](../../runs/2026-04-15_03_grpo_variants/results/kimi-k1-5.json) |
| 13 | 2501.12948 | DeepSeek-R1 (Nature) | [deepseek-r1.json](../../runs/2026-04-15_03_grpo_variants/results/deepseek-r1.json) |
| 14 | 2502.01456 | PRIME | [prime.json](../../runs/2026-04-15_03_grpo_variants/results/prime.json) |
| 15 | 2503.14476 | DAPO | [dapo.json](../../runs/2026-04-15_03_grpo_variants/results/dapo.json) |
| 16 | 2503.18892 | SimpleRL-Zoo (COLM 2025) | [simplerl-zoo.json](../../runs/2026-04-15_03_grpo_variants/results/simplerl-zoo.json) |
| 17 | 2503.20783 | Dr. GRPO (COLM 2025) | [dr-grpo.json](../../runs/2026-04-15_03_grpo_variants/results/dr-grpo.json) |
| 18 | 2503.24290 | ORZ | [open-reasoner-zero.json](../../runs/2026-04-15_03_grpo_variants/results/open-reasoner-zero.json) |
| 19 | 2504.05118 | VAPO | [vapo.json](../../runs/2026-04-15_03_grpo_variants/results/vapo.json) |
| 20 | 2504.13914 | Seed1.5-Thinking | [seed1-5-thinking.json](../../runs/2026-04-15_03_grpo_variants/results/seed1-5-thinking.json) |

### 精细化期 (2025-05 ~ 2025-09)

| # | arXiv | 论文 | JSON |
|---|-------|------|------|
| 21 | 2505.02387 | RM-R1 | [rm-r1.json](../../runs/2026-04-15_03_grpo_variants/results/rm-r1.json) |
| 22 | 2505.23585 | OPO | [opo.json](../../runs/2026-04-15_03_grpo_variants/results/opo.json) |
| 23 | 2507.18071 | GSPO | [gspo.json](../../runs/2026-04-15_03_grpo_variants/results/gspo.json) |
| 24 | 2508.04349 | GTPO/GRPO-S | [gtpo-grpo-s.json](../../runs/2026-04-15_03_grpo_variants/results/gtpo-grpo-s.json) |
| 25 | 2508.08221 | LitePPO (Part I) | [liteppo.json](../../runs/2026-04-15_03_grpo_variants/results/liteppo.json) |
| 26 | 2509.02333 | DCPO | [dcpo.json](../../runs/2026-04-15_03_grpo_variants/results/dcpo.json) |

### 理论重构与反转期 (2025-10 ~ 2025-12)

| # | arXiv | 论文 | JSON |
|---|-------|------|------|
| 27 | 2510.00194 | GRPO-λ | [grpo-lambda.json](../../runs/2026-04-15_03_grpo_variants/results/grpo-lambda.json) |
| 28 | 2510.00977 | It Takes Two (GRPO=DPO) | [it-takes-two.json](../../runs/2026-04-15_03_grpo_variants/results/it-takes-two.json) |
| 29 | 2510.01180 | BroRL | [brorl.json](../../runs/2026-04-15_03_grpo_variants/results/brorl.json) |
| 30 | 2510.01656 | AsyPPO | [asyppo.json](../../runs/2026-04-15_03_grpo_variants/results/asyppo.json) |
| 31 | 2510.04996 | Reinforce-Ada | [reinforce-ada.json](../../runs/2026-04-15_03_grpo_variants/results/reinforce-ada.json) |
| 32 | 2510.06062 | ASPO | [aspo.json](../../runs/2026-04-15_03_grpo_variants/results/aspo.json) |
| 33 | 2510.11345 | ROLL Flash Part II | [roll-flash.json](../../runs/2026-04-15_03_grpo_variants/results/roll-flash.json) |
| 34 | 2510.11370 | R3 Routing Replay | [r3.json](../../runs/2026-04-15_03_grpo_variants/results/r3.json) |
| 35 | 2510.24701 | Tongyi DeepResearch | [tongyi-deepresearch.json](../../runs/2026-04-15_03_grpo_variants/results/tongyi-deepresearch.json) |
| 36 | 2511.04256 | SSPO | [sspo.json](../../runs/2026-04-15_03_grpo_variants/results/sspo.json) |
| 37 | 2511.05993 | Revisiting Entropy | [revisiting-entropy.json](../../runs/2026-04-15_03_grpo_variants/results/revisiting-entropy.json) |
| 38 | 2511.20347 | SAPO | [sapo.json](../../runs/2026-04-15_03_grpo_variants/results/sapo.json) |
| 39 | 2511.22570 | DeepSeekMath-V2 | [deepseekmath-v2.json](../../runs/2026-04-15_03_grpo_variants/results/deepseekmath-v2.json) |
| 40 | 2512.01374 | Stabilizing RL (GSPO Part II) | [stabilizing-rl.json](../../runs/2026-04-15_03_grpo_variants/results/stabilizing-rl.json) |
| 41 | 2512.02556 | DeepSeek-V3.2 | [deepseek-v3-2.json](../../runs/2026-04-15_03_grpo_variants/results/deepseek-v3-2.json) |

## 产出物

- **41 篇 canonical notes**: [knowledge/Papers/](../Papers/)
- **对比矩阵 v2 (41 篇)**: [comparison-v2.md](../../runs/2026-04-15_03_grpo_variants/reports/comparison-v2.md)
- **方向全景 v2 (41 篇)**: [landscape-v2.md](../../runs/2026-04-15_03_grpo_variants/reports/landscape-v2.md)
- **Narrative 报告 v2 (41 篇, 5020 行)**: [report-v2.md](../../runs/2026-04-15_03_grpo_variants/reports/report-v2.md)
- **Literature Overview v2**: [../Knowledge/Literature-Overview-v2.md](../Knowledge/Literature-Overview-v2.md)
- **Method Families v2 (12 族)**: [../Knowledge/Method-Families-v2.md](../Knowledge/Method-Families-v2.md)
- **Research Gaps v2**: [../Knowledge/Research-Gaps-v2.md](../Knowledge/Research-Gaps-v2.md)

## 历史产出 (原 15 篇版)

- [comparison.md](../../runs/2026-04-15_03_grpo_variants/reports/comparison.md) — 原 15 篇对比
- [landscape.md](../../runs/2026-04-15_03_grpo_variants/reports/landscape.md) — 原 15 篇全景
- [Literature-Overview.md](../Knowledge/Literature-Overview.md) — 原 15 篇文献总览
- [Method-Families.md](../Knowledge/Method-Families.md) — 原 8 族方法家族
- [Research-Gaps.md](../Knowledge/Research-Gaps.md) — 原研究空白
- [2026-04-15_03_grpo_variants-inventory.md](2026-04-15_03_grpo_variants-inventory.md) — 原 15 篇清单
