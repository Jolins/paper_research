# 自动驾驶 RL 数据组织与训练效率 — 横向对比

**研究问题**: 自动驾驶领域强化学习相关数据如何组织，如何提高训练效率
**论文数量**: 20
**生成日期**: 2026-04-06

---

## 1. 总览矩阵

| # | 论文 | Venue | Tier | RL 范式 | 世界模型 | 仿真平台 | 开源 |
|---|------|-------|------|---------|---------|---------|------|
| 1 | AD4RL | ICRA 2024 | T1 | offline RL | - | FLOW/SUMO | code+data |
| 2 | Mining Long Tail | arXiv 2025 | T4 | offline RL | - | Waymax | code+model |
| 3 | ZTRS | arXiv 2025 | T4 | offline RL | - | NAVSIM/HUGSIM | code+model |
| 4 | Three Regimes O2O | arXiv 2025 | T4 | offline-to-online | - | D4RL/MuJoCo | - |
| 5 | Gen-Drive | ICRA 2025 | T1 | online RL (DDPO) | - | nuPlan | - |
| 6 | DiffusionDriveV2 | arXiv 2025 | T4 | online RL (GRPO) | - | NAVSIM | code+model |
| 7 | PGR | ICLR 2025 Oral | T1 | online RL | - | DMControl | code |
| 8 | EDER | IJCAI 2025 | T3 | online RL | - | MuJoCo/Atari/Habitat | code |
| 9 | DreamerAD | arXiv 2026 | T4 | model-based RL | latent (Epona) | NAVSIM | - |
| 10 | AdaWM | ICLR 2025 | T1 | model-based RL | latent (DreamerV3) | CARLA | - |
| 11 | Raw2Drive | NeurIPS 2025 | T1 | model-based RL | latent (dual-RSSM) | CARLA | - |
| 12 | GIGAFLOW | ICML 2025 | T1 | online RL (PPO) | - | GIGAFLOW | - |
| 13 | MindDrive | arXiv 2025 | T4 | online RL (PPO) | - | CARLA | code+model |
| 14 | DiffusionDrive | CVPR 2025 | T1 | 无 (纯 IL) | - | NAVSIM/CARLA | code+model |
| 15 | CurricuVLM | arXiv 2025 | T4 | online RL (TD3) | - | MetaDrive | code |
| 16 | Diverse Curriculum | ICRA 2025 | T1 | online RL (PPO) | - | CARLA | - |
| 17 | InDRiVE | arXiv 2025 | T4 | model-based RL | latent (DreamerV3) | CARLA | - |
| 18 | V-Max | RLC 2025 | T3 | online RL (SAC) | - | Waymax | code |
| 19 | MORL-AD | ICRA 2025 | T1 | online RL (TD3) | - | CARLA | code |
| 20 | Diffusion Planner | ICLR 2025 Oral | T1 | 无 (纯 IL) | - | nuPlan | code+model |

---

## 2. 数据组织维度对比

### 2.1 数据来源与规模

| 论文 | 数据来源 | 数据规模 | 数据质量策略 |
|------|---------|---------|-------------|
| AD4RL | real-world + simulator | 19 数据集, 各~100万 transition | 6 种质量等级 (final/medium/random 等) |
| Mining Long Tail | real-world (WOMD v1.2) | 100k+ 训练场景 | criticality weighting 挖掘长尾 |
| ZTRS | real-world (nuPlan) | 103k 驾驶场景 | 基于 EPDMS 评分筛选 |
| Three Regimes | simulator (D4RL) | D4RL 标准规模 | stability-plasticity 分解 |
| Gen-Drive | real-world (nuPlan) | 450k 训练段 + 5k 偏好场景 | VLM 偏好标注 |
| DiffusionDriveV2 | real-world (nuPlan) | 1,192 训练场景 | GRPO 在线优化 |
| PGR | synthetic + online | 100K 环境步 | diffusion 模型生成优先回放 |
| EDER | simulator (online) | 在线采集 | DPP 多样性采样 |
| DreamerAD | real-world (nuPlan) | 1,192 训练场景 | 20% 数据即达 87.5 EPDMS |
| AdaWM | simulator (CARLA) | Bench2Drive + LB v2 | LoRA 自适应微调 |
| Raw2Drive | simulator (CARLA) | 64 H100 GPU days | 双流世界模型对齐 |
| GIGAFLOW | self-play (无人类数据) | **1.6B km** (9500年经验) | 大规模自博弈 + reward 随机化 |
| MindDrive | simulator (CARLA) | 1000 clips + 234k QA | IL 预训练 + online RL |
| DiffusionDrive | real-world (nuPlan) | NAVSIM navtrain | 截断扩散去噪 |
| CurricuVLM | real-world (WOMD) | 500 场景 (400/100) | VLM 动态课程生成 |
| Diverse Curriculum | simulator (CARLA) | 7 训练场景 | teacher-student 课程 |
| InDRiVE | simulator (CARLA) | 500k 预训练步 | reward-free 内在动机 |
| V-Max | real-world (WOMD) | 41,872 验证场景 | 在线 RL 交互 |
| MORL-AD | simulator (CARLA) | 1M 梯度步 | 偏好条件化训练 |
| Diffusion Planner | real-world (nuPlan+配送) | nuPlan + 200h 配送数据 | classifier guidance |

