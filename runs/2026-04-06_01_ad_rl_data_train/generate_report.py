#!/usr/bin/env python3
"""论文汇总报告生成器

读取 results/ 下所有 JSON，结合 fields.yaml 字段定义，
生成 Markdown 格式的汇总��告。
"""

import json
import re
from pathlib import Path

import yaml

# === 配置 ===
RUN_DIR = Path(__file__).parent
RESULTS_DIR = RUN_DIR / "results"
FIELDS_PATH = RUN_DIR / "fields.yaml"
OUTLINE_PATH = RUN_DIR / "outline.yaml"
OUTPUT_DIR = RUN_DIR / "reports"
OUTPUT_PATH = OUTPUT_DIR / "report.md"

# 目录中显示的摘要字段
SUMMARY_FIELDS = ["venue", "rl_paradigm", "open_source_status"]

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
    "世界模型特化": ["world_model_specific", "世���模型特化"],
    "评估与结果": ["evaluation", "评���与结果"],
    "可复现性": ["reproducibility", "可复现性"],
    "溯源": ["provenance", "溯源"],
    "具身智能特化": ["embodied_specific", "具身智��特化"],
    "感知特化": ["perception_specific", "感知特化"],
    "预测特化": ["prediction_specific", "预测特化"],
    "规划特化": ["planning_specific", "规��特化"],
    "数据集特化": ["dataset_specific", "数据集特化"],
    "数据组织与训练效率": ["data_training_efficiency", "��据组织与训练效率"],
}

SKIP_KEYS = {"_source_file", "uncertain", "_sources", "_evidence"}
INTERNAL_KEYS = SKIP_KEYS | {"_source_file"}


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_fields(fields_path):
    """加载字段定义，返回 {field_name: (category, description, required)} 和有序分类列表"""
    data = load_yaml(fields_path)
    field_map = {}
    categories_ordered = []
    for cat in data.get("field_categories", []):
        cat_name = cat["category"]
        categories_ordered.append(cat_name)
        for field in cat.get("fields", []):
            field_map[field["name"]] = (
                cat_name,
                field.get("description", ""),
                field.get("required", False),
            )
    return field_map, categories_ordered


def find_field_value(data, field_name):
    """在 JSON 中查找字段值：顶层 -> category 映射 -> 遍历嵌套"""
    if field_name in data:
        return data[field_name]
    nested_keys = {k for keys in CATEGORY_MAPPING.values() for k in keys}
    for key, val in data.items():
        if key in nested_keys and isinstance(val, dict):
            if field_name in val:
                return val[field_name]
    for key, val in data.items():
        if key not in SKIP_KEYS and isinstance(val, dict) and field_name in val:
            return val[field_name]
    return None


def is_uncertain(data, field_name, value):
    """检查字段是否不确定"""
    uncertain_list = data.get("uncertain", [])
    if field_name in uncertain_list:
        return True
    if isinstance(value, str) and "[uncertain]" in value:
        return True
    return False


def should_skip(data, field_name, value):
    """判断是否跳过该字段"""
    if value is None or value == "" or value == []:
        return True
    if is_uncertain(data, field_name, value):
        return True
    return False


def format_value(value, indent=0):
    """格式化字段值为 Markdown"""
    prefix = "  " * indent
    if isinstance(value, list):
        if not value:
            return "无"
        if all(isinstance(v, dict) for v in value):
            lines = []
            for item in value:
                parts = [f"{k}: {v}" for k, v in item.items()]
                lines.append(f"{prefix}- {' | '.join(parts)}")
            return "\n".join(lines)
        if len(value) <= 5 and all(isinstance(v, str) and len(v) < 50 for v in value):
            return ", ".join(str(v) for v in value)
        lines = [f"{prefix}- {v}" for v in value]
        return "\n".join(lines)
    if isinstance(value, dict):
        lines = []
        for k, v in value.items():
            if isinstance(v, dict):
                lines.append(f"{prefix}- **{k}**:")
                for k2, v2 in v.items():
                    lines.append(f"{prefix}  - {k2}: {v2}")
            elif isinstance(v, list):
                lines.append(f"{prefix}- **{k}**: {format_value(v, indent + 1)}")
            else:
                lines.append(f"{prefix}- **{k}**: {v}")
        return "\n".join(lines)
    text = str(value)
    if len(text) > 100:
        return f"\n{prefix}> {text}"
    return text


def slugify(text):
    """生成 Markdown 锚点"""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s]+", "-", text)
    return text


