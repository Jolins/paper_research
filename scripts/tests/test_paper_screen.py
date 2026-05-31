#!/usr/bin/env python3
"""test_paper_screen.py — paper_screen.py 质量闸门的单元测试。

这些测试的职责是**证明 paper-screen 在方案 v2 §4.2 中定义的每一条硬规则
都按预期工作**。通过这些测试 = 系统的质量保障是可靠的、可复现的。

覆盖：
    A. Venue Hard Gate 全分支（tier_1 / tier_2 / tier_3 / tier_4 / unknown）
    B. tier_3 override (benchmark anchor / seminal / 高 citation)
    C. tier_4 override (must_include / cited_by_tier_12 / top team + recent)
    D. tier_4 拒绝路径（author 不在白名单、发表过久、未被引）
    E. Version family 合并
    F. Citation gate 三个时段
    G. Author prior 上限 (0.15) + 低 relevance 不加权
    H. Role quota 强制执行
    I. Reading list 80% 硬约束（可达 / 不可达 / 用户 override）
    J. End-to-end 真实混合候选集

运行：
    python scripts/tests/test_paper_screen.py
    或
    python -m unittest scripts/tests/test_paper_screen.py
"""

import datetime
import sys
import unittest
from pathlib import Path

# 让 tests 目录能 import paper_screen
sys.path.insert(0, str(Path(__file__).parent.parent))

from paper_screen import (
    apply_citation_gate,
    apply_venue_hard_gate,
    compute_quality_score,
    compute_tier_ratio,
    heuristic_role,
    is_top_team,
    merge_version_families,
    resolve_tier,
    run_screening,
    AUTHOR_PRIOR_BONUS_MAX,
    AUTHOR_PRIOR_MIN_RELEVANCE,
)


# =============================================================================
# Test fixtures
# =============================================================================

VENUE_PRIOR = {
    "tiers": {
        "tier_1": {
            "label": "顶级会议",
            "weight": 1.0,
            "venues": [
                "NeurIPS", "ICML", "ICLR",
                "CVPR", "ICCV", "ECCV",
                "CoRL", "RSS", "ICRA",
            ],
        },
        "tier_2": {
            "label": "顶级期刊",
            "weight": 0.95,
            "venues": [
                "JMLR", "Nature Machine Intelligence", "T-RO", "IJRR", "RA-L",
            ],
        },
        "tier_3": {
            "label": "重要会议",
            "weight": 0.85,
            "venues": ["ACL", "EMNLP", "T-IV", "T-ITS", "AAAI", "IJCAI"],
        },
        "tier_4": {
            "label": "preprint",
            "weight": 0.6,
            "venues": ["arXiv", "OpenReview"],
        },
    }
}

AUTHOR_PRIOR = {
    "industrial_labs": [
        {
            "name": "Waymo Research",
            "affiliation_keywords": ["waymo"],
            "domains": ["autonomous_driving"],
        },
        {
            "name": "DeepMind",
            "affiliation_keywords": ["deepmind", "google deepmind"],
            "domains": ["llm", "robotics"],
        },
    ],
    "academic_labs": [
        {
            "name": "Stanford SAIL",
            "affiliation_keywords": ["stanford"],
            "pis": ["Sergey Levine", "Chelsea Finn"],
            "domains": ["robotics"],
        },
    ],
}


# 固定"今天" = 2026-04-14，确保测试可复现（方案 §1.4 要求相对时间转绝对）
TODAY = datetime.date(2026, 4, 14)


def days_before(days):
    return (TODAY - datetime.timedelta(days=days)).isoformat()


# =============================================================================
# A. Venue Hard Gate 全分支
# =============================================================================


