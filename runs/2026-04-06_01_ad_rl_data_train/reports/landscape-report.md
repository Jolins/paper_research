# 自动驾驶 RL 数据组织与训练效率 — 方向全景报告

**Run ID**: `2026-04-06_01_ad_rl_data_train`
**论文数量**: 20
**时间范围**: 2025–2026
**生成日期**: 2026-04-06

---

## 1. 研究背景与问题定义

### 核心问题

自动驾驶端到端（E2E）系统正从纯模仿学习（IL）向强化学习（RL）或 IL+RL 混合范式演进。这一转变带来两个核心工程与科学问题：

1. **数据组织**：RL 训练所需的数据（offline 数据集、在线交互轨迹、合成场景）如何高效采集、筛选、存储和复用？
2. **训练效率**：如何在有限算力和数据条件下，快速收敛到安全且高性能的驾驶策略？

### 为什么重要

- **安全关键性**：自动驾驶的长尾安全场景（碰撞、违规）极度稀疏，传统均匀采样无法有效覆盖
- **算力瓶颈**：在线 RL 需要海量仿真交互（GIGAFLOW 训练 1.6B km），如何降低算力门槛是工业落地关键
- **范式转折点**：2025 年 Diffusion + RL 的融合，以及 VLA/Foundation Model + RL 微调的兴起，使数据组织和训练效率问题成为该方向的核心技术瓶颈

### 当前主要挑战

| 挑战 | 具体表现 | 相关论文 |
|------|---------|---------|
| 分布外（OOD）问题 | offline 数据无法覆盖所有驾驶场景 | ZTRS, Three Regimes, Mining Long Tail |
| 样本效率低下 | 在线 RL 需要大量交互才能收敛 | DreamerAD, InDRiVE, PGR |
| Reward 设计困难 | 多目标冲突（安全 vs 效率 vs 舒适） | MORL-AD, DreamerAD, GIGAFLOW |
| Sim-to-Real 差距 | 仿真策略难以直接迁移到真实世界 | InDRiVE, AdaWM, Raw2Drive |
| 评测标准不统一 | CARLA/NAVSIM/nuPlan 指标不可比 | AD4RL, V-Max |

---

## 2. 方法分类与演进

### 家族 A：Offline RL 数据利用

**核心思路**：从固定数据集学习策略，避免在线交互的风险和成本。

| 论文 | 子方向 | 关键创新 |
|------|--------|---------|
| AD4RL | benchmark | 首个标准化 AD offline RL 数据集（19 数据集 + 7 算法） |
| Mining Long Tail | 数据质量 | criticality 加权采样，挖掘长尾安全场景（碰撞率 3x↓） |
| ZTRS | 纯 offline RL | 完全抛弃 IL，穷举策略优化（EPO）16384 轨迹候选 |
| Three Regimes | offline-to-online 理论 | stability-plasticity 分解，三范式指导微调策略 |

**优势**：安全（无在线探索风险）、可复现（固定数据集）、成本低
**劣势**：受数据分布限制、OOD 泛化差、难以持续改进
**演进方向**：从纯 offline → offline-to-online → 数据质量优化（criticality weighting）

---

### 家族 B：Model-Based RL / 世界模型

**核心思路**：学习环境动力学模型，在"想象"中训练策略，大幅提升样本效率。

| 论文 | 子方向 | 关键创新 |
|------|--------|---------|
| DreamerAD | 潜在扩散世界模型 | Shortcut Forcing 80x 加速 + 自回归密集 RM |
| AdaWM | 世界模型自适应 | TV距离量化偏移 + LoRA 微调（1h 适配新任务） |
| Raw2Drive | 原始传感器 MBRL | 双流世界模型对齐（特权→传感器知识迁移） |
| InDRiVE | reward-free 预训练 | 潜在集成分歧作为内在动机（zero-shot 泛化差距 2.45%） |

**优势**：样本效率极高（10k 步 few-shot）、可在潜在空间高频交互
**劣势**：世界模型精度有限、训练两阶段复杂度高、对 OOD 场景易产生幻觉
**演进方向**：DreamerV3 → 扩散世界模型 → Shortcut Forcing 加速 → reward-free 探索

