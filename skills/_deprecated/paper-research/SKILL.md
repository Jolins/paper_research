---
user-invocable: true
allowed-tools: Read, Write, Glob, WebSearch, Task, AskUserQuestion
description: 对自动驾驶/机器人/具身智能/LLM/世界模型方向进行论文检索，生成结构化 outline。
---

# Paper Research - 论文检索

## 触发方式
`/paper-research <research_question_or_topic>`

## 执行流程

### Step 0: 研究问题解析与路由

读取 `configs/taxonomy.yaml`，根据用户输入匹配 topic:

1. 解析用户输入，判断研究模式:
   - **survey 模式**: "自动驾驶模仿学习最新进展"
   - **question 模式**: "RL 中 reward 冲突怎么解决"
   - **comparison 模式**: "diffusion policy vs behavior cloning"

2. 匹配最相关的 topic id（可多选）

3. 读取对应的 field profile + `_common.yaml`

使用 AskUserQuestion 确认:
- 匹配的方向是否正确？
- 是否需要补充交叉方向？
- 研究模式是否正确？

### Step 1: 模型知识生成初步框架

读取 `configs/venue-prior.yaml` 获取 venue 优先级。

基于 research_mode 调整生成策略:

- **survey 模式**: 按时间和方法分支罗列代表论文
- **question 模式**: 按"对该问题的贡献类型"组织
  - 例: reward 冲突问题 →
    - 直接研究 reward 冲突的论文
    - 提出 multi-objective RL 的论文
    - 使用 constrained RL / safe RL 的论文
    - 使用 reward shaping / reward learning 的论文
- **comparison 模式**: 列出待比较方法的代表论文 + 关键差异维度

生成论文列表时：
- 优先列出 venue-prior.yaml 中 tier_1/tier_2 的论文
- item 类型不限于 paper，支持: paper / dataset_or_benchmark / method_family
- 对于问题驱动模式，items 按"回答该问题的贡献度"排序

输出 {step1_output}，使用 AskUserQuestion 确认：
- items 列表是否需要增减？
- 字段框架是否满足需求？

### Step 2: Web Search 补充

使用 AskUserQuestion 询问时间范围（如：最近1年、2024年至今、不限）。

**参数获取**:
- `{topic}`: 用户研究问题/主题
- `{YYYY-MM-DD}`: 当前日期
- `{step1_output}`: Step 1 输出
- `{time_range}`: 用户指定的时间范围
- `{affinity_venues}`: 从 venue-prior.yaml 提取的亲和 venue 列表
- `{topic_keywords}`: 从 taxonomy.yaml 提取的关键词列表

**硬约束**: 以下 prompt 必须严格复述，仅替换 {xxx} 变量。

启动 1 个 paper-search-agent（后台），Prompt 模板:
```python
prompt = f"""## 任务
调研话题: {topic}
当前日期: {YYYY-MM-DD}

基于以下初步框架，补充最新论文和推荐调研字段。

## 已有框架
{step1_output}

## 领域约束
- 优先搜索以下 venue 的论文: {affinity_venues}
- 检索时使用以下领域关键词: {topic_keywords}
- item 类型: paper / dataset_or_benchmark / method_family

## 目标
1. 验证已有 items 是否遗漏重要论文
2. 补充 {time_range} 内的最新论文
3. 特别关注: 顶会论文、高引用论文、有开源代码的论文
4. 补充新的调研字段维度

## 输出要求
直接返回结构化结果（不写文件）：

### 补充 Items
- paper_title (venue year): 简要说明贡献与为什么应加入
...

### 推荐补充字段
- field_name: 字段描述
...

### 信息来源
- [来源1](url1)
- [来源2](url2)
"""
```

### Step 3: 字段 profile 合并

运行合并脚本:
```bash
python scripts/merge_field_profiles.py \
  --common configs/field-profiles/_common.yaml \
  --profiles configs/field-profiles/{matched_profile_1}.yaml [configs/field-profiles/{matched_profile_2}.yaml ...] \
  --output runs/{run_id}/fields.yaml
```

如果 Step 2 的 agent 推荐了额外字段，手动追加到 fields.yaml。

使用 AskUserQuestion 确认合并后的字段。

### Step 4: 生成 outline.yaml

合并 Step 1/2/3 的结果，生成 outline.yaml:

```yaml
topic: "研究主题描述"
topic_ids: [matched-topic-id-1, matched-topic-id-2]
research_mode: survey / question / comparison
research_question: "用户原始研究问题"
run_id: "{YYYY-MM-DD}_{NN}_{topic_short}"
run_num: {NN}
items:
  - name: "Paper Title"
    type: paper          # paper / dataset_or_benchmark / method_family
    category: "方法类别"
    venue: "Venue Year"
    description: "简述"
  - ...
execution:
  batch_size: 3          # 并行 agent 数量（AskUserQuestion 确认）
  items_per_agent: 2     # 每个 agent 调研项目数（AskUserQuestion 确认）
  output_dir: ./results
```

### Step 5: 生成目录与输出

1. 读取 `runs/index.yaml`，获取 `next_num`（若文件不存在则初始化 `next_num: 1`）
2. 生成目录名: `{YYYY-MM-DD}_{NN:02d}_{topic_short}`
   - topic_short 由模型从研究问题中提取，长度不超过 20 字符
   - 使用 AskUserQuestion 让用户确认或修改目录名
3. 创建目录: `runs/{run_id}/`
4. 保存 `outline.yaml` 和 `fields.yaml`
5. 更新 `runs/index.yaml`（追加 history 条目，递增 next_num）

index.yaml 条目格式:
```yaml
- num: {NN}
  date: {YYYY-MM-DD}
  dir: {run_id}
  topic: "用户原始研究问题"
  topic_ids: [...]
  mode: survey / question / comparison
  items_count: {N}
  status: in_progress
```

## 输出路径
```
runs/{YYYY-MM-DD}_{NN}_{topic_short}/
  ├── outline.yaml
  └── fields.yaml
```

## 后续命令
- `/paper-research-add-items` - 补充论文
- `/paper-research-add-fields` - 补充字段
- `/paper-research-deep` - 深度论文抽取
