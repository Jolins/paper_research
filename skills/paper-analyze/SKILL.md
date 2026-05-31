---
name: paper-analyze
description: 论文分析一体化 skill：深度抽取每篇论文为 JSON，然后按 mode 生成横向对比矩阵 / 方向全景报告 / 汇总报告 / knowledge 同步。默认生成单篇 note + 对比矩阵。
user-invocable: true
allowed-tools: Read, Write, Bash, Glob, WebSearch, Task, AskUserQuestion
---

# Paper Analyze — 论文深度抽取 + 分析汇总（2-step 工作流 Step 2）

## 触发方式

```
/paper-analyze                                    # 自动定位最近 run，默认 mode
/paper-analyze <run_id>                           # 指定 run
/paper-analyze <run_id> --mode all                # 全部产物
/paper-analyze <run_id> --mode per_paper          # 只生成单篇 note
/paper-analyze <run_id> --mode compare            # 只生成对比矩阵
/paper-analyze <run_id> --mode landscape          # 只生成全景报告
/paper-analyze <run_id> --mode report             # 只生成 narrative 报告
/paper-analyze <run_id> --items "id1,id2"         # 只分析部分论文
/paper-analyze <run_id> --no-sync                 # 不回写 knowledge/
/paper-analyze <run_id> --rerun-deep              # 强制重跑 deep 抽取
```

## 定位

本 skill 是 paper 研究系统的 **分析入口**，一体完成「深度抽取」与「汇总分析」。

- 上游：`/paper-search` 产出的 `runs/{run_id}/outline.yaml`（含 `_screening_status=accepted` 的论文）
- 本 skill：对 accepted 论文并行启动 agent 抽取 JSON，然后按用户选择的 mode 生成各类分析产物
- 下游：knowledge/ 下的 canonical paper notes 和 direction-level knowledge

**默认 mode = `per_paper + compare`**：生成单篇 canonical note + 横向对比矩阵。其它产物（landscape / report / knowledge sync）按需再跑。

## 执行流程

### Step 0: 定位 run

**0.1 解析参数**

- 无位置参数：读取 `runs/index.yaml`，取最近 run（status != completed 优先）
- 有位置参数 `<run_id>`：直接使用
- 多个候选 run：用 AskUserQuestion 展示 index.yaml history 让用户选

**0.2 读取上下文**

- `runs/{run_id}/outline.yaml` — 论文列表
- `runs/{run_id}/fields.yaml` — 字段定义
- `runs/{run_id}/results/` — 已有的 JSON（若存在）

**0.3 过滤 items**

- 默认：只处理 `_screening_status=accepted` 或 `_screening_status=override` 的 item
- 若 outline.yaml 无 `_screening_status` 字段（没跑过 screen）：处理所有 `type=paper` 的 item
- 若 `--items "id1,id2"` 指定：只处理匹配的 item

### Step 1: Deep 抽取

**1.1 断点续传检查**

扫描 `runs/{run_id}/results/*.json`：
- 已存在且 validator 通过 → 默认跳过
- 不存在 → 加入待抽取队列
- 已存在但 `--rerun-deep` 设置 → 强制重跑
- 若存在旧 JSON：用 AskUserQuestion 询问 skip / rerun / incremental

**1.2 分批并行 agent**

按 outline.yaml 中 `execution.batch_size` 和 `execution.items_per_agent` 分批：
- 每批 `batch_size` 个 agent 并行
- 每个 agent 负责 `items_per_agent` 个论文
- 每批完成后展示进度，让用户确认是否继续下一批

**参数获取**
- `{topic}`: outline.yaml 的 topic 字段
- `{item_name}`: item 的 name 字段
- `{item_related_info}`: item 完整 yaml 内容
- `{output_dir}`: outline.yaml execution.output_dir（默认 ./results）
- `{fields_path}`: `runs/{run_id}/fields.yaml` 绝对路径
- `{output_path}`: `{output_dir}/{item_name_slug}.json` 绝对路径
- `{validate_script_path}`: `scripts/validate_json.py` 绝对路径

