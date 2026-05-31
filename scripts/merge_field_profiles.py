#!/usr/bin/env python3
"""多 profile 字段合并器

将 _common.yaml 与一个或多个特化 profile 合并为一份完整的 fields.yaml。
支持 extends 声明和额外字段注入。

用法:
    python merge_field_profiles.py \
        --common configs/field-profiles/_common.yaml \
        --profiles configs/field-profiles/ad-reinforcement-learning.yaml \
        --output runs/{run_id}/fields.yaml

    # 合并多个 profile:
    python merge_field_profiles.py \
        --common configs/field-profiles/_common.yaml \
        --profiles configs/field-profiles/ad-reinforcement-learning.yaml \
                   configs/field-profiles/world-model.yaml \
        --output runs/{run_id}/fields.yaml
"""

import argparse
from pathlib import Path

import yaml


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def merge_categories(base_categories, extra_categories):
    """合并字段分类，同名 category 合并字段，新 category 追加"""
    merged = {cat["category"]: cat for cat in base_categories}
    for cat in extra_categories:
        name = cat["category"]
        if name in merged:
            existing_names = {f["name"] for f in merged[name]["fields"]}
            for field in cat["fields"]:
                if field["name"] not in existing_names:
                    merged[name]["fields"].append(field)
        else:
            merged[name] = cat
    return list(merged.values())


def main():
    parser = argparse.ArgumentParser(description="合并字段 profiles")
    parser.add_argument("--common", required=True, help="_common.yaml 路径")
    parser.add_argument(
        "--profiles", nargs="+", required=True, help="特化 profile 路径列表"
    )
    parser.add_argument("--output", required=True, help="输出 fields.yaml 路径")
    args = parser.parse_args()

    common = load_yaml(args.common)
    merged_categories = list(common.get("field_categories", []))

    for profile_path in args.profiles:
        profile = load_yaml(profile_path)
        extra_categories = profile.get("field_categories", [])
        merged_categories = merge_categories(merged_categories, extra_categories)

    output = {
        "field_categories": merged_categories,
        "uncertain": [],
    }

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        yaml.dump(
            output,
            f,
            allow_unicode=True,
            default_flow_style=False,
            sort_keys=False,
        )

    total = sum(len(cat["fields"]) for cat in merged_categories)
    required = sum(
        1
        for cat in merged_categories
        for f in cat["fields"]
        if f.get("required", False)
    )
    print(f"已合并 {len(merged_categories)} 个分类，共 {total} 个字段（必填 {required}）")
    print(f"输出: {args.output}")


if __name__ == "__main__":
    main()
