#!/usr/bin/env python3
"""JSON set -> landscape report 转换器

读取一组论文 JSON，生成方向全景报告的统计骨架。

用法:
    python scripts/json_to_landscape.py \
        --json-dir runs/{run_id}/results/ \
        --taxonomy configs/taxonomy.yaml \
        --venue-prior configs/venue-prior.yaml \
        --template templates/landscape-report.md \
        --output runs/{run_id}/reports/landscape-report.md
"""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

import yaml


def load_all_json(json_dir):
    """读取目录下所有 JSON 文件"""
    papers = []
    for jp in sorted(Path(json_dir).glob("*.json")):
        with open(jp, encoding="utf-8") as f:
            data = json.load(f)
        data["_source_file"] = jp.name
        papers.append(data)
    return papers


def load_yaml(path):
    if not Path(path).exists():
        return {}
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def get_field(paper, field_name, default=""):
    val = paper.get(field_name, default)
    if val is None:
        return default
    return val


def analyze_method_families(papers):
    """按 learning_paradigm / policy_type 聚类"""
    families = defaultdict(list)
    for p in papers:
        paradigm = get_field(p, "learning_paradigm", "unknown")
        families[paradigm].append(p)
    return families


def analyze_timeline(papers):
    """按 year 排序生成时间线"""
    by_year = defaultdict(list)
    for p in papers:
        year = get_field(p, "year", "unknown")
        by_year[str(year)].append(p)
    return dict(sorted(by_year.items()))


def analyze_venues(papers, venue_prior):
    """统计 venue 分布"""
    venue_counter = Counter()
    tier_counter = Counter()
    for p in papers:
        venue = get_field(p, "venue", "unknown")
        tier = get_field(p, "venue_tier", "unknown")
        venue_counter[venue] += 1
        tier_counter[tier] += 1
    return venue_counter, tier_counter


def analyze_code_availability(papers):
    """统计代码开源率"""
    total = len(papers)
    with_code = sum(
        1
        for p in papers
        if str(get_field(p, "code_available", "")).lower()
        in ("yes", "是", "partial")
    )
    return with_code, total


