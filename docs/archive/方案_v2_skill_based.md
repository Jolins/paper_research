# 论文 Agent 系统设计 v2 — Claude Code Skill 原生方案

> 本文档是对 `方案.md` 的评估与替代设计。结论：**原方案在技术选型上不合理**，因此另起一份设计；但原方案的很多**架构思想**有价值，本设计会显式继承。
>
> 本文档只做分析与设计，不写代码。

---

## 0. 评估结论：为什么不直接采用 `方案.md`

### 0.1 核心错配

用户的硬约束是**基于 Claude Code + skills，不引入重 Python 工程**。`方案.md` 违反了这一约束的每一个方面：

| 方案.md 的选型 | 问题 | 理由 |
|---|---|---|
| LangGraph 顶层编排 | 需要 Python 工程骨架 | Claude Code 的 skill 本身就是流程控制单元，`user → /slash-command → skill steps` 是天然的有状态工作流，不需要外部 DAG |
| LiteLLM 模型网关 | 在 Claude Code 场景里无意义 | Claude Code 只与 Claude 主模型交互；多 provider fallback / cost routing 是 API 编程场景才有的问题 |
| Pydantic v2 + Instructor | 过度工程 | skill 已用 JSON Schema + 少量 Python validator 承担 schema 约束，现有 `scripts/validate_json.py` 已足够 |
| Docling + GROBID + Marker parser committee | 对当前数据源无收益 | 现系统的证据来源是 WebSearch（arXiv/OpenReview/project page/GitHub README/Papers with Code），**不下载 PDF**。引入三套 parser 等于给一个不存在的阶段上工业化 |
| SQLite + WAL + FTS5 | 不必要 | 文件系统 + YAML index + Glob/Grep 完全可以承担"几十到几百篇论文"的规模 |
| LanceDB hybrid retrieval | 不必要 | 读者需要的是 card 级检索而不是 chunk 级向量召回，Glob 按 `topic_ids` + 文件名已够 |
| Prefect 调度 | 过度 | Claude Code 原生支持并发子 agent、后台 Task、用户确认批次 |

**一句话：`方案.md` 描述的是"一家论文工厂的 IT 基建"，而用户需要的是"一个人用 Claude Code 坐在终端前做研究的工作流"。两个目标的合理架构完全不同。**

### 0.2 然而：原方案的思想必须继承

`方案.md` 中的以下**架构原则**与具体选型无关，全部适用于 skill 系统，本设计全盘继承：

1. **Artifact-first，不是 answer-first** — 一等公民是可持久化中间产物，不是对话回复
2. **确定性节点 vs 研究判断节点二分** — 搜索/落盘/渲染是确定性脚本，需求拆解/方法抽取/判断是 LLM 工作
3. **事实 / 推断 / 不确定三分** — 现系统已用 `[uncertain]` + `_evidence` 部分实现，需要强化到"显式三分"
4. **单篇 card-first，多篇 row-first，报告 render-first** — schema 先行，渲染在后
5. **全链 evidence ledger** — report claim → row → card → evidence → source URL 全链可追
6. **Schema + policy + prompt 都应版本化** — 保证可复现可回归
7. **检索分三层：seed / recall expansion / PDF resolution** — 现系统只做了一层 web search，需要补
8. **硬过滤 + 配额式多样性，而不是单分排序** — venue whitelist、citation gate、role quota、topic cluster
9. **可比性解析：不可比的论文不能放在同一个数值比较里** — 现系统的 comparison 缺这一层
10. **分层抽取（Problem/Method/Experiment/Benchmark/Judge），而不是一个大 prompt** — 现 `paper-research-deep` 是一个大 prompt，应拆

---

## 1. 现有 `claude_research/` 系统的评估

先把手上已有的系统说清楚，新设计就是在它的基础上补齐缺口。

### 1.1 已经做得很好的部分（保留）

| 组件 | 承担的职责 | 评价 |
|---|---|---|
| `skills/paper-research/` | 需求解析、topic 路由、Step1 框架、Step2 web search 扩展、生成 `outline.yaml`/`fields.yaml` | 基本覆盖了"检索规划 + 候选生成"两层 |
| `agents/paper-search-agent.md` | 学术专用搜索 agent，懂 venue 分级、arXiv 分类、benchmark 术语 | 承担 `方案.md` 里 Search Executor 的角色 |
| `skills/paper-research-deep/` | 按 `items_per_agent` 分批启动子 agent，抽取 JSON 结果 | 已具备"多篇并行深度抽取"能力 |
| `skills/paper-report/` | 生成汇总 markdown | 覆盖单 run 报告渲染 |
| `skills/paper-comparison/` | 横向对比矩阵 | 覆盖 row-first 对比表 |
| `skills/paper-landscape/` | 方向全景 | 覆盖 survey report 粗版 |
| `skills/paper-note-sync/` | 把 run 结果同步到 `knowledge/Papers/` durable notes | 把 run-scoped 产物升级为 knowledge-scoped，正是 `方案.md` 提倡的 artifact lifecycle |
| `configs/taxonomy.yaml` + `venue-prior.yaml` + `field-profiles/*.yaml` | 领域路由、venue 分级、字段 profile | 这就是 `方案.md` 要求的 Policy Registry |
| `runs/{YYYY-MM-DD}_{NN}_{topic}/` | run scoped 产物 | 可恢复、可审计，符合 artifact-first |
| `runs/index.yaml` | 全局 run 索引 | 类似 `方案.md` 的 Pipeline Run 表 |
| `knowledge/Papers/` durable notes | canonical 论文笔记，与 run 解耦 | 正是 knowledge lifecycle |
| `_sources` + `_evidence` + `uncertain` 约定 | 溯源 + 不确定性标注 | evidence ledger 的雏形 |
| `scripts/validate_json.py`, `merge_field_profiles.py` | 轻量 Python 工具 | 合乎"Python 只做胶水"的原则 |

