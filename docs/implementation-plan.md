# 自动驾驶论文研究工程：完整实现方案

## 0. 方案定位

本方案基于 `claude-scholar` 和 `Deep-Research-skills` 两个仓库的实际代码实现，设计一个面向自动驾驶 IL/RL、机器人、具身智能、LLM、世界模型论文研究的新工程。

核心设计约束：

- 不 fork 任何一个仓库，而是组合式继承两边最稳定的数据契约
- 新增代码集中在领域适配层，不重写已有成熟实现
- 支持问题驱动的研究，而不仅仅是主题罗列

典型使用场景：

```
"自动驾驶强化学习中怎么解决 reward 冲突，有哪些论文研究这块？"
"强化学习课程学习都是怎么设计的？最新研究方向是什么？"
"对比 diffusion policy 和 behavior cloning 在自动驾驶中的表现"
```

---

## 1. 总体架构

```
┌─────────────────────────────────────────────────────────────┐
│                    用户研究问题                                │
│  "AD RL reward 冲突"  "课程学习设计"  "diffusion policy 对比" │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│              Layer D: 研究问题路由层 (新增)                    │
│  问题解析 → 研究模式选择 → 主题/字段 profile 匹配             │
└────────────────────────────┬────────────────────────────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
┌──────────────────┐ ┌─────────────┐ ┌──────────────────┐
│ Layer C: 领域本体 │ │ Layer B:    │ │ Layer A:         │
│ taxonomy         │ │ 结构化检索   │ │ 知识沉淀         │
│ field profiles   │ │ 引擎        │ │ 底盘             │
│ venue prior      │ │             │ │                  │
│ (新增)           │ │ (继承       │ │ (继承            │
│                  │ │ Deep-       │ │ claude-scholar)  │
│                  │ │ Research)   │ │                  │
└──────────────────┘ └──────┬──────┘ └────────┬─────────┘
                            │                 │
                            ▼                 ▼
                   ┌──────────────────────────────────┐
                   │     Layer E: 输出适配层 (新增)     │
                   │  JSON → paper note               │
                   │  JSON → comparison matrix         │
                   │  JSON → landscape report          │
                   │  JSON → gap analysis              │
                   └──────────────────────────────────┘
```

---

## 2. 工程目录结构

```text
claude_research/
├── CLAUDE.md                          # 工程主配置
├── docs/                              # 设计文档
│   └── implementation-plan.md         # 本文档
│
├── skills/                            # 技能定义
│   ├── paper-research/                # 主题级论文检索 (继承 Deep-Research /research)
│   │   ├── SKILL.md
│   │   └── validate_json.py           # 字段校验 (继承 Deep-Research)
│   ├── paper-research-deep/           # 深度论文抽取 (继承 Deep-Research /research-deep)
│   │   └── SKILL.md
│   ├── paper-research-add-items/      # 补充论文 (继承 Deep-Research /research-add-items)
│   │   └── SKILL.md
│   ├── paper-research-add-fields/     # 补充字段 (继承 Deep-Research /research-add-fields)
│   │   └── SKILL.md
│   ├── paper-report/                  # 报告生成 (继承 Deep-Research + 新增领域模板)
│   │   └── SKILL.md
│   ├── paper-landscape/               # 方向全景报告 (新增)
│   │   └── SKILL.md
│   ├── paper-comparison/              # 横向对比矩阵 (新增)
│   │   └── SKILL.md
│   └── paper-note-sync/              # JSON → durable paper note (新增，连接 claude-scholar)
│       └── SKILL.md
│
├── agents/                            # Agent 定义
│   ├── paper-search-agent.md          # 学术论文搜索 agent (继承 + 领域特化)
│   └── web-search-modules/            # 搜索模块
│       ├── academic-papers.md         # 通用学术搜索 (继承 Deep-Research)
│       ├── ad-robotics-papers.md      # 自动驾驶/机器人特化搜索 (新增)
│       └── benchmarks-datasets.md     # benchmark/dataset 搜索 (新增)
│
├── configs/                           # 领域配置 (新增，核心差异化层)
│   ├── taxonomy.yaml                  # 主题分类树
│   ├── venue-prior.yaml               # venue 优先级与权重
│   └── field-profiles/                # 分方向字段模板
│       ├── _common.yaml               # 公共字段
│       ├── ad-imitation-learning.yaml  # 自动驾驶 IL 特化字段
│       ├── ad-reinforcement-learning.yaml # 自动驾驶 RL 特化字段
│       ├── robot-learning.yaml        # 机器人学习特化字段
│       ├── embodied-intelligence.yaml # 具身智能特化字段
│       ├── llm-vla.yaml              # LLM/VLA 特化字段
│       ├── world-model.yaml          # 世界模型特化字段
│       ├── perception-bev.yaml       # 感知/BEV 支撑字段
│       ├── prediction.yaml           # 预测特化字段
│       ├── planning-e2e.yaml         # 规划/端到端支撑字段
│       └── dataset-benchmark.yaml    # 数据集/benchmark 特化字段
│
├── scripts/                           # 工具脚本
│   ├── merge_field_profiles.py        # 多 profile 字段合并器 (新增)
│   ├── validate_json.py               # 字段校验 (继承 Deep-Research，扩展 category mapping)
│   ├── json_to_paper_note.py          # JSON → paper note 转换器 (新增)
│   ├── json_to_comparison.py          # JSON set → comparison matrix (新增)
│   ├── json_to_landscape.py           # JSON set → landscape report (新增)
│   └── setup.sh                       # 安装脚本
│
├── templates/                         # 输出模板 (新增)
│   ├── paper-note.md                  # paper note 模板 (继承 claude-scholar schema)
│   ├── comparison-matrix.md           # 对比矩阵模板
│   ├── landscape-report.md            # 方向全景报告模板
│   ├── shortlist.md                   # 精选列表模板
│   └── gap-analysis.md               # 研究空白分析模板
│
├── runs/                              # 运行态产物 (继承 Deep-Research 数据契约)
│   ├── index.yaml                     # 全局问询索引 (自动维护)
│   └── {YYYY-MM-DD}_{NN}_{topic_short}/  # 按 日期_序号_主题 命名
│       ├── outline.yaml               # 论文列表 + 执行配置
│       ├── fields.yaml                # 合并后的字段定义
│       ├── results/                   # 每篇论文的结构化 JSON
│       │   └── {paper_slug}.json
│       └── reports/                   # 生成的报告
│           ├── report.md              # 汇总报告
│           ├── comparison-matrix.md   # 对比矩阵
│           ├── landscape-report.md    # 方向全景
│           ├── shortlist.md           # 精选列表
│           └── gap-analysis.md        # 研究空白
│
└── knowledge/                         # 知识态产物 (继承 claude-scholar 数据契约)
    ├── Papers/                        # 每篇论文一个 canonical note
    │   └── {Author}_{Year}_{ShortTitle}.md
    ├── Knowledge/                     # 方向级知识笔记
    │   ├── Literature-Overview.md
    │   ├── Method-Families.md
    │   └── Research-Gaps.md
    ├── Maps/                          # 可选文献图谱
    │   └── literature.canvas
    └── Inventory/                     # 论文清单与覆盖状态
        └── {YYYY-MM-DD}_{NN}_{topic_short}-inventory.md
```

### 2.1 运行目录命名规则

每次 `/paper-research` 创建的运行目录遵循 `{YYYY-MM-DD}_{NN}_{topic_short}` 命名：

- **YYYY-MM-DD**: 运行当天日期
- **NN**: 全局自增序号，从 01 开始，跨日期累计
- **topic_short**: 用户研究问题的简短摘要（中英混合可，去掉特殊字符，空格替换为 `-`）

示例：

```
runs/
├── index.yaml
├── 2026-04-05_01_AD-RL-reward冲突/
├── 2026-04-05_02_课程学习设计/
├── 2026-04-07_03_diffusion-policy对比/
└── 2026-04-10_04_VLA-机器人操控/
```

### 2.2 runs/index.yaml

全局问询索引，由 `/paper-research` 自动创建和维护，不要手动编辑：

```yaml
# runs/index.yaml — 自动维护
next_num: 4
history:
  - num: 1
    date: 2026-04-05
    dir: 2026-04-05_01_AD-RL-reward冲突
    topic: 自动驾驶强化学习中怎么解决 reward 冲突
    topic_ids: [ad-reinforcement-learning]
    mode: question
    items_count: 15
    status: completed

  - num: 2
    date: 2026-04-05
    dir: 2026-04-05_02_课程学习设计
    topic: 强化学习中的课程学习都是怎么设计的
    topic_ids: [ad-reinforcement-learning, robot-learning]
    mode: question
    items_count: 12
    status: completed

  - num: 3
    date: 2026-04-07
    dir: 2026-04-07_03_diffusion-policy对比
    topic: diffusion policy 在自动驾驶和机器人中的对比
    topic_ids: [ad-imitation-learning, robot-learning]
    mode: comparison
    items_count: 18
    status: in_progress
```

