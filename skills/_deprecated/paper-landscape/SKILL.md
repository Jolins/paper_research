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
读取 `runs/{run_id}/results/` 下所有 JSON。

### Step 3: 生成 landscape report
基于 `templates/landscape-report.md` 模板和所有 JSON 数据，生成报告。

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

## 生成方式

可选两种方式（使用 AskUserQuestion 询问用户偏好）:

**方式 A: 直接生成**
由模型直接读取所有 JSON 数据，综合分析后生成完整报告。适合 JSON 数量较少（< 20）的情况。

**方式 B: 脚本辅助**
运行 `python scripts/json_to_landscape.py` 生成统计数据骨架，再由模型填充分析文本。适合 JSON 数量较多的情况。

## 输出
- `runs/{run_id}/reports/landscape-report.md`
