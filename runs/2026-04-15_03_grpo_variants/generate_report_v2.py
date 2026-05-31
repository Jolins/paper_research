#!/usr/bin/env python3
"""Narrative report generator for run 2026-04-15_03_grpo_variants.

读取 results/*.json，按 fields.yaml 的分类顺序生成完整 narrative 报告。
- TOC 带锚点跳转与摘要字段
- 详细内容按 fields.yaml 的 category 顺序组织
- 跳过 [uncertain] / uncertain 数组 / None / 空字符串
- _sources 作"参考来源"小节，_evidence 作脚注
- 复杂值自适应格式化（list of dicts / 长 list / 嵌套 dict / 长文本 blockquote）
"""

import json
import re
from pathlib import Path

import yaml

RUN_DIR = Path(__file__).parent
RESULTS_DIR = RUN_DIR / "results"
FIELDS_PATH = RUN_DIR / "fields.yaml"
OUTPUT_PATH = RUN_DIR / "reports" / "report-v2.md"

# 多语言别名映射（与 validate_json.py 保持一致的 category key）
CATEGORY_ALIASES = {
    "论文基本信息": ["paper_info", "论文基本信息", "basic_info", "基本信息"],
    "研究定位": ["research_positioning", "研究定位"],
    "方法概述": ["method_overview", "方法概述"],
    "GRPO 核心设计": ["grpo_core_design", "GRPO 核心设计", "grpo_core"],
    "评估与结果": ["evaluation", "评估与结果", "eval"],
    "稳定性与有效性": ["stability_and_effectiveness", "稳定性与有效性", "stability"],
    "溯源": ["provenance", "溯源"],
}

CATEGORY_EMOJI = {
    "论文基本信息": "📄",
    "研究定位": "🎯",
    "方法概述": "🧭",
    "GRPO 核心设计": "⚙️",
    "评估与结果": "📊",
    "稳定性与有效性": "🔧",
    "溯源": "🔗",
}

UNCERTAIN_MARKER = "[uncertain]"


def load_fields():
    with FIELDS_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_papers():
    papers = []
    for jp in sorted(RESULTS_DIR.glob("*.json")):
        with jp.open(encoding="utf-8") as f:
            papers.append((jp.stem, json.load(f)))
    return papers


def is_uncertain(key, value, uncertain_list):
    """判断一个字段是否应被跳过（不确定或空）。"""
    if key in uncertain_list:
        return True
    if value is None:
        return True
    if isinstance(value, str):
        if not value.strip():
            return True
        if UNCERTAIN_MARKER in value:
            return True
    if isinstance(value, list) and not value:
        return True
    if isinstance(value, dict) and not value:
        return True
    return False


def find_field(data, field_name):
    """从 JSON 中查找字段值：顶层 → category 别名映射 → 遍历嵌套。"""
    if field_name in data:
        return data[field_name]
    for cat_name, aliases in CATEGORY_ALIASES.items():
        for alias in aliases:
            if alias in data and isinstance(data[alias], dict):
                if field_name in data[alias]:
                    return data[alias][field_name]
    for v in data.values():
        if isinstance(v, dict) and field_name in v:
            return v[field_name]
    return None


def slugify(text):
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[-\s]+", "-", text)


def format_value(value, indent=0):
    """将字段值格式化为 markdown。"""
    pad = "  " * indent
    if isinstance(value, list):
        if not value:
            return "-"
        # list of dicts → 每项用 | 分隔 key:value
        if all(isinstance(x, dict) for x in value):
            lines = []
            for i, item in enumerate(value, 1):
                parts = [f"**{k}**: {format_value(v)}" for k, v in item.items() if v not in (None, "")]
                lines.append(f"{pad}{i}. " + " · ".join(parts))
            return "\n".join(lines)
        # list of strings
        long_list = any(isinstance(x, str) and len(x) > 50 for x in value)
        if long_list or len(value) > 4:
            return "\n" + "\n".join(f"{pad}- {x}" for x in value)
        return "、".join(str(x) for x in value)
    if isinstance(value, dict):
        lines = []
        for k, v in value.items():
            lines.append(f"{pad}- **{k}**: {format_value(v, indent + 1)}")
        return "\n" + "\n".join(lines)
    text = str(value).strip()
    if len(text) > 150:
        return "\n\n" + "\n".join(f"{pad}> {line}" for line in text.split("\n"))
    return text


def render_field(key, value, description=""):
    formatted = format_value(value)
    if "\n" in formatted:
        return f"- **{key}**{f' _{description}_' if description else ''}:{formatted}"
    return f"- **{key}**{f' _{description}_' if description else ''}: {formatted}"


