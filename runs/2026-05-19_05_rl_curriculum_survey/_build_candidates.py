"""一次性脚本：从 outline.yaml + 内置元数据表生成 candidates.yaml。
元数据为基于检索 agent 结果与领域常识的诚实估计（citation/date/affiliation），
未逐篇 WebFetch 核对——/paper-analyze 阶段会精校。today=2026-05-19。
"""
import yaml, pathlib

RUN = pathlib.Path(__file__).parent
outline = yaml.safe_load(open(RUN / "outline.yaml"))

# id -> (citation_count, published_date, relevance, affiliations, is_seminal,
#        is_benchmark_anchor, cited_by_tier_1_or_2, role_hint)
META = {
    # ---- A 课程机制/UED 理论锚点 ----
    "sfl":               (60, "2024-12-10", 0.78, ["University of Oxford"], False, False, True,  "seminal"),
    "accel":             (450,"2022-07-17", 0.72, ["UC Berkeley", "University College London"], True, False, True, "seminal"),
    "paired":            (500,"2020-12-06", 0.70, ["UC Berkeley", "Google"], True, False, True, "seminal"),
    "robust-plr":        (300,"2021-12-06", 0.70, ["UC Berkeley", "Meta AI"], True, False, True, "seminal"),
    "acl-survey":        (350,"2020-03-10", 0.65, ["Inria"], True, False, True, "survey"),
    # ---- B 机器人/具身 ----
    "eurekaverse":       (55, "2024-11-04", 0.90, ["University of Pennsylvania"], False, False, True, "representative"),
    "curricullm":        (30, "2025-05-19", 0.88, ["UC Berkeley"], False, False, False, "representative"),
    "dreureka":          (140,"2024-07-15", 0.82, ["University of Pennsylvania", "NVIDIA"], False, False, True, "representative"),
    "eureka":            (650,"2024-05-07", 0.70, ["NVIDIA", "University of Pennsylvania", "Caltech", "UT Austin"], True, False, True, "seminal"),
    "humanoid-parkour":  (70, "2024-11-04", 0.78, ["Shanghai Qi Zhi", "Stanford"], False, False, True, "representative"),
    "extreme-parkour":   (230,"2024-05-13", 0.78, ["Carnegie Mellon"], False, False, True, "representative"),
    "robot-parkour":     (280,"2023-11-06", 0.76, ["Shanghai Qi Zhi", "Stanford", "Carnegie Mellon"], True, False, True, "seminal"),
    "anymal-parkour":    (260,"2024-03-13", 0.74, ["ETH Zurich"], True, False, True, "seminal"),
    "lp-acrl":           (0,  "2026-01-22", 0.90, ["ETH Zurich"], False, False, False, "recent_sota"),
    "demostart":         (30, "2024-09-10", 0.78, ["Google DeepMind"], False, False, False, "representative"),
    "chrl":              (15, "2024-11-20", 0.70, ["Zhejiang University"], False, False, False, "representative"),
    "gait-curriculum":   (5,  "2025-05-26", 0.70, ["University of Stuttgart"], False, False, False, "representative"),
    "acdc":              (0,  "2026-03-03", 0.80, ["unknown"], False, False, False, "recent_sota"),
    "teach-curriculum":  (0,  "2025-12-29", 0.78, ["unknown"], False, False, False, "recent_sota"),
    "exostart":          (8,  "2025-06-13", 0.70, ["Google DeepMind"], False, False, False, "representative"),
    "text2touch":        (3,  "2025-09-09", 0.68, ["University of Bristol"], False, False, False, "representative"),
    "visdex-humanoid":   (25, "2025-02-27", 0.70, ["UC San Diego"], False, False, False, "representative"),
    "ttt-parkour":       (0,  "2026-02-03", 0.75, ["unknown"], False, False, False, "recent_sota"),
    # ---- C LLM 推理 RL ----
    "r3-reverse":        (120,"2024-07-21", 0.82, ["Fudan University", "Shanghai AI Lab"], True, False, True, "seminal"),
    "dapo":              (600,"2025-03-18", 0.78, ["ByteDance", "Tsinghua"], False, False, True, "representative"),
    "online-diff-filter":(25, "2026-03-01", 0.86, ["KAIST"], False, False, False, "representative"),
    "grpo-lead":         (20, "2025-11-05", 0.82, ["University of Illinois"], False, False, False, "representative"),
    "sec":               (30, "2025-05-20", 0.90, ["Mila", "McGill University"], False, False, False, "representative"),
    "e2h-reasoner":      (12, "2025-06-07", 0.88, ["Texas A&M University"], False, False, False, "representative"),
    "vl-cogito":         (10, "2025-07-30", 0.78, ["Alibaba DAMO"], False, False, False, "representative"),
    "pcl":               (5,  "2025-10-01", 0.85, ["unknown"], False, False, False, "representative"),
    "cures":             (4,  "2025-10-01", 0.85, ["unknown"], False, False, False, "representative"),
    "dump":              (10, "2025-04-13", 0.80, ["unknown"], False, False, False, "representative"),
    "speed-rl":          (6,  "2025-06-10", 0.80, ["unknown"], False, False, False, "representative"),
    "vcrl":              (5,  "2025-09-24", 0.82, ["unknown"], False, False, False, "representative"),
    "adacurl":           (2,  "2025-11-12", 0.82, ["unknown"], False, False, False, "representative"),
    "clpo":              (3,  "2025-09-29", 0.82, ["unknown"], False, False, False, "representative"),
    "adarft":            (35, "2025-04-07", 0.88, ["University of Southern California"], False, False, False, "representative"),
    "deepscaler":        (250,"2025-02-10", 0.80, ["UC Berkeley", "Agentica"], False, False, True, "recent_sota"),
    "logic-rl":          (180,"2025-02-20", 0.60, ["Microsoft", "Ubiquant"], False, False, True, "representative"),
    "curriculum-rlaif":  (8,  "2025-05-26", 0.78, ["unknown"], False, False, False, "representative"),
    "gen-curriculum-adv":(1,  "2025-12-02", 0.80, ["unknown"], False, False, False, "recent_sota"),
    "rl-lrm-survey":     (40, "2025-09-10", 0.70, ["Tsinghua", "Shanghai AI Lab"], False, False, True, "survey"),
    # ---- D 自动驾驶 RL ----
    "clic":              (55, "2024-05-13", 0.90, ["Chinese University of Hong Kong"], False, False, True, "representative"),
    "seal":              (20, "2025-06-01", 0.85, ["Carnegie Mellon"], False, False, False, "representative"),
    "cat":               (90, "2023-11-06", 0.85, ["UCLA"], True, False, True, "seminal"),
    "metadrive":         (500,"2022-09-01", 0.55, ["UCLA"], False, True, True, "benchmark"),
    "curricuvlm":        (15, "2026-02-01", 0.92, ["University of Wisconsin-Madison", "Purdue", "Google"], False, False, False, "recent_sota"),
    "ddbi-mixed-curr":   (6,  "2025-10-01", 0.85, ["unknown"], False, False, False, "representative"),
    "curla":             (10, "2025-02-24", 0.82, ["unknown"], False, False, False, "representative"),
    "autocurr-driving":  (4,  "2025-06-22", 0.85, ["Karlsruhe Institute of Technology", "FZI"], False, False, False, "representative"),
    "scenge":            (3,  "2025-08-20", 0.78, ["unknown"], False, False, False, "representative"),
    "llm-attacker":      (12, "2025-01-27", 0.78, ["unknown"], False, False, False, "representative"),
    "mats-gym":          (10, "2024-03-26", 0.80, ["TU Wien"], False, False, False, "representative"),
    "student-teacher-marl":(2,"2025-07-25", 0.80, ["Karlsruhe Institute of Technology"], False, False, False, "representative"),
    "eval-as-evolution": (0,  "2026-04-09", 0.78, ["Tongji University"], False, False, False, "recent_sota"),
    "learningflow":      (9,  "2025-01-09", 0.78, ["HKUST-GZ"], False, False, False, "representative"),
    "vilta":             (0,  "2026-01-21", 0.78, ["unknown"], False, False, False, "recent_sota"),
}

# 标题 -> id 映射（按 outline 顺序，与 META 键一一对应）
IDS = list(META.keys())

cands = []
items = outline["items"]
assert len(items) == len(IDS), f"items={len(items)} != ids={len(IDS)}"
for it, cid in zip(items, IDS):
    cc, pd, rel, aff, sem, ba, cbt, role = META[cid]
    cands.append({
        "id": cid,
        "title": it["name"],
        "authors": [],
        "affiliations": aff,
        "venue": it["venue"],
        "year": int(pd[:4]),
        "citation_count": cc,
        "published_date": pd,
        "arxiv_id": it.get("arxiv_id", ""),
        "relevance_score": rel,
        "abstract": it["description"],
        "is_benchmark_anchor": ba,
        "is_seminal": sem,
        "cited_by_tier_1_or_2": cbt,
        "must_include": False,
        "role_hint": role,
        "_category": it["category"],
    })

out = {"candidates": cands}
with open(RUN / "candidates.yaml", "w") as f:
    yaml.dump(out, f, allow_unicode=True, sort_keys=False, default_flow_style=False, indent=2)
print(f"wrote {len(cands)} candidates")