### 2.2 经验回放与采样策略

| 论文 | 采样策略 | 核心机制 | 效率提升 |
|------|---------|---------|---------|
| PGR | 生成式优先回放 | 条件 diffusion + curiosity/value 引导 | DMControl +11%~60% vs SynthER |
| EDER | 多样性优先回放 | DPP + Cholesky O(b²) | Atari 18/20 最优; Habitat +40% |
| Mining Long Tail | criticality 加权采样 | 不确定性/行为稀有性加权 | 碰撞率 16%→5.5% (3倍降低) |
| AD4RL | 标准离线数据集 | 统一 benchmark 评测 | — (基准工具) |

---

## 3. 训练效率维度对比

### 3.1 方法类型与策略

| 论文 | 策略类型 | 动作空间 | 观测空间 |
|------|---------|---------|---------|
| AD4RL | BC/BCQ/CQL/IQL/EDAC/PLAS | 混合 (连续+离散) | 传感器数值 |
| Mining Long Tail | CQL + Transformer | 连续 2D | vectorized |
| ZTRS | EPO (穷举策略优化) | 离散 16384 轨迹 | raw sensor (RGB) |
| Three Regimes | CalQL/ReBRAC/BC | 连续 | 低维状态 |
| Gen-Drive | diffusion + DDPO | 连续 (acc+yaw) | vectorized |
| DiffusionDriveV2 | diffusion + GRPO | trajectory (20 anchor) | multi-modal (camera+LiDAR) |
| PGR | SAC | 连续 | 状态/latent |
| EDER | DDPG/DQN | 连续/离散 | 高维视觉/状态 |
| DreamerAD | GRPO + BC正则 | trajectory (256词汇) | latent |
| AdaWM | actor-critic (DreamerV3) | 连续 | BEV |
| Raw2Drive | actor-critic | 离散 (39动作) | BEV + raw sensor |
| GIGAFLOW | PPO + 优势过滤 | 离散 (12动作) | vectorized |
| MindDrive | PPO (语言元动作) | 分层 (离散→连续) | multi-modal (camera+text) |
| DiffusionDrive | diffusion (纯IL) | trajectory (20 anchor) | multi-modal (camera+LiDAR) |
| CurricuVLM | TD3 | 连续 2D | LiDAR + 状态 |
| Diverse Curriculum | PPO + TransFuser | 连续 | camera + LiDAR |
| InDRiVE | actor-critic (DreamerV3) | 离散 (9动作) | raw sensor (语义分割) |
| V-Max | SAC/PPO | 连续 | vectorized |
| MORL-AD | PD-MORL TD3 | 连续 2D | vectorized (ResNet特征) |
| Diffusion Planner | diffusion (纯IL) | trajectory (80步) | vectorized |

### 3.2 Reward 设计

| 论文 | Reward 方式 | 冲突处理 |
|------|-----------|---------|
| AD4RL | hand-crafted (5分量加权) | 加权求和 |
| Mining Long Tail | hand-crafted (多目标加权) | criticality 加权 |
| ZTRS | hand-crafted (EPDMS) | 规则评分 |
| Gen-Drive | VLM-assisted + preference | Bradley-Terry model |
| DiffusionDriveV2 | hand-crafted (PDMS子指标) | 截断优势 |
| DreamerAD | learned (自回归密集RM) | 层次化 (安全×乘积 + 任务×加权) |
| AdaWM | hand-crafted (5属性) | 加权求和 |
| Raw2Drive | hand-crafted (Think2Drive) | 继承 |
| GIGAFLOW | hand-crafted + 权重随机化 | reward 权重条件化 |
| MindDrive | hand-crafted (稀疏±1) | 渐进惩罚叠加 |
| CurricuVLM | hand-crafted (3组件) | 加权求和 |
| Diverse Curriculum | hand-crafted + lambda | 自适应 lambda |
| InDRiVE | hand-crafted + intrinsic | 分阶段 (预训练/微调) |
| V-Max | hand-crafted (层次化二值) | 网格搜索权重 |
| MORL-AD | hand-crafted (5维多目标) | 偏好向量运行时调整 |