**结论：`claude_research/` 已经是一套合格的 skill-first 架构骨架。不需要推倒重来，只需补齐缺口。**

### 1.2 显著缺口（需要 v2 补齐）

按 `方案.md` 的架构原则逐项比对，现系统还缺：

| 缺口 | 现状 | 需要补什么 | 实现方式 |
|---|---|---|---|
| **显式检索策略对象 `SearchQueryPlan`** | Step 1/Step 2 的意图和 query 是 prompt 内部行为，没有落盘 | 把 query plan 作为一等 artifact 落盘成 `query_plan.yaml` | 修改 `paper-research/SKILL.md` Step 0→Step 4，中间新增 "写 query_plan.yaml" |
| **硬过滤 + 配额式 rerank** | 现 `paper-research` 主要按 venue-prior 排序，citation gate 和 role quota 不显式 | 引入 `screening.yaml` 记录 hard gate 结果 + role quota 分配 | 新 skill `paper-screen` 或 `paper-research` Step 5 |
| **三分的证据约束** | 现 JSON 里有 `uncertain` 和 `_evidence`，但三类边界不清 | 把 evidence 分为 `explicit / inferred / insufficient` 三类 | 修改 `field-profiles/_common.yaml` 增加 `evidence_ledger` 字段组 |
| **单篇分层抽取** | `paper-research-deep` 是一个大 prompt 覆盖所有字段 | 拆为 Problem / Method / Experiment / Benchmark / Judge 五段，串行同一 agent | 重写 `paper-research-deep/SKILL.md` 的 prompt template |
| **可比性解析** | `paper-comparison` 直接把所有 card 拉到一个矩阵 | 生成矩阵前先做 `comparability_group` 划分 | 新增 skill step `paper-comparison` Step X：先跑 comparability analyzer |
| **报告 claim → evidence 回溯** | `paper-report` / `paper-landscape` 输出 markdown，claim 不一定带 evidence ref | 报告每个结论必须带 `[evidence:paper_id#field]` 锚点 | 修改 `paper-report` + `paper-landscape` 的 prompt 约束 |
| **Prompt / policy / schema 版本化** | 现只有脚本版本，prompt 无 version | 新增 `configs/versions.yaml`，在每个 artifact 里写入 `prompt_version` / `field_profile_version` / `schema_version` | 约定而非新组件 |
| **Consistency validator** | 现没有验证报告结论是否可被 card 证据支撑 | 生成 survey 后跑一遍"结论 → card 字段可达性"检查 | 新 skill `paper-validate` 或 `paper-landscape` Step 末尾 |
| **PDF 可选救援层（低优先）** | 现完全不下载 PDF。对 WebSearch 够不到的论文或表格数据，可选手工补 | 定义一条 `pdf fallback` 通道，允许用户把本地 PDF 放到 `runs/{id}/pdfs/`，由 Claude 用 Read 直接读 | 约定目录 + 可选 skill，不强制 |

---

## 2. 新方案整体架构

### 2.1 分层图

```text
┌─────────────────────────────────────────────────────────────┐
│  Control plane: Claude Code + /slash commands               │
│   /paper-research → /paper-screen → /paper-research-deep →  │
│   /paper-comparison → /paper-landscape → /paper-note-sync   │
└─────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────┐
│  Skills (research judgment orchestrators)                   │
│   - 用 Markdown + 固定 prompt + 少量 Python 胶水            │
│   - 每个 skill 读取上游 artifact，写下游 artifact           │
└─────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────┐
│  Agents (deep-dive workers)                                 │
│   - paper-search-agent: 搜索/信息采集                       │
│   - paper-extract-agent (新): 单篇结构化抽取                │
│   - 都是 Claude Code subagent，不是独立进程                 │
└─────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────┐
│  Artifact store (文件系统 + YAML/JSON/MD)                   │
│   runs/{run_id}/        ← run-scoped 中间产物               │
│   knowledge/            ← durable knowledge-scoped 沉淀     │
│   configs/              ← policy/prompt/schema registry     │
└─────────────────────────────────────────────────────────────┘
```

所有层都**无外部服务**：没有数据库、没有向量库、没有调度器、没有 parser 容器。Python 仅出现在 `scripts/` 下做 validate / merge / render。

### 2.2 关键原则

