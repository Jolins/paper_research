# `/paper-screen` 用户指南

> 论文研究系统的**质量铁门**。它之前的所有流程只是"候选收集"，它之后的所有流程都默认读取已通过本 skill 的"已过关论文"。

---

## 1. 它做什么

给一堆候选论文，按方案 v2 §4.2 的 6 步硬规则筛选，输出一份 **tier_1 顶会 + tier_2 顶刊占比 ≥ 80%** 的高质量 reading list。

### 筛选流程总览

```
候选论文 (outline.yaml items)
        │
        ▼
┌──────────────────────────────┐
│ Step 1: Venue Hard Gate      │ ◀── configs/venue-prior.yaml
│ tier_1/2 直接放行            │     configs/author-prior.yaml
│ tier_3 需 override           │
│ tier_4 preprint 需 override  │
└──────────────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│ Step 2: Citation Gate        │
│ >1y: citation ≥ 50           │
│ 6-12m: citation ≥ 10         │
│ <6m: 无硬阈值                │
└──────────────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│ Step 3: Topic Drift Reject   │ ◀── LLM (由 skill 调用)
│ 过滤 buzzword-only 论文      │
└──────────────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│ Step 4: Author Prior 加权    │
│ 上限 +0.15                   │
│ 仅 relevance ≥ 0.6 时生效    │
└──────────────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│ Step 5: Role 配额            │
│ survey 1-2 / seminal 2-4     │
│ benchmark 1-3 / rep 5-8      │
│ recent_sota 4-6              │
└──────────────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│ Step 6: Reading List 硬约束  │
│ tier_1+2 ≥ 80% (必须)        │
└──────────────────────────────┘
        │
        ▼
   screening.yaml (5 段)
   ├── accepted (tier_1/2)
   ├── override (tier_3/4 破例)
   ├── tier_cut (被 venue gate 刷)
   ├── citation_cut (被 citation gate 刷)
   └── user_overrides
```

---

## 2. 怎么用

### 2.1 作为 skill 调用（推荐，日常使用）

前提：已经跑过 `/paper-research` 生成 `runs/{run_id}/outline.yaml`。

```
/paper-screen
```

skill 会：
1. 让你选择要筛选的 run
2. 把 outline items 转换为 candidates 格式（用 WebSearch 补全 citation_count / affiliations / published_date 等缺失字段）
3. 调用 Python 引擎
4. 展示筛选结果给你看
5. 如果 tier_1+2 比例不达标，让你三选一：
   - `relax`：显式放宽比例阈值（记入 user_overrides）
   - `restrict`：收紧配额后重跑
   - `retry_search`：回到 `/paper-research` 补充 tier_1/2 候选
6. 验证 screening.yaml 的 schema
7. 回写 outline.yaml + 更新 runs/index.yaml

完成后输入 `/paper-research-deep` 就会只对 accepted + override 论文做深度抽取。

### 2.2 作为 CLI 直接调用（调试 / 批量）

绕过 skill 层直接调 Python 引擎（无 LLM 调用，纯确定性）：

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
- `0` — 通过，tier 比例达标
- `2` — 通过但 tier 比例不达标，需要用户确认（stdout 会给 WARNING）
- `1` — 输入错误 / 异常

### 2.3 验证 screening.yaml

```bash
python scripts/validate_screening.py runs/{run_id}/screening.yaml
```

检查：
- 5 段结构完整（meta / accepted / tier_cut / citation_cut / override / user_overrides）
- meta 的 required 字段齐全
- tier_1+2 比例 ≥ 阈值 OR user_overrides 非空
- override 条目必须有 `override_reason`
- tier_cut / citation_cut 条目必须有 `reason`
- 数量一致性（meta.total_* == len(...)）
- paper_id 在所有段中唯一

---

## 3. 修改指南（"我想改，该动哪里？"）

质量系统的大多数"策略"都通过 **config 文件**来调，不用动 Python 代码。

### 3.1 我想调整 tier 分级（例如把 T-PAMI 加入顶刊）

**改这里**：`configs/venue-prior.yaml`

```yaml
tiers:
  tier_2:
    label: 顶级期刊
    weight: 0.95
    venues:
      - JMLR
      - Nature Machine Intelligence
      - T-RO
      - IJRR
      - RA-L
      - T-PAMI    # ← 新增
```

**然后重跑** `python scripts/paper_screen.py ...`。现存的 screening.yaml 不会自动更新——需要重跑。

**注意**：venue 匹配是**子串 + word boundary**。`"T-PAMI"` 会匹配 `"T-PAMI 2024"` 但不会匹配 `"T-PAMI-Workshop"`。

### 3.2 我想增加 / 删除顶尖团队

**改这里**：`configs/author-prior.yaml`

```yaml
industrial_labs:
  - name: Your New Lab
    affiliation_keywords: [your lab name, yln]   # 至少一个在论文 affiliations 字段中出现
    domains: [autonomous_driving, robotics]

academic_labs:
  - name: Your University Lab
    affiliation_keywords: [your university]
    pis: [PI Name 1, PI Name 2]                  # 或在 authors 字段中匹配 PI 名字
    domains: [robotics]
```