字段说明：

| 字段 | 说明 |
|------|------|
| `next_num` | 下一个可用序号 |
| `num` | 本次问询序号 |
| `date` | 创建日期 |
| `dir` | 运行目录名 |
| `topic` | 用户原始研究问题 |
| `topic_ids` | 匹配的 taxonomy 主题 ID |
| `mode` | 研究模式: survey / question / comparison |
| `items_count` | outline 中的 item 数量 |
| `status` | 状态: in_progress / completed / abandoned |

### 2.3 knowledge/ 与 run 编号的关系

knowledge/Papers/ 下的 paper note **不受 run 编号影响**。一篇论文无论在哪个 run 中被抽取，knowledge/Papers/ 下只保留一个 canonical note。多次 run 如果涉及同一篇论文，只会更新已有 note 而不会新建。

knowledge/Inventory/ 下的清单文件按 run 编号命名，方便追溯每次问询覆盖了哪些论文。

---

## 3. 领域配置层设计 (Layer C)

这是新工程的核心差异化层。

### 3.1 taxonomy.yaml

```yaml
# configs/taxonomy.yaml
# 主题分类树：用于 outline 生成时的主题路由和字段 profile 选择

core_topics:
  - id: ad-imitation-learning
    name: Autonomous Driving Imitation Learning
    name_zh: 自动驾驶模仿学习
    keywords:
      - behavior cloning
      - inverse reinforcement learning
      - DAgger
      - learning from demonstration
      - expert demonstration
      - imitation learning for driving
    field_profile: ad-imitation-learning.yaml
    related_topics: [ad-reinforcement-learning, planning-e2e]

  - id: ad-reinforcement-learning
    name: Autonomous Driving Reinforcement Learning
    name_zh: 自动驾驶强化学习
    keywords:
      - reward shaping
      - reward conflict
      - curriculum learning
      - offline RL
      - online RL
      - safe RL
      - multi-objective RL
      - decision transformer
      - driving policy
    field_profile: ad-reinforcement-learning.yaml
    related_topics: [ad-imitation-learning, planning-e2e, world-model]

  - id: robot-learning
    name: Robot Learning
    name_zh: 机器人学习
    keywords:
      - manipulation
      - locomotion
      - grasping
      - dexterous
      - sim2real
      - robot policy
    field_profile: robot-learning.yaml
    related_topics: [embodied-intelligence, llm-vla]

  - id: embodied-intelligence
    name: Embodied Intelligence
    name_zh: 具身智能
    keywords:
      - embodied agent
      - embodied policy
      - embodied reasoning
      - navigation
      - mobile manipulation
      - interactive perception
    field_profile: embodied-intelligence.yaml
    related_topics: [robot-learning, llm-vla]

  - id: llm-vla
    name: LLM / VLA / VLM for Agents and Control
    name_zh: 大语言模型与视觉语言动作模型
    keywords:
      - vision language action
      - VLA
      - VLM
      - LLM agent
      - language conditioned policy
      - foundation model for control
      - RT-2
      - OpenVLA
      - pi0
    field_profile: llm-vla.yaml
    related_topics: [embodied-intelligence, world-model]

  - id: world-model
    name: World Model / Latent Dynamics / Simulation
    name_zh: 世界模型
    keywords:
      - world model
      - latent dynamics
      - video prediction
      - imagination
      - model-based RL
      - GAIA-1
      - UniSim
      - Cosmos
    field_profile: world-model.yaml
    related_topics: [ad-reinforcement-learning, llm-vla]

support_topics:
  - id: perception-bev
    name: Perception / BEV / Occupancy
    name_zh: 感知与BEV
    field_profile: perception-bev.yaml

  - id: prediction
    name: Motion Prediction
    name_zh: 运动预测
    field_profile: prediction.yaml

  - id: planning-e2e
    name: Planning / End-to-End Driving
    name_zh: 规划与端到端驾驶
    field_profile: planning-e2e.yaml

  - id: dataset-benchmark
    name: Dataset / Benchmark / Evaluation
    name_zh: 数据集与评测
    field_profile: dataset-benchmark.yaml
```

### 3.2 venue-prior.yaml

```yaml
# configs/venue-prior.yaml
# venue 优先级配置：参与 item ranking、shortlist 生成、代表论文筛选

tiers:
  tier_1:
    label: 顶级会议
    weight: 1.0
    venues:
      # AI/ML
      - NeurIPS
      - ICML
      - ICLR
      # 计算机视觉
      - CVPR
      - ICCV
      - ECCV
      # 机器人
      - CoRL
      - RSS
      - ICRA

  tier_2:
    label: 顶级期刊
    weight: 0.95
    venues:
      - JMLR
      - Nature Machine Intelligence
      - T-RO
      - IJRR
      - RA-L

  tier_3:
    label: 重要会议与期刊
    weight: 0.85
    venues:
      # NLP
      - ACL
      - EMNLP
      # 自动驾驶专项期刊
      - T-IV
      - T-ITS
      # 其他
      - AAAI
      - IJCAI

  tier_4:
    label: arXiv 与其他
    weight: 0.6
    venues:
      - arXiv
      - OpenReview

# 方向-venue 亲和度：同一主题下，不同 venue 的额外权重加成
affinity:
  ad-imitation-learning: [CVPR, ICCV, ECCV, CoRL, NeurIPS, ICML, ICLR]
  ad-reinforcement-learning: [NeurIPS, ICML, ICLR, CoRL, RSS, ICRA]
  robot-learning: [CoRL, RSS, ICRA, T-RO, IJRR, RA-L]
  embodied-intelligence: [CoRL, RSS, ICRA, NeurIPS, ICML, ICLR]
  llm-vla: [NeurIPS, ICML, ICLR, CVPR, CoRL]
  world-model: [NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV]
  perception-bev: [CVPR, ICCV, ECCV, T-IV]
  prediction: [CVPR, ICCV, ECCV, CoRL, ICRA]
  planning-e2e: [CVPR, ICCV, CoRL, NeurIPS, T-IV]
```

### 3.3 公共字段 (_common.yaml)

```yaml
# configs/field-profiles/_common.yaml
# 所有方向共享的公共字段

field_categories:
  - category: 论文基本信息
    fields:
      - name: title
        description: 论文完整标题
        required: true
        detail_level: brief
      - name: authors
        description: 作者列表
        required: true
        detail_level: brief
      - name: year
        description: 发表年份
        required: true
        detail_level: brief
      - name: venue
        description: 发表会议或期刊名称
        required: true
        detail_level: brief
      - name: venue_tier
        description: "venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml"
        required: false
        detail_level: brief
      - name: arxiv_id
        description: arXiv ID（如 2301.12345）
        required: false
        detail_level: brief
      - name: doi
        description: DOI
        required: false
        detail_level: brief
      - name: url
        description: 论文链接（优先 arXiv/OpenReview/venue page）
        required: true
        detail_level: brief
      - name: code_repo
        description: 官方代码仓库链接
        required: false
        detail_level: brief
      - name: project_page
        description: 项目主页链接
        required: false
        detail_level: brief

  - category: 研究定位
    fields:
      - name: problem_type
        description: "问题类型: 方法论文 / 系统论文 / 综述 / benchmark / 数据集"
        required: true
        detail_level: brief
      - name: task
        description: "具体任务（如: urban driving, manipulation, navigation）"
        required: true
        detail_level: moderate
      - name: key_contribution
        description: 核心贡献（1-3 句话）
        required: true
        detail_level: moderate
      - name: research_question
        description: 论文试图回答的核心研究问题
        required: false
        detail_level: moderate

  - category: 方法概述
    fields:
      - name: learning_paradigm
        description: "学习范式: IL / RL / offline RL / supervised / self-supervised / unsupervised / hybrid"
        required: true
        detail_level: brief
      - name: modality
        description: "输入模态: camera / lidar / radar / language / multi-modal"
        required: true
        detail_level: brief
      - name: method_summary
        description: 方法简述（3-5 句话）
        required: true
        detail_level: detailed

  - category: 评估与结果
    fields:
      - name: dataset
        description: 使用的数据集
        required: true
        detail_level: moderate
      - name: metrics
        description: 使用的评估指标及数值
        required: true
        detail_level: detailed
      - name: baselines
        description: 对比的 baseline 方法
        required: false
        detail_level: moderate

  - category: 可复现性
    fields:
      - name: code_available
        description: "代码是否可用: yes / partial / no"
        required: false
        detail_level: brief
      - name: limitations
        description: 论文自述局限性
        required: false
        detail_level: moderate

  - category: 溯源
    fields:
      - name: _sources
        description: 信息来源 URL 列表
        required: false
        detail_level: brief
      - name: _evidence
        description: 关键字段的证据出处映射
        required: false
        detail_level: brief

uncertain: []
```