---

### 家族 C：Diffusion + RL 融合

**核心思路**：将扩散模型作为策略或规划器，用 RL 信号微调。2025 年最活跃的方向。

| 论文 | 角色 | RL 微调方式 |
|------|------|-----------|
| DiffusionDrive | 扩散策略（纯 IL 基线） | — |
| DiffusionDriveV2 | 扩散策略 + RL | GRPO (Intra/Inter-Anchor) → PDMS 91.2 |
| Gen-Drive | 扩散生成 + RL | DDPO + VLM 偏好 reward |
| Diffusion Planner | 扩散规划器（纯 IL） | classifier guidance（类 reward 推理） |
| DreamerAD | 扩散世界模型 + RL | GRPO 在潜在空间训练 |

**优势**：多模态输出、天然支持不确定性建模、与 reward guidance 自然融合
**劣势**：推理延迟高（需截断/加速）、训练不稳定
**演进方向**：vanilla diffusion → truncated diffusion (实时化) → RL-constrained diffusion → 扩散世界模型

---

### 家族 D：Foundation Model + RL 微调

**核心思路**：先用大规模数据预训练 VLA/视觉模型，再用 RL 做轻量微调。

| 论文 | 基座模型 | RL 微调方式 |
|------|---------|-----------|
| MindDrive | Qwen2-0.5B/3B VLA | 双 LoRA + PPO（DS +2.19） |
| GIGAFLOW | 6M Deep Sets (无预训练) | 大规模自博弈 PPO（1.6B km） |

**优势**：利用预训练知识加速收敛、多任务泛化
**劣势**：VLA 推理延迟高、RL 微调易灾难性遗忘（MindDrive 3 轮后性能下降）
**演进方向**：VLA 预训练 → LoRA RL 微调 → 语言元动作分层决策

---

### 家族 E：经验回放与数据采样

**核心思路**：优化 replay buffer 的存储和采样策略，最大化数据利用率。

| 论文 | 采样准则 | 关键创新 |
|------|---------|---------|
| PGR | curiosity/value 引导 | **用 diffusion 模型生成合成回放**（ICLR Oral） |
| EDER | 多样性 (DPP) | Cholesky 分解降低复杂度 O(b³)→O(b²) |

**优势**：即插即用、与任何 RL 算法兼容
**劣势**：额外计算开销、需要调参
**演进方向**：均匀采样 → 优先级采样 → 多样性采样 → **生成式回放**

---

### 家族 F：课程学习与自适应训练

**核心思路**：控制训练场景的难度和多样性，渐进提升策略能力。

| 论文 | 课程控制者 | 场景调节方式 |
|------|----------|------------|
| CurricuVLM | VLM (GPT-4o) | 分析行为弱点→生成定制场景 |
| Diverse Curriculum | MARL Teacher | lambda 参数控制 NPC 行为对抗度 |

**优势**：针对性强、减少无效训练样本
**劣势**：依赖 VLM API 成本/Teacher 训练开销
**演进方向**：手动课程 → 自动课程 → VLM/LLM 驱动的智能课程

---

## 3. 时间线与趋势

### 2024

- **AD4RL** (ICRA 2024)：填补 AD offline RL benchmark 空白，建立标准化评测基础

### 2025 Q1–Q2

- **Diffusion Planner** (ICLR 2025 Oral)：扩散规划器 + classifier guidance，nuPlan SOTA
- **AdaWM** (ICLR 2025)：世界模型自适应微调，1 小时即可适配新任务
- **PGR** (ICLR 2025 Oral)：生成式回放范式，打破传统 buffer 限制
- **DiffusionDrive** (CVPR 2025 Highlight)：截断扩散实时驾驶，奠定 Diffusion+Driving 基线
- **GIGAFLOW** (ICML 2025)：Apple 大规模自博弈 1.6B km，无人类数据三平台 SOTA
- **Gen-Drive** (ICRA 2025)：NVIDIA VLM 偏好 reward + RL 微调扩散策略
- **MORL-AD** (ICRA 2025)：运行时偏好可调的多目标 RL
- **Diverse Curriculum** (ICRA 2025)：MARL teacher-student 课程
- **V-Max** (RLC 2025)：开源 RL 框架统一 WOMD/nuPlan/Argoverse

