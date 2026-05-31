---
type: paper
title: 'Part II: ROLL Flash — Accelerating RLVR and Agentic Training with Asynchrony'
authors:
- Han Lu
- '[其余作者 uncertain，团队与 LitePPO / Part I: Tricks or Traps 同属 Alibaba ROLL]'
year: 2025
venue: arXiv preprint (2510.11345)
venue_tier: tier_4
url: https://arxiv.org/abs/2510.11345
arxiv_id: '2510.11345'
code_repo: https://github.com/alibaba/ROLL
status: extracted
---

## Claim
LitePPO / Part I: Tricks or Traps 团队的正式 **Part II** — 但侧重**系统级加速**而非算法续篇。核心贡献：(1) **Fine-grained parallelism** — 细粒度并行化 RL 训练 pipeline；(2) **Rollout-train decoupling** — 解耦 rollout 与训练阶段，实现 fully asynchronous 架构；(3) **Flexible programming interfaces** — 通过 queue scheduling 与 environment-level asynchronous execution 支持高效 rollout。性能：相对 synchronous RL post-training baseline，**RLVR 任务 2.24× 提速，agentic 任务 2.72× 提速** (相同 GPU 预算)；同时验证 off-policy 算法在异步训练下性能与同步训练持平。重要含义：**算法版 Part II 截至 2026-04 未发布**——社区期待的 'Tricks or Traps 第二部分' 是系统层面而非算法层面。

## Research question
如何在不损失训练效果的前提下加速 RLVR / agentic RL 训练？同步与异步 rollout-train 架构能否等效？

## Method
ROLL Flash 作为系统架构论文，核心构建：(1) **Fine-grained parallelism** — 把 RL pipeline 拆解成更细粒度的并行单元，每个单元独立调度；(2) **Rollout-train decoupling** — rollout 与 policy update 解耦，可在不同步骤独立推进，避免 GPU 空闲等待；(3) **Queue scheduling** — 高级调度策略管理 rollout 队列；(4) **Environment-level async** — agentic 任务的环境交互也异步化，不阻塞 policy update；(5) **Off-policy 支持** — 异步架构天然需要 off-policy 稳定性，论文实证验证多个 off-policy 算法在异步下与同步持平；(6) 不直接改变 RL 算法本身，是 pure system layer。相对同步 baseline 在 RLVR 提速 2.24×，agentic 2.72×。

## Evidence
- key_contribution: arXiv 2510.11345 Abstract：'asynchronous training architecture' + 'queue scheduling and environment-level asynchronous execution'
- headline_metric: arXiv 2510.11345 Abstract：'up to 2.24x speedup on RLVR tasks and 2.72x on agentic tasks, using the same GPU budget as synchronous baselines'
- stability_issue_addressed: arXiv 2510.11345 Abstract：验证 off-policy 算法在异步下与同步持平
- author_lab: arXiv 2510.11345 题目中标注 'Part II'，与 LitePPO Part I: Tricks or Traps 同团队 (Alibaba ROLL)

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: RLVR + agentic RL (适配 GRPO / PPO / off-policy 各类 RL 算法)
- base_model: [uncertain: 具体 base model 未在 abstract 披露]

## Sources
- https://arxiv.org/abs/2510.11345
- https://arxiv.org/pdf/2510.11345
- https://github.com/alibaba/ROLL
- https://huggingface.co/papers/2510.11345