def build_paper_section(slug, data, fields_def):
    """组装单篇论文的完整章节。"""
    title = data.get("title", slug)
    anchor = slugify(f"{slug}-{title[:40]}")

    uncertain_list = data.get("uncertain", []) or []
    sections = []

    # 标题与摘要
    year = data.get("year", "")
    venue = data.get("venue", "")
    lab = data.get("author_lab", "")
    summary_header = f"## {title}"
    sections.append(f'<a id="{anchor}"></a>\n{summary_header}')
    sections.append(f"**{year}** · {venue} · {lab}\n")
    key_contrib = data.get("key_contribution", "")
    if key_contrib and UNCERTAIN_MARKER not in key_contrib:
        sections.append(f"> {key_contrib}\n")

    # 按 fields.yaml 的 category 顺序渲染
    rendered_keys = set()
    for category in fields_def.get("field_categories", []):
        cat_name = category["category"]
        cat_lines = []
        for field in category["fields"]:
            fname = field["name"]
            if fname in ("_sources", "_evidence"):
                continue
            val = find_field(data, fname)
            if is_uncertain(fname, val, uncertain_list):
                continue
            cat_lines.append(render_field(fname, val, field.get("description", "")))
            rendered_keys.add(fname)
        if cat_lines:
            emoji = CATEGORY_EMOJI.get(cat_name, "")
            sections.append(f"### {emoji} {cat_name}".strip())
            sections.append("\n".join(cat_lines) + "\n")

    # 额外字段（JSON 中有但 fields.yaml 中没定义的）
    extras = []
    RESERVED = {"uncertain", "_sources", "_evidence", "_source_file"}
    for k, v in data.items():
        if k in RESERVED:
            continue
        if k in rendered_keys:
            continue
        if isinstance(v, dict):
            continue  # 嵌套 dict 通常是 category，已被处理
        if is_uncertain(k, v, uncertain_list):
            continue
        extras.append(render_field(k, v))
    if extras:
        sections.append("### ℹ️ 其他信息")
        sections.append("\n".join(extras) + "\n")

    # _evidence 作脚注
    evidence = data.get("_evidence") or {}
    if isinstance(evidence, dict) and evidence:
        ev_lines = []
        for k, v in evidence.items():
            if not v:
                continue
            ev_lines.append(f"- **{k}**: {v}")
        if ev_lines:
            sections.append("### 📌 关键字段证据")
            sections.append("\n".join(ev_lines) + "\n")

    # _sources 作参考来源
    sources = data.get("_sources") or []
    if sources:
        src_lines = [f"- <{s}>" for s in sources]
        sections.append("### 🔗 参考来源")
        sections.append("\n".join(src_lines) + "\n")

    sections.append("---\n")
    return anchor, title, year, venue, "\n".join(sections)


def main():
    fields_def = load_fields()
    papers = load_papers()

    # 按 year (desc), arxiv_id (asc) 排序
    def sort_key(item):
        _, data = item
        year = data.get("year", 0) or 0
        try:
            year_int = int(year)
        except (ValueError, TypeError):
            year_int = 0
        return (-year_int, data.get("arxiv_id", "zzz"))

    papers.sort(key=sort_key)

    # 生成 TOC
    toc_entries = []
    body_sections = []
    for slug, data in papers:
        anchor, title, year, venue, body = build_paper_section(slug, data, fields_def)
        summary = data.get("key_contribution", "")
        if summary and len(summary) > 120:
            summary = summary[:120].rstrip() + "…"
        toc_entries.append(
            f"- [`{slug}`](#{anchor}) **{title}** — {year}, {venue}\n  > {summary}"
        )
        body_sections.append(body)

    # 读取 outline 元数据
    outline_path = RUN_DIR / "outline.yaml"
    topic = "GRPO 变体与改进"
    if outline_path.exists():
        with outline_path.open(encoding="utf-8") as f:
            outline = yaml.safe_load(f)
        topic = outline.get("topic", topic)

    header = f"""# {topic} — 深度调研报告

**Run**: `{RUN_DIR.name}`
**论文总数**: {len(papers)}
**生成时间**: 2026-04-15

---

## 📚 目录

{chr(10).join(toc_entries)}

---

"""

    output = header + "\n".join(body_sections)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(output, encoding="utf-8")
    print(f"[OK] 生成 {OUTPUT_PATH} ({len(papers)} 篇论文, {len(output)} 字符)")


if __name__ == "__main__":
    main()
