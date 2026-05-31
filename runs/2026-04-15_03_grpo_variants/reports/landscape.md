# GRPO 变体与改进 方向全景报告

**Run**: `2026-04-15_03_grpo_variants`
**研究问题**: GRPO 论文的变体，哪些改进对 GRPO 后续是有效的
**论文覆盖**: 15 篇（2024-02 至 2026-02 v6）
**时间**: 2026-04-15

---

## 1. 研究背景与问题定义

### 1.1 核心问题

2024 年 2 月 DeepSeekMath 提出 **Group Relative Policy Optimization (GRPO)**，用 group 内 mean-std 归一化取代 PPO 的 value network 作为 advantage baseline。2025 年 1 月 DeepSeek-R1 首次大规模用 GRPO + rule-based verifiable reward 从 base model 诱导出长 CoT 推理能力（AIME 2024 pass@1 从 15.6% → 71.0%），直接点燃了 LLM reasoning 训练的 RL 复兴。

此后 8 个月内，GRPO 的各个设计维度（采样、clipping、归一化、loss 聚合、KL、reward、critic、importance ratio）都被大量工作独立改进，形成了密集的"变体森林"。本次调研的核心问题是：

> **哪些改进对 GRPO 后续是真正有效的？哪些只是特定 setup 的 artifact？**

### 1.2 为什么这个问题重要

- **训练成本**：32B+ 模型一次 RL 训练花费数百 GPU-天，错误的 trick 选择放大成百倍浪费。
- **可复现性危机**：社区实现（OpenRLHF / verl / trl / ROLL）存在微妙差异，同一个 trick 在不同框架上效果不同。
- **算法主权**：业界对 DeepSeek-R1 的复现（Qwen、ByteDance Seed、StepFun、Moonshot、Baichuan、Alibaba）需要确认哪些是核心杠杆。
- **理论空白**：group-relative advantage 为何有效缺乏系统理论支撑，需要大量实证积累。

### 1.3 当前主要挑战

1. **Trick 爆炸**：2025 年 8 个月内出现 DAPO、Dr. GRPO、VAPO、GSPO、DCPO、GTPO、LitePPO、ORZ、PRIME、REINFORCE++ 等 15+ 变体，每篇都声称新 trick 有效，社区难以判断取舍。
2. **Ablation 冲突**：同一个 trick (Clip-Higher、critic network、KL penalty) 在不同论文中得到相反结论。
3. **评测协议不一致**：Pass@1 vs Pass@32、不同 base model、不同 evaluation prompt 让横向对比失真。
4. **黑盒底座差异**：Qwen2.5 / Qwen3 / LLaMA3 / Mistral / DeepSeek-V3 的 pre-training 分布差异极大，single-base 结论难以跨 setup 泛化。
5. **可复现性陷阱**：Dr. GRPO 指出 OpenRLHF / verl / trl 的 masked_mean 实现都含 length bias——实现细节决定结果。

---

## 2. 方法分类与演进

按 **改进维度** + **底层算法** 聚类：

### 家族 A — GRPO 加法路线（做集成）
**代表**: DAPO (2025-03), VAPO (2025-04), DCPO (2025-09), GTPO/GRPO-S (2025-08)

**思路**: 在 GRPO 基础上叠加多项 trick，追求 SOTA 数字。
- **DAPO**: Clip-Higher + Dynamic Sampling + Token-Level Loss + Overlong Shaping (4 项)
- **VAPO**: Value Pretraining + Decoupled GAE + Length-adaptive GAE + Clip-Higher + Token-level Loss + Positive Example LM Loss + Group-Sampling (7 项) — 把 critic 加回来
- **DCPO**: Dynamic clipping + Smooth Advantage across Steps + Outer Token Moment (3 项) — 解决 zero-gradient 问题
- **GTPO/GRPO-S**: Entropy-aware reward shaping at token / sequence level

**优势**: 在相同 base model 上能刷出更高的 AIME24/MATH500 数字；论文容易发表。
**劣势**: 每新增一个 trick 都引入超参，难以复现；多 trick 之间的交互罕有被系统 ablation。

### 家族 B — GRPO 减法路线（做剥离）
**代表**: Dr. GRPO (2025-03), LitePPO (2025-08), ORZ (2025-03)

