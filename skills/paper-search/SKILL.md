---
name: paper-search
description: 论文检索一体化 skill：taxonomy 路由 + 初步 outline + web search 补全 + 质量过滤。一条命令产出 runs/{run_id}/ 下完整的 outline.yaml/fields.yaml/candidates.yaml/screening.yaml，后接 /paper-analyze 即可深度分析。
user-invocable: true
allowed-tools: Read, Write, Bash, Glob, WebSearch, Task, AskUserQuestion
---

# Paper Search — 论文检索 + 过滤（2-step 工作流 Step 1）

## 触发方式

```
/paper-search <research_question>                  # 新 run
/paper-search <research_question> --no-screen      # 跳过质量过滤
/paper-search --refine <run_id>                    # 补充现有 run 的 items / fields
```

## 定位

本 skill 是 paper 研究系统的 **检索入口**，一体完成「发现」与「质量闸门」。

- 上游：用户的研究问题
- 本 skill：taxonomy 路由 → outline 生成 → web search 补全 → 质量过滤 → 写入 run 目录
- 下游：`/paper-analyze` 读取本 skill 输出的 accepted 论文做深度抽取与分析汇总

**设计原则**：检索与过滤合并为单一 skill，但内部子步骤清晰；过滤默认开启（保证质量闸门生效），可通过 `--no-screen` 逃生阀跳过。

## 执行流程

### Step 0: 路由与模式判定

**0.1 判断是新建还是 refine**

- 若传入 `--refine <run_id>`：跳到 Step R（refine 模式）
- 否则：进入新建模式

**0.2 解析 research_question**

读取 `configs/taxonomy.yaml`，匹配 topic id（可多选）：
- keywords 字段做关键词匹配
- 对"GRPO/RLHF/reasoning"类问题路由到 `llm-vla`
- 对"自动驾驶 RL/IL"类问题路由到 `ad-reinforcement-learning` / `ad-imitation-learning`
- 对"机器人/具身"类问题路由到 `robot-learning` / `embodied-intelligence`
- 对"世界模型"类问题路由到 `world-model`

**0.3 判断 research_mode**

- "survey/综述/进展" → `survey`
- "如何/为什么/哪些改进" → `question`
- "A vs B/对比/差异" → `comparison`

**0.4 交互确认**（AskUserQuestion）

一次性问用户：
1. 路由到的 topic 是否正确？是否补充交叉方向？
2. research_mode 是否正确？
3. 时间范围（最近 1 年 / 2024 至今 / 不限）？
4. 是否启用 `--no-screen`（默认关闭 = screen 默认开启）？

### Step 1: 初步 outline 生成

读取 `configs/venue-prior.yaml` 获取 venue 优先级。

按 mode 生成候选列表：
- **survey**: 按时间和方法分支罗列代表论文
- **question**: 按"对该问题的贡献类型"分组
- **comparison**: 列出待比较方法 + 关键差异维度

item 类型支持 `paper / dataset_or_benchmark / method_family`。tier_1/tier_2 venue 的论文优先列出。

展示给用户并用 AskUserQuestion 确认是否需要增减。

### Step 2: Web search 补全

**参数获取**
- `{topic}`: 用户研究问题
- `{YYYY-MM-DD}`: 当前日期
- `{step1_output}`: Step 1 outline
- `{time_range}`: 用户指定的时间范围
- `{affinity_venues}`: 从 venue-prior.yaml 提取
- `{topic_keywords}`: 从 taxonomy.yaml 提取

**硬约束**：下方 prompt 必须严格复述，仅替换 `{xxx}` 变量。

启动 1 个 paper-search-agent：