0. **[核心] 顶会顶刊硬白名单是系统的第一道铁门**。整个系统最硬、最先执行、最不可绕过的一步就是 venue hard gate：非 tier_1 顶会 + tier_2 顶刊的论文**默认直接拒绝**，tier_3/4 必须有显式 override 理由才能进入后续流程。这条原则优先于 relevance / citation / novelty 等所有其他信号。任何 LLM 判断都发生在 venue gate 之后，而不是之前。最终 reading list 中 **tier_1 + tier_2 合计必须 ≥ 80%**；tier_3/4 总和 ≤ 20%。宁可减少论文总量，也绝不放低 venue 标准。
1. **Skill = 显式有状态工作流**。一个 skill 的 Step 1…N 就是状态图。不需要 LangGraph。
2. **Artifact = 中间表示**。每步只能读上游 artifact、写下游 artifact。禁止跨步依赖 prompt 上下文。
3. **每个 artifact 都带 version metadata**。`prompt_version / field_profile_version / agent_version / run_id / timestamp`。不变则缓存复用（跳过重算）。
4. **Schema 先行**。`field-profiles/*.yaml` 是 card schema，`configs/comparison-fields.yaml`（新）是 row schema，`configs/report-sections.yaml`（新）是 report schema。所有 prompt 都从 schema 生成字段列表。
5. **Evidence 三分**。每个 card 字段必须归类为 explicit / inferred / insufficient，不允许"灰色区域"。
6. **Comparability first**。对比前先划 group，不可比论文只做路线比较不做数值比较。
7. **Knowledge vs run 分层**。`runs/` 是 time-stamped 快照，`knowledge/` 是 canonical truth，sync 是显式动作。

> **注**：原则 0 比其他所有原则都更优先。这是因为用户研究领域（自动驾驶 / 机器人 / 具身智能 / LLM / 世界模型）的论文质量分布极度不均，arXiv 预印本数量远超顶会顶刊，不做硬门槛会让低质量论文污染整条流水线。且本领域以**顶会为主、顶刊为辅**（与传统学科相反），因此"顶刊限制"的准确说法是"**顶会 + 顶刊双通道硬白名单**"。

---

## 3. 方案.md 的思想到本设计的映射表

| 方案.md 的组件 / 思想 | 本设计的落点 | 落地形式 |
|---|---|---|
| Artifact-first 研究工厂 | 全局原则 | `runs/`, `knowledge/` 文件系统结构 |
| Policy Registry | `configs/taxonomy.yaml`, `configs/venue-prior.yaml`, `configs/field-profiles/` | 现有 |
| Prompt Registry | `configs/prompt-versions.yaml`（新） | 记录 skill 版本与各 step prompt 哈希 |
| Artifact Registry | `runs/index.yaml`, `knowledge/Papers/index.yaml`（新） | 已有 + 新增 |
| SearchQueryPlan | `runs/{id}/query_plan.yaml`（新） | 从 `paper-research` Step 0→2 中提炼 |
| PaperMetadata | `runs/{id}/candidates.yaml`（新）+ 现 `outline.yaml` 的 items | 补 `citation_count / external_ids / role / screening_reason / read_priority` |
| ParsedDocument / ParsedChunk / EvidenceSpan | **不独立建模** | 证据来源是 web snippet + 官方页面 URL，不切 chunk；evidence 以 `_evidence` 映射表形式留在 card JSON 内 |
| PaperAnalysisCard | `runs/{id}/results/{slug}.json`（现）→ 加 `evidence_ledger` 字段组 | 现有，需要 schema 升级 |
| BenchmarkRecord | card 里的 `metrics` 字段 → 规范化为 `benchmark_records[]` 数组 | field-profile 升级 |
| ComparisonRecord / ComparisonTableRow | `runs/{id}/comparison/{group}.csv` + `.md`（新） | 以 group 为单位，每组一张表 |
| SurveyReport | `runs/{id}/reports/landscape.md` + `landscape.json`（现）+ consistency check | 现有，需要补 `evidence_refs` |
| Parser committee | ❌ 不建 | 数据源不含 PDF。保留"未来可选 PDF rescue"接口 |
| LangGraph workflow | ❌ 不建 | Skill Step = workflow 节点 |
| LiteLLM | ❌ 不建 | 直接 Claude |
| Pydantic + Instructor | `scripts/validate_json.py` + JSON schema | 现有，需要扩展 |
| LanceDB hybrid retrieval | ❌ 不建 | Glob + Grep + `knowledge/Papers/index.yaml` 足够 |
| SQLite WAL + FTS5 | ❌ 不建 | YAML index 文件足够 |
| Prefect | ❌ 不建 | Claude Code 并发子 agent + 用户确认批次 |
| **Venue 硬白名单（顶会顶刊铁门）** | **新 `paper-screen` skill 的 Step 1**，优先于任何 LLM 判断 | `venue-prior.yaml` + `author-prior.yaml`（新）+ `screening.yaml` 的 `tier_cut/override` 段；tier_1+2 占比硬约束 ≥ 80% |
| Citation gate + topic drift + role quota | `paper-screen` 的 Step 2–5 | artifact: `runs/{id}/screening.yaml` |
| 分层抽取（5 类 extractor） | 重写 `paper-research-deep` 的 prompt 为 5 段 | 同一个 subagent 内部顺序执行，不起多进程 |
| 可比性解析 | 新 `paper-comparison` Step："先划 comparability group" | artifact: `runs/{id}/comparison/groups.yaml` |
| Consistency validator | `paper-landscape` 末尾新增 Step："结论 → card 可达性检查" | 不通过则列出缺证据项让用户决策 |
| Evidence ledger | card 内 `evidence_ledger` 字段组 + survey 报告 claim 尾注 | 模式约定 |

