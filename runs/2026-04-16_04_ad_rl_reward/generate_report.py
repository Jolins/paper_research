#!/usr/bin/env python3
"""Generate narrative report from deep-extracted JSON files."""
import json, yaml, sys
from pathlib import Path

RUN_DIR = Path(__file__).parent
RESULTS_DIR = RUN_DIR / "results"
FIELDS_PATH = RUN_DIR / "fields.yaml"
OUTPUT = RUN_DIR / "reports" / "report.md"

CATEGORY_ALIASES = {
    "论文基本信息": ["paper_info", "basic_info"],
    "研究定位": ["research_positioning", "positioning"],
    "方法概述": ["method_overview", "method"],
    "评估与结果": ["evaluation", "results"],
    "可复现性": ["reproducibility"],
    "溯源": ["provenance", "sources"],
    "RL 方法特化": ["rl_specific", "rl_method"],
    "驾驶特化": ["driving_specific", "driving"],
    "驾驶评测指标": ["driving_metrics"],
    "规划特化": ["planning_specific", "planning"],
    "世界模型特化": ["world_model_specific", "world_model"],
    "IL 方法特化": ["il_specific", "il_method"],
    "Reward 设计深度": ["reward_design_depth", "reward_design_deep"],
    "基础模型相关": ["foundation_model", "foundation_model_related"],
}

def load_fields():
    with open(FIELDS_PATH) as f:
        data = yaml.safe_load(f)
    cat_fields = {}
    for cat in data.get("field_categories", []):
        name = cat["category"]
        fields = [fd["name"] for fd in cat.get("fields", [])]
        cat_fields[name] = fields
    return cat_fields

def find_value(paper, key):
    if key in paper:
        return paper[key]
    for v in paper.values():
        if isinstance(v, dict) and key in v:
            return v[key]
    return None

def fmt_value(val):
    if val is None or val == "" or val == []:
        return None
    if isinstance(val, list):
        if all(isinstance(x, dict) for x in val):
            lines = []
            for item in val:
                parts = [f"{k}: {v}" for k, v in item.items()]
                lines.append(" | ".join(parts))
            return "\n".join(f"  - {l}" for l in lines)
        if len(val) <= 3:
            return ", ".join(str(x) for x in val)
        return "\n".join(f"  - {x}" for x in val)
    if isinstance(val, dict):
        lines = [f"  - **{k}**: {v}" for k, v in val.items()]
        return "\n".join(lines)
    s = str(val)
    if "[uncertain]" in s:
        return None
    return s

def main():
    cat_fields = load_fields()
    jsons = sorted(RESULTS_DIR.glob("*.json"))
    papers = []
    for jp in jsons:
        with open(jp) as f:
            data = json.load(f)
        data["_file"] = jp.stem
        papers.append(data)

    uncertain_keys = set()
    lines = []
    lines.append(f"# 自动驾驶强化学习 Reward 研究综述 — 深度分析报告")
    lines.append(f"\n> 共 {len(papers)} 篇论文 | 时间范围 2024.06-2026.04 | 生成日期 2026-04-16\n")

    # TOC
    lines.append("## 目录\n")
    for i, p in enumerate(papers, 1):
        title = find_value(p, "title") or p["_file"]
        venue = find_value(p, "venue") or ""
        year = find_value(p, "year") or ""
        anchor = p["_file"]
        contrib = find_value(p, "key_contribution") or ""
        short = contrib[:80] + "..." if len(contrib) > 80 else contrib
        lines.append(f"{i}. [{title}](#{anchor}) ({venue} {year}) — {short}")

    # Per-paper sections
    for i, p in enumerate(papers, 1):
        title = find_value(p, "title") or p["_file"]
        anchor = p["_file"]
        lines.append(f"\n---\n\n## {i}. {title} {{#{anchor}}}\n")

        uncert = p.get("uncertain", [])
        if isinstance(uncert, list):
            uncertain_keys.update(uncert)

        for cat_name, field_names in cat_fields.items():
            cat_lines = []
            for fn in field_names:
                if fn in ("_sources", "_evidence"):
                    continue
                if fn in uncert:
                    continue
                val = find_value(p, fn)
                formatted = fmt_value(val)
                if formatted:
                    cat_lines.append(f"- **{fn}**: {formatted}")
            if cat_lines:
                lines.append(f"### {cat_name}\n")
                lines.append("\n".join(cat_lines))
                lines.append("")

        # Extra fields
        known = set()
        for flist in cat_fields.values():
            known.update(flist)
        known.update(["_file", "uncertain", "_sources", "_evidence"])
        extras = []
        for k, v in p.items():
            if k not in known and not k.startswith("_"):
                formatted = fmt_value(v)
                if formatted:
                    extras.append(f"- **{k}**: {formatted}")
        if extras:
            lines.append("### 其他信息\n")
            lines.append("\n".join(extras))
            lines.append("")

        # Sources
        sources = p.get("_sources", [])
        if sources:
            lines.append("### 参考来源\n")
            for s in sources[:10]:
                lines.append(f"- {s}")
            lines.append("")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w") as f:
        f.write("\n".join(lines))
    print(f"Report: {OUTPUT} ({len(lines)} lines, {len(papers)} papers)")

if __name__ == "__main__":
    main()
