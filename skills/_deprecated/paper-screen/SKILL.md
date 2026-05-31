---
name: paper-screen
description: 对论文候选集执行顶会顶刊硬白名单筛选，输出 ≥80% tier_1/2 占比的高质量 reading list。
user-invocable: true
allowed-tools: Read, Write, Bash, Glob, AskUserQuestion
---

# Paper Screen — 论文质量硬过滤（核心质量闸门）

## 触发方式
`/paper-screen`

## 定位

本 skill 是**整个 paper 研究系统的质量铁门**。

- 上游：`/paper-research` 输出候选论文（outline.yaml items）
- 本 skill：执行 venue hard gate + citation gate + role quota + 80% 硬约束
- 下游：`/paper-research-deep`、`/paper-comparison`、`/paper-landscape` 只读取本 skill **已过关**的论文

**一旦本 skill 放水，后续所有产物都会被污染**。因此本 skill 的执行必须严格、透明、可审计。

**最核心约束**：最终 reading list 中 tier_1（顶会）+ tier_2（顶刊）占比 ≥ 80%。

## 架构要点

本 skill 的**所有硬判定都交给纯 Python 脚本** `scripts/paper_screen.py`，skill 自身只负责：

1. 读取 run 上下文、用户交互、confirm
2. 把 `outline.yaml` 的 items 转成 candidates 格式（含 `affiliations / published_date / relevance_score` 等 screening 所需字段，可能需要 WebSearch 补全）
3. 调用 Python 引擎
4. 把结果展示给用户 + 让用户确认
5. 调用 validator
6. 回写 `outline.yaml`

这样做的收益：**质量判定是纯确定性的，可单元测试，不会被 LLM 漂移影响**。

## 执行流程

### Step 0: 定位 run 与已有 artifact

查找 `runs/*/outline.yaml` 文件。如有多个 run，读取 `runs/index.yaml` 的 history 列表，用 AskUserQuestion 让用户按序号选择。

读取：
- `runs/{run_id}/outline.yaml`
- `configs/venue-prior.yaml`
- `configs/author-prior.yaml`

检查是否已存在 `runs/{run_id}/screening.yaml`。若存在，用 AskUserQuestion 询问：
- **rerun**: 重算（覆盖）
- **adjust**: 基于现有结果调整（加 user_overrides）
- **skip**: 保留现状不动

### Step 1: 构造 candidates.yaml（字段补全）

从 `outline.yaml` 读取 items，转换为 `candidates.yaml` 格式。每个 item 需要的字段：

```yaml
candidates:
  - id: <slug>                        # 必填；与 outline item name 对应
    title: "<title>"                  # 必填
    authors: ["...", ...]             # 可选，用于 PI 名字匹配
    affiliations: ["...", ...]        # 重要：用于 author-prior 匹配
    venue: "<venue + year>"           # 必填；例 "NeurIPS 2024"
    year: <int>                       # 必填
    citation_count: <int>             # 必填；从 Semantic Scholar 或公开源
    published_date: "YYYY-MM-DD"      # 必填；若仅有年份则用 "YYYY-06-15"
    arxiv_id: "<id>"                  # 可选；用于 version family 合并
    version_family_id: null           # 可选；已知同族时手动标
    relevance_score: <0.0-1.0>        # 必填；由 paper-research 的 LLM 评估给出
    abstract: "<text>"                # 可选
    is_benchmark_anchor: false        # 可选；tier_3 override 条件之一
    is_seminal: false                 # 可选；tier_3 override 条件之一
    cited_by_tier_1_or_2: false       # 可选；tier_4 override 条件之一
    must_include: false               # 可选；用户显式 must include
    role_hint: null                   # 可选；survey/seminal/benchmark/representative/recent_sota
```

**字段不全怎么办**：

- `citation_count / published_date` 缺失 → 用 WebSearch 补全（arXiv / Semantic Scholar / Google Scholar）
- `affiliations` 缺失 → 从论文首页第一行机构行抽取
- `relevance_score` 缺失 → LLM 基于 `query_plan.yaml` 的 research question 判断每篇论文相关性（0-1）
- `is_benchmark_anchor / is_seminal` 缺失 → 默认 false；只对明显的 anchor paper（如 nuScenes / nuPlan）手动置 true

保存到 `runs/{run_id}/candidates.yaml`。

### Step 2: 调用确定性引擎

```bash
python scripts/paper_screen.py \
  --candidates runs/{run_id}/candidates.yaml \
  --venue-prior configs/venue-prior.yaml \
  --author-prior configs/author-prior.yaml \
  --output runs/{run_id}/screening.yaml \
  --total-target 20 \
  --tier-ratio-threshold 0.80 \
  --run-id {run_id}
```

退出码：
- `0`：通过，tier_1+2 比例达标
- `2`：tier_1+2 比例不达标（screening.yaml 已写出，但 `constraint_violated_requires_user_confirmation=true`），需要用户在 Step 3 显式 override
- `1`：输入错误或异常