def generate_report(papers, taxonomy, venue_prior, topic=""):
    """生成 landscape report 骨架"""
    families = analyze_method_families(papers)
    timeline = analyze_timeline(papers)
    venue_dist, tier_dist = analyze_venues(papers, venue_prior)
    code_yes, code_total = analyze_code_availability(papers)

    # 闭环评测统计
    closed_loop = sum(
        1
        for p in papers
        if str(get_field(p, "closed_loop_eval", "")).lower() in ("yes", "是")
    )

    sections = []

    # 标题
    sections.append(f"# {topic or '论文'} 方向全景报告\n")

    # 1. 研究背景
    sections.append("## 1. 研究背景与问题定义\n")
    sections.append("(基于以下统计数据，请补充分析文本)\n")
    sections.append(f"- 本次调研覆盖论文: {len(papers)} 篇")
    years = [str(get_field(p, "year", "")) for p in papers if get_field(p, "year")]
    if years:
        sections.append(f"- 时间跨度: {min(years)} - {max(years)}")
    sections.append("")

    # 2. 方法分类
    sections.append("## 2. 方法分类与演进\n")
    for paradigm, family_papers in sorted(
        families.items(), key=lambda x: -len(x[1])
    ):
        sections.append(f"### {paradigm} ({len(family_papers)} 篇)")
        for p in family_papers:
            title = get_field(p, "title", "Unknown")
            venue = get_field(p, "venue", "")
            year = get_field(p, "year", "")
            contribution = get_field(p, "key_contribution", "")
            sections.append(f"- **{title}** ({venue} {year})")
            if contribution:
                sections.append(f"  - {contribution}")
        sections.append("")

    # 3. 时间线
    sections.append("## 3. 时间线与趋势\n")
    for year, year_papers in timeline.items():
        sections.append(f"### {year} ({len(year_papers)} 篇)")
        for p in year_papers:
            title = get_field(p, "title", "Unknown")
            venue = get_field(p, "venue", "")
            sections.append(f"- {title} ({venue})")
        sections.append("")

    # 4. 评测现状
    sections.append("## 4. 评测现状\n")
    datasets = Counter()
    for p in papers:
        ds = get_field(p, "dataset", "")
        if ds:
            datasets[ds] += 1
    if datasets:
        sections.append("### 主流 Benchmark/Dataset")
        for ds, count in datasets.most_common(10):
            sections.append(f"- {ds}: {count} 篇使用")
    sections.append(f"\n- 闭环评测: {closed_loop}/{len(papers)} 篇")
    sections.append("")

    # 5. 关键发现
    sections.append("## 5. 关键发现\n")
    sections.append("### 方法类型分布")
    for paradigm, count in Counter(
        get_field(p, "learning_paradigm", "unknown") for p in papers
    ).most_common():
        sections.append(f"- {paradigm}: {count} 篇")
    sections.append("\n### Venue 分布")
    for venue, count in venue_dist.most_common(10):
        sections.append(f"- {venue}: {count} 篇")
    sections.append(f"\n### 代码开源率: {code_yes}/{code_total}")
    sections.append("\n### Tier 分布")
    for tier, count in tier_dist.most_common():
        sections.append(f"- {tier}: {count} 篇")
    sections.append("")

    # 6. 研究空白
    sections.append("## 6. 研究空白与机会\n")
    sections.append("(基于以上数据分析，请补充研究空白)\n")

    # 7. 推荐精读
    sections.append("## 7. 推荐精读列表\n")
    # 按 tier 排序推荐
    tier_order = {"tier_1": 0, "tier_2": 1, "tier_3": 2, "tier_4": 3}
    sorted_papers = sorted(
        papers,
        key=lambda p: (
            tier_order.get(get_field(p, "venue_tier", "tier_4"), 4),
            -int(get_field(p, "year", 0) or 0),
        ),
    )
    for i, p in enumerate(sorted_papers[:10], 1):
        title = get_field(p, "title", "Unknown")
        venue = get_field(p, "venue", "")
        year = get_field(p, "year", "")
        tier = get_field(p, "venue_tier", "")
        contribution = get_field(p, "key_contribution", "")
        code = get_field(p, "code_available", "")
        sections.append(f"{i}. **{title}** ({venue} {year}, {tier})")
        if contribution:
            sections.append(f"   - {contribution}")
        if code and code.lower() in ("yes", "是"):
            sections.append(f"   - 代码: {get_field(p, 'code_repo', '有')}")
    sections.append("")

    return "\n".join(sections)


def main():
    parser = argparse.ArgumentParser(description="JSON -> landscape report")
    parser.add_argument("--json-dir", required=True, help="JSON 目录")
    parser.add_argument(
        "--taxonomy", default="configs/taxonomy.yaml", help="taxonomy.yaml 路径"
    )
    parser.add_argument(
        "--venue-prior",
        default="configs/venue-prior.yaml",
        help="venue-prior.yaml 路径",
    )
    parser.add_argument(
        "--template",
        default="templates/landscape-report.md",
        help="模板文件路径",
    )
    parser.add_argument("--output", required=True, help="输出文件路径")
    parser.add_argument("--topic", default="", help="研究主题")
    args = parser.parse_args()

    papers = load_all_json(args.json_dir)
    if not papers:
        print("[警告] 未找到 JSON 文件")
        return

    taxonomy = load_yaml(args.taxonomy)
    venue_prior = load_yaml(args.venue_prior)

    report = generate_report(papers, taxonomy, venue_prior, topic=args.topic)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"全景报告已生成: {args.output} ({len(papers)} 篇论文)")


if __name__ == "__main__":
    main()