### 3.3 世界模型与训练加速

| 论文 | 世界模型 | 训练成本 | 关键效率指标 |
|------|---------|---------|-------------|
| DreamerAD | latent (Epona扩散) | RL 阶段 ~8h | **80x 推理加速** (100→1步); 0.03s/帧 |
| AdaWM | latent (DreamerV3 RSSM) | 预训练12h + 微调1h (V100) | 微调仅 1h 即可自适应 |
| Raw2Drive | latent (dual-RSSM) | 64 H100 GPU days | 特权编码器 2ms vs 传感器 600ms |
| InDRiVE | latent (DreamerV3 RSSM) | 500k步预训练 + 10k步微调 | **10k步 few-shot** 接近 510k 全训练 |
| GIGAFLOW | 无 (model-free) | <10天 (8xA100) | 42年经验/h; **<$5/百万km** |
| MindDrive | 无 | 2轮 rollout | RL微调仅 2轮即最优, DS+2.19 |
| V-Max | 无 | 12-48h (L4 GPU) | SAC 25M步最优 vs BC/PPO 200M步; **4609 SPS** |
| Gen-Drive | 无 | 1000步RL微调 | RL微调仅 1000步 |
| DiffusionDriveV2 | 无 | 10 epochs (8xL20) | 2步去噪推理 |
| DiffusionDrive | 无 | — | 去噪 10x缩减; FPS 6x提升; 45 FPS |

### 3.4 课程学习策略

| 论文 | 课程类型 | 核心机制 | 效果 |
|------|---------|---------|------|
| CurricuVLM | VLM-driven | GPT-4o 分析弱点→定制场景 | 碰撞率 39.7%→20.5% |
| Diverse Curriculum | teacher-student | MARL Teacher + lambda难度控制 | SR=0.72 (vs 0.51 对抗Teacher) |
| MindDrive | manual | IL成功路线→RL训练起点 | DS 75.85→78.04 |
| Raw2Drive | manual | 先特权流→后传感器流 | 特权→传感器知识迁移 |
| InDRiVE | 隐式 | reward-free 内在动机预训练 | zero-shot 泛化差距仅 2.45% |

---

## 4. 评测维度对比

### 4.1 闭环评测结果

| 论文 | 平台 | 核心指标 | Driving Score | 碰撞率 |
|------|------|---------|--------------|--------|
| DiffusionDriveV2 | NAVSIM v1 | PDMS **91.2** (SOTA) | — | NC 98.3 |
| DreamerAD | NAVSIM v2 | EPDMS **87.7** (SOTA) | — | NC 98.0 |
| DiffusionDrive | NAVSIM | PDMS 88.1 | CARLA DS 64.27 | 0.08% |
| Diffusion Planner | nuPlan | NR **94.80** (SOTA) | — | ColScore 96.0 |
| GIGAFLOW | 三平台 | 三个 SOTA | nuPlan ~93.8 | nuPlan 1.34% |
| Mining Long Tail | Waymax | 成功率 81.0% | — | **5.5%** (3x↓) |
| V-Max | Waymax | 完成率 97.86% | — | 0.89% |
| MindDrive | CARLA | DS 78.04 (0.5B) | 78.04 / 80.59 | — |
| Raw2Drive | CARLA LB2.0 | DS 71.36 (B2D) | 4.12 (LB2.0) | IS 0.43 |
| MORL-AD | CARLA | DS 42±17% | 42±17% | 0.40±0.43 |
| CurricuVLM | MetaDrive | Crash Rate 20.5% | Reward 48.2 | 20.5% |
| AdaWM | CARLA | 成功率 0.66-0.82 | — | — |

### 4.2 开源情况