**维护规则**（见 `author-prior.yaml` 底部注释）：
- 新增一个 team 必须有 ≥ 2 篇 tier_1/2 论文支撑
- PI 跳槽时及时 review
- 每 6 个月整体 review 一次

### 3.3 我想调整 citation gate 阈值

**改这里**：`scripts/paper_screen.py` 顶部的常量：

```python
ONE_YEAR_DAYS = 365
SIX_MONTHS_DAYS = 180
CITATION_THRESHOLD_OVER_1Y = 50   # ← 可改
CITATION_THRESHOLD_6_12M = 10     # ← 可改
TIER_3_CITATION_OVERRIDE = 200    # ← tier_3 破例阈值
```

改完后务必**重跑单元测试**：

```bash
python scripts/tests/test_paper_screen.py
```

老测试假设 50/10/200 这三个值，所以改阈值可能触发测试失败——需要同步更新 `test_paper_screen.py` 中的断言。

### 3.4 我想调整 author prior 上限或 relevance 最低门槛

**改这里**：`scripts/paper_screen.py` 顶部：

```python
AUTHOR_PRIOR_BONUS_MAX = 0.15       # ← 上限（方案要求 10-15%，可在 0.10-0.15 间调）
AUTHOR_PRIOR_MIN_RELEVANCE = 0.6    # ← 低于此 relevance 则完全不加权
```

**关键**：`AUTHOR_PRIOR_MIN_RELEVANCE` 是防止"拯救低相关论文"的最后保险。改得太低会让顶尖团队的垃圾论文也混进 accepted list。建议不动或只调高。

### 3.5 我想调整 role quota

**改这里**：`scripts/paper_screen.py` 的 `DEFAULT_ROLE_QUOTAS`：

```python
DEFAULT_ROLE_QUOTAS = {
    "survey": (1, 2),           # (min, max)
    "benchmark": (1, 3),
    "seminal": (2, 4),
    "representative": (5, 8),
    "recent_sota": (4, 6),
}
```

或者为特定 run 临时覆盖——需要在 skill 层让用户通过 AskUserQuestion 传入自定义 quota。目前 CLI 不支持直接传 quota，只能动代码。

### 3.6 我想调整 quality score 权重

**改这里**：`scripts/paper_screen.py` 顶部：

```python
W_VENUE = 0.40      # venue tier 权重（目前最大）
W_RELEVANCE = 0.30
W_CITATION = 0.15
# author_prior_bonus 独立 0 或 0.15
```

**保持和 = 0.85**（author_prior 另外 0.15），否则 total 可能超出 1.0，破坏 `read_priority` 分段（P0 ≥ 0.85，P1 ≥ 0.70）。

### 3.7 我想改 80% 硬约束

**一次性放宽**（单次 run）：skill Step 3 里选 `relax`，skill 会写入 `user_overrides`。

**永久改默认值**：`scripts/paper_screen.py` 的 CLI 默认值：

```python
parser.add_argument("--tier-ratio-threshold", type=float, default=0.80)  # ← 改这里
```

或者每次跑 CLI 时用 `--tier-ratio-threshold 0.70` 覆盖。

**不要随便降这个值**——它是整个系统最核心的质量保证。如果你发现自己经常要降，说明 venue-prior.yaml 可能漏了关键 venue，应该先补 venue。

### 3.8 我想让 Step 3 的 Topic Drift Reject 更严格

**改这里**：`skills/paper-screen/SKILL.md` 的 Step 3 描述。Python 引擎不做 topic drift——这是 LLM 判断，由 skill 在 Step 1（构造 candidates.yaml）之前或 Step 2 之后调用。

你可以修改 SKILL.md 增加一个显式的 LLM 过滤段落，比如"在调用 paper_screen.py 前，先让 LLM 把所有候选的 title+abstract 和 research question 做一次 relevance 判断，drop 掉 relevance < 0.5 的论文"。

### 3.9 我想加新的 override 条件（例如"tier_3 只要开源代码就 override"）

**改这里**：`scripts/paper_screen.py` 的 `apply_venue_hard_gate` 函数。在 tier_3 或 tier_4 的 if 分支里加新条件。

然后**必须**：
1. 在 `test_paper_screen.py` 加对应的测试用例
2. 在 `author-prior.yaml` / `venue-prior.yaml` 如果有关联数据也要更新
3. 在 SKILL.md 的 Step 1 描述里同步更新

### 3.10 我想改 screening.yaml 的字段

**改这里（三处必须同步）**：
1. `scripts/paper_screen.py` 的 `run_screening` 函数末尾构造 result dict 的地方
2. `scripts/validate_screening.py` 的 `REQUIRED_*_FIELDS` 常量
3. `skills/paper-screen/SKILL.md` 的 Step 5 回写 outline.yaml 部分

改完后跑 validator + 单元测试验证一致性。

---

## 4. 文件清单（涉及 paper-screen 的所有文件）

