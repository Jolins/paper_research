---
user-invocable: true
description: 为每篇论文启动独立 agent 进行深度调研与结构化抽取。
allowed-tools: Bash, Read, Write, Glob, WebSearch, Task
---

# Paper Research Deep - 深度论文抽取

## 触发方式
`/paper-research-deep`

## 执行流程

### Step 1: 自动定位 Outline

查找 `runs/*/outline.yaml` 文件。如有多个 run 目录，读取 `runs/index.yaml` 显示列表，让用户按序号选择。

读取 outline.yaml 获取 items 列表、execution 配置（含 items_per_agent）。

### Step 2: 断点续传检查
- 检查 output_dir 下已完成的 JSON 文件
- 跳过已完成的 items

### Step 3: 分批执行
- 按 batch_size 分批（完成一批需要得到用户同意才可进行下一批）
- 每个 agent 负责 items_per_agent 个项目
- 启动 paper-search-agent（后台并行，禁用 task output）

**参数获取**:
- `{topic}`: outline.yaml 中的 topic 字段
- `{item_name}`: item 的 name 字段
- `{item_related_info}`: item 的完整 yaml 内容（name + type + category + venue + description）
- `{output_dir}`: outline.yaml 中 execution.output_dir（默认 ./results）
- `{fields_path}`: runs/{run_id}/fields.yaml 的绝对路径
- `{output_path}`: {output_dir}/{item_name_slug}.json 的绝对路径
- `{validate_script_path}`: scripts/validate_json.py 的绝对路径

**硬约束**: 以下 prompt 必须严格复述，仅替换 {xxx} 变量。

**Prompt 模板**:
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

### Step 4: 等待与监控
- 等待当前批次完成
- 启动下一批
- 显示进度

### Step 5: 汇总报告
全部完成后输出：
- 完成数量
- 失败/不确定标记的 items
- 输出目录