**思路**: 认为多数 trick 是 artifact，移除不必要的 trick 反而更稳定。
- **Dr. GRPO**: 移除 response length 归一化、移除 std 归一化——都是 bias 源
- **LitePPO**: 系统 ablation 4 维度，证明 vanilla PPO + 两项简单 trick（hybrid normalization + token-level loss）即可；Clip-Higher 在 base 模型反而有害
- **ORZ**: vanilla PPO + GAE(λ=1,γ=1) + 无 KL，1/10 训练步数超越 R1-Zero

**优势**: 方法简洁，易复现，挑战"trick 堆叠"思维。
**劣势**: 通常 SOTA 数字略低于加法路线；理论叙事偏保守。

### 家族 C — Critic / Value 回归路线
**代表**: VAPO (2025-04), VinePPO (2024-10), ORZ (2025-03)

**思路**: 重新审视 critic 对长 CoT 的 credit assignment 价值。
- **VAPO**: PPO + 独立 critic + 7-trick，32B 上 AIME24 达 60.4
- **VinePPO**: 用 MC rollout (K=9 samples per reasoning step) 替代 value network，证明 PPO value net 在 action identification 上近似随机
- **ORZ**: 保留 PPO 标准 critic (λ=γ=1 即退化 MC)，vanilla 跑出 R1-Zero scaling

**优势**: 重新引入 value function 的 fine-grained credit signal。
**劣势**: 训练内存/计算开销大；VAPO 与 VinePPO 给出相反结论（critic 有效 vs 失败）。

### 家族 D — Advantage / Normalization 重设计
**代表**: REINFORCE++ (2025-01), Dr. GRPO, LitePPO, DCPO

**思路**: GRPO 的 group-std 归一化不是唯一选择。
- **REINFORCE++**: batch-level global z-score，避免 group 内低方差 artifact；两个变体 k=1 和 k>1
- **Dr. GRPO**: 移除 std，只保留 group-mean 减中心化
- **LitePPO**: hybrid — group-mean 减中心化 + batch-std 归一化
- **DCPO**: 跨 gradient step 平滑 advantage (SAS, Smooth Advantage across Steps)

**优势**: 从源头解决低方差 group 的梯度病态。
**劣势**: 各方案互不兼容，哪个是 "best" 仍在辩论。

### 家族 E — Importance Ratio 粒度重定义
**代表**: GSPO (2025-07), Kimi k1.5 (2025-01)

**思路**: token-level importance ratio 对 sequence-level reward 是 misapplication。
- **GSPO**: sequence-level importance ratio 的长度归一化几何平均 s_i(θ) = (π_θ/π_old)^(1/|y|)；解决 MoE expert routing instability，用于 Qwen3 生产训练
- **Kimi k1.5**: online mirror descent 框架，非标准 PPO/GRPO；在 log-ratio 的 L2 距离做稳定化；partial rollouts 复用长轨迹

**优势**: 为 MoE 模型与长序列提供原理层面的稳定性保证。
**劣势**: 与 token-level 路线不兼容，迁移 cost 大。

### 家族 F — Reward 创新（process / implicit / shaped）
**代表**: PRIME (2025-02), GTPO/GRPO-S (2025-08), SimpleRL-Zoo (format reward), Kimi (Classic vs CoT RM)

**思路**: 跳出 rule-based outcome reward 的限制。
- **PRIME**: 隐式 PRM 从 outcome label 训练，在线更新，可接入任意 RL 算法；Eurus-2-7B-PRIME 用 10% 数据超越 Qwen2.5-Math-7B-Instruct
- **GTPO/GRPO-S**: 按 policy entropy 重分配 reward，高熵 token 获更强信号
- **SimpleRL-Zoo**: format reward 权重调整 + query difficulty filtering
- **Kimi**: Classic RM (84.4) vs CoT RM (98.5) 对比，证明 CoT reward modeling 大幅优于 classic

**优势**: 突破 rule-based 的信号稀疏性。
**劣势**: 引入新训练 loop，稳定性风险高；PRM 容易被 hacking。

### 家族 G — 复现 / ablation / 方法学研究
**代表**: SimpleRL-Zoo (2025-03), LitePPO (2025-08), ORZ (2025-03)

