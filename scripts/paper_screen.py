#!/usr/bin/env python3
"""paper_screen.py — paper-screen skill 的确定性质量闸门引擎。

实现方案_v2_skill_based.md §4.2 中 paper-screen 的 6 个步骤中的纯确定性部分：
  Step 1 Venue Hard Gate        (纯确定性)
  Step 2 Citation Gate          (纯确定性)
  Step 3 Topic Drift Reject     (LLM；由 skill 上游预处理，脚本不参与)
  Step 4 Author Prior 加权       (纯确定性，上限 0.15)
  Step 5 Role 标注 + 配额         (纯确定性，含 heuristic role fallback)
  Step 6 Reading List 硬约束验证  (纯确定性，≥80% tier_1+2)

本脚本**不调用任何 LLM**，不访问网络。所有输入在 candidates.yaml 中静态指定。
这样做的关键收益是：质量闸门的行为是可单元测试、可回归、可复现的。

使用方式：
    python paper_screen.py \\
        --candidates runs/{run_id}/candidates.yaml \\
        --venue-prior configs/venue-prior.yaml \\
        --author-prior configs/author-prior.yaml \\
        --output runs/{run_id}/screening.yaml \\
        --total-target 20 \\
        --tier-ratio-threshold 0.80 \\
        --run-id {run_id}

退出码：
    0 — 正常，tier_1+2 比例达标
    2 — tier_1+2 比例不达标，需要用户确认（screening.yaml 已写出，但
        constraint_violated_requires_user_confirmation=true）
    1 — 输入错误或其他异常
"""

import argparse
import datetime
import sys
from pathlib import Path

import yaml


# =============================================================================
# 常量与阈值（可通过 CLI 覆盖，不可通过 yaml 覆盖 —— 避免配置漂移）
# =============================================================================

# Citation gate 时段阈值（方案 §4.2 Step 2）
ONE_YEAR_DAYS = 365
SIX_MONTHS_DAYS = 180
CITATION_THRESHOLD_OVER_1Y = 50
CITATION_THRESHOLD_6_12M = 10

# tier_3 override 的 citation 阈值
TIER_3_CITATION_OVERRIDE = 200

# author prior 加权上限（方案：10-15%，取 15%）
AUTHOR_PRIOR_BONUS_MAX = 0.15

# author prior 仅在 relevance ≥ 此值时生效（防止"拯救低相关论文"）
AUTHOR_PRIOR_MIN_RELEVANCE = 0.6

# Role quota 默认值（方案 §4.2 Step 5）
DEFAULT_ROLE_QUOTAS = {
    "survey": (1, 2),
    "benchmark": (1, 3),
    "seminal": (2, 4),
    "representative": (5, 8),
    "recent_sota": (4, 6),
}

# Quality score 权重（和为 0.85；author_prior 另加 0 或 0.15 → total 上限 1.0）
W_VENUE = 0.40
W_RELEVANCE = 0.30
W_CITATION = 0.15
# 实际占位: author_prior_bonus 独立加到 base 上

# citation 归一化饱和点
CITATION_SATURATE = 200.0


# =============================================================================
# I/O helpers
# =============================================================================


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def save_yaml(data, path):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        yaml.dump(
            data,
            f,
            allow_unicode=True,
            sort_keys=False,
            default_flow_style=False,
            indent=2,
        )


# =============================================================================
# Step 1 helpers: venue tier 解析
# =============================================================================


def resolve_tier(venue_str, venue_prior):
    """Return (tier_key, weight) given a venue string.

    匹配规则：把 venue_str 小写后，检查是否包含任意 tier 的任意 venue 名（小写）。
    按 tier_1 → tier_2 → tier_3 → tier_4 顺序匹配第一个命中的。
    """
    if not venue_str:
        return ("unknown", 0.0)

    venue_lower = str(venue_str).lower()
    tiers = venue_prior.get("tiers", {})

    # 按固定顺序检查
    tier_order = ["tier_1", "tier_2", "tier_3", "tier_4"]
    for tier_key in tier_order:
        tier_data = tiers.get(tier_key, {})
        for v in tier_data.get("venues", []):
            v_lower = str(v).lower()
            # 使用 word-ish 匹配：venue 名前后必须是空白 / 标点 / 字符串边界
            if _venue_match(venue_lower, v_lower):
                return (tier_key, tier_data.get("weight", 0.0))

    return ("unknown", 0.0)


