---
user-invocable: true
description: 向现有论文调研补充字段定义。
allowed-tools: Bash, Read, Write, Glob, WebSearch, Task, AskUserQuestion
---

# Paper Research Add Fields - 补充调研字段

## 触发方式
`/paper-research-add-fields`

## 执行流程

### Step 1: 自动定位 Fields 文件

查找 `runs/*/fields.yaml`。如有多个 run 目录，读取 `runs/index.yaml` 显示列表，让用户按序号选择。

### Step 2: 获取补充来源

询问用户选择：
- **A. 用户直接输入**: 用户提供字段名称和描述
- **B. 从其他 field profile 导入**: 从 `configs/field-profiles/` 中选择其他方向的特化字段
- **C. Web Search 搜索**: 启动 paper-search-agent 搜索该领域常用调研维度

### Step 3: 展示并确认

- 展示建议的新字段列表
- 用户确认哪些字段需要添加
- 用户指定字段分类和 detail_level

### Step 4: 保存更新

将确认的字段追加到 fields.yaml，保存文件。

## 输出
更新后的 `runs/{run_id}/fields.yaml`（原地修改，需用户确认）