**思路**: 独立可重复的大规模实证，解决社区"conflicting conclusions"。
- **SimpleRL-Zoo**: 跨 10 个 base model (LLaMA3-8B, Mistral-7B/24B, Qwen2.5 0.5B-32B, DeepSeek-Math, Qwen2.5-Math) 系统复现
- **LitePPO**: 在统一 ROLL 框架下做 4 维度 ablation
- **ORZ**: 完整开源 (代码 + 129k 数据 + 0.5B-32B 模型权重 + critic weights)，首个全栈开源的大规模 RL reasoning 实现

**优势**: 跨 setup 可信度高；公开所有实验细节，推动社区标准化。
**劣势**: 不提新算法，发表激励较弱；资源消耗大（10 个 base model 训练）。

### 家族 H — 大规模工业验证
**代表**: DeepSeek-R1 (2025-01), Kimi k1.5 (2025-01), DAPO (2025-03), GSPO (2025-07 → Qwen3 production)

**思路**: 把 GRPO 变体真正 scale 到生产级模型。
- **DeepSeek-R1**: DeepSeek-V3 base (671B MoE / 37B active)，Nature 2025
- **Kimi k1.5**: Moonshot 内部 multi-modal 128k context 模型
- **DAPO**: 开源大规模 RL system，verl + Qwen2.5-32B
- **GSPO**: Qwen3 (Instruct / Coder / Thinking) 生产训练的底层算法

**优势**: 工业验证 = 最高 credibility；这些论文的方法选择（如 DeepSeek-R1 用 rule-based reward）成为事实标准。
**劣势**: 细节披露有限，训练数据与超参常不公开。

---

## 3. 时间线与趋势

```
2024-02  DeepSeekMath (GRPO 原始)   ──────── 开山之作
         │ 定义 group-relative mean-std advantage
         │ 用 learned ORM，保留 KL(β=0.04)
         ↓
2024-10  VinePPO                    ──────── 首次质疑 value network
         │ "PPO value net 近似随机"，用 MC vine 替代
         ↓
2025-01  REINFORCE++                ──────── 全局归一化基线
         │ Jian Hu (OpenRLHF)，batch z-score
         │
         Kimi k1.5                  ──────── 非 PPO/GRPO 路线
         │ online mirror descent, partial rollouts
         │ 首次大规模 multi-modal 128k RL
         │
         DeepSeek-R1                ══════── ★ 里程碑事件
         │ pure RL + rule-based reward
         │ AIME24 pass@1: 15.6% → 71.0% (R1-Zero)
         │ 直接引爆整个 GRPO 变体生态
         ↓
2025-02  PRIME                      ──────── 隐式 PRM 路线
         │ 可接入 GRPO/RLOO/PPO 的 reward 模块
         ↓
2025-03  DAPO                       ══════── ★ 集大成加法路线
         │ 4-trick: Clip-Higher + Dynamic Sampling +
         │         Token-Level Loss + Overlong Shaping
         │ ByteDance Seed，开源 verl
         │
         SimpleRL-Zoo               ──────── 跨 10 base 复现
         │ HKUST-NLP, format reward + difficulty filter
         │
         Dr. GRPO                   ══════── ★ 减法路线
         │ Sea AI Lab, COLM 2025
         │ 移除 length / std 归一化偏置
         │ Oat-Zero-7B 43.3 (当时 SOTA)
         │
         ORZ                        ──────── vanilla PPO 复现
         │ StepFun + Tsinghua, 完整开源
         │ 无 KL + GAE(λ=γ=1) 即可复现 R1-Zero scaling
         ↓
2025-04  VAPO                       ══════── ★ critic 反辩
         │ ByteDance Seed, 7-trick + 独立 critic
         │ Qwen2.5-32B AIME24 60.4 (+10 vs DAPO)
         ↓
2025-07  GSPO                       ══════── ★ importance ratio 重定义
         │ Qwen Team, 几何平均 sequence-level ratio
         │ Qwen3 Instruct/Coder/Thinking 生产算法
         ↓
2025-08  GTPO/GRPO-S                ──────── entropy-aware reward shaping
         │ 按 token/sequence 熵重分配 reward
         │
         LitePPO                    ══════── ★ 系统 ablation
         │ Alibaba ROLL, 16 作者
         │ 证明 "最简两项 trick" 优于 DAPO 堆叠
         │ Clip-Higher 在 base 模型无效（与 DAPO 冲突）
         ↓
2025-09  DCPO                       ──────── 动态 clipping
         │ Baichuan, 解决 zero-gradient 问题
         │ Qwen2.5-Math-7B AIME24 46.7 (Avg@1) 超 DAPO/GRPO/GSPO
```