def _venue_match(haystack, needle):
    """在 haystack 中匹配 needle，允许前后是空白或字符串边界。

    例如 'NeurIPS 2024' 应匹配 'neurips' 但 'NeurIPSWorkshop' 不应匹配。
    """
    if needle not in haystack:
        return False
    # 简单 word-boundary 检查
    idx = haystack.find(needle)
    before_ok = idx == 0 or not haystack[idx - 1].isalnum()
    after_idx = idx + len(needle)
    after_ok = after_idx == len(haystack) or not haystack[after_idx].isalnum()
    return before_ok and after_ok


# =============================================================================
# Author prior 匹配
# =============================================================================


def is_top_team(candidate, author_prior):
    """Return list of matched team names, empty list if no match."""
    affiliations = candidate.get("affiliations") or []
    authors = candidate.get("authors") or []

    affiliation_text = " ".join(str(a).lower() for a in affiliations)
    author_text = " ".join(str(a).lower() for a in authors)

    matched = []
    all_teams = list(author_prior.get("industrial_labs") or []) + list(
        author_prior.get("academic_labs") or []
    )

    for team in all_teams:
        keywords = team.get("affiliation_keywords") or []
        pis = team.get("pis") or []

        keyword_hit = any(
            _venue_match(affiliation_text, str(kw).lower()) or str(kw).lower() in affiliation_text
            for kw in keywords
        )
        if keyword_hit:
            matched.append(team["name"])
            continue

        pi_hit = any(str(pi).lower() in author_text for pi in pis)
        if pi_hit:
            matched.append(team["name"])

    return matched


# =============================================================================
# 日期
# =============================================================================


def days_since(date_str, today=None):
    if not date_str:
        return None
    today = today or datetime.date.today()
    try:
        d = datetime.date.fromisoformat(str(date_str)[:10])
        return (today - d).days
    except (ValueError, TypeError):
        return None


# =============================================================================
# Version family 合并
# =============================================================================


def merge_version_families(candidates):
    """合并同族论文。

    分组 key 优先级：version_family_id > arxiv_id > id (自身)。
    同族中保留 citation_count 最高的条目，其余记录在 _family_members 中。

    Returns:
        (merged_candidates, family_map): family_map = {orig_id: family_key}
    """
    families = {}
    for c in candidates:
        fam_key = (
            c.get("version_family_id")
            or c.get("arxiv_id")
            or c["id"]
        )
        families.setdefault(fam_key, []).append(c)

    merged = []
    family_map = {}

    for fam_key, members in families.items():
        if len(members) == 1:
            m = dict(members[0])
            m["version_family_id"] = fam_key
            merged.append(m)
            family_map[m["id"]] = fam_key
        else:
            # 多成员：保留 citation 最高的
            best = max(members, key=lambda x: x.get("citation_count") or 0)
            merged_entry = dict(best)
            merged_entry["version_family_id"] = fam_key
            merged_entry["_family_members"] = [
                m["id"] for m in members if m["id"] != best["id"]
            ]
            merged.append(merged_entry)
            for m in members:
                family_map[m["id"]] = fam_key

    return merged, family_map


# =============================================================================
# Step 1: Venue Hard Gate
# =============================================================================