### 2025 Q3–Q4

- **DiffusionDriveV2**：GRPO 微调扩散策略，NAVSIM v1 PDMS 91.2 SOTA
- **MindDrive**：首个 VLA + online RL 有效性验证
- **ZTRS**：零模仿纯 offline RL 端到端驾驶
- **Mining Long Tail**：criticality 加权数据挖掘
- **InDRiVE**：reward-free 世界模型预训练
- **Raw2Drive** (NeurIPS 2025)：原始传感器 MBRL，CARLA LB2.0 唯一 RL 方法
- **EDER** (IJCAI 2025)：DPP 多样性经验回放

### 2026 Q1

- **DreamerAD**：潜在扩散世界模型 + Shortcut Forcing 80x 加速，NAVSIM v2 SOTA
- **Three Regimes**：offline-to-online RL 三范式理论框架

### 趋势总结

```
2024          2025 H1              2025 H2              2026
  │              │                    │                    │
  ├─ Benchmark   ├─ Diffusion基线     ├─ RL微调扩散策略     ├─ 世界模型RL加速
  │  (AD4RL)     │  (DiffusionDrive)  │  (DDv2, ZTRS)     │  (DreamerAD)
  │              ├─ 世界模型自适应     ├─ VLA+RL           ├─ O2O理论
  │              │  (AdaWM)           │  (MindDrive)       │  (Three Regimes)
  │              ├─ 生成式回放        ├─ 数据质量优化
  │              │  (PGR)             │  (Long Tail)
  │              ├─ 大规模自博弈      ├─ Reward-free
  │              │  (GIGAFLOW)        │  (InDRiVE)
  │              └─ VLM课程学习
  │                 (CurricuVLM)
```

---

## 4. 评测现状

### 4.1 主流 Benchmark

| 平台 | 类型 | 使用论文数 | 特点 |
|------|------|----------|------|
| **NAVSIM v1/v2** | 非反应式闭环 | 6 | 基于 nuPlan 真实数据；v2 新增 EP 指标；**2025 年新主流** |
| **CARLA** | 反应式闭环 | 7 | 经典仿真器；LB2.0 增加难度；但 sim-to-real gap 大 |
| **nuPlan** | 反应式闭环 | 3 | 真实规划数据；Val14/Test14 标准分割 |
| **Waymax** | 反应式闭环 | 3 | Google Waymo 数据驱动仿真 |
| **Bench2Drive** | 反应式闭环 | 3 | 基于 CARLA 的标准化 E2E 评测 |
| **D4RL** | offline 标准 | 2 | MuJoCo/AntMaze；非驾驶但影响 RL 理论 |
| **MetaDrive** | 反应式闭环 | 1 | 轻量级仿真，支持 WOMD 场景导入 |

### 4.2 SOTA 进展

| 评测基准 | 核心指标 | 当前 SOTA | 论文 | 值 |
|---------|---------|----------|------|-----|
| NAVSIM v1 | PDMS | DiffusionDriveV2 | arXiv 2025 | **91.2** |
| NAVSIM v2 | EPDMS | DreamerAD | arXiv 2026 | **87.7** |
| nuPlan Test14 | NR Score | Diffusion Planner | ICLR 2025 | **94.80** |
| nuPlan Reactive | Score | GIGAFLOW | ICML 2025 | **~93.8** |
| CARLA LB2.0 | DS | Raw2Drive (RL类) | NeurIPS 2025 | **4.12** |
| Bench2Drive | DS | MindDrive (3B) | arXiv 2025 | **80.59** |
| Waymax | 碰撞率 | V-Max | RLC 2025 | **0.89%** |

### 4.3 开环 vs 闭环