---

## 4. 模块设计（按数据流顺序）

### 4.1 需求理解与检索规划（Skill: `paper-research`，升级）

**输入**：用户的自然语言 research question

**上游 artifact**：无（入口）

**下游 artifact**：
- `runs/{id}/query_plan.yaml`（新）
- `runs/{id}/outline.yaml`（现有）
- `runs/{id}/fields.yaml`（现有）

**步骤**：
1. Topic routing（读 `taxonomy.yaml`）
2. Research mode 判定（survey / question / comparison）
3. **生成并落盘 `query_plan.yaml`**：subproblems、synonym groups、historical terms、benchmark terms、year bands、venue policy ref、role quota、exclusion terms
4. 基于模型知识生成 Step 1 初步 items
5. 启动 `paper-search-agent` 扩展 recall（现有）
6. 合并 field profile
7. 落盘 `outline.yaml` + `fields.yaml`

**新点**：`query_plan.yaml` 是一等 artifact，可以被后续 skill 重用（例如 `/paper-research-add-items` 直接读它）。

---

### 4.2 Venue Hard Gate + 候选筛选（新 Skill: `paper-screen`）

> 本 skill 是**整个系统质量保障的核心**。它之前的所有步骤都只是"候选收集"，它之后的所有步骤都默认读取"已过关"的论文。一旦这一步放水，后面所有模块都会被污染。

**输入**：`outline.yaml`, `configs/venue-prior.yaml`, `configs/author-prior.yaml`（新）, `query_plan.yaml`

**下游 artifact**：`runs/{id}/screening.yaml`

#### Step 1 — Venue Hard Gate（第一道铁门，优先于其他所有判断）

对每个候选 item，**第一件事**是判定它的 venue tier。没有通过本步骤的论文连 citation / relevance / LLM judgment 都不会看。

**处置规则**：

| tier | 处置 | 条件 |
|---|---|---|
| **tier_1（顶会）** | ✅ **默认放行** | 无需任何额外理由 |
| **tier_2（顶刊）** | ✅ **默认放行** | 无需任何额外理由 |
| **tier_3（重要会议/期刊）** | ❌ **默认拒绝** | 仅在满足**至少一项** override 时破例：① 不可替代的 benchmark anchor（如 nuScenes / nuPlan 原始论文）② 公认 seminal work ③ `citation_count ≥ 200`（证明领域共识） |
| **tier_4（arXiv / OpenReview preprint）** | ❌ **默认拒绝** | 仅在满足**至少一项** override 时破例：① 作者来自 `configs/author-prior.yaml` 中的顶尖团队白名单 **AND** 发表时间 < 6 个月 ② 已被某篇 tier_1/2 论文引用 ③ 被用户手动标记为 `must_include` |
| **未知 venue** | ❌ **默认拒绝** | 无 override 通道 |

**版本家族合并必须先于 tier cut**：
- 在 Step 1 执行**之前**，先扫描候选集合并 version family：arXiv preprint → conference version → journal extension 合并为一条记录
- 合并后按家族中的**最高 tier** 判定（避免误杀已中顶会的论文）
- `version_family_id` 记录在 `screening.yaml` 中

**所有被拒的论文都不丢弃，而是写入 `screening.yaml` 的 `tier_cut` 段**，带明文理由（供审计和用户 override）。

#### Step 2 — Citation Gate（第二道铁门，在 venue gate 通过的论文上执行）

对通过 Step 1 的论文施加时段化引用阈值：

- 发表 > 1 年：`citation_count ≥ 50`
- 发表 6–12 个月：`citation_count ≥ 10`
- 发表 < 6 个月：无硬阈值，但必须来自 tier_1 venue OR 作者在 `author-prior.yaml` 白名单

被 citation gate 刷掉的论文写入 `screening.yaml` 的 `citation_cut` 段。

#### Step 3 — Topic Drift Reject（LLM 判断层）

仅对通过 Step 1 + Step 2 的论文执行。由 LLM 判断"标题/摘要是否真的匹配当前 research question 的 problem setting"，含 buzzword 但 setting 不符的剔除。

#### Step 4 — Author / Team Prior 加权（边缘重排）

读取 `configs/author-prior.yaml` 的顶尖团队白名单，对通过前三步的论文给予最多 **10–15%** 的 `quality_score` 加成。**作者加权不能拯救低相关论文**，只能在同 tier 内做边缘重排。

#### Step 5 — Role 标注与配额分配

给通过前四步的论文打 role：`survey / seminal / benchmark / representative / recent_sota`。

**Role quota 默认值**（用户可在 skill 交互时 override）：
- survey：1–2
- benchmark：1–3
- seminal：2–4
- representative：5–8
- recent_sota：4–6
- **总量默认 15–25 篇**

#### Step 6 — Reading List 硬约束验证

生成 `final_reading_list` 前必须验证：