def apply_venue_hard_gate(candidate, venue_prior, author_prior, today=None):
    """判定一篇候选论文的 venue tier。

    Returns:
        (decision, reason) where decision ∈ {"accept", "override", "tier_cut"}
    """
    tier_key, weight = resolve_tier(candidate.get("venue"), venue_prior)
    candidate["_tier"] = tier_key
    candidate["_venue_weight"] = weight

    # tier_1 / tier_2 无条件放行
    if tier_key in ("tier_1", "tier_2"):
        label = venue_prior.get("tiers", {}).get(tier_key, {}).get("label", tier_key)
        return ("accept", f"{tier_key} ({label}) — 顶会顶刊白名单默认放行")

    # tier_3 需要 override 理由
    if tier_key == "tier_3":
        citation = candidate.get("citation_count") or 0
        if candidate.get("is_benchmark_anchor"):
            return ("override", "tier_3 放行：不可替代的 benchmark anchor")
        if candidate.get("is_seminal"):
            return ("override", "tier_3 放行：公认 seminal work")
        if citation >= TIER_3_CITATION_OVERRIDE:
            return (
                "override",
                f"tier_3 放行：citation_count={citation} ≥ {TIER_3_CITATION_OVERRIDE} (领域共识)",
            )
        return (
            "tier_cut",
            f"tier_3 无 override 理由 (citation={citation}, 非 benchmark/seminal)",
        )

    # tier_4 (arXiv / OpenReview) 需要更严格的 override
    if tier_key == "tier_4":
        if candidate.get("must_include"):
            return ("override", "tier_4 放行：用户显式标记 must_include")

        if candidate.get("cited_by_tier_1_or_2"):
            return ("override", "tier_4 放行：已被 tier_1/2 论文引用")

        top_teams = is_top_team(candidate, author_prior)
        days_ago = days_since(candidate.get("published_date"), today=today)

        if top_teams and days_ago is not None and days_ago < SIX_MONTHS_DAYS:
            return (
                "override",
                f"tier_4 放行：顶尖团队 {top_teams[0]} + 发表 < 6 个月 ({days_ago} 天前)",
            )

        # 归纳所有失败原因
        fail_reasons = []
        if not top_teams:
            fail_reasons.append("作者不在 author-prior 白名单")
        else:
            if days_ago is None:
                fail_reasons.append("顶尖团队但 published_date 缺失")
            elif days_ago >= SIX_MONTHS_DAYS:
                fail_reasons.append(f"顶尖团队但发表 ≥ 6 个月 ({days_ago} 天前)")
        if not candidate.get("cited_by_tier_1_or_2"):
            fail_reasons.append("未被 tier_1/2 论文引用")
        return (
            "tier_cut",
            f"tier_4 preprint 拒绝: {'; '.join(fail_reasons)}",
        )

    # unknown venue
    return (
        "tier_cut",
        f"unknown venue: '{candidate.get('venue', '')}' 无法匹配任何 tier",
    )


# =============================================================================
# Step 2: Citation Gate
# =============================================================================


def apply_citation_gate(candidate, today=None):
    """时段化 citation 阈值。

    仅对通过 venue gate 的候选施加；tier_3/4 override 也会经过这一步。

    Returns:
        (decision, reason) where decision ∈ {"accept", "citation_cut"}
    """
    citation = candidate.get("citation_count") or 0
    days_ago = days_since(candidate.get("published_date"), today=today)
    tier_key = candidate.get("_tier", "unknown")

    if days_ago is None:
        # 未知日期：保守放行，但标注
        return (
            "accept",
            f"citation gate skipped: published_date 缺失 (citation={citation})",
        )

    if days_ago > ONE_YEAR_DAYS:
        if citation >= CITATION_THRESHOLD_OVER_1Y:
            return (
                "accept",
                f"发表 > 1 年, citation={citation} ≥ {CITATION_THRESHOLD_OVER_1Y}",
            )
        return (
            "citation_cut",
            f"发表 > 1 年 ({days_ago} 天), citation={citation} < {CITATION_THRESHOLD_OVER_1Y}",
        )

    if days_ago > SIX_MONTHS_DAYS:
        if citation >= CITATION_THRESHOLD_6_12M:
            return (
                "accept",
                f"发表 6-12 个月, citation={citation} ≥ {CITATION_THRESHOLD_6_12M}",
            )
        return (
            "citation_cut",
            f"发表 6-12 个月 ({days_ago} 天), citation={citation} < {CITATION_THRESHOLD_6_12M}",
        )

    # 发表 < 6 个月：无硬 citation 阈值
    # 但要求 tier_1 OR 顶尖团队（已在 venue gate 确保过 tier_4 的后一条件，此处冗余保护）
    return ("accept", f"发表 < 6 个月 ({days_ago} 天), 无 citation 阈值")