- **闭环评测已成共识**：20/20 篇论文均进行了某种形式的闭环评测
- **NAVSIM 的特殊性**：非反应式闭环（NPC 不对 ego 行为做出反应），是"半闭环"
- **真正反应式闭环**：CARLA (7篇)、nuPlan reactive (3篇)、Waymax (3篇)
- **实车验证缺失**：20 篇中 **0 篇** 在真实车辆上验证（GIGAFLOW 声称等效 17.5 年安全驾驶，但仅在仿真中）

---

## 5. 关键发现

### 5.1 方法类型分布

```
Online RL (model-free)  ████████████████████  10 (50%)
Model-based RL          ████████              4  (20%)
Offline RL              ██████                3  (15%)
纯 IL                   ████                  2  (10%)
Offline-to-Online       ██                    1  (5%)
```

**解读**：Online model-free RL 仍是主流（尤其是 PPO/SAC），但 model-based RL 以 4 篇占据了最高性能段位（DreamerAD, Raw2Drive 均为各自平台 SOTA）。

### 5.2 Venue 分布

```
tier_1 (顶会)     ██████████████████████  11 (55%)
tier_3 (重要会议)  ████                    2  (10%)
tier_4 (arXiv)     ██████████████          7  (35%)
```

**解读**：tier_1 占 55%，表明该方向已进入主流顶会视野。7 篇 arXiv 中多数投稿 ICLR 2026 / NeurIPS 2026，预计 2026 年 tier_1 占比将进一步上升。

### 5.3 开源率

```
code + model/data  ██████████████  7  (35%)
code only          ██████████      5  (25%)
无开源             ████████████████ 8  (40%)
```

**解读**：开源率 60%。未开源的 8 篇中包含 GIGAFLOW (Apple)、Raw2Drive、DreamerAD 等高性能工作，反映工业界在核心竞争力上的保守态度。

### 5.4 数据组织的关键趋势

1. **质量 > 数量**：Mining Long Tail 证明 criticality 加权可使碰撞率降低 3 倍；DreamerAD 仅用 20% 数据即达 87.5 EPDMS
2. **自博弈崛起**：GIGAFLOW 证明完全无人类数据的自博弈 RL 可达 SOTA
3. **生成式回放**：PGR 用 diffusion 模型替代传统 replay buffer，开辟新范式
4. **长尾场景挖掘**：从均匀采样→优先级采样→criticality 加权→VLM 自动识别

### 5.5 训练效率的关键趋势

1. **世界模型是最大杠杆**：DreamerAD 80x 加速、InDRiVE 10k 步 few-shot、AdaWM 1h 微调
2. **RL 微调极轻量**：Gen-Drive 1000 步、MindDrive 2 轮、DreamerAD 8h — RL 不是从零训练，而是对 IL/预训练模型的精修
3. **Diffusion 加速是关键瓶颈**：DiffusionDrive 截断 10x、DreamerAD Shortcut Forcing 100x — 实时化是落地前提
4. **VLM/LLM 驱动自动化**：CurricuVLM 用 GPT-4o 自动生成课程，减少人工 reward/场景设计

---

## 6. 研究空白与机会

### 6.1 尚未充分研究的子问题

| 空白领域 | 现状 | 机会 |
|---------|------|------|
| **实车验证** | 0/20 篇有实车结果 | Sim-to-Real pipeline + 安全保障机制 |
| **多智能体 RL** | 仅 Diverse Curriculum 涉及 MARL | 多车协同决策、V2X 通信 |
| **Reward 自动化** | 仅 Gen-Drive 用 VLM 偏好；DreamerAD 用 learned RM | 大规模自动 reward 学习 |
| **在线持续学习** | 无论文关注部署后持续改进 | 流式数据更新、灾难性遗忘缓解 |
| **跨域迁移** | InDRiVE 跨城镇；GIGAFLOW 跨平台 | 系统性 domain adaptation 研究 |

### 6.2 方法间的空白地带

| 组合 | 已有 | 空白 |
|------|------|------|
| 世界模型 + VLA | — | 将 DreamerAD 类世界模型与 MindDrive 类 VLA 结合 |
| 生成式回放 + AD | PGR (通用RL) | 将 PGR 范式引入自动驾驶闭环训练 |
| MORL + 世界模型 | — | 在世界模型想象中做多目标优化 |
| 课程学习 + Offline RL | — | VLM 驱动的 offline 数据课程采样 |
| Diffusion + 世界模型 + RL | DreamerAD (部分) | 统一的扩散世界模型+扩散策略+RL 框架 |

