# claude_research — 论文研究工程（统一根目录）

面向自动驾驶 IL/RL、机器人、具身智能、LLM、世界模型方向的论文研究系统。

本目录是**唯一工作根目录**。所有检索、过滤、抽取、分析、知识沉淀都在这里完成。

## 核心工作流（2 步，不要更多）

```
/paper-search <research_question>     # Step 1 — 检索 + 过滤一体
/paper-analyze [run_id] [--mode ...]  # Step 2 — 深度抽取 + 分析汇总
```

### Step 1 · `/paper-search`
- 输入：用户的研究问题
- 内部子步骤：taxonomy 路由 → 初步 outline → web search 补全 → 合并 fields.yaml → **质量过滤（默认开）** → 写入 run 目录
- 输出：`runs/{run_id}/{outline,fields,candidates,screening}.yaml`
- 参数：`--no-screen`（跳过质量过滤）、`--refine <run_id>`（补充现有 run 的 items/fields）

### Step 2 · `/paper-analyze`
- 输入：上一步的 `runs/{run_id}/outline.yaml`（已含 `_screening_status=accepted` 的论文）
- 内部子步骤：Deep 抽取（每篇论文一个并行 agent） → 单篇 note → 横向对比 → [可选] landscape → [可选] report → [可选] knowledge sync
- 输出：`runs/{run_id}/results/*.json` + `runs/{run_id}/reports/*.md` + `knowledge/Papers/*.md`
- 默认 mode：`per_paper + compare`（最实用的两个产物）
- 可选 mode：`all / per_paper / compare / landscape / report`

## 目录组织

```
claude_research/                              # 根目录（此处就是工作区）
│
├── CLAUDE.md                                 # 本文件
│
├── skills/                                   # 用户可调用 skill（symlink 到 ~/.claude/skills/）
│   ├── paper-search/                         #   ← /paper-search 入口
│   │   └── SKILL.md
│   ├── paper-analyze/                        #   ← /paper-analyze 入口
│   │   └── SKILL.md
│   └── _deprecated/                          # 9 个旧 skill 归档（不再可调用）
│       ├── README.md                         #   映射表: 旧 skill → 新 skill 步骤
│       ├── paper-research/
│       ├── paper-research-add-items/
│       ├── paper-research-add-fields/
│       ├── paper-research-deep/
│       ├── paper-screen/
│       ├── paper-comparison/
│       ├── paper-landscape/
│       ├── paper-report/
│       └── paper-note-sync/
│
├── agents/                                   # Agent 定义
│   ├── paper-search-agent.md                 # 论文搜索 agent（skill 内部调用）
│   └── web-search-modules/                   # 按领域划分的搜索模块
│
├── configs/                                  # 全局配置（SSOT，切勿分叉）
│   ├── taxonomy.yaml                         #   主题分类 + 关键词（路由用）
│   ├── venue-prior.yaml                      #   venue tier_1-4 白名单 + 方向亲和度
│   ├── author-prior.yaml                     #   顶尖团队白名单（author prior 与 tier_4 破例）
│   └── field-profiles/                       #   字段 profile（_common + 方向特化）
│       ├── _common.yaml
│       ├── ad-imitation-learning.yaml
│       ├── ad-reinforcement-learning.yaml
│       ├── dataset-benchmark.yaml
│       ├── embodied-intelligence.yaml
│       ├── llm-vla.yaml
│       ├── perception-bev.yaml
│       ├── planning-e2e.yaml
│       ├── prediction.yaml
│       ├── robot-learning.yaml
│       └── world-model.yaml
│
├── scripts/                                  # 确定性 Python 引擎（纯函数，无 LLM）
│   ├── paper_screen.py                       #   质量闸门（venue gate + citation gate + role quota + 80% 硬约束）
│   ├── validate_screening.py                 #   screening.yaml 一致性校验
│   ├── merge_field_profiles.py               #   合并 _common + profile 为 fields.yaml
│   ├── validate_json.py                      #   deep 抽取 JSON 字段校验
│   ├── json_to_comparison.py                 #   JSON → 横向对比矩阵
│   ├── json_to_landscape.py                  #   JSON → 全景报告骨架
│   ├── json_to_paper_note.py                 #   JSON → canonical paper note
│   ├── setup.sh                              #   依赖安装
│   └── tests/                                #   单元测试（paper_screen 有 51 个）
│
├── templates/                                # 输出模板
│   ├── paper-note.md                         #   单篇论文 note 模板
│   ├── comparison-matrix.md
│   ├── landscape-report.md
│   ├── gap-analysis.md
│   └── shortlist.md
│
├── runs/                                     # 运行态产物（每次问询一个目录）
│   ├── index.yaml                            #   全局索引（自动维护，不要手改）
│   ├── 2026-04-06_01_ad_rl_data_train/       #   #1  question 模式 · 20 篇 · deep_done
│   ├── 2026-04-14_02_ad_rl_survey/           #   #2  survey   模式 · 18 篇 · screen_done
│   └── 2026-04-15_03_grpo_variants/          #   #3  question 模式 · 15 篇 · in_progress
│
├── knowledge/                                # 知识态产物（durable 沉淀）
│   ├── Papers/                               #   每篇论文的 canonical note（跨 run 共享）
│   ├── Knowledge/                            #   方向级知识（Literature-Overview / Method-Families / Research-Gaps）
│   ├── Inventory/                            #   论文清单（按 run 归档）
│   └── Maps/                                 #   方向地图（可选）
│
└── docs/
    ├── implementation-plan.md                # 当前实现进度
    └── archive/                              # 历史设计文档
        ├── 方案_v1.md
        └── 方案_v2_skill_based.md
```