### Step 3: 展示结果 + 用户确认（必须）

读取 `runs/{run_id}/screening.yaml`，用 AskUserQuestion 展示：

```
paper-screen 结果摘要
─────────────────────────
输入候选:              XX 篇
版本家族合并后:        XX 篇
✅ Accepted (tier_1/2): XX 篇
⚠️  Override (tier_3/4 破例): XX 篇
❌ Tier cut (venue):    XX 篇
❌ Citation cut:        XX 篇
tier_1+2 占比:         XX% (阈值 80%)
```

然后询问用户：

**问题 A — 如果 tier_ratio_passed=true**：
> "筛选通过 80% 硬约束。是否接受当前结果进入深度抽取？"
> 选项：accept / show_tier_cut_list / manually_override / cancel

**问题 B — 如果 tier_ratio_passed=false**：
> "⚠️ tier_1+2 占比 XX% 未达 80% 阈值。有三种选择："
> 1. `relax`：显式放宽阈值，记录到 user_overrides 后继续
> 2. `restrict`：收紧配额（降低 total_target 或移除 override），重新跑
> 3. `retry_search`：返回 `/paper-research` 补充 tier_1/2 候选

若用户选 `relax`，追加一条 user_overrides 条目：
```yaml
user_overrides:
  - action: relax_tier_ratio
    from: 0.80
    to: <user 输入的新阈值>
    reason: "<user 输入的理由>"
    approved_at: <ISO timestamp>
```

并**重跑** Step 2，但 `--tier-ratio-threshold` 换成新阈值。或者直接原地修改 screening.yaml 的 user_overrides 段（仅追加）并重新校验。

**问题 C — 手动增删**：
> "是否有论文需要手动添加到 must_include 或从 accepted 中移除？"

若有，修改 candidates.yaml 的 `must_include` 字段后重跑 Step 2。

### Step 4: 验证 screening.yaml

```bash
python scripts/validate_screening.py runs/{run_id}/screening.yaml
```

必须返回 `PASS`。若返回 `FAIL`：
- 读取错误列表
- 定位问题（通常是数量一致性、字段缺失或 tier_ratio）
- 修复 `screening.yaml` 或重跑 Step 2

### Step 5: 回写 outline.yaml

把 `screening.yaml` 中 `accepted` + `override` 合并回 `outline.yaml` 的 items 字段。每个 item 追加/更新：

```yaml
- name: "<slug>"
  ...
  _screening_status: accepted | override
  _tier: tier_1 | tier_2 | tier_3 | tier_4
  _role: survey | seminal | benchmark | representative | recent_sota
  _read_priority: P0 | P1 | P2
  _quality_score: 0.XX
  _override_reason: "..."   # 仅 override 项
```

被 `tier_cut` / `citation_cut` 的论文**不从 outline.yaml 删除**，而是标记：

```yaml
- name: "<slug>"
  ...
  _screening_status: tier_cut | citation_cut
  _cut_reason: "..."
```

保留这些条目的目的是审计——"哪些论文被刷掉、为什么"本身是研究结论的一部分。

### Step 6: 更新 runs/index.yaml

把对应 run 的 status 更新为 `screen_done`：

```yaml
- num: NN
  ...
  status: screen_done
  screening_summary:
    total_accepted: XX
    total_override: XX
    tier_1_2_ratio: 0.XX
    tier_ratio_passed: true | false
```

## 输出

- `runs/{run_id}/candidates.yaml` — 中间产物（补全字段后的候选集）
- `runs/{run_id}/screening.yaml` — 5 段筛选结果
- 更新后的 `runs/{run_id}/outline.yaml`
- 更新后的 `runs/index.yaml`

## 后续命令

- `/paper-research-deep` — 对通过筛选的论文做深度结构化抽取

## 自测

```bash
python scripts/tests/test_paper_screen.py
```

51 个单元测试覆盖 venue hard gate 所有分支、citation gate 三个时段、author prior 上限、version family 合并、role quota、80% 硬约束、端到端集成。通过 = 质量闸门可靠。

## 关键设计约束（方案 v2 §2.2 原则 0）

1. **tier_1 + tier_2 默认放行，不需要任何其他理由**
2. **tier_3 默认拒绝**，仅在 benchmark anchor / seminal / citation ≥ 200 三选一时 override
3. **tier_4 preprint 默认拒绝**，仅在 must_include / cited_by_tier_12 / (top team + < 6 个月) 三选一时 override
4. **作者加权上限 15%**，且仅在 relevance ≥ 0.6 时生效——**绝不拯救低相关论文**
5. **最终 reading list tier_1+2 占比 ≥ 80%**，低于阈值必须用户显式 override
6. **版本家族合并先于 tier cut**——防止误杀已中顶会的 arXiv preprint
