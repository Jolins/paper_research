---
type: paper
title: 'Seed1.5-Thinking: Advancing Superb Reasoning Models with Reinforcement Learning'
authors: ByteDance Seed 团队（论文列出 270+ 位作者，主要贡献者包括 Jiaze Chen, Tiantian Fan, Ruofei
  Zhu, Xiangpeng Wei, YuXuan Wang, Mofan Zhang, Yu Yue, Lingjun Liu, Hongli Yu 等；通讯作者包含
  Seed 团队负责人 Lin Yan 等）
year: 2025
venue: arXiv preprint (2025-04)
venue_tier: tier_4
url: https://arxiv.org/abs/2504.13914
arxiv_id: '2504.13914'
code_repo: https://github.com/ByteDance-Seed/Seed-Thinking-v1.5 （仅公开 BeyondAIME 等评测集；模型权重未开源，可通过火山方舟
  https://www.volcengine.com/experience/ark 试用）
status: extracted
---

## Claim
ByteDance Seed 的 200B 总参 / 20B 激活 MoE 推理模型技术报告。首次在同一工业级 pipeline 中同时部署 VAPO（价值函数驱动，actor-critic 框架的 SOTA）与 DAPO（无价值函数，policy-gradient 框架的 SOTA）两种 long-CoT RL 算法并给出平行对照，系统化地总结了 6 项 long-CoT 稳定性技术（Value-Pretraining、Decoupled-GAE、Length-adaptive GAE、Clip-Higher、Token-level Loss、Positive-Example LM Loss）以及双层奖励验证体系（Seed-Verifier + Seed-Thinking-Verifier），并配套提出 Streaming Rollout System (SRS) 基础设施。

## Research question
如何用 RL 在一个相对小而快的 MoE 上（20B/200B）同时达成 AIME / Codeforces / GPQA 等 reasoning 顶尖分数以及通用非推理任务的胜率优势？工业级 long-CoT RL 需要哪些稳定性技术？价值函数方法（VAPO）与无价值函数方法（DAPO）哪个更适合大规模 MoE？

## Method
整体为 SFT → RL 两阶段。SFT 使用 400k 高质样本（300k verifiable + 100k non-verifiable）训 2 epoch。RL 阶段同时部署两套框架：VAPO（带 value model 的 actor-critic，配套 Value-Pretraining 对齐 π_sft、Decoupled-GAE λ_value=1.0/λ_policy=0.95、Length-adaptive GAE λ=1−1/(α·l)、Clip-Higher、Token-level Loss、Positive-Example LM Loss）与 DAPO（无 critic，同样使用 Clip-Higher + Token-level Loss + Dynamic Sampling + Overlong Reward Shaping），两者都是从 GRPO/PPO 家族改进而来、专门针对 long-CoT 稳定性的 SOTA 代表。数据上区分可验证（STEM+code+logic，~100k）与非可验证（创意写作/QA/翻译等，~100k），前者由 Seed-Verifier（规则）+ Seed-Thinking-Verifier（学习型 CoT 判决器，测试集 99.3% 准确率）给二值奖励，后者由 pairwise generative reward model 给偏好奖励。配套 Streaming Rollout System (SRS) 解耦 rollout 与训练，动态混合 on/off-policy，配合 TP/EP/CP + FSDP + KARP 序列重排、FP8、layer-wise recompute、optimizer offload。

## Evidence
- base_model: arXiv 2504.13914 abstract: 'Mixture-of-Experts (MoE) model with a relatively small size, featuring 20B activated and 200B total parameters'
- headline_metric.AIME2024: arXiv 2504.13914 abstract / Table in paper: AIME 2024 = 86.7
- headline_metric.AIME2025: arXiv 2504.13914 HTML, results section: AIME 2025 = 74.0
- headline_metric.GPQA: arXiv 2504.13914 abstract: GPQA Diamond = 77.3
- headline_metric.Codeforces: arXiv 2504.13914 abstract: Codeforces pass@8 = 55.0
- headline_metric.BeyondAIME: arXiv 2504.13914 results section: BeyondAIME = 48.0
- headline_metric.LiveCodeBench: arXiv 2504.13914 results section: LiveCodeBench v5 = 64.9
- headline_metric.SWEbench: arXiv 2504.13914 results section: SWE-bench Verified = 47.0
- vs_grpo_delta: arXiv 2504.13914 Table 4: Qwen2.5-32B AIME24 DAPO 50% vs VAPO 60%; Seed-150B MoE AIME24 DAPO 73% vs VAPO 79%
- reward_source: arXiv 2504.13914 §Reward Modeling: Seed-Verifier 82.7% vs Seed-Thinking-Verifier 99.3% on test
- stability_issue_addressed: arXiv 2504.13914 §VAPO / §DAPO: six techniques (Value-Pretraining, Decoupled-GAE, Length-adaptive GAE, Clip-Higher, Token-level Loss, Positive-Example LM Loss)
- sampling_strategy: arXiv 2504.13914 §Streaming Rollout System (SRS): decouples model evolution from rollout execution
- non_reasoning_winrate: arXiv 2504.13914 abstract: surpasses DeepSeek R1 by 8% win rate on non-reasoning tasks

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT+RL（400k SFT 后进入 RL，RL 同时覆盖可验证与非可验证数据）
- base_model: Seed1.5-Thinking（自研 MoE，20B 激活 / 200B 总参）。消融实验另用 Qwen2.5-32B-Dense 与 Seed-150B-MoE 做 VAPO vs DAPO 的平行对照。

## Sources
- https://arxiv.org/abs/2504.13914
- https://arxiv.org/html/2504.13914v1
- https://arxiv.org/pdf/2504.13914v2
- https://huggingface.co/papers/2504.13914
- https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed
- https://venturebeat.com/ai/now-its-tiktok-parent-bytedances-turn-for-a-reasoning-ai-enter-seed-thinking-v1-5
- https://www.alphaxiv.org/abs/2504.13914
- https://papers.cool/arxiv/2504.13914