## 单个 run 目录结构

```
runs/{YYYY-MM-DD}_{NN}_{topic_short}/
├── outline.yaml                              # 论文 outline（由 /paper-search 产出）
│                                             #   含 _screening_status / _tier / _role / _quality_score
├── fields.yaml                               # 字段定义（由 /paper-search 产出）
├── candidates.yaml                           # [可选] screen 的输入（补全字段后的候选）
├── screening.yaml                            # [可选] screen 的 5 段输出（accepted/override/tier_cut/citation_cut/user_overrides）
├── results/                                  # [由 /paper-analyze 产出] 每篇论文一个 JSON
│   ├── {paper_id_1}.json
│   └── ...
└── reports/                                  # [由 /paper-analyze 产出] 分析产物
    ├── comparison.md
    ├── landscape.md                          # [--mode landscape|all]
    ├── report.md                             # [--mode report|all]
    └── notes/                                # [若 --no-sync] 单篇 note
```

## 关键约定

- **运行目录命名**：`{YYYY-MM-DD}_{NN:02d}_{topic_short}`，NN 为**全局**递增编号（跨日期累计）
- **全局索引**：`runs/index.yaml` 由 skill 自动维护，**严禁手改**
- **保留字段**：论文 JSON 中 `_sources` 和 `_evidence` 是溯源专用保留字段
- **canonical note 单一性**：`knowledge/Papers/` 下每篇论文只有一个 note，不受 run 编号影响；同名则更新不新建
- **中文输出**：所有字段值和报告使用中文
- **被 cut 的论文保留**：paper-screen 把被刷掉的论文标记为 `_screening_status: tier_cut / citation_cut` 而非删除——审计需要

## 领域配置（SSOT）

- `configs/taxonomy.yaml` — 主题分类树，`/paper-search` 的路由依据
- `configs/venue-prior.yaml` — venue 层级白名单（tier_1-4）+ 方向亲和度
- `configs/author-prior.yaml` — 顶尖团队白名单（影响 author prior 加权与 tier_4 破例）
- `configs/field-profiles/` — 公共字段 + 方向特化字段（通过 `merge_field_profiles.py` 合并）

## 质量闸门要点（`/paper-search` 内 Step 5）

1. **tier_1 + tier_2 默认放行**，无需其它理由
2. **tier_3 默认拒绝**，仅在 benchmark anchor / seminal / citation ≥ 200 三选一时 override
3. **tier_4 preprint 默认拒绝**，仅在 must_include / cited_by_tier_12 / (top team + < 6 个月) 三选一时 override
4. **作者加权上限 15%**，且仅在 relevance ≥ 0.6 时生效（绝不拯救低相关论文）
5. **最终 reading list tier_1+2 占比 ≥ 80%**，低于阈值必须用户显式 override
6. **版本家族合并先于 tier cut**（防止误杀已中顶会的 arXiv preprint）

决策由 `scripts/paper_screen.py` 执行——**纯确定性 Python，可单元测试**（51 个测试），不受 LLM 漂移影响。

## 脚本依赖

```bash
pip install pyyaml
```

或一键安装：
```bash
bash scripts/setup.sh
```

## 常用命令速查

```bash
# 新的研究问题
/paper-search 我想了解 diffusion policy 在 manipulation 上的最新进展

# 补充现有 run 的论文
/paper-search --refine 2026-04-15_03_grpo_variants

# 跳过质量闸门（对 arXiv-heavy 话题如 GRPO）
/paper-search 哪些 GRPO 改进被证明有效 --no-screen

# 最近 run 的深度抽取 + 默认分析
/paper-analyze

# 指定 run，完整分析
/paper-analyze 2026-04-15_03_grpo_variants --mode all

# 只生成对比矩阵
/paper-analyze 2026-04-14_02_ad_rl_survey --mode compare

# 只分析部分论文
/paper-analyze 2026-04-15_03_grpo_variants --items "dapo,dr-grpo,gspo,vapo"

# 不回写 knowledge/（探索性分析）
/paper-analyze 2026-04-15_03_grpo_variants --mode all --no-sync
```

## 旧 skill 映射

如果你之前使用过旧的 9 个 skill，以下是迁移对照表：

| 旧命令 | 新命令 |
|---|---|
| `/paper-research` | `/paper-search` |
| `/paper-research-add-items` | `/paper-search --refine <run_id>` |
| `/paper-research-add-fields` | `/paper-search --refine <run_id>` |
| `/paper-screen` | `/paper-search`（默认启用过滤） |
| `/paper-research-deep` | `/paper-analyze` Step 1 |
| `/paper-comparison` | `/paper-analyze --mode compare` |
| `/paper-landscape` | `/paper-analyze --mode landscape` |
| `/paper-report` | `/paper-analyze --mode report` |
| `/paper-note-sync` | `/paper-analyze --mode all`（默认含 sync） |

旧 skill 源码保留在 `skills/_deprecated/` 作为历史参考，但已解除 `~/.claude/skills/` 符号链接，不再可通过斜杠命令触发。