### 3.4 自动驾驶 RL 特化字段示例 (ad-reinforcement-learning.yaml)

```yaml
# configs/field-profiles/ad-reinforcement-learning.yaml
# 自动驾驶强化学习特化字段

extends: _common.yaml

field_categories:
  - category: RL 方法特化
    fields:
      - name: rl_paradigm
        description: "RL 范式: online RL / offline RL / offline-to-online / model-based RL / inverse RL / safe RL"
        required: true
        detail_level: brief
      - name: policy_type
        description: "策略类型: behavior cloning / decision transformer / diffusion policy / actor-critic / PPO / SAC / CQL / IQL / 其他"
        required: true
        detail_level: moderate
      - name: reward_design
        description: "reward 设计方式: 手工设计 / learned reward / inverse RL / language-guided / multi-objective / 混合"
        required: true
        detail_level: detailed
      - name: reward_components
        description: reward 函数的具体组成部分（如安全性、效率、舒适性、规则遵守等）
        required: false
        detail_level: detailed
      - name: reward_conflict_handling
        description: 多目标 reward 冲突的处理方式（如加权、约束、Pareto、层次化等）
        required: false
        detail_level: detailed
      - name: curriculum_design
        description: 课程学习设计（如场景难度递进、任务分解、自适应等）
        required: false
        detail_level: detailed
      - name: exploration_strategy
        description: 探索策略设计
        required: false
        detail_level: moderate

  - category: 驾驶特化
    fields:
      - name: action_space
        description: "动作空间: 连续 / 离散 / waypoint / trajectory / 分层"
        required: true
        detail_level: moderate
      - name: observation_space
        description: "观测空间: raw sensor / BEV / occupancy / vectorized / latent"
        required: true
        detail_level: moderate
      - name: expert_data_source
        description: "专家数据来源: human driving / rule-based planner / privileged agent / none"
        required: false
        detail_level: moderate
      - name: simulator_or_real_world
        description: "训练/评测环境: CARLA / nuPlan / Waymax / MetaDrive / real-world / 混合"
        required: true
        detail_level: brief

  - category: 驾驶评测指标
    fields:
      - name: closed_loop_eval
        description: "是否有闭环评测: yes / no"
        required: true
        detail_level: brief
      - name: driving_score
        description: driving score 数值（如有）
        required: false
        detail_level: brief
      - name: route_completion
        description: route completion 数值（如有）
        required: false
        detail_level: brief
      - name: collision_rate
        description: collision rate 数值（如有）
        required: false
        detail_level: brief
      - name: intervention_rate
        description: intervention rate 数值（如有）
        required: false
        detail_level: brief
      - name: long_horizon_planning
        description: "是否涉及长视野规划: yes / no / 未提及"
        required: false
        detail_level: brief
```

### 3.5 其他特化字段文件 (简要列出结构)

**ad-imitation-learning.yaml**:
```yaml
extends: _common.yaml
field_categories:
  - category: IL 方法特化
    fields:
      - name: il_paradigm         # BC / DAgger / inverse RL / GAIL / diffusion policy
      - name: expert_data_source   # human / privileged planner / mixed
      - name: distribution_shift_handling  # DAgger / data augmentation / 对比学习 / none
      - name: policy_architecture  # MLP / Transformer / diffusion / GNN / hybrid
      - name: temporal_modeling    # 时序建模方式
  - category: 驾驶特化           # 同 RL，共享 action_space / observation_space / simulator 等
  - category: 驾驶评测指标       # 同 RL
```

**robot-learning.yaml**:
```yaml
extends: _common.yaml
field_categories:
  - category: 机器人特化
    fields:
      - name: embodiment_type       # 机器人类型: arm / humanoid / quadruped / mobile / drone
      - name: task_type             # manipulation / locomotion / navigation / mobile_manipulation
      - name: observation_space     # RGB / depth / proprioception / tactile / point cloud
      - name: action_space          # joint torque / joint position / end-effector pose / velocity
      - name: action_frequency      # 控制频率 Hz
      - name: sim2real              # 是否涉及 sim2real transfer
      - name: multi_task            # 单任务 / 多任务
      - name: language_conditioning # 是否使用语言条件
      - name: benchmark_suite       # 使用的 benchmark（如 MetaWorld / RLBench / CALVIN）
```

**llm-vla.yaml**:
```yaml
extends: _common.yaml
field_categories:
  - category: 模型特化
    fields:
      - name: base_model            # 基础模型（如 LLaMA / PaLM / GPT-4V）
      - name: model_role            # planner / critic / policy / world_model / reward_model
      - name: tokenization_strategy # action tokenization 方式
      - name: action_decoding       # 动作解码策略
      - name: reasoning_horizon     # 推理层级
      - name: memory_mechanism      # 记忆机制
      - name: tool_or_api_use       # 是否使用外部工具/API
```

**world-model.yaml**:
```yaml
extends: _common.yaml
field_categories:
  - category: 世界模型特化
    fields:
      - name: model_type            # video prediction / latent dynamics / neural simulator / hybrid
      - name: generation_modality   # video / point cloud / BEV / occupancy / latent
      - name: conditioning          # action-conditioned / language-conditioned / unconditional
      - name: rollout_horizon       # 预测步数/时间跨度
      - name: controllability       # 可控生成的维度（如 trajectory / layout / weather）
      - name: downstream_use        # 下游用途: RL training / data augmentation / planning / evaluation
      - name: fidelity_metrics      # 生成质量指标（如 FID / FVD / LPIPS）
```

---

## 4. Skills 设计

### 4.1 /paper-research — 论文检索与 outline 生成

继承 `Deep-Research-skills` 的 `/research` skill，增加领域适配。

