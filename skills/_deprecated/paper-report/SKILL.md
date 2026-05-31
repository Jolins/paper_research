---
user-invocable: true
description: 将论文 JSON 结果汇总为 markdown 报告。
allowed-tools: Read, Write, Glob, Bash, AskUserQuestion
---

# Paper Report - 汇总报告

## 触发方式
`/paper-report`

## 执行流程

### Step 1: 定位结果目录
查找 `runs/*/outline.yaml`，读取 topic 和 output_dir 配置。如有多个 run，显示 `runs/index.yaml` 的 history 列表，使用 AskUserQuestion 让用户按序号选择。

### Step 2: 扫描可选摘要字段
读取所有 JSON 结果，提取适合在目录中显示的字段（数值型、简短指标），例如：
- venue, year, venue_tier
- learning_paradigm
- closed_loop_eval
- driving_score
- code_available

使用 AskUserQuestion 询问用户：
- 目录中除了论文名称外，还需要显示哪些字段？
- 提供动态选项列表（基于实际 JSON 中存在的字段）

### Step 3: 生成 Python 转换脚本
在 `runs/{run_id}/` 目录下生成 `generate_report.py`，脚本要求：
- 读取 output_dir 下所有 JSON
- 读取 fields.yaml 获取字段结构
- 覆盖每个 JSON 的所有字段值
- 跳过值包含 [uncertain] 的字段
- 跳过 uncertain 数组中列出的字段
- 生成 markdown 报告格式：目录（带锚点跳转+用户选择的摘要字段）+ 详细内容（按字段分类）
- 保存到 `runs/{run_id}/reports/report.md`

**目录格式要求**:
- 必须包含每一个 item
- 每个 item 显示：序号、名称（锚点链接）、用户选择的摘要字段
- 示例：`1. [Paper Title](#paper-title) - Venue: CoRL 2024 | Score: 82.3`

#### 脚本技术要点（必须遵循）

**1. JSON 结构兼容**
支持扁平和嵌套两种 JSON 结构。
字段查找顺序：顶层 -> category 映射 key -> 遍历所有嵌套 dict

**2. Category 多语言映射**
```python
CATEGORY_MAPPING = {
    "论文基本信息": ["paper_info", "论文基本信息"],
    "研究定位": ["research_positioning", "研究定位"],
    "方法概述": ["method_overview", "方法概述"],
    "RL方法特化": ["rl_method", "RL方法特化", "rl_specific"],
    "驾驶特化": ["driving_specific", "驾驶特化"],
    "驾驶评测指标": ["driving_metrics", "驾驶评测指标"],
    "IL方法特化": ["il_method", "IL方法特化", "il_specific"],
    "机器人特化": ["robot_specific", "机器人特化"],
    "模型特化": ["model_specific", "模型特化"],
    "世界模型特化": ["world_model_specific", "世界模型特化"],
    "评估与结果": ["evaluation", "评估与结果"],
    "可复现性": ["reproducibility", "可复现性"],
    "溯源": ["provenance", "溯源"],
    "具身智能特化": ["embodied_specific", "具身智能特化"],
    "感知特化": ["perception_specific", "感知特化"],
    "预测特化": ["prediction_specific", "预测特化"],
    "规划特化": ["planning_specific", "规划特化"],
    "数据集特化": ["dataset_specific", "数据集特化"],
}
```

**3. 复杂值格式化**
- list of dicts: 每个 dict 格式化为一行，用 ` | ` 分隔 kv
- 普通 list: 短列表用逗号连接，长列表换行显示
- 嵌套 dict: 递归格式化
- 长文本字符串（超过100字符）: 使用 blockquote 格式

**4. _sources 和 _evidence 的渲染**
- _sources: 在每个 item 末尾渲染为 "参考来源" 小节
- _evidence: 在相关指标旁以脚注形式标注

**5. 额外字段收集**
收集 JSON 中有但 fields.yaml 中没定义的字段，放入"其他信息"分类。过滤:
- 内部字段: `_source_file`, `uncertain`, `_sources`, `_evidence`
- uncertain 数组: 逐行显示

**6. 不确定值跳过**
跳过条件：
- 字段值包含 `[uncertain]` 字符串
- 字段名在 `uncertain` 数组中
- 字段值为 None 或空字符串

### Step 4: 执行脚本
运行 `python runs/{run_id}/generate_report.py`

## 输出
- `runs/{run_id}/generate_report.py` - 转换脚本
- `runs/{run_id}/reports/report.md` - 汇总报告