# =============================================================================
# Step 4: Quality score (with author prior capped)
# =============================================================================


def compute_quality_score(candidate, author_prior):
    """计算 quality_score breakdown。

    权重：
        venue      * 0.40  (max 0.40)
        relevance  * 0.30  (max 0.30)
        citation   * 0.15  (max 0.15, 在 CITATION_SATURATE 饱和)
        author_prior_bonus: 0 或 0.15（仅当 is_top_team AND relevance >= AUTHOR_PRIOR_MIN_RELEVANCE）

    最大 total = 1.00

    **关键约束**：author_prior 仅在 relevance >= 0.6 时生效，防止"拯救低相关论文"。
    """
    venue_weight = candidate.get("_venue_weight", 0.0)
    citation = candidate.get("citation_count") or 0
    relevance = candidate.get("relevance_score")
    if relevance is None:
        relevance = 0.5

    citation_norm = min(1.0, citation / CITATION_SATURATE)

    top_teams = is_top_team(candidate, author_prior)
    if top_teams and relevance >= AUTHOR_PRIOR_MIN_RELEVANCE:
        author_prior_bonus = AUTHOR_PRIOR_BONUS_MAX
    else:
        author_prior_bonus = 0.0

    venue_score = round(venue_weight * W_VENUE, 4)
    relevance_score = round(relevance * W_RELEVANCE, 4)
    citation_score = round(citation_norm * W_CITATION, 4)

    total = round(venue_score + relevance_score + citation_score + author_prior_bonus, 4)

    return {
        "venue": venue_score,
        "relevance": relevance_score,
        "citation": citation_score,
        "author_prior": round(author_prior_bonus, 4),
        "total": total,
        "matched_teams": top_teams,
    }


# =============================================================================
# Step 5: Role 标注与配额
# =============================================================================


def heuristic_role(candidate):
    """role 缺失时的 fallback heuristic。上游 LLM 可覆盖。"""
    title = str(candidate.get("title") or "").lower()
    citation = candidate.get("citation_count") or 0
    year = candidate.get("year") or 0

    if "survey" in title or "review" in title or "综述" in title:
        return "survey"
    if "benchmark" in title or "dataset" in title or "challenge" in title:
        return "benchmark"
    if citation >= 500:
        return "seminal"
    if year >= 2024:
        return "recent_sota"
    return "representative"


def assign_role_and_apply_quota(accepted, total_target, role_quotas=None):
    """把通过前几步的论文按 role 打分排序并应用配额。

    Returns:
        selected: 最终选中的论文列表，按 quality_score 降序
    """
    if role_quotas is None:
        role_quotas = DEFAULT_ROLE_QUOTAS

    # 给每个 candidate 打 role
    by_role = {}
    for c in accepted:
        role = c.get("role_hint") or c.get("role") or heuristic_role(c)
        c["_role"] = role
        by_role.setdefault(role, []).append(c)

    # 每个 bucket 按 quality total 降序
    for role in by_role:
        by_role[role].sort(key=lambda x: x["_quality"]["total"], reverse=True)

    # 按 role quota 选取（每个 role 最多 max 篇）
    selected = []
    for role, (_, max_q) in role_quotas.items():
        bucket = by_role.get(role, [])
        selected.extend(bucket[:max_q])

    # 其他 role（不在默认 quota 中的）也取前几
    other_roles = [r for r in by_role if r not in role_quotas]
    for role in other_roles:
        selected.extend(by_role[role][:5])

    # 按 quality total 降序，截断到 total_target
    selected.sort(key=lambda x: x["_quality"]["total"], reverse=True)
    if total_target and len(selected) > total_target:
        selected = selected[:total_target]

    return selected