```python
prompt = f"""## 任务
调研话题: {topic}
当前日期: {YYYY-MM-DD}

基于以下初步框架，补充最新论文和推荐调研字段。

## 已有框架
{step1_output}

## 领域约束
- 优先搜索以下 venue: {affinity_venues}
- 关键词: {topic_keywords}
- item 类型: paper / dataset_or_benchmark / method_family

## 目标
1. 验证已有 items 是否遗漏重要论文
2. 补充 {time_range} 内的最新论文
3. 特别关注: 顶会论文、高引用论文、开源代码论文
4. 补充调研字段维度

## 输出要求
直接返回结构化结果（不写文件）：

### 补充 Items
- paper_title (venue year): 贡献与为什么应加入
...

### 推荐字段
- field_name: 描述
...

### 信息来源
- [来源1](url1)
"""
```

Agent 返回后，合并到 outline 中，展示给用户确认。

### Step 3: fields.yaml 合并

运行：
```bash
python scripts/merge_field_profiles.py \
  --common configs/field-profiles/_common.yaml \
  --profiles configs/field-profiles/{matched_profile_1}.yaml [configs/field-profiles/{matched_profile_2}.yaml ...] \
  --output runs/{run_id}/fields.yaml
```

若 Step 2 agent 推荐了额外字段，在本地追加到 fields.yaml。用 AskUserQuestion 展示合并后的字段分类让用户确认。

### Step 4: 生成 run 目录与 outline.yaml

**4.1 目录命名**

读取 `runs/index.yaml` 的 `next_num`（不存在则初始化为 1），生成：
```
runs/{YYYY-MM-DD}_{NN:02d}_{topic_short}/
```
- topic_short 由模型从研究问题提取（≤20 字符，用 _ 连接）
- 用 AskUserQuestion 让用户确认或修改

**4.2 写入 outline.yaml**

```yaml
topic: "研究主题描述"
topic_ids: [matched-topic-id-1, matched-topic-id-2]
research_mode: survey | question | comparison
research_question: "用户原始问题"
run_id: "{YYYY-MM-DD}_{NN}_{topic_short}"
run_num: {NN}
time_range: "..."
venue_priority: [...]
items:
  - name: "Paper Title"
    type: paper
    category: "方法类别"
    venue: "Venue Year"
    description: "简述"
  - ...
execution:
  batch_size: 3
  items_per_agent: 2
  output_dir: ./results
notes:
  - "..."
```

### Step 5: [默认开] 质量过滤

若 `--no-screen` 被设置，跳过本步。

**5.1 构造 candidates.yaml**

从 outline.yaml 读取 items，转换为 candidates 格式：

```yaml
candidates:
  - id: <slug>
    title: "<title>"
    authors: ["...", ...]
    affiliations: ["...", ...]
    venue: "<venue + year>"
    year: <int>
    citation_count: <int>
    published_date: "YYYY-MM-DD"
    arxiv_id: "<id>"
    relevance_score: <0.0-1.0>
    abstract: "<text>"
    is_benchmark_anchor: false
    is_seminal: false
    cited_by_tier_1_or_2: false
    must_include: false
    role_hint: null
```

缺字段补全策略：
- `citation_count / published_date` 缺失 → WebSearch 补全（arXiv / Semantic Scholar / Google Scholar）
- `affiliations` 缺失 → 从论文首页抽取
- `relevance_score` 缺失 → LLM 基于 research question 评估 0-1
- `is_benchmark_anchor / is_seminal` 缺失 → 默认 false，仅对 nuScenes / nuPlan 等明显 anchor 置 true

保存到 `runs/{run_id}/candidates.yaml`。

**5.2 调用确定性引擎**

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
- `0` — tier_1+2 比例达标
- `2` — 比例不达标（screening.yaml 已写出，`constraint_violated_requires_user_confirmation=true`）
- `1` — 输入错误

**5.3 展示结果 + 用户确认**

读取 `runs/{run_id}/screening.yaml`，用 AskUserQuestion 展示：