- `tier_1 + tier_2` 占比 **≥ 80%**
- `tier_3 + tier_4` 占比 **≤ 20%**，且每一篇都必须在 `screening.yaml` 中有 `override_reason`
- 若某个 topic cluster 达不到 80% 线：**宁可减少该 cluster 的论文数，也不放低标准**。整体总量可以从 25 降到 15 或更低
- 用户可通过 `AskUserQuestion` 显式 override 整条硬约束，但 override 动作本身必须记录到 `screening.yaml` 的 `user_overrides` 段

#### 输出：`screening.yaml` 的三段结构

```yaml
meta:
  run_id: ...
  skill_version: paper-screen@v2.0
  tier_1_2_ratio: 0.87              # 硬约束验证结果
  total_accepted: 18
  total_tier_cut: 42
  total_citation_cut: 9

accepted:
  - paper_id: ...
    title: ...
    venue: NeurIPS 2024
    tier: tier_1
    citation_count: 156
    role: representative
    read_priority: P0
    quality_score: 0.91
    quality_breakdown:
      venue: 1.0
      citation: 0.95
      relevance: 0.88
      author_prior: 0.12            # 边缘加成，上限 0.15
    screening_reason: "tier_1 + high citation + on-topic"

tier_cut:                              # 被 venue hard gate 刷掉的
  - paper_id: ...
    title: ...
    venue: arXiv
    tier: tier_4
    reason: "tier_4 preprint, author not in author-prior whitelist, no tier_1/2 citation found"

citation_cut:                          # 通过 venue gate 但被 citation gate 刷掉的
  - paper_id: ...
    venue: CVPR 2023
    tier: tier_1
    citation_count: 23
    reason: "published > 1 year, citation_count < 50 threshold"

override:                              # tier_3/4 被破例放行的，每条必须有 reason
  - paper_id: ...
    venue: T-IV 2024
    tier: tier_3
    override_reason: "benchmark anchor for closed-loop evaluation"
    approved_by: auto | user

user_overrides:                        # 用户显式 override 硬约束的记录
  - action: relax_tier_ratio
    from: 0.80
    to: 0.70
    reason: "niche sub-topic with limited tier_1/2 coverage"
    approved_at: 2026-04-13T...
```

#### 审计和透明化

- **最终综述报告附录必须列出 `tier_cut` 名单**："哪些论文被刷掉、为什么"本身是研究结论的一部分
- `paper-screen` 结束后，通过 `AskUserQuestion` 展示 tier_1+2 占比 + tier_cut 数量 + override 列表，让用户在进入深度抽取前确认
- 如果 tier_1+2 占比 < 80%，**必须强制用户确认**才能继续

---

---

### 4.3 单篇深度抽取（Skill: `paper-research-deep`，重写）

**输入**：`outline.yaml`, `screening.yaml`, `fields.yaml`

**下游 artifact**：`runs/{id}/results/{slug}.json`（每篇一个 card）

**关键变更**：把一个大 prompt 拆成 5 段，在**同一个 subagent 的同一个会话**内顺序执行。这不引入新的进程，但让抽取行为结构化。

1. **Problem Extractor**：只看 abstract / intro，写 `problem_statement / motivation / prior_bottleneck`
2. **Method Extractor**：只看 method / architecture，写 `input_output / core_methodology / key_modules / training_objective / inference_flow / key_assumptions`
3. **Experiment Extractor**：只看 experiment / ablation，写 `datasets / baselines / metrics / main_results / ablation_findings`。**所有数字必须给 evidence ref**（Table/Figure/Section 编号或来源 URL）
4. **Benchmark Normalizer**：把 metrics 结构化为 `benchmark_records[]`，字段：`dataset / split / metric_name / value / setting / reference`
5. **Scholarly Judge**：最后做研究判断，写 `main_innovation / strengths / weaknesses / limitations / failure_modes / reproducibility_risk`，强制区分"论文声称"和"模型判断"

每段结束后把 partial JSON 写到磁盘（不等全部跑完），这样 Claude 崩溃或用户中断时可续跑。

**Evidence 三分约束**（强制）：JSON 末尾输出 `evidence_ledger`：
```yaml
evidence_ledger:
  explicit_claims: [{field, source_url, excerpt}]
  inferred_claims: [{field, basis, confidence}]
  insufficient_evidence_items: [{field, reason}]
```

这三个数组**必须覆盖所有字段**（除 `_sources / _evidence / uncertain` 这种保留字段）。验证脚本 `validate_json.py` 检查这一点。

---

### 4.4 对比矩阵 + 可比性解析（Skill: `paper-comparison`，升级）

**输入**：`results/*.json`, `configs/comparison-fields.yaml`（新）

**下游 artifact**：
- `runs/{id}/comparison/groups.yaml`（新）
- `runs/{id}/comparison/{group_name}.md` + `.csv`（每组一份）

**关键新点：Step 0 = Comparability Resolution**
- 按 `problem_setting / dataset / metric / sensor_regime / base_model` 划分 `comparability_group`
- 一个 card 可以属于多组
- 不同组内不做数值比较，只做"技术路线比较"
- 同组内可做数值比较，但每个数字必须带 `setting note`（split, metric, protocol）

**矩阵生成**：每个 group 独立一张表。列集合由领域 profile 决定（自动驾驶额外列：`closed_loop_score / map_dep / sensor / planner_horizon`；机器人额外列：`embodiment / action_space / sim2real / real_robot_hours`；LLM 额外列：`base_model / context_strategy / inference_cost`）。