def generate_report():
    field_map, categories_ordered = load_fields(FIELDS_PATH)
    outline = load_yaml(OUTLINE_PATH)

    # 按 outline 顺序加载 JSON
    json_files = sorted(RESULTS_DIR.glob("*.json"))
    papers = []
    for jf in json_files:
        data = load_json(jf)
        data["_source_file"] = jf.name
        papers.append(data)

    # 按 outline items 顺序排列
    outline_items = outline.get("items", [])
    item_order = {item["name"]: i for i, item in enumerate(outline_items)}

    def sort_key(paper):
        title = paper.get("title", "")
        return item_order.get(title, 999)

    papers.sort(key=sort_key)

    # 按 category 分组 outline items
    category_groups = {}
    for item in outline_items:
        cat = item.get("category", "其他")
        category_groups.setdefault(cat, []).append(item["name"])

    lines = []

    # === 标题 ===
    topic = outline.get("topic", "论文汇总报告")
    lines.append(f"# {topic}")
    lines.append("")
    lines.append(f"**研究问题**: {outline.get('research_question', '')}")
    lines.append(f"**研究模式**: {outline.get('research_mode', '')}")
    lines.append(f"**论文数量**: {len(papers)}")
    lines.append(f"**Run ID**: `{outline.get('run_id', '')}`")
    lines.append("")

    # === 目录 ===
    lines.append("---")
    lines.append("")
    lines.append("## 目录")
    lines.append("")

    current_cat = None
    idx = 0
    for paper in papers:
        title = paper.get("title", "Unknown")
        # 查找 category
        paper_cat = None
        for item in outline_items:
            if item["name"] == title:
                paper_cat = item.get("category", "其他")
                break
        if paper_cat is None:
            paper_cat = "其他"

        if paper_cat != current_cat:
            current_cat = paper_cat
            lines.append(f"\n**{current_cat}**\n")

        idx += 1
        anchor = slugify(title)
        summary_parts = []
        for sf in SUMMARY_FIELDS:
            val = find_field_value(paper, sf)
            if val and not should_skip(paper, sf, val):
                summary_parts.append(f"{sf}: {val}")
        summary_str = " | ".join(summary_parts) if summary_parts else ""
        lines.append(f"{idx}. [{title}](#{anchor}) — {summary_str}")

    lines.append("")
    lines.append("---")
    lines.append("")

    # === 详细内容 ===
    for i, paper in enumerate(papers):
        title = paper.get("title", "Unknown")
        lines.append(f"## {title}")
        lines.append("")

        # 获取 evidence 映射
        evidence = paper.get("_evidence", {})

        # 按 category 分组输出字段
        cat_fields = {}
        all_defined_fields = set()
        for fname, (cat, desc, req) in field_map.items():
            all_defined_fields.add(fname)
            val = find_field_value(paper, fname)
            if should_skip(paper, fname, val):
                continue
            cat_fields.setdefault(cat, []).append((fname, desc, val))

        for cat_name in categories_ordered:
            if cat_name not in cat_fields:
                continue
            fields = cat_fields[cat_name]
            lines.append(f"### {cat_name}")
            lines.append("")
            for fname, desc, val in fields:
                formatted = format_value(val)
                evidence_note = ""
                if fname in evidence:
                    evidence_note = f" ^({evidence[fname]})"
                elif f"metrics.{fname}" in evidence:
                    evidence_note = f" ^({evidence[f'metrics.{fname}']})"

                if "\n" in formatted:
                    lines.append(f"**{fname}**:{evidence_note}")
                    lines.append(formatted)
                else:
                    lines.append(f"- **{fname}**: {formatted}{evidence_note}")
            lines.append("")

        # 额外字段（JSON 中有但 fields.yaml 中未定义的）
        extra_fields = []
        for key, val in paper.items():
            if key in INTERNAL_KEYS or key in all_defined_fields:
                continue
            if should_skip(paper, key, val):
                continue
            extra_fields.append((key, val))

        if extra_fields:
            lines.append("### 其他信息")
            lines.append("")
            for fname, val in extra_fields:
                formatted = format_value(val)
                if "\n" in formatted:
                    lines.append(f"**{fname}**:")
                    lines.append(formatted)
                else:
                    lines.append(f"- **{fname}**: {formatted}")
            lines.append("")

        # _sources 渲染
        sources = paper.get("_sources", [])
        if sources:
            lines.append("### 参考来源")
            lines.append("")
            for src in sources:
                lines.append(f"- {src}")
            lines.append("")

        # uncertain 列表
        uncertain = paper.get("uncertain", [])
        if uncertain:
            lines.append(f"*不确定字段*: {', '.join(uncertain)}")
            lines.append("")

        lines.append("---")
        lines.append("")

    # 写入
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"报告已生成: {OUTPUT_PATH}")
    print(f"论文���量: {len(papers)}")
    print(f"总行数: {len(lines)}")


if __name__ == "__main__":
    generate_report()