### 6.3 缺失的评测维度

| 维度 | 现状 | 建议 |
|------|------|------|
| **计算效率标准化** | 各论文使用不同硬件和报告方式 | 统一 GPU-hours / SPS 指标 |
| **数据效率曲线** | 仅 DreamerAD 报告数据量-性能关系 | 所有方法应报告 data scaling curve |
| **安全认证指标** | 碰撞率定义不统一 | 统一安全关键场景分类和指标体系 |
| **跨平台可比性** | CARLA/NAVSIM/nuPlan 结果不可比 | 统一评测协议或交叉评测 |
| **长时稳定性** | 仅 GIGAFLOW 报告长时评测 (300万km/事故) | 所有方法应报告长时稳定性 |

---

## 7. 推荐精读列表

按贡献度、venue tier、技术影响力综合排序：

### Tier S — 必读（方向定义性工作）

| # | 论文 | 理由 |
|---|------|------|
| 1 | **GIGAFLOW** (ICML 2025) | 证明纯自博弈 RL 无需人类数据可达 SOTA；1.6B km 训练规模定义了工业上限 |
| 2 | **DreamerAD** (arXiv 2026) | 潜在扩散世界模型 + 80x 加速，NAVSIM v2 SOTA；集成了世界模型+RL+扩散三大趋势 |
| 3 | **Diffusion Planner** (ICLR 2025 Oral) | 扩散规划器基础方法，nuPlan SOTA；classifier guidance 开创了 reward-guided 推理范式 |

### Tier A — 强烈推荐（核心技术突破）

| # | 论文 | 理由 |
|---|------|------|
| 4 | **PGR** (ICLR 2025 Oral) | 生成式回放替代传统 buffer，范式转移；ICLR Oral 认可 |
| 5 | **DiffusionDriveV2** (arXiv 2025) | GRPO 微调扩散策略 NAVSIM SOTA；开源，可复现 |
| 6 | **Raw2Drive** (NeurIPS 2025) | 首个原始传感器 MBRL E2E；双流世界模型对齐机制新颖 |
| 7 | **Mining Long Tail** (arXiv 2025) | 数据质量控制的系统性研究；碰撞率 3x 降低；开源 |
| 8 | **MindDrive** (arXiv 2025) | 首个证明 online RL 对 VLA 有效；开源 |

### Tier B — 推荐（特定子问题重要贡献）

| # | 论文 | 理由 |
|---|------|------|
| 9 | **AdaWM** (ICLR 2025) | 世界模型自适应微调的实用方法 |
| 10 | **InDRiVE** (arXiv 2025) | reward-free 预训练实现 zero-shot 迁移 |
| 11 | **CurricuVLM** (arXiv 2025) | VLM 驱动课程学习开创性工作；开源 |
| 12 | **V-Max** (RLC 2025) | 开源 RL 框架，统一多数据源；实用价值高 |
| 13 | **ZTRS** (arXiv 2025) | 零模仿纯 offline RL 的极端探索；开源 |
| 14 | **Three Regimes** (arXiv 2025) | O2O RL 理论框架，指导微调策略选择 |
| 15 | **AD4RL** (ICRA 2024) | 唯一标准化 benchmark；基础设施价值 |

### Tier C — 参考（方法论补充）

| # | 论文 | 理由 |
|---|------|------|
| 16 | Gen-Drive (ICRA 2025) | VLM 偏好 reward 思路新颖；但未开源 |
| 17 | DiffusionDrive (CVPR 2025) | DDv2 的前置基线；截断扩散基础方法 |
| 18 | MORL-AD (ICRA 2025) | 运行时偏好可调；但评测规模有限 |
| 19 | EDER (IJCAI 2025) | DPP 多样性回放；但非 AD 专用 |
| 20 | Diverse Curriculum (ICRA 2025) | Teacher-student 课程；但场景覆盖有限 |