# =============================================================================
# Step 6: Reading list 硬约束验证
# =============================================================================


def compute_tier_ratio(papers):
    """tier_1 + tier_2 在 papers 中的占比。"""
    if not papers:
        return 0.0
    hits = sum(1 for p in papers if p.get("_tier") in ("tier_1", "tier_2"))
    return hits / len(papers)


# =============================================================================
# Read priority 映射
# =============================================================================


def read_priority_from_quality(q):
    if q >= 0.85:
        return "P0"
    if q >= 0.70:
        return "P1"
    return "P2"


# =============================================================================
# 主流程
# =============================================================================


def run_screening(
    candidates,
    venue_prior,
    author_prior,
    total_target=20,
    tier_ratio_threshold=0.80,
    role_quotas=None,
    user_overrides=None,
    today=None,
):
    """端到端执行 paper-screen 6 步。

    Args:
        candidates: list of candidate dicts (with id/venue/citation/...)
        venue_prior: dict from venue-prior.yaml
        author_prior: dict from author-prior.yaml
        total_target: 最终 reading list 最大论文数
        tier_ratio_threshold: tier_1+2 占比硬约束
        role_quotas: role -> (min, max) dict; None 则用默认
        user_overrides: list of explicit user override actions to record
        today: datetime.date, 用于测试注入当前日期

    Returns:
        dict conforming to screening.yaml schema（含 meta + 5 段）
    """
    user_overrides = list(user_overrides or [])

    # Version family merge 先于任何 tier 判定
    merged, family_map = merge_version_families(candidates)

    accepted_candidates = []  # 通过 venue + citation gate 的候选
    tier_cut_list = []
    citation_cut_list = []

    # Step 1 + Step 2
    for c in merged:
        gate_decision, gate_reason = apply_venue_hard_gate(
            c, venue_prior, author_prior, today=today
        )
        c["_screening_reason"] = gate_reason

        if gate_decision == "tier_cut":
            tier_cut_list.append(
                {
                    "paper_id": c["id"],
                    "title": c.get("title", ""),
                    "venue": c.get("venue", ""),
                    "tier": c.get("_tier", "unknown"),
                    "citation_count": c.get("citation_count") or 0,
                    "year": c.get("year"),
                    "reason": gate_reason,
                }
            )
            continue

        if gate_decision == "override":
            c["_override_reason"] = gate_reason

        # Step 2: Citation gate
        cit_decision, cit_reason = apply_citation_gate(c, today=today)
        if cit_decision == "citation_cut":
            citation_cut_list.append(
                {
                    "paper_id": c["id"],
                    "title": c.get("title", ""),
                    "venue": c.get("venue", ""),
                    "tier": c.get("_tier", "unknown"),
                    "citation_count": c.get("citation_count") or 0,
                    "year": c.get("year"),
                    "reason": cit_reason,
                }
            )
            continue

        # 通过 Step 1 + Step 2
        c["_citation_gate_reason"] = cit_reason
        c["_quality"] = compute_quality_score(c, author_prior)
        accepted_candidates.append(c)

    # Step 5: Role + quota
    selected = assign_role_and_apply_quota(
        accepted_candidates, total_target, role_quotas
    )

    # Step 6: Tier ratio 验证
    tier_12_ratio = compute_tier_ratio(selected)
    threshold_met = tier_12_ratio >= tier_ratio_threshold or bool(user_overrides)

    # 把 selected 拆成 accepted_out 和 override_out
    accepted_out = []
    override_out = []

    for c in selected:
        entry_base = {
            "paper_id": c["id"],
            "title": c.get("title", ""),
            "venue": c.get("venue", ""),
            "tier": c.get("_tier", "unknown"),
            "citation_count": c.get("citation_count") or 0,
            "year": c.get("year"),
            "role": c.get("_role", "unknown"),
            "read_priority": read_priority_from_quality(c["_quality"]["total"]),
            "quality_score": c["_quality"]["total"],
            "quality_breakdown": {
                "venue": c["_quality"]["venue"],
                "relevance": c["_quality"]["relevance"],
                "citation": c["_quality"]["citation"],
                "author_prior": c["_quality"]["author_prior"],
            },
            "matched_teams": c["_quality"].get("matched_teams") or [],
            "screening_reason": c.get("_screening_reason", ""),
            "citation_gate_reason": c.get("_citation_gate_reason", ""),
            "version_family_id": c.get("version_family_id"),
        }
        if c.get("_family_members"):
            entry_base["merged_versions"] = c["_family_members"]

        if c.get("_override_reason"):
            override_entry = dict(entry_base)
            override_entry["override_reason"] = c["_override_reason"]
            override_entry["approved_by"] = "auto"
            override_out.append(override_entry)
        else:
            accepted_out.append(entry_base)

    result = {
        "meta": {
            "run_id": "",  # caller 填充
            "skill_version": "paper-screen@v2.0",
            "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
            "total_candidates_input": len(candidates),
            "total_candidates_after_merge": len(merged),
            "total_accepted": len(accepted_out),
            "total_override": len(override_out),
            "total_tier_cut": len(tier_cut_list),
            "total_citation_cut": len(citation_cut_list),
            "tier_1_2_ratio": round(tier_12_ratio, 4),
            "tier_ratio_threshold": tier_ratio_threshold,
            "tier_ratio_passed": threshold_met,
            "constraint_violated_requires_user_confirmation": (
                not threshold_met and not user_overrides
            ),
        },
        "accepted": accepted_out,
        "tier_cut": tier_cut_list,
        "citation_cut": citation_cut_list,
        "override": override_out,
        "user_overrides": user_overrides,
    }

    return result