```
paper-screen 结果摘要
─────────────────────────
输入候选:              XX 篇
版本家族合并后:        XX 篇
Accepted (tier_1/2):   XX 篇
Override (tier_3/4):   XX 篇
Tier cut (venue):      XX 篇
Citation cut:          XX 篇
tier_1+2 占比:         XX% (阈值 80%)
```

若 `tier_ratio_passed=true`：询问 accept / show_cut_list / manually_override / cancel
若 `tier_ratio_passed=false`：询问 relax / restrict / retry_search

若用户选 relax，追加 `user_overrides` 条目到 screening.yaml 并重跑 Step 5.2 或直接修改后重新校验。

**5.4 验证**

```bash
python scripts/validate_screening.py runs/{run_id}/screening.yaml
```

必须返回 `PASS`。

**5.5 回写 outline.yaml**

把 `screening.yaml` 中 `accepted` + `override` 合并回 outline.yaml 每个 item，追加：
```yaml
_screening_status: accepted | override | tier_cut | citation_cut
_tier: tier_1 | tier_2 | tier_3 | tier_4
_role: survey | seminal | benchmark | representative | recent_sota
_read_priority: P0 | P1 | P2
_quality_score: 0.XX
_override_reason: "..."   # 仅 override
_cut_reason: "..."        # 仅 cut
```

被 cut 的论文**保留在 outline.yaml 中**作为审计记录，不删除。

### Step 6: 更新 runs/index.yaml

追加 history 条目并递增 next_num：

```yaml
- num: {NN}
  date: "{YYYY-MM-DD}"
  dir: "{run_id}"
  topic: "用户原始问题"
  topic_ids: [...]
  mode: survey | question | comparison
  items_count: {N}
  status: screen_done | in_progress     # screen_done 若执行了 Step 5
  screening_summary:                    # 仅 Step 5 执行时填写
    total_accepted: XX
    total_override: XX
    total_tier_cut: XX
    total_citation_cut: XX
    tier_1_2_ratio: 0.XX
    tier_ratio_passed: true | false
```

## Step R: Refine 模式（--refine <run_id>）

用于补充现有 run 的 items 或 fields，替代原 `paper-research-add-items` / `paper-research-add-fields`。

**R.1 定位 run**

读取 `runs/{run_id}/outline.yaml` 和 `runs/{run_id}/fields.yaml`。

**R.2 询问补充目标**（AskUserQuestion）

- 补充 items？指定论文名 / 启动 web search / 从其他 run 导入
- 补充 fields？用户直接输入 / 从其他 profile 导入 / web search 搜建议维度

**R.3 执行补充**

- Items：去重后追加到 outline.yaml，更新 index.yaml 的 items_count
- Fields：追加到 fields.yaml 并提示用户 category / detail_level

**R.4 [可选] 重跑 screen**

若 items 发生变化且 `--no-screen` 未设置，自动重跑 Step 5（标记为 rerun）。

## 输出

```
runs/{YYYY-MM-DD}_{NN}_{topic_short}/
├── outline.yaml       # 已含 _screening_status / _tier / _role 字段（若 screen 启用）
├── fields.yaml
├── candidates.yaml    # 中间产物（screen 启用时）
└── screening.yaml     # 中间产物（screen 启用时）
```

## 关键约束

1. **screen 默认启用**：保证质量闸门生效；`--no-screen` 仅供特殊场景（如 GRPO 这类 arXiv-heavy 话题）
2. **被 cut 的论文保留**：作为审计记录，不从 outline.yaml 删除
3. **tier_1+2 ≥ 80% 硬约束**：不达标必须用户显式 override（relax / must_include）
4. **版本家族合并先于 tier cut**：防止误杀已中顶会的 arXiv preprint
5. **确定性引擎**：所有硬判定交给 `scripts/paper_screen.py`，skill 自身只做 I/O + 交互

## 后续命令

- `/paper-analyze` — 对 accepted 论文做深度抽取 + 对比 + landscape + knowledge sync
- `/paper-search --refine <run_id>` — 补充现有 run 的论文/字段