**三个阶段性节点**：
1. **2024-02 开山 → 2025-01 爆发**（11 个月）: DeepSeekMath 原创 GRPO，期间只有 VinePPO 质疑 value network；DeepSeek-R1 发布瞬间点燃生态。
2. **2025-01 → 2025-04 爆发期**（3 个月）: 8 篇核心变体集中发布（REINFORCE++、Kimi、PRIME、DAPO、SimpleRL-Zoo、Dr. GRPO、ORZ、VAPO），形成三条主路线（加法 / 减法 / critic 回归）。
3. **2025-07 → 2025-09 精细化期**（2 个月）: GSPO / GTPO / LitePPO / DCPO 进入 fine-grained 改进，开始做系统 ablation 与 negative results 报告。

---

## 4. 评测现状

### 4.1 主流 benchmark

| Benchmark | 覆盖论文数 | 主指标 | 备注 |
|-----------|:---------:|--------|------|
| **AIME 2024** | 15/15 | Pass@1 (avg@32) | 事实标准；Pass@1 vs Pass@32 协议差异需对齐 |
| **MATH-500** | 13/15 | Pass@1 | 中等难度，饱和较快 |
| **AIME 2025** | 5/15 | Pass@1 | 新兴，用于避免 contamination |
| **AMC 23** | 7/15 | Pass@1 | 竞赛数学 |
| **OlympiadBench** | 6/15 | Pass@1 | 高难度 |
| **MinervaMath** | 5/15 | Pass@1 | 科学推理 |
| **GPQA-Diamond** | 5/15 | Pass@1 | 研究生水平科学 |
| **LiveCodeBench** | 4/15 | Pass@1 | 代码 |
| **Codeforces Elo** | 3/15 | Elo | 竞赛代码 |
| **GSM8K** | 5/15 | Pass@1 | 已饱和，多作 sanity check |

**关键问题**：
- **Evaluation protocol 不对齐**：Dr. GRPO/DCPO 报 Pass@1 (Avg@1 或 avg over 32 samples)，GTPO/GRPO-S 报 Pass@32 (cons@32)，不能直接比较——一个 Pass@32 的数字通常比 Pass@1 高 15-25 点。
- **Base model 多样化**：Qwen2.5-Math-7B / Qwen2.5-7B / Qwen2.5-32B / Qwen3-4B/8B / Qwen3-30B-A3B-MoE / LLaMA3-8B / Mistral-7B/24B / DeepSeek-V3-Base / DeepSeek-Math-7B——同一方法换 base model 结果可能差 10+ 点。
- **Contamination 风险**：AIME 2024 题目可能在 base model pre-training 中被部分见过；AIME 2025 / LiveCodeBench 时效性更可靠。

### 4.2 SOTA 进展（以 AIME 2024 为例）

**Qwen2.5-7B 基座（小模型 SOTA 争夺）**
```
2024-02  DeepSeekMath-7B (w/ GRPO):  ~20% (AIME 竞赛，非 AIME24 benchmark)
2025-03  Dr. GRPO (Oat-Zero-7B):    43.3% (Pass@1)   — COLM 2025
2025-03  DAPO (reported by GTPO):   54.2% (Pass@32)  — 集成 4 trick
2025-08  GTPO (Qwen2.5-7B):         64.9% (Pass@32)  — entropy shaping
2025-09  DCPO (Qwen2.5-Math-7B):    46.7% (Pass@1, Avg@1) — 动态 clipping
```

