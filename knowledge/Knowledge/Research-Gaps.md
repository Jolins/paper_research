---
type: knowledge
direction: LLM RL / GRPO variants
last_updated: 2026-04-15
runs:
  - 2026-04-15_03_grpo_variants
---

# Research Gaps — LLM RL / GRPO 变体方向的研究空白

## 1. 已解决但共识未达成的矛盾

### 1.1 Clip-Higher 在 base 模型的有效性
- **DAPO** (2503.14476) §Table 1: Clip-Higher 带来 +2 AIME24 分
- **LitePPO** (2508.08221) §Figure 15: Clip-Higher 在 base 模型上收益甚微或为负
- **价值**: 这是当前 GRPO 文献最值得第三方独立验证的开放问题；涉及超参 ε_high 选择与 base vs instruct 的区分
- **方法建议**: 用 3-4 个不同 base model (Qwen2.5-7B/32B, LLaMA3-8B, Qwen3-4B/8B) 做 joint ablation，固定其他超参

### 1.2 Critic vs critic-free for long CoT
- **Critic 有效**: VAPO (2504.05118) Qwen2.5-32B AIME24 60.4 with 7-trick；ORZ (2503.24290) vanilla PPO critic + GAE(λ=1) 48.1 with 1/10 步数
- **Critic 失败**: VinePPO (2410.01679) §7 value net 在 action identification 近似 chance level；Dr. GRPO 完全不用 critic
- **价值**: 算法级核心问题；决定是否该花 2× 内存跑 critic
- **方法建议**: 假设 critic 效果取决于 base model scale × reasoning 长度，设计 2×3 实验 (7B/32B × 短 / 中 / 长 CoT)

### 1.3 Token-level vs sequence-level importance ratio
- **Sequence 有效**: GSPO (2507.18071) 在 MoE 场景验证；Kimi k1.5 log-ratio 距离
- **Token 工作良好**: 大多数 2024-2025 变体
- **价值**: MoE 场景已有结论，dense 模型场景需要更多实证
- **方法建议**: 在 dense 32B 上做 ablation，控制其他所有变量

---

## 2. 未被充分研究的子问题

### 2.1 长 context (128k+) 的 RL scaling
- **只有 Kimi k1.5** 明确做 long context 实验
- 多数论文停留在 8k-16k
- **空白**: 长 context + GRPO 的 memory / compute / convergence tradeoff

### 2.2 MoE 模型 RL 训练
- **GSPO** 是唯一系统研究；DeepSeek-V3 (MoE) 的 R1 训练细节未完全披露
- **空白**: dense vs MoE 的算法选择差异；expert routing 在 RL 训练中的稳定性

### 2.3 非 Qwen 基座的 zero RL
- **SimpleRL-Zoo** 初步探索，但 LLaMA3/Mistral/DeepSeek 家族 AIME24 数字仍远低于 Qwen
- **空白**: pre-training 差异是根本原因还是训练配方不合适？用 mid-training 能否缩小差距？

### 2.4 Trick 之间的交互
- 所有 ablation 都是 one-at-a-time，**缺乏 joint ablation**
- **空白**: 例如 Clip-Higher × Token-Level Loss × Dynamic Sampling 的联合效应
- **方法建议**: 2^k 全因子实验或 Plackett-Burman 筛选

### 2.5 Pass@1 vs Pass@K 的不同 reward 偏好
- 不同方法可能对两个指标有不同优化偏好
- **空白**: 没有系统研究 reward shape → pass@K 分布的映射

### 2.6 Reward hacking 的边界
- **PRIME** 声称 implicit PRM 避免 hacking，但未做对抗压力测试
- **空白**: 当前 PRM 的 adversarial robustness 未知

### 2.7 Safety / truthfulness 的训练-时退化
- 所有论文只测数学/代码 benchmark
- **空白**: 未跟踪 RL 训练过程中 safety benchmark / truthfulness 是否退化

### 2.8 多语言 reasoning
- 所有 benchmark 都是英文；中文 reasoning 只有 DeepSeek/Qwen 小范围报告
- **空白**: 跨语言 reasoning transfer；非英文 RL 训练效果

---

## 3. 方法族之间的空白组合

| 空白组合 | 两个源方法 | 直觉 |
|----------|-----------|------|
| Sequence-level ratio + critic | GSPO + VAPO | 在 MoE 上用 critic 辅助 credit assignment |
| Entropy shaping + 动态 clipping | GTPO + DCPO | 两种 fine-grained 信号可能协同 |
| Implicit PRM + sequence-level ratio | PRIME + GSPO | 在 MoE 生产训练中用 PRM |
| Process reward 用于探索（非打分） | 新路线 | 用 PRM 指导 partial rollouts 分支选择 |
| Length-adaptive GAE + VinePPO MC | VAPO + VinePPO | VAPO 的 length-adaptive 思想结合 MC 估计 |

---

## 4. 缺失的评测维度

| 维度 | 当前状态 | 改进方向 |
|------|---------|---------|
| **Self-consistency (cons@N)** | 少数论文报告 | 应成为标准 |
| **Training-time safety** | 无论文跟踪 | 需每 K 步 eval safety benchmark |
| **多语言 reasoning** | 仅英文 | 建立中文/多语言数学 benchmark |
| **Compute-optimal scaling law** | 无 | 画固定 compute budget 下 pareto frontier |
| **Sample efficiency** | PRIME 声称 10% | 缺系统报告 sample efficiency vs final score |
| **Real-world 任务迁移** | 无 | 测 agentic benchmarks (WebArena / SWE-Bench) |
| **Calibration / confidence** | 无 | RL 训练后模型 confidence 的可靠性 |

---

## 5. 方法论层面的空白

### 5.1 统一 ablation 框架
- **现状**: LitePPO 在 ROLL 上做了 4 维度 ablation，但其他变体仍在各自实现上做对比
- **需求**: 社区级 benchmark framework，固定 base model / dataset / evaluation protocol，新论文统一跑

### 5.2 理论支撑
- **现状**: group-relative advantage 为何有效缺乏系统理论
- **空白**: 收敛性保证、方差减少的理论分析（仅 GTPO/GRPO-S 给了 Appendix 证明）

### 5.3 Ablation 公平性
- **现状**: 不同论文使用不同的 base model / prompt template / eval setup
- **需求**: 标准化评测协议（例如 HELM-RL 或类似）

---

## 6. 可行的 follow-up research 建议

1. **Clip-Higher 独立验证研究**（高优先级）— 解决 DAPO vs LitePPO 矛盾
2. **Critic vs critic-free 作为 base model scale 函数** — 解决 VAPO vs Dr. GRPO 矛盾
3. **Joint ablation of DAPO 4 tricks** — 解决 trick 堆叠 vs 最简组合的辩论
4. **MoE dense comparison for importance ratio level** — 扩展 GSPO 到 dense 模型
5. **Long-horizon agentic RL with GRPO** — 开辟 reasoning → agent 的新场景
6. **Safety regression tracking during RL training** — 填补 safety 评测空白
7. **Cross-lingual zero RL** — 测试中文/多语言迁移
