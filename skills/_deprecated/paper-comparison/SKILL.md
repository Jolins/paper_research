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
查找 `runs/*/outline.yaml`，读取配置。如有多个 run，显示 `runs/index.yaml` 的 history 列表，使用 AskUserQuestion 让用户按序号选择。

### Step 2: 选择对比维度
使用 AskUserQuestion 询问:
- 对比哪些论文？（默认全部 type=paper 的 items）
- 对比哪些维度？（提供建议列表，基于 fields.yaml 中的字段）
- 排序方式？（按 year / venue_tier / 指标）

### Step 3: 生成对比矩阵

可选两种方式:

**方式 A: 直接生成**
模型读取所有 JSON，直接生成 markdown 对比表格和分析。

**方式 B: 脚本辅助**
运行:
```bash
python scripts/json_to_comparison.py \
  --json-dir runs/{run_id}/results/ \
  --fields "venue,year,learning_paradigm,policy_type,closed_loop_eval,driving_score" \
  --sort-by year \
  --output runs/{run_id}/reports/comparison-matrix.md
```

## 报告结构

```markdown
# {topic} 横向对比

## 对比矩阵

| 论文 | Year | Venue | 方法类型 | Action Space | 闭环评测 | Driving Score | 代码 |
|------|------|-------|---------|-------------|---------|--------------|------|
| Paper A | 2024 | CoRL | PPO | continuous | yes | 82.3 | yes |
| Paper B | 2024 | NeurIPS | DT | waypoint | yes | 78.1 | yes |

## 维度分析

### 方法类型分布
- RL 类: N 篇 (PPO: n, SAC: n)
- IL 类: N 篇 (BC: n, DAgger: n)

### 评测情况
- 闭环评测: N/M 篇
- 开环评测: N/M 篇
- 实车测试: N/M 篇

### 关键发现
- ...
```

## 输出
- `runs/{run_id}/reports/comparison-matrix.md`