**证据回溯**：每个单元格在 markdown 里以脚注形式引用 `{paper_id}#{field}`。

---

### 4.5 综述生成 + 一致性校验（Skill: `paper-landscape`，升级）

**输入**：`results/*.json`, `comparison/*.{csv,md}`, `query_plan.yaml`

**下游 artifact**：`runs/{id}/reports/landscape.md` + `.json`

**步骤**：
1. **Taxonomy Builder**：按技术路线 / problem setting / 系统架构分组
2. **Lineage Builder**：seminal → representative → recent frontier 演进链
3. **Comparison Writer**：基于 normalized rows 写组内 / 组间对比
4. **Consistency Validator**（新，必须）：
   - 扫描 markdown 中所有定量结论
   - 每条必须可回溯到某个 `{paper_id}#{field}` 或 `comparison/{group}/row`
   - 如有不可回溯的结论：
     - a) 回拉对应 card 的 `explicit_claims` 补证据
     - b) 若仍不可达，把结论降级为 "（待验证）" 或删除
5. 报告结构：主题定义 / 路线图 / 对比表引用 / 分组解读 / 共性模式 / 趋势 / 未解决问题 / 优先精读清单

---

### 4.6 知识沉淀（Skill: `paper-note-sync`，现有）

**输入**：`runs/{id}/results/*.json`

**下游 artifact**：`knowledge/Papers/{canonical_slug}.md` + `.json`

- 同一篇论文的不同 run 产出合并为 canonical note
- canonical note 保留最新、最完整的 card，附旧 run 引用
- 新增 `knowledge/Papers/index.yaml`（新）做全局检索入口，支持按 `topic_id / paper_role / venue_tier / year` 查询

---

## 5. 目录与文件约定（更新后）

```text
claude_research/
├── CLAUDE.md                          # 工程说明
├── configs/
│   ├── taxonomy.yaml                  # 主题树（已有）
│   ├── venue-prior.yaml               # venue 分级（已有，tier_1 顶会 + tier_2 顶刊）
│   ├── author-prior.yaml              # [新] 顶尖团队白名单，tier_4 破例的必要条件
│   ├── field-profiles/                # card schema（已有，需升级）
│   │   ├── _common.yaml               # +evidence_ledger 字段组
│   │   └── {domain}.yaml
│   ├── comparison-fields.yaml         # [新] row schema
│   ├── report-sections.yaml           # [新] survey report schema
│   └── prompt-versions.yaml           # [新] skill/prompt 版本注册
├── skills/
│   ├── paper-research/                # 升级：新增 query_plan 落盘
│   ├── paper-screen/                  # [新] 硬过滤 + quota rerank
│   ├── paper-research-deep/           # 重写：分层五段抽取
│   ├── paper-comparison/              # 升级：增加 comparability resolution
│   ├── paper-landscape/               # 升级：增加 consistency validator
│   ├── paper-report/                  # 保留
│   ├── paper-note-sync/               # 保留
│   └── paper-validate/                # [新，可选] 独立一致性校验入口
├── agents/
│   ├── paper-search-agent.md          # 现有
│   └── paper-extract-agent.md         # [新，可选] 专用于分层抽取的 subagent
├── scripts/
│   ├── validate_json.py               # 扩展：检查 evidence_ledger 完整性
│   ├── merge_field_profiles.py        # 现有
│   └── render_comparison_table.py     # [新] csv → md 渲染
├── runs/
│   ├── index.yaml                     # 全局 run 索引（已有）
│   └── {YYYY-MM-DD}_{NN}_{topic}/
│       ├── query_plan.yaml            # [新]
│       ├── outline.yaml               # 已有
│       ├── fields.yaml                # 已有
│       ├── screening.yaml             # [新]
│       ├── results/{slug}.json        # 已有，schema 升级
│       ├── comparison/
│       │   ├── groups.yaml            # [新] comparability groups
│       │   └── {group_name}.{md,csv}  # [新]
│       └── reports/
│           ├── report.md              # 已有
│           ├── comparison-matrix.md   # 已有
│           └── landscape.{md,json}    # 已有
└── knowledge/
    ├── Papers/
    │   ├── index.yaml                 # [新] 全局检索入口
    │   └── {canonical_slug}.{md,json} # 已有
    ├── Knowledge/                     # 已有
    ├── Maps/                          # 已有
    └── Inventory/                     # 已有
```

---

## 6. Schema 升级要点

### 6.1 card 新增 `evidence_ledger` 字段组

在 `field-profiles/_common.yaml` 末尾增加：

```yaml
- category: 证据账本
  fields:
    - name: evidence_ledger
      description: 论文明确陈述 / 模型综合推断 / 证据不足 的三分
      required: true
      detail_level: detailed
      structure:
        explicit_claims: "[{field, source_ref, excerpt}]"
        inferred_claims: "[{field, basis, confidence}]"
        insufficient_evidence_items: "[{field, reason}]"
```

### 6.2 新增 `configs/comparison-fields.yaml`