class TestVenueHardGate(unittest.TestCase):
    """Step 1 的每个 tier 分支都要有测试。"""

    def test_tier_1_neurips_accepts(self):
        c = {
            "id": "p1",
            "venue": "NeurIPS 2024",
            "citation_count": 80,
            "published_date": days_before(300),
        }
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "accept")
        self.assertIn("tier_1", r)
        self.assertEqual(c["_tier"], "tier_1")

    def test_tier_1_cvpr_accepts(self):
        c = {"id": "p", "venue": "CVPR 2024", "citation_count": 80, "published_date": days_before(300)}
        d, _ = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "accept")

    def test_tier_1_corl_accepts(self):
        c = {"id": "p", "venue": "CoRL 2023", "citation_count": 60, "published_date": days_before(500)}
        d, _ = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "accept")

    def test_tier_2_jmlr_accepts(self):
        c = {"id": "p", "venue": "JMLR 2024", "citation_count": 60, "published_date": days_before(400)}
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "accept")
        self.assertEqual(c["_tier"], "tier_2")

    def test_tier_2_tro_accepts(self):
        c = {"id": "p", "venue": "T-RO 2023", "citation_count": 60, "published_date": days_before(500)}
        d, _ = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "accept")

    def test_tier_3_aaai_no_override_cut(self):
        c = {"id": "p", "venue": "AAAI 2024", "citation_count": 50, "published_date": days_before(300)}
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "tier_cut")
        self.assertIn("tier_3", r)

    def test_tier_3_with_200_citations_override(self):
        c = {"id": "p", "venue": "AAAI 2024", "citation_count": 250, "published_date": days_before(400)}
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "override")
        self.assertIn("citation_count", r)

    def test_tier_3_benchmark_anchor_override(self):
        c = {
            "id": "p",
            "venue": "T-IV 2020",
            "citation_count": 50,
            "published_date": days_before(1500),
            "is_benchmark_anchor": True,
        }
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "override")
        self.assertIn("benchmark", r)

    def test_tier_3_seminal_override(self):
        c = {
            "id": "p",
            "venue": "AAAI 2018",
            "citation_count": 100,
            "published_date": days_before(2500),
            "is_seminal": True,
        }
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "override")
        self.assertIn("seminal", r)

    def test_tier_4_arxiv_random_author_cut(self):
        """tier_4 + 非白名单团队 → 直接 tier_cut（核心案例）"""
        c = {
            "id": "p",
            "venue": "arXiv",
            "affiliations": ["Unknown University"],
            "authors": ["Random Author"],
            "citation_count": 10,
            "published_date": days_before(60),
        }
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "tier_cut")
        self.assertIn("白名单", r)

    def test_tier_4_waymo_recent_override(self):
        """tier_4 + 顶尖团队 + 发表 < 6 个月 → override（核心案例）"""
        c = {
            "id": "p",
            "venue": "arXiv",
            "affiliations": ["Waymo Research"],
            "citation_count": 5,
            "published_date": days_before(60),
        }
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "override")
        self.assertIn("Waymo", r)

    def test_tier_4_waymo_old_cut(self):
        """tier_4 + 顶尖团队 + 发表 ≥ 6 个月 → 被 cut（过时）"""
        c = {
            "id": "p",
            "venue": "arXiv",
            "affiliations": ["Waymo Research"],
            "citation_count": 5,
            "published_date": days_before(400),  # > 6 个月
        }
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "tier_cut")

    def test_tier_4_cited_by_tier_12_override(self):
        """tier_4 + cited_by_tier_1_or_2=True → override（即便作者不在白名单）"""
        c = {
            "id": "p",
            "venue": "arXiv",
            "affiliations": ["Unknown Lab"],
            "citation_count": 5,
            "published_date": days_before(300),
            "cited_by_tier_1_or_2": True,
        }
        d, _ = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "override")

    def test_tier_4_must_include_override(self):
        """tier_4 + must_include=True → override（用户显式指定）"""
        c = {
            "id": "p",
            "venue": "arXiv",
            "citation_count": 0,
            "published_date": days_before(800),
            "must_include": True,
        }
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "override")
        self.assertIn("must_include", r)

    def test_unknown_venue_cut(self):
        c = {"id": "p", "venue": "Random Workshop 2024", "citation_count": 1000, "published_date": days_before(200)}
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "tier_cut")
        self.assertIn("unknown", r)

    def test_empty_venue_cut(self):
        c = {"id": "p", "venue": "", "citation_count": 100, "published_date": days_before(200)}
        d, r = apply_venue_hard_gate(c, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(d, "tier_cut")


# =============================================================================
# B. Citation Gate
# =============================================================================


class TestCitationGate(unittest.TestCase):
    """Step 2 的三个时段都要测到。"""

    def test_old_paper_sufficient_citation_accepts(self):
        c = {"citation_count": 60, "published_date": days_before(400), "_tier": "tier_1"}
        d, _ = apply_citation_gate(c, today=TODAY)
        self.assertEqual(d, "accept")

    def test_old_paper_insufficient_citation_cut(self):
        c = {"citation_count": 30, "published_date": days_before(400), "_tier": "tier_1"}
        d, _ = apply_citation_gate(c, today=TODAY)
        self.assertEqual(d, "citation_cut")

    def test_medium_age_sufficient_accepts(self):
        c = {"citation_count": 15, "published_date": days_before(250), "_tier": "tier_1"}
        d, _ = apply_citation_gate(c, today=TODAY)
        self.assertEqual(d, "accept")

    def test_medium_age_insufficient_cut(self):
        c = {"citation_count": 5, "published_date": days_before(250), "_tier": "tier_1"}
        d, _ = apply_citation_gate(c, today=TODAY)
        self.assertEqual(d, "citation_cut")

    def test_recent_paper_zero_citation_accepts(self):
        c = {"citation_count": 0, "published_date": days_before(90), "_tier": "tier_1"}
        d, _ = apply_citation_gate(c, today=TODAY)
        self.assertEqual(d, "accept")

    def test_missing_date_accepts_with_warning(self):
        c = {"citation_count": 0, "published_date": None, "_tier": "tier_1"}
        d, r = apply_citation_gate(c, today=TODAY)
        self.assertEqual(d, "accept")
        self.assertIn("缺失", r)

    def test_edge_boundary_exactly_1_year(self):
        """边界：恰好 365 天前 (不是 >1y)。"""
        c = {"citation_count": 15, "published_date": days_before(365), "_tier": "tier_1"}
        d, _ = apply_citation_gate(c, today=TODAY)
        self.assertEqual(d, "accept")  # 按 > 1y 不成立，走 6-12m 分支


# =============================================================================
# C. Author Prior
# =============================================================================


class TestAuthorPrior(unittest.TestCase):

    def test_waymo_affiliation_matched(self):
        c = {"affiliations": ["Waymo Research"], "authors": []}
        teams = is_top_team(c, AUTHOR_PRIOR)
        self.assertEqual(len(teams), 1)
        self.assertIn("Waymo", teams[0])

    def test_stanford_affiliation_matched(self):
        c = {"affiliations": ["Stanford University"], "authors": []}
        teams = is_top_team(c, AUTHOR_PRIOR)
        self.assertEqual(len(teams), 1)
        self.assertIn("Stanford", teams[0])

    def test_pi_name_matched(self):
        c = {"affiliations": ["Unknown Lab"], "authors": ["Sergey Levine"]}
        teams = is_top_team(c, AUTHOR_PRIOR)
        self.assertEqual(len(teams), 1)

    def test_unknown_team_not_matched(self):
        c = {"affiliations": ["Random Lab"], "authors": ["Random Author"]}
        teams = is_top_team(c, AUTHOR_PRIOR)
        self.assertEqual(teams, [])

    def test_author_prior_bonus_applied_high_relevance(self):
        c = {
            "id": "p",
            "venue": "NeurIPS 2024",
            "affiliations": ["Waymo Research"],
            "citation_count": 100,
            "relevance_score": 0.9,
            "_venue_weight": 1.0,
        }
        score = compute_quality_score(c, AUTHOR_PRIOR)
        self.assertAlmostEqual(score["author_prior"], AUTHOR_PRIOR_BONUS_MAX, places=4)

    def test_author_prior_bonus_suppressed_low_relevance(self):
        """关键断言：低 relevance 论文不该被顶尖团队加权"拯救"。"""
        c = {
            "id": "p",
            "venue": "NeurIPS 2024",
            "affiliations": ["Waymo Research"],
            "citation_count": 100,
            "relevance_score": 0.4,  # 低于 AUTHOR_PRIOR_MIN_RELEVANCE (0.6)
            "_venue_weight": 1.0,
        }
        score = compute_quality_score(c, AUTHOR_PRIOR)
        self.assertEqual(score["author_prior"], 0.0)

    def test_author_prior_zero_without_top_team(self):
        c = {
            "id": "p",
            "venue": "NeurIPS 2024",
            "affiliations": ["Random Lab"],
            "citation_count": 100,
            "relevance_score": 0.9,
            "_venue_weight": 1.0,
        }
        score = compute_quality_score(c, AUTHOR_PRIOR)
        self.assertEqual(score["author_prior"], 0.0)

    def test_total_score_bounded(self):
        """total ∈ [0, 1.0]。"""
        c = {
            "id": "p",
            "venue": "NeurIPS 2024",
            "affiliations": ["Waymo Research"],
            "citation_count": 500,  # saturated
            "relevance_score": 1.0,
            "_venue_weight": 1.0,
        }
        score = compute_quality_score(c, AUTHOR_PRIOR)
        self.assertLessEqual(score["total"], 1.0)
        self.assertGreaterEqual(score["total"], 0.9)


# =============================================================================
# D. Version Family Merge
# =============================================================================


class TestVersionFamilyMerge(unittest.TestCase):

    def test_two_versions_same_arxiv_merged(self):
        cs = [
            {"id": "p_arxiv", "venue": "arXiv", "arxiv_id": "2401.12345", "citation_count": 10},
            {"id": "p_neurips", "venue": "NeurIPS 2024", "arxiv_id": "2401.12345", "citation_count": 80},
        ]
        merged, fm = merge_version_families(cs)
        self.assertEqual(len(merged), 1)
        # 高 citation 的被保留
        self.assertEqual(merged[0]["id"], "p_neurips")
        self.assertEqual(merged[0]["_family_members"], ["p_arxiv"])

    def test_different_papers_not_merged(self):
        cs = [
            {"id": "p1", "venue": "NeurIPS 2024", "arxiv_id": "2401.12345", "citation_count": 80},
            {"id": "p2", "venue": "CVPR 2024", "arxiv_id": "2402.00001", "citation_count": 30},
        ]
        merged, _ = merge_version_families(cs)
        self.assertEqual(len(merged), 2)

    def test_explicit_version_family_id(self):
        """显式 version_family_id 优先于 arxiv_id。"""
        cs = [
            {"id": "p1", "venue": "arXiv", "version_family_id": "fam_X", "citation_count": 10},
            {"id": "p2", "venue": "NeurIPS 2024", "version_family_id": "fam_X", "citation_count": 80},
        ]
        merged, _ = merge_version_families(cs)
        self.assertEqual(len(merged), 1)

    def test_single_candidate_unchanged(self):
        cs = [{"id": "p1", "venue": "NeurIPS 2024", "citation_count": 80}]
        merged, _ = merge_version_families(cs)
        self.assertEqual(len(merged), 1)
        self.assertNotIn("_family_members", merged[0])


# =============================================================================
# E. Reading List 80% 硬约束
# =============================================================================


class TestReadingListHardConstraint(unittest.TestCase):

    def test_all_tier_1_passes(self):
        candidates = [
            {
                "id": f"p{i}",
                "title": f"Paper {i}",
                "venue": "NeurIPS 2024",
                "citation_count": 100,
                "published_date": days_before(400),
                "relevance_score": 0.9,
                "role_hint": "representative",
            }
            for i in range(8)
        ]
        result = run_screening(candidates, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertAlmostEqual(result["meta"]["tier_1_2_ratio"], 1.0)
        self.assertTrue(result["meta"]["tier_ratio_passed"])
        self.assertFalse(result["meta"]["constraint_violated_requires_user_confirmation"])

    def test_all_tier_4_fails_to_generate_list(self):
        """全 tier_4 且无 override 条件 → 全部 tier_cut。"""
        candidates = [
            {
                "id": f"p{i}",
                "venue": "arXiv",
                "affiliations": ["Random Lab"],
                "citation_count": 5,
                "published_date": days_before(400),
                "relevance_score": 0.8,
            }
            for i in range(5)
        ]
        result = run_screening(candidates, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(len(result["accepted"]), 0)
        self.assertEqual(len(result["override"]), 0)
        self.assertEqual(len(result["tier_cut"]), 5)

    def test_80_percent_respected_on_mixed_input(self):
        """混合输入：大量 tier_4 应全部被 cut，只留 tier_1。"""
        candidates = []
        # 10 tier_1 好论文
        for i in range(10):
            candidates.append({
                "id": f"good_{i}",
                "title": f"Good {i}",
                "venue": "CVPR 2024",
                "citation_count": 120,
                "published_date": days_before(400),
                "relevance_score": 0.85,
                "role_hint": "representative",
            })
        # 20 tier_4 垃圾
        for i in range(20):
            candidates.append({
                "id": f"junk_{i}",
                "venue": "arXiv",
                "affiliations": ["Nobody Lab"],
                "citation_count": 2,
                "published_date": days_before(300),
                "relevance_score": 0.5,
            })
        result = run_screening(candidates, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        self.assertEqual(result["meta"]["tier_1_2_ratio"], 1.0)
        self.assertEqual(len(result["tier_cut"]), 20)
        self.assertTrue(result["meta"]["tier_ratio_passed"])

    def test_below_threshold_flagged(self):
        """tier_1/2 ≤ tier_3/4 → tier_ratio_passed=False 且 constraint_violated=True"""
        candidates = [
            # 2 tier_1
            {"id": "p1", "venue": "NeurIPS 2024", "citation_count": 100, "published_date": days_before(400), "relevance_score": 0.9, "role_hint": "representative"},
            {"id": "p2", "venue": "CVPR 2024", "citation_count": 100, "published_date": days_before(400), "relevance_score": 0.9, "role_hint": "representative"},
            # 3 tier_3 with override reasons
            {"id": "b1", "venue": "T-IV 2020", "citation_count": 500, "published_date": days_before(1500), "relevance_score": 0.9, "is_benchmark_anchor": True, "role_hint": "benchmark"},
            {"id": "b2", "venue": "AAAI 2019", "citation_count": 300, "published_date": days_before(2000), "relevance_score": 0.9, "is_seminal": True, "role_hint": "seminal"},
            {"id": "b3", "venue": "T-ITS 2023", "citation_count": 250, "published_date": days_before(500), "relevance_score": 0.9, "role_hint": "benchmark"},
        ]
        result = run_screening(candidates, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        # 2 accepted + 3 override = 5 papers; tier_1/2 = 2/5 = 0.4
        self.assertEqual(len(result["accepted"]), 2)
        self.assertEqual(len(result["override"]), 3)
        self.assertAlmostEqual(result["meta"]["tier_1_2_ratio"], 0.4)
        self.assertFalse(result["meta"]["tier_ratio_passed"])
        self.assertTrue(result["meta"]["constraint_violated_requires_user_confirmation"])

    def test_user_override_allows_low_ratio(self):
        """当 user_overrides 非空时，即便比例不达标也不 flag。"""
        candidates = [
            {"id": "p1", "venue": "NeurIPS 2024", "citation_count": 100, "published_date": days_before(400), "relevance_score": 0.9, "role_hint": "representative"},
            {"id": "b1", "venue": "T-IV 2020", "citation_count": 500, "published_date": days_before(1500), "relevance_score": 0.9, "is_benchmark_anchor": True, "role_hint": "benchmark"},
            {"id": "b2", "venue": "AAAI 2019", "citation_count": 300, "published_date": days_before(2000), "relevance_score": 0.9, "is_seminal": True, "role_hint": "seminal"},
        ]
        user_overrides = [
            {
                "action": "relax_tier_ratio",
                "from": 0.80,
                "to": 0.30,
                "reason": "niche sub-topic with limited tier_1/2 coverage",
            }
        ]
        result = run_screening(
            candidates, VENUE_PRIOR, AUTHOR_PRIOR,
            user_overrides=user_overrides,
            today=TODAY,
        )
        self.assertTrue(result["meta"]["tier_ratio_passed"])
        self.assertFalse(result["meta"]["constraint_violated_requires_user_confirmation"])
        self.assertEqual(len(result["user_overrides"]), 1)

    def test_tier_ratio_math(self):
        papers = [
            {"_tier": "tier_1"},
            {"_tier": "tier_1"},
            {"_tier": "tier_2"},
            {"_tier": "tier_3"},
            {"_tier": "tier_4"},
        ]
        self.assertAlmostEqual(compute_tier_ratio(papers), 0.6)


# =============================================================================
# F. Role Quota
# =============================================================================


class TestRoleQuota(unittest.TestCase):

    def test_representative_capped_at_8(self):
        candidates = [
            {
                "id": f"r{i}",
                "venue": "NeurIPS 2024",
                "citation_count": 100,
                "published_date": days_before(400),
                "relevance_score": 0.85,
                "role_hint": "representative",
            }
            for i in range(15)
        ]
        result = run_screening(candidates, VENUE_PRIOR, AUTHOR_PRIOR, total_target=20, today=TODAY)
        reps = [p for p in result["accepted"] if p["role"] == "representative"]
        self.assertLessEqual(len(reps), 8)

    def test_survey_capped_at_2(self):
        candidates = [
            {
                "id": f"s{i}",
                "venue": "NeurIPS 2024",
                "citation_count": 100,
                "published_date": days_before(400),
                "relevance_score": 0.85,
                "role_hint": "survey",
            }
            for i in range(10)
        ]
        result = run_screening(candidates, VENUE_PRIOR, AUTHOR_PRIOR, total_target=20, today=TODAY)
        surveys = [p for p in result["accepted"] if p["role"] == "survey"]
        self.assertLessEqual(len(surveys), 2)

    def test_total_target_enforced(self):
        candidates = [
            {
                "id": f"p{i}",
                "venue": "NeurIPS 2024",
                "citation_count": 100,
                "published_date": days_before(400),
                "relevance_score": 0.85,
                "role_hint": "representative" if i < 5 else "recent_sota",
            }
            for i in range(30)
        ]
        result = run_screening(candidates, VENUE_PRIOR, AUTHOR_PRIOR, total_target=10, today=TODAY)
        self.assertLessEqual(len(result["accepted"]) + len(result["override"]), 10)

    def test_heuristic_role_fallback(self):
        self.assertEqual(heuristic_role({"title": "A Survey of X"}), "survey")
        self.assertEqual(heuristic_role({"title": "nuScenes: A multimodal dataset"}), "benchmark")
        self.assertEqual(heuristic_role({"title": "XX Method", "citation_count": 1000}), "seminal")
        self.assertEqual(heuristic_role({"title": "XX Method", "year": 2024, "citation_count": 10}), "recent_sota")
        self.assertEqual(heuristic_role({"title": "XX Method", "year": 2022, "citation_count": 50}), "representative")


# =============================================================================
# G. 端到端集成测试
# =============================================================================


class TestEndToEnd(unittest.TestCase):

    def test_realistic_mixed_candidate_set(self):
        """模拟真实 paper-research 输出的混合候选集。"""
        candidates = [
            # p1: tier_1 最近论文 — accept
            {
                "id": "p1", "title": "DiffusionDrive",
                "venue": "NeurIPS 2024",
                "citation_count": 156,
                "published_date": days_before(150),
                "relevance_score": 0.92,
                "role_hint": "recent_sota",
            },
            # p2: tier_1 老论文 — accept
            {
                "id": "p2", "title": "PDM",
                "venue": "CoRL 2023",
                "citation_count": 89,
                "published_date": days_before(500),
                "relevance_score": 0.88,
                "role_hint": "representative",
            },
            # p3: tier_2 顶刊 — accept
            {
                "id": "p3", "title": "Survey on E2E AD",
                "venue": "T-RO 2023",
                "citation_count": 120,
                "published_date": days_before(500),
                "relevance_score": 0.9,
                "role_hint": "survey",
            },
            # p4: tier_3 benchmark anchor — override
            {
                "id": "p4", "title": "nuScenes",
                "venue": "T-IV 2020",
                "citation_count": 2500,
                "published_date": days_before(1500),
                "relevance_score": 0.85,
                "is_benchmark_anchor": True,
                "role_hint": "benchmark",
            },
            # p5: tier_4 Waymo 最近 — override
            {
                "id": "p5", "title": "Waymo Motion X",
                "venue": "arXiv",
                "affiliations": ["Waymo Research"],
                "citation_count": 8,
                "published_date": days_before(90),
                "relevance_score": 0.87,
                "role_hint": "recent_sota",
            },
            # p6: tier_4 随机团队 — tier_cut
            {
                "id": "p6", "title": "Random Preprint",
                "venue": "arXiv",
                "affiliations": ["Unknown Lab"],
                "citation_count": 3,
                "published_date": days_before(60),
                "relevance_score": 0.6,
            },
            # p7: tier_1 但 citation 过低 — citation_cut
            {
                "id": "p7", "title": "Old Low-Cite",
                "venue": "ICLR 2022",
                "citation_count": 15,
                "published_date": days_before(800),
                "relevance_score": 0.5,
            },
            # p8: 同族 — arXiv 版本和 p1 合并
            {
                "id": "p8", "title": "DiffusionDrive (arXiv)",
                "venue": "arXiv",
                "arxiv_id": None,  # 不做合并，模拟独立 tier_4
                "affiliations": ["Random Lab"],
                "citation_count": 50,
                "published_date": days_before(200),
                "relevance_score": 0.7,
            },
            # p9: tier_1 ICRA — accept
            {
                "id": "p9", "title": "ICRA Robot Paper",
                "venue": "ICRA 2024",
                "citation_count": 60,
                "published_date": days_before(300),
                "relevance_score": 0.88,
                "role_hint": "representative",
            },
            # p10: tier_3 高引 — override
            {
                "id": "p10", "title": "High-Cite AAAI",
                "venue": "AAAI 2023",
                "citation_count": 350,
                "published_date": days_before(500),
                "relevance_score": 0.8,
                "role_hint": "representative",
            },
        ]

        result = run_screening(candidates, VENUE_PRIOR, AUTHOR_PRIOR, total_target=20, today=TODAY)

        accepted_ids = [p["paper_id"] for p in result["accepted"]]
        override_ids = [p["paper_id"] for p in result["override"]]
        tier_cut_ids = [p["paper_id"] for p in result["tier_cut"]]
        cit_cut_ids = [p["paper_id"] for p in result["citation_cut"]]

        # 核心断言
        self.assertIn("p1", accepted_ids)  # tier_1
        self.assertIn("p2", accepted_ids)  # tier_1
        self.assertIn("p3", accepted_ids)  # tier_2
        self.assertIn("p9", accepted_ids)  # tier_1

        self.assertIn("p4", override_ids)  # tier_3 benchmark
        self.assertIn("p5", override_ids)  # tier_4 Waymo recent
        self.assertIn("p10", override_ids)  # tier_3 high citation

        self.assertIn("p6", tier_cut_ids)  # tier_4 random
        self.assertIn("p8", tier_cut_ids)  # tier_4 random

        self.assertIn("p7", cit_cut_ids)  # tier_1 but low citation

        # 数量一致性
        meta = result["meta"]
        self.assertEqual(meta["total_accepted"], len(result["accepted"]))
        self.assertEqual(meta["total_override"], len(result["override"]))
        self.assertEqual(meta["total_tier_cut"], len(result["tier_cut"]))
        self.assertEqual(meta["total_citation_cut"], len(result["citation_cut"]))

        # 所有论文都有归宿（accepted + override + tier_cut + citation_cut = input 或更少因 family merge）
        total_output = (
            len(result["accepted"])
            + len(result["override"])
            + len(result["tier_cut"])
            + len(result["citation_cut"])
        )
        self.assertEqual(total_output, meta["total_candidates_after_merge"])

    def test_output_schema_complete(self):
        """输出必须有所有 5 段 + meta 所有字段。"""
        candidates = [
            {
                "id": "p1",
                "venue": "NeurIPS 2024",
                "citation_count": 80,
                "published_date": days_before(300),
                "relevance_score": 0.9,
            }
        ]
        result = run_screening(candidates, VENUE_PRIOR, AUTHOR_PRIOR, today=TODAY)
        for section in ("meta", "accepted", "tier_cut", "citation_cut", "override", "user_overrides"):
            self.assertIn(section, result)
        for f in (
            "skill_version",
            "tier_1_2_ratio",
            "tier_ratio_threshold",
            "tier_ratio_passed",
            "total_accepted",
            "total_override",
            "total_tier_cut",
            "total_citation_cut",
            "total_candidates_input",
            "total_candidates_after_merge",
        ):
            self.assertIn(f, result["meta"])


# =============================================================================
# H. resolve_tier 细节
# =============================================================================


class TestResolveTier(unittest.TestCase):

    def test_neurips_strips_year(self):
        t, w = resolve_tier("NeurIPS 2024", VENUE_PRIOR)
        self.assertEqual(t, "tier_1")
        self.assertEqual(w, 1.0)

    def test_case_insensitive(self):
        t, _ = resolve_tier("neurips 2024", VENUE_PRIOR)
        self.assertEqual(t, "tier_1")

    def test_word_boundary_prevents_false_match(self):
        """'NeurIPSWorkshop' 不应匹配 'NeurIPS'"""
        t, _ = resolve_tier("NeurIPSWorkshop", VENUE_PRIOR)
        self.assertEqual(t, "unknown")

    def test_tier_ordering_tier_1_first(self):
        """两个 tier 都含关键词时，tier_1 优先。"""
        # 不存在这种情况，但防御性测试
        t, _ = resolve_tier("ICML 2024", VENUE_PRIOR)
        self.assertEqual(t, "tier_1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
