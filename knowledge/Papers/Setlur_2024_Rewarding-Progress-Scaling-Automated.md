---
type: paper
title: 'Rewarding Progress: Scaling Automated Process Verifiers for LLM Reasoning'
authors:
- Amrith Setlur
- Chirag Nagpal
- Adam Fisch
- Xinyang Geng
- Jacob Eisenstein
- Rishabh Agarwal
- Alekh Agarwal
- Jonathan Berant
- Aviral Kumar
year: 2024
venue: ICLR 2025
venue_tier: tier_1
url: https://arxiv.org/abs/2410.08146
arxiv_id: '2410.08146'
code_repo: '[uncertain] 官方未在 arxiv abs 页披露官方仓库；社区第三方实现见 https://github.com/sanowl/Implementation-Rewarding-Progress-Scaling-Automated-Process-Verifiers-for-LLM-Reasoning'
status: extracted
---

## Claim
首次从 RL 理论给 process reward 一个形式化定义：'过程奖励 = 在一个 prover 策略下的 step-level advantage'，即 step 前后对未来成功率的改变量。据此训练 Process Advantage Verifier (PAV)，比 ORM 在 test-time search 上 >8% 更准 + 1.5–5× 更省算力，在 online RL 上 5–6× 样本效率 + >6% 准确率。关键洞察：测量 progress 应在与 learner 不同的 prover 策略下进行，且 weak prover 可以改进 strong base policy。

## Research question
什么样的 process reward 定义在理论上是正确的（会引导出更好的 base policy），以及如何 scale 其自动化训练？

## Method
理论上，把 process reward 定义为 step 在 prover policy μ 下的 advantage A^μ(s_t, a_t) = Q^μ(s_t, a_t) − V^μ(s_t)，即 '该 step 对最终成功概率的改变量'。Prover 可以与 learner base π 不同——论文证明 weak prover（甚至 SFT 基线）即可帮助 stronger learner，即 prover 与 learner '互补'而非 '等价'。PAV 训练为一个 verifier 网络，通过 MC rollout 在 prover policy 下估计 A^μ 并回归。使用时把 PAV 每步输出 + outcome reward 线性组合成密集 reward，喂给 base policy 的 online RL（REINFORCE / policy gradient 风格）或 test-time beam search。基座：Gemma 2B / 9B / 27B。

## Evidence
- title: arxiv 2410.08146 + ICLR 2025 proceedings 标题一致
- authors: arxiv abs + semantic scholar + dblp (Amrith Setlur) + Google at ICLR 2025 交叉确认
- venue: proceedings.iclr.cc + iclr.cc/virtual/2025/poster/30649 确认 ICLR 2025
- author_lab: Amrith Setlur 主页 (CMU PhD student, Aviral Kumar 合作) + Google Research at ICLR 2025 页面
- base_model: 多来源确认 Gemma 2B/9B/27B (sciencestack / semantic scholar / bohrium summaries)
- headline_metric: 多来源一致报告: beam search +8–10% / 1.5–5× compute; online RL 5–6× sample efficiency + >6% accuracy (sciencestack / bohrium / ICLR poster)
- key_contribution: arxiv abs: 'process reward = change in likelihood of producing correct response, corresponding to step-level advantages in RL, measured under prover policy distinct from base policy'
- ineffective_tricks: arxiv abs + sciencestack 总结: weak prover 可改进 strong base 说明 prover-learner 互补；advantage 优于 Q-value 在正文理论部分

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: PRM 训练 + online RL（同一篇论文既讲 verifier 训练，又跑 base policy 的 RL）
- base_model: Gemma 2B / Gemma 9B / Gemma 27B（三种规模均做实验）

## Sources
- https://arxiv.org/abs/2410.08146
- https://proceedings.iclr.cc/paper_files/paper/2025/hash/98711dea460bdefe0e651ca23ec98ba2-Abstract-Conference.html
- https://proceedings.iclr.cc/paper_files/paper/2025/file/98711dea460bdefe0e651ca23ec98ba2-Paper-Conference.pdf
- https://iclr.cc/virtual/2025/poster/30649
- https://openreview.net/forum?id=A6Y7AqlzLW
- https://www.semanticscholar.org/paper/Rewarding-Progress:-Scaling-Automated-Process-for-Setlur-Nagpal/66d9550a51cb493aaeeae72d396b0bdb1ca47fe9
- https://www.sciencestack.ai/paper/2410.08146
- https://www.bohrium.com/en/paper-details/rewarding-progress-scaling-automated-process-verifiers-for-llm-reasoning/1051743025903960150-108614
- https://ars22.github.io/ (Amrith Setlur 主页)
- https://research.google/conferences-and-events/google-at-iclr-2025/