```yaml
base_columns: [paper_id, title, year, venue, problem_setting, input_output,
               core_idea, architecture, training_paradigm,
               dataset, metrics, main_results, strengths, limitations,
               compute_data_cost, reproducibility, deployment_suitability,
               lineage_role, comparability_group_id, evidence_refs]

domain_columns:
  autonomous_driving: [open_closed_loop, safety_metrics, map_dep,
                        sensor_setup, planner_horizon, sim_real]
  robotics: [embodiment, action_space, modalities, sim2real,
             real_robot_hours, control_freq, safety]
  llm: [base_model, context_strategy, retrieval_tool, training_regime,
        inference_cost, benchmark_contamination]
```

### 6.3 新增 `configs/prompt-versions.yaml`

每个 skill 的每个关键 prompt 段都记录版本。Artifact 里写入这些版本，同版本可以 cache-hit 跳过重跑。

### 6.4 新增 `configs/author-prior.yaml`

顶尖团队白名单，作为 tier_4（arXiv / OpenReview preprint）破例放行的**必要条件**之一。维护此文件等同于维护"我相信的研究团队列表"，比维护 venue 列表更敏感也更重要。

```yaml
# configs/author-prior.yaml
# 顶尖团队白名单。仅影响两件事：
#   1. tier_4 preprint 是否能被 paper-screen 破例放行
#   2. paper-screen Step 4 的 author_prior 加权（上限 10-15%）
# 绝不用于拯救低 relevance / low-tier / low-citation 论文。

industrial_labs:
  - name: Waymo Research
    affiliation_keywords: [waymo]
    domains: [autonomous_driving]
  - name: Wayve
    affiliation_keywords: [wayve]
    domains: [autonomous_driving, world_model]
  - name: NVIDIA Research
    affiliation_keywords: [nvidia]
    domains: [autonomous_driving, robotics, llm]
  - name: DeepMind
    affiliation_keywords: [deepmind, google deepmind]
    domains: [llm, robotics, world_model, embodied]
  - name: Google Brain / Google Research
    affiliation_keywords: [google research, google brain]
    domains: [llm, robotics]
  - name: Meta FAIR
    affiliation_keywords: [meta ai, fair, facebook ai research]
    domains: [llm, robotics, embodied, world_model]
  - name: OpenAI
    affiliation_keywords: [openai]
    domains: [llm]
  - name: Tesla AI
    affiliation_keywords: [tesla]
    domains: [autonomous_driving]
  - name: Anthropic
    affiliation_keywords: [anthropic]
    domains: [llm]

academic_labs:
  - name: Stanford SAIL
    affiliation_keywords: [stanford]
    pis: [Fei-Fei Li, Chelsea Finn, Sergey Levine, Dorsa Sadigh]
    domains: [robotics, embodied, llm]
  - name: UC Berkeley BAIR
    affiliation_keywords: [berkeley]
    pis: [Pieter Abbeel, Sergey Levine, Jitendra Malik]
    domains: [robotics, embodied, autonomous_driving]
  - name: MIT CSAIL
    affiliation_keywords: [mit]
    domains: [robotics, llm, embodied]
  - name: CMU RI
    affiliation_keywords: [carnegie mellon, cmu]
    domains: [robotics, autonomous_driving]
  - name: 清华 MARS Lab
    affiliation_keywords: [tsinghua, mars lab]
    domains: [autonomous_driving, robotics]
  - name: 上交 ReThinkLab
    affiliation_keywords: [shanghai jiao tong]
    domains: [autonomous_driving]
  - name: 港中文 MMLab
    affiliation_keywords: [cuhk, mmlab]
    domains: [autonomous_driving, perception]

# 维护规则：
# - 新增团队必须有 2 篇以上 tier_1/2 论文支撑
# - pis 字段仅在该团队的 PI 跳槽后才会影响判定
# - 本白名单不是静态真理，应每 6 个月 review 一次
```

### 6.5 新增 `runs/{id}/screening.yaml`

见 §4.2 Step 6 的 schema 示例。关键约束：

- 所有被拒论文都必须进入 `tier_cut` 或 `citation_cut` 段，**不得丢弃**
- 所有 tier_3/4 破例放行的论文必须进入 `override` 段，每条带 `override_reason`
- 所有用户对硬约束的放宽动作必须进入 `user_overrides` 段
- `meta.tier_1_2_ratio` 必须 ≥ 0.80（或有 `user_overrides` 记录）
- `paper-screen` 结束后必须通过 `AskUserQuestion` 让用户确认这些数字

---

## 7. 状态与可恢复性

**现系统已有**：
- `runs/index.yaml` 记录 run 状态 `in_progress / deep_done / synth_done`
- `paper-research-deep` Step 2 断点续传：跳过已完成的 JSON

**本设计补齐**：
- 每个 card JSON 顶部加 `_status: partial | validated | superseded`
- 每个 skill 结束时更新 `runs/index.yaml` 的 status 字段
- 每个 artifact 加 `_meta: {run_id, skill, step, prompt_version, produced_at}`
- 不同版本的 prompt 产生的 artifact 视为不同 cache key，不会误复用

这就够了。不需要 Prefect，不需要数据库。

---

## 8. 非功能性要求对照

