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
读取 `runs/{run_id}/results/*.json`。

定位方式：通过 `runs/index.yaml` 显示 history 列表，用户按序号选择；或使用最近一次 run。

### Step 2: 生成 paper notes
对每个 type=paper 的 JSON，运行:
```bash
python scripts/json_to_paper_note.py \
  --json runs/{run_id}/results/{paper_slug}.json \
  --template templates/paper-note.md \
  --output knowledge/Papers/{Author}_{Year}_{ShortTitle}.md
```

或批量转换:
```bash
python scripts/json_to_paper_note.py \
  --json-dir runs/{run_id}/results/ \
  --template templates/paper-note.md \
  --output-dir knowledge/Papers/
```

如果 knowledge/Papers/ 下已有同名文件，更新已有 note 而不新建。

### Step 3: 更新 Knowledge notes

基于所有 JSON 数据，更新方向级知识笔记:

- `knowledge/Knowledge/Literature-Overview.md` — 文献总览
  - 覆盖的方向
  - 论文总数
  - 时间跨度
  - 关键发现摘要

- `knowledge/Knowledge/Method-Families.md` — 方法家族
  - 按 learning_paradigm / policy_type 聚类
  - 各家族代表论文
  - 方法演进路线

- `knowledge/Knowledge/Research-Gaps.md` — 研究空白
  - 从 landscape report 或 JSON 分析中提取
  - 未被充分研究的问题
  - 缺失的评测维度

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

### Step 5: 更新 index.yaml
将 `runs/index.yaml` 中对应 run 的 status 更新为 `completed`。

## 输出
- `knowledge/Papers/*.md` (每篇论文一个)
- `knowledge/Knowledge/*.md` (方向级知识笔记)
- `knowledge/Inventory/{run_id}-inventory.md`