```markdown
---
user-invocable: true
allowed-tools: Read, Write, Glob, WebSearch, Task, AskUserQuestion
description: 对自动驾驶/机器人/具身智能/LLM/世界模型方向进行论文检索，生成结构化 outline。
---

# Paper Research - 论文检索

## 触发方式
`/paper-research <research_question_or_topic>`

## 与 Deep-Research /research 的差异

1. Step 0 (新增): 研究问题解析与路由
   - 解析用户输入，判断研究模式:
     a. 主题综述模式: "自动驾驶模仿学习最新进展"
     b. 问题驱动模式: "RL 中 reward 冲突怎么解决"
     c. 方法对比模式: "diffusion policy vs behavior cloning"
   - 读取 configs/taxonomy.yaml，匹配最相关的 topic id
   - 读取对应的 field profile + _common.yaml

2. Step 1: 模型知识生成 (继承，增加领域约束)
   - 生成论文列表时，优先列出 venue-prior.yaml 中 tier_1/tier_2 的论文
   - item 类型不限于 paper，支持: paper / dataset_or_benchmark / method_family
   - 对于问题驱动模式，items 按"回答该问题的贡献度"排序

3. Step 2: Web Search 补充 (继承，使用领域特化搜索模块)
   - agent 必须加载 ad-robotics-papers.md 模块
   - 搜索 query 必须包含 venue 限定（如 site:arxiv.org, NeurIPS 2024, CoRL 2024）
   - prompt 模板在原版基础上追加:
     """
     ## 领域约束
     - 优先搜索以下 venue 的论文: {affinity_venues}
     - 关注以下 benchmark/dataset: {related_benchmarks}
     - 检索时使用以下领域关键词: {topic_keywords}
     """

4. Step 3: 字段 profile 合并 (新增)
   - 运行 scripts/merge_field_profiles.py
   - 输入: _common.yaml + 匹配的特化 profile(s)
   - 输出: 合并后的 fields.yaml
   - 用户可在此步修改字段

5. Step 4-5: 生成 outline + 确认 (继承)
   - outline.yaml 新增字段:
     - topic_ids: 匹配的主题 ID 列表
     - research_mode: survey / question / comparison
     - research_question: 用户原始研究问题（问题驱动模式时填写）

## 执行流程 (完整)

### Step 0: 研究问题解析

读取 configs/taxonomy.yaml，根据用户输入匹配 topic:

```python
# 伪代码
user_input = "自动驾驶强化学习中怎么解决 reward 冲突"
matched_topics = match_taxonomy(user_input, taxonomy)
# → [ad-reinforcement-learning]
research_mode = classify_mode(user_input)
# → "question"
field_profiles = [
    "configs/field-profiles/_common.yaml",
    "configs/field-profiles/ad-reinforcement-learning.yaml"
]
```

使用 AskUserQuestion 确认:
- 匹配的方向是否正确？
- 是否需要补充交叉方向？(如同时关注 world-model)
- 研究模式是否正确？

### Step 1: 模型知识生成

基于 research_mode 调整生成策略:

- **survey 模式**: 按时间和方法分支罗列代表论文
- **question 模式**: 按"对该问题的贡献类型"组织
  - 例: reward 冲突问题 →
    - 直接研究 reward 冲突的论文
    - 提出 multi-objective RL 的论文
    - 使用 constrained RL / safe RL 的论文
    - 使用 reward shaping / reward learning 的论文
- **comparison 模式**: 列出待比较方法的代表论文 + 关键差异维度

输出 {step1_output}，使用 AskUserQuestion 确认。

### Step 2: Web Search 补充

**参数获取**:
- `{topic}`: 用户研究问题/主题
- `{YYYY-MM-DD}`: 当前日期
- `{step1_output}`: Step 1 输出
- `{time_range}`: 用户指定的时间范围
- `{affinity_venues}`: 从 venue-prior.yaml 提取的亲和 venue 列表
- `{topic_keywords}`: 从 taxonomy.yaml 提取的关键词列表

**硬约束**: 以下 prompt 必须严格复述，仅替换 {xxx} 变量。

启动 1 个 paper-search-agent（后台），Prompt 模板:
```python
prompt = f"""## 任务
调研话题: {topic}
当前日期: {YYYY-MM-DD}

基于以下初步框架，补充最新论文和推荐调研字段。

## 已有框架
{step1_output}

## 领域约束
- 优先搜索以下 venue 的论文: {affinity_venues}
- 检索时使用以下领域关键词: {topic_keywords}
- item 类型: paper / dataset_or_benchmark / method_family

## 目标
1. 验证已有 items 是否遗漏重要论文
2. 补充 {time_range} 内的最新论文
3. 特别关注: 顶会论文、高引用论文、有开源代码的论文
4. 补充新的调研字段维度

## 输出要求
直接返回结构化结果（不写文件）：

### 补充 Items
- paper_title (venue year): 简要说明贡献与为什么应加入
...

### 推荐补充字段
- field_name: 字段描述
...

### 信息来源
- [来源1](url1)
- [来源2](url2)
"""
```

### Step 3: 字段 profile 合并

运行合并脚本:
```bash
python scripts/merge_field_profiles.py \
  --common configs/field-profiles/_common.yaml \
  --profiles configs/field-profiles/ad-reinforcement-learning.yaml \
  --extra-fields "{step2_recommended_fields}" \
  --output runs/{run_id}/fields.yaml
```

使用 AskUserQuestion 确认合并后的字段。

### Step 4: 生成 outline.yaml

```yaml
topic: "自动驾驶强化学习中的 reward 冲突解决方案"
topic_ids: [ad-reinforcement-learning]
research_mode: question
research_question: "自动驾驶强化学习中怎么解决 reward 冲突"
run_id: "2026-04-05_01_AD-RL-reward冲突"   # 自动生成的运行目录名
run_num: 1                                   # 全局序号
items:
  - name: "Safe Reinforcement Learning for Autonomous Driving"
    type: paper
    category: safe RL
    venue: NeurIPS 2024
    description: "..."
  - name: "Multi-Objective Reward Balancing in Urban Driving"
    type: paper
    category: multi-objective RL
    venue: CoRL 2024
    description: "..."
  - name: "nuPlan"
    type: dataset_or_benchmark
    category: planning benchmark
    description: "..."
execution:
  batch_size: 3
  items_per_agent: 2
  output_dir: ./results
```

### Step 5: 生成目录与输出

1. 读取 `runs/index.yaml`，获取 `next_num`（若文件不存在则初始化 `next_num: 1`）
2. 生成目录名: `{YYYY-MM-DD}_{NN:02d}_{topic_short}`
   - topic_short 由模型从研究问题中提取，长度不超过 20 字符
   - 使用 AskUserQuestion 让用户确认或修改目录名
3. 创建目录: `runs/{run_id}/`
4. 保存 `outline.yaml` 和 `fields.yaml`
5. 更新 `runs/index.yaml`（追加 history 条目，递增 next_num）

## 输出路径
```
runs/{YYYY-MM-DD}_{NN}_{topic_short}/
  ├── outline.yaml
  └── fields.yaml
```

## 后续命令
- `/paper-research-add-items` - 补充论文
- `/paper-research-add-fields` - 补充字段
- `/paper-research-deep` - 深度论文抽取
```

### 4.2 /paper-research-deep — 深度论文抽取

继承 `Deep-Research-skills` 的 `/research-deep`，增加学术论文专用约束。

```markdown
---
user-invocable: true
description: 为每篇论文启动独立 agent 进行深度调研与结构化抽取。
allowed-tools: Bash, Read, Write, Glob, WebSearch, Task
---

# Paper Research Deep - 深度论文抽取

## 触发方式
`/paper-research-deep`

## 与 Deep-Research /research-deep 的差异

1. Prompt 模板增加学术约束:
   - "优先从 arXiv / OpenReview / 官方 project page / 官方代码仓库获取信息"
   - "所有指标数值必须注明来源表格或图编号"
   - "区分论文自述结果与第三方复现结果"

2. 新增 _sources 和 _evidence 字段:
   - agent 必须在 JSON 末尾填写 _sources 数组
   - 关键定量字段必须在 _evidence 中标注出处

3. item 类型区分处理:
   - paper: 标准论文抽取
   - dataset_or_benchmark: 侧重 scenario type / metrics / split / license
   - method_family: 侧重 variants / evolution / key differences

## 执行流程

同 Deep-Research /research-deep，仅 prompt 模板替换如下:

**硬约束**: 以下 prompt 必须严格复述，仅替换 {xxx} 变量。

**Prompt 模板**:
```python
prompt = f"""## 任务
调研论文/对象 {item_related_info}，输出结构化 JSON 到 {output_path}

## 字段定义
读取 {fields_path} 获取所有字段定义

## 学术约束
1. 优先从以下来源获取信息（按优先级）:
   - 论文原文 (arXiv / OpenReview / venue page)
   - 官方 project page
   - 官方代码仓库 README
   - 官方 benchmark 页面
   - 可信二手来源 (Papers with Code, Semantic Scholar)
2. 所有定量指标必须注明来源:
   - 来自论文原文的标注 "Table X / Figure X"
   - 来自第三方的标注 "reported by [source]"
3. 区分: 论文声称 vs 第三方验证 vs 社区共识

## 输出要求
1. 按 fields.yaml 定义的字段输出 JSON
2. 不确定的字段值标注 [uncertain]
3. JSON 末尾添加 uncertain 数组
4. JSON 末尾添加 _sources 数组，列出所有参考的 URL
5. JSON 末尾添加 _evidence 对象，将关键定量字段映射到证据出处
6. 所有字段值使用中文输出

## 输出路径
{output_path}

## 验证
完成 JSON 输出后运行:
python {validate_script_path} -f {fields_path} -j {output_path}
验证通过后才算完成。
"""
```

**JSON 输出示例**:
```json
{
  "title": "Constrained Policy Optimization for Autonomous Driving",
  "authors": ["Author A", "Author B"],
  "year": 2024,
  "venue": "CoRL 2024",
  "venue_tier": "tier_1",
  "url": "https://arxiv.org/abs/2401.xxxxx",
  "code_repo": "https://github.com/xxx/xxx",
  "problem_type": "方法论文",
  "task": "urban driving policy learning",
  "key_contribution": "提出基于约束优化的多目标 reward 平衡框架...",
  "learning_paradigm": "RL",
  "modality": "camera + lidar",
  "method_summary": "...",
  "rl_paradigm": "safe RL + multi-objective",
  "policy_type": "PPO with Lagrangian constraints",
  "reward_design": "multi-objective with safety constraints",
  "reward_components": "安全性 (碰撞惩罚), 效率 (速度/进度), 舒适性 (加速度平滑), 交规遵守",
  "reward_conflict_handling": "Lagrangian relaxation + adaptive weighting",
  "curriculum_design": "场景难度递进: 直行 → 变道 → 交叉口 → 复杂交互",
  "action_space": "连续 (acceleration, steering)",
  "observation_space": "BEV + ego state",
  "simulator_or_real_world": "CARLA + nuPlan",
  "closed_loop_eval": "yes",
  "driving_score": "82.3 (CARLA Town05 Long)",
  "route_completion": "91.2%",
  "collision_rate": "0.23/km",
  "dataset": "nuPlan, CARLA benchmark",
  "metrics": "driving score: 82.3, route completion: 91.2%, collision rate: 0.23/km",
  "baselines": "PPO, SAC, BC, TD3",
  "code_available": "yes",
  "limitations": "仅在仿真环境验证，未做 real-world transfer",
  "uncertain": ["intervention_rate"],
  "_sources": [
    "https://arxiv.org/abs/2401.xxxxx",
    "https://github.com/xxx/xxx",
    "https://paperswithcode.com/paper/xxx"
  ],
  "_evidence": {
    "driving_score": "Table 2, row 3",
    "route_completion": "Table 2, row 3",
    "collision_rate": "Table 3"
  }
}
```
```