**Qwen2.5-32B 基座（大模型 SOTA 争夺）**
```
2025-01  DeepSeek-R1-Zero-Qwen-32B: 47    (Pass@1)
2025-03  DAPO (32B):                50    (Avg@32)
2025-03  ORZ-32B:                   48.1  (Pass@1)
2025-04  VAPO (32B):                60.4  (Pass@32)  — ★ critic 路线
2025-08  GTPO (32B):                68.9  (Pass@32)  — ★ entropy shaping
```

**DeepSeek-V3 基座（超大模型）**
```
2025-01  DeepSeek-R1:               79.8% (Pass@1) / 86.7% (cons@64)  — 原始 GRPO + 4-stage pipeline
```

**Kimi 内部模型**
```
2025-01  Kimi k1.5 Long-CoT:        77.5% — online mirror descent + partial rollouts
```

### 4.3 开环 vs 闭环评测

本方向为 **LLM reasoning**，所有评测皆为开环静态 benchmark（没有交互环境）。这与 robotics / self-driving 的闭环评测形成对比：
- 不涉及 policy rollout 进环境交互，无法测"reasoning 的组合泛化"
- RL 的 reward 只来自 final-answer 匹配（rule-based）或 learned RM——没有环境 feedback loop
- 可能的未来方向：用 agentic benchmark（WebArena / SWE-Bench）作为闭环 RL 评测

---

## 5. 关键发现（聚合分析）

### 5.1 方法类型分布

| 底层算法 | 论文数 | 代表 |
|---------|:-----:|------|
| GRPO 变体（token-level） | 9 | DAPO, Dr. GRPO, DCPO, GTPO, SimpleRL-Zoo, PRIME, LitePPO, DeepSeek-R1, DeepSeekMath |
| PPO 变体（含 critic 或 value） | 3 | VAPO, VinePPO, ORZ |
| critic-free 全局归一化 | 1 | REINFORCE++ |
| sequence-level importance ratio | 2 | GSPO, Kimi k1.5（形式不同） |

### 5.2 Venue 分布

| Venue Tier | 论文数 | 论文 |
|-----------|:-----:|------|
| tier_1 (Nature) | 1 | DeepSeek-R1 |
| tier_2 (ICLR / NeurIPS / ICML / COLM) | 3 | VinePPO (ICML 2025), Dr. GRPO (COLM 2025), SimpleRL-Zoo (COLM 2025) |
| tier_4 (arXiv only) | 11 | DAPO, DCPO, DeepSeekMath, GSPO, GTPO, Kimi, LitePPO, ORZ, PRIME, REINFORCE++, VAPO |

**观察**: tier_4 arXiv 占 73%——这是个新兴的高速迭代领域，顶会尚未跟上节奏。DAPO 在 OpenReview 上有记录 (2a36EMSSTp)。

### 5.3 代码开源率

| 完整开源 | 部分开源 | 未披露 |
|:--------:|:-------:|:------:|
| 13/15 | 1/15 | 1/15 |

- **完整开源**: DeepSeekMath, DeepSeek-R1 (权重), DAPO, Dr. GRPO, LitePPO (ROLL), SimpleRL-Zoo, ORZ, DCPO, VinePPO, PRIME, GSPO (Qwen blog), REINFORCE++, VAPO
- **部分/模糊**: Kimi k1.5 (技术报告为主，代码未全开)
- **未披露**: GTPO/GRPO-S (作者单位匿名，代码仓库未列出)

**观察**: 开源率极高，反映社区对可复现性的强共识；ORZ 是首个完全开源大规模 RL reasoning 实现的代表。

### 5.4 作者团队分布

| 区域 | 论文数 | 代表团队 |
|------|:-----:|---------|
| 中国 | 12 | DeepSeek, ByteDance Seed, Qwen/Alibaba, Moonshot, StepFun, Tsinghua C3I, Baichuan, HKUST-NLP, Sea AI Lab |
| 北美学术 | 2 | McGill NLP (VinePPO), Sea AI Lab (部分作者在新加坡) |
| 其他 | 1 | OpenRLHF (Jian Hu, open-source community) |

**观察**: GRPO 变体生态由中国工业界/学术界主导，与 2023 年 RLHF 由美国 OpenAI/DeepMind/Anthropic 主导形成对比——这是一次研究话语权的结构性转移。

### 5.5 关键定量趋势

