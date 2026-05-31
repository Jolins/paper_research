#!/usr/bin/env python3
"""JSON set -> comparison matrix 转换器

读取一组论文 JSON，按用户指定维度生成 markdown 对比表格。

用法:
    python scripts/json_to_comparison.py \
        --json-dir runs/{run_id}/results/ \
        --fields venue,year,learning_paradigm,policy_type,closed_loop_eval,driving_score \
        --sort-by year \
        --output runs/{run_id}/reports/comparison-matrix.md
"""

import argparse
import json
from collections import Counter
from pathlib import Path


def load_all_json(json_dir):
    """读取目录下所有 JSON 文件"""
    papers = []
    for jp in sorted(Path(json_dir).glob("*.json")):
        with open(jp, encoding="utf-8") as f:
            data = json.load(f)
        data["_source_file"] = jp.name
        papers.append(data)
    return papers


def get_field(paper, field_name):
    """从论文 JSON 中提取字段值"""
    val = paper.get(field_name, "")
    if val is None:
        return "-"
    if isinstance(val, list):
        return ", ".join(str(v) for v in val)
    return str(val) if val else "-"


def generate_comparison_table(papers, fields, sort_by):
    """生成 markdown 对比表格"""
    # 排序
    if sort_by and sort_by in ("year", "venue_tier"):

        def sort_key(p):
            v = p.get(sort_by, "")
            if sort_by == "year":
                try:
                    return int(v)
                except (ValueError, TypeError):
                    return 0
            return str(v)

        papers.sort(key=sort_key, reverse=(sort_by == "year"))

    # 表头
    field_labels = {
        "title": "论文",
        "year": "Year",
        "venue": "Venue",
        "venue_tier": "Tier",
        "learning_paradigm": "学习范式",
        "policy_type": "策略类型",
        "rl_paradigm": "RL 范式",
        "il_paradigm": "IL 范式",
        "action_space": "动作空间",
        "observation_space": "观测空间",
        "closed_loop_eval": "闭环评测",
        "driving_score": "Driving Score",
        "route_completion": "Route Completion",
        "collision_rate": "Collision Rate",
        "code_available": "代码",
        "simulator_or_real_world": "环境",
        "reward_design": "Reward 设计",
        "modality": "输入模态",
        "dataset": "数据集",
    }

    display_fields = ["title"] + [f for f in fields if f != "title"]
    headers = [field_labels.get(f, f) for f in display_fields]

    lines = []
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("|" + "|".join(["------"] * len(headers)) + "|")

    for paper in papers:
        row = []
        for f in display_fields:
            val = get_field(paper, f)
            # 截断过长的值
            if len(val) > 50:
                val = val[:47] + "..."
            row.append(val)
        lines.append("| " + " | ".join(row) + " |")

    return "\n".join(lines)


def generate_distribution_analysis(papers, fields):
    """生成维度分布统计"""
    sections = []

    for field in fields:
        values = [get_field(p, field) for p in papers if get_field(p, field) != "-"]
        if not values:
            continue

        counter = Counter(values)
        if len(counter) <= 10:
            sections.append(f"### {field} 分布")
            for val, count in counter.most_common():
                sections.append(f"- {val}: {count} 篇")
            sections.append("")

    return "\n".join(sections)


def main():
    parser = argparse.ArgumentParser(description="JSON -> comparison matrix")
    parser.add_argument("--json-dir", required=True, help="JSON 目录")
    parser.add_argument(
        "--fields",
        required=True,
        help="对比字段列表，逗号分隔",
    )
    parser.add_argument("--sort-by", default="year", help="排序字段")
    parser.add_argument("--output", required=True, help="输出文件路径")
    args = parser.parse_args()

    papers = load_all_json(args.json_dir)
    if not papers:
        print("[警告] 未找到 JSON 文件")
        return

    fields = [f.strip() for f in args.fields.split(",")]

    # 获取 topic（从第一个 JSON 的上层 outline 读取，或使用默认值）
    topic = "论文"

    # 生成报告
    table = generate_comparison_table(papers, fields, args.sort_by)
    distribution = generate_distribution_analysis(papers, fields)

    # 统计
    total = len(papers)
    with_code = sum(
        1
        for p in papers
        if get_field(p, "code_available").lower() in ("yes", "是", "partial")
    )
    closed_loop = sum(
        1
        for p in papers
        if get_field(p, "closed_loop_eval").lower() in ("yes", "是")
    )

    report = f"""# {topic} 横向对比

## 对比矩阵

{table}

## 维度分析

{distribution}

## 统计概览
- 总论文数: {total}
- 代码开源: {with_code}/{total}
- 闭环评测: {closed_loop}/{total}
"""

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"对比矩阵已生成: {args.output} ({total} 篇论文, {len(fields)} 个维度)")


if __name__ == "__main__":
    main()
