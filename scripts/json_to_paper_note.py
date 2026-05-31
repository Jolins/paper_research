#!/usr/bin/env python3
"""JSON -> paper note 转换器

将 deep research 产出的 JSON 转换为 claude-scholar 格式的 paper note。

用法:
    python scripts/json_to_paper_note.py \
        --json runs/{run_id}/results/Paper_A.json \
        --template templates/paper-note.md \
        --output knowledge/Papers/AuthorA_2024_ShortTitle.md

    # 批量转换:
    python scripts/json_to_paper_note.py \
        --json-dir runs/{run_id}/results/ \
        --template templates/paper-note.md \
        --output-dir knowledge/Papers/
"""

import argparse
import json
import re
from pathlib import Path

import yaml


def slugify_paper(data):
    """生成 paper note 文件名: FirstAuthor_Year_ShortTitle"""
    authors = data.get("authors", [])
    first_author = authors[0].split()[-1] if authors else "Unknown"
    year = data.get("year", "XXXX")
    title = data.get("title", "Untitled")
    short = re.sub(r"[^a-zA-Z0-9 ]", "", title).split()[:4]
    short_title = "-".join(short)
    return f"{first_author}_{year}_{short_title}"


def json_to_frontmatter(data):
    """从 JSON 提取 frontmatter"""
    fm = {
        "type": "paper",
        "title": data.get("title", ""),
        "authors": data.get("authors", []),
        "year": data.get("year", ""),
        "venue": data.get("venue", ""),
        "venue_tier": data.get("venue_tier", ""),
        "doi": data.get("doi", ""),
        "url": data.get("url", ""),
        "arxiv_id": data.get("arxiv_id", ""),
        "code_repo": data.get("code_repo", ""),
        "status": "extracted",
        "topics": [],
        "keywords": [],
        "methods": [],
    }
    # 清理空值
    return {k: v for k, v in fm.items() if v}


def json_to_note_body(data):
    """从 JSON 提取 note body"""
    sections = []

    sections.append(f"## Claim\n{data.get('key_contribution', '(待填写)')}\n")
    sections.append(
        f"## Research question\n{data.get('research_question', '(待填写)')}\n"
    )
    sections.append(f"## Method\n{data.get('method_summary', '(待填写)')}\n")

    # Evidence: 合并 metrics + _evidence
    evidence_lines = []
    metrics = data.get("metrics", "")
    if metrics:
        evidence_lines.append(f"- {metrics}")
    _evidence = data.get("_evidence", {})
    for field, source in _evidence.items():
        evidence_lines.append(f"- {field}: {source}")
    sections.append("## Evidence\n" + "\n".join(evidence_lines) + "\n")

    sections.append("## Strengths\n(待填写)\n")
    sections.append(f"## Limitation\n{data.get('limitations', '(待填写)')}\n")

    # Key fields: 收集特化字段
    key_fields = []
    for k in [
        "learning_paradigm",
        "rl_paradigm",
        "il_paradigm",
        "policy_type",
        "policy_architecture",
        "reward_design",
        "action_space",
        "observation_space",
        "simulator_or_real_world",
        "closed_loop_eval",
        "embodiment_type",
        "task_type",
        "base_model",
        "model_role",
        "model_type",
        "generation_modality",
        "downstream_use",
    ]:
        v = data.get(k)
        if v:
            key_fields.append(f"- {k}: {v}")
    if key_fields:
        sections.append("## Key fields\n" + "\n".join(key_fields) + "\n")

    # Sources
    sources = data.get("_sources", [])
    if sources:
        source_lines = [f"- {s}" for s in sources]
        sections.append("## Sources\n" + "\n".join(source_lines) + "\n")

    return "\n".join(sections)


def convert(json_path, output_path):
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)

    fm = json_to_frontmatter(data)
    body = json_to_note_body(data)

    # 生成 YAML frontmatter
    fm_str = yaml.dump(
        fm, allow_unicode=True, default_flow_style=False, sort_keys=False
    )

    content = f"---\n{fm_str}---\n\n{body}"

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"  {Path(json_path).name} -> {output_path}")


def main():
    parser = argparse.ArgumentParser(description="JSON -> Paper Note 转换")
    parser.add_argument("--json", type=str, help="单个 JSON 文件")
    parser.add_argument("--json-dir", type=str, help="JSON 目录")
    parser.add_argument(
        "--template", type=str, default="templates/paper-note.md"
    )
    parser.add_argument("--output", type=str, help="输出文件路径")
    parser.add_argument("--output-dir", type=str, help="输出目录")
    args = parser.parse_args()

    if args.json:
        json_path = Path(args.json)
        with open(json_path, encoding="utf-8") as f:
            data = json.load(f)
        output = args.output or f"knowledge/Papers/{slugify_paper(data)}.md"
        convert(json_path, output)
    elif args.json_dir:
        output_dir = Path(args.output_dir or "knowledge/Papers")
        for jp in sorted(Path(args.json_dir).glob("*.json")):
            with open(jp, encoding="utf-8") as f:
                data = json.load(f)
            output = output_dir / f"{slugify_paper(data)}.md"
            convert(jp, output)
    else:
        parser.error("必须指定 --json 或 --json-dir")


if __name__ == "__main__":
    main()