**AIME 2024 SOTA（Qwen2.5 系列基座）随时间演进**:
```
2024-02   ~20%  (DeepSeekMath-RL)
2025-01   71.0% (DeepSeek-R1-Zero, DeepSeek-V3 基座)
2025-03   43.3% (Dr. GRPO, Qwen2.5-Math-7B 基座)
2025-03   50    (DAPO, Qwen2.5-32B 基座)
2025-04   60.4  (VAPO, Qwen2.5-32B 基座)
2025-08   68.9  (GTPO Pass@32, Qwen2.5-32B 基座)
```

**训练步数效率演进**: ORZ 声称 1/10 于 R1-Zero-Qwen-32B、DCPO 声称 2× 于 DAPO、DAPO 声称 50% 于 R1-Zero——效率是与效果同等重要的维度。

---

## 6. 研究空白与机会

### 6.1 未被充分研究的子问题

1. **长 context (128k+) 的 RL scaling**：只有 Kimi k1.5 明确做了 long context 实验；多数论文停留在 8k-16k。
2. **MoE 模型 RL 训练**：GSPO 是唯一系统研究；DeepSeek-V3 (MoE) 的 R1 训练细节未完全披露。
3. **非 Qwen 基座的 zero RL**：SimpleRL-Zoo 初步探索，但 LLaMA3 / Mistral / DeepSeek 家族的 AIME24 数字仍远低于 Qwen 家族——pre-training 差异是根本原因还是训练 trick 不合适？
4. **Trick 之间的交互**：所有 ablation 都是 one-at-a-time，缺乏 joint ablation（例如 Clip-Higher × Token-Level Loss × Dynamic Sampling 的联合效应）。
5. **Pass@1 vs Pass@K 的不同 reward 偏好**：不同方法可能对两个指标有不同优化偏好，尚无系统研究。
6. **Reward hacking 的边界**：PRIME 声称 implicit PRM 避免 hacking，但未做对抗压力测试。
7. **长 CoT 训练的 safety regression**：所有论文只测数学/代码，未测训练后 safety benchmark 是否退化。

### 6.2 方法间的空白地带

- **Sequence-level importance ratio + critic (VAPO-style 7 trick)**: 未有论文组合这两条路线。
- **Entropy-aware reward shaping + 动态 clipping**: GTPO 与 DCPO 可能协同，未被尝试。
- **Implicit PRM + GSPO sequence-level ratio**: PRIME 论文只用 RLOO/GRPO baseline，未与 GSPO 组合。
- **Process reward 用于探索而非 credit**: 当前 PRM 用于打分，未用于指导 partial rollouts 的分支选择。

### 6.3 缺失的评测维度

- **Self-consistency**: 少数论文报 cons@N，多数只报 Pass@1。
- **Training-time safety**: 无论文跟踪 RL 训练过程中 safety 的退化。
- **多语言 reasoning**: 所有 benchmark 都是英文，中文 reasoning 只有 DeepSeek/Qwen 论文小范围报告。
- **Compute-optimal scaling law**: 没有论文画出"固定 compute budget 下各 trick 的 pareto frontier"。
- **Sample efficiency**: PRIME 声称 10% 数据，其他论文未系统报告 sample efficiency。
- **Real-world 任务迁移**: 所有评测是静态 benchmark，未测是否迁移到 agentic tasks。

### 6.4 已解决但未完全共识的问题

- **Length bias 的修复方案**: Dr. GRPO 与 DAPO 独立给出 token-level loss，LitePPO 在 base 上验证有效、instruct 上有限——共识是"存在问题且可修复"，细节仍有分歧。
- **KL penalty 的去留**: 2025 年后多数论文选择 β=0，但 DeepSeek-R1 / DeepSeekMath 保留——可能与 base model 能力相关。
- **Critic vs critic-free**: VAPO / ORZ vs Dr. GRPO / VinePPO 给出相反结论——假设是 base model scale 依赖，需系统实验验证。

---

## 7. 推荐精读列表

按 **影响力 × 启发性 × 可复现性** 三维打分的 top-8：