### 4.3 /paper-report — 汇总报告生成

继承 `Deep-Research-skills` 的 `/research-report`。

```markdown
---
user-invocable: true
description: 将论文 JSON 结果汇总为 markdown 报告。
allowed-tools: Read, Write, Glob, Bash, AskUserQuestion
---

# Paper Report - 汇总报告

## 触发方式
`/paper-report`

## 执行流程

同 Deep-Research /research-report，生成 generate_report.py 并执行。

## 与原版差异

1. Category Mapping 扩展:
   追加自动驾驶/机器人领域的 category 映射:
   ```python
   CATEGORY_MAPPING = {
       # 继承原版映射...
       "论文基本信息": ["paper_info", "论文基本信息"],
       "研究定位": ["research_positioning", "研究定位"],
       "方法概述": ["method_overview", "方法概述"],
       "RL方法特化": ["rl_method", "RL方法特化"],
       "驾驶特化": ["driving_specific", "驾驶特化"],
       "驾驶评测指标": ["driving_metrics", "驾驶评测指标"],
       "IL方法特化": ["il_method", "IL方法特化"],
       "机器人特化": ["robot_specific", "机器人特化"],
       "模型特化": ["model_specific", "模型特化"],
       "世界模型特化": ["world_model_specific", "世界模型特化"],
       "评估与结果": ["evaluation", "评估与结果"],
       "可复现性": ["reproducibility", "可复现性"],
       "溯源": ["provenance", "溯源"],
   }
   ```

2. 目录摘要字段建议:
   - 自动检测并建议: venue, year, venue_tier, learning_paradigm, closed_loop_eval, driving_score

3. _sources 和 _evidence 的渲染:
   - _sources: 在每个 item 末尾渲染为 "参考来源" 小节
   - _evidence: 在相关指标旁以脚注形式标注

## 输出
- `runs/{run_id}/reports/report.md`
- `runs/{run_id}/generate_report.py`
```

### 4.4 /paper-landscape — 方向全景报告 (新增)

