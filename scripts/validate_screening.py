#!/usr/bin/env python3
"""validate_screening.py — screening.yaml 的 schema + invariant 验证器。

独立于 paper_screen.py：可以对任何 screening.yaml 文件（人工编辑过的也行）
做结构和硬约束校验。方案 v2 §4.2 Step 6 + §6.5 要求的所有不变量都在这里检查。

使用方式：
    python validate_screening.py runs/{run_id}/screening.yaml
    python validate_screening.py runs/{run_id}/screening.yaml --strict

退出码：
    0 — 通过 (可能有 warnings)
    1 — 有 errors
"""

import argparse
import sys
from pathlib import Path

import yaml


REQUIRED_SECTIONS = [
    "meta",
    "accepted",
    "tier_cut",
    "citation_cut",
    "override",
    "user_overrides",
]

REQUIRED_META_FIELDS = [
    "skill_version",
    "tier_1_2_ratio",
    "tier_ratio_threshold",
    "tier_ratio_passed",
    "total_accepted",
    "total_override",
    "total_tier_cut",
    "total_citation_cut",
]

REQUIRED_ACCEPTED_FIELDS = [
    "paper_id",
    "title",
    "venue",
    "tier",
    "role",
    "read_priority",
    "quality_score",
    "quality_breakdown",
    "screening_reason",
]

REQUIRED_TIER_CUT_FIELDS = ["paper_id", "title", "venue", "tier", "reason"]
REQUIRED_CITATION_CUT_FIELDS = ["paper_id", "title", "venue", "tier", "reason"]
REQUIRED_OVERRIDE_FIELDS = [
    "paper_id",
    "title",
    "venue",
    "tier",
    "override_reason",
    "approved_by",
]


