---
user-invocable: true
description: 向现有论文 outline 补充论文/调研对象。
allowed-tools: Bash, Read, Write, Glob, WebSearch, Task, AskUserQuestion
---

# Paper Research Add Items - 补充论文

## 触发方式
`/paper-research-add-items`

## 执行流程

### Step 1: 自动定位 Outline

查找 `runs/*/outline.yaml`。如有多个 run 目录，读取 `runs/index.yaml` 显示列表，让用户按序号选择。

### Step 2: 并行获取补充来源

同时进行：
- **A. 询问用户**: 需要补充哪些论文？有具体名称吗？
- **B. 询问是否需要 Web Search**: 是否启动 paper-search-agent 搜索更多论文？

如果启动搜索，agent 须加载 `ad-robotics-papers.md` 搜索模块，搜索 query 包含 venue 限定。

### Step 3: 合并更新

- 将新 items 追加到 outline.yaml
- 展示给用户确认
- 避免重复（按论文标题去重）
- 保存更新后的 outline.yaml
- 更新 `runs/index.yaml` 中对应条目的 items_count

## 输出
更新后的 `runs/{run_id}/outline.yaml`（原地修改）