```
claude_research/
├── configs/
│   ├── venue-prior.yaml                    ★ tier 分级（你要修改最多的地方）
│   └── author-prior.yaml                   ★ 顶尖团队白名单
│
├── scripts/
│   ├── paper_screen.py                     ★ 质量闸门引擎（纯确定性）
│   ├── validate_screening.py               ★ schema + invariant 验证器
│   └── tests/
│       ├── test_paper_screen.py            ★ 51 个单元测试
│       └── fixtures/
│           ├── demo_candidates.yaml        Demo 输入
│           ├── demo_screening.yaml         Demo 输出（tier 比例不达标示例）
│           └── demo_screening_confirmed.yaml  Demo 输出（用户 confirm 后）
│
└── skills/
    └── paper-screen/
        ├── SKILL.md                        ★ Claude Code 执行入口
        └── README.md                       这份指南
```

★ 标星的是**日常修改点**。其他文件是产物。

---

## 5. 自校验（证明系统可靠）

完整的自检流程：

```bash
cd claude_research

# 1) 单元测试 (51 个) — 覆盖所有硬规则
python3 scripts/tests/test_paper_screen.py

# 2) Live demo — 真实混合候选集
python3 scripts/paper_screen.py \
  --candidates scripts/tests/fixtures/demo_candidates.yaml \
  --venue-prior configs/venue-prior.yaml \
  --author-prior configs/author-prior.yaml \
  --output /tmp/screening.yaml \
  --run-id selfcheck
# 预期：退出码 2（因 demo 故意混入 tier 比例不达标的情况）

# 3) Validator — 对上一步的产出做 schema 校验
python3 scripts/validate_screening.py /tmp/screening.yaml
# 预期：退出码 1，报错 "HARD CONSTRAINT VIOLATED"
# 这恰好证明 validator 会拒绝未确认的不达标产出

# 4) 注入 user_override 后再验证
python3 -c "
import yaml
with open('/tmp/screening.yaml') as f: d = yaml.safe_load(f)
d['user_overrides'] = [{'action': 'relax_tier_ratio', 'from': 0.80, 'to': 0.60, 'reason': 'self-check', 'approved_at': '2026-04-14'}]
d['meta']['tier_ratio_passed'] = True
d['meta']['constraint_violated_requires_user_confirmation'] = False
with open('/tmp/screening.yaml', 'w') as f: yaml.dump(d, f, allow_unicode=True, sort_keys=False)
"
python3 scripts/validate_screening.py /tmp/screening.yaml
# 预期：PASS
```

---

## 6. 常见问题

### Q: 为什么一篇我认为很好的 arXiv 论文被 tier_cut 了？

A: 三选一 override 条件都没满足。检查：
- 作者机构是否在 `author-prior.yaml`？没有就加上（但要符合"≥ 2 篇 tier_1/2 论文"的维护规则）
- 是否已被 tier_1/2 论文引用？可以在 candidates.yaml 里手动设 `cited_by_tier_1_or_2: true`
- 是否 < 6 个月？超过就不符合"前沿价值"假设了
- 实在要留：加 `must_include: true`

### Q: T-PAMI / TMLR 为什么被 tier_cut？

A: 它们不在默认 `venue-prior.yaml`。这是**有意的**——venue-prior 是白名单，不应该悄悄加东西。要加就显式加（见 §3.1）。

### Q: 为什么同一篇论文出现两次？

A: 没有 `arxiv_id` 或 `version_family_id` 做合并。在 candidates.yaml 里手动给两个版本填相同的 `arxiv_id` 或 `version_family_id`，重跑就会合并。

### Q: 为什么 `quality_score` 最高也只到 0.XX，没到 1.0？

A: `total = venue(0-0.40) + relevance(0-0.30) + citation(0-0.15) + author_prior(0 或 0.15)`，理论上限就是 1.0。达不到说明某个维度被扣分了。看 `quality_breakdown` 找原因。

### Q: 我改了代码后测试挂了怎么办？

A: 先看挂的是哪条规则。单元测试文件 `test_paper_screen.py` 每个类对应方案里一条硬规则。挂了通常意味着你的改动破坏了某条不变量——要么回滚，要么同步更新测试断言（如果你是有意改规则）。

### Q: 可以把 Python 换掉吗？

A: 理论上可以，但不建议。Python 层的价值是**确定性 + 单元测试**——换成 LLM 判断就没了这两点。Python 做硬判定、LLM 做研究判断，这是方案 v2 的核心原则 0 之外最重要的分工。

---

## 7. 后续演进（v2.1+）

当前 v2.0 只实现了 paper-screen 硬白名单。下一步（按方案 §9 演进路线）：

- **v2.1**: `query_plan.yaml` + `evidence_ledger` + `paper-research-deep` 分层抽取
- **v2.2**: `paper-comparison` 加 comparability resolution
- **v2.3**: `paper-landscape` 加 consistency validator（其中一项检查："所有进入报告的论文都必须在 screening.yaml 的 accepted/override 段"）
- **v2.4**: `knowledge/Papers/index.yaml` 全局检索

每一步都在当前 v2.0 的基础上增量添加，不会动 paper-screen 的内部逻辑。