**硬约束**：下方 prompt 必须严格复述，仅替换 `{xxx}` 变量。

**Prompt 模板**：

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
3. JSON 末尾添加 uncertain 数组，列出所有不确定的字段名
4. JSON 末尾添加 _sources 数组，列出所有参考的 URL
5. JSON 末尾添加 _evidence 对象，将关键定量字段映射到证据出处
6. 所有字段值使用中文输出

## item 类型处理
- paper: 标准论文抽取
- dataset_or_benchmark: 侧重 scenario type / metrics / split / license
- method_family: 侧重 variants / evolution / key differences

## 输出路径
{output_path}

## 验证
完成 JSON 输出后运行:
python {validate_script_path} -f {fields_path} -j {output_path}
验证通过后才算完成。
"""
```

**1.3 汇总与更新 status**

全部完成后：
- 统计 完成/失败/不确定 数量
- 更新 `runs/index.yaml` 对应 run 的 status 为 `deep_done`

### Step 2: 按 mode 生成分析产物

根据 `--mode` 参数执行（默认 `per_paper,compare`）：

| mode | 产物 | 步骤 |
|---|---|---|
| `per_paper` | `knowledge/Papers/{slug}.md`（若 `--no-sync` 则跳过 sync） | Step 2.1 |
| `compare` | `runs/{run_id}/reports/comparison.md` | Step 2.2 |
| `landscape` | `runs/{run_id}/reports/landscape.md` | Step 2.3 |
| `report` | `runs/{run_id}/reports/report.md` | Step 2.4 |
| `all` | 全部上面 + knowledge sync | Step 2.1 + 2.2 + 2.3 + 2.4 + 2.5 |

**2.1 单篇 canonical note**

对每个 type=paper 的 JSON 运行：
```bash
python scripts/json_to_paper_note.py \
  --json-dir runs/{run_id}/results/ \
  --template templates/paper-note.md \
  --output-dir knowledge/Papers/
```

若 knowledge/Papers/ 下已有同名文件（`{Author}_{Year}_{ShortTitle}.md`）：更新已有 note 而不新建。

若 `--no-sync` 设置：生成到 `runs/{run_id}/reports/notes/` 而不同步到 knowledge/。

**2.2 横向对比矩阵**

用 AskUserQuestion 询问：
- 对比哪些论文？（默认全部 accepted，或 `--items` 指定）
- 对比哪些维度？（基于 fields.yaml 的字段，提供动态选项）
- 排序方式？（year / venue_tier / quality_score / 指标）

可选两种生成方式：

**方式 A：直接生成**（JSON 数量 ≤ 20 时推荐）
模型读取所有 JSON，直接生成 markdown 对比表格 + 分析。

**方式 B：脚本辅助**
```bash
python scripts/json_to_comparison.py \
  --json-dir runs/{run_id}/results/ \
  --fields "venue,year,learning_paradigm,policy_type,closed_loop_eval,driving_score" \
  --sort-by year \
  --output runs/{run_id}/reports/comparison.md
```

报告结构：
```markdown
# {topic} 横向对比

## 对比矩阵
| 论文 | Year | Venue | 方法 | ... |
|------|------|-------|------|-----|

## 维度分析
### 方法类型分布
### 评测情况
### 关键发现
```

**2.3 方向全景报告**（仅 `--mode all|landscape`）

```bash
python scripts/json_to_landscape.py \
  --json-dir runs/{run_id}/results/ \
  --template templates/landscape-report.md \
  --output runs/{run_id}/reports/landscape.md
```

或模型直接读 JSON 生成（若 ≤ 20 篇）。

报告结构：
1. 研究背景与问题定义
2. 方法分类与演进（按 learning_paradigm / policy_type 聚类）
3. 时间线与趋势
4. 评测现状
5. 关键发现（聚合统计）
6. 研究空白与机会
7. 推荐精读列表（按 quality_score / read_priority）

**2.4 Narrative 汇总报告**（仅 `--mode all|report`）

生成 `runs/{run_id}/generate_report.py` 脚本并执行：

**脚本要求**：
- 读取 output_dir 下所有 JSON
- 读取 fields.yaml 获取字段结构
- 覆盖每个 JSON 的所有字段值
- 跳过值包含 `[uncertain]` 的字段
- 跳过 uncertain 数组中列出的字段
- 生成 markdown：目录（锚点跳转 + 摘要字段）+ 详细内容（按字段分类）
- 保存到 `runs/{run_id}/reports/report.md`

**脚本技术要点**：
1. **JSON 结构兼容**：支持扁平和嵌套两种结构，字段查找顺序：顶层 → category 映射 → 遍历嵌套
2. **Category 多语言映射**：支持 `论文基本信息`/`paper_info`/`研究定位`/`research_positioning` 等别名
3. **复杂值格式化**：list of dicts → 每行 `|` 分隔；普通 list 短/长自适应；嵌套 dict 递归；长文本 blockquote
4. **_sources / _evidence 渲染**：_sources 末尾"参考来源"小节；_evidence 作脚注
5. **不确定值跳过**：值含 `[uncertain]` / 在 uncertain 数组 / None / 空字符串都跳过
6. **额外字段收集**：JSON 中有但 fields.yaml 中没定义的字段归入"其他信息"分类

**2.5 Knowledge 同步**（仅 `--mode all` 且 `--no-sync` 未设置）

- `knowledge/Papers/` — 单篇 canonical note（Step 2.1 已做）
- `knowledge/Knowledge/Literature-Overview.md` — 文献总览（覆盖方向、论文数、时间跨度、关键发现）
- `knowledge/Knowledge/Method-Families.md` — 方法家族（按 learning_paradigm 聚类、代表论文、演进路线）
- `knowledge/Knowledge/Research-Gaps.md` — 研究空白（从 landscape 提取）
- `knowledge/Inventory/{run_id}-inventory.md` — 论文清单

### Step 3: 更新 runs/index.yaml

把对应 run 的 status 更新：
- 只执行了 deep → `deep_done`
- 执行了 analysis 产物 → `analyzed`
- 执行了 knowledge sync → `completed`

追加字段：
```yaml
analyze_summary:
  extracted_count: XX
  generated_artifacts: [per_paper, compare, landscape, report]
  sync_done: true | false
```

## 输出

```
runs/{run_id}/
├── results/                           # Step 1 deep 抽取 JSON
│   ├── {paper_id_1}.json
│   └── ...
├── reports/                           # Step 2 分析产物
│   ├── comparison.md                  # 横向对比矩阵
│   ├── landscape.md                   # [可选] 全景报告
│   ├── report.md                      # [可选] narrative 汇总
│   └── notes/                         # [若 --no-sync] 单篇 note
└── generate_report.py                 # [若 report mode] 生成脚本

knowledge/                             # [若同步]
├── Papers/{slug}.md                   # 单篇 canonical note
├── Knowledge/
│   ├── Literature-Overview.md
│   ├── Method-Families.md
│   └── Research-Gaps.md
└── Inventory/{run_id}-inventory.md
```

## 关键约束

1. **默认 mode = `per_paper,compare`**：最实用的两个产物，其余按需
2. **Deep 抽取是前置条件**：所有分析产物都依赖 `results/*.json`，若缺失则先跑 Step 1
3. **断点续传**：已有 JSON 默认 skip，`--rerun-deep` 强制重跑
4. **只处理 accepted 论文**：尊重 `/paper-search` 的质量闸门判定；若无 `_screening_status` 字段则处理全部
5. **knowledge 同步可关闭**：`--no-sync` 让产物留在 run 目录，适合探索性分析
6. **index.yaml status 语义**：in_progress → screen_done → deep_done → analyzed → completed

## 对比旧 skill 映射

| 旧 skill | 在新 skill 中的对应步骤 |
|---|---|
| `/paper-research-deep` | Step 1 |
| `/paper-comparison` | Step 2.2 (mode compare) |
| `/paper-landscape` | Step 2.3 (mode landscape) |
| `/paper-report` | Step 2.4 (mode report) |
| `/paper-note-sync` | Step 2.1 + 2.5 (mode per_paper + knowledge sync) |