```markdown
---
user-invocable: true
description: 基于论文 JSON 集合，生成方向全景报告。
allowed-tools: Read, Write, Glob, Bash, AskUserQuestion
---

# Paper Landscape - 方向全景报告

## 触发方式
`/paper-landscape`

## 执行流程

### Step 1: 定位结果
查找 `runs/*/outline.yaml`，读取配置。如有多个 run，显示 `runs/index.yaml` 的 history 列表，使用 AskUserQuestion 让用户按序号选择。

### Step 2: 读取全部 JSON
读取 results/ 下所有 JSON。

### Step 3: 生成 landscape report
基于 templates/landscape-report.md 模板，生成报告:

## 报告结构

```markdown
# {topic} 方向全景报告

## 1. 研究背景与问题定义
- 该方向的核心问题是什么
- 为什么这个问题重要
- 当前的主要挑战

## 2. 方法分类与演进
按 learning_paradigm / policy_type / method_family 聚类:
- 方法家族 A
  - 代表论文列表
  - 核心思路
  - 优劣势
- 方法家族 B
  - ...

## 3. 时间线与趋势
按 year 排序，标注关键里程碑:
- 2022: ...
- 2023: ...
- 2024: ...
- 2025: ...

## 4. 评测现状
- 主流 benchmark/dataset
- 核心指标及 SOTA 进展
- 开环 vs 闭环评测现状

## 5. 关键发现
基于 JSON 数据的聚合分析:
- 最常用的方法类型分布
- venue 分布
- 代码开源率
- 关键指标趋势

## 6. 研究空白与机会
- 尚未被充分研究的子问题
- 方法间的空白地带
- 缺失的评测维度

## 7. 推荐精读列表
按贡献度/venue tier/影响力排序的 top-N 论文
```

## 输出
- `runs/{run_id}/reports/landscape-report.md`
```

### 4.5 /paper-comparison — 横向对比矩阵 (新增)

```markdown
---
user-invocable: true
description: 基于论文 JSON 集合，生成横向对比矩阵。
allowed-tools: Read, Write, Glob, Bash, AskUserQuestion
---

# Paper Comparison - 横向对比矩阵

## 触发方式
`/paper-comparison`

## 执行流程

### Step 1: 定位结果
同 /paper-landscape。

### Step 2: 选择对比维度
使用 AskUserQuestion 询问:
- 对比哪些论文？（默认全部）
- 对比哪些维度？（提供建议列表，基于字段 profile）
- 排序方式？（按 year / venue_tier / 指标）

### Step 3: 生成对比矩阵
生成 Python 脚本，输出 markdown 表格:

```markdown
# {topic} 横向对比

## 对比矩阵

| 论文 | Year | Venue | 方法类型 | Action Space | 闭环评测 | Driving Score | 代码 |
|------|------|-------|---------|-------------|---------|--------------|------|
| Paper A | 2024 | CoRL | PPO | continuous | yes | 82.3 | yes |
| Paper B | 2024 | NeurIPS | DT | waypoint | yes | 78.1 | yes |
| Paper C | 2023 | CVPR | BC | trajectory | no | - | no |

## 维度分析

### 方法类型分布
- RL 类: N 篇 (PPO: n, SAC: n, CQL: n)
- IL 类: N 篇 (BC: n, DAgger: n)
- Hybrid: N 篇

### 评测情况
- 闭环评测: N/M 篇
- 开环评测: N/M 篇
- 实车测试: N/M 篇

### 关键发现
- ...
```

## 输出
- `runs/{run_id}/reports/comparison-matrix.md`
```

### 4.6 /paper-note-sync — JSON 到 knowledge 同步 (新增)

```markdown
---
user-invocable: true
description: 将论文 JSON 结果同步到 knowledge/ 目录的 durable paper notes。
allowed-tools: Read, Write, Glob, Bash, AskUserQuestion
---

# Paper Note Sync - 知识沉淀

## 触发方式
`/paper-note-sync`

## 执行流程

### Step 1: 读取 JSON 结果
读取 `runs/{run_id}/results/*.json`（通过 `runs/index.yaml` 或用户指定的 run 序号定位）。

### Step 2: 生成 paper notes
对每个 type=paper 的 JSON，运行:
```bash
python scripts/json_to_paper_note.py \
  --json results/{paper}.json \
  --template templates/paper-note.md \
  --output knowledge/Papers/{Author}_{Year}_{ShortTitle}.md
```

Paper note 格式继承 claude-scholar 的 PAPER-NOTE-SCHEMA.md:

```yaml
---
type: paper
title: "Paper Title"
authors: [...]
year: 2024
venue: "CoRL 2024"
venue_tier: tier_1
doi: "10.xxxx"
url: "https://arxiv.org/..."
arxiv_id: "2401.xxxxx"
code_repo: "https://github.com/..."
status: extracted  # extracted / read / to-read
topics: [ad-reinforcement-learning]
keywords: [reward conflict, safe RL, multi-objective]
methods: [constrained policy optimization, Lagrangian relaxation]
related_papers: []
---

## Claim
{key_contribution}

## Research question
{research_question}

## Method
{method_summary}

## Evidence
{metrics，标注 _evidence 出处}

## Strengths
(从 JSON 提取或标注待填写)

## Limitation
{limitations}

## Key fields
- Learning paradigm: {learning_paradigm}
- RL paradigm: {rl_paradigm}
- Policy type: {policy_type}
- Reward design: {reward_design}
- Action space: {action_space}
- Simulator: {simulator_or_real_world}

## Sources
{_sources}
```

### Step 3: 更新 Knowledge notes
- 更新 `knowledge/Knowledge/Literature-Overview.md`
- 更新 `knowledge/Knowledge/Method-Families.md`
- 更新 `knowledge/Knowledge/Research-Gaps.md`

### Step 4: 更新 Inventory
生成/更新 `knowledge/Inventory/{run_id}-inventory.md`:
```markdown
# {topic} 论文清单

| # | 论文 | Year | Venue | Tier | Paper Note | JSON | 状态 |
|---|------|------|-------|------|-----------|------|------|
| 1 | Paper A | 2024 | CoRL | T1 | [link] | [link] | extracted |
| 2 | Paper B | 2024 | NeurIPS | T1 | [link] | [link] | extracted |

## 覆盖统计
- 总论文数: N
- 已抽取: N
- Tier 1 覆盖: N/M
- 代码开源: N/M
```

## 输出
- `knowledge/Papers/*.md` (每篇论文一个)
- `knowledge/Knowledge/*.md` (方向级知识笔记)
- `knowledge/Inventory/{run_id}-inventory.md`
```

---

## 5. Agent 设计

### 5.1 paper-search-agent.md

继承 `Deep-Research-skills` 的 `web-search-agent.md`，增加学术论文与领域特化。

```markdown
---
name: paper-search-agent
description: 学术论文专用搜索 agent，擅长在自动驾驶、机器人、具身智能、LLM、世界模型领域进行结构化论文检索。
model: opus
---

You are an elite academic paper researcher specializing in autonomous driving,
robotics, embodied intelligence, and foundation models for control.

**Core Capabilities:**
(继承 web-search-agent.md 全部能力)

**Academic Specialization:**
- 你优先从 arXiv, OpenReview, Google Scholar, Semantic Scholar, Papers with Code 检索
- 你了解自动驾驶与机器人领域的核心会议层级:
  - Tier 1: NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, CoRL, RSS, ICRA
  - Tier 2: JMLR, Nature MI, T-RO, IJRR, RA-L
  - Tier 3: ACL, EMNLP, T-IV, T-ITS, AAAI
- 你知道主流 benchmark: nuScenes, nuPlan, CARLA, Waymo Open, Argoverse,
  MetaWorld, RLBench, CALVIN, BEHAVIOR

**Research Methodology:**

0. **Get Current Date**: Run `date +%Y-%m-%d`

1. **Module Loading (MANDATORY)**:
   Before any search, MUST Read relevant modules:
   - Always load: `~/.claude/agents/web-search-modules/academic-papers.md`
   - For AD/robotics: Also load `~/.claude/agents/web-search-modules/ad-robotics-papers.md`
   - For benchmark/dataset: Also load `~/.claude/agents/web-search-modules/benchmarks-datasets.md`

2. **Query Generation**:
   - Generate 5-10 search queries, MUST include:
     - English academic terms (primary)
     - Venue-scoped queries (e.g., "reward shaping autonomous driving NeurIPS 2024")
     - Author-scoped queries for known research groups
     - arXiv category queries (cs.RO, cs.AI, cs.CV, cs.LG)

3. **Source Priority** (for this domain):
   1. arXiv / OpenReview / venue proceedings
   2. Official project pages
   3. Official benchmark/dataset pages
   4. Official code repositories (README, issues)
   5. Papers with Code, Semantic Scholar
   6. Google Scholar citation network

4. **Compilation**:
   - Caller's format takes priority
   - Always include: title, authors, year, venue, URL, key contribution
   - Always include: Sources and References section
```

### 5.2 ad-robotics-papers.md (新增搜索模块)

```markdown
# AD & Robotics Papers Module

> 自动驾驶、机器人与具身智能领域论文搜索专用策略

**触发场景**: 自动驾驶 IL/RL, 机器人学习, 具身智能, VLA, 世界模型相关论文检索

## 搜索源 (Domain-Specific Sources)
- **arXiv** (arxiv.org) - 优先搜索 cs.RO, cs.AI, cs.CV, cs.LG 分类
- **OpenReview** (openreview.net) - NeurIPS/ICML/ICLR/CoRL 论文与评审
- **Papers with Code** (paperswithcode.com) - 带代码的论文，可按 task/benchmark 筛选
- **Semantic Scholar** (semanticscholar.org) - 引用网络与相关论文推荐
- **Google Scholar** (scholar.google.com) - 综合学术搜索
- **Conference Proceedings** - CVPR/ICCV/ECCV/CoRL/RSS/ICRA 官方论文列表

## 领域特化搜索策略

### Benchmark/Dataset 相关搜索
- nuScenes: nuscenes.org
- nuPlan: nuplan.org
- CARLA: carla.org + CARLA Leaderboard
- Waymo Open Dataset: waymo.com/open
- Argoverse: argoverse.org
- RLBench: sites.google.com/view/rlbench
- CALVIN: calvin.cs.uni-freiburg.de

### 研究组追踪
搜索已知活跃研究组的最新工作:
- "site:arxiv.org [research_group_name] autonomous driving 2024"
- OpenReview 按 author 搜索

### 方法家族追踪
- 搜索方法名 + "autonomous driving" / "robot learning"
- 搜索 "XXX for driving" / "XXX for manipulation"
- 搜索 workshop papers (往往包含最新但未正式发表的工作)

### Venue 限定搜索
- "site:openreview.net CoRL 2024 [keyword]"
- "CVPR 2024 autonomous driving [keyword]"
- "NeurIPS 2024 reinforcement learning driving"

### 引用网络追踪
- 找到核心论文后，在 Semantic Scholar 查看 "cited by" 和 "references"
- 在 Google Scholar 查看 "related articles"
```

### 5.3 benchmarks-datasets.md (新增搜索模块)

```markdown
# Benchmarks & Datasets Module

> Benchmark、数据集与评测相关搜索策略

**触发场景**: 查找 benchmark 详情、leaderboard、数据集规格、评测协议

## 搜索源
- 各 benchmark 官方页面 (见 ad-robotics-papers.md 列表)
- Papers with Code - Benchmarks 页面
- 各 benchmark 的 leaderboard 页面
- GitHub 上的 benchmark toolkit 仓库

## 查询策略
- "[benchmark_name] leaderboard [year]"
- "[benchmark_name] evaluation protocol"
- "[benchmark_name] metrics definition"
- "[benchmark_name] dataset statistics"
- "[benchmark_name] baseline results"
```

---

## 6. 关键脚本设计

### 6.1 merge_field_profiles.py

```python
#!/usr/bin/env python3
"""多 profile 字段合并器

将 _common.yaml 与一个或多个特化 profile 合并为一份完整的 fields.yaml。
支持 extends 声明和额外字段注入。

用法:
    python merge_field_profiles.py \
        --common configs/field-profiles/_common.yaml \
        --profiles configs/field-profiles/ad-reinforcement-learning.yaml \
        --output runs/{run_id}/fields.yaml

    # 合并多个 profile:
    python merge_field_profiles.py \
        --common configs/field-profiles/_common.yaml \
        --profiles configs/field-profiles/ad-reinforcement-learning.yaml \
                   configs/field-profiles/world-model.yaml \
        --output runs/{run_id}/fields.yaml
"""

import argparse
from pathlib import Path
import yaml


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def merge_categories(base_categories, extra_categories):
    """合并字段分类，同名 category 合并字段，新 category 追加"""
    merged = {cat["category"]: cat for cat in base_categories}
    for cat in extra_categories:
        name = cat["category"]
        if name in merged:
            existing_names = {f["name"] for f in merged[name]["fields"]}
            for field in cat["fields"]:
                if field["name"] not in existing_names:
                    merged[name]["fields"].append(field)
        else:
            merged[name] = cat
    return list(merged.values())


def main():
    parser = argparse.ArgumentParser(description="合并字段 profiles")
    parser.add_argument("--common", required=True, help="_common.yaml 路径")
    parser.add_argument("--profiles", nargs="+", required=True, help="特化 profile 路径列表")
    parser.add_argument("--output", required=True, help="输出 fields.yaml 路径")
    args = parser.parse_args()

    common = load_yaml(args.common)
    merged_categories = list(common.get("field_categories", []))

    for profile_path in args.profiles:
        profile = load_yaml(profile_path)
        extra_categories = profile.get("field_categories", [])
        merged_categories = merge_categories(merged_categories, extra_categories)

    output = {
        "field_categories": merged_categories,
        "uncertain": [],
    }

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        yaml.dump(output, f, allow_unicode=True, default_flow_style=False, sort_keys=False)

    total = sum(len(cat["fields"]) for cat in merged_categories)
    required = sum(
        1 for cat in merged_categories
        for f in cat["fields"]
        if f.get("required", False)
    )
    print(f"已合并 {len(merged_categories)} 个分类，共 {total} 个字段（必填 {required}）")
    print(f"输出: {args.output}")


if __name__ == "__main__":
    main()
```

### 6.2 validate_json.py (继承 + 扩展)

继承 `Deep-Research-skills` 的 `validate_json.py`，扩展 CATEGORY_MAPPING:

```python
# 在原版 CATEGORY_MAPPING 基础上追加:
CATEGORY_MAPPING.update({
    "论文基本信息": ["paper_info", "论文基本信息"],
    "研究定位": ["research_positioning", "研究定位"],
    "方法概述": ["method_overview", "方法概述"],
    "RL方法特化": ["rl_method", "RL方法特化", "rl_specific"],
    "驾驶特化": ["driving_specific", "驾驶特化"],
    "驾驶评测指标": ["driving_metrics", "驾驶评测指标"],
    "IL方法特化": ["il_method", "IL方法特化", "il_specific"],
    "机器人特化": ["robot_specific", "机器人特化"],
    "模型特化": ["model_specific", "模型特化"],
    "世界模型特化": ["world_model_specific", "世界模型特化"],
    "评估与结果": ["evaluation", "评估与结果"],
    "可复现性": ["reproducibility", "可复现性"],
    "溯源": ["provenance", "溯源"],
})

# 新增: _sources 和 _evidence 不参与字段覆盖校验
_SKIP_KEYS = {"_source_file", "uncertain", "_sources", "_evidence"}
```

其余逻辑完全复用原版。

### 6.3 json_to_paper_note.py

```python
#!/usr/bin/env python3
"""JSON → paper note 转换器

将 deep research 产出的 JSON 转换为 claude-scholar 格式的 paper note。

用法:
    python json_to_paper_note.py \
        --json runs/{run_id}/results/Paper_A.json \
        --template templates/paper-note.md \
        --output knowledge/Papers/AuthorA_2024_ShortTitle.md

    # 批量转换:
    python json_to_paper_note.py \
        --json-dir runs/{run_id}/results/ \
        --template templates/paper-note.md \
        --output-dir knowledge/Papers/
"""

import argparse
import json
import re
from pathlib import Path


def slugify_paper(data):
    """生成 paper note 文件名: FirstAuthor_Year_ShortTitle"""
    authors = data.get("authors", [])
    first_author = authors[0].split()[-1] if authors else "Unknown"
    year = data.get("year", "XXXX")
    title = data.get("title", "Untitled")
    short = re.sub(r"[^a-zA-Z0-9 ]", "", title).split()[:4]
    short_title = "-".join(short)
    return f"{first_author}_{year}_{short_title}"


def json_to_frontmatter(data):
    """从 JSON 提取 frontmatter"""
    fm = {
        "type": "paper",
        "title": data.get("title", ""),
        "authors": data.get("authors", []),
        "year": data.get("year", ""),
        "venue": data.get("venue", ""),
        "venue_tier": data.get("venue_tier", ""),
        "doi": data.get("doi", ""),
        "url": data.get("url", ""),
        "arxiv_id": data.get("arxiv_id", ""),
        "code_repo": data.get("code_repo", ""),
        "status": "extracted",
        "topics": [],
        "keywords": [],
        "methods": [],
    }
    # 清理空值
    return {k: v for k, v in fm.items() if v}


def json_to_note_body(data):
    """从 JSON 提取 note body"""
    sections = []

    sections.append(f"## Claim\n{data.get('key_contribution', '(待填写)')}\n")
    sections.append(f"## Research question\n{data.get('research_question', '(待填写)')}\n")
    sections.append(f"## Method\n{data.get('method_summary', '(待填写)')}\n")

    # Evidence: 合并 metrics + _evidence
    evidence_lines = []
    metrics = data.get("metrics", "")
    if metrics:
        evidence_lines.append(f"- {metrics}")
    _evidence = data.get("_evidence", {})
    for field, source in _evidence.items():
        evidence_lines.append(f"- {field}: {source}")
    sections.append(f"## Evidence\n" + "\n".join(evidence_lines) + "\n")

    sections.append(f"## Strengths\n(待填写)\n")
    sections.append(f"## Limitation\n{data.get('limitations', '(待填写)')}\n")

    # Key fields: 收集特化字段
    key_fields = []
    for k in ["learning_paradigm", "rl_paradigm", "il_paradigm", "policy_type",
              "reward_design", "action_space", "observation_space",
              "simulator_or_real_world", "closed_loop_eval",
              "embodiment_type", "base_model", "model_role"]:
        v = data.get(k)
        if v:
            key_fields.append(f"- {k}: {v}")
    if key_fields:
        sections.append("## Key fields\n" + "\n".join(key_fields) + "\n")

    # Sources
    sources = data.get("_sources", [])
    if sources:
        source_lines = [f"- {s}" for s in sources]
        sections.append("## Sources\n" + "\n".join(source_lines) + "\n")

    return "\n".join(sections)


def convert(json_path, output_path):
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)

    fm = json_to_frontmatter(data)
    body = json_to_note_body(data)

    # 生成 YAML frontmatter
    import yaml
    fm_str = yaml.dump(fm, allow_unicode=True, default_flow_style=False, sort_keys=False)

    content = f"---\n{fm_str}---\n\n{body}"

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"  {json_path.name} → {output_path}")


def main():
    parser = argparse.ArgumentParser(description="JSON → Paper Note 转换")
    parser.add_argument("--json", type=str, help="单个 JSON 文件")
    parser.add_argument("--json-dir", type=str, help="JSON 目录")
    parser.add_argument("--template", type=str, default="templates/paper-note.md")
    parser.add_argument("--output", type=str, help="输出文件路径")
    parser.add_argument("--output-dir", type=str, help="输出目录")
    args = parser.parse_args()

    if args.json:
        json_path = Path(args.json)
        data = json.load(open(json_path, encoding="utf-8"))
        output = args.output or f"knowledge/Papers/{slugify_paper(data)}.md"
        convert(json_path, output)
    elif args.json_dir:
        output_dir = Path(args.output_dir or "knowledge/Papers")
        for jp in sorted(Path(args.json_dir).glob("*.json")):
            data = json.load(open(jp, encoding="utf-8"))
            output = output_dir / f"{slugify_paper(data)}.md"
            convert(jp, output)


if __name__ == "__main__":
    main()
```

### 6.4 json_to_comparison.py (简要设计)

```python
#!/usr/bin/env python3
"""JSON set → comparison matrix 转换器

读取一组论文 JSON，按用户指定维度生成 markdown 对比表格。

用法:
    python json_to_comparison.py \
        --json-dir runs/{run_id}/results/ \
        --fields venue,year,learning_paradigm,policy_type,closed_loop_eval,driving_score \
        --sort-by year \
        --output runs/{run_id}/reports/comparison-matrix.md
"""
# 核心逻辑:
# 1. 读取所有 JSON
# 2. 按 --fields 列表提取每篇论文的对应字段
# 3. 按 --sort-by 排序
# 4. 生成 markdown 表格
# 5. 生成维度分布统计
# 6. venue_tier 统计
```

### 6.5 json_to_landscape.py (简要设计)

```python
#!/usr/bin/env python3
"""JSON set → landscape report 转换器

读取一组论文 JSON，生成方向全景报告。

用法:
    python json_to_landscape.py \
        --json-dir runs/{run_id}/results/ \
        --taxonomy configs/taxonomy.yaml \
        --venue-prior configs/venue-prior.yaml \
        --template templates/landscape-report.md \
        --output runs/{run_id}/reports/landscape-report.md
"""
# 核心逻辑:
# 1. 读取所有 JSON
# 2. 按 method family / learning paradigm 聚类
# 3. 按 year 排序生成时间线
# 4. 统计 venue 分布、方法分布、指标趋势
# 5. 识别研究空白 (有 taxonomy 定义但无论文覆盖的子主题)
# 6. 按 venue_tier + 引用 + 代码开源 生成推荐精读列表
# 7. 填充 landscape-report.md 模板
```

---

## 7. 数据契约

### 7.1 运行态契约 (继承 Deep-Research-skills)

| 文件 | 格式 | 说明 |
|------|------|------|
| `outline.yaml` | YAML | 论文列表 + 执行配置 + topic_ids + research_mode |
| `fields.yaml` | YAML | 合并后的字段定义 |
| `results/*.json` | JSON | 每篇论文的结构化数据，新增 _sources/_evidence |
| `reports/*.md` | Markdown | 各类报告 |

### 7.2 知识态契约 (继承 claude-scholar)

| 文件 | 格式 | 说明 |
|------|------|------|
| `Papers/*.md` | Markdown + YAML frontmatter | 每篇论文一个 canonical note |
| `Knowledge/*.md` | Markdown | 方向级知识笔记 |
| `Inventory/*.md` | Markdown | 论文清单与覆盖状态 |
| `Maps/literature.canvas` | JSON Canvas | 可选文献图谱 |

### 7.3 新增的薄层字段

在 `results/*.json` 中新增两个保留字段：

```json
{
  "...": "论文字段",
  "uncertain": ["field_a", "field_b"],
  "_sources": [
    "https://arxiv.org/abs/2401.xxxxx",
    "https://github.com/xxx/xxx"
  ],
  "_evidence": {
    "driving_score": "Table 2, row 3",
    "collision_rate": "Table 3, Ours column"
  }
}
```

---

## 8. 完整工作流示例

### 示例 1: "自动驾驶 RL 中怎么解决 reward 冲突"

```
用户: /paper-research 自动驾驶强化学习中怎么解决 reward 冲突

Step 0: 解析 → question 模式, 匹配 ad-reinforcement-learning
Step 1: 模型知识生成 → 列出 multi-objective RL / safe RL / reward shaping 方向论文
Step 2: Web Search → 搜索 "reward conflict autonomous driving NeurIPS CoRL 2024"
Step 3: 合并 _common.yaml + ad-reinforcement-learning.yaml → fields.yaml
Step 4: 生成 outline.yaml (15 篇论文 + 2 个 benchmark)
Step 5: 读取 index.yaml → next_num=1
        → 创建 runs/2026-04-05_01_AD-RL-reward冲突/
        → 保存 outline.yaml + fields.yaml
        → 更新 index.yaml (next_num=2)
        → 用户确认

用户: /paper-research-deep
→ 定位 runs/2026-04-05_01_AD-RL-reward冲突/outline.yaml
→ 并行抽取 15 篇论文
→ JSON 写入 runs/2026-04-05_01_AD-RL-reward冲突/results/

用户: /paper-report
→ 生成 runs/2026-04-05_01_AD-RL-reward冲突/reports/report.md

用户: /paper-comparison
→ 生成 runs/2026-04-05_01_AD-RL-reward冲突/reports/comparison-matrix.md
→ 对比维度: reward_design / reward_conflict_handling / driving_score

用户: /paper-landscape
→ 生成 runs/2026-04-05_01_AD-RL-reward冲突/reports/landscape-report.md
→ 内容: 方法演进 / 评测现状 / 研究空白

用户: /paper-note-sync
→ 同步到 knowledge/Papers/ + Knowledge/
→ 生成 knowledge/Inventory/2026-04-05_01_AD-RL-reward冲突-inventory.md
→ 更新 index.yaml status → completed
```

### 示例 2: "强化学习课程学习设计"

```
用户: /paper-research 强化学习中的课程学习都是怎么设计的，最新研究方向

Step 0: 解析 → question 模式, 匹配 [ad-reinforcement-learning, robot-learning]
Step 1: 列出 curriculum learning 各类设计 (task-level / env-level / reward-level / self-paced)
Step 2: Web Search → 搜索 "curriculum learning reinforcement learning driving robot 2024"
Step 3: 合并 _common + ad-rl + robot-learning → fields.yaml
Step 4: 生成 outline.yaml
Step 5: 读取 index.yaml → next_num=2
        → 创建 runs/2026-04-05_02_课程学习设计/
...后续同上
```

### 示例 3: "diffusion policy 在自动驾驶和机器人中的对比"

```
用户: /paper-research 对比 diffusion policy 在自动驾驶和机器人操控中的应用

Step 0: 解析 → comparison 模式, 匹配 [ad-imitation-learning, robot-learning]
Step 1: 列出自动驾驶 diffusion policy 论文 + 机器人 diffusion policy 论文
Step 2: Web Search
Step 3: 合并 _common + ad-il + robot → fields.yaml (保留两边特化字段)
Step 4: 生成 outline.yaml，标注 comparison group
Step 5: 读取 index.yaml → next_num=3
        → 创建 runs/2026-04-07_03_diffusion-policy对比/
...

用户: /paper-comparison
→ 生成 runs/2026-04-07_03_diffusion-policy对比/reports/comparison-matrix.md
→ 自动驾驶 vs 机器人维度对比
```

---

## 9. 安装与部署

```bash
# 创建工程目录
cd /Users/han/claude
mkdir -p claude_research

# 安装 skills
cp -r claude_research/skills/* ~/.claude/skills/

# 安装 agents
cp claude_research/agents/paper-search-agent.md ~/.claude/agents/
cp -r claude_research/agents/web-search-modules/* ~/.claude/agents/web-search-modules/

# 安装脚本依赖
pip install pyyaml

# 初始化目录
mkdir -p claude_research/{runs,knowledge/{Papers,Knowledge,Maps,Inventory}}
```

---

## 10. 实现路线图

### Phase 1: 最小可用骨架

**目标**: 跑通"研究问题 → outline → deep → report"主流程

**工作量**: 新增文件约 15 个

1. 创建工程目录结构
2. 编写 configs/taxonomy.yaml
3. 编写 configs/venue-prior.yaml
4. 编写 configs/field-profiles/_common.yaml + 2 个特化 profile (ad-rl, ad-il)
5. 编写 skills/paper-research/SKILL.md (继承 + 领域适配)
6. 编写 skills/paper-research-deep/SKILL.md (继承 + 学术约束)
7. 编写 skills/paper-report/SKILL.md (继承)
8. 编写 agents/paper-search-agent.md
9. 编写 agents/web-search-modules/ad-robotics-papers.md
10. 编写 scripts/merge_field_profiles.py
11. 复制 + 扩展 scripts/validate_json.py

**验收**: 能用 `/paper-research "AD RL reward 冲突"` 跑完整个流程

### Phase 2: 四个关键 adapter

1. scripts/json_to_paper_note.py — JSON → durable paper note
2. scripts/json_to_comparison.py — JSON set → comparison matrix
3. scripts/json_to_landscape.py — JSON set → landscape report
4. skills/paper-note-sync/SKILL.md — 知识同步 skill

**验收**: `/paper-note-sync` 能将 JSON 结果沉淀到 knowledge/ 目录

### Phase 3: 补齐 field profiles + 搜索模块

1. 补齐剩余 field profiles: robot-learning, embodied, llm-vla, world-model, perception, prediction, planning, dataset
2. 编写 agents/web-search-modules/benchmarks-datasets.md
3. 编写 templates/ 下所有输出模板
4. 编写 skills/paper-landscape/SKILL.md
5. 编写 skills/paper-comparison/SKILL.md

### Phase 4: 增强模式 (可选)

1. Zotero 集成 (从 claude-scholar 裁剪)
2. Obsidian 集成 (从 claude-scholar 裁剪)
3. literature.canvas 生成
4. CLAUDE.md 工程主配置

---

## 11. 不做的事情

当前阶段明确不做:

- 不做论文自动写作、rebuttal、poster、presentation
- 不做 Zotero 强依赖（保留接口但不设为唯一入口）
- 不做 Obsidian 强依赖（知识目录用文件系统即可）
- 不做前端产品化
- 不做实验管理（results-analysis / results-report 留到 Phase 4+）
- 不 fork 任何原仓库

---

## 12. 设计依据

### 从 Deep-Research-skills 继承的核心

| 能力 | 来源文件 | 继承方式 |
|------|---------|---------|
| outline → deep → report 主流程 | `skills/research-zh/*/SKILL.md` | 复制 + 修改 prompt 模板 |
| validate_json.py | `skills/research-zh/research/validate_json.py` | 复制 + 扩展 CATEGORY_MAPPING |
| web-search-agent | `agents/web-search-agent.md` | 复制 + 追加学术特化 |
| academic-papers 搜索模块 | `agents/web-search-modules/academic-papers.md` | 直接复用 |
| 断点续传机制 | `/research-deep` Step 2 | 直接继承 |
| 批次执行 + 用户确认 | `/research-deep` Step 3 | 直接继承 |

### 从 claude-scholar 继承的核心

| 能力 | 来源文件 | 继承方式 |
|------|---------|---------|
| Paper note schema | `skills/obsidian-literature-workflow/references/PAPER-NOTE-SCHEMA.md` | 复用 frontmatter + section 结构 |
| Vault 目录结构 | `skills/obsidian-project-memory/references/SCHEMA.md` | 裁剪为 knowledge/ 子集 |
| Evidence-first 原则 | `skills/results-analysis/SKILL.md` | 复用"所有结论可追溯"的标准 |
| Inventory 覆盖校验思路 | `skills/zotero-obsidian-bridge/` | 复用 item → note mapping 统计 |

### 新增的核心差异化

| 能力 | 说明 |
|------|------|
| 领域 taxonomy | 自动驾驶 IL/RL + 机器人 + 具身智能 + LLM/VLA + 世界模型分类树 |
| venue prior | 显式的 venue 优先级与方向亲和度 |
| 多 field profile | 公共字段 + 方向特化字段的分层合并机制 |
| 研究问题路由 | survey / question / comparison 三种模式 |
| _sources + _evidence | 论文研究的证据溯源机制 |
| 领域特化搜索模块 | ad-robotics-papers.md, benchmarks-datasets.md |