# =============================================================================
# CLI
# =============================================================================


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="paper-screen deterministic quality gate engine"
    )
    parser.add_argument("--candidates", required=True, help="Path to candidates.yaml")
    parser.add_argument("--venue-prior", required=True, help="Path to venue-prior.yaml")
    parser.add_argument("--author-prior", required=True, help="Path to author-prior.yaml")
    parser.add_argument("--output", required=True, help="Output screening.yaml path")
    parser.add_argument("--total-target", type=int, default=20)
    parser.add_argument("--tier-ratio-threshold", type=float, default=0.80)
    parser.add_argument("--run-id", default="")
    args = parser.parse_args(argv)

    candidates_raw = load_yaml(args.candidates)
    if isinstance(candidates_raw, dict):
        candidates = candidates_raw.get("candidates") or candidates_raw.get("items") or []
    else:
        candidates = candidates_raw or []

    if not candidates:
        print("ERROR: no candidates loaded from", args.candidates, file=sys.stderr)
        return 1

    venue_prior = load_yaml(args.venue_prior)
    author_prior = load_yaml(args.author_prior)

    result = run_screening(
        candidates,
        venue_prior,
        author_prior,
        total_target=args.total_target,
        tier_ratio_threshold=args.tier_ratio_threshold,
    )
    result["meta"]["run_id"] = args.run_id

    save_yaml(result, Path(args.output))

    meta = result["meta"]
    print("=" * 60)
    print(f"paper-screen summary (skill_version={meta['skill_version']})")
    print("=" * 60)
    print(f"Input candidates:           {meta['total_candidates_input']}")
    print(f"After version-family merge: {meta['total_candidates_after_merge']}")
    print(f"Accepted (tier_1/2):        {meta['total_accepted']}")
    print(f"Override (tier_3/4 破例):   {meta['total_override']}")
    print(f"Tier cut (venue gate):      {meta['total_tier_cut']}")
    print(f"Citation cut:               {meta['total_citation_cut']}")
    print(f"tier_1+2 ratio:             {meta['tier_1_2_ratio']} (threshold: {meta['tier_ratio_threshold']})")
    print(f"tier ratio passed:          {meta['tier_ratio_passed']}")
    print(f"output:                     {args.output}")

    if meta["constraint_violated_requires_user_confirmation"]:
        print()
        print("WARNING: tier_1+2 ratio below threshold.")
        print("Require user confirmation via skill step before proceeding.")
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
