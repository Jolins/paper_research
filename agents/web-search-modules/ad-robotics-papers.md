# AD & Robotics Papers Module

> 自动驾驶、机器人与具身智能领域论文搜索专用策略

**触发场景**: 自动驾驶 IL/RL, 机器人学习, 具身智能, VLA, 世界模型相关论文检索

## 搜索源 (Domain-Specific Sources)
- **arXiv** (arxiv.org) - 优先搜索 cs.RO, cs.AI, cs.CV, cs.LG 分类
- **OpenReview** (openreview.net) - NeurIPS/ICML/ICLR/CoRL 论文与评审
- **Papers with Code** (paperswithcode.com) - 带代码的论文，可按 task/benchmark 筛选
- **Semantic Scholar** (semanticscholar.org) - 引用网络与相关论文推荐
- **Google Scholar** (scholar.google.com) - 综合学术搜索
- **Conference Proceedings** - CVPR/ICCV/ECCV/CoRL/RSS/ICRA 官方论文列表

## 领域特化搜索策略

### Benchmark/Dataset 相关搜索
- nuScenes: nuscenes.org
- nuPlan: nuplan.org
- CARLA: carla.org + CARLA Leaderboard
- Waymo Open Dataset: waymo.com/open
- Argoverse: argoverse.org
- RLBench: sites.google.com/view/rlbench
- CALVIN: calvin.cs.uni-freiburg.de
- MetaWorld: meta-world.github.io
- LIBERO: libero-project.github.io
- BEHAVIOR: behavior.stanford.edu

### 研究组追踪
搜索已知活跃研究组的最新工作:
- "site:arxiv.org [research_group_name] autonomous driving 2024"
- OpenReview 按 author 搜索

### 方法家族追踪
- 搜索方法名 + "autonomous driving" / "robot learning"
- 搜索 "XXX for driving" / "XXX for manipulation"
- 搜索 workshop papers (往往包含最新但未正式发表的工作)

### Venue 限定搜索
- "site:openreview.net CoRL 2024 [keyword]"
- "CVPR 2024 autonomous driving [keyword]"
- "NeurIPS 2024 reinforcement learning driving"
- "ICRA 2024 robot learning [keyword]"
- "RSS 2024 [keyword]"

### 引用网络追踪
- 找到核心论文后，在 Semantic Scholar 查看 "cited by" 和 "references"
- 在 Google Scholar 查看 "related articles"
- 追踪高引论文的后续工作

### arXiv 分类搜索
- cs.RO: 机器人学
- cs.AI: 人工智能
- cs.CV: 计算机视觉
- cs.LG: 机器学习
- cs.MA: 多智能体系统
- 组合搜索: "cat:cs.RO AND cat:cs.LG [keyword]"