### Tier S（必读）
1. **DeepSeek-R1** (2501.12948) — ★★★★★
   - 理由: Nature 2025，首次大规模 pure RL 验证；后续所有工作的起点
   - 读点: Section 4 拒绝 neural RM/MCTS/PRM 的推理，R1-Zero 训练曲线 (Figure 2)

2. **DAPO** (2503.14476) — ★★★★★
   - 理由: 业界 baseline，4-trick 集成的标准参考；verl + DAPO-Math-17K 完整开源
   - 读点: Table 1 的逐项 ablation (30 → 36 → 38 → 41 → 42 → 50)

3. **Dr. GRPO** (2503.20783) — ★★★★★
   - 理由: 诊断 GRPO 的 length/std 归一化偏置；COLM 2025
   - 读点: Listing 1 指出 OpenRLHF/verl/trl 的 masked_mean bug；Table 2 对 open-source 实现的批评

### Tier A（强烈推荐）
4. **VAPO** (2504.05118) — ★★★★☆
   - 理由: 逆势反辩 critic 路线；7-trick ablation 最全
   - 读点: Table 1 的 w/o 对比（Value Pretraining -49 / Decoupled GAE -27）

5. **GSPO** (2507.18071) — ★★★★☆
   - 理由: 唯一验证 MoE 稳定性；Qwen3 生产算法
   - 读点: Section 3 MoE expert routing 与 token-level ratio 的矛盾分析

6. **LitePPO** (2508.08221) — ★★★★☆
   - 理由: 4 维度系统 ablation，指出 Clip-Higher 在 base 模型无效（挑战 DAPO）
   - 读点: Section 4 的 ablation 设计哲学；Figure 15 比较曲线

### Tier B（按需读）
7. **ORZ** (2503.24290) — ★★★☆☆
   - 理由: 首个全栈开源大规模 RL reasoning；vanilla PPO 复现 R1-Zero
   - 读点: Figure 7 GRPO 训练崩溃 vs PPO 稳定

8. **VinePPO** (2410.01679) — ★★★☆☆
   - 理由: 提出 value network 在推理近似随机的质疑；ICML 2025
   - 读点: Section 7 action identification 实验（与 VAPO 正反参照）

### Tier C（选读）
- **PRIME** (2502.01456) — 隐式 PRM 感兴趣者
- **REINFORCE++** (2501.03262) — 全局归一化基线的原始提出
- **DeepSeekMath** (2402.03300) — GRPO 起源，历史参考
- **Kimi k1.5** (2501.12599) — long context / multi-modal 路线
- **SimpleRL-Zoo** (2503.18892) — 跨 base model 复现者必读
- **DCPO** (2509.02333) — zero-gradient 视角新颖
- **GTPO/GRPO-S** (2508.04349) — entropy-aware 方向前沿

---

## 附录 · 研究路线建议

### 若你是 RL 算法研究者
- 优先读 Dr. GRPO → DAPO → LitePPO → VAPO → GSPO 的演进线，理解加法 vs 减法 vs critic 三条路线的辩论
- 关注 **LitePPO vs DAPO 在 Clip-Higher 上的矛盾结论**——这是当前文献最值得独立验证的开放问题
- 建议的 follow-up 实验: joint ablation (Clip-Higher × Token-Level Loss × Dynamic Sampling)，用 3-4 个不同 base model 系统化

### 若你是 LLM 工程师
- 开箱即用: LitePPO (ROLL) 或 DAPO (verl)——两个框架质量最高
- 小规模实验: Dr. GRPO（8×A100 27h 可训完 7B）
- 大规模生产: VAPO 路线或 DAPO；MoE 必须选 GSPO
- 跨 base model: 先读 SimpleRL-Zoo 的超参建议

### 若你是学生/新手
- 先完整读懂 **DeepSeekMath (GRPO 起源)** 与 **DeepSeek-R1 (大规模验证)**
- 再读 **Dr. GRPO** 理解 GRPO 的偏置诊断
- 然后读 **DAPO** 体会加法路线
- 最后读 **LitePPO** 回到减法视角
- 这个路径避免被众多 trick 淹没，建立起判断框架

---

*本报告基于 15 篇论文的结构化抽取 + 聚合分析，所有定量数字标注了原文 Table/Figure 来源（见各 JSON 的 `_evidence` 字段）。*