| 要求 | 方案.md 实现 | 本设计实现 |
|---|---|---|
| 可维护性 | registry 三分、adapter 可替换 | skill / agent / config / script 四者职责分离 |
| 可扩展性 | domain plugin / parser adapter / vector adapter | 新领域 = 加一份 `field-profiles/{domain}.yaml` + `taxonomy.yaml` 条目 |
| 可追溯性 | DB 存全链 | card 内嵌 `evidence_ledger` + markdown 尾注 |
| 可复现性 | pdf_sha / parser_ver / prompt_ver / run_id 作为 cache key | skill_version / prompt_version / field_profile_version / run_id 作为 cache key |
| 失败恢复 | dead-letter queue + stage-level retry | skill Step 幂等落盘 + 断点续传 + 部分字段重抽取 |
| 本地开发体验 | docker sidecar + mps | 全本地文件，所有产物可直接用编辑器打开 |

---

## 9. 演进路线

| 阶段 | 目标 | 改动量 |
|---|---|---|
| **v2.0 — 最高优先级** | **引入 `paper-screen` + venue hard gate + `author-prior.yaml`**。这是整个系统质量的底线，必须第一个落地 | 新 1 个 skill + 新 1 个 config |
| **v2.1** | 补 3 个缺口：`query_plan.yaml`、`evidence_ledger`、`paper-research-deep` 分层化 | 3 个 skill 升级 + schema 扩展 |
| **v2.2** | `paper-comparison` 的 comparability resolution | 现 skill 升级 |
| **v2.3** | `paper-landscape` 的 consistency validator（其中一项检查就是"所有进入报告的论文是否都在 `accepted` 段"） | 现 skill 升级 |
| **v2.4** | `knowledge/Papers/index.yaml` + `paper-note-sync` 增强 | 脚本层扩展 |
| **v3（可选）** | PDF fallback 通道：`runs/{id}/pdfs/` 放本地 PDF，Claude 用 Read 原生读取做二次抽取 | 新约定 + 小 skill |
| **v4（可选）** | 引入极小规模向量检索（只对 card `key_contribution` 做嵌入），用于"跨 run 找相关论文"。**仅在用户自己提出需求时才做。** | 一个 Python 胶水脚本，不落成主链依赖 |

> **v2.0 的位置调整说明**：之前的 v2.0 是 `query_plan.yaml` + `evidence_ledger` + 分层抽取。但在用户明确"高质量论文是核心要求"后，**`paper-screen` + venue hard gate 必须优先于所有其他改动**。原因：没有 venue gate，后面再好的 evidence ledger 和分层抽取也只是在低质量论文上做的精致化工作，是把地基上的问题往上推。

---

## 10. 与 `方案.md` 的关键分歧总结

| 维度 | 方案.md | 本设计 | 理由 |
|---|---|---|---|
| 控制面 | LangGraph workflow | Claude Code + /slash skill steps | Skill 天然是有状态工作流，不需要外部 DAG |
| LLM 访问 | LiteLLM 多 provider | 直接 Claude | Claude Code 单一后端 |
| Schema 层 | Pydantic + Instructor | JSON Schema + validate_json.py | 字段数不大，Python 胶水足够 |
| 证据来源 | Docling/GROBID/Marker parse PDF | WebSearch + URL + 可选本地 PDF Read | 现数据源不含 PDF；引入三套 parser 是为不存在的阶段造基建 |
| Chunk 存储 | LanceDB hybrid | ❌ 不切 chunk | 不做 RAG-style answer，直接做 card-first 抽取 |
| 结构化元数据 | SQLite + FTS5 | YAML + 文件系统 + Glob | 规模上限几千篇内，YAML 完全够 |
| 调度 | Prefect backfill | Claude Code subagent + 用户确认批次 | 重调度器对单人研究工作流是负担 |
| Agent 使用 | graph node 内嵌 agent | 同；`paper-search-agent` + 可选 `paper-extract-agent` | 思想一致 |
| Evidence ledger | DB 表 | card JSON 内嵌 + markdown 尾注 | 同样可追，成本更低 |
| 可比性解析 | comparability resolver 层 | `paper-comparison` Step 0 | 思想继承 |
| 分层抽取 | 五类 extractor | 同一 agent 内五段 prompt | 思想继承，实现更轻 |

---

## 11. 结论

**`方案.md` 不合理，因为它把"工业级论文工厂"的基建全套搬到了一个本应轻量的本地研究工作流上。但它的架构原则是对的。**

本设计的做法是：
- **继承原方案全部有价值的架构思想**（artifact-first / card-first / row-first / evidence ledger / comparability / 分层抽取 / schema 版本化 / 硬过滤 + 配额 / 研究判断 vs 确定性节点二分）
- **用 Claude Code 原生 primitive（skill、subagent、文件系统、YAML/JSON）来承载这些思想**
- **在现有 `claude_research/` 系统上增量演进**，不重写

最终用户得到的是：
- 一套**和原方案架构等价**的研究流水线
- **而工程复杂度下降一个量级**（没有 LangGraph / LiteLLM / Docling / SQLite / LanceDB / Prefect / Pydantic / Instructor）
- **在 Claude Code 终端里直接 /slash 就能跑**

这才是 `方案.md` 开篇那句话的正确落法：

> "把它做成'可恢复的研究工厂'，不要做成'会聊天的论文机器人'。"

同样的目标，skill 架构同样能达成，而且更轻。