| 状态 | 论文 | 数量 |
|------|------|------|
| **code + model/data** | AD4RL, ZTRS, DiffusionDriveV2, DiffusionDrive, MindDrive, Diffusion Planner, Mining Long Tail | 7 |
| **code** | PGR, EDER, CurricuVLM, V-Max, MORL-AD | 5 |
| **无开源** | Three Regimes, Gen-Drive, DreamerAD, AdaWM, Raw2Drive, GIGAFLOW, Diverse Curriculum, InDRiVE | 8 |

---

## 5. 维度分析

### 5.1 RL 范式分布

| 范式 | 数量 | 论文 |
|------|------|------|
| online RL (model-free) | 10 | Gen-Drive, DiffusionDriveV2, PGR, EDER, GIGAFLOW, MindDrive, CurricuVLM, Diverse Curriculum, V-Max, MORL-AD |
| model-based RL | 4 | DreamerAD, AdaWM, Raw2Drive, InDRiVE |
| offline RL | 3 | AD4RL, Mining Long Tail, ZTRS |
| offline-to-online | 1 | Three Regimes |
| 纯 IL (非 RL) | 2 | DiffusionDrive, Diffusion Planner |

### 5.2 仿真平台分布

| 平台 | 数量 | 论文 |
|------|------|------|
| CARLA | 7 | AdaWM, Raw2Drive, MindDrive, Diverse Curriculum, InDRiVE, MORL-AD, GIGAFLOW(评测) |
| NAVSIM / nuPlan | 6 | ZTRS, DiffusionDriveV2, DreamerAD, DiffusionDrive, Gen-Drive, Diffusion Planner |
| Waymax | 3 | Mining Long Tail, V-Max, GIGAFLOW(评测) |
| DMControl/MuJoCo | 3 | PGR, EDER, Three Regimes |
| MetaDrive | 1 | CurricuVLM |
| FLOW/SUMO | 1 | AD4RL |

### 5.3 Reward 设计趋势

| 方式 | 数量 | 趋势 |
|------|------|------|
| hand-crafted | 13 | 仍是主流，但开始融合自适应机制 (权重随机化、偏好条件化) |
| learned reward | 1 | DreamerAD (自回归密集 RM) |
| VLM/preference-based | 1 | Gen-Drive (GPT-4o 偏好标注) |
| 不适用 | 5 | 纯 IL 方法或通用 RL benchmark |

### 5.4 动作空间趋势

| 类型 | 数量 | 说明 |
|------|------|------|
| trajectory (轨迹级) | 5 | ZTRS, DiffusionDriveV2, DreamerAD, DiffusionDrive, Diffusion Planner — **轨迹级输出成为主流** |
| 连续 (低维控制) | 8 | 传统 acc/steer 控制 |
| 离散 | 4 | GIGAFLOW, Raw2Drive, InDRiVE, AD4RL(部分) |
| 分层 | 1 | MindDrive (语言元动作→轨迹) |

---

## 6. 关键发现

### 数据组织

1. **数据质量 > 数据数量**: Mining Long Tail 通过 criticality 加权使碰撞率降低 3 倍; DreamerAD 仅 20% 数据即达 87.5 EPDMS
2. **自博弈可替代人类数据**: GIGAFLOW 完全无人类数据训练 1.6B km，三平台 SOTA
3. **生成式回放是新方向**: PGR (ICLR Oral) 用 diffusion 参数化记忆，打破传统 buffer 范式
4. **Offline RL 数据标准化仍在早期**: AD4RL 是唯一标准化 benchmark，但仅覆盖简单场景

### 训练效率

5. **世界模型显著提升样本效率**: DreamerAD 80x 推理加速; InDRiVE 10k步 few-shot 接近 510k 全训练; AdaWM 1小时微调
6. **RL 微调轮次极少**: Gen-Drive 1000步, MindDrive 2轮, DreamerAD 8小时 — RL 作为 IL 的"精修"工具
7. **VLM/LLM 驱动课程学习**: CurricuVLM 用 GPT-4o 自动生成个性化课程，碰撞率降低 48%
8. **Diffusion + RL 是 2025 主线**: DiffusionDriveV2 (GRPO), Gen-Drive (DDPO), DreamerAD (扩散世界模型) — 扩散模型贯穿数据生成、策略优化、世界建模

### 评测与开源

9. **NAVSIM/nuPlan 成为主流评测**: 6/20 论文使用，取代 CARLA 成为新标杆
10. **开源率 60%**: 12/20 有代码/模型，但顶级工业成果 (GIGAFLOW, Raw2Drive) 未开源