def validate(data, strict=False):
    """Return (errors, warnings)."""
    errors = []
    warnings = []

    if not isinstance(data, dict):
        return ["screening.yaml top-level must be a dict"], []

    # 1. Required top-level sections
    for section in REQUIRED_SECTIONS:
        if section not in data:
            errors.append(f"missing required section: {section}")
    if errors:
        return errors, warnings

    # 2. Meta 字段
    meta = data.get("meta") or {}
    if not isinstance(meta, dict):
        errors.append("meta must be a dict")
        return errors, warnings

    for f in REQUIRED_META_FIELDS:
        if f not in meta:
            errors.append(f"meta.{f} is required")

    # 3. Tier ratio 硬约束
    ratio = meta.get("tier_1_2_ratio")
    threshold = meta.get("tier_ratio_threshold", 0.80)
    user_overrides = data.get("user_overrides") or []

    if isinstance(ratio, (int, float)):
        if ratio < threshold and not user_overrides:
            errors.append(
                f"HARD CONSTRAINT VIOLATED: tier_1_2_ratio ({ratio}) < threshold "
                f"({threshold}) and no user_overrides recorded. "
                f"Either fix screening or record an explicit user_override."
            )
        if ratio >= threshold and not meta.get("tier_ratio_passed"):
            warnings.append(
                f"tier_1_2_ratio ({ratio}) >= threshold but tier_ratio_passed=false (inconsistent)"
            )

    # 4. accepted 字段校验
    accepted = data.get("accepted") or []
    if not isinstance(accepted, list):
        errors.append("accepted must be a list")
    else:
        for i, entry in enumerate(accepted):
            if not isinstance(entry, dict):
                errors.append(f"accepted[{i}] must be a dict")
                continue
            for f in REQUIRED_ACCEPTED_FIELDS:
                if f not in entry:
                    errors.append(f"accepted[{i}] missing field: {f}")
            tier = entry.get("tier")
            if tier not in ("tier_1", "tier_2"):
                if strict:
                    errors.append(
                        f"accepted[{i}] has tier={tier}; only tier_1/2 should "
                        f"be in 'accepted'. tier_3/4 belongs in 'override'."
                    )
                else:
                    warnings.append(
                        f"accepted[{i}] has tier={tier} — non-tier_1/2 论文不该出现在 accepted 段"
                    )

    # 5. override 字段校验（必须有 override_reason）
    override = data.get("override") or []
    if not isinstance(override, list):
        errors.append("override must be a list")
    else:
        for i, entry in enumerate(override):
            if not isinstance(entry, dict):
                errors.append(f"override[{i}] must be a dict")
                continue
            for f in REQUIRED_OVERRIDE_FIELDS:
                if f not in entry:
                    errors.append(f"override[{i}] missing field: {f}")
            tier = entry.get("tier")
            if tier in ("tier_1", "tier_2"):
                warnings.append(
                    f"override[{i}] has tier={tier}; tier_1/2 不需要 override"
                )
            reason = entry.get("override_reason", "")
            if not reason or not str(reason).strip():
                errors.append(f"override[{i}] override_reason 为空")

    # 6. tier_cut 字段校验
    tier_cut = data.get("tier_cut") or []
    if not isinstance(tier_cut, list):
        errors.append("tier_cut must be a list")
    else:
        for i, entry in enumerate(tier_cut):
            if not isinstance(entry, dict):
                errors.append(f"tier_cut[{i}] must be a dict")
                continue
            for f in REQUIRED_TIER_CUT_FIELDS:
                if f not in entry:
                    errors.append(f"tier_cut[{i}] missing field: {f}")
            reason = entry.get("reason", "")
            if not reason or not str(reason).strip():
                errors.append(f"tier_cut[{i}] reason 为空")

    # 7. citation_cut 字段校验
    citation_cut = data.get("citation_cut") or []
    if not isinstance(citation_cut, list):
        errors.append("citation_cut must be a list")
    else:
        for i, entry in enumerate(citation_cut):
            if not isinstance(entry, dict):
                errors.append(f"citation_cut[{i}] must be a dict")
                continue
            for f in REQUIRED_CITATION_CUT_FIELDS:
                if f not in entry:
                    errors.append(f"citation_cut[{i}] missing field: {f}")

    # 8. 数量一致性
    claimed_accepted = meta.get("total_accepted")
    if isinstance(claimed_accepted, int) and claimed_accepted != len(accepted):
        errors.append(
            f"meta.total_accepted={claimed_accepted} but len(accepted)={len(accepted)}"
        )
    claimed_override = meta.get("total_override")
    if isinstance(claimed_override, int) and claimed_override != len(override):
        errors.append(
            f"meta.total_override={claimed_override} but len(override)={len(override)}"
        )
    claimed_tier_cut = meta.get("total_tier_cut")
    if isinstance(claimed_tier_cut, int) and claimed_tier_cut != len(tier_cut):
        errors.append(
            f"meta.total_tier_cut={claimed_tier_cut} but len(tier_cut)={len(tier_cut)}"
        )
    claimed_citation_cut = meta.get("total_citation_cut")
    if isinstance(claimed_citation_cut, int) and claimed_citation_cut != len(citation_cut):
        errors.append(
            f"meta.total_citation_cut={claimed_citation_cut} but len(citation_cut)={len(citation_cut)}"
        )

    # 9. paper_id 唯一性
    all_ids = []
    for section_name in ("accepted", "override", "tier_cut", "citation_cut"):
        section = data.get(section_name) or []
        for entry in section:
            if isinstance(entry, dict) and entry.get("paper_id"):
                all_ids.append(entry["paper_id"])
    seen = set()
    dups = set()
    for pid in all_ids:
        if pid in seen:
            dups.add(pid)
        seen.add(pid)
    if dups:
        errors.append(f"duplicate paper_id across sections: {sorted(dups)}")

    return errors, warnings


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate screening.yaml structure and invariants")
    parser.add_argument("path", help="Path to screening.yaml")
    parser.add_argument("--strict", action="store_true", help="Upgrade warnings to errors")
    args = parser.parse_args(argv)

    p = Path(args.path)
    if not p.exists():
        print(f"ERROR: file not found: {p}", file=sys.stderr)
        return 1

    with open(p, encoding="utf-8") as f:
        data = yaml.safe_load(f)

    errors, warnings = validate(data, strict=args.strict)

    if warnings and not args.strict:
        print(f"=== {len(warnings)} warning(s) ===")
        for w in warnings:
            print(f"  WARN: {w}")
        print()

    if errors:
        print(f"=== {len(errors)} error(s) ===")
        for e in errors:
            print(f"  ERROR: {e}")
        print()
        print("FAIL")
        return 1

    print(f"PASS ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
