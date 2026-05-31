# GRPO 变体与改进：哪些后续工作被证明有效 — 深度调研报告

**Run**: `2026-04-15_03_grpo_variants`
**论文总数**: 41
**生成时间**: 2026-04-15

---

## 📚 目录

- [`reinforce-plus-plus`](#reinforce-plus-plus-reinforce-an-efficient-rlhf-algorithm) **REINFORCE++: An Efficient RLHF Algorithm with Robustness to Both Prompt and Reward Models** — 2025, arXiv preprint (2501.03262)
  > 提出 critic-free 的 REINFORCE++ 家族，核心创新是 global advantage normalization（跨整个训练 batch 归一化，而非 GRPO/RLOO 的 per-prompt 分组归一化）。作者…
- [`qwen25-math-prm`](#qwen25-math-prm-the-lessons-of-developing-process-reward) **The Lessons of Developing Process Reward Models in Mathematical Reasoning (Qwen2.5-Math-PRM)** — 2025, arXiv 预印本 2025-01（Qwen Team, Alibaba Group），v2 更新于 2025-06
  > 系统性总结 Math-Shepherd/OmegaPRM 式 MC 估计 PRM 的两大问题：(1) 纯 MC 估计的 label noise 会让 PRM 在 ProcessBench step 级评测上表现极差（MC-hard-trai…
- [`kimi-k1-5`](#kimi-k1-5-kimi-k15-scaling-reinforcement-learnin) **Kimi k1.5: Scaling Reinforcement Learning with LLMs** — 2025, arXiv 2501.12599 (2025-01)
  > 提出 Kimi k1.5 —— 多模态大模型的大规模 RL 训练系统。核心贡献: (1) 推导 long-CoT RL 的 online mirror descent 变体作为策略优化方法，在不使用 MCTS/value function/…
- [`deepseek-r1`](#deepseek-r1-deepseek-r1-incentivizing-reasoning-cap) **DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning** — 2025, Nature (2025) / arXiv 2501.12948
  > 首次开源证明:无需任何 SFT 冷启动,仅用 GRPO + rule-based verifiable rewards 对 base model (DeepSeek-V3-Base, 671B MoE/37B active) 做 pure…
- [`prime`](#prime-process-reinforcement-through-implicit-r) **Process Reinforcement through Implicit Rewards (PRIME)** — 2025, arXiv 预印本 2025-02（Shanghai AI Lab / Tsinghua C3I / UIUC）
  > 提出 PRIME：利用 implicit PRM——基于 DPO 理论，r_φ(y_t) := β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)] 可在仅有 outcome label 情况下训练得到，无需显式 pro…
- [`dapo`](#dapo-dapo-an-open-source-llm-reinforcement-l) **DAPO: An Open-Source LLM Reinforcement Learning System at Scale** — 2025, arXiv 2025 (March) / OpenReview 2a36EMSSTp
  > 提出 DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization)，集成四项关键技术 (Clip-Higher、Dynamic Sampling、Token-Level Pol…
- [`simplerl-zoo`](#simplerl-zoo-simplerl-zoo-investigating-and-taming-z) **SimpleRL-Zoo: Investigating and Taming Zero Reinforcement Learning for Open Base Models in the Wild** — 2025, arXiv 2503.18892 / COLM 2025
  > 首次在 10 个不同家族/尺寸的 base model 上系统复现 DeepSeek-R1-Zero 式的 zero RL 训练，证明该范式的普适性但也指出其脆弱边界：(1) format reward 调整 + query difficu…
- [`dr-grpo`](#dr-grpo-understanding-r1-zero-like-training-a-c) **Understanding R1-Zero-Like Training: A Critical Perspective** — 2025, COLM 2025 / arXiv 2503.20783
  > 系统指出 GRPO 目标函数存在两个优化偏置——(1) response-level length bias 源于按 1/|o_i| 归一化，导致错答越来越长、正确响应偏好变短；(2) question-level difficulty b…
- [`open-reasoner-zero`](#open-reasoner-zero-open-reasoner-zero-an-open-source-appro) **Open-Reasoner-Zero: An Open Source Approach to Scaling Up Reinforcement Learning on the Base Model** — 2025, arXiv 2503.24290 (2025-03) / NeurIPS 2025 (后被接收)
  > 提出 Open-Reasoner-Zero (ORZ) —— 首个完全开源的大规模 reasoning RL 训练配方。核心发现: (1) vanilla PPO + GAE(λ=1,γ=1) + rule-based reward + *…
- [`vapo`](#vapo-vapo-efficient-and-reliable-reinforceme) **VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks** — 2025, arXiv preprint
  > ByteDance Seed 提出 Value-based Augmented PPO (VAPO)，正面回应 critic-free 路线（DAPO/GRPO）并论证 value network 对长链式推理 (long CoT) 仍然有…
- [`seed1-5-thinking`](#seed1-5-thinking-seed15-thinking-advancing-superb-reaso) **Seed1.5-Thinking: Advancing Superb Reasoning Models with Reinforcement Learning** — 2025, arXiv preprint (2025-04)
  > ByteDance Seed 的 200B 总参 / 20B 激活 MoE 推理模型技术报告。首次在同一工业级 pipeline 中同时部署 VAPO（价值函数驱动，actor-critic 框架的 SOTA）与 DAPO（无价值函数，po…
- [`rm-r1`](#rm-r1-rm-r1-reward-modeling-as-reasoning) **RM-R1: Reward Modeling as Reasoning** — 2025, arXiv 2025 (ICLR 2026 接收)
  > 提出 Reasoning Reward Model (ReasRM) 新范式：将 reward modeling 本身建模为 reasoning 任务——给定 query 和两个回答，RM 先生成 Chain-of-Rubrics (自发现…
- [`opo`](#opo-on-policy-rl-with-optimal-reward-baselin) **On-Policy RL with Optimal Reward Baseline** — 2025, arXiv 2505.23585 (v1 2025-05-29, v2 2025-06-04)
  > OPO 指出当前 GRPO 类算法的两个系统性不稳定源头：(1) 为了省 rollout 而使用松弛 on-policy (多步更新同一批样本) → 策略与采样分布漂移，引发 entropy collapse 与 reward hackin…
- [`gspo`](#gspo-group-sequence-policy-optimization) **Group Sequence Policy Optimization** — 2025, arXiv preprint (2507.18071)
  > 指出 GRPO 训练不稳定的根源在于 token-level importance ratio 与 sequence-level reward 的 unit 不匹配——重要性采样理论要求在 behavior 分布上对多个样本求期望以校正权重…
- [`gtpo-grpo-s`](#gtpo-grpo-s-gtpo-and-grpo-s-token-and-sequence-leve) **GTPO and GRPO-S: Token and Sequence-Level Reward Shaping with Policy Entropy** — 2025, arXiv 2508.04349
  > 指出 GRPO/DAPO 的 '粗粒度信用分配' 缺陷 — 同一 response 内所有 token 共享相同的 outcome reward，忽视了推理过程中关键决策点 (高熵 token) 与常规 token 的差异。提出两个 ent…
- [`liteppo`](#liteppo-part-i-tricks-or-traps-a-deep-dive-int) **Part I: Tricks or Traps? A Deep Dive into RL for LLM Reasoning** — 2025, arXiv 2508.08221
  > 系统 ablation GRPO 变体四大设计维度 (Advantage Normalization / Clipping / Masking / Loss Aggregation) 在统一 ROLL 框架下的独立收益，发现多数 trick…
- [`dcpo`](#dcpo-dcpo-dynamic-clipping-policy-optimizati) **DCPO: Dynamic Clipping Policy Optimization** — 2025, arXiv preprint
  > 揭示 GRPO/DAPO 存在严重的零梯度问题（固定 clipping 边界 + 相同 reward 的组内标准化导致大量样本无梯度），提出两项改进：(1) 基于 token 先验概率的动态自适应 clipping (DAC)，对低概率 t…
- [`grpo-lambda`](#grpo-lambda-grpo-λ-credit-assignment-improves-llm-r) **GRPO-λ: Credit Assignment improves LLM Reasoning** — 2025, arXiv preprint (2510.00194)
  > 将经典 RL 的 eligibility trace / λ-return 引入 LLM RL，提供 critic-free 下的长时域 credit assignment。核心创新是一个 **critic-free approximati…
- [`it-takes-two`](#it-takes-two-it-takes-two-your-grpo-is-secretly-dpo) **It Takes Two: Your GRPO Is Secretly DPO** — 2025, arXiv 2510.00977 (v1 2025-10-01, v2 2026-01-30)
  > 从 contrastive learning 视角重新诠释 GRPO：证明 GRPO 的目标函数在 RLVR 二元奖励下本质上是一个 N-vs-M 对比损失的 Monte Carlo 估计，其与 DPO 的 1-vs-1 对比损失共享相同的…
- [`brorl`](#brorl-brorl-scaling-reinforcement-learning-vi) **BroRL: Scaling Reinforcement Learning via Broadened Exploration** — 2025, arXiv preprint (2510.01180)
  > 实证验证 'scaling via rollout breadth' 比 'scaling via training steps' 更有效：把每个 prompt 的 rollout 从常规 16 扩到 **hundreds (512)**，…
- [`asyppo`](#asyppo-asymmetric-proximal-policy-optimization) **Asymmetric Proximal Policy Optimization (AsyPPO): Mini-critics Boost LLM Reasoning** — 2025, arXiv preprint (2510.01656)
  > 正面挑战 'critic-free 已胜' 的主流叙事：提出 Asymmetric PPO (AsyPPO)，用**一组轻量 mini-critics** (各自训练在 disjoint prompt shards) 替代传统单一大 cri…
- [`reinforce-ada`](#reinforce-ada-reinforce-ada-an-adaptive-sampling-fram) **Reinforce-Ada: An Adaptive Sampling Framework under Non-linear RL Objectives** — 2025, arXiv preprint (2510.04996)
  > 提出 Reinforce-Ada — 一个 adaptive sampling 框架：基于 successive elimination 思想在线动态分配推理预算，把更多 rollouts 给难度适中的 prompt（正负样本比接近 1:1…
- [`aspo`](#aspo-aspo-asymmetric-importance-sampling-pol) **ASPO: Asymmetric Importance Sampling Policy Optimization** — 2025, arXiv preprint (2510.06062)
  > 指出 DAPO / GRPO 中存在的 **正优势 token 的 IS ratio mismatch** 问题：在标准 PPO clipping 下，高概率 token 的 ratio ≈ 1 从而正 advantage 更新被抑制，而低…
- [`roll-flash`](#roll-flash-part-ii-roll-flash-accelerating-rlvr) **Part II: ROLL Flash — Accelerating RLVR and Agentic Training with Asynchrony** — 2025, arXiv preprint (2510.11345)
  > LitePPO / Part I: Tricks or Traps 团队的正式 **Part II** — 但侧重**系统级加速**而非算法续篇。核心贡献：(1) **Fine-grained parallelism** — 细粒度并行化…
- [`r3`](#r3-stabilizing-moe-reinforcement-learning-b) **Stabilizing MoE Reinforcement Learning by Aligning Training and Inference Routers** — 2025, arXiv preprint (2025-10) — 同步提交 OpenReview 6LORvHYkV3
  > 提出 Rollout Routing Replay (R3)：从推理引擎记录 MoE 专家路由决策，在训练前向过程中强制重放相同路由，从源头消除 MoE 模型在 RL 训练中 training-inference router 不一致问题。…
- [`tongyi-deepresearch`](#tongyi-deepresearch-tongyi-deepresearch-technical-report) **Tongyi DeepResearch Technical Report** — 2025, arXiv 2025 (October)
  > Tongyi DeepResearch 提出首个端到端开源 deep research agent 训练范式：(1) 把 agent 训练拆为 mid-training (Agentic CPT) + post-training (cold…
- [`sspo`](#sspo-sspo-subsentence-level-policy-optimizat) **SSPO: Subsentence-level Policy Optimization** — 2025, arXiv preprint (2511.04256)
  > 填补 GRPO (token-level) 与 GSPO (sequence-level) 之间的空缺粒度：提出 **subsentence-level importance ratio**，每个子句内的 token 共享一个 IS wei…
- [`revisiting-entropy`](#revisiting-entropy-revisiting-entropy-in-reinforcement-lear) **Revisiting Entropy in Reinforcement Learning for Large Reasoning Models** — 2025, arXiv preprint (2511.05993)
  > 系统分析 RLVR 训练中的 entropy collapse 现象，识别三大影响因素：(1) **Clipping thresholds** — clipping 上下限如何影响 entropy 动态；(2) **Off-policy u…
- [`sapo`](#sapo-soft-adaptive-policy-optimization) **Soft Adaptive Policy Optimization** — 2025, arXiv 2025
  > 提出 Soft Adaptive Policy Optimization (SAPO)：用温度控制的平滑 sigmoid 门控 f_{i,t}(x) = (4/τ) · σ(τ(x-1)) 替代 GRPO 的 token-level har…
- [`deepseekmath-v2`](#deepseekmath-v2-deepseekmath-v2-towards-self-verifiable) **DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning** — 2025, arXiv preprint (2025-11)
  > DeepSeekMath 原团队（GRPO 起源团队）对自己 GRPO 路线的 v2 答卷。核心创新：将“静态规则奖励（final answer rule-based）”升级为“动态可验证奖励（LLM verifier + meta-ver…
- [`stabilizing-rl`](#stabilizing-rl-stabilizing-reinforcement-learning-with) **Stabilizing Reinforcement Learning with LLMs: Formulation and Practices** — 2025, arXiv preprint (2025-12)
  > 从一阶近似角度重新推导 token-level surrogate 对 sequence-level reward 的合理性条件：该近似仅在 training-inference discrepancy 和 policy staleness…
- [`deepseek-v3-2`](#deepseek-v3-2-deepseek-v32-pushing-the-frontier-of-o) **DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models** — 2025, arXiv 2025 (December)
  > DeepSeek-V3.2 提出三大突破：(1) DeepSeek Sparse Attention (DSA) 把核心 attention 复杂度从 O(L²) 降到 O(Lk) (k=2048)，长上下文推理大幅提速且性能与 V3.1-…
- [`math-shepherd`](#math-shepherd-math-shepherd-verify-and-reinforce-llms) **Math-Shepherd: Verify and Reinforce LLMs Step-by-step without Human Annotations** — 2024, ACL 2024 (Long Papers)
  > 提出 Math-Shepherd: 首个无需人工标注即可训练的 process reward model (PRM)。核心思想是利用 Monte Carlo rollout 自动生成步骤正确性标签 —— 对每一步用 completer 模型…
- [`deepseekmath`](#deepseekmath-deepseekmath-pushing-the-limits-of-math) **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models** — 2024, arXiv preprint (2024)
  > 提出 Group Relative Policy Optimization (GRPO)：PPO 的一种 critic-free 变体,通过在同一 prompt 下采样 G 个输出,用组内均值-方差对 reward 做归一化作为 basel…
- [`rloo`](#rloo-back-to-basics-revisiting-reinforce-sty) **Back to Basics: Revisiting REINFORCE-Style Optimization for Learning from Human Feedback in LLMs** — 2024, ACL 2024 (Long Papers)
  > 论证 PPO 中的诸多组件 (value function、GAE、clipping 等) 在 RLHF 场景下并非必要; 提出 RLOO (REINFORCE Leave-One-Out), 使用 k 个同 prompt 采样中去除当前样…
- [`rto`](#rto-dpo-meets-ppo-reinforced-token-optimiza) **DPO Meets PPO: Reinforced Token Optimization for RLHF** — 2024, ICML 2025 (Spotlight); arXiv 2404.18922 (v1 2024-04-29, v4 2025-05-21)
  > 首次把 RLHF 建模为 token-level MDP 而非 contextual bandit,理论证明 DPO 最优解隐式给出了 token-wise reward r_φ(s_t,a_t)=β·log(π_DPO(a_t|s_t)/…
- [`omegaprm`](#omegaprm-improve-mathematical-reasoning-in-langua) **Improve Mathematical Reasoning in Language Models by Automated Process Supervision (OmegaPRM)** — 2024, arXiv 预印本 2024-06（Google DeepMind / Google Research），v2 更新于 2024-12
  > 提出 OmegaPRM：一种基于 divide-and-conquer MCTS 的自动 process supervision 数据收集算法。核心创新有三：(1) 用二分搜索在 CoT 上快速定位第一个错误 step，把原本 O(kM)…
- [`vineppo`](#vineppo-vineppo-unlocking-rl-potential-for-llm) **VinePPO: Unlocking RL Potential For LLM Reasoning Through Refined Credit Assignment** — 2024, ICML 2025 (arXiv 预印本 2024-10)
  > 系统实证 PPO 中 value network 在多步推理任务上的信用分配能力显著弱，甚至与随机 baseline 接近（在识别正确 vs 错误 reasoning step 上表现近 chance level）。提出 VinePPO——…
- [`ma-rlhf`](#ma-rlhf-ma-rlhf-reinforcement-learning-from-hum) **MA-RLHF: Reinforcement Learning from Human Feedback with Macro Actions** — 2024, ICLR 2025 (accepted as conference paper); arXiv 2410.02743 (v1 2024-10-03, v2 2025-02-14)
  > 把 RLHF 的 action 粒度从单 token 提升到 macro action (token 块),形成 Semi-MDP 框架: 每个 macro action 作为一次决策,使 reward 到 action 的时间距离显著缩短…
- [`pav`](#pav-rewarding-progress-scaling-automated-pr) **Rewarding Progress: Scaling Automated Process Verifiers for LLM Reasoning** — 2024, ICLR 2025
  > 首次从 RL 理论给 process reward 一个形式化定义：'过程奖励 = 在一个 prover 策略下的 step-level advantage'，即 step 前后对未来成功率的改变量。据此训练 Process Advanta…
- [`implicit-prm`](#implicit-prm-free-process-rewards-without-process-lab) **Free Process Rewards without Process Labels** — 2024, ICML 2025
  > 提出 Implicit PRM：证明只用 response 级 outcome label 训练的 ORM，只要将 reward 参数化为 log π_φ/π_ref，即可在 token 级天然得到 process reward，无需任何…

---

<a id="reinforce-plus-plus-reinforce-an-efficient-rlhf-algorithm"></a>
## REINFORCE++: An Efficient RLHF Algorithm with Robustness to Both Prompt and Reward Models
**2025** · arXiv preprint (2501.03262) · OpenRLHF 核心作者 (Jian Hu 为 OpenRLHF 项目发起人；论文正文未给出机构隶属，作者使用个人邮箱)

> 提出 critic-free 的 REINFORCE++ 家族，核心创新是 global advantage normalization（跨整个训练 batch 归一化，而非 GRPO/RLOO 的 per-prompt 分组归一化）。作者论证 group-level 归一化是有偏估计且容易在单 prompt 上过拟合/reward hacking，而 batch-level 归一化在 batch size 足够大时为无偏估计，从而提升训练稳定性与对 prompt 集/奖励模型的鲁棒性。同时提供 REINFORCE++（k≥1，单样本也适用）与 REINFORCE++ w/ baseline（k>1，结合 group mean baseline 后再做 batch 归一化）两个变体，覆盖通用 RLHF 与长 CoT 推理两类场景。

### 📄 论文基本信息
- **title** _论文完整标题_: REINFORCE++: An Efficient RLHF Algorithm with Robustness to Both Prompt and Reward Models
- **authors** _作者列表_: Jian Hu、Jason Klein Liu、Haotian Xu、Wei Shen
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2501.03262)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2501.03262
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2501.03262
- **code_repo** _官方代码仓库链接_: https://github.com/OpenRLHF/OpenRLHF

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: critic-free (REINFORCE 系变体，对齐 GRPO/RLOO 类 critic-free 基线)
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 critic-free 的 REINFORCE++ 家族，核心创新是 global advantage normalization（跨整个训练 batch 归一化，而非 GRPO/RLOO 的 per-prompt 分组归一化）。作者论证 group-level 归一化是有偏估计且容易在单 prompt 上过拟合/reward hacking，而 batch-level 归一化在 batch size 足够大时为无偏估计，从而提升训练稳定性与对 prompt 集/奖励模型的鲁棒性。同时提供 REINFORCE++（k≥1，单样本也适用）与 REINFORCE++ w/ baseline（k>1，结合 group mean baseline 后再做 batch 归一化）两个变体，覆盖通用 RLHF 与长 CoT 推理两类场景。
- **research_question** _论文试图回答的核心问题_: 能否在去除 critic 网络的前提下，通过把优势归一化从 per-prompt (局部) 升级为 per-batch (全局)，获得比 GRPO/RLOO 更稳定、对奖励模型和 prompt 分布更鲁棒的 RLHF 算法，同时计算开销显著低于 PPO？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: advantage_normalization、critic、kl_regularization

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLHF（同时覆盖 Bradley-Terry 人类偏好 reward model 的通用对齐，与 rule-based verifiable reward 的长 CoT 数学推理）
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> REINFORCE++ 在 PPO 风格的 clipped surrogate loss 上去除 critic 网络，用 batch-level 归一化后的 return 作为 baseline。对每个 token 位置 t，先按 token 级 KL 惩罚对 outcome reward 做折扣构造 per-token return，然后对整个训练 batch 的 (prompt, token) 对做 z-score 归一化得到 advantage：A_norm = (A - mean_batch(A)) / std_batch(A)。REINFORCE++ 支持 k≥1 采样（包括 k=1 纯 REINFORCE 情形）；REINFORCE++ w/ baseline 变体在 k>1 时先减去 group-level 均值再做 batch-level 归一化，兼顾局部方差消除与全局无偏。相对 GRPO 的核心区别在于把 per-prompt (mean-std) 归一化换成 per-batch z-score，避免了因 group 内样本过少导致的估计偏差与过拟合。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: REINFORCE (+ PPO clipped surrogate)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> REINFORCE baseline + global batch z-score normalization。REINFORCE++（k≥1）：A_{q,t} = r(o_{1:T}, q) - β·Σ_{i=t}^T KL(i)，然后 A_norm = (A - mean_batch) / std_batch。REINFORCE++ w/ baseline（k>1）：先做 group-level mean 减除 Adv_{q,t} = R_{q,t} - mean_group(R_{q,t})，再做 batch-level 归一化 Adv_norm = (Adv - mean_batch) / std_batch。关键是归一化基准为整个 batch 而非单一 prompt 的 group。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric（沿用 PPO 对称 clip：min(s_t(θ)·A_t, clip(s_t(θ), 1-ε, 1+ε)·A_t)，其中 s_t(θ) = π_θ(o_t|q,o_<t)/π_θ_old(o_t|q,o_<t)）
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean（对 batch 内所有 token 做平均，与 PPO 一致，非 GRPO 的 per-sequence-then-mean）
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: KL in reward（token-level KL 作为惩罚项按步累加进 return：KL(t) = log(π_θ^RL(o_t)/π^SFT(o_t))，β=0.001，ΣKL 直接从 outcome reward 中扣除），而非作为独立 loss 项
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla group。REINFORCE++ 支持 k≥1（可退化为 k=1 的单样本采样）；REINFORCE++ w/ baseline 要求 k>1（实验默认 k=8 多响应采样），但未引入 DAPO 式 dynamic sampling 或 difficulty filtering
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no（显式去除 critic 网络，由 batch-normalized return 直接充当隐式 baseline，是 critic-free 的核心设计）
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: mixed：通用 RLHF 场景使用 Bradley-Terry outcome reward model（训练于 ~700K 人类偏好对）；长 CoT / 数学场景使用 rule-based verifiable reward（MATH/AIME/AMC/Logic-RL 等任务的答案正确性）
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none（未引入显式 entropy term，也未使用 clip-higher）

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Llama-3-8B（SFT 初始化，通用 RLHF 实验）; Qwen2.5-7B / Qwen2.5-Math-7B-Base（数学与长 CoT 实验）
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:

> 通用 RLHF: Chat-Arena-Hard, GSM8K, MATH, HumanEval, MBPP；长 CoT / 推理: AIME-24, AIME-25, AMC-23, MATH-500, Logic-RL Knights-and-Knaves；主要跨 in-distribution 与 OOD 两类评测集进行对比。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> OOD 平均 +1.99pp（85.45% vs 83.46%，Table 2）；AIME-24 Pass@8 +2.08pp（21.04 vs 18.96，Table 4）；Logic-RL Knights-and-Knaves +6.4pp（62.1 vs 55.7，Figure 4）。最具代表性的是过拟合对比：GRPO 在小数据上训练集 95% 但测试集直接塌到 0%，REINFORCE++ 训练 71%/测试 2.5%（Table 3），显示 group-level normalization 的严重泛化损失。相对 PPO 的差异：性能持平但训练时间显著降低（v1 报 42h vs 60h，约 1.4× 加速，来源于去除 critic 的前向/反向开销）。
- **baselines** _对比的 baseline 方法_: PPO (with critic)、GRPO、RLOO、REINFORCE (vanilla)

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> reward hacking / overfitting on narrow prompt distribution（group-level normalization 的核心缺陷）；training crash（通过 clip + batch 归一化消除 outlier advantage 引发的 gradient 爆炸）；KL divergence 爆炸（GRPO 在 Figure 2 中出现 KL 急剧上升伴随 reward 快速上涨的典型 reward hacking 信号，REINFORCE++ 曲线平缓）
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- batch-level z-score advantage normalization（核心创新，替代 GRPO 的 group mean-std）
- PPO 风格对称 clipping 保留（s_t(θ) 的 1±ε 截断）
- token-level KL 作为 reward 惩罚而非独立 loss 项（β=0.001）
- 去除 critic 网络（用 batch baseline 替代）
- REINFORCE++ w/ baseline 变体在 k>1 时先做 group mean 减除再做 batch 归一化（两级 baseline）
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- advantage normalization 的粒度（group-level vs batch-level 对比 GRPO/RLOO）
- 两个变体的差异（REINFORCE++ vs REINFORCE++ w/ baseline 在 k=1 和 k>1 设定下）
- reward 类型（Bradley-Terry RM vs rule-based verifiable reward）
- OOD 泛化（通过在较小 prompt 集上训练观测 GRPO 崩塌）
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes（集成进 OpenRLHF 官方框架；README 中明确列出 REINFORCE++ 为支持算法之一）

### 📌 关键字段证据
- **title**: arXiv abs page v7 (最新版本标题)
- **authors**: arXiv abs page v7 author list
- **key_contribution**: arXiv v5 HTML §1 Introduction + v7 abstract
- **advantage_computation**: arXiv v5 HTML §3 Method, Eqs. 8-10（global normalization 公式）
- **importance_ratio_level**: arXiv v5 HTML §3, s_t(θ) 公式为 token-level ratio
- **clip_strategy**: arXiv v5 HTML §3, Eq. 1 PPO clipping objective
- **kl_handling**: arXiv v5 HTML §3, KL(t) 公式，β=0.001，KL 累加进 return
- **critic_used**: arXiv v5 HTML §3 明确移除 critic
- **sampling_strategy**: arXiv v5 HTML §3 variant 设计：k=1 for REINFORCE++, k>1 for baseline 变体（默认 k=8）
- **headline_metric**: arXiv v5 HTML Tables 1/2/3/4, Figures 2/3/4 (OOD avg, AIME 过拟合对比, 数学 Pass@8)
- **vs_grpo_delta**: arXiv v5 HTML Table 2 (OOD +1.99pp), Table 4 (AIME +2.08pp), Figure 4 (Logic-RL +6.4pp), Table 3 (generalization gap)
- **compute_cost**: arXiv v1 HTML Table 2, 训练时间 42h vs PPO 60h
- **stability_issue_addressed**: arXiv v5 HTML Figure 2 显示 GRPO KL 爆炸、REINFORCE++ 曲线平缓
- **code_repo**: arXiv v5 footer + OpenRLHF README

### 🔗 参考来源
- <https://arxiv.org/abs/2501.03262>
- <https://arxiv.org/abs/2501.03262v7>
- <https://arxiv.org/html/2501.03262v1>
- <https://arxiv.org/html/2501.03262v5>
- <https://arxiv.org/pdf/2501.03262>
- <https://github.com/OpenRLHF/OpenRLHF>
- <https://huggingface.co/papers/2501.03262>

---

<a id="qwen25-math-prm-the-lessons-of-developing-process-reward"></a>
## The Lessons of Developing Process Reward Models in Mathematical Reasoning (Qwen2.5-Math-PRM)
**2025** · arXiv 预印本 2025-01（Qwen Team, Alibaba Group），v2 更新于 2025-06 · Qwen Team / Alibaba Group（Junyang Lin、Bowen Yu、Dayiheng Liu 为 Qwen 核心，Chujie Zheng 来自 Tsinghua 与 Qwen 合作；官方 Qwen2.5-Math-PRM 发布的论文）

> 系统性总结 Math-Shepherd/OmegaPRM 式 MC 估计 PRM 的两大问题：(1) 纯 MC 估计的 label noise 会让 PRM 在 ProcessBench step 级评测上表现极差（MC-hard-trained PRM 在 MATH 的 step error 识别 F1 仅约 35.2% vs 人工标注训练的 48.0%）；(2) BoN 评测本身有三类偏差（policy 答案对但推理错、PRM 对 flawed process 的宽容、score shift 到 final step）会掩盖 PRM 的真实能力。提出两阶段清洗：MC 估计 + LLM-as-judge 共识过滤（retain instances where MC and LLM-judge agree on first error step），仅保留约 40% 数据即可匹敌纯 LLM-judge 训练质量。发布 Qwen2.5-Math-PRM-7B / 72B，在 ProcessBench 平均 F1 达 73.5% / 78.3%，大幅领先 Math-Shepherd-PRM-7B (28.9%) 和 Skywork-PRM-7B (42.1%)；在 BoN @ 8 的 Qwen2.5-Math-7B-Instruct policy 上 7 benchmark 平均 67.6% / 69.3%，均超过 maj@8 (66.2%)。

### 📄 论文基本信息
- **title** _论文完整标题_: The Lessons of Developing Process Reward Models in Mathematical Reasoning (Qwen2.5-Math-PRM)
- **authors** _作者列表_:
- Zhenru Zhang
- Chujie Zheng
- Yangzhen Wu
- Beichen Zhang
- Runji Lin
- Bowen Yu
- Dayiheng Liu
- Jingren Zhou
- Junyang Lin
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 预印本 2025-01（Qwen Team, Alibaba Group），v2 更新于 2025-06
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2501.07301
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2501.07301
- **code_repo** _官方代码仓库链接_:

> https://github.com/QwenLM/ProcessBench（Qwen Team 的 ProcessBench 评测代码与数据；PRM 本身通过 HuggingFace 发布）；模型权重 https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B 与 https://huggingface.co/Qwen/Qwen2.5-Math-PRM-72B
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Qwen Team / Alibaba Group（Junyang Lin、Bowen Yu、Dayiheng Liu 为 Qwen 核心，Chujie Zheng 来自 Tsinghua 与 Qwen 合作；官方 Qwen2.5-Math-PRM 发布的论文）

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: PRM 训练实践负面总结 / PRM 最佳实践指南——不提出 GRPO 变体，而是揭示 Math-Shepherd/OmegaPRM 式 MC 估计 PRM 的系统性 label noise，并给出数据清洗与评测方法
- **key_contribution** _核心贡献（1-3 句话）_:

> 系统性总结 Math-Shepherd/OmegaPRM 式 MC 估计 PRM 的两大问题：(1) 纯 MC 估计的 label noise 会让 PRM 在 ProcessBench step 级评测上表现极差（MC-hard-trained PRM 在 MATH 的 step error 识别 F1 仅约 35.2% vs 人工标注训练的 48.0%）；(2) BoN 评测本身有三类偏差（policy 答案对但推理错、PRM 对 flawed process 的宽容、score shift 到 final step）会掩盖 PRM 的真实能力。提出两阶段清洗：MC 估计 + LLM-as-judge 共识过滤（retain instances where MC and LLM-judge agree on first error step），仅保留约 40% 数据即可匹敌纯 LLM-judge 训练质量。发布 Qwen2.5-Math-PRM-7B / 72B，在 ProcessBench 平均 F1 达 73.5% / 78.3%，大幅领先 Math-Shepherd-PRM-7B (28.9%) 和 Skywork-PRM-7B (42.1%)；在 BoN @ 8 的 Qwen2.5-Math-7B-Instruct policy 上 7 benchmark 平均 67.6% / 69.3%，均超过 maj@8 (66.2%)。
- **research_question** _论文试图回答的核心问题_:

> 为什么 Math-Shepherd 和 OmegaPRM 式 MC 估计训练的 PRM 在 BoN 评测中看似有效，但在真正的 step-level error identification 上表现糟糕？根源是什么（completer model 的 bias），如何修复？BoN 评测指标本身是否可靠？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_:

> supervised PRM training（纯监督学习）——不是 RL 训练论文，但对所有使用 PRM 的 RL/rerank 工作都是重要 correction。policy 是冻结的 Qwen2.5-Math-7B-Instruct，PRM 独立训练后用于 inference 期 BoN 选择
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 围绕两大贡献展开：(1) 数据构造——用 Qwen2.5-Math-{7B/72B}-Instruct 作为 policy 对约 500K queries 各生成 6-8 条 diverse responses，对每条 solution 分别做 MC 估计（每个 step 后的 completion 是否能到正确答案）和 LLM-as-judge 步骤判分（用 Qwen2.5-72B-Instruct 作 critic）；consensus filtering 只保留'MC 和 LLM-judge 都一致认为同一 step 是首个错误'的样本，约 40% 数据通过筛选。实验显示 MC-only 训练的 PRM 在 ProcessBench 上几近崩溃（MATH F1 35.2%），加入 consensus filtering 后恢复到与纯 LLM-judge 相当水平，且数据效率更高。(2) PRM 架构——从 Qwen2.5-Math-{7B/72B}-Instruct 初始化，把 LM head 替换为 scalar-value head（2 层 linear），在每个 step 的最后一个 token 上做 cross-entropy 训练。使用 hard label（MC 值为 0 视为 negative，MC 值 > 0 即只要有一次 completion 到正确答案就算 positive），因为 consensus filtering 后 hard label 与 soft label 的差距被放大，hard label 更优。(3) 评测——除了 BoN @ 8 的 response-level 指标，还强调 ProcessBench 的 step-level F1（识别首个错误 step）；论文证明只看 BoN 会掩盖 PRM 的 process 验证能力缺失，因为：(i) policy 有时候答案对但过程错 (GSM8K 7 case, MATH 94 case, OlympiadBench 161 case)，(ii) PRM 对 flawed process 过于宽容，(iii) PRM 的 minimum step-score 集中在 final answer step，说明它学的是 outcome 而非 process。(4) 评分策略依数据构造方式而定：MC-estimation 训练的 PRM 用'最后一个 step 的 score'最优（MC 估计代表未来概率，forward-looking），而 LLM-judge 或人工标注训练的 PRM 用 product/minimum 聚合最优。(5) 消融证明：纯 LLM-judge 训练 > 纯 MC 训练，consensus filtering 用约 40% 数据达到与纯 LLM-judge 训练相当的 ProcessBench F1，对 BoN 也有提升。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: other——PRM 监督训练，不属于 RL policy optimization 算法族

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: 不适用——不做 policy optimization
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: 不适用
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: none
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-step cross-entropy——PRM 训练用 cross-entropy loss 在每个 step 的最后一个 token（由 <extra_0> 特殊 token 标记）上做二元分类。hard label 模式下每个 step 是 0/1
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: no KL——不做 policy update
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: 500K queries × 6-8 responses/query via Qwen2.5-Math-Instruct 系列；经过 consensus filtering 后约 40% 数据留存。每个 step 由 Qwen2.5-Math-Instruct 自带的 <step> 分隔符切分
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no——PRM 本身是 reward predictor，但不用作 value network
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> cleaned PRM (consensus filtering between MC estimation + LLM-as-judge)——训练数据由 MC 估计 + Qwen2.5-72B-Instruct 的 LLM-as-judge 共识过滤产生，只保留两者对首个错误 step 位置一致的样本。这是 PRM 训练数据的构造方法，非 RL reward
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_:

> Qwen2.5-Math-7B-Instruct 和 Qwen2.5-Math-72B-Instruct 作为 PRM backbone（PRM 从 Instruct 初始化，替换 LM head 为 scalar-value head）；policy 用 Qwen2.5-Math-7B-Instruct；LLM-as-judge 用 Qwen2.5-72B-Instruct
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:

> 双轨评测：(1) ProcessBench (step-level error identification, F1)：GSM8K / MATH / OlympiadBench / OmniMATH 四个 subset + Avg F1；(2) Best-of-8 (response-level BoN with Qwen2.5-Math-7B-Instruct as policy)：GSM8K, MATH, Minerva Math, GaoKao 2023 En, OlympiadBench, College Math, MMLU STEM 七项数学 benchmark + Average
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> 【ProcessBench Avg F1】Qwen2.5-Math-PRM-7B: GSM8K 72.0 / MATH 68.0 / OlympiadBench 55.7 / OmniMATH 55.2，平均 F1 73.5（论文正文汇总口径 [uncertain: 此处平均数 73.5 与四项均值 62.7 不一致，可能是不同口径，需正文确认]）；Qwen2.5-Math-PRM-72B: GSM8K 78.7 / MATH 74.2 / OlympiadBench 67.9 / OmniMATH 64.8，平均 F1 78.3。对比基线：Math-Shepherd-PRM-7B (GSM8K 46.4, MATH 18.9, OlympiadBench 7.4, OmniMATH 4.0, Avg F1 28.9)、Skywork-PRM-7B (Avg F1 42.1)、Qwen2.5-Math-7B-PRM800K (Avg F1 56.5)。【BoN @ 8 Qwen2.5-Math-7B-Instruct policy】Qwen2.5-Math-PRM-7B: GSM8K 97.1 / MATH 88.0 / Minerva Math 42.6 / GaoKao 2023 En 74.5 / OlympiadBench 47.6 / College Math 48.7 / MMLU STEM 74.5，Average 67.6；Qwen2.5-Math-PRM-72B: GSM8K 97.6 / MATH 88.7 / Minerva 46.0 / GaoKao 74.3 / Olympiad 48.1 / College 49.3 / MMLU STEM 81.1，Average 69.3；基线 maj@8 66.2；pass@8 74.7
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 不适用——非 GRPO 变体。PRM 对比：Qwen2.5-Math-PRM-7B vs Math-Shepherd-PRM-7B 在 ProcessBench MATH F1 上 68.0 vs 18.9（+49.1 点），在 OlympiadBench F1 上 55.7 vs 7.4（+48.3 点），差距极大；vs Skywork-PRM-7B 在 BoN @ 8 上全面领先。vs Qwen2.5-Math-7B-PRM800K（人工标注训练的对照组）：Avg F1 73.5 vs 56.5，说明即使人工标注的 PRM800K 也弱于 consensus filtering 方法。vs maj@8（无 PRM）：Qwen2.5-Math-PRM-7B 在 7 benchmark 平均 +1.4 点
- **baselines** _对比的 baseline 方法_:
- Math-Shepherd-PRM-7B（纯 per-step MC 估计训练的 PRM，代表 OmegaPRM 式 MC 估计方法的前身）
- Skywork-PRM-1.5B / Skywork-PRM-7B（Skywork 发布的开源 PRM）
- Llama3.1-8B-PRM-Mistral-Data / -DeepSeek-Data（RLHFlow 家族 PRM）
- Qwen2.5-Math-7B-PRM800K（自己用 PRM800K 人工标注数据训练的对照组）
- Qwen2.5-Math-PRM-MC-hard / -MC-soft（消融对比：纯 MC 数据 + hard/soft label 训练）
- Qwen2.5-Math-RM-72B（outcome reward model baseline）
- maj@8 / pass@8（无 PRM 的 self-consistency 下界与上界）
- EurusPRM-Stage1（PRIME 发布的 PRM，用于比较最小分数位置分布）
- **training_steps** _总训练 step 数 / token 数 / sample 数_:

> 500K queries × 6-8 responses ≈ 3-4M raw steps；consensus filtering 后约 40% 保留 ≈ 1.2-1.6M process-labeled steps [uncertain: 精确数字需正文核对]。具体 epoch/step/batch size 未在摘要层级披露

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> reward hacking（indirect）——不是 RL 训练稳定性，而是 PRM 本身作为 reward signal 的质量问题。揭示了纯 MC 估计 PRM 的系统性偏差：(1) label noise — 正确 step 被错误标记（completer 偶然失败），错误 step 被正确标记（completer 偶然恢复）；(2) BoN 评测偏差让这些问题被掩盖；(3) process → outcome score shift — PRM 学成只看最后一步。消除这些偏差对所有使用 PRM 的下游 RL/RLHF 工作是系统性修正
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Consensus filtering：只保留 MC 估计 和 LLM-as-judge 对首个错误 step 位置一致的样本，约 40% 数据通过。用 40% 数据达到纯 LLM-judge 数据的 ProcessBench F1，显著超越纯 MC 估计
- 使用 Qwen2.5-72B-Instruct 作为 LLM-as-judge critic（同系列强模型做 judge）
- Hard label + consensus filtering 组合：'optimal results are achieved when treating MC estimation values of 0 as negative labels and training with hard labels'（consensus filtering 后 hard label 显著优于 soft label，而未过滤时两者差不多）
- 从 Qwen2.5-Math-{7B/72B}-Instruct 初始化 PRM、替换 LM head 为 scalar-value head（2 层 linear），在每个 step 的最后一个 token 上做 cross-entropy
- step 分隔用特殊 token <extra_0> 显式标记
- 评测时同时报告 response-level (BoN @ 8) 和 step-level (ProcessBench F1) 指标，避免 BoN 单一指标引导的优化偏差
- PRM 评分聚合策略匹配数据构造方式：MC 训练用 'last step score'，LLM-judge/人工标注训练用 'product' 或 'minimum'（因为 MC 是 forward-looking 的未来概率，其他是确定性 step correctness）
- 约 500K queries × 6-8 responses/query 的数据 scale 是关键 — 小 scale MC 数据不足以支撑高质量 PRM
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 纯 Math-Shepherd 式 per-step MC 估计训练：完全被 ProcessBench 揭穿，MATH F1 仅 18.9% vs consensus filtering 68.0%，OlympiadBench F1 仅 7.4% vs 55.7%——Math-Shepherd 训练的 PRM 在真正的 step error 识别上几乎失效
- 纯 OmegaPRM 式 MCTS-MC（同属 MC estimation 家族）：论文 Table 1 的 'Omega PRM (7B)' 行在 ProcessBench 上 GSM8K F1 仅 0.31、MATH F1 0.295、OlympiadBench F1 0.079——第三方 EDU-PRM (arXiv 2503.22233) 复现的数据显示 OmegaPRM 同样受 MC 估计 label noise 之害 [uncertain: Qwen 原论文是否直接对比 OmegaPRM 需确认]
- 单独使用 BoN 作为 PRM 评测指标：三类偏差（policy 答案对但过程错 / PRM 对 flawed process 宽容 / score shift 到 final step）会严重夸大 PRM 的真实能力，应与 step-level 指标（ProcessBench）联合评估
- PRM 纯粹 fit BoN 优化目标：会导致 PRM 从 process reward 漂移成 outcome reward，EurusPRM-Stage1 的 >40% 最小分数集中在最后一步即是此现象
- Soft label（MC 连续值）训练：在 consensus filtering 后 hard label 显著更优（filtering 前两者相当），因为 soft label 把 MC 估计的噪声直接带入训练信号
- 把 MC value > 0 但 < 1 的 step 视为 positive 的不同 threshold：最优是把 MC=0 视为 negative、MC>0 视为 positive（hard label），任何其他 threshold 都更差
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- 数据构造方法：纯 MC 估计 / 纯 LLM-as-judge / consensus filtering / PRM800K 人工标注 四种
- Label 类型：soft label (MC continuous) vs hard label (binary 0/1 based on MC=0 threshold)，filtering 前后分别对比
- MC=0 threshold vs 其他 cut-offs
- 评分聚合策略：product / minimum / last step score 三种
- Policy model scale: Qwen2.5-Math-7B-Instruct 作为 BoN policy；PRM scale: 7B vs 72B
- 评测指标：response-level (BoN @ 8) vs step-level (ProcessBench F1)
- 训练数据量（消融 data scale）
- 基线 PRMs: Math-Shepherd / Skywork / Llama3.1-PRM / PRM800K / EurusPRM-Stage1
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> partial——Qwen2.5-Math-PRM-7B 和 72B 的模型权重在 HuggingFace 开源（Qwen/Qwen2.5-Math-PRM-7B、Qwen/Qwen2.5-Math-PRM-72B，BF16）；ProcessBench 评测代码与数据在 github.com/QwenLM/ProcessBench 开源。训练脚本、consensus filtering 的具体数据 pipeline、500K queries 的原始数据未开源。可下载 PRM 权重直接使用，但不能从零复现完整训练过程
- **follow_up_citation_count** _被后续 GRPO 变体论文引用的次数（relative impact indicator）_:

> 作为 2025 年初 PRM 实践经验总结，对后续所有使用 PRM 做 rerank 或 RL 奖励的工作都是重要参考；被 PRIME v2、Beyond Correctness、rStar-Math 后续工作、PRM 综述等广泛引用；Qwen2.5-Math-PRM-7B/72B 本身作为 HuggingFace 下载量高的开源 PRM 之一（[uncertain: 具体引用数与下载量]）

### 📌 关键字段证据
- **key_contribution**: arXiv 2501.07301 Abstract + Introduction + Section 2：Math-Shepherd MC 估计问题 + consensus filtering 40% retain + ProcessBench/BoN 两项 SOTA
- **method_summary**: arXiv 2501.07301 Section 2 (consensus filtering) + Section 3 (PRM architecture)：Qwen2.5-Math-Instruct 初始化 + scalar-value head + cross-entropy + 500K queries
- **headline_metric**: HuggingFace papers/2501.07301 页面汇总表：【ProcessBench F1】7B: GSM8K 72.0 / MATH 68.0 / Olympiad 55.7 / OmniMATH 55.2 / Avg 73.5；72B: 78.7 / 74.2 / 67.9 / 64.8 / Avg 78.3；Math-Shepherd-PRM-7B Avg 28.9；Skywork-PRM-7B Avg 42.1；PRM800K 56.5。【BoN @ 8】7B Avg 67.6；72B Avg 69.3；maj@8 66.2；pass@8 74.7
- **effective_tricks**: arXiv 2501.07301 Section 2 + Figure 2 (filtering retain ~40%)；Section 3 scoring strategy（last step 对 MC 最优，product/min 对 LLM-judge 最优）；consensus filtering + hard label + MC=0 threshold 组合最优
- **ineffective_tricks**: arXiv 2501.07301 Section 4 Biases in BoN evaluation (三类偏差) + Table 2 (MC-hard 在 MATH step F1 35.2% vs human 48.0%, OlympiadBench 13.2% vs 35.7%)；OmegaPRM 对比数据来自 arXiv 2503.22233 Table 1 (EDU-PRM 复现) - GSM8K 0.31 / MATH 0.295 / Olympiad 0.079
- **reward_source**: Section 2: MC + LLM-as-judge consensus filtering
- **baselines**: HuggingFace 页面汇总表明确列出 Math-Shepherd-PRM-7B / Skywork-PRM-7B / PRM800K 作为 ProcessBench 对比基线
- **reproducibility**: huggingface.co/Qwen/Qwen2.5-Math-PRM-7B (BF16 weights) + huggingface.co/Qwen/Qwen2.5-Math-PRM-72B + github.com/QwenLM/ProcessBench
- **stability_issue_addressed**: Section 4 Biases in BoN: 三类偏差（policy answer right / process wrong、PRM tolerance、score shift to final step）+ EurusPRM-Stage1 >40% min scores at final step 的 evidence
- **benchmark_suite**: Section 5 Evaluation：ProcessBench (step) + BoN 7 benchmark (response)

### 🔗 参考来源
- <https://arxiv.org/abs/2501.07301>
- <https://arxiv.org/pdf/2501.07301>
- <https://huggingface.co/papers/2501.07301>
- <https://qwenlm.github.io/blog/qwen2.5-math-prm/>
- <https://huggingface.co/Qwen/Qwen2.5-Math-PRM-7B>
- <https://huggingface.co/Qwen/Qwen2.5-Math-PRM-72B>
- <https://github.com/QwenLM/ProcessBench>
- <https://arxiv.org/abs/2412.06559>
- <https://arxiv.org/html/2503.22233>
- <https://openreview.net/forum?id=J4UOIrxcWy>

---

<a id="kimi-k1-5-kimi-k15-scaling-reinforcement-learnin"></a>
## Kimi k1.5: Scaling Reinforcement Learning with LLMs
**2025** · arXiv 2501.12599 (2025-01) · Moonshot AI (Kimi Team)

> 提出 Kimi k1.5 —— 多模态大模型的大规模 RL 训练系统。核心贡献: (1) 推导 long-CoT RL 的 online mirror descent 变体作为策略优化方法，在不使用 MCTS/value function/PRM 的情况下实现 SOTA reasoning；(2) 将 RL context window 扩展到 128k，观察到随 context 增长持续涨点；(3) partial rollouts 机制，将超长轨迹切段跨 iteration 续写，大幅提升长 CoT 训练效率；(4) long2short 技术 (模型融合 / 最短拒采 / DPO / long2short RL) 将长推理能力蒸馏到短 CoT；(5) 联合训练文本与视觉达到 multi-modal reasoning 能力。

### 📄 论文基本信息
- **title** _论文完整标题_: Kimi k1.5: Scaling Reinforcement Learning with LLMs
- **authors** _作者列表_:
- Kimi Team
- Angang Du
- Bofei Gao
- Bowei Xing
- Changjiu Jiang
- Cheng Chen
- Cheng Li
- Chenjun Xiao
- Chenzhuang Du
- Chonghua Liao
- Chuning Tang
- Congcong Wang
- Dehao Zhang
- Enming Yuan
- Enzhe Lu
- Fengxiang Tang
- Flood Sung
- Guangda Wei
- Guokun Lai
- Haiqing Guo
- Han Zhu
- Hao Ding
- Hao Hu
- Hao Yang
- Hao Zhang
- Haotian Yao
- Haotian Zhao
- Haoyu Lu
- Haoze Li
- Haozhen Yu
- ... 等 95 位共同作者 (完整列表见 arXiv 2501.12599)
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2501.12599 (2025-01)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2501.12599
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2501.12599
- **code_repo** _官方代码仓库链接_: https://github.com/MoonshotAI/Kimi-k1.5 (仅含技术报告 PDF/图片，未发布训练代码与模型权重)
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Moonshot AI (Kimi Team)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: critic-free / 系统 + 框架 / policy optimization 新路线 (online mirror descent 变体，不属于 GRPO 变体也不属于 PPO 变体)
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 Kimi k1.5 —— 多模态大模型的大规模 RL 训练系统。核心贡献: (1) 推导 long-CoT RL 的 online mirror descent 变体作为策略优化方法，在不使用 MCTS/value function/PRM 的情况下实现 SOTA reasoning；(2) 将 RL context window 扩展到 128k，观察到随 context 增长持续涨点；(3) partial rollouts 机制，将超长轨迹切段跨 iteration 续写，大幅提升长 CoT 训练效率；(4) long2short 技术 (模型融合 / 最短拒采 / DPO / long2short RL) 将长推理能力蒸馏到短 CoT；(5) 联合训练文本与视觉达到 multi-modal reasoning 能力。
- **research_question** _论文试图回答的核心问题_: 能否在不依赖 MCTS、value function、process reward model 等复杂技术的前提下，仅通过 long context scaling 与改进的 policy optimization 就让 LLM 达到与 OpenAI o1 同级的 reasoning 能力？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_:
- sampling
- kl_regularization
- loss_aggregation
- reward_design
- critic
- infra

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: SFT+RL (先做 long-CoT SFT warm-up 再做大规模 RL，prompt 选择与 long-CoT 激活依赖 SFT 阶段；RL 阶段为 RLVR + 部分 model-based reward 混合)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> Kimi k1.5 不属于 GRPO 系派也不使用 PPO clipped surrogate，而是从相对熵正则化目标 max E[r] - τ·KL(π‖π_ref) 推导出 online mirror descent 的闭式解 π*(y,z|x) ∝ π_ref · exp(r/τ)，并在每个 iteration 将 π_ref 更新为当前策略 π_θi 实现迭代镜像下降。训练目标为 surrogate loss，其梯度形式类似 policy gradient 但带有 (1) 基于组内平均奖励 r̄ 的 baseline 去除方差；(2) log-probability ratio 的 L2 regularization 项（而非标准 forward KL 惩罚）。另外四个关键工程创新: (a) 长上下文 RL 扩至 128k，验证长度即 scaling；(b) Partial Rollouts——把长推理轨迹切段跨 iteration 续写，未完成片段存 replay buffer 下次由异步 worker 接续，从而摊销长轨迹生成成本；(c) Length Penalty——对正确答案按长度线性打分（鼓励更短），对错误答案给负惩罚；(d) Curriculum + Prioritized Sampling——按 grade 由易到难加权采样，同时按失败率 1-sᵢ 加权难题。明确声明不使用 MCTS、value function、process reward model，与 VAPO 的 value-based 路线恰好相反。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: online mirror descent / policy gradient (从相对熵正则化目标推导的 OMD 变体，非 GRPO 非 PPO；无 clipping 的 importance ratio，用 L2 distance on log-ratio 做稳定化)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> REINFORCE baseline with group mean：对每个 prompt x 采样 k 条 (yⱼ, zⱼ)，用 r̄ = mean(r(x,y₁,y*), ..., r(x,yₖ,y*)) 作 baseline，优势为 (r(x,yⱼ,y*) - r̄)。本质是 mean-only group-relative（类似 Dr.GRPO 去除 std），不使用 mean-std 归一化，也不使用 GAE 或 value network 计算优势。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: sequence-level (off-policy sampling from π_θi 后，以整条 (y,z) 为单位的 log π_θ(y,z|x) 进入目标；并非 token-level importance ratio clip，而是在 log-ratio 的 L2 距离上做稳定化)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: none (未使用 PPO-style clip 保护；稳定化通过 L2 正则 (τ/2)·(log π_θ/π_θi)² 项实现，其作用等价于对 log-ratio 做二次惩罚而非硬 clip)
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-sequence then per-prompt mean (每个 prompt 对 k 条 rollout 求平均，外层再对 batch 内 prompt 求平均；因为是 trajectory-level 目标没有 token 权重差异)
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_:

> sequence-level L2 on log-ratio (从相对熵正则目标推导而来但在实现中采用 (τ/2)·(log[π_θ/π_θi])² 的 squared log-ratio 正则，而非标准 forward KL per-token 惩罚；目标是防止 off-policy 更新过远，不是约束至 initial base 模型)
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> partial rollouts + curriculum + prioritized (三位一体): (1) Partial Rollouts——设固定 output token 预算，未完成轨迹存 replay buffer 下轮由异步 worker 续写，repeat detection 提前终止重复序列；(2) Curriculum Sampling——按数据集自带 grade/difficulty 标签从易到难推进；(3) Prioritized Sampling——按问题失败率 1 - sᵢ 加权采样，多关注低 success rate 题目。无 DAPO 式 all-correct/all-wrong group 跳过。
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (显式声明不使用 value function / critic network；论文§Policy Optimization 中论证：对 long-CoT 而言标准 credit assignment 会惩罚探索错路径的正确恢复过程，反而有害，因此选择不依赖 value baseline)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> mixed (verifiable rule-based reward 为主 + 对非可验证任务使用 Chain-of-Thought reward model): (1) 数学/代码等可验证任务用 rule-based；(2) 对需判断的任务使用 CoT-RM，论文报告 Classic RM 准确率 84.4%，而生成 step-by-step 推理后再给出 JSON 判断的 CoT RM 准确率达 98.5%，显著优于 classic RM。Length reward 作为 shaping 项叠加。
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (无显式 entropy term，也无 clip-higher induced entropy；熵维持主要靠 partial rollouts 与 curriculum/prioritized sampling 保持数据多样性)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Kimi k1.5 base 模型 (规模未公开披露，论文与 README 均未给出参数量)。论文通过对比 Kimi k1.5 long-CoT 与 short-CoT、不同 context 长度的 ablation 验证 scaling
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- AIME 2024 (pass@1)
- MATH-500
- Codeforces (percentile)
- LiveCodeBench
- MathVista (multi-modal)
- Codeforces (ELO / percentile)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Long-CoT: AIME 2024 pass@1 = 77.5 / MATH-500 = 96.2 / Codeforces 94th percentile / LiveCodeBench = 62.5 / MathVista = 74.9；Short-CoT: AIME 2024 = 60.8 / MATH-500 = 94.6 / LiveCodeBench = 47.3 / MathVista = 70.1。论文摘要与 Table 1-2 (Kimi k1.5 技术报告)
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 论文未做直接 vs GRPO 的 head-to-head 对比（Kimi k1.5 既不是 GRPO 变体也不是 PPO 变体）。相对声明: long-CoT Kimi k1.5 在 AIME 2024 上 77.5 匹配 OpenAI o1，short-CoT 60.8 显著优于 GPT-4o 与 Claude 3.5 Sonnet (两者通常 <30)，论文宣称在 short-CoT 上对 GPT-4o/Claude 3.5 Sonnet 最高有 +550% 相对增益。相对 PPO/GRPO 的差异体现在：无 clipping、无 value function、无 group-std、采用 L2-regularized OMD 目标。
- **baselines** _对比的 baseline 方法_:
- OpenAI o1 (long-CoT 对标，AIME 2024 ~79)
- OpenAI o1-mini
- GPT-4o (short-CoT 对比)
- Claude 3.5 Sonnet (short-CoT 对比)
- QwQ-32B-preview

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> long-CoT 生成下的 (1) 长轨迹生成导致的 throughput 瓶颈 (partial rollouts 解决)；(2) 长度爆炸 (length reward 惩罚长正确答案、长错误答案)；(3) 探索错路径被 value 惩罚的问题 (因此不使用 value network)；(4) 重复生成 (partial rollouts 中的 repeat detection 提前终止)；(5) RL 策略与 reference 漂移过远 (L2 on log-ratio 作为稳定化)
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Online Mirror Descent 策略优化 (从相对熵正则目标推导，不使用 clipping)
- Partial Rollouts — 跨 iteration 分段续写长轨迹，只对当前段要求 on-policy，显著提升长 CoT 训练效率
- Long Context Scaling 到 128k — 论文观察到 context 长度与性能持续同向 scaling
- Length Penalty — 正确答案按长度线性 reward (λ = 0.5 - (len-min)/(max-min))；错误答案取 min(0,λ)，warm-up 后启用
- Curriculum Sampling — 按 grade 由易到难推进
- Prioritized Sampling — 按失败率 1-sᵢ 加权难题
- CoT Reward Model — 要求 RM 先生成 step-by-step 推理再输出 JSON 判定，准确率由 Classic RM 84.4% 提升到 98.5%
- Long2Short 方法 — 模型权重融合、最短拒采 SFT、DPO (短正确 vs 长错/长 1.5x 正确)、long2short RL 阶段 (严格限制 rollout 长度 + 强 length penalty)
- 不依赖 MCTS/value function/PRM (论文反复强调的简洁路线，核心发现之一)
- RL Prompt Set 三原则：Diverse Coverage / Balanced Difficulty (用 SFT model pass rate 做难度代理) / Accurate Evaluability (排除易 hack 题型如多选/判断/证明题)
- Hybrid Megatron + vLLM 部署，RDMA 权重传输，自研 Crun 代码沙盒
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- MCTS — 被显式排除，论文认为在 long-CoT RL 中不必要
- Value Function / Critic Network — 被显式排除，论证 long-CoT 探索错路径后正确恢复的行为会被标准 credit assignment 错误惩罚
- Process Reward Model (PRM) — 被显式排除
- Classic RM (84.4% 准确率) — 相对 CoT RM 显著落后，论文推荐替换
- Hard truncation / 硬 rollout 长度上限 — 会浪费未完成轨迹价值，被 partial rollouts 替代
- ReST (return-stratified sampling) 类方法 — 论文 ablation 表明相对 on-policy 负梯度方法样本复杂度更差
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- model size vs context length (验证小模型靠更长 CoT 也能达到大模型水平但 token 效率更差)
- negative gradients vs ReST (验证 on-policy 负梯度样本复杂度更优)
- curriculum sampling 有无
- Classic RM vs CoT RM (84.4% vs 98.5%)
- long-CoT 与 short-CoT 对比
- partial rollouts 对 throughput 的影响
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: partial — 发布技术报告 (arXiv 2501.12599) 与部分架构描述；GitHub MoonshotAI/Kimi-k1.5 仓库仅含 PDF 与图片，未发布训练代码、模型权重或训练数据。相对 DAPO / Open-Reasoner-Zero 的完全开源而言属于半开放

### 📌 关键字段证据
- **key_contribution**: arXiv 2501.12599 Abstract: '...long context scaling and improved policy optimization ... we achieve strong performance without relying on more complex techniques such as Monte Carlo tree search, value functions, and process reward models.'
- **base_algorithm**: arXiv 2501.12599 §Policy Optimization: 从相对熵正则化目标 max E[r] - τ·KL(π‖π_ref) 推导 OMD 闭式解 π* ∝ π_ref·exp(r/τ)，surrogate gradient 含 L2 on log-ratio 正则
- **critic_used**: arXiv 2501.12599 §Policy Optimization 明确: 'without relying on more complex techniques such as ... value functions'
- **reward_source**: arXiv 2501.12599 §Reward Model: Classic RM 准确率 84.4%，Chain-of-Thought RM 准确率 98.5%；数学/代码用 rule-based verifier
- **headline_metric**: arXiv 2501.12599 Abstract 与 Table 1-2: Long-CoT AIME 2024 pass@1 77.5 / MATH-500 96.2 / Codeforces 94th / LiveCodeBench 62.5 / MathVista 74.9；Short-CoT AIME 60.8 / MATH-500 94.6 / LiveCodeBench 47.3 / MathVista 70.1
- **sampling_strategy**: arXiv 2501.12599 §Training Infrastructure / §Sampling Strategies: Partial Rollouts (固定 token 预算 + replay buffer 续写 + repeat detection)，Curriculum Sampling (grade-based), Prioritized Sampling (1 - sᵢ)
- **kl_handling**: arXiv 2501.12599 §Policy Optimization Equation: surrogate gradient 含 (τ/2) ∇θ (log[π_θ/π_θi])² 项 (L2 on log-ratio)
- **effective_tricks**: arXiv 2501.12599 §Long Context Scaling / §Length Penalty / §Long2Short (模型融合/拒采/DPO/long2short RL)
- **long_context**: arXiv 2501.12599 Abstract: 'We scale the context window of RL to 128k and observe continued improvement of performance'

### 🔗 参考来源
- <https://arxiv.org/abs/2501.12599>
- <https://arxiv.org/pdf/2501.12599>
- <https://arxiv.org/html/2501.12599>
- <https://github.com/MoonshotAI/Kimi-k1.5>
- <https://github.com/MoonshotAI/Kimi-k1.5/blob/main/README.md>
- <https://huggingface.co/papers/2501.12599>
- <https://www.themoonlight.io/en/review/kimi-k15-scaling-reinforcement-learning-with-llms>
- <https://deep-diver.github.io/ai-paper-reviewer/paper-reviews/2501.12599/>

---

<a id="deepseek-r1-deepseek-r1-incentivizing-reasoning-cap"></a>
## DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning
**2025** · Nature (2025) / arXiv 2501.12948 · DeepSeek AI

> 首次开源证明:无需任何 SFT 冷启动,仅用 GRPO + rule-based verifiable rewards 对 base model (DeepSeek-V3-Base, 671B MoE/37B active) 做 pure RL,就能自发涌现出 self-verification、反思、超长 CoT 等复杂推理行为(DeepSeek-R1-Zero)。进一步提出 R1 的四阶段 pipeline(cold-start SFT → reasoning RL → rejection-sampled SFT → multi-task RL),在 AIME 2024 上达到 79.8% pass@1,MATH-500 达到 97.3%,与 OpenAI o1-1217 相当。并公开释放 R1、R1-Zero 及基于 Qwen/Llama 蒸馏的 1.5B-70B 小模型。

### 📄 论文基本信息
- **title** _论文完整标题_: DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning
- **authors** _作者列表_:
- DeepSeek-AI team
- Daya Guo
- Dejian Yang
- Haowei Zhang
- Junxiao Song
- Ruoyu Zhang
- Runxin Xu
- Qihao Zhu
- Shirong Ma
- Peiyi Wang
- Xiao Bi
- Zhihong Shao
- Wenfeng Liang
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: Nature (2025) / arXiv 2501.12948
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_1
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2501.12948
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2501.12948
- **code_repo** _官方代码仓库链接_: https://github.com/deepseek-ai/DeepSeek-R1
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: DeepSeek AI

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: 复现/ablation（首次大规模验证 pure RL + GRPO 可从 base model 诱导长 CoT 推理）
- **key_contribution** _核心贡献（1-3 句话）_:

> 首次开源证明:无需任何 SFT 冷启动,仅用 GRPO + rule-based verifiable rewards 对 base model (DeepSeek-V3-Base, 671B MoE/37B active) 做 pure RL,就能自发涌现出 self-verification、反思、超长 CoT 等复杂推理行为(DeepSeek-R1-Zero)。进一步提出 R1 的四阶段 pipeline(cold-start SFT → reasoning RL → rejection-sampled SFT → multi-task RL),在 AIME 2024 上达到 79.8% pass@1,MATH-500 达到 97.3%,与 OpenAI o1-1217 相当。并公开释放 R1、R1-Zero 及基于 Qwen/Llama 蒸馏的 1.5B-70B 小模型。
- **research_question** _论文试图回答的核心问题_:

> (1) 是否可以完全跳过 SFT,仅用 RL 就从 base model 诱导出复杂的长 CoT 推理能力? (2) 如果可以,这个过程中推理行为(反思、自我验证、超长 CoT)是否能自发涌现? (3) 如何用最小的冷启动数据与多阶段 RL 得到既有强推理又可读的最终模型? (4) 能否通过蒸馏将这些能力迁移到更小的模型?
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design、sampling、critic

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RL-zero（R1-Zero）/ SFT+RL 多阶段（R1）；核心创新在 RLVR (RL from Verifiable Rewards)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> R1-Zero:直接在 DeepSeek-V3-Base 上运行 GRPO,reward 仅由 rule-based 的 accuracy reward (数学答案匹配、代码 compile/unit test)和 format reward (强制 <think>...</think><answer>...</answer> 标签)组成,无任何 SFT 冷启动、无神经 reward model、无 process reward。训练中 pass@1 从 15.6%(AIME24) 自发上升到 71.0%,并伴随 response length 随 step 单调增长 + 反思行为自发涌现。R1:针对 R1-Zero 可读性差、语言混杂问题,采用四阶段 pipeline:(1) 用数千条长 CoT 数据做 cold-start SFT;(2) 在冷启动模型上做推理 RL(同 R1-Zero,再加语言一致性 reward 抑制多语混杂);(3) 用训练好的 reasoning 模型配合 DeepSeek-V3 做 rejection sampling,得到 600K 推理 + 200K 通用样本,再做 SFT;(4) 最后做全任务 RL 对齐(helpfulness、harmlessness、reasoning)。全程使用 GRPO,不使用 value network,不使用神经 reward model(作者明确警示神经 RM 在大规模 RL 下易 reward hacking)。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (mean-std)；沿用 DeepSeekMath 原始 GRPO:对每个 question 采样 G 个 rollout,按组内 (r_i - mean)/std 做归一化得到序列级 advantage,再广播到每个 token。论文未修改 advantage 归一化公式本身。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric；沿用原始 GRPO 的对称 PPO clipping,论文未引入 clip-higher / asymmetric。（后续 DAPO 等工作正是针对 R1 这类对称 clip 的熵衰减问题提出改进。）
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-sequence-then-mean；沿用 DeepSeekMath GRPO 的聚合方式:组内每个序列 token 级平均后再组间平均。
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_:

> KL as loss penalty；对 reference policy 使用 KL 惩罚,β 与 DeepSeekMath 同量级;R1-Zero 的 reference 即 DeepSeek-V3-Base,R1 的 reference 为各阶段的 SFT 起点。论文明确对 R1-Zero 采用较小 KL 约束以允许策略充分远离 base,从而涌现长 CoT。
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> vanilla group；对每个 question 采样 G=16 个 rollout(max 32768 tokens),每 step 32 个 unique questions,即 batch size = 512 rollouts/step（第三方分析确认）；未使用 dynamic filtering (all-correct/all-wrong 过滤),属于普通组采样。
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no；完全继承 GRPO 的 critic-free 设计,无 value network。作者明确指出去除 value network 对 671B MoE 这种量级模型的显存至关重要。
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> rule-based verifiable；双组件 reward:(1) accuracy reward — 数学题匹配 \boxed{} 最终答案,代码题通过编译和预设 unit test;(2) format reward — 强制输出 <think>...</think><answer>...</answer> 结构。R1 第 2 阶段额外加语言一致性 reward(目标语言 token 比例)。作者明确拒绝使用神经 reward model,理由是其在大规模 RL 下易被 reward hacking。
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none（无显式熵项,无 clip-higher）；作者观察到 R1-Zero 的 response length 和反思频率随训练自然增长,暗示熵没有崩溃,但这一稳定性是否普遍成立、是否依赖 671B 规模或某些超参尚不明。

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: DeepSeek-V3-Base（671B 参数 MoE, 37B 活跃参数/token);蒸馏版本使用 Qwen2.5-Math-1.5B/7B/14B/32B 和 Llama-3.1-8B/3.3-70B
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- AIME 2024
- AIME 2025
- MATH-500
- GPQA-Diamond
- Codeforces (Elo)
- LiveCodeBench
- MMLU
- MMLU-Pro
- DROP
- IF-Eval
- AlpacaEval 2.0
- Arena-Hard
- SWE-Bench Verified
- Aider-Polyglot
- CLUEWSC
- C-Eval
- C-SimpleQA
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> DeepSeek-R1 (主模型): AIME 2024 pass@1 = 79.8%, AIME 2024 cons@64 = 86.7%, MATH-500 pass@1 = 97.3%, Codeforces Elo = 2029 (96.3 percentile), LiveCodeBench pass@1 = 65.9%, GPQA-Diamond pass@1 = 71.5%, MMLU = 90.8%, MMLU-Pro = 84.0%。DeepSeek-R1-Zero: AIME 2024 pass@1 从 15.6% (V3-Base) 上升到 71.0%, 配合 majority voting 达到 86.7%（论文 Figure 2 / Table 3/5)。蒸馏小模型:R1-Distill-Qwen-32B AIME 2024 = 72.6%, MATH-500 = 94.3%, LiveCodeBench = 57.2%。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 这是首次大规模 GRPO 训练而非 GRPO 变体,所以 delta 不是相对 GRPO 算法本身,而是展示 GRPO 在 671B 规模可行性:(1) R1-Zero 相对 base model 在 AIME24 上 +55.4pp (15.6% → 71.0%)；(2) 相对 DeepSeekMath-RL 7B 的 MATH 51.7%,R1 在 MATH-500 上达到 97.3%,但这混入了 base model 规模(671B vs 7B)、RL 训练规模、数据质量等多因素；(3) R1 相对 R1-Zero 的增益主要在可读性、语言一致性、通用任务上,纯推理指标(AIME24)从 71.0% 进一步提升到 79.8%。
- **baselines** _对比的 baseline 方法_:
- DeepSeek-V3 (非推理专精的前代)
- OpenAI o1-mini
- OpenAI o1-1217
- Claude 3.5 Sonnet
- GPT-4o-0513
- QwQ-32B-Preview (作为同期开源对照)

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> language mixing / poor readability（R1-Zero 的显著问题,被 R1 的多阶段 pipeline 部分解决）；reward hacking（作者明确选择 rule-based 而非神经 RM,避免 reward hacking）；length explosion 作者声称未观察到(response length 随训练自然增长而未崩溃),但 R1-Zero 同时伴随 readability 下降。论文未明确解决 entropy collapse,这一问题要到后续 DAPO/GSPO 等工作才被显式诊断。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- rule-based accuracy reward（数学 boxed 匹配 + 代码 compile/unit test）— 避免神经 RM 的 reward hacking (作者明确强调)
- format reward 强制 <think>...</think><answer>...</answer> — 让 CoT 可被稳定切分和评估
- pure RL 从 base model 启动(R1-Zero),无 SFT 冷启动 — 证明 SFT 不是长 CoT 的必要条件
- cold-start SFT 数千条长 CoT 数据(R1 阶段 1)— 解决 R1-Zero 可读性问题,同时不牺牲推理能力
- rejection sampling + DeepSeek-V3 作为 judge → 800K 样本 SFT refresh(阶段 3)— 整合推理与通用能力
- 语言一致性 reward(目标语言 token 比例) — 抑制中英混杂,虽略微牺牲 benchmark 指标但显著改善可读性
- 蒸馏(大模型生成 800K 样本 SFT 小模型)比直接在小模型上做 RL 更有效(论文明确对比 Qwen-32B 直接 RL vs 蒸馏)
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 在小模型上直接做 GRPO — 作者明确指出直接 RL 小模型效果远不如蒸馏(论文 Table 6 对比 Qwen-32B-Base + RL vs R1-Distill-Qwen-32B)
- 神经 reward model — 作者明确回避,称其在大规模 RL 下易 reward hacking,且无法 scale
- MCTS 式搜索 — 论文 Section 4 提到尝试过 MCTS 但效果不佳,token 空间巨大 + value model 难训练使其 scaling 失败
- Process Reward Model (PRM) — 论文 Section 4 明确报告:PRM 在细粒度推理步骤标注、reward hacking、训练不稳定性上存在显著问题,不推荐在大规模 RL 中使用
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- pure RL (R1-Zero) vs SFT+RL (R1) 的对比
- rule-based reward vs neural reward (论文明确选边,未做完整 ablation)
- 直接在小模型上做 RL vs 大模型蒸馏后 SFT 小模型
- cold-start SFT 数据规模的影响
- MCTS / PRM 的失败案例(Section 4 负面报告)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> partial；R1、R1-Zero、蒸馏版(Qwen 1.5B/7B/14B/32B, Llama 8B/70B) 权重完全开源在 HuggingFace 和 ModelScope,推理代码 MIT 许可,但 RL 训练代码、奖励函数实现、完整训练数据、精确 hyperparameter 未完整开源;社区基于 Open-R1、OpenRLHF、TRL 等框架做复现。

### 📌 关键字段证据
- **advantage_computation**: DeepSeek-R1 paper Section 2.2 (Algorithm), inherits GRPO from DeepSeekMath with group-relative (r-mean)/std normalization
- **clip_strategy**: DeepSeek-R1 paper Section 2.2, standard GRPO symmetric PPO clipping (no clip-higher modification)
- **kl_handling**: DeepSeek-R1 paper Section 2.2, KL penalty against reference policy (V3-Base for R1-Zero; SFT checkpoints for R1 stages)
- **sampling_strategy**: Third-party analysis (Philipp Schmid blog, Oxen.ai): G=16 rollouts per question × 32 unique questions per step = 512 batch, max_length 32768
- **reward_source**: DeepSeek-R1 paper Section 2.2.2 (R1-Zero) and 2.3.2 (R1): rule-based accuracy reward (math boxed matching, code compile/unit test) + format reward; explicit rejection of neural reward models due to reward hacking concerns
- **headline_metric**: DeepSeek-R1 paper Table 3/4/5 and Figure 2: R1 AIME24=79.8% pass@1, MATH-500=97.3%, Codeforces Elo=2029, LiveCodeBench=65.9%, GPQA-Diamond=71.5%, MMLU=90.8%; R1-Zero AIME24 trajectory 15.6% → 71.0% (Figure 2)
- **vs_grpo_delta**: DeepSeek-R1 paper Figure 2 (R1-Zero AIME24 learning curve), Table 3 (R1 vs o1-1217 comparison)
- **stability_issue_addressed**: DeepSeek-R1 paper Section 2.2.4 (R1-Zero limitations: poor readability, language mixing), Section 4 (unsuccessful attempts: MCTS, PRM)
- **effective_tricks**: DeepSeek-R1 paper Section 2.3 (cold-start + multi-stage pipeline), Section 3 (distillation vs RL on small models, Table 6)
- **ineffective_tricks**: DeepSeek-R1 paper Section 4 (Unsuccessful Attempts: explicit negative results on MCTS and PRM)
- **base_model**: DeepSeek-R1 paper Section 2.1, base = DeepSeek-V3-Base (671B MoE, 37B activated per token)

### 🔗 参考来源
- <https://arxiv.org/abs/2501.12948>
- <https://arxiv.org/pdf/2501.12948>
- <https://arxiv.org/html/2501.12948v1>
- <https://www.nature.com/articles/s41586-025-09422-z>
- <https://github.com/deepseek-ai/DeepSeek-R1>
- <https://huggingface.co/deepseek-ai/DeepSeek-R1-Zero>
- <https://deepwiki.com/deepseek-ai/DeepSeek-R1/2.1-deepseek-r1-zero>
- <https://www.interconnects.ai/p/deepseek-r1-recipe-for-o1>
- <https://www.oxen.ai/blog/how-deepseek-r1-grpo-and-previous-deepseek-models-work>
- <https://galileo.ai/blog/deepseek-reinforcement-learning>

---

<a id="prime-process-reinforcement-through-implicit-r"></a>
## Process Reinforcement through Implicit Rewards (PRIME)
**2025** · arXiv 预印本 2025-02（Shanghai AI Lab / Tsinghua C3I / UIUC） · Tsinghua C3I / Shanghai AI Lab / UIUC（Ganqu Cui 与 Ning Ding 通讯；Eurus 系列延续），HuggingFace PRIME-RL 组织

> 提出 PRIME：利用 implicit PRM——基于 DPO 理论，r_φ(y_t) := β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)] 可在仅有 outcome label 情况下训练得到，无需显式 process label。并把 PRM 作为 RL 训练中的 online 组件，与 policy 同步更新；避免 reward hacking（Figure 5 显示 offline PRM 准确率随训练下降，online PRM 反向上升）。PRIME 与 RLOO/REINFORCE/GRPO/PPO 任意 advantage function 组合，并能省掉独立 reward model 训练阶段。在 Qwen2.5-Math-7B-Base 上训练得到 Eurus-2-7B-PRIME，AIME 2024 达到 26.7% pass@1、MATH-500 达到 79.2%，平均 7 项 reasoning benchmark 超越 Qwen2.5-Math-7B-Instruct，且仅用 10% 的训练数据。

### 📄 论文基本信息
- **title** _论文完整标题_: Process Reinforcement through Implicit Rewards (PRIME)
- **authors** _作者列表_:
- Ganqu Cui
- Lifan Yuan
- Zefan Wang
- Hanbin Wang
- Yuchen Zhang
- Jiacheng Chen
- Wendi Li
- Bingxiang He
- Yuchen Fan
- Tianyu Yu
- Qixin Xu
- Weize Chen
- Jiarui Yuan
- Huayu Chen
- Kaiyan Zhang
- Xingtai Lv
- Shuo Wang
- Yuan Yao
- Xu Han
- Hao Peng
- Yu Cheng
- Zhiyuan Liu
- Maosong Sun
- Bowen Zhou
- Ning Ding
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 预印本 2025-02（Shanghai AI Lab / Tsinghua C3I / UIUC）
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2502.01456
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2502.01456
- **code_repo** _官方代码仓库链接_: https://github.com/PRIME-RL/PRIME
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Tsinghua C3I / Shanghai AI Lab / UIUC（Ganqu Cui 与 Ning Ding 通讯；Eurus 系列延续），HuggingFace PRIME-RL 组织

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / PPO 变体（在 advantage 估计侧引入 implicit PRM 生成稠密 token-level process reward，并在线更新 PRM；可叠加到 RLOO/GRPO/REINFORCE/PPO 任意 advantage function）
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 PRIME：利用 implicit PRM——基于 DPO 理论，r_φ(y_t) := β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)] 可在仅有 outcome label 情况下训练得到，无需显式 process label。并把 PRM 作为 RL 训练中的 online 组件，与 policy 同步更新；避免 reward hacking（Figure 5 显示 offline PRM 准确率随训练下降，online PRM 反向上升）。PRIME 与 RLOO/REINFORCE/GRPO/PPO 任意 advantage function 组合，并能省掉独立 reward model 训练阶段。在 Qwen2.5-Math-7B-Base 上训练得到 Eurus-2-7B-PRIME，AIME 2024 达到 26.7% pass@1、MATH-500 达到 79.2%，平均 7 项 reasoning benchmark 超越 Qwen2.5-Math-7B-Instruct，且仅用 10% 的训练数据。
- **research_question** _论文试图回答的核心问题_:

> RL for LLM reasoning 中稠密 process reward 的潜力因训练 PRM 成本高、易 reward hacking 而未被释放；能否在仅有 outcome label 的条件下即时训练 PRM、并与 policy 同步 online 更新，从而把 dense reward 带入主流 RL pipeline 而无需额外 reward model 训练阶段？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design、advantage_normalization、sampling

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: SFT+RL（RLVR）——先在 230K 开源样本上做 SFT 得到 Eurus-2-7B-SFT，再进入 PRIME RL 阶段；另有 RL-zero setting 从 Qwen2.5-Math-7B-Base 直接起步
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> PRIME 的核心创新在 reward 与 advantage 两端：(1) Implicit PRM：把 token-level process reward 定义为 r_φ(y_t) = β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)]，其中 π_φ 是从 SFT 模型初始化的 reward LM、π_ref 是 frozen reference。根据 Rafailov et al. (2024) 的结论，用 cross-entropy 只在 outcome label (正确 / 错误) 上训练 π_φ 即可使 r_φ 自然成为有效的 process reward（DPO 学的是 Q 函数）。(2) Online PRM 更新：在 RL 每一步，先对 batch rollout 做 forward 计算 token-level r_φ(y_t) 作为 process reward 送入 advantage 计算；再以同一 batch 的 outcome label 做 cross-entropy 更新 π_φ——使 PRM 永远跟随 policy 分布，避免 overoptimization。(3) Advantage 计算：最终 advantage 同时包含 process 项和 outcome 项。论文默认用 RLOO 作为 baseline：A_t^i = Σ_{s=t}^{|y^i|} γ^{s-t}[r_φ(y_s^i) − (1/(K-1))Σ_{j≠i} r̄_φ(y^j)] + [r_o(y^i) − (1/(K-1))Σ_{j≠i} r_o(y^j)]，process 项带 discounted return + leave-one-out baseline，outcome 项直接 LOO baseline。(4) 保留 PPO clip surrogate loss（ε 较紧，约 0.01）以保证更新稳定。(5) Online prompt filtering：仅保留当前 policy 正确率在 [0.2, 0.8] 的 prompt，平衡 PRM online 训练数据分布，降低 RL 方差。(6) KL coefficient 设为 0（完全不做显式 KL 正则）。(7) 用 veRL 框架，rollout 256 prompt × 4 samples/prompt；policy lr 5e-7，PRM lr 1e-6，β=0.05。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO/RLOO/REINFORCE/PPO 四者皆可（论文默认 RLOO 作 advantage baseline；Figure 7 表明 PRIME 在四种 RL 算法上均一致提升）

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (leave-one-out, K-1 baseline)——默认 RLOO：process 项 A_t^i_process = Σ_{s=t}^{|y^i|} γ^{s-t}[r_φ(y_s^i) − (1/(K-1))Σ_{j≠i} r̄_φ(y^j)]（discounted return + LOO baseline）；outcome 项 A^i_outcome = r_o(y^i) − (1/(K-1))Σ_{j≠i} r_o(y^j)；总 advantage A_t^i = A_t^i_process + A^i_outcome。K=4 samples/prompt 为默认，scaling 到 16 samples/prompt 再带来 ~4.4% 提升。注：PRIME 与 GRPO 的 mean-std 不同，采用 RLOO 的 leave-one-out 均值 baseline，不做 std 归一化
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level（沿用 PPO clip surrogate loss 的 per-token importance ratio）
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric (紧 ε)——PPO clip ε ≈ 0.01 防止分布过度偏移（veRL 默认较紧）[uncertain:具体 ε 数值需查 repo 配置]
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: no KL——论文明确声明 'We set KL coefficient to 0 in all experiments'（Section 4.1），完全移除显式 KL 正则项
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> difficulty-filtered（online prompt filtering，保留策略正确率 ∈ [0.2, 0.8] 的 prompt，压低 trivial/unreachable prompt 的噪声）+ vanilla group sampling（256 prompt × 4 samples/prompt，scaling 实验中 × 16 samples/prompt）
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no——完全不训练 value network；Section 5.4 显式对比显示 'an additional value model does not benefit policy performance'，并进一步证明 PRM 作为 reward 优于 PRM 作为 value
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> implicit PRM + rule-based verifiable outcome——主体为 implicit PRM 的 token-level process reward r_φ(y_t) = β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)]，β=0.05；outcome reward r_o 为 rule-based ground truth 匹配（数学答案 exact match、代码 pass rate）。PRM 从 SFT 模型初始化（无需 offline RM 训练阶段），并在 RL 过程中 online 更新

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen2.5-Math-7B-Base（主实验）；也做过从 Eurus-2-7B-SFT (230K SFT 过的 Qwen2.5-Math-7B) 出发的 SFT+RL 配置。两种 setting 下 PRIME 均优于 outcome-only RLOO
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: 7 项数学 + 代码推理：AIME 2024、AMC、MATH-500、Minerva Math、OlympiadBench（数学竞赛）+ LeetCode、LiveCodeBench v2（代码）
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Eurus-2-7B-PRIME pass@1: AIME 2024 26.7%、MATH-500 79.2%、AMC 57.8%、Minerva 38.6%、OlympiadBench 42.1%，数学 5 项平均 48.9%；整 7 项平均相对 Eurus-2-7B-SFT 提升 16.7%（SFT 平均 32.2% → PRIME 平均 48.9%），AMC 和 AIME 竞赛上提升 > 20 个百分点
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 相对 outcome-only RLOO baseline（同一 veRL 实现、同 240 步）：训练 reward 提升 6.9%，下游 test accuracy 全面更高；sample efficiency ~2.5× (Figure 3)；训练时间 ~2× 更省（PRIME 单步成本高 24% 但所需 steps 减少到 40%）；相对 GRPO/REINFORCE/PPO baseline（Figure 7），PRIME 在四种 RL 算法上均一致提升。相对 Qwen2.5-Math-7B-Instruct：Eurus-2-7B-PRIME 在 7 benchmark 平均 48.9% vs Instruct 34.6%，超出 +14.3 点，且只用 10% 训练数据（PRIME 230K SFT + 150K RL ≈ 380K vs Instruct 的 2.5M SFT + 618K RM ≈ 3.1M）
- **baselines** _对比的 baseline 方法_:
- RLOO with outcome verifier only（sparse reward）
- REINFORCE / REINFORCE + PRIME
- GRPO / GRPO + PRIME
- PPO with value model / PPO + PRIME
- EurusPRM（离线训练 PRM，500K 数据）对比 online implicit PRM
- PPO with Implicit PRM as value model（vs PRIME 用 Implicit PRM 作 reward）
- Qwen2.5-Math-7B-Instruct、GPT-4o、Llama-3.1-70B-Instruct（作为外部 SOTA 对比）
- **training_steps** _总训练 step 数 / token 数 / sample 数_:

> 默认 240 steps RLOO vs 592 steps PRIME 对齐同等训练 reward；scaling 扩展到 800 rollout steps (3200 gradient steps) 时 PRIME 保持稳定增长，终点比 baseline 高 3.7%。每步 rollout 256 prompt × 4 samples；scaling 到 16 samples 再 +4.4%
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_:

> 8×A800 GPU（训练 Eurus-2-7B-PRIME）。veRL 的 single controller 设计在 PRM update 阶段把 policy/rollout engine offload 到 CPU，因此 PRM 在线更新不占额外 GPU 显存；每步时间比 RLOO 多 24%。SFT 数据 230K；RL 数据 150K queries × 4 samples = 600K RL trajectories

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> reward hacking——核心目标是阻止 offline PRM 在 RL 训练中被 over-optimized。Figure 5 ablation 显示 offline PRM 的 classification accuracy 随 RL 训练 distribution shift 而单调下降，而 online PRM 因持续在最新 policy rollout 上微调，反而保持或提升准确率。此外 online prompt filtering ([0.2,0.8] 正确率窗) 压制 RL 方差
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Implicit PRM: r_φ(y_t) = β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)]，仅用 outcome label 的 cross-entropy 即可训练，避开 process label 标注
- Online PRM 更新：每一步 RL 用当前 batch rollout 的 outcome label 重训 π_φ，彻底解决 offline PRM 在 RL 中的分布漂移与 reward hacking
- 用 SFT 模型（或 base 模型）直接初始化 PRM，无需额外 offline RM 训练数据（Figure 4 证明从 SFT 初始化比花 500K 数据预训的 EurusPRM 还好）
- 把 process reward r_φ 作为 reward 注入 return（A_t_process = Σ γ^{s-t}[r_φ(y_s) − baseline]）优于把它作为 value baseline（Section 5.4 的 4-variant 对比）
- RLOO 的 leave-one-out baseline 与 process/outcome 两项 advantage 分开计算后再相加（而非加权），稳定性更好
- Online prompt filtering: 只保留当前策略正确率在 [0.2, 0.8] 的 prompt，平衡 RL + PRM 训练数据分布
- β = 0.05 用于 implicit reward 缩放；PRM lr 1e-6 显著小于 policy lr 5e-7 的 2 倍（实际 PRM 与 policy lr 相近），保持 PRM 小步更新
- KL coefficient = 0（取消显式 KL 正则），因为 online PRM 本身已对分布漂移敏感、足够约束
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- Double-forward 处理 PRM（一次 raw、一次 reference-corrected）：能提升 PRM 单点准确率但 'produces similar rewards during training'，引入额外计算成本而无实际收益
- 用 Implicit PRM 作为 value baseline（PPO-style）：Figure 8 显示把 r_φ 积分得到 v_φ 用作 baseline 的变体（A_t = r_o − v_φ(y_<t)）不如把 r_φ 直接当 reward 注入 return
- 额外的 value model（标准 PPO 做法）：Section 5.4 明确结论 'an additional value model does not benefit policy performance'，value-free + 直接 reward 注入更好
- 离线训练后 frozen 的 EurusPRM（500K 额外数据）：不如从 SFT 模型直接初始化的 in-situ PRM（Figure 4），因为额外数据带来的分布漂移反而有害
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- PRM 初始化方式：SFT 模型初始化 vs 专门训练的 EurusPRM（Figure 4）
- PRM 更新机制：online vs offline（Figure 5，reward hacking 分析）
- RL 算法：RLOO / REINFORCE / GRPO / PPO 四者 × ± PRIME（Figure 7）
- PRM 使用方式：REINFORCE / + value model / + implicit value / + implicit reward (PRIME) 四种变体（Figure 8）
- Scaling：240 steps → 592 → 800 rollout steps；4 samples/prompt → 16 samples/prompt（Figure 6）
- 训练数据规模：230K SFT + 150K RL vs Qwen2.5-Math-Instruct 的 2.5M SFT + 618K RM（Table 3）
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes（代码仓库 PRIME-RL/PRIME 完整开源 veRL-based 训练栈；Eurus-2-7B-PRIME 模型权重在 HuggingFace PRIME-RL 组织下；SFT 数据为开源数据集组合；Algorithm 1 pseudocode 在正文）
- **follow_up_citation_count** _被后续 GRPO 变体论文引用的次数（relative impact indicator）_: 作为 2025 年 RL-for-LLM-reasoning 领域代表论文被后续 DCPO、VAPO、open-reasoner-zero 等广泛引用 [uncertain:具体 citation 计数]

### 📌 关键字段证据
- **reward_source**: arXiv 2502.01456 Section 3.1 + Eq. (3)：r_φ(y_t) = β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)]，β=0.05 见 Section 4.1
- **advantage_computation**: arXiv 2502.01456 Section 3.2：process 项 discounted LOO + outcome 项 LOO；RLOO 为默认 advantage 估计
- **critic_used**: arXiv 2502.01456 Section 5.4 / Figure 8：'an additional value model does not benefit policy performance'；用 Implicit PRM 作 reward 优于作 value
- **kl_handling**: arXiv 2502.01456 Section 4.1 原文：'We set KL coefficient to 0 in all experiments'
- **headline_metric**: arXiv 2502.01456 Section 4.2 + Figure 12 + Table 1：AIME 2024 26.7%, MATH-500 79.2%, AMC 57.8%, Minerva 38.6%, OlympiadBench 42.1%；Eurus-2-7B-SFT → PRIME 平均 +16.7%
- **vs_grpo_delta**: arXiv 2502.01456 Section 4.3 Figure 3：PRIME vs RLOO-OV 相同 240 步，training reward +6.9%，sample efficiency 2.5×；Section 5.3 Figure 7：PRIME 对 RLOO/REINFORCE/GRPO/PPO 均一致增强
- **stability_issue_addressed**: arXiv 2502.01456 Section 5.1 Figure 5：offline PRM classification accuracy 随训练下降，online PRM 反而上升
- **sampling_strategy**: arXiv 2502.01456 Algorithm 1 + Appendix：online prompt filter 保留正确率 ∈ [0.2, 0.8] 的 prompt
- **training_steps**: arXiv 2502.01456 Section 4.3 + 5.2：240 steps RLOO vs 592 steps PRIME 同等 reward；Scaling 到 800 steps / 16 samples
- **compute_cost**: arXiv 2502.01456 Section 4 + Section 4.3：8×A800 GPU；PRIME 单步比 RLOO 慢 24% 但总 steps 降至 40%；230K SFT + 150K queries × 4 samples RL
- **base_model**: arXiv 2502.01456 Abstract + Section 4：Qwen2.5-Math-7B-Base 作主实验 base
- **reproducibility**: github.com/PRIME-RL/PRIME：完整 veRL 训练代码；huggingface.co/PRIME-RL/Eurus-2-7B-PRIME：模型权重
- **ineffective_tricks**: arXiv 2502.01456 Section 5.4 Figure 8 (value model variants) + Section 5.1 Figure 4 (EurusPRM vs 直接 SFT 初始化)

### 🔗 参考来源
- <https://arxiv.org/abs/2502.01456>
- <https://arxiv.org/html/2502.01456v1>
- <https://arxiv.org/html/2502.01456v2>
- <https://github.com/PRIME-RL/PRIME>
- <https://huggingface.co/papers/2502.01456>
- <https://huggingface.co/PRIME-RL/Eurus-2-7B-PRIME>
- <https://www.semanticscholar.org/paper/e23379a9752f57732d311f7a97af2c69af6fae7b>

---

<a id="dapo-dapo-an-open-source-llm-reinforcement-l"></a>
## DAPO: An Open-Source LLM Reinforcement Learning System at Scale
**2025** · arXiv 2025 (March) / OpenReview 2a36EMSSTp · ByteDance Seed + Tsinghua AIR (SIA-Lab) + The University of Hong Kong

> 提出 DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization)，集成四项关键技术 (Clip-Higher、Dynamic Sampling、Token-Level Policy Gradient Loss、Overlong Reward Shaping)，在 Qwen2.5-32B base 上 AIME 2024 达到 50 分，仅用 DeepSeek-R1-Zero-Qwen-32B 一半的训练步数超越其 47 分；同时全面开源算法、代码 (基于 verl)、数据集 (DAPO-Math-17K)，为社区提供可复现的大规模 LLM RL 系统。

### 📄 论文基本信息
- **title** _论文完整标题_: DAPO: An Open-Source LLM Reinforcement Learning System at Scale
- **authors** _作者列表_:
- Qiying Yu
- Zheng Zhang
- Ruofei Zhu
- Yufeng Yuan
- Xiaochen Zuo
- Yu Yue
- Weinan Dai
- Tiantian Fan
- Gaohong Liu
- Lingjun Liu
- Xin Liu
- Haibin Lin
- Zhiqi Lin
- Bole Ma
- Guangming Sheng
- Yuxuan Tong
- Chi Zhang
- Mofan Zhang
- Wang Zhang
- Hang Zhu
- Jinhua Zhu
- Jiaze Chen
- Jiangjie Chen
- Chengyi Wang
- Hongli Yu
- Yuxuan Song
- Xiangpeng Wei
- Hao Zhou
- Jingjing Liu
- Wei-Ying Ma
- Ya-Qin Zhang
- Lin Yan
- Mu Qiao
- Yonghui Wu
- Mingxuan Wang
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2025 (March) / OpenReview 2a36EMSSTp
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2503.14476
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2503.14476
- **code_repo** _官方代码仓库链接_: https://github.com/BytedTsinghua-SIA/DAPO
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: ByteDance Seed + Tsinghua AIR (SIA-Lab) + The University of Hong Kong

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / 系统 + 框架
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization)，集成四项关键技术 (Clip-Higher、Dynamic Sampling、Token-Level Policy Gradient Loss、Overlong Reward Shaping)，在 Qwen2.5-32B base 上 AIME 2024 达到 50 分，仅用 DeepSeek-R1-Zero-Qwen-32B 一半的训练步数超越其 47 分；同时全面开源算法、代码 (基于 verl)、数据集 (DAPO-Math-17K)，为社区提供可复现的大规模 LLM RL 系统。
- **research_question** _论文试图回答的核心问题_: 如何在开源条件下稳定、高效地扩展 LLM 强化学习训练到大规模 reasoning 任务，让 naive GRPO 从 30 分提升到 SOTA 的 50 分？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_:
- sampling
- clipping
- loss_aggregation
- reward_design
- kl_regularization
- infra

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RL-zero (pure RL from base model, RLVR)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> DAPO 基于 GRPO 框架做四项关键修改：(1) Clip-Higher — 将对称 clipping 解耦为非对称 (ε_low=0.2, ε_high=0.28)，放大上界以保留低概率探索 token 的提升空间，缓解 entropy collapse；(2) Dynamic Sampling — 动态过采样，跳过 accuracy 全 0 或全 1 的 group，直到 batch 被有效梯度样本填满，约束为 0 < |correct| < G；(3) Token-Level Policy Gradient Loss — 将 GRPO 原本的 sample-level 平均 (先除以 |o_i| 再按样本平均) 改为按全部 token 总数归一化，使长序列得到与其 token 数成比例的梯度贡献；(4) Overlong Reward Shaping — 用 soft length penalty + overlong filtering 替代硬截断惩罚，降低 reward noise。同时完全移除 KL 散度项 (β=0)，使用 rule-based verifiable reward (+1/-1)。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO (继承 group-relative advantage 并移除 KL 惩罚)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: group-relative (mean-std)：A_i,t = (R_i - mean({R_i})) / std({R_i})。与原始 GRPO 相同，advantage 在组内按均值-标准差归一化，未改动这一项。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_:

> asymmetric (clip-higher): 将对称 ε 解耦为 ε_low=0.2 与 ε_high=0.28，上界更宽使低概率 exploration token 有机会被显著提升 (否则 π_old=0.01 时 π_θ 最多到 0.012)；下界保持 0.2 以避免抑制至 0。该不对称 clipping 是 DAPO 防止 entropy collapse 的核心机制。
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_:

> per-token mean (全局 token 平均)：loss = (1 / Σ|o_i|) · Σ_i Σ_t [clipped policy gradient]；不同于 GRPO 的先按 sequence 除以 |o_i| 再平均，DAPO 按全部响应 token 总数归一，使长序列按比例贡献梯度，抑制长样本中的重复/乱码。
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: no KL — DAPO 显式移除 KL 惩罚项 (β=0)，论文 §2.3 明确指出 long-CoT reasoning 场景下模型分布需与初始 base 显著偏离，KL 约束反而有害。
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> dynamic (skip all-correct/all-wrong) — 对每个 prompt 采样 G 个 response，若 {o_i} 全对 (acc=1) 或全错 (acc=0) 则 advantage=0 无梯度信号，算法过采样并过滤直到 batch 内所有 prompt 满足 0 < |正确样本| < G；generation time 由长尾样本主导，实际训练时间未明显增加反而因更少步数收敛更快。
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (critic-free，继承 GRPO 的去 value network 设计)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable：R(ŷ, y) = +1 若 is_equivalent(ŷ, y)，否则 -1。即基于最终答案等价性判定的 outcome reward，不使用任何 learned reward model 以避免 reward hacking。
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_:

> clip-higher induced (无显式 entropy bonus 项)：论文没有加显式 entropy 正则，而是通过非对称 clipping 让低概率 exploration token 的上限更宽松，从而维持策略熵不崩塌；论文 Figure 2 展示 Clip-Higher 使 entropy 与 AIME 得分同步上升。

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen2.5-32B base (未经过 SFT)
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: AIME 2024 (主指标，avg@32)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_: AIME 2024 avg@32 pass@1 = 50 (DAPO on Qwen2.5-32B base)；同一 base 上 naive GRPO 仅 30，DeepSeek-R1-Zero-Qwen-32B 为 47。论文 Table 1 与 Figure 1。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_: vs naive GRPO: +20 (30 → 50) on AIME 2024；vs DeepSeek-R1-Zero-Qwen-32B: +3 (47 → 50) 且训练步数仅一半 (50% 训练步数超越)。论文 Table 1 / Figure 1。
- **baselines** _对比的 baseline 方法_: naive GRPO (Qwen2.5-32B base, AIME 2024 = 30)、DeepSeek-R1-Zero-Qwen-32B (AIME 2024 = 47)
- **training_steps** _总训练 step 数 / token 数 / sample 数_: Figure 1 中 DAPO 在约 5000 gradient update steps 附近达到 50 分；DeepSeek-R1-Zero-Qwen-32B 需约 2x 步数才到 47。Dynamic Sampling 虽增加采样次数但总训练步数更少。

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> entropy collapse (Clip-Higher 解决)；gradient vanishing 在 all-correct group (Dynamic Sampling 解决)；长样本低质量 pattern 被稀释 (Token-Level Loss 解决)；overlong truncation 引起的 reward noise (Overlong Reward Shaping 解决)。四项 trick 分别对应四种 RL 训练不稳定模式。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Clip-Higher (ε_low=0.2, ε_high=0.28) — 缓解 entropy collapse，Table 1 ablation: +Clip-Higher 从 36→38
- Dynamic Sampling (跳过全对/全错 group) — 维持 effective batch，Table 1: +Dynamic Sampling 从 42→50 (单项贡献最大 +8 分)
- Token-Level Policy Gradient Loss — 按总 token 数平均而非 per-sequence，Table 1: +Token-level Loss 从 41→42
- Overlong Filtering (mask 截断样本 loss) — Table 1: +Overlong Filtering 从 30→36 (第二大单项贡献 +6)
- Soft Overlong Punishment (区间软惩罚替代硬 -1) — Table 1: +Soft Overlong Punishment 从 38→41
- 移除 KL 惩罚项 (β=0) — long-CoT 场景下 KL 约束有害，论文 §2.3
- Rule-based verifiable reward (+1/-1) — 防 reward hacking
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 原始 GRPO 的 sample-level loss aggregation — 论文指出在 long-CoT RL 下长样本的低质量 pattern 无法被有效惩罚，导致 entropy / length 不健康增长 (§3.3 Figure 4)
- 硬截断惩罚 (对 overlong 响应直接赋 -1) — 引入巨大 reward noise，训练不稳定；被 Overlong Filtering + Soft Punishment 替代
- 对称 clipping (ε=0.2) — 抑制 exploration token 提升，导致 entropy collapse (§3.1 例子: 从 0.01→最多 0.012 vs 0.9→最多 1.08)
- KL penalty — 限制模型向 long-CoT reasoning 分布的漂移，不适合 RL-zero 场景
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- clipping (Clip-Higher 对称 vs 非对称)
- sampling (有无 Dynamic Sampling)
- loss aggregation (sample-level vs token-level)
- reward (硬截断 vs Overlong Filtering vs Soft Punishment)
- KL (保留 vs 移除)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes — 代码 (基于 verl)、DAPO-Math-17K 数据集、训练配方全部开源；GitHub BytedTsinghua-SIA/DAPO 提供完整复现脚本。是首个承诺大规模 LLM RL 全栈开源的系统。

### 📌 关键字段证据
- **headline_metric**: arXiv 2503.14476 Table 1 与 Figure 1：DAPO on Qwen2.5-32B AIME 2024 avg@32 = 50
- **vs_grpo_delta**: arXiv 2503.14476 Table 1：naive GRPO=30, +Overlong Filtering=36, +Clip-Higher=38, +Soft Overlong Punishment=41, +Token-level Loss=42, +Dynamic Sampling (Full DAPO)=50
- **training_steps**: arXiv 2503.14476 Figure 1: DAPO 以 ~50% 训练步数超越 DeepSeek-R1-Zero-Qwen-32B 的 47 分
- **clip_strategy**: arXiv 2503.14476 §3.1 Equation 10，明确 ε_low=0.2, ε_high=0.28
- **kl_handling**: arXiv 2503.14476 §2.3 Removing KL Divergence，明确 β=0
- **reward_source**: arXiv 2503.14476 §2.4 Equation 7：+1 if is_equivalent, -1 otherwise
- **sampling_strategy**: arXiv 2503.14476 §3.2 Equation 11：约束 0 < |{o_i | is_equivalent(a, o_i)}| < G
- **loss_aggregation**: arXiv 2503.14476 §3.3 Equation 12：loss = 1/Σ|o_i| Σ_i Σ_t (...)
- **effective_tricks**: arXiv 2503.14476 Table 1 逐项 ablation 的 AIME 2024 avg@32 增量 (30→36→38→41→42→50)
- **base_model**: arXiv 2503.14476 §1 Abstract：Qwen2.5-32B base

### 🔗 参考来源
- <https://arxiv.org/abs/2503.14476>
- <https://arxiv.org/html/2503.14476v1>
- <https://arxiv.org/html/2503.14476v2>
- <https://arxiv.org/pdf/2503.14476>
- <https://github.com/BytedTsinghua-SIA/DAPO>
- <https://dapo-sia.github.io/>
- <https://huggingface.co/papers/2503.14476>
- <https://openreview.net/forum?id=2a36EMSSTp>
- <https://seed.bytedance.com/en/public_papers/dapo-an-open-source-llm-reinforcement-learning-system-at-scale>
- <https://verl.readthedocs.io/en/v0.4.0/algo/dapo.html>
- <https://x.com/qiying_yu/status/1902405115082104875>

---

<a id="simplerl-zoo-simplerl-zoo-investigating-and-taming-z"></a>
## SimpleRL-Zoo: Investigating and Taming Zero Reinforcement Learning for Open Base Models in the Wild
**2025** · arXiv 2503.18892 / COLM 2025 · HKUST-NLP (Hong Kong University of Science and Technology, Junxian He 组)

> 首次在 10 个不同家族/尺寸的 base model 上系统复现 DeepSeek-R1-Zero 式的 zero RL 训练，证明该范式的普适性但也指出其脆弱边界：(1) format reward 调整 + query difficulty 过滤是跨 setup 稳定有效的两个核心杠杆；(2) 首次在非 Qwen 家族的小模型（LLaMA3-8B、Mistral、DeepSeek-Math）上观察到 'cognitive verification' / aha moment；(3) 否定 'response length 增长 = reasoning 涌现' 的简化叙事——二者并不总相关；(4) 完整开源训练代码、10 个模型 checkpoint、分析工具，为社区提供 zero RL 的可重复实证基准。

### 📄 论文基本信息
- **title** _论文完整标题_: SimpleRL-Zoo: Investigating and Taming Zero Reinforcement Learning for Open Base Models in the Wild
- **authors** _作者列表_:
- Weihao Zeng
- Yuzhen Huang
- Qian Liu
- Wei Liu
- Keqing He
- Zejun Ma
- Junxian He
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2503.18892 / COLM 2025
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_2
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2503.18892
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2503.18892
- **code_repo** _官方代码仓库链接_: https://github.com/hkust-nlp/simpleRL-reason
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: HKUST-NLP (Hong Kong University of Science and Technology, Junxian He 组)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: 复现/ablation — 跨 10 个 base model 系统验证 zero RL 的普适性与设计杠杆
- **key_contribution** _核心贡献（1-3 句话）_:

> 首次在 10 个不同家族/尺寸的 base model 上系统复现 DeepSeek-R1-Zero 式的 zero RL 训练，证明该范式的普适性但也指出其脆弱边界：(1) format reward 调整 + query difficulty 过滤是跨 setup 稳定有效的两个核心杠杆；(2) 首次在非 Qwen 家族的小模型（LLaMA3-8B、Mistral、DeepSeek-Math）上观察到 'cognitive verification' / aha moment；(3) 否定 'response length 增长 = reasoning 涌现' 的简化叙事——二者并不总相关；(4) 完整开源训练代码、10 个模型 checkpoint、分析工具，为社区提供 zero RL 的可重复实证基准。
- **research_question** _论文试图回答的核心问题_: DeepSeek-R1-Zero 的 pure RL + rule-based reward 范式能否跨不同基座泛化？哪些设计决策跨 setup 稳健有效，哪些是 Qwen2.5 独有的 artifact？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design、sampling、infra

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RL-zero (pure RL from base model, RLVR)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> SimpleRL-Zoo 不提新算法，采用标准 GRPO + rule-based verifiable reward 作为底座，在 10 个不同 base model 上做统一超参的大规模实证。核心方法学贡献在 reward 设计与数据控制：(1) Format reward 设计 — 针对不同 base model 调整对 <think> 标签/boxed 答案结构的格式奖励权重，过强的 format reward 会抑制小模型的推理涌现；(2) Query difficulty filtering — 过滤掉过易/过难的 prompt，让模型在梯度信号最丰富的中等难度区间训练；(3) 训练框架基于 Ray + vLLM 的高性能 rollout，支持长序列生成；(4) 消融 KL penalty、entropy bonus、Clip-Higher 等 trick，观察哪些在跨 base model 时稳健。作者明确不自称方法论文，定位为 'in-the-wild reproduction study'。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO (vanilla group-relative, 未做算法层修改)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: group-relative (mean-std)：继承 DeepSeekMath 原始 GRPO 的组内均值-标准差归一化，未修改 advantage 计算本身；本文重点在 reward 设计与数据过滤而非 advantage 公式。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (继承 GRPO 默认设置)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric (ε=0.2)，标准 PPO clip，未采用 Clip-Higher (DAPO 的非对称 clipping) —— 作者在 ablation 中观察到 Clip-Higher 跨 base model 收益不稳定。
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean — 继承 GRPO 默认的 per-sequence-then-group-mean 聚合，未做 DAPO 式 token-level 改造。
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: per-token KL penalty (β 小系数，默认设置保留) —— 不做显式删除，与 DeepSeek-R1-Zero 一致。
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: difficulty-filtered：对训练集按 base model 当前能力评估 query 难度，过滤掉 pass_rate=1 (全对) 与 pass_rate=0 (全错) 的 prompt，只保留中等难度区间；未采用 DAPO 的动态过采样机制，过滤为离线一次性处理。
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (critic-free, 继承 GRPO)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> rule-based verifiable + format reward：(1) 答案正确性奖励 (rule-based outcome reward，数学题匹配 boxed 答案)；(2) format reward 对 <think> 标签/格式化输出给予小额奖励；论文强调 format reward 权重需按 base model 微调。
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (默认不加显式 entropy bonus)，作者在 ablation 中报告 entropy bonus 对 zero RL 收益微弱。

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_:

> 10 个 base model 对比：Llama-3.1-8B、Mistral-7B、Mistral-Small-24B、DeepSeek-Math-7B、Qwen2.5-Math-7B、Qwen2.5-0.5B、Qwen2.5-1.5B、Qwen2.5-7B、Qwen2.5-14B、Qwen2.5-32B — 覆盖三个模型家族与 0.5B-32B 六个尺寸。
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- AIME 2024 (数学推理)
- MATH 500 (数学综合)
- GSM8K (小学数学)
- AMC (数学竞赛)
- Minerva (科学推理)
- OlympiadBench (高级竞赛)
- **baselines** _对比的 baseline 方法_: base model 原始能力 (zero-shot CoT)、DeepSeek-R1-Zero-Qwen-32B (同基座对比)、SFT 版本对比 (部分模型)

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> 跨 base model 的训练脆弱性：(1) format reward 过强会压制小模型的探索；(2) all-correct / all-wrong group 导致 zero gradient；(3) 非 Qwen 模型在默认 zero RL 设置下经常训练不起来；SimpleRL-Zoo 通过 format reward 调整 + difficulty filtering 部分解决这些问题。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Format reward 调整 (按 base model 家族微调权重，避免压制探索)
- Query difficulty filtering (离线过滤全对/全错 prompt，提升梯度信号密度)
- 标准 GRPO + rule-based verifiable reward (跨 10 个 base model 都能启动 zero RL)
- Ray + vLLM 高性能 rollout 支持长序列
- 选择合适的 prompt template (与 base model 的预训练格式匹配，避免破坏原能力)
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 'response length 增长 = reasoning 涌现' 的简化叙事 — 论文否定 length 与 aha moment 的强相关，长回答常常是 repetition 而非推理 (§4/Figure)
- 过强 format reward — 压制小模型探索，在 LLaMA3-8B/Mistral 上反而降低性能
- Clip-Higher (DAPO 的非对称 clipping) 在跨 base model 实验中收益不稳定，不是 robust 杠杆
- 统一超参 — 不同 base model 家族需要各自微调 format reward 权重，一套配方跨家族不可行
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- format reward 权重 (跨 base model 家族)
- query difficulty filtering (有/无)
- base model 家族 (Qwen vs Llama vs Mistral vs DeepSeek-Math)
- base model 尺寸 (0.5B / 1.5B / 7B / 14B / 32B scaling)
- prompt template (R1 template vs base pretrain template)
- Clip-Higher (DAPO 风格非对称 clipping)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> yes — 代码 (github.com/hkust-nlp/simpleRL-reason)、10 个 SimpleRL-Zoo 模型权重 (HuggingFace hkust-nlp/simplerl-zoo collection)、训练配方、分析脚本全部开源；基于 OpenRLHF/verl 框架，ICLR/COLM 级别的可复现性承诺。

### 📌 关键字段证据
- **author_lab**: arXiv 2503.18892 作者列表 + GitHub hkust-nlp/simpleRL-reason，首作 Weihao Zeng 与通讯 Junxian He 均为 HKUST-NLP
- **base_model**: arXiv 2503.18892 §1 / Table 1：明确列出 10 个 base model 覆盖 LLaMA3 / Mistral / DeepSeek-Math / Qwen2.5 / Qwen2.5-Math 家族
- **base_algorithm**: arXiv 2503.18892 §方法部分：使用 GRPO + Ray + vLLM 训练栈
- **effective_tricks**: arXiv 2503.18892 §3-4 讨论：format reward 调整 + query difficulty 是跨 base model 稳健的杠杆
- **ineffective_tricks**: arXiv 2503.18892 §4 Observation：length 增长与 aha moment 不强相关 (Figure); format reward 过强有害
- **venue**: COLM 2025 accepted (OpenReview vSMCBUgrQj)
- **reproducibility**: GitHub hkust-nlp/simpleRL-reason + HuggingFace hkust-nlp/simplerl-zoo collection 完整开源

### 🔗 参考来源
- <https://arxiv.org/abs/2503.18892>
- <https://arxiv.org/abs/2503.18892v3>
- <https://arxiv.org/pdf/2503.18892>
- <https://github.com/hkust-nlp/simpleRL-reason>
- <https://huggingface.co/collections/hkust-nlp/simplerl-zoo-67e0fd24c185423c1e3452d1>
- <https://openreview.net/forum?id=vSMCBUgrQj>
- <https://www.alphaxiv.org/overview/2503.18892v3>
- <https://www.semanticscholar.org/paper/SimpleRL-Zoo:-Investigating-and-Taming-Zero-for-in-Zeng-Huang>

---

<a id="dr-grpo-understanding-r1-zero-like-training-a-c"></a>
## Understanding R1-Zero-Like Training: A Critical Perspective
**2025** · COLM 2025 / arXiv 2503.20783 · Sea AI Lab (Singapore) + National University of Singapore + Singapore Management University

> 系统指出 GRPO 目标函数存在两个优化偏置——(1) response-level length bias 源于按 1/|o_i| 归一化，导致错答越来越长、正确响应偏好变短；(2) question-level difficulty bias 源于按 std({R_i}) 归一化，使低方差问题 (过易/过难) 获得更大权重。提出 Dr. GRPO (GRPO Done Right)：同时移除这两项归一化，即可恢复 unbiased PPO 目标 (advantage 用 MC return + 无偏 baseline)。用 Qwen2.5-Math-7B + Dr. GRPO + 27h 8×A100 训练，AIME 2024 达到 43.3% (7B 级别 SOTA)。同时给出对 R1-Zero 的批判性分析：base model 的 pretraining 偏差与 prompt template 对 RL 结果影响巨大，且许多开源 PPO 实现本身就含有 length bias。

### 📄 论文基本信息
- **title** _论文完整标题_: Understanding R1-Zero-Like Training: A Critical Perspective
- **authors** _作者列表_:
- Zichen Liu
- Changyu Chen
- Wenjun Li
- Penghui Qi
- Tianyu Pang
- Chao Du
- Wee Sun Lee
- Min Lin
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: COLM 2025 / arXiv 2503.20783
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_2
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2503.20783
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2503.20783
- **code_repo** _官方代码仓库链接_: https://github.com/sail-sg/understand-r1-zero
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Sea AI Lab (Singapore) + National University of Singapore + Singapore Management University

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 (去偏) / 复现分析 / ablation
- **key_contribution** _核心贡献（1-3 句话）_:

> 系统指出 GRPO 目标函数存在两个优化偏置——(1) response-level length bias 源于按 1/|o_i| 归一化，导致错答越来越长、正确响应偏好变短；(2) question-level difficulty bias 源于按 std({R_i}) 归一化，使低方差问题 (过易/过难) 获得更大权重。提出 Dr. GRPO (GRPO Done Right)：同时移除这两项归一化，即可恢复 unbiased PPO 目标 (advantage 用 MC return + 无偏 baseline)。用 Qwen2.5-Math-7B + Dr. GRPO + 27h 8×A100 训练，AIME 2024 达到 43.3% (7B 级别 SOTA)。同时给出对 R1-Zero 的批判性分析：base model 的 pretraining 偏差与 prompt template 对 RL 结果影响巨大，且许多开源 PPO 实现本身就含有 length bias。
- **research_question** _论文试图回答的核心问题_: R1-Zero 式训练中观察到的 response length 增长与 'aha moment' 是真正的 reasoning 能力涌现，还是被 GRPO 优化目标自身的 bias 人为放大的伪现象？如何用最小修改得到无偏的 group-based RL 目标？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: advantage_normalization、loss_aggregation、reward_design

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RL-zero (pure RL from base model, RLVR，minimalist 无 SFT)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> Dr. GRPO 通过 '减法' 修复 GRPO 的两个偏置：(1) 移除 loss 中的 1/|o_i| 长度归一化——GRPO 原目标是 (1/G) Σ_i (1/|o_i|) Σ_t [...]，Dr. GRPO 把它改为按常量 (如 generation budget / MAX_TOKENS) 归一化，等价于 per-batch-token mean；(2) 移除 advantage 中的 std 归一化——GRPO 用 Â = (R - mean(R))/std(R)，Dr. GRPO 只用 Ã = R - mean(R)。这两项修改使 Dr. GRPO 精确恢复 PPO 的无偏目标 (β=0)，其中 advantage 等价于 MC return 加无偏 baseline。论文进一步发现许多主流 PPO 实现 (OpenRLHF, trl, verl) 的 masked_mean 也隐含 length bias，需要同步修复。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO (显式批评并移除其两个归一化项，最终等价于 unbiased PPO-with-group-baseline)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (mean-only)：Ã_i,t = R(q, o_i) - mean({R(q,o_1), ..., R(q,o_G)})。明确移除 GRPO 中 std({R_i}) 归一化项 (论文 Eq. 4，以红色 xcancel 删除线标注)。论文结论：'both std and |o| should not appear in the RL objective'。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (继承 PPO/GRPO 的 per-token importance ratio，未改动)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric (对称 clip(r, 1-ε, 1+ε))，与 PPO/GRPO 一致，未改动 clipping
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_:

> per-batch-token mean (按常量归一)：等价于 masked_mean(ppo_loss, mask) / MAX_TOKENS 而非 / mask.sum()。这是 Dr. GRPO 的关键修改之一：不再按每条 response 的 |o_i| 除 (per-response length normalization)，而是按固定生成预算 (或 batch 全局 token 数) 归一，从而消除 response-level length bias。
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: no KL (β=0)：Dr. GRPO 与 R1-Zero 方案一致不使用 KL 惩罚，专注于修复 GRPO 自身的目标函数偏置。
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla group (原始 GRPO 式 group sampling，未引入 dynamic sampling)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no — 继承 GRPO 的 critic-free 设计；Dr. GRPO 的无偏推导中 advantage 是 MC return 减无偏 group mean baseline (论文 §3.2 与 Appendix A)。
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable：R(q, o) = 1 if o 含正确最终答案 else 0，基于 Math-Verify (HuggingFace) 的等价性检查
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (论文没有加显式 entropy 项，也不靠 Clip-Higher)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_:

> 主实验: Qwen2.5-Math-7B (得到 Oat-Zero-7B)；附录/对比实验含 Qwen2.5-Math-1.5B、Qwen2.5-1.5B、Qwen2.5-Math-7B-Instruct、Llama-3.2-3B、Llama-3.2-3B-FineMath、DeepSeek-V3-Base
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- AIME 2024
- AMC
- MATH500
- Minerva Math
- OlympiadBench
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Oat-Zero-7B (Qwen2.5-Math-7B + Dr. GRPO) on AIME 2024 = 43.3% (7B 当时 SOTA)；MATH500 = 80.0%；AMC = 62.7%；Minerva = 30.1%；OlympiadBench = 41.0%；Avg = 51.4%。论文 Table 4 (v2)。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> (1) Qwen2.5-Math-7B base → Oat-Zero-7B (Dr. GRPO)：AIME24 16.7 → 43.3 (+26.6)，MATH500 50.6 → 80.0 (+29.4)，Avg 26.5 → 51.4 (+24.9)。论文 Table 4。(2) Dr. GRPO vs GRPO 训练动态 (Qwen2.5-1.5B base，R1 template on MATH)：Fig. 5 显示 Dr. GRPO 在 reward 与 test accuracy 上与 GRPO 持平或更优，但 response length 不再无限增长，错答长度被显著抑制，token efficiency 更高。(3) Appendix C 在 Qwen2.5-1.5B 上做 std / |o| / 二者同时移除的 ablation：三种去偏方案均优于 vanilla GRPO (training reward 和 eval accuracy)。
- **baselines** _对比的 baseline 方法_:
- Qwen2.5-Math-7B (base)
- Qwen2.5-Math-7B-Instruct (45.1 Avg)
- SimpleRL-Zero-7B (AIME24 26.7)
- PRIME-Zero-7B (AIME24 16.7)
- OpenReasoner-Zero-7B (AIME24 13.3)
- vanilla GRPO (在 Qwen2.5-Math-1.5B 和 Qwen2.5-Math-7B 上对照)
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 27 小时 on 8× A100 (minimalist R1-Zero recipe)；Qwen2.5-Math-7B + Dr. GRPO + R1 template + MATH level 3-5 数据
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 27 GPU-hours × 8 A100 = 216 A100 GPU hours 总计；远低于同期 R1-Zero 类复现工作的开销

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> length explosion (特别是错答越来越长)；overthinking (incorrect response 的 token 浪费)；question difficulty bias (低方差 group 被过权重)；open-source PPO 实现中隐含的 length bias (OpenRLHF/trl/verl 的 masked_mean)
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- 移除 loss 中的 1/|o_i| 长度归一化 → 消除 response-level length bias (图 5：错答长度被显著抑制)
- 移除 advantage 中的 std({R_i}) 归一化 → 消除 question-level difficulty bias
- Domain-specific pretraining 提升 RL ceiling (Llama-3.2-3B-FineMath ablation, §3.4)
- 正确的 prompt template 与 base model 匹配 (Qwen2.5-Math 用 no-template 最佳；Llama/DeepSeek 需 R1 template)
- 按常量 (MAX_TOKENS) 归一 masked_mean，取代 per-response 或 per-batch length normalization
- 使用 Math-Verify 的 rule-based reward 保持训练稳定
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 1/|o_i| 长度归一化 (GRPO 原始设计) — 明确有害，制造 length bias 使错答无限变长
- 按 std({R_i}) 归一化 advantage (GRPO 原始设计) — 明确有害，制造 difficulty bias，低方差 group 被过权重
- 对 Qwen2.5 模型应用 R1 template — 反而 'destroy the capability before RL reconstructs it'；Qwen2.5 不套 template 起点更高 (§3.3)
- 开源 PPO 实现中 masked_mean 按 mask.sum() 归一 (OpenRLHF/trl/verl 普遍做法) — 隐式引入 length bias，与 PPO 论文公式不符 (Table 2)
- 将 length 增长直接解读为 long-CoT / self-reflection 能力涌现 — 论文指出这往往只是 length bias 的人为放大现象 (§3.1, §3.4 Llama 例子)
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- normalization (移除 |o|、移除 std、同时移除、都保留的四种组合)
- prompt template (R1 / Qwen-Math / no template)
- base model (Qwen2.5 系列、Llama-3.2-3B、Llama-FineMath、NuminaQA、DeepSeek-V3-Base)
- question set coverage (GSM8K / MATH / AIME pre-2023 等不同难度和规模)
- statistical significance (3 个 random seed 重复)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> yes — 代码、模型权重 (Oat-Zero-7B / 3B / 1.5B HF)、训练脚本、Oat framework 全部开源 (github.com/sail-sg/understand-r1-zero, github.com/sail-sg/oat)。27h 8×A100 的训练配方完全可复现。

### 📌 关键字段证据
- **headline_metric**: arXiv 2503.20783 v2 Table 4：Oat-Zero-7B (Dr. GRPO) AIME24=43.3, AMC=62.7, MATH500=80.0, Minerva=30.1, OlympiadBench=41.0, Avg=51.4
- **vs_grpo_delta**: arXiv 2503.20783 v2 Table 4：Qwen2.5-Math-7B base (16.7, 38.6, 50.6, 9.9, 16.6, 26.5) vs Oat-Zero-7B (43.3, 62.7, 80.0, 30.1, 41.0, 51.4)；Figure 5 展示 GRPO vs Dr. GRPO 训练动态对比 (Qwen2.5-1.5B on MATH)
- **training_steps**: arXiv 2503.20783 §1 Abstract/Introduction: '27 hours compute on 8× A100 GPUs'，与 GitHub README 一致
- **advantage_computation**: arXiv 2503.20783 v2 §3.2 Equation 4：Ã_i,t = R - mean(R)，std(R) 被红色 xcancel 删除
- **loss_aggregation**: arXiv 2503.20783 v2 §3.2 Listing 1：绿色行 'return (tensor*mask).sum(axis=-1)/MAX_TOKENS' 取代红色行的 mask.sum 归一
- **stability_issue_addressed**: arXiv 2503.20783 v2 §3.1 与 Figure 1 右图：Dr. GRPO 显示 'prevents the model from generating progressively longer incorrect responses'
- **ineffective_tricks**: arXiv 2503.20783 v2 §3.1 与 Table 2：length bias 存在于 OpenRLHF / trl / verl 的 PPO 实现；§3.3 Qwen2.5 + template 反而破坏 base 能力
- **effective_tricks**: arXiv 2503.20783 v2 §3.2 (Dr. GRPO)、§3.3 (template-model pairing)、§3.4 (domain-specific pretraining improves RL ceiling)
- **venue**: arXiv 2503.20783v2 第一页脚注 'Published as a conference paper at COLM 2025'
- **base_model**: arXiv 2503.20783 §1 Abstract：'achieves 43.3% accuracy on AIME 2024 with a 7B base model' + Table 4 第一列标注 Qwen2.5-Math-7B
- **reward_source**: arXiv 2503.20783 v2 §3.2：使用 Math-Verify 做 rule-based R=1/0

### 🔗 参考来源
- <https://arxiv.org/abs/2503.20783>
- <https://arxiv.org/abs/2503.20783v2>
- <https://arxiv.org/html/2503.20783>
- <https://arxiv.org/html/2503.20783v2>
- <https://arxiv.org/pdf/2503.20783v2>
- <https://github.com/sail-sg/understand-r1-zero>
- <https://github.com/sail-sg/oat>
- <https://openreview.net/forum?id=5PAF7PAY2Y>
- <https://huggingface.co/papers/2503.20783>
- <https://www.marktechpost.com/2025/03/22/sea-ai-lab-researchers-introduce-dr-grpo-a-bias-free-reinforcement-learning-method-that-enhances-math-reasoning-accuracy-in-large-language-models-without-inflating-responses/>

---

<a id="open-reasoner-zero-open-reasoner-zero-an-open-source-appro"></a>
## Open-Reasoner-Zero: An Open Source Approach to Scaling Up Reinforcement Learning on the Base Model
**2025** · arXiv 2503.24290 (2025-03) / NeurIPS 2025 (后被接收) · StepFun + Tsinghua University (Jingcheng Hu 为 Tsinghua 博士生，在 StepFun 实习期间完成本工作)

> 提出 Open-Reasoner-Zero (ORZ) —— 首个完全开源的大规模 reasoning RL 训练配方。核心发现: (1) vanilla PPO + GAE(λ=1,γ=1) + rule-based reward + **完全移除 KL regularization** 就能在 Qwen2.5-32B base 上复现 DeepSeek-R1-Zero 的 reasoning scaling 现象，无需任何复杂 trick；(2) PPO 明显优于 GRPO，GRPO 在约 240 step 发生训练崩溃而 PPO 保持稳定；(3) 在相同 base 模型 Qwen2.5-32B 上，ORZ 在 AIME 2024 / MATH 500 / GPQA Diamond 全面超过 DeepSeek-R1-Zero-Qwen-32B，且训练步数仅 1/10；(4) 完整开源代码、数据 (ORZ-57k/129k)、模型权重 (0.5B/1.5B/7B/32B)、critic 权重、训练配方，是目前最具可复现性的 RLVR baseline 之一。

### 📄 论文基本信息
- **title** _论文完整标题_: Open-Reasoner-Zero: An Open Source Approach to Scaling Up Reinforcement Learning on the Base Model
- **authors** _作者列表_:
- Jingcheng Hu
- Yinmin Zhang
- Qi Han
- Daxin Jiang
- Xiangyu Zhang
- Heung-Yeung Shum
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2503.24290 (2025-03) / NeurIPS 2025 (后被接收)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2503.24290
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2503.24290
- **code_repo** _官方代码仓库链接_: https://github.com/Open-Reasoner-Zero/Open-Reasoner-Zero
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: StepFun + Tsinghua University (Jingcheng Hu 为 Tsinghua 博士生，在 StepFun 实习期间完成本工作)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: PPO 变体 / 复现 / ablation (首个开源复现 R1-Zero scaling 的大规模 reasoning RL 实现，核心发现是 vanilla PPO + 简单配方足以复现)
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 Open-Reasoner-Zero (ORZ) —— 首个完全开源的大规模 reasoning RL 训练配方。核心发现: (1) vanilla PPO + GAE(λ=1,γ=1) + rule-based reward + **完全移除 KL regularization** 就能在 Qwen2.5-32B base 上复现 DeepSeek-R1-Zero 的 reasoning scaling 现象，无需任何复杂 trick；(2) PPO 明显优于 GRPO，GRPO 在约 240 step 发生训练崩溃而 PPO 保持稳定；(3) 在相同 base 模型 Qwen2.5-32B 上，ORZ 在 AIME 2024 / MATH 500 / GPQA Diamond 全面超过 DeepSeek-R1-Zero-Qwen-32B，且训练步数仅 1/10；(4) 完整开源代码、数据 (ORZ-57k/129k)、模型权重 (0.5B/1.5B/7B/32B)、critic 权重、训练配方，是目前最具可复现性的 RLVR baseline 之一。
- **research_question** _论文试图回答的核心问题_: 最简单的 RL 配方 (vanilla PPO + rule reward + 无 KL) 是否足以在 base model 上复现 R1-Zero 式 reasoning scaling？PPO 相对 GRPO 的稳定性优势来自何处？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: kl_regularization、critic、sampling、reward_design

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RL-zero (直接从 base model 开始的纯 RLVR，无 SFT warm-up，无 instruction tuning)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> ORZ 基于 vanilla PPO 但做若干关键简化以验证 minimalism 假设: (1) **完全移除 KL regularization**——不加 KL penalty 也不加 KL loss，对应 β=0；(2) **GAE λ=γ=1**，即优势退化为 Â_t = R - V_φ(s_t)，跨 token 等价于最终 reward 减去 per-state value 预测，避免 TD 误差累积；(3) **独立 critic 网络** (policy/value 不共享权重)，value head 从 U(-√5, √5) 随机初始化，每 iteration 做 12 步 mini-batch 优化；(4) **严格 on-policy**，一次 generation 对应一次 policy update，128 prompt × 64 response/prompt，temperature=top_p=1.0；(5) **对称 clipping ε=0.2** (PPO 标准，无 clip-higher)；(6) **rule-based binary reward** 从 <answer></answer> 标签抽取答案做 exact match (1/0)，无 format reward；(7) **无 entropy bonus / 无 adaptive clipping**。论文核心 ablation 证明: λ=0.95 会导致长度动力学坍塌；KL penalty 与 KL loss 都会降低稳定性；7.5k MATH-train 规模过小时训练早早 plateau，57k 数据持续改善。PPO vs GRPO 的差异归因于 learned critic 能识别 repetitive pattern 并给其低 value，GRPO 因缺乏 per-token value 难以区分 repetitive loop 中的 'correct' 样本与真正正确样本，导致 240 step 附近 reward collapse 与 repetition rate 飙升至 1.0。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: PPO (标准 actor-critic clipped surrogate)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> GAE with value network, λ=1, γ=1 (退化形式): Â_t = R - V_φ(s_t)，其中 R 为 trajectory final rule-based reward，V_φ 为独立 critic 的逐 state 预测。这是 PPO 的 value-based advantage，与 GRPO 的 group-relative 完全不同。value loss 为 ½(V_φ(s_t) - R)²，token-level 应用于整个 sequence。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (标准 PPO ρ_t(θ) = π_θ(a_t|s_t) / π_θ_old(a_t|s_t) 逐 token 计算)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric (ε=0.2) —— 标准 PPO 对称 clip，非 DAPO 式 clip-higher。论文 ablation 显示此设置已足够稳定
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean (PPO 标准 token-level 平均，未使用 DAPO 式全局 token 归一化，也非 per-sequence)
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_:

> no KL (β=0, 同时移除 KL penalty 项和 KL loss 项)。论文核心声明: 'obviates the need to navigate KL regularization' 且 'lowers computational overhead and memory usage'。Ablation 显示 KL removal 相比 KL-loss 和 KL-penalty 变体均提升稳定性。
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> vanilla on-policy group (128 unique prompts × 64 responses/prompt = 8192 rollouts/step)，temperature=top_p=1.0，严格一次生成对应一次 policy 更新，无 DAPO 式 all-correct/all-wrong group 跳过，无 curriculum
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_:

> yes (独立 value network，policy/value 不共享 backbone；value head 从 U(-√5, √5) 初始化；每步 12 mini-batch critic 更新，critic LR = 5e-6 vs policy LR = 1e-6)。论文强调这是 PPO 胜过 GRPO 的关键：learned critic 能识别 repetitive 模式并赋低 value
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> rule-based verifiable: 从 <answer>...</answer> 标签抽取答案，与 ground truth 做 exact match，命中给 1 否则给 0。无 format reward (即使使用结构化推理 prompt 也不奖励格式)，无 process reward，无 learned RM
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (明确不使用 entropy bonus，也无 adaptive clipping；熵维持通过 temperature=1.0 的 high entropy 采样 + PPO 对称 clip 防止崩塌)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen2.5-32B base (主实验) + Qwen2.5-0.5B/1.5B/7B base (scaling 验证)
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: AIME 2024 (pass@1)、MATH-500、GPQA-Diamond
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> ORZ-32B on Qwen2.5-32B base: AIME 2024 = 48.1% / MATH-500 = 92.2% / GPQA-Diamond = 55.5%；ORZ-7B on Qwen2.5-7B base: AIME 2024 = 17.9% / MATH-500 = 81.4% / GPQA-Diamond = 36.6%。论文 Table / Figure 3
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> vs DeepSeek-R1-Zero-Qwen-32B (相同 base 的 GRPO-based 实现): AIME 2024 48.1 vs 47.0 (+1.1)，MATH-500 92.2 vs 91.6 (+0.6)，GPQA-Diamond 55.5 vs 55.0 (+0.5)，全部指标略胜但训练步数仅 1/10。vs GRPO 稳定性: 论文 Figure 7 显示 GRPO 在约 240 step 出现严重训练坍塌 (reward collapse + repetition rate 飙升至 1.0)，同条件下 PPO 保持稳定。
- **baselines** _对比的 baseline 方法_:
- DeepSeek-R1-Zero-Qwen-32B (相同 base 的 GRPO-based SOTA baseline)
- GRPO-based 变体 (相同代码框架下的 ablation 对比，用于展示训练崩溃)
- PPO + KL penalty variant (ablation)
- PPO + KL loss variant (ablation)
- PPO with GAE λ=0.95 (ablation)
- **training_steps** _总训练 step 数 / token 数 / sample 数_:

> ORZ-32B 相比 DeepSeek-R1-Zero-Qwen-32B 仅需 1/10 训练步数即可超过其性能；具体数字未在 README 简介披露，论文内提及 step count 与 response length 曲线持续增长而未 plateau [uncertain: 精确 step 数字]

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> (1) GRPO 训练崩溃 (Figure 7 所示 240 step reward collapse + repetition rate → 1.0) 通过切换到带 learned critic 的 PPO 解决；(2) 长度动力学坍塌 (GAE λ=0.95 会导致) 通过 λ=1 解决；(3) KL regularization 带来的不稳定——论文 ablation 显示 KL loss / KL penalty 都比 KL=0 差；(4) 数据规模不足导致早期 plateau——用 57k/129k 数据替代 7.5k MATH-train 解决；(5) repetitive 模式被错误 reinforcement—learned critic 识别并给低 value
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- 移除 KL regularization 完全 (β=0，无 KL penalty + 无 KL loss) —— ablation 证实相比两种 KL 变体更稳定
- GAE λ=1, γ=1 (优势退化为 R - V_φ) —— ablation 证实优于 λ=0.95
- Independent critic (policy/value 不共享 backbone) —— 论文声明是 PPO 胜 GRPO 的关键
- Rule-based binary reward with <answer></answer> 抽取 —— 简单稳定，无 reward hacking
- 严格 on-policy (一次 generation = 一次 update) —— 保证 PPO ratio 假设成立
- 对称 clip ε=0.2 (标准 PPO，无 clip-higher) —— 证实无需 DAPO 式 asymmetric
- 无 entropy bonus，无 adaptive clipping —— 证实不必要
- Scaling 数据 57k → 129k (ORZ-57k/ORZ-129k 两个 release) —— 持续 scaling 的关键
- Temperature = top_p = 1.0 高熵采样 —— 维持探索
- Value head 从 U(-√5, √5) 随机初始化 —— 独立 critic 的初始化方案
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- KL regularization (KL penalty 与 KL loss 均降低稳定性) —— 论文核心反面声明
- GAE λ=0.95 (默认 PPO 设置) —— 会导致长度动力学坍塌，论文 ablation 证实必须设为 λ=1
- GRPO 作为 base algorithm —— 论文 Figure 7 展示 GRPO 在 240 step 发生训练崩溃 (reward collapse + repetition rate 飙升至 1.0)，归因于无 learned critic 无法识别 repetitive pattern
- 7.5k MATH-train 规模数据 —— 过小导致早期 plateau，必须 scale 到 ~57k
- Format reward (结构化推理 prompt 的格式奖励) —— 论文不使用，显式避免
- Entropy bonus —— 不使用
- Adaptive clipping —— 不使用
- Process Reward Model / Learned RM —— 不使用
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- KL handling (no KL vs KL loss vs KL penalty)
- GAE λ (1.0 vs 0.95)
- Data scale (7.5k vs 57k vs 129k)
- Model size (0.5B, 1.5B, 7B, 32B scaling)
- PPO vs GRPO (稳定性对比 Figure 7)
- Critic architecture (shared vs independent)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> yes — 完全开源: GitHub Open-Reasoner-Zero/Open-Reasoner-Zero (基于 OpenRLHF + vLLM + DeepSpeed + Ray)，Hugging Face 发布 ORZ-0.5B/1.5B/7B/32B 全尺寸模型权重、critic 权重、训练配方、129k 训练数据 (orz_math_72k_collection_extended)。是目前最具可复现性的 reasoning RL 开源实现之一，常被作为 open-source baseline

### 📌 关键字段证据
- **key_contribution**: arXiv 2503.24290 Abstract: 'vanilla PPO with GAE (λ=1, γ=1) and straightforward rule-based rewards, without any KL regularization, is sufficient to scale up both benchmark performance and response length'
- **base_algorithm**: arXiv 2503.24290 §Method Equation 2: min(ρ_t(θ)Â_t, clip(ρ_t(θ), 1-ε, 1+ε)Â_t) — 标准 PPO clipped surrogate
- **advantage_computation**: arXiv 2503.24290 §Method Equation 4: Â_t = R - V_φ(s_t) (GAE 退化 λ=γ=1)
- **kl_handling**: arXiv 2503.24290 §Method 明确声明: 'We explicitly remove KL-penalty and KL-loss terms'
- **headline_metric**: arXiv 2503.24290 Table / Figure 3: ORZ-32B AIME 2024 = 48.1, MATH-500 = 92.2, GPQA Diamond = 55.5; ORZ-7B AIME 2024 = 17.9, MATH-500 = 81.4, GPQA Diamond = 36.6
- **vs_grpo_delta**: arXiv 2503.24290: ORZ-32B vs DeepSeek-R1-Zero-Qwen-32B: AIME 48.1 vs 47.0, MATH500 92.2 vs 91.6, GPQA-D 55.5 vs 55.0, 训练步数 1/10。Figure 7 展示 GRPO 在 ~240 step 发生 reward collapse 与 repetition rate → 1.0
- **reward_source**: arXiv 2503.24290: binary rule-based reward 从 <answer></answer> 标签抽取
- **critic_used**: arXiv 2503.24290: 'policy and critic networks do not share weights', 'value head randomly initialized from U(-√5, √5)', critic LR = 5e-6，12 mini-batch 优化
- **sampling_strategy**: arXiv 2503.24290: '128 unique prompts per generation step, 64 responses per prompt, temperature and top-p both 1.0, strict on-policy'
- **ineffective_tricks_KL**: arXiv 2503.24290 §Ablation: KL removal > KL-loss > KL-penalty 稳定性排序
- **ineffective_tricks_lambda**: arXiv 2503.24290 §Ablation: 'λ=1.0 outperforms λ=0.95, with latter showing collapsed length dynamics'
- **effective_tricks_PPO_vs_GRPO**: arXiv 2503.24290 §Method: 'PPO achieves notably more robust advantage estimation compared to GRPO. Lacking a dedicated value network, GRPO struggles to distinguish genuinely correct responses from those occurring within negative patterns'

### 🔗 参考来源
- <https://arxiv.org/abs/2503.24290>
- <https://arxiv.org/pdf/2503.24290>
- <https://arxiv.org/html/2503.24290>
- <https://arxiv.org/abs/2503.24290v1>
- <https://github.com/Open-Reasoner-Zero/Open-Reasoner-Zero>
- <https://huggingface.co/papers/2503.24290>
- <https://huggingface.co/datasets/Open-Reasoner-Zero/orz_math_72k_collection_extended>
- <https://huggingface.co/Open-Reasoner-Zero/Open-Reasoner-Zero-0.5B>
- <https://openreview.net/pdf?id=NFM8F5cV0V>
- <https://www.marktechpost.com/2025/02/24/open-reasoner-zero-an-open-source-implementation-of-large-scale-reasoning-oriented-reinforcement-learning-training/>

---

<a id="vapo-vapo-efficient-and-reliable-reinforceme"></a>
## VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks
**2025** · arXiv preprint · ByteDance Seed（Qiying Yu 兼 SIA-Lab of Tsinghua AIR & ByteDance Seed）

> ByteDance Seed 提出 Value-based Augmented PPO (VAPO)，正面回应 critic-free 路线（DAPO/GRPO）并论证 value network 对长链式推理 (long CoT) 仍然有效。在 Qwen2.5-32B 上通过 7 项系统性改进（Value-Pretraining、Decoupled-GAE、Length-adaptive GAE、Clip-Higher、Token-level Policy Gradient Loss、Positive Example LM Loss、Group-Sampling），AIME24 达到 60.4 pass@32，超 DeepSeek-R1-Zero-Qwen-32B (47) 和 DAPO (50) 均 >10 点；5000 步内达到 SOTA，三次重复实验零崩溃。

### 📄 论文基本信息
- **title** _论文完整标题_: VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks
- **authors** _作者列表_:
- Yu Yue
- Yufeng Yuan
- Qiying Yu
- Xiaochen Zuo
- Ruofei Zhu
- Wenyuan Xu
- Jiaze Chen
- Chengyi Wang
- TianTian Fan
- Zhengyin Du
- Xiangpeng Wei
- Xiangyu Yu
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2504.05118
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2504.05118
- **code_repo** _官方代码仓库链接_: https://github.com/verl-project/verl
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: ByteDance Seed（Qiying Yu 兼 SIA-Lab of Tsinghua AIR & ByteDance Seed）

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: PPO 变体
- **key_contribution** _核心贡献（1-3 句话）_:

> ByteDance Seed 提出 Value-based Augmented PPO (VAPO)，正面回应 critic-free 路线（DAPO/GRPO）并论证 value network 对长链式推理 (long CoT) 仍然有效。在 Qwen2.5-32B 上通过 7 项系统性改进（Value-Pretraining、Decoupled-GAE、Length-adaptive GAE、Clip-Higher、Token-level Policy Gradient Loss、Positive Example LM Loss、Group-Sampling），AIME24 达到 60.4 pass@32，超 DeepSeek-R1-Zero-Qwen-32B (47) 和 DAPO (50) 均 >10 点；5000 步内达到 SOTA，三次重复实验零崩溃。
- **research_question** _论文试图回答的核心问题_: 在 long-CoT 数学推理场景下，value network 真的像 critic-free 派系宣称的那样学不动吗？若能针对 value bias、异构序列长度、奖励稀疏这三大痛点对症下药，基于 value 的 PPO 能否反超无 critic 的 GRPO/DAPO？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_:
- critic
- clipping
- loss_aggregation
- advantage_normalization
- sampling
- reward_design

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> VAPO 以 PPO 为基座，针对长 CoT 场景的三大挑战（value model bias、sequence 长度异构、奖励稀疏）引入 7 项修改。(1) Value-Pretraining：用固定策略采样，以 Monte-Carlo return 预训练 critic 直到 value loss 与 explained variance 充分低，解决 value collapse；(2) Decoupled-GAE：critic 用 λ=1.0（无偏），policy 用 λ=0.95（收敛更快）分别优化；(3) Length-adaptive GAE：policy 侧的 λ 按序列长度自适应，λ=1-1/(α·l), α=0.05，短/长序列均衡；(4) Clip-Higher：不对称 clipping ε_low=0.2、ε_high=0.28；(5) Token-level Policy Gradient Loss：对所有 token 均匀加权，长序列 token 不被稀释；(6) Positive Example LM Loss：对正确 rollout 额外加 NLL 项，μ=0.1 权重补偿奖励稀疏；(7) Group-Sampling：512 prompt × 16 samples/prompt 提供丰富对比信号。base model Qwen2.5-32B（无 SFT 数据）。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: PPO

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: GAE with value——使用 value network 做 GAE，critic 与 policy 解耦（Decoupled-GAE，λ_critic=1.0, λ_policy=0.95），policy 侧进一步做长度自适应 λ_policy = 1 - 1/(α·l), α=0.05
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: asymmetric (clip-higher)——ε_low=0.2, ε_high=0.28，放宽上界以鼓励低概率 token 探索
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean——Token-level Policy Gradient Loss，在整个 batch 上对所有 token 均匀加权（L = -1/Σ|o_i| · ΣΣ min(ratio·Â, clip(...)) ），长序列不被 sample-level 平均稀释
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: Group-Sampling——512 prompt 每个采样 16 次（非高 prompt 多样性路线），提供更丰富的组内对比信号
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: yes——价值网络为核心组件，经 Value-Pretraining 后用 Decoupled-GAE + Length-adaptive GAE 进行优势估计；actor lr 1e-6，critic lr 2e-6，value warmup 50 步
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable（数学题答案正确性的 0/1 可验证奖励） + 对正确轨迹的 NLL LM loss（Positive Example LM Loss，μ=0.1）作为辅助监督
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: clip-higher induced——通过 ε_high=0.28 的非对称上界维持熵，无显式 entropy term

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen2.5-32B (pre-trained, 无 SFT 数据)
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: AIME 2024 (pass@32, temperature=1.0, top_p=0.7)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_: AIME24 60.4 (pass@32)；三次重复实验稳定在 60-61，零训练崩溃；5000 步达 SOTA
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> AIME24：VAPO 60.4 vs DeepSeek-R1-Zero-Qwen-32B 47，+13 点；vs DAPO 50，+10 点；vs vanilla PPO 5，+55 点。训练效率：60% 的步数达到 DAPO 水平（50 分），5000 步达到 60 分（DAPO 需 10000+ 步）。
- **baselines** _对比的 baseline 方法_: Vanilla PPO、DeepSeek-R1-Zero-Qwen-32B、DAPO
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 5000 训练步达到 SOTA；batch size 8192 prompt，mini-batch 512；value warmup 50 步

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> value network 学不动长 CoT 信用分配 + 训练崩溃——同时缓解 value model bias (Value-Pretraining)、异构序列长度下的优势估计偏差 (Length-adaptive GAE + Decoupled-GAE)、奖励稀疏 (Positive Example LM Loss)，结果是三次重复实验零崩溃且稳定达到 60-61
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Value-Pretraining：无此 trick VAPO 仅得 11 (-49 点)，对避免 value collapse 至关重要
- Decoupled-GAE (λ_critic=1.0, λ_policy=0.95)：无此 trick 降至 33 (-27 点)
- Length-adaptive GAE (λ=1-1/(α·l), α=0.05)：无此 trick 降至 45 (-15 点)
- Clip-Higher (ε_low=0.2, ε_high=0.28)：无此 trick 降至 46 (-14 点)
- Token-level Policy Gradient Loss：无此 trick 降至 53 (-7 点)
- Positive Example LM Loss (μ=0.1)：无此 trick 降至 54 (-6 点)
- Group-Sampling (512 prompt × 16 samples)：无此 trick 降至 55 (-5 点)
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- critic (Value-Pretraining)
- advantage estimation (Decoupled-GAE, Length-adaptive GAE)
- clipping (Clip-Higher)
- loss aggregation (Token-level loss)
- reward/LM auxiliary (Positive Example LM Loss)
- sampling (Group-Sampling)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: partial

### 📌 关键字段证据
- **title**: arXiv 2504.05118 abstract page
- **authors**: arXiv 2504.05118 author list (Core Algorithm Team: Yu Yue et al.)
- **author_lab**: arXiv 2504.05118 affiliation footer: ByteDance Seed; Qiying Yu also SIA-Lab of Tsinghua AIR
- **headline_metric**: arXiv 2504.05118 Table 1 & Abstract: AIME24 60.4, 5000 steps, 三次重复 60-61
- **vs_grpo_delta**: arXiv 2504.05118 Table 1: Vanilla PPO 5, DeepSeek-R1-Zero-Qwen-32B 47, DAPO 50, VAPO 60
- **effective_tricks**: arXiv 2504.05118 Table 1 ablation: w/o Value-Pretraining 11, w/o Decoupled-GAE 33, w/o Length-adaptive GAE 45, w/o Clip-Higher 46, w/o Token-level Loss 53, w/o Positive Example LM Loss 54, w/o Group-Sampling 55, full VAPO 60
- **clip_strategy**: arXiv 2504.05118: Clip-Higher ε_low=0.2, ε_high=0.28
- **advantage_computation**: arXiv 2504.05118: Decoupled-GAE λ_critic=1.0 λ_policy=0.95；Length-adaptive GAE λ_policy=1-1/(α·l), α=0.05
- **critic_used**: arXiv 2504.05118: Value-Pretraining (MC return pretrain critic), actor lr 1e-6 critic lr 2e-6, value warmup 50 step
- **loss_aggregation**: arXiv 2504.05118: Token-level Policy Gradient Loss formula L=-1/Σ|o_i|·ΣΣmin(r·Â, clip(·))
- **reward_source**: arXiv 2504.05118: rule-based verifiable reward + Positive Example LM Loss (NLL on correct trajectories) with μ=0.1
- **sampling_strategy**: arXiv 2504.05118: Group-Sampling 512 prompts × 16 samples each
- **base_model**: arXiv 2504.05118: Qwen2.5-32B pre-trained, 无 SFT 数据
- **training_steps**: arXiv 2504.05118: 5000 steps, batch 8192 prompts, mini-batch 512, value warmup 50
- **stability_issue_addressed**: arXiv 2504.05118 摘要: 'reaches SOTA in 5000 steps with no training crashes', three repeated runs 60-61

### 🔗 参考来源
- <https://arxiv.org/abs/2504.05118>
- <https://arxiv.org/html/2504.05118v2>
- <https://arxiv.org/pdf/2504.05118>
- <https://www.alphaxiv.org/overview/2504.05118v3>
- <https://www.marktechpost.com/2025/04/10/bytedance-introduces-vapo-a-novel-reinforcement-learning-framework-for-advanced-reasoning-tasks/>
- <https://github.com/verl-project/verl>

---

<a id="seed1-5-thinking-seed15-thinking-advancing-superb-reaso"></a>
## Seed1.5-Thinking: Advancing Superb Reasoning Models with Reinforcement Learning
**2025** · arXiv preprint (2025-04) · ByteDance Seed

> ByteDance Seed 的 200B 总参 / 20B 激活 MoE 推理模型技术报告。首次在同一工业级 pipeline 中同时部署 VAPO（价值函数驱动，actor-critic 框架的 SOTA）与 DAPO（无价值函数，policy-gradient 框架的 SOTA）两种 long-CoT RL 算法并给出平行对照，系统化地总结了 6 项 long-CoT 稳定性技术（Value-Pretraining、Decoupled-GAE、Length-adaptive GAE、Clip-Higher、Token-level Loss、Positive-Example LM Loss）以及双层奖励验证体系（Seed-Verifier + Seed-Thinking-Verifier），并配套提出 Streaming Rollout System (SRS) 基础设施。

### 📄 论文基本信息
- **title** _论文完整标题_: Seed1.5-Thinking: Advancing Superb Reasoning Models with Reinforcement Learning
- **authors** _作者列表_:

> ByteDance Seed 团队（论文列出 270+ 位作者，主要贡献者包括 Jiaze Chen, Tiantian Fan, Ruofei Zhu, Xiangpeng Wei, YuXuan Wang, Mofan Zhang, Yu Yue, Lingjun Liu, Hongli Yu 等；通讯作者包含 Seed 团队负责人 Lin Yan 等）
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2025-04)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2504.13914
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2504.13914
- **code_repo** _官方代码仓库链接_: https://github.com/ByteDance-Seed/Seed-Thinking-v1.5 （仅公开 BeyondAIME 等评测集；模型权重未开源，可通过火山方舟 https://www.volcengine.com/experience/ark 试用）
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: ByteDance Seed

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: 工业级 tech report / 系统 + 算法（VAPO + DAPO 组合训练）
- **key_contribution** _核心贡献（1-3 句话）_:

> ByteDance Seed 的 200B 总参 / 20B 激活 MoE 推理模型技术报告。首次在同一工业级 pipeline 中同时部署 VAPO（价值函数驱动，actor-critic 框架的 SOTA）与 DAPO（无价值函数，policy-gradient 框架的 SOTA）两种 long-CoT RL 算法并给出平行对照，系统化地总结了 6 项 long-CoT 稳定性技术（Value-Pretraining、Decoupled-GAE、Length-adaptive GAE、Clip-Higher、Token-level Loss、Positive-Example LM Loss）以及双层奖励验证体系（Seed-Verifier + Seed-Thinking-Verifier），并配套提出 Streaming Rollout System (SRS) 基础设施。
- **research_question** _论文试图回答的核心问题_:

> 如何用 RL 在一个相对小而快的 MoE 上（20B/200B）同时达成 AIME / Codeforces / GPQA 等 reasoning 顶尖分数以及通用非推理任务的胜率优势？工业级 long-CoT RL 需要哪些稳定性技术？价值函数方法（VAPO）与无价值函数方法（DAPO）哪个更适合大规模 MoE？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_:
- sampling
- clipping
- advantage_normalization
- kl_regularization
- loss_aggregation
- reward_design
- critic
- infra

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: SFT+RL（400k SFT 后进入 RL，RL 同时覆盖可验证与非可验证数据）
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 整体为 SFT → RL 两阶段。SFT 使用 400k 高质样本（300k verifiable + 100k non-verifiable）训 2 epoch。RL 阶段同时部署两套框架：VAPO（带 value model 的 actor-critic，配套 Value-Pretraining 对齐 π_sft、Decoupled-GAE λ_value=1.0/λ_policy=0.95、Length-adaptive GAE λ=1−1/(α·l)、Clip-Higher、Token-level Loss、Positive-Example LM Loss）与 DAPO（无 critic，同样使用 Clip-Higher + Token-level Loss + Dynamic Sampling + Overlong Reward Shaping），两者都是从 GRPO/PPO 家族改进而来、专门针对 long-CoT 稳定性的 SOTA 代表。数据上区分可验证（STEM+code+logic，~100k）与非可验证（创意写作/QA/翻译等，~100k），前者由 Seed-Verifier（规则）+ Seed-Thinking-Verifier（学习型 CoT 判决器，测试集 99.3% 准确率）给二值奖励，后者由 pairwise generative reward model 给偏好奖励。配套 Streaming Rollout System (SRS) 解耦 rollout 与训练，动态混合 on/off-policy，配合 TP/EP/CP + FSDP + KARP 序列重排、FP8、layer-wise recompute、optimizer offload。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: hybrid VAPO + DAPO（两者均派生自 PPO/GRPO 家族；VAPO 属于 actor-critic PPO 变体，DAPO 属于 value-free GRPO 变体）

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> VAPO 路径：GAE with value（Decoupled-GAE，λ_value=1.0 用于无偏 value 回归，λ_policy=0.95 用于策略更新；Length-adaptive GAE 令 λ_policy=1−1/(α·l) 随 response 长度 l 自适应以在长序列上均匀分配 TD 误差）。DAPO 路径：group-relative（无 value 网络，组内相对 advantage）。两者均属于 long-CoT 场景下的优势估计改造。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level（VAPO 与 DAPO 均采用 token-level policy loss 而非 sequence-level，长 CoT 下可防止长样本梯度稀释）
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: asymmetric Clip-Higher（ε_low < ε_high），显式保留低概率 token 的上探空间、抑制 entropy collapse；VAPO 与 DAPO 共用此策略
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean（Token-level Loss；并对 VAPO 额外加 Positive-Example LM Loss L = L_PPO + μ·L_NLL，系数 μ 作用于正样本 NLL）
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> Dynamic sampling + 过滤 all-correct/all-wrong 组（沿用 DAPO 的核心思想）；Streaming Rollout System (SRS) 解耦 rollout 与模型更新，支持 on/off-policy 动态混合比例；FP8 精度在 rollout 阶段动态调度；训练数据做难度过滤（worst-of-N 全错的样本移除）
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: yes 在 VAPO 路径（需要 value model，并做 Value-Pretraining：用 π_sft 采样 + MC return 来预先对齐 value，消除冷启 bias）; no 在 DAPO 路径（无 critic，纯 policy-gradient）——这是报告的关键对照
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> mixed。(a) 可验证问题：Seed-Verifier（人工规则打分，训练集 >98% 但测试集仅 82.7% 准确率，边界 case 不稳）+ Seed-Thinking-Verifier（学习型 thinking verifier，对 question/reference/response 三元组输出 YES/NO 判决，测试集 99.3% 准确率，解决 reward hacking、等价答案歧义与 corner case）。(b) 非可验证问题：pairwise generative reward model，评判两个回答的相对优劣、避免过早收敛 (premature collapse)。(c) code 问题用 unit test 做 rule-based 验证。
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: 主要通过 Clip-Higher 隐式诱导（对低概率 token 放宽上界），论文强调这是长 CoT 下防 entropy collapse 的关键；未见独立 entropy bonus 作为主要手段

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Seed1.5-Thinking（自研 MoE，20B 激活 / 200B 总参）。消融实验另用 Qwen2.5-32B-Dense 与 Seed-150B-MoE 做 VAPO vs DAPO 的平行对照。
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- AIME 2024
- AIME 2025
- BeyondAIME (ByteDance 新发布的 100 题高难 AIME 变种)
- HMMT 2025 [uncertain]
- GPQA Diamond
- Codeforces (Div.2+)
- LiveCodeBench v5 (2024.08–2025.02)
- SWE-bench Verified
- Aider Polyglot [uncertain]
- HumanEval-Pro [uncertain]
- MMLU-Pro [uncertain]
- SimpleQA [uncertain]
- Arena-style human pairwise (非推理胜率)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> AIME 2024 pass@1 = 86.7%；AIME 2025 pass@1 = 74.0%；BeyondAIME = 48.0%；GPQA Diamond = 77.3%；Codeforces pass@8 = 55.0%；LiveCodeBench v5 = 64.9%；SWE-bench Verified = 47.0%；在非推理任务的 human pairwise 胜率比 DeepSeek-R1 高 8%。数学类为 32 次采样平均，GPQA 为 8 次采样平均。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 相对原始 GRPO/PPO：论文 Table 4 平行对照显示——Qwen2.5-32B-Dense 上 AIME 2024 pass@1：DAPO 50% vs VAPO 60%；Seed-150B-MoE 上 AIME 2024 pass@1：DAPO 73% vs VAPO 79%。即在完全相同的 rollout/reward/infra 下 VAPO（价值函数路径）比 DAPO（无价值函数路径）高约 6–10 个百分点，且二者均显著高于朴素 GRPO baseline（原报告未给朴素 GRPO 完整数值，但讨论中强调二者均是当前各自框架的 SOTA，是对 GRPO 的直接升级）。[uncertain: 对朴素 GRPO 的精确差值]
- **baselines** _对比的 baseline 方法_:
- DeepSeek-R1
- OpenAI o1
- OpenAI o3-mini (medium/high)
- Claude 3.7 Sonnet (thinking)
- Gemini 2.5 Pro [uncertain]
- Qwen2.5-32B-Dense (VAPO vs DAPO 对照)
- Seed-150B-MoE (VAPO vs DAPO 对照)

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:
- entropy collapse（Clip-Higher 抑制）
- length explosion / reward-length 不均（Length-adaptive GAE + Token-level Loss）
- value model 冷启 bias（Value-Pretraining，用 π_sft + MC return 对齐 value）
- long-CoT 梯度稀释（Token-level Loss + Decoupled-GAE）
- reward hacking / 等价答案误判（Seed-Thinking-Verifier 替代纯规则）
- MoE 专家负载不均（KARP 序列重排做 mini-batch 级负载均衡）
- on-/off-policy divergence（SRS 参数化 α 动态调度样本来源）
- premature collapse in non-verifiable tasks（pairwise generative RM 防止单点塌缩）
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Value-Pretraining：用 π_sft 采样 + MC return 预训 value，显著减少 VAPO 冷启偏差
- Decoupled-GAE：λ_value=1.0 用于 value 无偏回归、λ_policy=0.95 用于策略更新，两者不再共用 λ
- Length-adaptive GAE：λ_policy=1−1/(α·l) 令长短响应拥有相近的有效 horizon
- Clip-Higher：非对称 PPO 裁剪，显式放宽上界，保留低概率 token 的上探空间
- Token-level Loss：所有 loss 在 token 维度平均，长响应不被等价地稀释
- Positive-Example LM Loss：L = L_PPO + μ·L_NLL 在正样本上加 NLL 正则，加快正确解法的吸收
- Seed-Thinking-Verifier（learned thinking RM）相比 Seed-Verifier（pure rule）在测试集上 82.7% → 99.3%
- Streaming Rollout System (SRS) 解耦 rollout / 训练，宣称 ~3× iteration 加速
- Dynamic sampling：过滤 all-correct / all-wrong 组以保留信息量样本
- Online Data Distribution Adaptation 缓解跨域干扰
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- Rejection-Sampling Fine-Tuning (RFT) 作为 RL 替代：论文报告 RFT 预训虽然前期提升快，但最终精度低于 VAPO/DAPO，饱和更早
- 纯 rule-based Seed-Verifier 在测试集仅 82.7%，边界 case 不足以支撑 long-CoT RL，必须升级为 Seed-Thinking-Verifier [uncertain: 论文是否明确称其为“无效”]
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- algorithm: VAPO vs DAPO（Qwen2.5-32B-Dense 与 Seed-150B-MoE 双模型平行对照）
- reward: Seed-Verifier vs Seed-Thinking-Verifier（测试集准确率对照）
- clipping: Clip-Higher 有无
- loss: Token-level Loss 与 Positive-Example LM Loss 的独立贡献
- GAE: Decoupled-GAE 与 Length-adaptive GAE 的独立贡献
- sampling / infra: SRS 下 on/off-policy 比例调度
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: partial（论文公开 BeyondAIME 评测集；模型权重未开源但可通过火山方舟试用；SRS/infra 与具体训练配置以技术报告形式披露但无代码）

### 📌 关键字段证据
- **base_model**: arXiv 2504.13914 abstract: 'Mixture-of-Experts (MoE) model with a relatively small size, featuring 20B activated and 200B total parameters'
- **headline_metric.AIME2024**: arXiv 2504.13914 abstract / Table in paper: AIME 2024 = 86.7
- **headline_metric.AIME2025**: arXiv 2504.13914 HTML, results section: AIME 2025 = 74.0
- **headline_metric.GPQA**: arXiv 2504.13914 abstract: GPQA Diamond = 77.3
- **headline_metric.Codeforces**: arXiv 2504.13914 abstract: Codeforces pass@8 = 55.0
- **headline_metric.BeyondAIME**: arXiv 2504.13914 results section: BeyondAIME = 48.0
- **headline_metric.LiveCodeBench**: arXiv 2504.13914 results section: LiveCodeBench v5 = 64.9
- **headline_metric.SWEbench**: arXiv 2504.13914 results section: SWE-bench Verified = 47.0
- **vs_grpo_delta**: arXiv 2504.13914 Table 4: Qwen2.5-32B AIME24 DAPO 50% vs VAPO 60%; Seed-150B MoE AIME24 DAPO 73% vs VAPO 79%
- **reward_source**: arXiv 2504.13914 §Reward Modeling: Seed-Verifier 82.7% vs Seed-Thinking-Verifier 99.3% on test
- **stability_issue_addressed**: arXiv 2504.13914 §VAPO / §DAPO: six techniques (Value-Pretraining, Decoupled-GAE, Length-adaptive GAE, Clip-Higher, Token-level Loss, Positive-Example LM Loss)
- **sampling_strategy**: arXiv 2504.13914 §Streaming Rollout System (SRS): decouples model evolution from rollout execution
- **non_reasoning_winrate**: arXiv 2504.13914 abstract: surpasses DeepSeek R1 by 8% win rate on non-reasoning tasks

### 🔗 参考来源
- <https://arxiv.org/abs/2504.13914>
- <https://arxiv.org/html/2504.13914v1>
- <https://arxiv.org/pdf/2504.13914v2>
- <https://huggingface.co/papers/2504.13914>
- <https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed>
- <https://venturebeat.com/ai/now-its-tiktok-parent-bytedances-turn-for-a-reasoning-ai-enter-seed-thinking-v1-5>
- <https://www.alphaxiv.org/abs/2504.13914>
- <https://papers.cool/arxiv/2504.13914>

---

<a id="rm-r1-rm-r1-reward-modeling-as-reasoning"></a>
## RM-R1: Reward Modeling as Reasoning
**2025** · arXiv 2025 (ICLR 2026 接收) · UIUC (Heng Ji / Hanghang Tong / Tong Zhang 组)

> 提出 Reasoning Reward Model (ReasRM) 新范式：将 reward modeling 本身建模为 reasoning 任务——给定 query 和两个回答，RM 先生成 Chain-of-Rubrics (自发现评价维度或自己解题) 再打分。用 distillation + GRPO (RLVR) 两阶段训练这个 RM，最终在 RewardBench/RM-Bench/RMB 三项均值上相对 prior SOTA (含 GPT-4o / INF-ORM-Llama3.1-70B) 提升最高 4.9 个百分点，相对 baseline instruct 最高 13.8 个百分点。

### 📄 论文基本信息
- **title** _论文完整标题_: RM-R1: Reward Modeling as Reasoning
- **authors** _作者列表_:
- Xiusi Chen
- Gaotang Li
- Ziqi Wang
- Bowen Jin
- Cheng Qian
- Yu Wang
- Hongru Wang
- Yu Zhang
- Denghui Zhang
- Tong Zhang
- Hanghang Tong
- Heng Ji
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2025 (ICLR 2026 接收)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_1
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2505.02387
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2505.02387
- **code_repo** _官方代码仓库链接_: https://github.com/RM-R1-UIUC/RM-R1
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: UIUC (Heng Ji / Hanghang Tong / Tong Zhang 组)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / 生成式 Reward Model (ReasRM)
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 Reasoning Reward Model (ReasRM) 新范式：将 reward modeling 本身建模为 reasoning 任务——给定 query 和两个回答，RM 先生成 Chain-of-Rubrics (自发现评价维度或自己解题) 再打分。用 distillation + GRPO (RLVR) 两阶段训练这个 RM，最终在 RewardBench/RM-Bench/RMB 三项均值上相对 prior SOTA (含 GPT-4o / INF-ORM-Llama3.1-70B) 提升最高 4.9 个百分点，相对 baseline instruct 最高 13.8 个百分点。
- **research_question** _论文试图回答的核心问题_:

> 能否通过把 reward modeling 本身变成一个需要显式 reasoning 的任务 (先生成 rubric/solution 再打分)，让 RM 获得更强的可解释性与判别准确性？对比 DeepSeek-R1 '不要 RM、用 rule-based' 路线，反向让 RM 更会 reasoning 是否可行？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design、loss_aggregation、sampling

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: SFT (distillation) + RLVR (用 GRPO 训练 RM 本身)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> RM-R1 把 reward modeling 重新定义为 reasoning 任务 (ReasRM)：给定 query 和两个候选回答，RM 先判断任务类型 (Chat / Reasoning)，然后走 Chain-of-Rubrics 流程——对 Chat 任务在 <rubric> 标签内自生成带权重的评价维度再比对，对 Reasoning 任务在 <solution> 标签内自己解题再用该解评价两个回答，最后在 <answer>[[A/B]]</answer> 内输出偏好。训练分两阶段：(1) 从 Claude-3.7-Sonnet 和 OpenAI-o3 蒸馏约 9K 条高质量 reasoning trace 做 SFT 冷启动 (单 epoch)；(2) 在全量 64K 偏好数据上用 GRPO 做 RLVR，reward 为规则可验证的二元信号 (预测偏好对则 +1、错则 -1)。论文强调 RL alone (cold start) 会不稳定过拟合，必须 distillation warmstart 先行。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO (用于训练 RM 本身；RM 部署时属于 learned reward model)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: group-relative (mean-std)——每个 prompt 采样 7 条 rollout，组内对 reward 做 (R_i - mean) / std 归一化作为共享 token-level 优势 A_i
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (标准 GRPO)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric (标准 GRPO clip ratio = 0.2)
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean (标准 GRPO 每 token 平均)
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: per-token KL penalty (KL coefficient = 1e-3，非常小)
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> vanilla group，每 prompt 7 条 rollout，温度 1.0、top-p 1.0；数据集为 Skywork-Reward-Preference-80K-v0.2 (~54K) + Code-Preference-Pairs (8K) + Math-Step-DPO-10K (10K) 混合共约 64K 偏好对
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (GRPO critic-free)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable (训练 RM 阶段)；部署时 RM-R1 自身作为 learned reward model 输出偏好，属于 generative outcome RM
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (无显式 entropy term；未启用 clip-higher)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen2.5-Instruct 7B/14B/32B 与 DeepSeek-R1-Distill-Qwen 7B/14B/32B 共 6 个变体
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: RewardBench (通用偏好 RM 基准)、RM-Bench (Chat/Math/Code/Safety 细分)、RMB (Multi-domain Reward Model Benchmark) 共三项
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> RM-R1-DeepSeek-Distill-Qwen-32B 在三项基准均值达 81.5%，相对 GPT-4o (77.7% 均值) 提升 3.8 pp；细项上 RM-R1-Qwen-Instruct-32B RewardBench 91.4% (对比 GPT-4o 86.7%)、RM-R1-DeepSeek-Distill-32B RM-Bench 83.9% (math 91.8% / code 74.1%，对比 GPT-4o RM-Bench 72.5%)、RM-R1-Qwen-32B RMB 73.0%；论文摘要宣称 up to 4.9% 相对 prior SOTA、up to 13.8% 相对 baseline 的增益
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> RM-R1 是 GRPO 的应用而非改进：用 GRPO 训练 RM。与 baseline 对比的关键数字：(1) 相对 GPT-4o 三项均值 +3.8~4.9 pp；(2) RM-R1-14B 超越 Self-taught-evaluator-Llama-70B 约 2 pp 尽管体量小 5×；(3) 超越 INF-ORM-Llama3.1-70B；(4) 消融显示 distillation 单独约 +3%，加 rubric 再 +0.7%，加 task categorization 再 +0.7%，RLVR 最终叠加至 ~+5.6 pp over baseline instruct 模型
- **baselines** _对比的 baseline 方法_:

> GPT-4o / GPT-4-Turbo / Claude-3.5-Sonnet / Llama-3.1-Nemotron-70B-Reward / INF-ORM-Llama3.1-70B / Skywork-Reward / Self-taught-evaluator-Llama-70B / baseline Qwen2.5-Instruct 和 DeepSeek-R1-Distill 未微调版本
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 蒸馏约 9K 样本单 epoch；RL 阶段在 ~64K 偏好对上训练 (具体 step 数未在 abstract 公布)
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 论文未单独披露总 GPU 小时；训练 batch size 1024、mini-batch 128

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_: RL alone cold-start 情境下 GRPO 在 RM 训练上会不稳定/过拟合；论文通过 distillation warmstart 解决此问题
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Chain-of-Rubrics：先生成 rubric/solution 再打分，相比直接输出偏好提升显著
- Task Categorization：先把任务分为 Chat vs Reasoning 两类走不同模板
- Distillation warmstart：从 Claude-3.7-Sonnet + O3 蒸馏 9K reasoning trace 做 SFT 冷启动，避免 RL cold-start 失败
- RLVR (GRPO + 二元规则 reward)：训练过程可验证、可审计
- 基于已有 reasoning LLM (DeepSeek-R1-Distill) 做 base 比纯 Instruct 基座效果更好 (32B 上 RM-Bench 83.9 vs 79.1)
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_: 纯 RL cold start (无 distillation warmstart)：不稳定且过拟合、传统 scalar RM head：无法捕获需要多步推理的偏好判断
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- distillation only vs distillation + RL
- with vs without Chain-of-Rubrics
- with vs without task categorization (Chat/Reasoning)
- Qwen2.5-Instruct base vs DeepSeek-R1-Distill base
- 模型 size 7B/14B/32B 的 scaling
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> yes (GitHub https://github.com/RM-R1-UIUC/RM-R1 开源代码、训练脚本；HuggingFace collection gaotang/rm-r1-681128cdab932701cad844c8 发布 6 个模型权重；训练数据 Skywork-Reward-Preference-80K-v0.2 + Code-Preference-Pairs + Math-Step-DPO-10K 均为公开数据集)
- **follow_up_citation_count** _被后续 GRPO 变体论文引用的次数（relative impact indicator）_: arXiv 2025 年 5 月首发，截至 2026-04 已被 ICLR 2026 接收并在 RLVR/生成式 RM 方向被广泛引用；具体计数待定

### 📌 关键字段证据
- **title**: arXiv abs page 2505.02387
- **authors**: arXiv abs page 2505.02387 author list
- **venue**: arXiv abs 显示 'Accepted to ICLR 2026'
- **key_contribution**: 论文 abstract：'outperforming much larger open-weight models (e.g., INF-ORM-Llama3.1-70B) and proprietary ones (e.g., GPT-4o) by up to 4.9%' + 'up to 13.8%' over baselines
- **method_summary**: 论文 html v4 Section 2-3 训练 pipeline 描述
- **base_model**: 论文释出 6 个变体：Qwen2.5-Instruct {7,14,32}B + DeepSeek-R1-Distill-Qwen {7,14,32}B
- **headline_metric**: 论文 html 表格：RM-R1-Qwen-32B RewardBench 91.4 / RMB 73.0；RM-R1-DSR-Distill-32B RM-Bench 83.9 (math 91.8, code 74.1)；三项均值 81.5 vs GPT-4o 77.7
- **advantage_computation**: 论文 Section 'GRPO Hyperparameters'：group of 7 rollouts，mean-std normalization
- **kl_handling**: 论文：KL coefficient 1e-3
- **clip_strategy**: 论文：clip ratio 0.2
- **reward_source**: 论文：'correctness-based reward: +1 if predicted preference matches ground truth, -1 otherwise'
- **effective_tricks**: 论文 ablation：distillation +3%，+rubric +0.7%，+task categorization +0.7%，total +5.6 pp over baseline
- **vs_grpo_delta**: 论文 abstract 宣称 'up to 4.9%' over prior SOTA，'up to 13.8%' over baselines
- **reproducibility**: GitHub README 确认代码与训练脚本开源；HuggingFace collection 6 个权重
- **code_repo**: https://github.com/RM-R1-UIUC/RM-R1

### 🔗 参考来源
- <https://arxiv.org/abs/2505.02387>
- <https://arxiv.org/html/2505.02387v4>
- <https://github.com/RM-R1-UIUC/RM-R1>
- <https://www.emergentmind.com/papers/2505.02387>
- <https://huggingface.co/collections/gaotang/rm-r1-681128cdab932701cad844c8>

---

<a id="opo-on-policy-rl-with-optimal-reward-baselin"></a>
## On-Policy RL with Optimal Reward Baseline
**2025** · arXiv 2505.23585 (v1 2025-05-29, v2 2025-06-04) · Microsoft Research (Yaru Hao / Li Dong / Xun Wu / Shaohan Huang / Zewen Chi / Furu Wei，LMOps / Natural Language Computing 方向)

> OPO 指出当前 GRPO 类算法的两个系统性不稳定源头：(1) 为了省 rollout 而使用松弛 on-policy (多步更新同一批样本) → 策略与采样分布漂移，引发 entropy collapse 与 reward hacking；(2) group baseline 用 mean/std 归一，虽直觉但并非方差最小意义下的最优。OPO 的主张是：严格 on-policy (每步都用当前策略新采样) + 理论最优 baseline 就足以稳定 RL 训练，完全可以扔掉 value model、reference model、KL 正则与 entropy 正则。作者形式化最小化 policy gradient variance 的 b*=E[‖∇log π‖²·r]/E[‖∇log π‖²]，并在 token-gradient 近似正交、norm 同分布假设下化简为 '按响应长度加权的奖励平均' b* ≈ Σ l_{y_i}·r(x,y_i) / Σ l_{y_i}，从而将最优 baseline 以零额外成本集成进现有 critic-free pipeline。实验中 OPO 在 DeepSeek-R1-Distill-Qwen-7B 上相对 GRPO 得到 AIME24 +0.54、MATH500 +0.16、AIME25 -0.21 的小幅但一致的 pass@1 提升，在 pass@8/pass@16 上优势被放大 (AIME25 pass@16 85.33 vs GRPO 81.33，+4.0)，并且无需任何正则就实现更低的 KL drift 与更高的 entropy / 多样性。

### 📄 论文基本信息
- **title** _论文完整标题_: On-Policy RL with Optimal Reward Baseline
- **authors** _作者列表_:
- Yaru Hao
- Li Dong
- Xun Wu
- Shaohan Huang
- Zewen Chi
- Furu Wei
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2505.23585 (v1 2025-05-29, v2 2025-06-04)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2505.23585
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2505.23585
- **code_repo** _官方代码仓库链接_:

> https://github.com/microsoft/LMOps/tree/main/opo (官方 Microsoft LMOps 实现，基于 verl v0.2.0 修改 core_algos.py)；verl 主线文档 https://verl.readthedocs.io/en/latest/algo/opo.html
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Microsoft Research (Yaru Hao / Li Dong / Xun Wu / Shaohan Huang / Zewen Chi / Furu Wei，LMOps / Natural Language Computing 方向)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: PPO/GRPO 变体 (critic-free + reference-free) / 理论最优 baseline 推导 / 严格 on-policy
- **key_contribution** _核心贡献（1-3 句话）_:

> OPO 指出当前 GRPO 类算法的两个系统性不稳定源头：(1) 为了省 rollout 而使用松弛 on-policy (多步更新同一批样本) → 策略与采样分布漂移，引发 entropy collapse 与 reward hacking；(2) group baseline 用 mean/std 归一，虽直觉但并非方差最小意义下的最优。OPO 的主张是：严格 on-policy (每步都用当前策略新采样) + 理论最优 baseline 就足以稳定 RL 训练，完全可以扔掉 value model、reference model、KL 正则与 entropy 正则。作者形式化最小化 policy gradient variance 的 b*=E[‖∇log π‖²·r]/E[‖∇log π‖²]，并在 token-gradient 近似正交、norm 同分布假设下化简为 '按响应长度加权的奖励平均' b* ≈ Σ l_{y_i}·r(x,y_i) / Σ l_{y_i}，从而将最优 baseline 以零额外成本集成进现有 critic-free pipeline。实验中 OPO 在 DeepSeek-R1-Distill-Qwen-7B 上相对 GRPO 得到 AIME24 +0.54、MATH500 +0.16、AIME25 -0.21 的小幅但一致的 pass@1 提升，在 pass@8/pass@16 上优势被放大 (AIME25 pass@16 85.33 vs GRPO 81.33，+4.0)，并且无需任何正则就实现更低的 KL drift 与更高的 entropy / 多样性。
- **research_question** _论文试图回答的核心问题_:

> 在 RLVR / LLM post-training 场景下，是否存在一种极简的 critic-free、reference-free、regularization-free 的 on-policy 目标，其唯一的设计自由度 (reward baseline) 由 'minimize policy gradient variance' 这一统计原理唯一确定？这种方案与 GRPO 的 mean-std group baseline、REINFORCE++ 的 batch-level z-score、Dr. GRPO 的 'mean-only' 相比会发生什么？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: advantage_normalization、kl_regularization、sampling

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: SFT+RL / 严格 on-policy 的 RLVR：从 DeepSeek-R1-Distill-Qwen 模型出发，用 rule-based verifiable reward 做 on-policy policy gradient 训练
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> OPO 从最小化梯度方差的一阶条件出发 (d/db E[(∇log π(y|x)·(r-b))²]=0)，解出最优 baseline 的严格形式 b*=E_y[‖∇log π‖²·r]/E_y[‖∇log π‖²]。由于每个样本的梯度范数难以显式计算，作者在两条简化假设下得到可行形式：(i) 同一 prompt 内不同响应的 token-level 梯度近似正交；(ii) 每个 token 的梯度范数分布相同。在这两条下 ‖∇log π(y|x)‖² ≈ l_y · c（响应长度 × 常数），故 b*(x) ≈ Σ l_{y_i}·r(x,y_i) / Σ l_{y_i}，即 '响应长度加权的奖励平均'。OPO 目标为 J_OPO(θ)=E[(1/K) Σ log π_θ(y_i|x)·(r(x,y_i)-b*(x))]，不含 importance ratio、不含 clipping、不含 KL penalty、不含 entropy bonus、不含 ratio 之外的任何正则项。训练时每一 step 均用 π_θ 即时采样 K 条响应 (严格 on-policy)，batch=256 prompts × K=8 或 K=16，learning rate 1e-6。论文主张严格 on-policy 是稳定训练的必要条件：Table 1 对比显示松弛 off-policy 训练在 AIME24 pass@1 为 53.50 而严格 on-policy 为 55.42，off-policy 还伴随显著更高的 Rep-5 / Self-BLEU (重复 & 模板化)。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: REINFORCE / critic-free policy gradient 改进版 (OPO 的骨架是 REINFORCE 而非 PPO；GRPO 被论文视作 'group baseline 的 REINFORCE 变体'，OPO 通过替换 baseline 公式实现改进)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> optimal variance-minimizing baseline (derived)：A_i(x,y_i) = r(x,y_i) - b*(x)，其中 b*(x) = Σ_i l_{y_i} · r(x,y_i) / Σ_i l_{y_i} (长度加权的 reward 均值，见 §3 Eq. 9-10)。严格证明来自最小化 E[(∇log π·(r-b))²] 的一阶条件；论文在 'token-gradient 近似正交 + norm 同分布' 两条假设下把严格形式化简为长度加权。OPO 显式不减去 std (与 Dr. GRPO 一致)，也不使用 batch-level z-score (与 REINFORCE++ 区分)。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: none — OPO 目标 J=(1/K) Σ log π_θ(y_i|x) · A_i 直接使用 log-prob 形式，没有 importance ratio 项；这是严格 on-policy 训练的必然结果 (采样策略 = 优化策略)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: none — OPO 不使用 PPO/GRPO 的 min(ratio·A, clip(ratio)·A) 机制，因为没有 importance ratio (只用 log π·A)；作者在 off-policy 对照实验中保留了 clip=0.2 的 ratio，以便公平比较
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-sequence mean (1/K Σ_i log π(y_i|x) · A_i)，在 batch 维度再做一次 mean；论文没有像 Dr. GRPO 那样强调 per-token 归一细节，而是用 REINFORCE 自然的 sequence-level 形式
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: no KL — OPO 明确 kl_loss_coef=0，训练过程不使用任何 KL penalty 或 KL-in-reward；论文论证严格 on-policy 本身就使 π_θ 与 π_θ_old 近乎相同，自然不存在 KL 爆炸，省去了显式正则
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> strict on-policy：每个 step 用当前 π_θ 采样新的 rollouts，不复用旧 batch；训练时 temperature=0.6, top-p=1.0；SFT-then-RL 主实验设定 K=8 rollouts / prompt、序列长度 24k；on/off-policy 对照实验中 K=16、序列长度 8k
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no — OPO 完全 critic-free，没有 value network；梯度方差控制通过最优 baseline b*(x) 实现
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> rule-based verifiable (RLVR)：数学任务的自动答案校验，奖励为 ±1 或 0/1 二元信号；数据源 Skywork-OR1-RL-Data 的数学子集 (约 48k 题，经过 offline difficulty estimation 后 SFT-then-RL 主实验用 25k 题)
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_:

> none (严格 on-policy 版本 entropy coefficient=0)；论文强调 OPO 不需要 entropy 正则就能保持更高的训练 entropy —— Table 3/4 显示 OPO 的 Self-BLEU / Rep-5 均优于 GRPO；仅在 off-policy 对照基线 (公平比较用) 中启用了 0.001 entropy

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_:

> DeepSeek-R1-Distill-Qwen-7B (主实验 SFT-then-RL)；DeepSeek-R1-Distill-Qwen-1.5B (Reinforce++ 对照实验与规模扫描)；base 模型本身是 DeepSeek-R1 从 Qwen-2.5 蒸馏而来，已具备基础的数学 reasoning 能力
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: MATH-500、AIME 2024、AIME 2025
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> DeepSeek-R1-Distill-Qwen-7B 上的 Table 2 (OPO vs GRPO vs SFT，pass@1 / pass@2 / pass@4 / pass@8)：(a) MATH-500：SFT 94.80/96.61/97.63/98.40；GRPO 95.10/96.64/97.51/98.16；OPO 95.26/97.00/97.91/98.52 (OPO 在所有 k 上都最好)；(b) AIME 2024：SFT 66.04/75.72/80.13/81.65/83.33；GRPO 67.96/75.54/79.62/81.67/83.33；OPO 68.50/76.10/80.06/82.12/84.00 (OPO 在 pass@1/2/8/16 最好)；(c) AIME 2025：SFT 46.88/57.39/68.13/76.89/83.33；GRPO 50.21/61.45/70.96/77.64/81.33；OPO 50.00/60.88/70.37/78.02/85.33 (OPO pass@1/2/4 略低于 GRPO，但 pass@16 领先 +4.0)。Table 1 on-policy vs off-policy 证据：MATH-500 off 92.97 vs on 93.90；AIME24 off 53.50 vs on 55.42；AIME25 off 36.21 vs on 38.37 —— 严格 on-policy 在 pass@1 上比松弛 off-policy 平均高 2-3 个点。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 在同样 '严格 on-policy + DeepSeek-R1-Distill-Qwen-7B + Skywork-OR1-Data' 控制下 (Table 2)：MATH-500 pass@1 OPO 95.26 vs GRPO 95.10 (+0.16)；AIME24 pass@1 OPO 68.50 vs GRPO 67.96 (+0.54)；AIME25 pass@1 OPO 50.00 vs GRPO 50.21 (-0.21)。pass@k 放大差异：MATH-500 pass@8 OPO 98.52 vs GRPO 98.16 (+0.36)；AIME24 pass@16 OPO 84.00 vs GRPO 83.33 (+0.67)；AIME25 pass@16 OPO 85.33 vs GRPO 81.33 (+4.00)。pass@1 的改进是边际的，但论文强调方差控制让 OPO 能维持 'improve over SFT at pass@16'，而 GRPO 在某些场景下反而使 pass@16 下降 (Table 2 AIME25 GRPO 81.33 低于 SFT 83.33)。多样性 Table 4 (Rep-5 / Self-BLEU，越低越好)：MATH500 GRPO 14.82/66.70 vs OPO 14.70/66.76；AIME24 GRPO 22.62/64.53 vs OPO 22.08/64.01；AIME25 GRPO 22.71/63.89 vs OPO 21.84/63.20 —— OPO 在 5/6 个多样性指标上更好。
- **baselines** _对比的 baseline 方法_:
- GRPO (同 pipeline 控制下，advantage 换成 (r-mean)/std)
- off-policy GRPO (松弛 on-policy 作为反面对照，Table 1)
- SFT (只做监督微调，不做 RL，用作 pass@k ceiling)
- REINFORCE++ (Appendix B 在 DeepSeek-R1-Distill-Qwen-1.5B 上对照)
- **training_steps** _总训练 step 数 / token 数 / sample 数_:

> 严格 on-policy vs off-policy 对照实验：500 steps、batch 256 questions、K=16 rollouts、序列长度 8k；主 SFT→RL 实验：batch 256 questions、K=8 rollouts、序列长度 24k、具体总步数未直接披露 (论文以 epoch / reward 曲线展示)

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> (1) entropy collapse —— 松弛 off-policy 的多步重用使 π_θ 脱离 π_{sample}，导致策略熵塌缩；OPO 严格 on-policy + 长度加权 baseline 使 entropy 自然保持更高 (论文 Fig. 2/Table 3)。(2) reward hacking / 模板化输出 —— off-policy 训练的 Self-BLEU/Rep-5 显著上升；OPO 的严格 on-policy + 最优 baseline 方案保持更低重复率。(3) KL drift —— 论文报告 OPO 的 KL(π_θ‖π_SFT) 在训练中更低，说明不引入 KL 正则也不会 '跑飞'。(4) 训练方差 —— 最优 baseline 公式直接最小化 E[(∇log π·(r-b))²]，是在梯度方差层面的改进
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- 严格 on-policy：train_batch_size = ppo_mini_batch_size，每 step 都用当前策略新采样；Table 1 证明比松弛 off-policy 平均高 2-3 个 pass@1 点
- 长度加权的最优 baseline b*(x) = Σ l_{y_i}·r / Σ l_{y_i}：零额外计算成本；理论源自最小化 gradient variance 的闭式解
- 不使用 std 归一化：与 Dr. GRPO 一致移除 std (论文指出 std 归一并非方差最小意义下的最优，只是一种启发)；消除 Dr. GRPO 观察到的 question-level difficulty bias
- 移除 KL penalty、reference model、entropy bonus、clipping：让训练目标退化为最简洁的 log π · (r-b*) ；依赖严格 on-policy 天然保证 π_θ_old ≈ π_θ
- 配套 verl 修改：kl_loss_coef=0, entropy_coeff=0, train_batch_size=mini_batch_size；README 给出具体命令行
- 在 SFT-then-RL 场景使用：base 先做一次 SFT (DeepSeek-R1-Distill 本身是蒸馏模型，可看作已完成 SFT 阶段) 再做 OPO RL 是论文主实验设定，充分利用 pass@k 空间
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 松弛 off-policy (多步更新同一 batch) —— Table 1/3 证明带来 2-3 点 pass@1 下降、显著的 Rep-5/Self-BLEU 上升与更高的 KL drift；OPO 明确拒绝这一常见加速手段
- GRPO 的 std 归一 —— Table 2 的 OPO vs GRPO 同 pipeline 对照显示长度加权 baseline 比 mean/std 稍好，验证 std 归一并非最优；论文理论部分也点名其缺乏方差最小意义上的依据
- [隐含批评] 给 critic-free RL 额外加 KL/entropy 正则 —— 论文声称严格 on-policy + 最优 baseline 已足够，额外正则既无必要也会压缩多样性
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- on-policy vs off-policy (Table 1 / Table 3 多样性与 pass@k)
- baseline 形式：OPO (长度加权) vs GRPO (mean-std group) vs REINFORCE++ (batch z-score，Appendix B)
- K rollouts per prompt (主实验 K=8，对照 K=16)
- 训练长度：8k vs 24k response length
- base model 规模 (1.5B vs 7B)
- pass@k (k=1, 2, 4, 8, 16) 对应 ceiling/多样性指标
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> yes — 代码完整开源于 Microsoft/LMOps/opo，基于 verl v0.2.0 的 core_algos.py 修改 advantage 计算；README 提供严格 on-policy 的命令行配方 (train_batch_size = ppo_mini_batch_size, kl_loss_coef=0, entropy_coeff=0)；支持 GRPO / REINFORCE++ 两种骨架 + OPO 的 optimal baseline；同时已 merge 入 verl 主线 (verl.readthedocs.io/en/latest/algo/opo.html)

### 📌 关键字段证据
- **author_lab**: arXiv 2505.23585 v2 Abstract & GitHub microsoft/LMOps/opo README：所有作者均标注 Microsoft Research，无二级单位
- **key_contribution**: arXiv 2505.23585 v2 Abstract：'exact on-policy training … integrates … a practically feasible formulation of the optimal reward baseline, which minimizes the variance of policy gradient estimators, eliminating the need for auxiliary models and regularization terms'
- **advantage_computation**: arXiv 2505.23585 v2 §3 Eq. 9：b*(x)=E[‖∇_θ log π_θ(y|x)‖²·r(x,y)]/E[‖∇_θ log π_θ(y|x)‖²]；Eq. 10 在 token-gradient 近似正交 + norm 同分布假设下化简为 b*(x)=Σ l_{y_i}·r(x,y_i)/Σ l_{y_i}
- **method_summary**: arXiv 2505.23585 v2 §2-3 推导与 §4 算法 1；§4.2 Ablation on-policy vs off-policy 与 Table 1 的 pass@k 数字
- **headline_metric**: arXiv 2505.23585 v2 Table 2：DeepSeek-R1-Distill-Qwen-7B 上 SFT/GRPO/OPO 在 MATH-500 / AIME 2024 / AIME 2025 的 pass@1-16 完整数值矩阵
- **vs_grpo_delta**: arXiv 2505.23585 v2 Table 2 (OPO vs GRPO) 与 Table 4 (Rep-5 / Self-BLEU 多样性指标)
- **training_steps**: arXiv 2505.23585 v2 §4 实验设置：on-policy vs off-policy 500 steps、batch 256、K=16、lr 1e-6、8k 长度；SFT-then-RL 主实验 batch 256、K=8、24k 长度
- **code_repo**: GitHub microsoft/LMOps/opo README 与 verl.readthedocs.io/en/latest/algo/opo.html 官方文档页
- **kl_handling**: GitHub microsoft/LMOps/opo README：'set kl_loss_coef=0, entropy_coeff=0' 明确关闭 KL 与 entropy 正则；论文 §4 声明 'without auxiliary models or regularization terms'
- **reward_source**: arXiv 2505.23585 v2 §4 Dataset：Skywork-OR1-RL-Data math subset；rule-based verifiable math reward
- **stability_issue_addressed**: arXiv 2505.23585 v2 Table 3 off-policy vs on-policy 的 Rep-5/Self-BLEU 与 Fig. 2 训练 entropy 曲线
- **base_model**: arXiv 2505.23585 v2 §4：DeepSeek-R1-Distill-Qwen-7B 为主实验，DeepSeek-R1-Distill-Qwen-1.5B 为附录对照
- **base_algorithm**: arXiv 2505.23585 v2 §3：OPO 的目标是 J=E[(1/K) Σ log π·A_i]，属于 critic-free REINFORCE 族；与 GRPO 区别在 advantage baseline

### 🔗 参考来源
- <https://arxiv.org/abs/2505.23585>
- <https://arxiv.org/html/2505.23585v2>
- <https://arxiv.org/pdf/2505.23585>
- <https://github.com/microsoft/LMOps/tree/main/opo>
- <https://verl.readthedocs.io/en/latest/algo/opo.html>
- <https://huggingface.co/papers/2505.23585>
- <https://www.alphaxiv.org/abs/2505.23585>
- <https://neurohive.io/en/state-of-the-art/strict-on-policy-training-with-optimal-baseline-microsoft-introduces-simplified-algorithm-for-rlhf/>
- <https://github.com/huggingface/trl/issues/3540>

---

<a id="gspo-group-sequence-policy-optimization"></a>
## Group Sequence Policy Optimization
**2025** · arXiv preprint (2507.18071) · Qwen Team, Alibaba Inc.（通讯作者：Bowen Yu, An Yang, Jingren Zhou, Junyang Lin）

> 指出 GRPO 训练不稳定的根源在于 token-level importance ratio 与 sequence-level reward 的 unit 不匹配——重要性采样理论要求在 behavior 分布上对多个样本求期望以校正权重，但 GRPO 在每个 token 位置只用单样本做 off-policy 校正，引入高方差噪声并在长序列上累积。GSPO 提出以 sequence likelihood 的长度归一化几何平均作为 importance ratio，在 sequence 级别做 clipping / rewarding / optimization，使优化单位与奖励单位对齐。该设计特别解决了 MoE 模型在 GRPO 下因 expert routing 漂移导致 token-level ratio 剧烈波动的不收敛问题，从而无需 Routing Replay hack，并直接支撑了 Qwen3（Instruct/Coder/Thinking）的大规模 RL 训练。

### 📄 论文基本信息
- **title** _论文完整标题_: Group Sequence Policy Optimization
- **authors** _作者列表_:
- Chujie Zheng
- Shixuan Liu
- Mingze Li
- Xiong-Hui Chen
- Bowen Yu
- Chang Gao
- Kai Dang
- Yuqiong Liu
- Rui Men
- An Yang
- Jingren Zhou
- Junyang Lin
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2507.18071)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2507.18071
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2507.18071
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Qwen Team, Alibaba Inc.（通讯作者：Bowen Yu, An Yang, Jingren Zhou, Junyang Lin）

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体（sequence-level importance ratio 修正）
- **key_contribution** _核心贡献（1-3 句话）_:

> 指出 GRPO 训练不稳定的根源在于 token-level importance ratio 与 sequence-level reward 的 unit 不匹配——重要性采样理论要求在 behavior 分布上对多个样本求期望以校正权重，但 GRPO 在每个 token 位置只用单样本做 off-policy 校正，引入高方差噪声并在长序列上累积。GSPO 提出以 sequence likelihood 的长度归一化几何平均作为 importance ratio，在 sequence 级别做 clipping / rewarding / optimization，使优化单位与奖励单位对齐。该设计特别解决了 MoE 模型在 GRPO 下因 expert routing 漂移导致 token-level ratio 剧烈波动的不收敛问题，从而无需 Routing Replay hack，并直接支撑了 Qwen3（Instruct/Coder/Thinking）的大规模 RL 训练。
- **research_question** _论文试图回答的核心问题_: GRPO 类方法在大模型特别是 MoE 架构上出现的训练不稳定和 routing 漂移问题，是否来自 token-level importance ratio 的理论滥用？若在 sequence 级别做重要性校正与 clipping 是否能同时提升稳定性与效率？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: clipping、importance_ratio、loss_aggregation

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR（可验证奖励的强化学习；用于数学推理与编程任务的大规模 post-training）
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> GSPO 把 importance ratio 从 token-level 重定义为 sequence-level：对每个响应 y_i，ratio 为 s_i(θ) = (π_θ(y_i|x)/π_θ_old(y_i|x))^(1/|y_i|)，等价于 token 对数比的长度归一化几何平均 exp(1/|y_i| Σ_t log π_θ(y_i,t|...)/π_θ_old(y_i,t|...))。优化目标为 J_GSPO(θ) = E[1/G Σ_i min(s_i(θ)·Â_i, clip(s_i(θ), 1-ε, 1+ε)·Â_i)]，其中 Â_i = (r(x,y_i) - mean({r}))/std({r}) 沿用 GRPO 的 group-relative 归一化。clipping 在整条 response 上进行（而非逐 token）。论文还提出 GSPO-token 变体，允许 token 粒度的 advantage 定制但保持 sequence-level 的 ratio 骨架，通过 stop-gradient 实现（s_{i,t}(θ) = sg[s_i(θ)]·π_θ(y_i,t)/sg[π_θ(y_i,t)]）。KL 项在论文中被显式省略以简化叙述（not the focus）。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (mean-std)。沿用 GRPO：Â_i = (r(x,y_i) - mean({r(x,y_i)}))/std({r(x,y_i)})，对同一 query 下 G 个 responses 做 z-score 归一化后作为 response-level advantage（GSPO-token 变体允许在此基础上做 token 级定制）
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_:

> sequence-level（核心创新）。s_i(θ) = (π_θ(y_i|x)/π_θ_old(y_i|x))^(1/|y_i|) 的长度归一化几何平均，取代 GRPO 的 per-token ratio π_θ(y_{i,t})/π_θ_old(y_{i,t})。GSPO-token 变体形式上仍在 token 位置计算，但通过 stop-gradient 保证等价 sequence-level 语义
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_:

> sequence-level symmetric clipping。对整条 response 的 sequence ratio s_i(θ) 做 1±ε 截断（而非逐 token）。论文报告其 clipping 范围 ε_left=3e-4, ε_right=4e-4，比 GRPO 的 0.2/0.27 小约两个数量级——因为 sequence 级 ratio 天然更集中，若沿用 token 级阈值几乎不会触发 clip
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_:

> per-sequence-then-mean（group-level mean）。J = E[1/G Σ_{i=1}^G min(...)]，对 group 内 G 条 responses 做平均，每条 response 的贡献已经是 sequence 级的 clipped surrogate——这与 GRPO/DAPO 的 per-token mean 形成根本对比
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> vanilla group（G=4 responses per query），rollout 自 π_θ_old，然后把 large rollout batch 切成 4 个 mini-batch 做梯度更新。未引入 DAPO 式 dynamic sampling / difficulty filtering
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no（critic-free，继承 GRPO 的设计）
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable（数学/代码任务答案正确性）——训练使用 Qwen3-30B-A3B-Base cold-start，benchmark 为 AIME'24、LiveCodeBench、CodeForces 等可自动校验的任务
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none（论文未引入显式 entropy term；clip-higher 也未采用）

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen3-30B-A3B-Base（MoE 模型，48 层）cold-start 微调后作为 RL 起点；GSPO 同时用于 Qwen3 系列（Instruct / Coder / Thinking）的大规模 RL post-training
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: AIME'24（avg Pass@1 over 32 samplings）、LiveCodeBench（202410-202502，avg Pass@1 over 8 samplings）、CodeForces（Elo Rating）；MoE 训练稳定性实验使用 Qwen3-30B-A3B-Base
- **baselines** _对比的 baseline 方法_: GRPO、GRPO + Routing Replay（MoE 稳定性对照）、GSPO-token（论文提出的细粒度变体）

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> MoE instability（核心）：MoE 模型中 expert routing 在一次更新后显著漂移（Qwen3-30B-A3B-Base 实测 ~10% expert 激活变化），使 GRPO 的 token-level importance ratio 失去数学意义从而训练无法收敛；off-policy divergence：token-level ratio 在长序列上噪声累积导致优化方向偏离。GSPO 通过 sequence-level ratio 只依赖整条响应的似然比，对 individual token 的 expert 切换不敏感，因此无需 Routing Replay 补丁即可稳定收敛；同时缓解 GRPO 在密集模型上常见的训练崩塌
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- sequence-level importance ratio 的长度归一化几何平均 s_i(θ) = (π_θ/π_old)^(1/|y_i|)（核心创新，使 ratio 单位与 reward 单位对齐）
- sequence-level clipping（在整条响应上做 1±ε 截断，取代 per-token clip，ε 阈值 3e-4/4e-4 远小于 GRPO 的 0.2/0.27）
- 无需 Routing Replay 即可稳定 MoE RL 训练（Figure 3 定性证据）
- GSPO-token 变体通过 stop-gradient 在 token 粒度定制 advantage 的同时保持 sequence-level ratio 语义
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:

> 论文指出：GRPO 的 token-level importance ratio 对 sequence-level reward 是理论上的 misapplication——在每个 token 位置只用单样本做 off-policy 校正无法产生有效权重修正，且方差在长序列上累积。对 MoE 模型上常用的 Routing Replay 补丁，论文显示其仅是 token-level 不稳定性的补救而非根本解决，GSPO 完全不需要该 trick
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- token-level vs sequence-level importance ratio（对比 GRPO 与 GSPO 的 clipping fraction 与 training efficiency，§5.2）
- MoE 模型训练稳定性（Qwen3-30B-A3B-Base 上 GRPO+Routing Replay vs GSPO，Figure 3）
- GSPO vs GSPO-token 的表达能力（Section 5 定性对比）
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: partial（算法描述完整且已用于 Qwen3 生产级训练，Qwen 官方博客证实 Qwen3 Instruct/Coder/Thinking 均使用 GSPO；但论文本身未开源独立代码实现，社区/第三方复现如 OpenPipe ART、verl 等框架陆续集成 GSPO）

### 📌 关键字段证据
- **title**: arXiv abs 2507.18071
- **authors**: arXiv abs 2507.18071 (12 authors, Qwen Team)
- **author_lab**: Qwen Team, Alibaba Inc. (arXiv html v2 author list)
- **key_contribution**: arXiv v2 HTML §1 Introduction + §3 Method motivation + Qwen blog
- **advantage_computation**: arXiv v2 HTML §3, Â_i 公式（group mean-std 归一化）
- **importance_ratio_level**: arXiv v2 HTML §3, s_i(θ) 长度归一化几何平均公式（sequence-level）
- **clip_strategy**: arXiv v2 HTML §3-4, sequence-level clipping + §5.2 clipping fraction 观测，ε 阈值 3e-4/4e-4
- **loss_aggregation**: arXiv v2 HTML §3, J_GSPO 公式 1/G Σ_i
- **kl_handling**: arXiv v2 HTML §3 末注: 'omit the KL regularization term hereinafter for brevity'
- **sampling_strategy**: arXiv v2 HTML §3, G=4 responses per query, 4 mini-batch 切分
- **critic_used**: 继承 GRPO，arXiv v2 HTML §3 未引入 value head
- **base_model**: arXiv v2 HTML §4 Experiments: Qwen3-30B-A3B-Base (48 layers) + Qwen3 系列 (Qwen 官方博客)
- **benchmark_suite**: arXiv v2 HTML §4: AIME'24 (Pass@1 over 32), LiveCodeBench (Pass@1 over 8), CodeForces Elo
- **headline_metric**: arXiv v2 HTML Figure 1 (GSPO vs GRPO 训练曲线), Figure 3 (MoE Routing Replay 依赖), §5.2 clipping fraction 观测
- **vs_grpo_delta**: Figure 1 曲线对比 + §3 MoE expert 10% 漂移数据
- **stability_issue_addressed**: arXiv v2 HTML §3 MoE expert routing 分析 + Figure 3 Routing Replay 对比
- **effective_tricks**: arXiv v2 HTML §3 公式 + §5.2 clipping fraction 观测
- **reproducibility**: Qwen 官方博客 (https://qwenlm.github.io/blog/gspo/) 确认用于 Qwen3 Instruct/Coder/Thinking

### 🔗 参考来源
- <https://arxiv.org/abs/2507.18071>
- <https://arxiv.org/html/2507.18071v2>
- <https://arxiv.org/pdf/2507.18071>
- <https://qwenlm.github.io/blog/gspo/>
- <https://huggingface.co/papers/2507.18071>
- <https://x.com/Alibaba_Qwen/status/1949412072942612873>

---

<a id="gtpo-grpo-s-gtpo-and-grpo-s-token-and-sequence-leve"></a>
## GTPO and GRPO-S: Token and Sequence-Level Reward Shaping with Policy Entropy
**2025** · arXiv 2508.04349 · [uncertain: 论文未在公开摘要/HTML 元数据中披露具体机构，作者姓名暗示国内团队]

> 指出 GRPO/DAPO 的 '粗粒度信用分配' 缺陷 — 同一 response 内所有 token 共享相同的 outcome reward，忽视了推理过程中关键决策点 (高熵 token) 与常规 token 的差异。提出两个 entropy-aware reward shaping 变体：(1) **GTPO (Group Token Policy Optimization)** 按 token 熵占比重新分配 reward (高熵 token 获更大正向奖励/更严苛惩罚)；(2) **GRPO-S** 按序列平均熵 Ĥ_i 做组内 reward 重分布。在 Qwen2.5-7B/32B base 上 AIME24 从 GRPO 的 46.01 提升到 GTPO 的 64.89 (7B) / 68.91 (32B)，超越 DAPO (54.16) 与 vanilla GRPO。

### 📄 论文基本信息
- **title** _论文完整标题_: GTPO and GRPO-S: Token and Sequence-Level Reward Shaping with Policy Entropy
- **authors** _作者列表_:
- Hongze Tan
- Zihan Wang
- Jianfei Pan
- Jinghao Lin
- Hao Wang
- Yifan Wu
- Tao Chen
- Zhihang Zheng
- Zhihao Tang
- Haihua Yang
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2508.04349
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2508.04349
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2508.04349

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 — 基于 policy entropy 的 token/sequence 级 reward shaping
- **key_contribution** _核心贡献（1-3 句话）_:

> 指出 GRPO/DAPO 的 '粗粒度信用分配' 缺陷 — 同一 response 内所有 token 共享相同的 outcome reward，忽视了推理过程中关键决策点 (高熵 token) 与常规 token 的差异。提出两个 entropy-aware reward shaping 变体：(1) **GTPO (Group Token Policy Optimization)** 按 token 熵占比重新分配 reward (高熵 token 获更大正向奖励/更严苛惩罚)；(2) **GRPO-S** 按序列平均熵 Ĥ_i 做组内 reward 重分布。在 Qwen2.5-7B/32B base 上 AIME24 从 GRPO 的 46.01 提升到 GTPO 的 64.89 (7B) / 68.91 (32B)，超越 DAPO (54.16) 与 vanilla GRPO。
- **research_question** _论文试图回答的核心问题_: GRPO/DAPO 把 outcome reward 均匀分给 response 所有 token 是否合理？能否用 policy entropy 区分关键推理决策点与常规 token，给关键点更强的学习信号？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design、advantage_normalization、loss_aggregation

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RL-zero / RLVR (pure RL from base model，rule-based verifiable reward + entropy-aware reshaping)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> GTPO/GRPO-S 都基于 GRPO 框架，核心修改在 reward 分配：(1) **GTPO 公式**：对成功 response (o_i ∈ O⁺) 的 token t，shaped reward r̃_{i,t}⁺ = α_1·r_i + α_2·(H_{i,t}/Σ_k H_{k,t})·d_t，其中 H 为 token entropy，d_t 为该 step 中成功序列数；对失败 response，用倒数熵 1/H 作为惩罚权重 r̃_{j,t}⁻ = α_1·(-1) + α_2·((1/H_{j,t})/Σ_k(1/H_{n+k,t}))·h_t·(-1)，即高熵失败 token 反而被更轻惩罚 (因为它可能只是探索性试错)，低熵 (高自信) 的失败 token 被重罚。(2) **GRPO-S 公式**：按序列平均熵 Ĥ_i 做 reward shaping，r̂_i⁺ = β_1·r_i + β_2·(Ĥ_i/Σ_k Ĥ_k)·n。默认超参 α_1=β_1=1, α_2=β_2=0.1 (entropy 项权重较小，作为主 reward 的软调制)。底层 PPO clip 为 symmetric (1-ε, 1+ε)，advantage 仍按组内归一化。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO (继承 group-relative advantage) + entropy-aware reward shaping

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (mean-std) on shaped rewards：先对每个 token/sequence 做 entropy-aware reward shaping 得到 r̃ 或 r̂，再按组内正/负子集分别归一化 advantage；即 shaping 发生在 reward 层，advantage 计算保持 GRPO 组内 mean-std 结构。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (GTPO) 与 sequence-level (GRPO-S) 两种变体分别对应 token/sequence 粒度的 importance ratio w_{i,t} 与 w̃_i
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric PPO-style clipping：clip(w, 1−ε, 1+ε)，未采用 Clip-Higher 非对称设计
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: GTPO 用 token-level 聚合 (1/Σ|o_k| 按全部 token 总数归一)；GRPO-S 用 sequence-level 聚合 (1/G 按组大小归一)；两个变体分别代表两种 loss aggregation 选择
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla group — 标准 GRPO 组采样，group size G=16 (共 16 response per prompt)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (critic-free, 继承 GRPO 的去 value network 设计)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> rule-based verifiable outcome (base reward r_i ∈ {+1, -1}) + entropy-aware shaping term (α_2/β_2 · entropy weight · scale factor)，混合 base outcome + shaped entropy 信号；仍属 RLVR 范畴，未使用 learned RM 或 PRM
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: explicit via reward shaping — 不同于传统 entropy bonus (加到 loss)，本文将 policy entropy 作为 reward 重分配权重嵌入到 reward 信号本身，实现 token/sequence 级差异化 credit assignment

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen2.5-7B base, Qwen2.5-32B base (与 Dr. GRPO、DAPO 同基座以便横向对比)
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: AIME 2024 (主指标 Pass@32)、AIME 2025 (Pass@32)、MATH 500
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Qwen2.5-7B base 上：GTPO AIME24=64.89 / AIME25=26.67 / MATH500=80.16；GRPO-S AIME24=64.76 / AIME25=23.33 / MATH500=80.07。Qwen2.5-32B base 上：GTPO AIME24=68.91 / AIME25=36.67 / MATH500=85.72；GRPO-S AIME24=67.19 / AIME25=34.33 / MATH500=85.79。所有对比均为 Pass@32。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> Qwen2.5-7B AIME24: GTPO 64.89 vs vanilla GRPO 46.01 = **+18.88 点**; vs DAPO (Forking) 54.16 = +10.73 点；GRPO-S AIME24 64.76 与 GTPO 相近。MATH500 上 GTPO 80.16 vs GRPO 78.62 = +1.54 点 (MATH500 已高位，增益有限)。Qwen2.5-32B AIME24: GTPO 68.91 vs DAPO 较大提升。
- **baselines** _对比的 baseline 方法_: vanilla GRPO (Qwen2.5-7B AIME24=46.01)、DAPO (Forking, Qwen2.5-7B AIME24=54.16)、其他 GRPO 变体 (未全列 [uncertain])
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 约 210 步收敛到最佳性能 (论文 §实验设置)
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 64 GPUs，global batch 128，group size 16 (每 prompt 16 response)，lr 1e-6，prompt max 2048 / response max 4096 tokens

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> GRPO/DAPO 的 **粗粒度 credit assignment** 问题：(1) 同 response 内所有 token 共享 reward，关键推理 step 与填充 token 被等同对待；(2) 高熵 (关键决策) token 与低熵 token 的学习信号无差异，导致 exploration 低效；(3) 失败 response 的硬性 -1 惩罚压制所有 token，包括正确的早期 step。GTPO/GRPO-S 通过 entropy 权重实现差异化信用分配缓解此问题。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Token-level entropy-aware reward shaping (GTPO): 按 H_{i,t} 重分配 reward，高熵成功 token 获更大正向信号
- Inverse entropy penalty for failure tokens: 低熵 (高自信) 错误 token 被重罚，高熵错误 token 被轻罚 (保护探索)
- Sequence-level entropy shaping (GRPO-S): 以序列平均熵 Ĥ_i 为粒度，适合长 CoT 稳定性
- α_1=β_1=1, α_2=β_2=0.1 超参 (entropy 项作为软调制而非主信号)
- 保留 GRPO 的 group-relative advantage 骨架，只改 reward 层，兼容现有训练栈
- 正/负子集分别 normalization 避免两类梯度互相抵消
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 过大的 entropy 权重 (β_2 > 0.1): Figure 5 敏感性分析显示 β_2 过大时性能下降，'excessive entropy bonus detracts from primary objective'
- 未区分成功/失败子集的 entropy shaping (单一全局归一化) — 会让两类梯度互抵
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- entropy 权重 α_2/β_2 敏感性扫描 (0, 0.05, 0.1, 0.2, 0.5)
- token-level (GTPO) vs sequence-level (GRPO-S) 聚合粒度
- 正/负子集分别 normalization vs 联合 normalization
- 方差减少理论证明 (Appendix B.1) 与 reward 守恒性证明 (Prop 2.2)
- 渐近一致性证明 (Prop 2.3)

### 📌 关键字段证据
- **headline_metric**: arXiv 2508.04349 v6 实验表：Qwen2.5-7B GTPO AIME24=64.89, GRPO-S=64.76, DAPO Forking=54.16, GRPO=46.01; Qwen2.5-32B GTPO AIME24=68.91, MATH500=85.72
- **vs_grpo_delta**: arXiv 2508.04349 实验表横向对比，GTPO 相对 vanilla GRPO 在 Qwen2.5-7B AIME24 上 +18.88 点
- **advantage_computation**: arXiv 2508.04349 §2 公式 r̃_{i,t}⁺ = α_1·r_i + α_2·(H_{i,t}/Σ H)·d_t 为 reward shaping；§2 Prop 2.2/2.3 证明 reward 守恒与渐近一致性
- **loss_aggregation**: arXiv 2508.04349 GTPO 为 1/Σ|o_k| token-level，GRPO-S 为 1/G sequence-level
- **training_steps**: arXiv 2508.04349 §实验设置：~210 step 收敛，64 GPUs，global batch 128，group size 16，lr 1e-6
- **ablation_dimensions**: arXiv 2508.04349 §敏感性分析 Figure 5：β_2 > 0.1 性能下降

### 🔗 参考来源
- <https://arxiv.org/abs/2508.04349>
- <https://arxiv.org/abs/2508.04349v6>
- <https://arxiv.org/pdf/2508.04349>
- <https://arxiv.org/html/2508.04349v6>
- <https://huggingface.co/papers/2508.04349>

---

<a id="liteppo-part-i-tricks-or-traps-a-deep-dive-int"></a>
## Part I: Tricks or Traps? A Deep Dive into RL for LLM Reasoning
**2025** · arXiv 2508.08221 · Alibaba Group (主) + 北京交通大学 / HKUST / 南京大学 / 北京大学 / OpenRLHF / CleanRL / Mila

> 系统 ablation GRPO 变体四大设计维度 (Advantage Normalization / Clipping / Masking / Loss Aggregation) 在统一 ROLL 框架下的独立收益，发现多数 trick 在 base 与 instruct 两类模型上效果高度依赖 setup，提出 **LitePPO** — 只用两项最简 trick (group-mean + batch-std 的混合 advantage normalization + token-level loss aggregation) 叠加在 vanilla PPO loss 上，在 Qwen3-4B/8B 上超越 GRPO 与 DAPO 等堆叠多 trick 的方案，为社区提供 'less is more' 的经验基准。

### 📄 论文基本信息
- **title** _论文完整标题_: Part I: Tricks or Traps? A Deep Dive into RL for LLM Reasoning
- **authors** _作者列表_:
- Zihe Liu
- Jiashun Liu
- Yancheng He
- Weixun Wang
- Jiaheng Liu
- Ling Pan
- Xinyu Hu
- Shaopan Xiong
- Ju Huang
- Jian Hu
- Shengyi Huang
- Johan Obando-Ceron
- Siran Yang
- Jiamang Wang
- Wenbo Su
- Bo Zheng
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2508.08221
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2508.08221
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2508.08221
- **code_repo** _官方代码仓库链接_: https://github.com/alibaba/ROLL
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Alibaba Group (主) + 北京交通大学 / HKUST / 南京大学 / 北京大学 / OpenRLHF / CleanRL / Mila

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: 系统 ablation — 独立可重复的 4 维度 trick 剖析，揭示堆叠 trick 的陷阱
- **key_contribution** _核心贡献（1-3 句话）_:

> 系统 ablation GRPO 变体四大设计维度 (Advantage Normalization / Clipping / Masking / Loss Aggregation) 在统一 ROLL 框架下的独立收益，发现多数 trick 在 base 与 instruct 两类模型上效果高度依赖 setup，提出 **LitePPO** — 只用两项最简 trick (group-mean + batch-std 的混合 advantage normalization + token-level loss aggregation) 叠加在 vanilla PPO loss 上，在 Qwen3-4B/8B 上超越 GRPO 与 DAPO 等堆叠多 trick 的方案，为社区提供 'less is more' 的经验基准。
- **research_question** _论文试图回答的核心问题_: 当前 LLM RL 文献中充斥的各类 trick (Clip-Higher / Dynamic Sampling / Token-Level Loss / Overlong Shaping 等) 哪些是真正有效的杠杆，哪些只是特定 setup 的 artifact？最简可 work 的组合是什么？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: advantage_normalization、clipping、loss_aggregation、sampling

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RL-zero / RLVR (critic-free vanilla PPO loss on base 与 instruct)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> LitePPO 不提新算法，方法学贡献是在统一 ROLL 框架下对 4 个 GRPO 变体维度做可重复 ablation：(1) **Advantage Normalization** — 对比 group-level mean+std、batch-level mean+std、group-mean+batch-std (hybrid)、mean-only 四种；发现 hybrid (group-level mean 减中心化 + batch-level std 归一化) 在 base/instruct 上都稳健；(2) **Clipping** — 测试标准 PPO clip 与 Clip-Higher 上界 {0.20, 0.24, 0.28, 0.32}，发现 Clip-Higher 在 base 模型上收益甚微或为负，仅在 instruct + 小模型上偶尔有效；(3) **Masking/Filtering** — 测试 overlong filtering (8k/16k/20k 阈值) 与无过滤，20k 阈值收益递减；(4) **Loss Aggregation** — 对比 sequence-level 与 token-level 聚合，token-level 在 base 上有效但在 instruct 上收益有限。**LitePPO 的最终配方**：vanilla PPO loss + group-mean/batch-std advantage normalization + token-level loss aggregation，无 Clip-Higher、无 Dynamic Sampling、无 overlong 特殊处理。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: vanilla PPO loss (critic-free，不继承 GRPO 的 group-std 归一化)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-level mean + batch-level std (hybrid)：先在每个 prompt group 内减去 group mean 去偏差，再在 batch 全局层面用 batch std 归一化；作者发现纯 group-level std 会在 easy dataset 上导致 gradient explosion (reward 过于集中时 std 趋零)，而纯 batch-level 又丢失 per-prompt 差异，混合方案最稳健。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (标准 PPO 设置)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_:

> symmetric (ε=0.2)：LitePPO 明确不使用 Clip-Higher，ablation 显示 Clip-Higher 对 base 模型基本无增益甚至有损，仅在 instruct + 小模型偶有效；即 DAPO 的 asymmetric clipping 不是跨 setup 的 robust trick。
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean (token-level)：按全部 response token 总数归一化，而非先 per-sequence 平均再 group-mean；在 base 模型上显著优于 sequence-level，在 instruct 模型上只有小幅改善。
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla group — 标准 GRPO 式组采样 (8 samples/prompt)；不使用 DAPO 的 dynamic sampling over-sample 机制；作者没将 Dynamic Sampling 列为 4 维 ablation 之一。
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (critic-free vanilla PPO loss，与 GRPO/REINFORCE 一脉)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable (数学题匹配 boxed 答案)；继承 DeepSeek-R1-Zero 式 RLVR 范式

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen3-4B base 与 Qwen3-8B base (不是 Qwen2.5 系列)
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- AIME 2024
- AIME 2025
- MATH 500
- AMC 23
- OlympiadBench
- MinervaMath
- **baselines** _对比的 baseline 方法_:
- vanilla GRPO
- DAPO (含 Clip-Higher + Dynamic Sampling + Token-Level Loss + Overlong Shaping)
- Dr. GRPO (移除 length/std 归一化)
- GSPO (sequence-level importance ratio)
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 最多 500 training steps (PPO epochs=1, global batch 1024 = rollout 128 × 8 samples/prompt, lr 1e-6)

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> trick 堆叠导致的 'tricks or traps' 悖论：(1) std 归一化在 easy dataset 上因 reward 集中导致 gradient explosion；(2) 各种 trick 在 base 与 instruct 上效果反向；(3) Clip-Higher 过宽上界 (0.32) 在 base 模型收益消失；(4) 长 overlong 阈值 (20k) 收益递减。LitePPO 通过 'less is more' 化解上述陷阱。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Advantage normalization 使用 group-mean + batch-std 混合 (比纯 group-std 或纯 batch-std 稳健)
- Token-level loss aggregation 在 base 模型上显著有效
- Vanilla PPO loss (critic-free) 足以学 reasoning，不必加额外 KL 项
- ROLL 框架提供的统一可重复训练栈 (消除不同实现带来的 artifact)
- 最简组合 (LitePPO = 两项 trick) > 堆叠多 trick
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- Clip-Higher 在 base 模型上几乎无增益甚至负收益 (Figure 15 对比)
- Token-level loss aggregation 在 instruct 模型上收益有限 (小幅或无)
- Overlong filtering 用 20k 阈值收益递减
- 纯 group-level std 归一化在 easy dataset 上导致梯度爆炸 (std→0)
- 堆叠多 trick (DAPO 式 4-trick 组合) 并不总能跑赢最简 LitePPO
- Clip 上界的 'scaling law' 只在 Qwen3-4B 成立，Qwen3-8B 上失效
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- Advantage Normalization (group-std / batch-std / hybrid / mean-only)
- Clipping (标准 PPO clip 与 Clip-Higher 上界 {0.20, 0.24, 0.28, 0.32})
- Masking/Filtering (Overlong filtering 阈值 8k/16k/20k / 无)
- Loss Aggregation (sequence-level 与 token-level)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes — 代码通过 Alibaba ROLL 开源框架 (github.com/alibaba/ROLL) 提供，ablation 配置完整，作者强调论文正是为解决社区 'conflicting conclusions' 问题而做的独立可重复评估

### 📌 关键字段证据
- **authors**: arXiv 2508.08221 v3 作者列表 (16 人)
- **author_lab**: arXiv 2508.08221 作者单位列表，主要 Alibaba Group + BJTU/HKUST/NJU/PKU/OpenRLHF/CleanRL/Mila
- **ablation_dimensions**: arXiv 2508.08221 §3-4 明确 4 维 ablation: Normalization / Clipping / Masking / Loss Aggregation
- **advantage_computation**: arXiv 2508.08221 §4.1 Normalization 小节，hybrid group-mean + batch-std 为 LitePPO 推荐
- **effective_tricks**: arXiv 2508.08221 §5 LitePPO definition：vanilla PPO + group-mean/batch-std advantage normalization + token-level loss
- **ineffective_tricks**: arXiv 2508.08221 §4.2-4.4 负结果：Clip-Higher base 无增益；token-level instruct 收益有限；overlong 20k 递减；std explosion
- **base_model**: arXiv 2508.08221 §5 Experiments: Qwen3-4B base, Qwen3-8B base
- **training_steps**: arXiv 2508.08221 §5 setup: max 500 steps, global batch 1024, lr 1e-6, ppo epochs 1
- **code_repo**: arXiv 2508.08221 conclusion + github.com/alibaba/ROLL

### 🔗 参考来源
- <https://arxiv.org/abs/2508.08221>
- <https://arxiv.org/abs/2508.08221v3>
- <https://arxiv.org/pdf/2508.08221>
- <https://github.com/alibaba/ROLL>
- <https://huggingface.co/papers/2508.08221>

---

<a id="dcpo-dcpo-dynamic-clipping-policy-optimizati"></a>
## DCPO: Dynamic Clipping Policy Optimization
**2025** · arXiv preprint · Baichuan Inc.

> 揭示 GRPO/DAPO 存在严重的零梯度问题（固定 clipping 边界 + 相同 reward 的组内标准化导致大量样本无梯度），提出两项改进：(1) 基于 token 先验概率的动态自适应 clipping (DAC)，对低概率 token 放宽 clipping 窗口以促进探索；(2) 跨累计训练步的平滑优势标准化 (SAS)，改善响应层面的有效利用率。Qwen2.5-Math-7B 上 AIME24 Avg@1 达 46.7，超越 DAPO (36.7)、GRPO (36.7) 与 GSPO (40.0)，非零优势平均提升 28%，训练效率比 DAPO 翻倍。

### 📄 论文基本信息
- **title** _论文完整标题_: DCPO: Dynamic Clipping Policy Optimization
- **authors** _作者列表_:
- Shihui Yang
- Chengfeng Dou
- Peidong Guo
- Kai Lu
- Qiang Ju
- Fei Deng
- Rihui Xin
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2509.02333
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2509.02333
- **code_repo** _官方代码仓库链接_: https://github.com/lime-RL/DCPO
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Baichuan Inc.

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体
- **key_contribution** _核心贡献（1-3 句话）_:

> 揭示 GRPO/DAPO 存在严重的零梯度问题（固定 clipping 边界 + 相同 reward 的组内标准化导致大量样本无梯度），提出两项改进：(1) 基于 token 先验概率的动态自适应 clipping (DAC)，对低概率 token 放宽 clipping 窗口以促进探索；(2) 跨累计训练步的平滑优势标准化 (SAS)，改善响应层面的有效利用率。Qwen2.5-Math-7B 上 AIME24 Avg@1 达 46.7，超越 DAPO (36.7)、GRPO (36.7) 与 GSPO (40.0)，非零优势平均提升 28%，训练效率比 DAPO 翻倍。
- **research_question** _论文试图回答的核心问题_: 为什么 GRPO/DAPO 在 RLVR 训练中大量样本贡献零梯度？如何通过改造 clipping 与 advantage 标准化来最大化每个 rollout 的有效利用率？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: clipping、advantage_normalization、sampling

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> DCPO 在 GRPO 框架上做三处关键修改。(1) Dynamic Adaptive Clipping (DAC)：clipping 边界不再固定，而是根据旧策略对 token 的先验概率 q(x) 自适应确定，上界为 0.5+0.5·sqrt(1+4ε_high/q(x))，下界为 0.5+0.5·sqrt(max(1-4ε_low/q(x),0))，使低概率 token 获得更宽的 clipping 空间以鼓励探索，比值上限统一截断到 10。(2) Smooth Advantage Standardization (SAS)：在每一步既计算当前 batch 的 (μ_new,σ_new)，也维护跨累计步的 (μ_total,σ_total)，将两套标准化加权混合（step-specific 权重 (i-1)/i，cumulative 权重 1/i），再取绝对值较小者作为最终 advantage，缓解相同 reward 被标准化后失效的问题。(3) OTM (Optimal Token Matching) 损失聚合。三项组合使 RUR（Response Utilization Ratio）显著上升并提升整体表现。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (mean-std) 的平滑版本——同时维护当前步 (μ_new,σ_new) 和跨累计步 (μ_total,σ_total)，按 (i-1)/i 与 1/i 加权混合得到两组标准化 advantage，最后选绝对值较小者作为最终 advantage（即 SAS，Smooth Advantage Standardization）
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_:

> dynamic (token-prior)——clipping 边界依赖旧策略 token 概率 q(x)，上界 0.5+0.5·sqrt(1+4ε_high/q(x))、下界 0.5+0.5·sqrt(max(1-4ε_low/q(x),0))；为与 GRPO ε=0.2 对齐取 ε_low≈0.16、ε_high≈0.2，最大比值截断到 10
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean（OTM，Optimal Token Matching 损失聚合，每个 token 等权）
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: no KL（follow DAPO 的做法，移除显式 KL penalty）
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no（critic-free，沿用 GRPO 组相对 baseline）
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable（数学题答案正确性的 0/1 可验证奖励）
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: clip-higher induced——通过动态放宽低概率 token 的 clipping 上界间接维持熵，无显式 entropy term

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen2.5-Math-7B (主结果)、Qwen2.5-14B、另外两个模型（共 4 个）
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: AIME24、AIME25、MATH500、AMC23
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_: AIME24 Avg@1 46.7 / Avg@32 38.8 (Qwen2.5-Math-7B)；AIME25 Avg@1 23.3 / Avg@32 19.0 (Qwen2.5-14B)；MATH500 82.5；AMC23 Avg@1 82.6 / Avg@32 79.8
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> AIME24 Avg@1：DCPO 46.7 vs GRPO 36.7，+10.0 点（+27.2%）；vs DAPO 36.7，+10.0 点；vs GSPO 40.0，+6.7 点。非零优势 RUR：GRPO 平均 43.8% → DCPO 约 71.8%，绝对提升约 28%。训练效率：比 DAPO 翻倍（~2×）。token clipping 比例比 GRPO/DAPO 降低一个数量级。
- **baselines** _对比的 baseline 方法_: GRPO、DAPO、GSPO
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 400 步；generation batch 512，train mini-batch 32，G=16 rollout/prompt
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 32×H20 GPU；训练集 ~25k 问题（DAPO-Math-17K + MATH 难度 3-5 合并）

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_: zero-gradient problem / 训练效率低下——固定 clipping 边界叠加组内相同 reward 的 mean-std 标准化导致大量样本 advantage 为 0、梯度被截断，响应利用率 (RUR) 迅速衰减至 30-40%
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Dynamic Adaptive Clipping (DAC)：token-prior 动态 clipping 边界，低概率 token 更宽窗
- Smooth Advantage Standardization (SAS)：跨累计步的平滑 advantage 标准化，取两套加权结果绝对值较小者
- OTM (Optimal Token Matching) 损失聚合：token 等权聚合
- 三者组合将 Qwen2.5-Math-7B 的 Avg@32 从 GRPO 32.1 → DCPO 38.8
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_: clipping (DAC)、advantage normalization (SAS)、loss aggregation (OTM)、单独各项 vs 组合对比 (Avg@32)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: partial

### 📌 关键字段证据
- **title**: arXiv 2509.02333 abstract page
- **authors**: arXiv 2509.02333 author list, 通讯邮箱 yangshihui@baichuan-inc.com
- **author_lab**: 作者邮箱域名 @baichuan-inc.com
- **clip_strategy**: arXiv 2509.02333 HTML Eq. for dynamic clip bounds: 0.5+0.5·sqrt(1±4ε/q(x))，ε_low≈0.16, ε_high≈0.2, ratio cap=10
- **advantage_computation**: arXiv 2509.02333 HTML, SAS formulation: 加权混合 step-specific 与 cumulative 标准化，取绝对值较小者
- **headline_metric**: arXiv 2509.02333 Table (Qwen2.5-Math-7B AIME24): DCPO 46.7/38.8 vs DAPO 36.7/31.6 vs GRPO 36.7/32.1 vs GSPO 40.0/34.9
- **vs_grpo_delta**: arXiv 2509.02333 摘要: '28% average improvement in nonzero advantage over GRPO across four models, doubled the training efficiency over DAPO'
- **stability_issue_addressed**: arXiv 2509.02333: Response Utilization Ratio (RUR) 分析，GRPO 平均 43.8% → DCPO 71.8% (+28 绝对点)，Qwen2.5-Math-7B 的 GRPO RUR 在第 200 步降至 30%
- **training_steps**: arXiv 2509.02333: 400 训练步, generation batch 512, G=16
- **compute_cost**: arXiv 2509.02333: 32×H20 GPU, ~25k 训练集
- **code_repo**: https://github.com/lime-RL/DCPO (官方仓库，paper 引用)
- **effective_tricks**: arXiv 2509.02333 Ablation Table (Qwen2.5-Math-7B, Avg@32): GRPO 32.1 → +OTM 34.5 → +SAS 35.0 → +DAC 35.8 → DCPO 38.8

### 🔗 参考来源
- <https://arxiv.org/abs/2509.02333>
- <https://arxiv.org/html/2509.02333v1>
- <https://github.com/lime-RL/DCPO>
- <https://huggingface.co/papers/2509.02333>
- <https://www.alphaxiv.org/resources/2509.02333v2>

---

<a id="grpo-lambda-grpo-λ-credit-assignment-improves-llm-r"></a>
## GRPO-λ: Credit Assignment improves LLM Reasoning
**2025** · arXiv preprint (2510.00194) · Huawei Noah / Mila（基于候选搜索信息）[uncertain: 完整机构列表需查 PDF]

> 将经典 RL 的 eligibility trace / λ-return 引入 LLM RL，提供 critic-free 下的长时域 credit assignment。核心创新是一个 **critic-free approximation of temporal-difference error** — 用 token-level log-probabilities 在生成序列后重建 TD error，从而构造 λ-return eligibility trace，无需独立 value network。在 1.5B 至 7B 的 LLaMA-3.1 和 Qwen-2.5 家族上：训练动态改善 30-40%；在 AIME24/Math500/OlympiadMath/MinervaMath/AMC 平均超 GRPO 3+ 点，7B 规模达 4.5 点。把 LLM RL 与经典 RL 的 TD(λ) 算法显式桥接。

### 📄 论文基本信息
- **title** _论文完整标题_: GRPO-λ: Credit Assignment improves LLM Reasoning
- **authors** _作者列表_: Prasanna Parthasarathi、[其余作者 uncertain]
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2510.00194)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2510.00194
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2510.00194

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / credit assignment
- **key_contribution** _核心贡献（1-3 句话）_:

> 将经典 RL 的 eligibility trace / λ-return 引入 LLM RL，提供 critic-free 下的长时域 credit assignment。核心创新是一个 **critic-free approximation of temporal-difference error** — 用 token-level log-probabilities 在生成序列后重建 TD error，从而构造 λ-return eligibility trace，无需独立 value network。在 1.5B 至 7B 的 LLaMA-3.1 和 Qwen-2.5 家族上：训练动态改善 30-40%；在 AIME24/Math500/OlympiadMath/MinervaMath/AMC 平均超 GRPO 3+ 点，7B 规模达 4.5 点。把 LLM RL 与经典 RL 的 TD(λ) 算法显式桥接。
- **research_question** _论文试图回答的核心问题_: GRPO 作为 critic-free 算法，如何解决 long-horizon credit assignment 的问题？能否在不引入 value network 的前提下利用经典 RL 的 eligibility trace / λ-return？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: advantage_normalization、loss_aggregation、critic

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR (rule-based verifiable reward, critic-free)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> GRPO-λ 核心结构：(1) **Critic-free TD error 近似** — 使用已生成 response 的 token-level log-probabilities 构造 TD error 的代理量，不需要单独的 value network；(2) **λ-return eligibility trace** — 把 TD error 按 λ 加权累积，形成 long-horizon credit assignment 信号；(3) **Token-level advantage** — 每个 token 的 advantage 包含 λ-return 信号而非单一 outcome reward 的 group 归一化；(4) 保留 GRPO 的 group-relative 框架，仅在 advantage 计算层插入 λ-return。这使 critic-free 算法获得过去只有 critic-based 算法 (如 PPO+GAE) 才有的 long-horizon 信用分配能力，是 VinePPO 的反方向——VinePPO 用 MC rollout 估计 value，GRPO-λ 用 TD(λ) 替代 value。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO (+ eligibility trace / λ-return)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> λ-return eligibility trace (critic-free) — 用 token-level log-probabilities 近似 TD error，按 λ 加权累积形成 eligibility trace；保留 GRPO 的 group-relative baseline 作为 outcome reward 的 normalization
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (继承 GRPO)
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean with λ-weighted eligibility trace
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla group rollouts (继承 GRPO)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (critic-free, 用 log-probability 近似 TD error 替代 value network)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable (RLVR 标准)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: LLaMA-3.1 与 Qwen-2.5 家族，覆盖 1.5B 至 7B 参数量（包括 LLaMA-3.1-1.5B/7B/8B 和 Qwen-2.5-1.5B/7B）
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- AIME 2024
- MATH 500
- OlympiadMath
- MinervaMath
- AMC
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_: 1.5B-7B 模型上训练动态改善 30-40%；5 benchmark 平均超 GRPO 3+ 点，7B 达 4.5 点 (基于论文 abstract 说法)
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_: 5 benchmark (AIME24/Math500/OlympiadMath/MinervaMath/AMC) 平均超 vanilla GRPO 3+ 点；7B 模型达 4.5 点；训练动态改善 30-40%
- **baselines** _对比的 baseline 方法_: vanilla GRPO、[uncertain: 是否对比 VinePPO / VAPO / DAPO 需查 PDF]

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> Long-horizon credit assignment in critic-free RL — GRPO 的 outcome-only reward 无法给 intermediate token 提供精细信号，GRPO-λ 通过 eligibility trace 把 future reward 以 λ-decay 反向传播到每个 token。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Critic-free TD error approximation from token log-probabilities
- λ-return eligibility trace for long-horizon credit assignment
- 保留 GRPO group-relative baseline 与 rule-based reward
- Token-level advantage with λ-weighted backward propagation
- 1.5B-7B scale 验证跨尺寸有效

### 📌 关键字段证据
- **key_contribution**: arXiv 2510.00194 Abstract：'novel critic-free approximation of the temporal-difference error' + 'λ-return with a reformulation of eligibility traces using token-level log-probabilities'
- **vs_grpo_delta**: arXiv 2510.00194 Abstract：平均比 GRPO 高 3+ 点，7B 达 4.5 点，跨 AIME24/Math500/OlympiadMath/MinervaMath/AMC 5 个 benchmark
- **benchmark_suite**: arXiv 2510.00194 Abstract 明确列出的 5 个数学 benchmark
- **headline_metric**: arXiv 2510.00194 Abstract：'30-40% improved performance during RL training'

### 🔗 参考来源
- <https://arxiv.org/abs/2510.00194>
- <https://arxiv.org/pdf/2510.00194>
- <https://huggingface.co/papers/2510.00194>

---

<a id="it-takes-two-it-takes-two-your-grpo-is-secretly-dpo"></a>
## It Takes Two: Your GRPO Is Secretly DPO
**2025** · arXiv 2510.00977 (v1 2025-10-01, v2 2026-01-30) · Université de Montréal (Yihong Wu / Zhan Su / Jian-Yun Nie) + McGill University & Mila - Quebec AI Institute (Liheng Ma / Xinyu Wang / Mark Coates) + University of Manitoba + The Chinese University of Hong Kong + Zhejiang University + Huawei Noah's Ark Lab + University of Alberta + Alberta Machine Intelligence Institute (Amii)

> 从 contrastive learning 视角重新诠释 GRPO：证明 GRPO 的目标函数在 RLVR 二元奖励下本质上是一个 N-vs-M 对比损失的 Monte Carlo 估计，其与 DPO 的 1-vs-1 对比损失共享相同的梯度结构，group size G 只影响 MC 估计方差而非 bias。在此洞察上提出 2-GRPO (group size=2 的极小配置)：仅在一个 pair 中 r₁≠r₂ 时给出 ±1 的离散 advantage，同时按线性 lr-batch 规则放大 batch size 与学习率以补偿单步梯度方差。实验中 2-GRPO 仅用 12.5% 的 rollout (0.15M vs 1.2M) 和少于 21% 的训练时间 (降幅 >70%)，就在五项数学 benchmark 上与 16-GRPO 达成 98.1% 的平均性能留存，彻底挑战 'GRPO 需要大 group 才能稳定' 的主流假设。

### 📄 论文基本信息
- **title** _论文完整标题_: It Takes Two: Your GRPO Is Secretly DPO
- **authors** _作者列表_:
- Yihong Wu
- Liheng Ma
- Lei Ding
- Muzhi Li
- Xinyu Wang
- Kejia Chen
- Zhan Su
- Zhanguang Zhang
- Chenyang Huang
- Yingxue Zhang
- Mark Coates
- Jian-Yun Nie
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2510.00977 (v1 2025-10-01, v2 2026-01-30)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2510.00977
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2510.00977
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_:

> Université de Montréal (Yihong Wu / Zhan Su / Jian-Yun Nie) + McGill University & Mila - Quebec AI Institute (Liheng Ma / Xinyu Wang / Mark Coates) + University of Manitoba + The Chinese University of Hong Kong + Zhejiang University + Huawei Noah's Ark Lab + University of Alberta + Alberta Machine Intelligence Institute (Amii)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 (rollout 数缩减至极限) / 理论等价性分析 / DPO 桥接
- **key_contribution** _核心贡献（1-3 句话）_:

> 从 contrastive learning 视角重新诠释 GRPO：证明 GRPO 的目标函数在 RLVR 二元奖励下本质上是一个 N-vs-M 对比损失的 Monte Carlo 估计，其与 DPO 的 1-vs-1 对比损失共享相同的梯度结构，group size G 只影响 MC 估计方差而非 bias。在此洞察上提出 2-GRPO (group size=2 的极小配置)：仅在一个 pair 中 r₁≠r₂ 时给出 ±1 的离散 advantage，同时按线性 lr-batch 规则放大 batch size 与学习率以补偿单步梯度方差。实验中 2-GRPO 仅用 12.5% 的 rollout (0.15M vs 1.2M) 和少于 21% 的训练时间 (降幅 >70%)，就在五项数学 benchmark 上与 16-GRPO 达成 98.1% 的平均性能留存，彻底挑战 'GRPO 需要大 group 才能稳定' 的主流假设。
- **research_question** _论文试图回答的核心问题_:

> GRPO 的效用是否真的来自 'large group size 支撑的精确 reward 标准化'？还是其本质是一个隐式对比目标、只要保留正负样本配对即可？如果是后者，那么类似 DPO 的单对 (1-vs-1) 样本是否足够？即 G=2 的 2-GRPO 能否在理论与经验上与 16-GRPO 持平，从而大幅节省 rollout 成本？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: sampling、advantage_normalization、loss_aggregation

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: pure RL (RLVR)：从 Qwen2.5-Math base / DeepSeek-R1-Distill 出发，rule-based verifiable reward 的 group policy gradient 训练
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 2-GRPO 通过两步改造把 GRPO 化简为 DPO 式的对比目标：(1) 理论侧 —— 论文 §3 Proposition 3.2/3.3 证明 GRPO 的 true objective 等价于一个 N-vs-M contrastive loss，其梯度可写成 ∇J = E_q[(1/G⁺) Σ c(o⁺)∇log π(o⁺) - (1/G⁻) Σ c(o⁻)∇log π(o⁻)]，与 DPO 梯度 -β·E[σ(r̂(o⁻)-r̂(o⁺))·(∇log π(o⁺)-∇log π(o⁻))] 共享相同的 positive-negative 对比结构，区别仅在 GRPO 用 importance sampling 而 DPO 用 log-likelihood。在 RLVR 二元 reward 下 advantage 退化为 A⁺=√((1-p̂)/p̂)、A⁻=-√(p̂/(1-p̂))。(2) 算法侧 —— 取 G=2，仅在两条 rollout 奖励不同 (r₁≠r₂) 时计入指示函数，advantage 简化为 ±1 的离散值 (另一个替换：把 2-GRPO 的 std √(p(1-p)) 替换为常量 1/2，等价于 proposition 4.1 的形式)，此时目标可写为 J_{2-GRPO}=E[𝟙(r₁≠r₂)·½·(clip(IR⁺)-clip(IR⁻))]。为补偿单步梯度方差，batch 规模从 Q=32 × G=16 调整为 Q=256 × G=2（每 mini-batch 仍为 512 rollouts），学习率按 Goyal et al. 2017 的线性 lr-batch 规则由 1e-6 提升到 8e-6。Proposition 4.1 证明 2-GRPO advantage 在极限下 unbiased；Proposition 4.4 证明在相同总 rollouts 预算下 2-GRPO 在难题上的 coverage 概率不低于 16-GRPO。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO (Shao et al. 2024) — 保留其 critic-free、token-level importance ratio、对称 clipping 的外壳，只改变 group size 与 advantage 离散化

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (mean-std) 的极限退化：2-GRPO 把 G=2 情况下的 (R - mean)/std 化简为 ±1 的二值 advantage（当 r₁≠r₂），当 r₁=r₂ 时 advantage=0、该对 rollout 被丢弃。论文 §4.1 Proposition 4.1 给出严格证明：在 N→∞ 极限下 E[Y_i,j | X_i,j=x]=x-p，与 16-GRPO 的 true advantage 差一个 1/√(p(1-p)) 缩放因子 (被视作设计选择而非偏置)。另一种等价写法：把 GRPO 原 advantage 中的 √Var(q) 替换为常数 1/2。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (沿用 GRPO / PPO 原始 per-token importance ratio，未改动)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric clip(r, 1-ε, 1+ε) — 论文正文 §2 给出 clipping 函数 C_ε⁺(x)=min(x,1+ε)、C_ε⁻(x)=max(x,1-ε)；A.1 指出 clipping 对轨迹级对比分析不产生影响，因超出区间的 token 梯度为零
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_:

> per-sequence 对比对 (1/G⁺ Σ positives - 1/G⁻ Σ negatives)，在 2-GRPO 下退化为单个 pair 的 ½·(clip(IR⁺) - clip(IR⁻))；batch 维度按 Q 个 prompt × G=2 的平均 (Q 从 32 放大到 256 以维持 mini-batch 512 rollouts)
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla group sampling (G=2 per prompt)；零 advantage 的 pair (r₁=r₂) 在训练中被自动丢弃；temperature=1.0, top-p=1.0 鼓励探索；Qwen-series 训练序列长度 4096，DS-1.5B 为 8192
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no — 与 GRPO 相同保持 critic-free，完全依赖 group baseline 做 advantage 估计
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable：RLVR 设置下的二元 reward (r=1 正确 / r=0 错误)，数学任务由答案核验自动判定
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (未显式加 entropy 正则；仅靠高 temperature 采样与 lr 线性缩放维持探索)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen2.5-Math-1.5B (Qwen-1.5B)、Qwen2.5-Math-7B (Qwen-7B)、DeepSeek-R1-Distill-Qwen-1.5B (DS-1.5B)；1.5B 模型用 4 GPU 训练，7B 用 8 GPU 训练
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- MATH-500
- AMC 2023
- Minerva Math
- AIME 2025
- OlympiadBench
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> 2-GRPO 相对 16-GRPO 在 5 项数学 benchmark 上的平均性能留存 ≈ 98.1%，rollouts 从 1.2M → 0.15M (-87.5%)，训练时间降幅 ≥70%。Table 1 具体数字 (Mean@32 / Pass@32)：(a) Qwen-1.5B on MATH：2-GRPO MATH-500=69.28/87.43, AMC23=49.53/81.76, Minerva=16.25/33.26, AIME2025=9.48/32.88, OlympiadBench=22.31/37.24；16-GRPO 分别为 70.24/87.24, 51.25/83.46, 16.84/33.46, 10.10/35.82, 23.11/37.82；时间 2.05h vs 8.53h (-75.96%)。(b) Qwen-7B on MATH：2-GRPO MATH-500=75.23/89.77, AMC23=64.60/81.53, Minerva=23.13/38.45, AIME2025=12.81/38.85, OlympiadBench=26.39/40.20；16-GRPO 分别为 75.90/88.24, 61.79/80.77, 22.81/37.68, 13.23/34.22, 25.99/40.11；时间 2.43h vs 9.30h (-73.87%)。(c) DS-1.5B on MATH：2-GRPO MATH-500=74.36/88.85, AMC23=56.95/88.63, Minerva=21.28/38.34, AIME2025=24.89/46.79, OlympiadBench=33.69/45.86；16-GRPO 分别为 75.98/89.16, 58.91/87.26, 21.76/38.29, 26.97/56.36, 35.39/47.05；时间 7.07h vs 38.40h (-81.60%)。(d) Qwen-7B on DAPO-Math-Sub：2-GRPO MATH-500=77.43/90.51, AMC23=64.84/91.59, Minerva=21.95/38.05, AIME2025=14.58/33.03, OlympiadBench=29.86/45.24；16-GRPO 77.35/88.79, 69.69/87.31, 24.45/40.04, 14.27/33.73, 28.86/39.84；时间 3.63h vs 17.68h (-79.47%)。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 相对 16-GRPO (本文主对照) 的差异 (Δ = 16→2)：(a) Qwen-1.5B on MATH：MATH-500 -0.96/+0.19, AMC23 -1.71/-1.70, Minerva -0.59/-0.19, AIME2025 -0.62/-2.94, Olympiad -0.80/-0.58；(b) Qwen-7B on MATH：MATH-500 -0.67/+1.53, AMC23 +2.81/+0.76, Minerva +0.32/+0.77, AIME2025 -0.42/+4.63, Olympiad +0.40/+0.09 (7B 上 2-GRPO 甚至更优)；(c) DS-1.5B on MATH：MATH-500 -1.62/-0.31, AMC23 -1.96/+1.38, Minerva -0.48/-0.05, AIME2025 -2.08/-9.56, Olympiad -1.70/-1.19 (DS 的 AIME25 Pass@32 为最大劣势点)；(d) Qwen-7B on DAPO-Math-Sub：MATH-500 +0.08/+1.72, AMC23 -4.85/+4.28, Minerva -2.50/-1.99, AIME2025 +0.31/-0.70, Olympiad +1.00/+5.40。整体上 Mean@32 平均留存 98.1%，Pass@32 平均互有胜负，7B 上 2-GRPO 经常反超 — 强烈支持 'group size 不影响 bias 只影响方差' 的论点。训练时间 Δ 在 -74% 到 -82% 之间，rollout 总数恒定为 1/8。
- **baselines** _对比的 baseline 方法_:
- 16-GRPO (verl 默认实现，主对照)
- base model w/o RL (Qwen-1.5B / Qwen-7B / DS-1.5B 直接 evaluation)
- 4-GRPO / 8-GRPO (Appendix B.2 group-size ablation)
- **training_steps** _总训练 step 数 / token 数 / sample 数_:

> 10 个 epoch 训练；16-GRPO 总 rollouts ≈ 1.2M，2-GRPO 总 rollouts ≈ 0.15M (12.5%)；mini-batch 恒为 512 rollouts，16-GRPO 以 32 prompts × 16 rollouts 实现、2-GRPO 以 256 prompts × 2 rollouts 实现
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 1.5B 模型 4 GPU，7B 模型 8 GPU；wall-clock 典型区间 2.05h-38.40h (取决于模型与数据集)；2-GRPO 相对 16-GRPO 时间降幅在 73.87%-81.60% 之间

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_: 主要解决 rollout 开销过大 / 训练时长过长带来的 RL 可扩展性瓶颈，而非传统的 entropy collapse 或 length explosion；论文论证 2-GRPO 的方差增大可通过 Q (prompt 数) 放大加线性 lr 缩放来对冲，因此不引入新的稳定性问题
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Group size G=2 + Q=256 batch 放大 + lr 按 batch 线性缩放 (1e-6 → 8e-6)：在保持 mini-batch rollouts 不变的前提下把单步方差控制回 16-GRPO 水平
- 丢弃 r₁=r₂ 的零 advantage pair：让训练只在有对比信号的 pair 上发生梯度 (论文 §6 指出若后续实现能跳过这些 rollout 的梯度计算，还可进一步提速)
- 线性 warm-up 10 步 + constant learning rate：避免大 lr (8e-6) 在早期爆炸
- 以 verl 框架默认 GRPO 实现为 baseline，仅修改 group size 与 batch / lr —— 工程成本极低，易被 DAPO/Dr.GRPO 等其他变体正交组合
- 从 DPO 成功 (1 pair) 迁移经验直接推断 GRPO 可用 2 rollouts 训练：用 Proposition 4.1/4.4 保证 advantage unbiased 与 hard-question coverage 不退化
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- [论文观点] 大 group size 本身的贡献：§4.2 与实验表明 G=16 相对 G=2 主要收益是单步梯度方差略低，而非 reward 标准化精度，这与社区认为 'GRPO 需要 large group' 的常识相悖
- 将 r₁=r₂ 的 pair 强行放进 loss：Proposition 4.1 表明这些 pair 对对比目标贡献为零，应被 indicator 屏蔽
- [讨论] 直接按 2-GRPO 单步方差大小而不调整 Q/lr：会导致收敛不足；需配套线性 lr-batch scaling 才能对上 16-GRPO
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- group size (G=2 vs G=4 vs G=8 vs G=16，Appendix B.2)
- batch size × learning rate 组合 (2-GRPO 在 Q=32+lr=1e-6 vs Q=256+lr=8e-6 的对比)
- base model (Qwen2.5-Math-1.5B / Qwen2.5-Math-7B / DS-1.5B)
- 数据集 (MATH vs DAPO-Math-Sub 7.5k)
- in-distribution (MATH test) vs out-of-distribution (AMC23 / Minerva / AIME25 / OlympiadBench) 评估
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> partial — 论文提供完整理论证明、超参表、verl 框架复现说明，但未披露官方代码仓库链接。所有组件 (Qwen2.5-Math base、verl、MATH/DAPO-Math 数据、Math-Verify 自动判定) 均为公开资源，社区可基于 verl 的 GRPO trainer 直接修改 group_size、batch_size、lr 三项复现

### 📌 关键字段证据
- **author_lab**: arXiv 2510.00977 v1 首页作者脚注：1 Université de Montréal，2 McGill University，3 Mila - Quebec AI Institute，4 University of Manitoba，5 CUHK，6 Zhejiang University，7 Huawei Noah's Ark Lab，8 University of Alberta，9 Amii
- **key_contribution**: arXiv 2510.00977 v1 Abstract 与 §4.2：'2-GRPO retains 98.1% of the performance of 16-GRPO, while requiring only 12.5% of the rollouts and 21% of the training time'
- **advantage_computation**: arXiv 2510.00977 v1 §A.1 Equations A_q⁺=√((1-p̂)/p̂), A_q⁻=-√(p̂/(1-p̂))；§4.1 Proposition 4.1 (Case 2) lim E[Y_{i,j}|X_{i,j}=x]=x-p
- **method_summary**: arXiv 2510.00977 v1 §3.3 将 GRPO 目标写成 N-vs-M contrastive loss；§4 提出 2-GRPO 的 Q=256×G=2、lr=8e-6 配方
- **headline_metric**: arXiv 2510.00977 v1 §5.2 Table 1：完整的 2-GRPO vs 16-GRPO 数值矩阵，含训练时间与 Δ% 行
- **training_steps**: arXiv 2510.00977 v1 §5.1 Hyper-parameters：'All models are trained for 10 epochs. 16-GRPO is trained with batch sizes of 32 (32 prompts and 16 rollouts per prompt) and a learning rate 1e-6. 2-GRPO … batch size of 256 (256 prompts and 2 rollouts per prompt). Both case will have 512 rollouts in each mini-batch'
- **compute_cost**: arXiv 2510.00977 v1 §5.1：'All 1.5B models are trained on 4 GPUs. Qwen-7B is trained on 8 GPUs.'；Table 1 wall-clock 从 2.05h 到 38.40h
- **base_model**: arXiv 2510.00977 v1 §5.1 Dataset and Baselines：Qwen-2.5-Math-1.5B, Qwen-2.5-Math-7B, DeepSeek-R1-Distill-Qwen-1.5B
- **reward_source**: arXiv 2510.00977 v1 §A.1：'In the RLVR setting, rewards are binary, which leads to binary advantages given a prompt'
- **ablation_dimensions**: arXiv 2510.00977 v1 Appendix B.2：对 k-GRPO (k=4, 8) 做了 group size ablation；§5.1 与 §5.2 覆盖 3 个 base model × 2 个数据集 × 5 个 benchmark
- **vs_grpo_delta**: arXiv 2510.00977 v1 §5.2 Table 1 的 Δ 行；§5.3 Fig. 1/2 reward 与 eval-score 曲线显示 2-GRPO 与 16-GRPO 在 in-distribution 上基本重合
- **venue**: arXiv 2510.00977 v1 提交日期 2025-10-01，v2 更新 2026-01-30，分类 cs.LG; cs.CL

### 🔗 参考来源
- <https://arxiv.org/abs/2510.00977>
- <https://arxiv.org/html/2510.00977v1>
- <https://arxiv.org/html/2510.00977v2>
- <https://arxiv.org/pdf/2510.00977>
- <https://huggingface.co/papers/2510.00977>
- <https://www.semanticscholar.org/paper/It-Takes-Two:-Your-GRPO-Is-Secretly-DPO-Wu-Ma/6d3646d4ebe0c3ab7c9af63589a93e6c57d504dc>
- <https://openreview.net/forum?id=3axBqFqDgk>
- <https://www.alphaxiv.org/overview/2510.00977v1>

---

<a id="brorl-brorl-scaling-reinforcement-learning-vi"></a>
## BroRL: Scaling Reinforcement Learning via Broadened Exploration
**2025** · arXiv preprint (2510.01180) · NVIDIA (Jian Hu 所在机构) [uncertain: 具体 11 位作者机构分布需查 PDF]

> 实证验证 'scaling via rollout breadth' 比 'scaling via training steps' 更有效：把每个 prompt 的 rollout 从常规 16 扩到 **hundreds (512)**，在已饱和的 ProRL 1.5B 模型上（~3k steps 后 plateau）继续获得显著提升。达到 1.5B 模型跨 benchmark 的 SOTA。论文从经济学角度论证：更多 rollouts 使阶段从 memory-bound 转为 compute-bound，反而节省整体算力。是对 'RL 训练瓶颈 = step 数' 这一默认假设的挑战。与 DAPO Dynamic Sampling / Reinforce-Ada 的 adaptive 路线形成对照，Bro RL 走 'brute-force scale' 路线。

### 📄 论文基本信息
- **title** _论文完整标题_: BroRL: Scaling Reinforcement Learning via Broadened Exploration
- **authors** _作者列表_: Jian Hu、[其余 10 位作者 uncertain]
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2510.01180)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2510.01180
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2510.01180

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: RL scaling / exploration broadening
- **key_contribution** _核心贡献（1-3 句话）_:

> 实证验证 'scaling via rollout breadth' 比 'scaling via training steps' 更有效：把每个 prompt 的 rollout 从常规 16 扩到 **hundreds (512)**，在已饱和的 ProRL 1.5B 模型上（~3k steps 后 plateau）继续获得显著提升。达到 1.5B 模型跨 benchmark 的 SOTA。论文从经济学角度论证：更多 rollouts 使阶段从 memory-bound 转为 compute-bound，反而节省整体算力。是对 'RL 训练瓶颈 = step 数' 这一默认假设的挑战。与 DAPO Dynamic Sampling / Reinforce-Ada 的 adaptive 路线形成对照，Bro RL 走 'brute-force scale' 路线。
- **research_question** _论文试图回答的核心问题_: 当 RL 训练达到 scaling plateau (ProRL 3k step 后)，继续提升应该通过增加 training steps 还是增加 rollouts per prompt？512 vs 16 rollouts 的具体 tradeoff？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: sampling、infra

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR (rule-based verifiable reward)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> BroRL 核心方法：(1) **Rollout scaling from 16 to 512** — 每个 prompt 生成数百条 response 而非常规几十条；(2) **Broadened exploration** — 更多 rollouts 提供更高概率观察到 rare successful trajectory，突破 collapse；(3) **Memory-bound → compute-bound shift** — 扩 rollouts 会让训练阶段从 memory 受限 (因要存多条 trajectory) 变成 compute 受限 (因要跑多次 forward)，后者在现代 GPU 上反而更经济；(4) 具体证明点：在 ProRL (1.5B 模型的 scaling run) 已饱和 ~3k step 的情况下，BroRL 继续显著改进，打破 plateau，达到 1.5B 跨 benchmark SOTA。保留 GRPO/PPO 的标准 loss 框架，只改 rollout 数；作为 enhancement 可与任何 RL 算法组合。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: 继承 RL 算法 (与 GRPO / PPO 兼容)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: 继承底层算法
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: 继承底层算法
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: 继承底层算法
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: 继承底层算法
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: 继承底层算法
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: broadened exploration — 每 prompt 512 rollouts (远高于常规 16)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: 继承底层算法
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: 继承底层算法

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: 1.5B 模型 (ProRL 对应的 1.5B base model scaling run)
- **baselines** _对比的 baseline 方法_:
- ProRL (1.5B scaling run, 常规 16 rollouts/prompt, 已饱和于 ~3k step)

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> ProRL 训练 plateau — 当 RL scaling 达到 ~3k step 后，继续增加 step 不再改进，模型 reward 饱和；BroRL 通过扩展 rollout breadth 而非 depth 打破此 plateau，归因于更高概率观察到 rare successful trajectories。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_: Rollout scaling from 16 → 512 per prompt、Memory-bound → compute-bound 阶段转换，整体算力更经济、作为 enhancement layer 不侵入底层 RL 算法、在 1.5B 模型 plateau 后继续刷新 SOTA

### 📌 关键字段证据
- **key_contribution**: arXiv 2510.01180 Abstract：'increasing number of rollouts per example to hundreds to exhaustively Broaden exploration' + '1.5B parameter model state-of-the-art results'
- **sampling_strategy**: arXiv 2510.01180 Abstract：rollouts per prompt 从 16 扩到 hundreds (含 512 的 ablation setting)
- **stability_issue_addressed**: arXiv 2510.01180 Abstract：解决 ProRL ~3k step plateau

### 🔗 参考来源
- <https://arxiv.org/abs/2510.01180>
- <https://arxiv.org/pdf/2510.01180>
- <https://huggingface.co/papers/2510.01180>

---

<a id="asyppo-asymmetric-proximal-policy-optimization"></a>
## Asymmetric Proximal Policy Optimization (AsyPPO): Mini-critics Boost LLM Reasoning
**2025** · arXiv preprint (2510.01656) · [uncertain: 论文摘要未披露机构，但包含 Johan Obando-Ceron (Mila) 作为合作作者]

> 正面挑战 'critic-free 已胜' 的主流叙事：提出 Asymmetric PPO (AsyPPO)，用**一组轻量 mini-critics** (各自训练在 disjoint prompt shards) 替代传统单一大 critic。通过 inter-critic uncertainty 双重作用：(1) 在 critics agree 处 mask advantage（低学习信号）；(2) 过滤 high-divergence state 的 entropy 正则。仅用 5000 开源样本训练：Qwen3-4B-Base 相对经典 PPO +6%；Qwen3-8B / 14B ~+3%；同步超过 GRPO。是对 Dr. GRPO / VAPO 的 critic 争论的第三条路线——不是抛弃 critic，也不是加回重型 critic，而是 'lightweight ensemble'。

### 📄 论文基本信息
- **title** _论文完整标题_: Asymmetric Proximal Policy Optimization (AsyPPO): Mini-critics Boost LLM Reasoning
- **authors** _作者列表_: Jiacai Liu、Johan Obando-Ceron、[其余作者 uncertain]
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2510.01656)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2510.01656
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2510.01656

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: PPO 变体 / critic 反转路线
- **key_contribution** _核心贡献（1-3 句话）_:

> 正面挑战 'critic-free 已胜' 的主流叙事：提出 Asymmetric PPO (AsyPPO)，用**一组轻量 mini-critics** (各自训练在 disjoint prompt shards) 替代传统单一大 critic。通过 inter-critic uncertainty 双重作用：(1) 在 critics agree 处 mask advantage（低学习信号）；(2) 过滤 high-divergence state 的 entropy 正则。仅用 5000 开源样本训练：Qwen3-4B-Base 相对经典 PPO +6%；Qwen3-8B / 14B ~+3%；同步超过 GRPO。是对 Dr. GRPO / VAPO 的 critic 争论的第三条路线——不是抛弃 critic，也不是加回重型 critic，而是 'lightweight ensemble'。
- **research_question** _论文试图回答的核心问题_: 在 LLM 规模下如何保留 value function 的 credit assignment 能力，同时克服 'conventional value functions 计算昂贵' 的问题？单一 critic 是否可以被 disjoint-shard mini-critic 集成替代？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: critic、advantage_normalization、loss_aggregation

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR (rule-based verifiable reward + critic-augmented policy)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> AsyPPO 核心结构：(1) **Mini-critics ensemble** — 不训练一个大 critic，而是训练 N 个轻量 critic，每个 critic 只看 disjoint prompt shard 的数据，鼓励多样性；(2) **Inter-critic uncertainty utilization** — 当多个 critic 的 value 预测低分歧时，表示 advantage 已充分学习，mask 该 advantage 以减少 overupdate；当高分歧时，表示 value 估计不可靠，从 entropy regularization 中过滤该 state 以抑制盲目探索；(3) **Asymmetric PPO loss** — 正负 advantage 的处理不对称（论文 title 'asymmetric' 来源）。claim: 5000 样本级的极小规模训练即可超越 PPO 与 GRPO，证明 value estimation 在 LLM RL 中未死亡，只是需要新的架构（ensemble 而非 single）。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: PPO (with lightweight mini-critic ensemble)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> GAE with mini-critic ensemble：每个 mini-critic 独立给出 value 估计，组合后计算 GAE-style advantage；使用 inter-critic 方差作为 uncertainty 信号 mask 低学习价值 advantage；不同于 GRPO 的 group-relative，也不同于 VAPO 的单一 critic。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (标准 PPO ratio)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: yes (lightweight mini-critics ensemble, 多个独立 small critic 而非单一大 critic)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable (RLVR 标准)
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: explicit entropy bonus，但仅在 critics 低分歧 state 上应用 (AsyPPO 的核心创新之一)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen3-4B-Base, Qwen3-8B-Base, Qwen3-14B-Base
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_: Qwen3-4B-Base 相对 PPO +6%；Qwen3-8B / 14B-Base 相对 PPO ~+3%（具体 benchmark 名称未在摘要中列出，需查 PDF Table）
- **baselines** _对比的 baseline 方法_: 经典 PPO、GRPO
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 约 5000 开源样本，极小规模训练（论文强调 small-scale）

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> (1) critic 在 LLM 规模下计算昂贵难训练的瓶颈 — 通过 mini-critic ensemble 缓解；(2) advantage over-update — 通过 inter-critic 低分歧 mask 缓解；(3) blind exploration — 通过 high-divergence state 从 entropy 正则中过滤缓解。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Mini-critics ensemble (多个 lightweight critic 各自训练 disjoint prompt shard)
- Inter-critic uncertainty mask for advantage (低分歧时 mask)
- Filter high-divergence state from entropy regularization
- Asymmetric handling of positive vs negative advantage
- 5000 样本的 compact training (证明 value function 在 small-scale 下仍然可学)

### 📌 关键字段证据
- **key_contribution**: arXiv 2510.01656 Abstract：'set of lightweight mini-critics, each trained on disjoint prompt shards'
- **critic_used**: arXiv 2510.01656 Abstract：明确 'restores critics role' 并引入 ensemble critic 设计
- **vs_grpo_delta**: arXiv 2510.01656 Abstract：Qwen3-4B-Base +6% vs PPO, Qwen3-8B/14B-Base ~+3% vs PPO
- **training_steps**: arXiv 2510.01656 Abstract：'only 5,000 open-source samples'

### 🔗 参考来源
- <https://arxiv.org/abs/2510.01656>
- <https://arxiv.org/pdf/2510.01656>
- <https://huggingface.co/papers/2510.01656>

---

<a id="reinforce-ada-reinforce-ada-an-adaptive-sampling-fram"></a>
## Reinforce-Ada: An Adaptive Sampling Framework under Non-linear RL Objectives
**2025** · arXiv preprint (2510.04996) · RLHFlow（开源社区，Wei Xiong 为首作）[uncertain: 具体学术隶属需查 PDF]

> 提出 Reinforce-Ada — 一个 adaptive sampling 框架：基于 successive elimination 思想在线动态分配推理预算，把更多 rollouts 给难度适中的 prompt（正负样本比接近 1:1），而不是把预算均分给所有 prompt。相对 GRPO 的 uniform sampling 在相同总推理预算下收敛速度最多提升 **2×**，平均高 1-3 Avg@32 点。是 DAPO Dynamic Sampling 的升级版——DAPO 只 skip 全对/全错 group，Reinforce-Ada 主动按难度排序并分配。设计为一个可与 GRPO/PPO 等标准 RL 算法组合的 enhancement layer。

### 📄 论文基本信息
- **title** _论文完整标题_: Reinforce-Ada: An Adaptive Sampling Framework under Non-linear RL Objectives
- **authors** _作者列表_: Wei Xiong、Hanze Dong、[其余作者 uncertain]
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2510.04996)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2510.04996
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2510.04996
- **code_repo** _官方代码仓库链接_: https://github.com/RLHFlow/Reinforce-Ada

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: 采样策略 / adaptive budget allocation
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 Reinforce-Ada — 一个 adaptive sampling 框架：基于 successive elimination 思想在线动态分配推理预算，把更多 rollouts 给难度适中的 prompt（正负样本比接近 1:1），而不是把预算均分给所有 prompt。相对 GRPO 的 uniform sampling 在相同总推理预算下收敛速度最多提升 **2×**，平均高 1-3 Avg@32 点。是 DAPO Dynamic Sampling 的升级版——DAPO 只 skip 全对/全错 group，Reinforce-Ada 主动按难度排序并分配。设计为一个可与 GRPO/PPO 等标准 RL 算法组合的 enhancement layer。
- **research_question** _论文试图回答的核心问题_: 在固定推理预算下，如何最优分配每个 prompt 的 rollout 数？按难度动态分配能比均匀分配节省多少计算？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: sampling

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR (与 GRPO/PPO 等 critic-free RL 组合)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> Reinforce-Ada 核心结构：(1) **Successive elimination 排序** — 在线对 prompt 按采样难度排序，类似 multi-armed bandit 的 arm elimination；(2) **Adaptive rollout 分配** — 把更多 rollouts 给难度适中的 prompt (正负样本比接近 1:1，梯度信号最强)，跳过全对/全错的 prompt (DAPO Dynamic Sampling 已做过)；(3) 不同于 DAPO 的『过采样直到 batch 满足』的简单策略，Reinforce-Ada 有显式的 budget optimization 目标；(4) 作为 'enhancement layer' 架在现有 RL 算法之上，不修改 loss / clipping / advantage 计算。效果：相同总 inference 预算下，收敛速度最多 2× 于 GRPO uniform sampling；平均 benchmark 比 GRPO 高 1-3 个 Avg@32 点。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: 适配层 (可用于 GRPO / PPO / 其他 on-policy RL)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: 继承底层算法 (GRPO 的 group-relative 或其他)
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: 继承底层算法
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: 继承底层算法
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: 继承底层算法
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: 继承底层算法
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: adaptive successive elimination — 在线按难度分配 rollout 预算，最多 2× 速度优势
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: 继承底层算法 (通常 no)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable (RLVR 标准)
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: 继承底层算法

### 📊 评估与结果
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_: 相对 uniform sampling (GRPO) 在相同 inference 预算下，收敛速度最多 **2×**；benchmark 平均 Avg@32 高 1-3 点
- **baselines** _对比的 baseline 方法_: vanilla GRPO (uniform sampling)、DAPO Dynamic Sampling (隐含对比)、[uncertain]
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 相同 inference budget 下比 uniform sampling 收敛更快

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_: Uniform sampling 的推理预算浪费：GRPO 把所有 prompt 给相同 rollout 数，而全对/全错 prompt 贡献零梯度，浪费预算；同时难度适中的 prompt 未获足够 rollouts 导致信号稀疏。Reinforce-Ada 主动按难度分配解决两者。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_: Successive elimination 式 adaptive sampling、按 prompt 难度 (正负样本比) 分配 rollout 预算、作为 enhancement layer 不侵入底层 RL 算法、相同总 inference budget 下收敛速度最多 2×
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes — 代码开源于 github.com/RLHFlow/Reinforce-Ada

### 📌 关键字段证据
- **key_contribution**: arXiv 2510.04996 Abstract：'dynamically allocates inference budgets based on prompt difficulty' + 'recovering lost signals and accelerating convergence by up to 2× while maintaining the same total inference budget'
- **headline_metric**: arXiv 2510.04996 Abstract：相对 GRPO 收敛速度 up to 2× speedup
- **code_repo**: arXiv 2510.04996 Abstract：'Code is available at github.com/RLHFlow/Reinforce-Ada'

### 🔗 参考来源
- <https://arxiv.org/abs/2510.04996>
- <https://arxiv.org/pdf/2510.04996>
- <https://github.com/RLHFlow/Reinforce-Ada>
- <https://huggingface.co/papers/2510.04996>

---

<a id="aspo-aspo-asymmetric-importance-sampling-pol"></a>
## ASPO: Asymmetric Importance Sampling Policy Optimization
**2025** · arXiv preprint (2510.06062) · Archer Team [uncertain: 机构归属未在 abstract 披露]

> 指出 DAPO / GRPO 中存在的 **正优势 token 的 IS ratio mismatch** 问题：在标准 PPO clipping 下，高概率 token 的 ratio ≈ 1 从而正 advantage 更新被抑制，而低概率 token 的 ratio 可以很小导致过放大。提出 ASPO (Asymmetric Importance Sampling Policy Optimization)：对**正优势 token 的 IS ratio 做翻转**（用 π_old/π_θ 替代 π_θ/π_old）以对齐负优势 token 的更新动力学；辅以 **soft dual-clipping** 稳定极端更新同时保留梯度流。AIME24 与 LiveCodeBench 显著超越 GRPO；开源 Archer2.0。从 IS 粒度角度给 GRPO 打补丁，与 DAPO Clip-Higher、GSPO sequence-level 形成正交视角。

### 📄 论文基本信息
- **title** _论文完整标题_: ASPO: Asymmetric Importance Sampling Policy Optimization
- **authors** _作者列表_: Jiakang Wang、[其余作者 uncertain]
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2510.06062)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2510.06062
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2510.06062

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / importance sampling 重设计
- **key_contribution** _核心贡献（1-3 句话）_:

> 指出 DAPO / GRPO 中存在的 **正优势 token 的 IS ratio mismatch** 问题：在标准 PPO clipping 下，高概率 token 的 ratio ≈ 1 从而正 advantage 更新被抑制，而低概率 token 的 ratio 可以很小导致过放大。提出 ASPO (Asymmetric Importance Sampling Policy Optimization)：对**正优势 token 的 IS ratio 做翻转**（用 π_old/π_θ 替代 π_θ/π_old）以对齐负优势 token 的更新动力学；辅以 **soft dual-clipping** 稳定极端更新同时保留梯度流。AIME24 与 LiveCodeBench 显著超越 GRPO；开源 Archer2.0。从 IS 粒度角度给 GRPO 打补丁，与 DAPO Clip-Higher、GSPO sequence-level 形成正交视角。
- **research_question** _论文试图回答的核心问题_: 为什么 GRPO / DAPO 中正 advantage token 的更新常常被抑制？IS ratio 在正负 advantage token 上是否应该不对称处理？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: importance_ratio、clipping

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR (rule-based verifiable reward, critic-free, on-policy)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> ASPO 核心结构：(1) **Asymmetric IS flip** — 诊断问题：在标准 PPO 目标中，正 advantage token 若已是高概率 (π_θ/π_old ≥ 1)，clipping 会抑制其进一步更新；相反负 advantage 的 token (π_θ/π_old < 1) 被常规处理。ASPO 对正优势 token 翻转 IS ratio，使用 π_old/π_θ 替代 π_θ/π_old 作为其梯度权重，让正负样本的学习动力学对齐；(2) **Soft dual-clipping** — 在两侧都引入软 clipping 保留梯度流，而非硬截断；(3) 保留 GRPO 的 group-relative baseline 和 token-level advantage，只改 IS / clipping 层。效果上：在 AIME24 和 LiveCodeBench 上显著超越 vanilla GRPO。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO (+ asymmetric IS flip + soft dual-clipping)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: group-relative (mean-std)，继承 GRPO
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (但对正 advantage token 做 IS ratio 翻转)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (critic-free, 继承 GRPO)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable (RLVR 标准)

### 📊 评估与结果
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: AIME 2024、LiveCodeBench、[uncertain: 完整 benchmark 列表需查 PDF]
- **baselines** _对比的 baseline 方法_: vanilla GRPO、DAPO (隐含，因 ASPO 诊断 DAPO 的 IS ratio 问题)、[uncertain]

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> 正 advantage token 的更新抑制问题：在 GRPO / DAPO 中，高概率正确 token 的 π_θ/π_old ≈ 1 使 clipping 抑制其进一步学习，负 advantage 的学习动力学相对更强，导致正负梯度不对称。ASPO 通过翻转正 token IS ratio 对齐两侧。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Asymmetric IS flip for positive advantage tokens (翻转 IS ratio)
- Soft dual-clipping 保留梯度流
- 从 IS 粒度正面攻击 GRPO/DAPO 的正样本更新问题
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 标准对称 PPO clipping 对正负样本的处理 — 正 advantage token 的更新被有效抑制
- 硬 clipping (ε=0.2) — 导致梯度截断过猛
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_: symmetric vs asymmetric IS ratio、hard vs soft dual-clipping、不同 ε 阈值、[uncertain: 具体 ablation 需查 PDF]
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: partial — 论文提及开源 Archer2.0，具体仓库地址需查 PDF

### 📌 关键字段证据
- **key_contribution**: arXiv 2510.06062 Abstract：'IS ratios of positive-advantage tokens are mismatched' + 'flips the IS ratios of positive-advantage tokens'
- **clip_strategy**: arXiv 2510.06062 Abstract：'soft dual-clipping mechanism to stabilize extreme updates while maintaining gradient flow'
- **reproducibility**: arXiv 2510.06062 Abstract：开源 Archer2.0

### 🔗 参考来源
- <https://arxiv.org/abs/2510.06062>
- <https://arxiv.org/pdf/2510.06062>
- <https://huggingface.co/papers/2510.06062>

---

<a id="roll-flash-part-ii-roll-flash-accelerating-rlvr"></a>
## Part II: ROLL Flash — Accelerating RLVR and Agentic Training with Asynchrony
**2025** · arXiv preprint (2510.11345) · Alibaba ROLL (LitePPO / Part I: Tricks or Traps 同团队)

> LitePPO / Part I: Tricks or Traps 团队的正式 **Part II** — 但侧重**系统级加速**而非算法续篇。核心贡献：(1) **Fine-grained parallelism** — 细粒度并行化 RL 训练 pipeline；(2) **Rollout-train decoupling** — 解耦 rollout 与训练阶段，实现 fully asynchronous 架构；(3) **Flexible programming interfaces** — 通过 queue scheduling 与 environment-level asynchronous execution 支持高效 rollout。性能：相对 synchronous RL post-training baseline，**RLVR 任务 2.24× 提速，agentic 任务 2.72× 提速** (相同 GPU 预算)；同时验证 off-policy 算法在异步训练下性能与同步训练持平。重要含义：**算法版 Part II 截至 2026-04 未发布**——社区期待的 'Tricks or Traps 第二部分' 是系统层面而非算法层面。

### 📄 论文基本信息
- **title** _论文完整标题_: Part II: ROLL Flash — Accelerating RLVR and Agentic Training with Asynchrony
- **authors** _作者列表_:
- Han Lu
- [其余作者 uncertain，团队与 LitePPO / Part I: Tricks or Traps 同属 Alibaba ROLL]
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2510.11345)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2510.11345
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2510.11345
- **code_repo** _官方代码仓库链接_: https://github.com/alibaba/ROLL
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Alibaba ROLL (LitePPO / Part I: Tricks or Traps 同团队)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: 系统加速 / 异步 RLVR infra
- **key_contribution** _核心贡献（1-3 句话）_:

> LitePPO / Part I: Tricks or Traps 团队的正式 **Part II** — 但侧重**系统级加速**而非算法续篇。核心贡献：(1) **Fine-grained parallelism** — 细粒度并行化 RL 训练 pipeline；(2) **Rollout-train decoupling** — 解耦 rollout 与训练阶段，实现 fully asynchronous 架构；(3) **Flexible programming interfaces** — 通过 queue scheduling 与 environment-level asynchronous execution 支持高效 rollout。性能：相对 synchronous RL post-training baseline，**RLVR 任务 2.24× 提速，agentic 任务 2.72× 提速** (相同 GPU 预算)；同时验证 off-policy 算法在异步训练下性能与同步训练持平。重要含义：**算法版 Part II 截至 2026-04 未发布**——社区期待的 'Tricks or Traps 第二部分' 是系统层面而非算法层面。
- **research_question** _论文试图回答的核心问题_: 如何在不损失训练效果的前提下加速 RLVR / agentic RL 训练？同步与异步 rollout-train 架构能否等效？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: infra

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR + agentic RL (适配 GRPO / PPO / off-policy 各类 RL 算法)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> ROLL Flash 作为系统架构论文，核心构建：(1) **Fine-grained parallelism** — 把 RL pipeline 拆解成更细粒度的并行单元，每个单元独立调度；(2) **Rollout-train decoupling** — rollout 与 policy update 解耦，可在不同步骤独立推进，避免 GPU 空闲等待；(3) **Queue scheduling** — 高级调度策略管理 rollout 队列；(4) **Environment-level async** — agentic 任务的环境交互也异步化，不阻塞 policy update；(5) **Off-policy 支持** — 异步架构天然需要 off-policy 稳定性，论文实证验证多个 off-policy 算法在异步下与同步持平；(6) 不直接改变 RL 算法本身，是 pure system layer。相对同步 baseline 在 RLVR 提速 2.24×，agentic 2.72×。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: 系统架构层，兼容多种 RL 算法 (GRPO / PPO / 各类 off-policy)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: 继承底层 RL 算法
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: 继承底层 RL 算法
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: 继承底层 RL 算法
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: 继承底层 RL 算法
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: 继承底层 RL 算法
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: asynchronous rollout with queue scheduling + environment-level async execution
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: 继承底层 RL 算法
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable (RLVR) + agentic task rewards
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: 继承底层 RL 算法

### 📊 评估与结果
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_: 相同 GPU 预算下：RLVR 任务 **2.24×** 提速，agentic 任务 **2.72×** 提速 vs synchronous baseline；off-policy 算法与同步训练性能持平
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_: 不改变 algorithm，不给出 vs GRPO 的 accuracy delta；只给出速度 delta：2.24× (RLVR) / 2.72× (agentic) vs synchronous baseline
- **baselines** _对比的 baseline 方法_: 同团队的 synchronous ROLL / LitePPO 基线、[uncertain: 完整对比列表需查 PDF]
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: **相同 GPU 预算**下 2.24×-2.72× 提速是论文核心 claim

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_: RL 训练的 GPU 利用率 bottleneck：同步架构下 rollout 阶段 GPU 常空闲，policy update 阶段 inference GPU 常空闲；ROLL Flash 通过细粒度并行化 + rollout-train 解耦把两者重叠。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Fine-grained parallelism (RL pipeline 细粒度拆分)
- Rollout-train decoupling (异步执行两阶段)
- Queue scheduling for rollout management
- Environment-level async for agentic tasks
- Off-policy algorithms 在异步下性能不降
- RLVR 2.24× 与 agentic 2.72× 提速 (vs 同步 baseline)
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_: 同步 vs 异步架构、并行粒度 (coarse vs fine)、rollout queue 调度策略、off-policy algorithm 在异步下的稳定性
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes — 通过 Alibaba ROLL 开源框架 (github.com/alibaba/ROLL) 提供，同 Part I: Tricks or Traps 与 LitePPO

### 📌 关键字段证据
- **key_contribution**: arXiv 2510.11345 Abstract：'asynchronous training architecture' + 'queue scheduling and environment-level asynchronous execution'
- **headline_metric**: arXiv 2510.11345 Abstract：'up to 2.24x speedup on RLVR tasks and 2.72x on agentic tasks, using the same GPU budget as synchronous baselines'
- **stability_issue_addressed**: arXiv 2510.11345 Abstract：验证 off-policy 算法在异步下与同步持平
- **author_lab**: arXiv 2510.11345 题目中标注 'Part II'，与 LitePPO Part I: Tricks or Traps 同团队 (Alibaba ROLL)

### 🔗 参考来源
- <https://arxiv.org/abs/2510.11345>
- <https://arxiv.org/pdf/2510.11345>
- <https://github.com/alibaba/ROLL>
- <https://huggingface.co/papers/2510.11345>

---

<a id="r3-stabilizing-moe-reinforcement-learning-b"></a>
## Stabilizing MoE Reinforcement Learning by Aligning Training and Inference Routers
**2025** · arXiv preprint (2025-10) — 同步提交 OpenReview 6LORvHYkV3 · Xiaomi Corporation (LLM-Core Division) + Peking University (State Key Laboratory of Multimedia Information Processing)

> 提出 Rollout Routing Replay (R3)：从推理引擎记录 MoE 专家路由决策，在训练前向过程中强制重放相同路由，从源头消除 MoE 模型在 RL 训练中 training-inference router 不一致问题。R3 可与 GRPO/GSPO/DAPO 正交组合，在 Qwen3-30B-A3B 上显著优于 GSPO 与 TIS，防止训练崩溃。被 Zheng et al. 2025 (arXiv 2512.01374, Qwen Team) 从一阶近似理论角度证明为 MoE off-policy RL 的必需组件之一。

### 📄 论文基本信息
- **title** _论文完整标题_: Stabilizing MoE Reinforcement Learning by Aligning Training and Inference Routers
- **authors** _作者列表_:
- Wenhan Ma
- Hailin Zhang
- Liang Zhao
- Yifan Song
- Yudong Wang
- Zhifang Sui
- Fuli Luo
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2025-10) — 同步提交 OpenReview 6LORvHYkV3
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2510.11370
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2510.11370
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Xiaomi Corporation (LLM-Core Division) + Peking University (State Key Laboratory of Multimedia Information Processing)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / MoE RL 稳定性 / training-inference consistency
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 Rollout Routing Replay (R3)：从推理引擎记录 MoE 专家路由决策，在训练前向过程中强制重放相同路由，从源头消除 MoE 模型在 RL 训练中 training-inference router 不一致问题。R3 可与 GRPO/GSPO/DAPO 正交组合，在 Qwen3-30B-A3B 上显著优于 GSPO 与 TIS，防止训练崩溃。被 Zheng et al. 2025 (arXiv 2512.01374, Qwen Team) 从一阶近似理论角度证明为 MoE off-policy RL 的必需组件之一。
- **research_question** _论文试图回答的核心问题_: MoE 模型在 RL 训练中，推理引擎（SGLang/vLLM）与训练引擎（Megatron）的专家路由为何不一致？这种不一致如何导致 token-level IS 比率失效、训练崩溃？能否通过强制对齐路由来解决？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: sampling、infra、loss_aggregation

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 核心观察：对 Qwen3-30B-A3B 测量发现训练-推理引擎之间约 10% 的路由器选择不同专家，导致 94% 的 tokens 在至少一层 MoE 选择了不同专家，训练-推理 KL 散度 (1.535×10⁻³) 显著高于 Dense 基线 Qwen3-8B (6.4×10⁻⁴)。R3 机制：(1) 在 rollout 阶段推理引擎生成时记录每层每 token 的 TopK 路由掩码 I_infer；(2) 训练前向时 MoE 层不使用 I_train=TopKMask(s_train, K) 而改用 I_infer 作为硬 mask，softmax 仍在 s_train 上计算以保留梯度流：g_replay,i = I_infer,i·exp(s_train,i) / Σ_j I_infer,j·exp(s_train,j)，输出 y_replay = Σ g_replay,i · E_i(x_train)。路由掩码可与 KV cache 一同缓存，与 prefix cache 无缝集成，支持 multi-turn rollout。R3 在 MoE 层级操作，与 policy update 层级的 GRPO/GSPO/DAPO 正交，可即插即用。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO (Shao et al. 2024) 与 GSPO (Zheng et al. 2025) 作为可组合的 base；R3 本身不修改 policy update 规则，只重放路由

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: 沿用 base algorithm 的 group-relative advantage：GRPO 使用 (r_i - mean) / std，GSPO 使用 sequence-level group baseline。R3 不改变 advantage 计算，只改变 MoE 前向路由
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: 沿用 base algorithm 的 IS 层级：GRPO+R3 为 token-level，GSPO+R3 为 sequence-level；R3 本身是正交的路由对齐技术
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: 沿用 base algorithm：GRPO 使用 ε_low=0.2, ε_high=0.27；GSPO 使用 ε_low=3×10⁻⁴, ε_high=4×10⁻⁴ (sequence-level)；TIS 使用 C=2 上界截断。R3 正交于 clipping 策略
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: 沿用 base algorithm；论文核心论点是路由对齐独立于 loss 聚合方式
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: 沿用 base algorithm；论文以训练-推理 logits KL 散度作为诊断指标证明 R3 把 KL 从 1.535×10⁻³ 降到 7.5×10⁻⁴（接近 Dense 基线 6.4×10⁻⁴），降幅约 2 倍
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> rollout engine 为 SGLang，training engine 为 Megatron-LM，框架为 VeRL；rollout 时记录路由决策并缓存；multi-step 设置 mini_step=8, max_global_step=180；single-step 设置 mini_step=1；batch size 256 per mini-batch，n=8，每轮 2048 samples；prompt 最大 2048 tokens，生成最大 30,720 tokens；dynamic sampling 保留部分正确样本
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no — critic-free，沿用 GRPO/GSPO 的 group baseline
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable — 约 100,000 个可验证数学题，来源 BigMath、ORZ 等公开数据集
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: no explicit entropy term；论文未报告 clip-higher 特定设置

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen3-30B-A3B-Base 与 Qwen3-30B-A3B-SFT (MoE, 30B 总参, 3B active)；Dense 对照组为 Qwen3-8B
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: AIME24 (Avg@32)、AIME25 (Avg@32)、AMC23 (Avg@16)、MATH500 Level 5 (Avg@4)；共 4 个数学推理 benchmark
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Multi Mini-Step (mini_step=8, max_global_step=180, Base model) 上的 Average (AIME24/AIME25/AMC23/MATH500 L5)：GRPO=48.84 → GSPO=66.76 → GRPO+R3=68.05 → GSPO+R3=69.00。Single Mini-Step (SFT Model) 上的 Average：GRPO=62.23 → GRPO+TIS=66.24 → GRPO+R3=71.83 (+9.60 vs GRPO, +5.58 vs TIS)。Single Mini-Step (Base Model) Average：GRPO=61.69 → GRPO+TIS=69.22 → GRPO+R3=70.73。具体分项 (GRPO+R3, SFT, Single step)：AIME24=62.92, AIME25=41.98, AMC23=93.91, MATH500 L5=89.93
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> Multi Mini-Step (Base)：GRPO+R3 vs GRPO = +19.21 平均分 (48.84→68.05)；GRPO+R3 vs GSPO = +1.29 (66.76→68.05)；GSPO+R3 vs GSPO = +2.24 (66.76→69.00)。Single Mini-Step (SFT)：GRPO+R3 vs GRPO = +9.60 (62.23→71.83)；GRPO+R3 vs GRPO+TIS = +5.58 (66.24→71.83)；发现 GRPO+TIS+R3 反而低于 GRPO+R3 (-1.69) 说明 TIS+R3 组合冗余。Single Mini-Step (Base)：GRPO+R3 vs GRPO = +9.04 (61.69→70.73)；GRPO+R3 vs GRPO+TIS = +1.51
- **baselines** _对比的 baseline 方法_:
- GRPO (Shao et al. 2024)
- GSPO (Zheng et al. 2025)
- GRPO+TIS (Truncated Importance Sampling, Yao et al. 2025)
- GRPO+TIS+R3 (组合对比)
- GSPO+R3 (正交组合)
- Dense 基线 Qwen3-8B (作为 routing consistency 参照)
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 多 mini-step 设置: max 180 global steps, mini_step=8；single mini-step 设置: mini_step=1；总样本量 2048/round × 180 steps
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 论文未直接报告 GPU 小时；基础设施: Inference=SGLang, Training=Megatron-LM, Framework=VeRL；multi-step lr=1×10⁻⁶，single-step lr=3×10⁻⁶

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> MoE expert routing training-inference inconsistency — 推理引擎 (SGLang) 与训练引擎 (Megatron) 对同一模型同一输入产生不同的 TopK 路由决策，导致 token-level IS ratio 在 MoE 上数学上失效。具体测量：约 10% routers 选择不同专家 (router-level)；94% tokens 在至少一层选择了不同专家 (token-level)；每 token 平均约 6 个 routers 不一致 (sequence-level across layers)。这种不一致导致 GRPO 在 step 60-120 之间 collapse，TIS 在 step 105 collapse；R3 全程 180 steps 无崩溃。F(τ=2) 极端 token 比例从 0.1 (10%) 降到 10⁻⁴ 以下
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Rollout Routing Replay (R3)：在训练前向重放推理引擎的路由掩码 I_infer，保留 softmax 梯度流
- Routing mask 与 KV cache 一同缓存，与 prefix caching 无缝集成，无额外通信开销
- Dynamic sampling 只保留部分正确样本用于梯度计算
- R3 与 GSPO 正交叠加：GSPO+R3 进一步提升 +2.24 平均分
- R3 单独使用即可超越 GRPO+TIS：single-step SFT 上 +5.58 平均分
- 防崩溃：GRPO alone collapse at step 60-120, TIS collapse at step 105, GRPO+R3 全程 180 steps 无崩溃
- KL 散度下降：训练-推理 logits KL 从 1.535×10⁻³ 降到 7.5×10⁻⁴，约为 Dense 基线 (6.4×10⁻⁴) 的 1.17 倍
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- TIS + R3 组合冗余：在 GRPO+TIS+R3 组合中，TIS+R3 反而比 GRPO+R3 单独使用低 1.69 分 (Single step SFT)。说明 TIS 的截断校正与 R3 的路由对齐作用重叠，甚至可能互相削弱
- 单独 TIS (Truncated Importance Sampling, threshold C=2) 在 step 105 即崩溃，说明 token-level IS 截断无法从根本上解决 MoE 路由不一致
- 单独 GRPO 在 step 60-120 之间崩溃，说明不做路由对齐也不做序列级 IS 校正的 MoE RL 不可行
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- GRPO vs GSPO vs GRPO+TIS vs GRPO+R3 vs GSPO+R3 vs GRPO+TIS+R3 (算法组合)
- Multi mini-step (mini_step=8) vs Single mini-step (mini_step=1) (off-policiness)
- Base Model vs SFT Model (基座类型)
- Qwen3-30B-A3B (MoE) vs Qwen3-8B (Dense) (路由一致性对照)
- KL divergence, F(τ) 极端 token 比例, 崩溃 step 数等 stability diagnostic metrics
- Router 级/Token 级/Sequence 级三种 inconsistency 度量
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> partial — 无官方代码仓库公开；但实验基于开源 Qwen3-30B-A3B 基座、开源 VeRL 框架、开源 SGLang 与 Megatron-LM、公开数据集 (BigMath, ORZ)；R3 算法描述清晰 (g_replay 公式、TopK 替换逻辑)，社区可基于 VeRL 插件重现；Xiaomi MiMo-V2-Flash 模型使用 R3 思路但权重另行发布
- **follow_up_citation_count** _被后续 GRPO 变体论文引用的次数（relative impact indicator）_:

> 2025-10 发布后被 Chujie Zheng et al. 2025 (arXiv 2512.01374, GSPO Part II) 直接引用作为 MoE off-policy RL 的必需组件（§3.2 式 119），并进入其 MiniRL+R3 recipe；被 Xiaomi MiMo-V2-Flash tech report 采用

### ℹ️ 其他信息
- **reproducibility_notes**:

> 官方代码未开源但算法描述足够完整可自行实现；关键实现要点：(1) rollout 引擎 SGLang 需要暴露每层 TopK 路由掩码接口；(2) 训练引擎 Megatron 的 MoE 前向需接受外部路由掩码参数并用 softmax 重新计算门控权重；(3) 路由掩码与 KV cache 一同存储以支持 prefix 复用；(4) VeRL 作为 RL 协调框架可做二次开发入口。Qwen Team Zheng et al. 2025 (arXiv 2512.01374) 独立复现 R3 并验证其在 off-policy 高 gbs 设置下必需

### 📌 关键字段证据
- **title**: arXiv 2510.11370 标题页
- **authors**: arXiv HTML 作者列表, Xiaomi LLM-Core + Peking University 双单位
- **year**: arXiv v1 2025-10-13, v2 2025-10-21
- **venue**: arXiv preprint; 同步 OpenReview forum 6LORvHYkV3
- **arxiv_id**: 2510.11370
- **author_lab**: arXiv HTML 作者单位：'done during an internship at Xiaomi Corporation'，'Peking University, State Key Laboratory of Multimedia Information Processing'
- **key_contribution**: Abstract + §1 Introduction；R3 正式名 Rollout Routing Replay
- **method_summary**: §3 Method 部分 g_replay 公式；§3.x R3 vs R2 对比；Prefix caching 集成讨论
- **advantage_computation**: 沿用 GRPO/GSPO; R3 为 MoE 层级正交技术
- **importance_ratio_level**: §3 讨论与 GRPO (token-level) 与 GSPO (sequence-level) 的正交性
- **clip_strategy**: 实验节列出 GRPO/GSPO/TIS 的 ε 设置 (GRPO ε_low=0.2/ε_high=0.27; GSPO ε_low=3e-4/ε_high=4e-4; TIS C=2)
- **sampling_strategy**: §4 实验设置: SGLang/Megatron-LM/VeRL, batch 256, n=8, 2048 samples/round
- **reward_source**: §4 数据集: BigMath + ORZ 等公开可验证数学题约 10 万题
- **base_model**: §4 Qwen3-30B-A3B Base 与 SFT + Qwen3-8B Dense 对照
- **benchmark_suite**: Table 1 标题: AIME24/AIME25 (Avg@32), AMC23 (Avg@16), MATH500 L5 (Avg@4)
- **headline_metric**: Table 1 具体数字: GRPO=48.84, GSPO=66.76, GRPO+R3=68.05, GSPO+R3=69.00 (Multi Base)；GRPO+R3=71.83 (Single SFT); Single Base 数值类似
- **vs_grpo_delta**: Table 1 各行 delta 计算
- **stability_issue_addressed**: §2 Analysis: 10% routers differ, 94% tokens differ in at least one layer; KL 1.535e-3 → 7.5e-4; F(τ=2) > 0.1 → < 1e-4
- **effective_tricks**: §4 Experiments: 崩溃 step 对比 (GRPO step 60-120, TIS step 105, R3 no collapse)
- **ineffective_tricks**: Table 1: GRPO+TIS+R3 < GRPO+R3 证明 TIS+R3 冗余
- **base_algorithm**: §3 R3 形式化与 GRPO/GSPO 的正交叠加

### 🔗 参考来源
- <https://arxiv.org/abs/2510.11370>
- <https://arxiv.org/html/2510.11370v1>
- <https://huggingface.co/papers/2510.11370>
- <https://openreview.net/forum?id=6LORvHYkV3>
- <https://openreview.net/pdf/4b6ae1cb9996eaa2f9b6ad66015bba402a1d7608.pdf>
- <https://www.researchgate.net/publication/396459237_Stabilizing_MoE_Reinforcement_Learning_by_Aligning_Training_and_Inference_Routers>
- <https://www.emergentmind.com/topics/rollout-routing-replay-r3>
- <https://arxiv.org/html/2512.01374v3>
- <https://huggingface.co/XiaomiMiMo/MiMo-V2-Flash>

---

<a id="tongyi-deepresearch-tongyi-deepresearch-technical-report"></a>
## Tongyi DeepResearch Technical Report
**2025** · arXiv 2025 (October) · Tongyi Lab, Alibaba Group (Tongyi DeepResearch Team)

> Tongyi DeepResearch 提出首个端到端开源 deep research agent 训练范式：(1) 把 agent 训练拆为 mid-training (Agentic CPT) + post-training (cold-start SFT + agentic RL) 两阶段，并在 Qwen3-30B-A3B-Base (MoE 30.5B 总参 / 3.3B 激活) 上构建；(2) 一个全自动、零人工标注的多阶段数据合成 pipeline (entity-anchored open-world memory → set-theoretic 难度递增 → PhD-level 知识图谱 random-walk QA)；(3) 严格 on-policy 的『定制化 GRPO + token-level loss + leave-one-out advantage + 负样本选择性过滤』训练算法，把 RL 训练稳定性归因于环境与数据质量而非算法新颖性；(4) Heavy Mode 测试时 parallel-then-synthesize 扩展。在仅 3.3B 激活参数下取得 HLE 32.9 / BrowseComp 43.4 / BrowseComp-ZH 46.7 / GAIA 70.9 / xbench-DeepSearch 75.0 / WebWalkerQA 72.2 / FRAMES 90.6 / xbench-DeepSearch-2510 55.0，超越 OpenAI o3、DeepSeek-V3.1、Gemini DeepResearch 等开源/闭源系统，成为首个全栈开源的 SOTA deep research agent。

### 📄 论文基本信息
- **title** _论文完整标题_: Tongyi DeepResearch Technical Report
- **authors** _作者列表_:
- Yong Jiang (Project Leader)
- Baixuan Li
- Bo Zhang
- Dingchu Zhang
- Fei Huang
- Guangyu Li
- Guoxin Chen
- Huifeng Yin
- Jialong Wu
- Jingren Zhou
- Kuan Li
- Liangcai Su
- Litu Ou
- Liwen Zhang
- Pengjun Xie
- Rui Ye
- Wenbiao Yin
- Xinmiao Yu
- Xinyu Wang
- Xixi Wu
- Xuanzhong Chen
- Yida Zhao
- Zhen Zhang
- Zhengwei Tao
- Zhongwang Zhang
- Zile Qiao
- et al. (56 contributors total)
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2025 (October)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2510.24701
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2510.24701
- **code_repo** _官方代码仓库链接_: https://github.com/Alibaba-NLP/DeepResearch
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Tongyi Lab, Alibaba Group (Tongyi DeepResearch Team)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / agentic long-horizon RL / 系统 + 框架 + 工业报告
- **key_contribution** _核心贡献（1-3 句话）_:

> Tongyi DeepResearch 提出首个端到端开源 deep research agent 训练范式：(1) 把 agent 训练拆为 mid-training (Agentic CPT) + post-training (cold-start SFT + agentic RL) 两阶段，并在 Qwen3-30B-A3B-Base (MoE 30.5B 总参 / 3.3B 激活) 上构建；(2) 一个全自动、零人工标注的多阶段数据合成 pipeline (entity-anchored open-world memory → set-theoretic 难度递增 → PhD-level 知识图谱 random-walk QA)；(3) 严格 on-policy 的『定制化 GRPO + token-level loss + leave-one-out advantage + 负样本选择性过滤』训练算法，把 RL 训练稳定性归因于环境与数据质量而非算法新颖性；(4) Heavy Mode 测试时 parallel-then-synthesize 扩展。在仅 3.3B 激活参数下取得 HLE 32.9 / BrowseComp 43.4 / BrowseComp-ZH 46.7 / GAIA 70.9 / xbench-DeepSearch 75.0 / WebWalkerQA 72.2 / FRAMES 90.6 / xbench-DeepSearch-2510 55.0，超越 OpenAI o3、DeepSeek-V3.1、Gemini DeepResearch 等开源/闭源系统，成为首个全栈开源的 SOTA deep research agent。
- **research_question** _论文试图回答的核心问题_: 如何在不依赖昂贵人工标注、不依赖 off-policy 经验回放、无需大模型的前提下，端到端训练一个能在长时域多轮 tool use + 信息检索任务中达到 SOTA 的 small-MoE agent？算法应如何最简化、稳定性应来自哪里 (算法 vs 数据 vs 环境)？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_:
- advantage_normalization
- sampling
- loss_aggregation
- kl_regularization
- infra
- reward_design

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_:

> Agentic mid-training (continual pre-training, NTP loss) → Agentic post-training (cold-start SFT → on-policy RLVR)。整体为 SFT+RL 但 SFT 是 cold-start 用以稳定 format，RL 是主要能力提升阶段，reward 为 0/1 verifiable 答案匹配 (RLVR)。
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> (1) 模型: Qwen3-30B-A3B-Base，MoE 30.5B 总参 / 3.3B 激活 / 128K 上下文。(2) Mid-training: 两阶段 Agentic CPT，第一阶段 32K 上下文用大规模合成 agent 行为数据 (问题/规划/推理/决策动作 4 类) + 函数调用环境扩展数据预训练；第二阶段扩到 128K 引入 64K-128K 长序列 agentic 数据，全程混入少量通用预训练数据保持泛化。(3) Cold-start SFT: 用 ReAct + Context Management (Markovian state reconstruction，仅依赖 q + 演化报告 S_t + 当前 (a_t, o_t)) 双模式数据 SFT，先 40K 后 128K 两阶段。20%+ SFT 样本超过 32K 且涉及 10+ 次工具调用。(4) Agentic RL: 严格 on-policy，定制化 GRPO 目标 J(θ) = E[(1/Σ|H^i|) Σ_i Σ_j min(r_{i,j} Â, clip(r_{i,j}, 1−ε_low, 1+ε_high) Â)]，其中 r_{i,j}=π_θ/π_old 在严格 on-policy 下恒为 1.0；advantage 用 leave-one-out: Â_{i,j} = R_i − mean({R_i}_{i=1}^G) (来自 Chen et al. 2025 RLOO 风格)；reward 为纯 0/1 (无 format reward，因 cold-start 已学会格式)；继承 DAPO 的 token-level policy gradient loss + clip-higher 探索。负样本选择性过滤：未给出最终答案 (超长被截断) 的负 rollout 直接从 loss 排除以防 policy collapse。无 KL 项 (公式 4 显式无 KL penalty)。(5) Automatic Data Curation: 实时根据 rollout 把过易/全错题剔除 D'，后台用 intermediate checkpoint 从 D 重新筛出『中等难度 backup pool』，每达到一定 step 或 reward plateau 替换 D'；filtering 与 RL loop 解耦，永不中断主 RL。(6) Model Merging: 对同 base 派生的多个能力变体 θ^(k) 加权平均合并 θ_merged = Σ α_k θ^(k)。(7) Infra: 基于 rLLM 的 step-level 异步 RL，分离 inference server + tool server + 中央 interaction handler，支持多 agent instance 并行 rollout。Real-world 工具走 5 类 sandbox: Search/Visit/Python/Google Scholar/File Parser；Simulated 环境用 2024 Wiki 离线 RAG 作为 'wind tunnel laboratory'。(8) Heavy Mode (test-time): n 个 parallel agent → synthesis model 整合为最终答案。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_:

> GRPO + RLOO 混合 (Tailored adaptation of GRPO with leave-one-out advantage)。继承 GRPO group-relative + DAPO token-level loss 与 clip-higher，advantage 改为 RLOO 风格 leave-one-out (mean-only baseline，无 std)；强调 'not algorithmic novelty but pragmatic pursuit of stable training paradigm'。

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative + RLOO leave-one-out (mean-only)：Â_{i,j} = R_i − mean({R_i}_{i=1}^G) (公式 5)。每个 token j 共享同一 sequence-level reward 减去 group 均值；无标准差归一化，与 Dr.GRPO/RLOO 思路一致。引用 Chen et al. 2025 'Reinforcement Learning for Long-Horizon Interactive LLM Agents' (arXiv:2502.01600) 作为 leave-one-out 来源。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level，r_{i,j}(θ) = π_θ(H^{i,j}|context) / π_old(H^{i,j}|context) (公式 5)。注意：因严格 on-policy，π_θ ≡ π_old 时 r ≡ 1.0，clipping 实质只在更新过程中对 π_θ 偏移做缓冲。
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_:

> per-token mean (全局 token 平均)：(1 / Σ_{i=1}^G |H^i|) Σ_i Σ_j min(...)，与 DAPO 的 token-level loss 一致 (公式 4)，把所有 rollout 的 token loss 拉到同一分母下平均，避免按 sequence 平均时长样本贡献被稀释。
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: no KL — 公式 4 的 GRPO 目标显式没有 −β D_KL(π_θ‖π_ref) 项，也没有 reward 内 KL 惩罚。论文不依赖 KL 约束，stability 完全靠『严格 on-policy + 负样本过滤 + 数据 curation』维持。
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no — 继承 GRPO critic-free 设计，无 value network 或 critic head。
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> rule-based verifiable (RLVR) — 纯 0/1 信号：r=1 当且仅当 final answer 与 ground truth 匹配，否则 r=0。论文明确 rejecting format reward (e.g. 0.1 for format)，因为 cold-start 阶段已让模型熟悉输出格式 (§3.4.3 RL Training Algorithm)。
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_:

> 无显式 entropy term — 论文 §4.4 Figure 8 显示 policy entropy 经短暂初始上升后稳定收敛，未崩溃也未爆炸；作者把 entropy 稳定性归因于 (i) clip-higher 留出探索空间、(ii) 负样本过滤防止训练崩坏、(iii) data curation 持续提供有梯度信号的中等难度题，而非显式 entropy bonus。

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_:

> Qwen3-30B-A3B-Base (MoE，30.5B 总参 / 3.3B 激活 / token，128K 上下文)。链接：https://huggingface.co/Qwen/Qwen3-30B-A3B-Base。来自 Yang et al. 2025 'Qwen3 Technical Report' arXiv:2505.09388。
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- Humanity's Last Exam (HLE，2154 道 text-only 子集)
- BrowseComp
- BrowseComp-ZH
- GAIA
- xbench-DeepSearch
- WebWalkerQA
- FRAMES
- xbench-DeepSearch-2510 (新发布)
- AIME25 (general)
- HMMT25 (general)
- SimpleQA (general)
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 本论文不是相对 naive GRPO 的 ablation。相对其他系统的增益 (Table 1 Avg@3)：(1) vs DeepSeek-V3.1 (ReAct agent, 671B): HLE +3.1 (29.8→32.9), BrowseComp +13.4 (30.0→43.4), GAIA +7.8 (63.1→70.9), FRAMES +6.9 (83.7→90.6) — 用 3.3B 激活参数全面超越 671B 模型；(2) vs OpenAI o3: HLE +8.0 (24.9→32.9), GAIA +3.9 (67.0→70.9), WebWalkerQA +0.5 (71.7→72.2)；(3) vs OpenAI DeepResearch: HLE +6.3 (26.6→32.9), BrowseComp -8.1 (51.5→43.4), BrowseComp-ZH +3.8 (42.9→46.7), GAIA +3.5 (67.4→70.9)；(4) vs Gemini DeepResearch: HLE +6.0 (26.9→32.9)；(5) vs Kimi Researcher: HLE +6.0 (26.9→32.9), xbench-DeepSearch +6.0 (69.0→75.0), FRAMES +11.8 (78.8→90.6)；(6) xbench-DeepSearch-2510 上 Tongyi DeepResearch 仅次于 ChatGPT-5-Pro。论文核心 message：3.3B 激活参数能与/超过 671B 与闭源 frontier，靠的是 mid-training + 自动数据合成 + on-policy 稳定 RL，而不是更大模型或更复杂算法。
- **baselines** _对比的 baseline 方法_:
- GLM-4.5
- Kimi-K2
- DeepSeek-V3.1 (ReAct mode)
- Claude-4-Sonnet
- OpenAI o3
- OpenAI o4-mini
- OpenAI DeepResearch
- Gemini DeepResearch
- Kimi Researcher
- ChatGPT-5-Pro (xbench-DeepSearch-2510 上)

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> (1) 多轮长时域 agent rollout 的非平稳环境引起 RL 训练不稳 → 严格 on-policy + simulated wind-tunnel + sandbox 稳定 tool API；(2) 负样本中『超长被截断、未给出 final answer』的 rollout 导致 policy collapse → 选择性过滤这类负样本；(3) all-correct / all-fail 题目导致梯度消失 → Automatic Data Curation 在线替换；(4) 长 context 训练效率瓶颈 → step-level 异步 inference + tool server 解耦；(5) 长 trajectory 的 context 溢出 → Markovian Context Management (S_t 作为压缩 memory)；(6) 实环境 API 不稳定污染训练数据 → 统一 sandbox + QPS rate / 缓存 / 重试 / 备份 search API；(7) 算法漂移与 entropy collapse → clip-higher + 严格 on-policy；论文核心断言：『agentic RL 的成功更多依赖数据质量与训练环境稳定性而非具体算法』。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Strict on-policy regimen (零 off-policy 经验回放) — RL 训练曲线 Figure 8 收敛稳定的关键 (§3.4.3)
- Leave-one-out advantage (Â_{i,j}=R_i−mean({R_i})) 引自 Chen et al. 2025 RLOO 风格 — 减少 advantage 估计方差 (§3.4.3 公式 5)
- Token-level policy gradient loss + clip-higher (来自 DAPO) — 鼓励探索并防止长样本梯度被稀释 (§3.4.3)
- Selective negative sample filtering (剔除超长截断未答完的负 rollout) — 防止 policy collapse，论文明确『未过滤会显著降低训练稳定性』(§3.4.3)
- Automatic Data Curation (在线剔除 always-pass/always-fail 题，后台 backup pool 替换) — 防止 reward plateau (§3.4.3)
- Pure 0/1 RLVR reward，无 format reward — cold-start 已学会格式，不需要 0.1 format bonus (§3.4.3)
- Markovian Context Management (S_t 作压缩 memory) — 长时域不溢出且强制结构化推理 (§3.1 公式 3)
- Two-stage Agentic CPT (32K→128K) + 长序列 64-128K agentic 数据 — 提供 agentic inductive bias (§3.3.1)
- Two-stage cold-start SFT (40K→128K，混 ReAct + Context Management 双模式) — 稳定 cold-start (§3.4.2)
- rLLM step-level async RL，分离 inference / tool / interaction handler — 解决 agent rollout 瓶颈 (§3.4.3 On-Policy Asynchronous Rollout Framework)
- Real-world tool sandbox (QPS 限流 + 缓存 + 重试 + 备份 API) — 防止环境噪声污染训练 (§3.4.3)
- Wikipedia 2024 simulated environment 作为 'wind tunnel laboratory' — 算法快速验证 (§3.4.3)
- Model Merging (θ_merged = Σ α_k θ^(k)) — 多变体合成最终模型 (§3.4.4)
- Heavy Mode test-time scaling (n parallel agents → synthesis model) — 利用 context management 报告的 compactness 实现 test-time 扩展 (§4.3)
- Synthetic super-human data: entity-anchored open-world memory + set-theoretic 难度递增 + PhD-level KG random walk (§3.4.1)
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 未过滤的负样本 RL 训练 — 显著降低稳定性、长时间训练后 policy collapse，被 selective filtering 解决 (§3.4.3)
- Format reward (e.g. 0.1 for 格式正确) — 在已经 cold-start 后多余，论文显式拒绝 (§3.4.3)
- 纯 real-world API 训练 — 高延迟、高失败率、ground-truth 不一致污染 trajectory (§3.4.3 Real-world Environment)
- 复杂的 single/multi-agent 框架 — 论文引 Bitter Lesson 选择 vanilla ReAct 而非复杂 prompt engineering (§3.1 ReAct)
- 依赖人工标注 agent trajectory — 成本极高且不可扩展，被全自动合成数据替代 (§2 Synthetic Data Centric Scaling)
- 32K context 在 64K-curated 课程下训练 — 性能上限更低 (Figure 9)，但 32K 模型会反向被推动学到更高效解 (response length 反降，§4.4)
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- Context length 32K vs 48K vs 64K 在 RL 训练中的影响 (Figure 9: 64K 最高 reward；32K 反向学到更短解)
- Interaction turns scaling 在 BrowseComp 上 (Figure 10a: 交互轮数越多越涨)
- Sim-to-real validation: Wiki simulated 环境 reward 曲线与真实环境 (Figure 10b) 高度匹配
- Pass@1 vs Pass@3 vs Avg@3 一致性 (Figure 7)
- Heavy Mode parallel agent 数量与最终性能 (Figure 6)
- General benchmark (AIME25/HMMT25/SimpleQA) 相对 base model 提升 (Figure 11)
- 训练 reward 与 entropy 曲线稳定性 (Figure 8)

### 📌 关键字段证据
- **key_contribution**: arXiv 2510.24701 Abstract + §1 Introduction + Table 1 (Avg@3 主表) + §3 Tongyi DeepResearch + §4.3 Heavy Mode
- **advantage_computation**: arXiv 2510.24701 §3.4.3 公式 5：Â_{i,j} = R_i − mean({R_i}_{i=1}^G)；明确 'leave-one-out strategy (Chen et al. 2025)'
- **kl_handling**: arXiv 2510.24701 §3.4.3 公式 4：GRPO 目标无 −β D_KL 项；论文段落显式不引入 KL
- **sampling_strategy**: arXiv 2510.24701 §3.4.3 'We employ a strict on-policy regimen' + 'Selective filtering of negative samples for instance those that do not yield a final answer because they exceed a length limit'
- **headline_metric**: arXiv 2510.24701 Table 1 (Tongyi DeepResearch 30B-A3B): HLE 32.9, BrowseComp 43.4, BrowseComp-ZH 46.7, GAIA 70.9, xbench-DS 75.0, WebWalkerQA 72.2, FRAMES 90.6；Figure 6 Heavy Mode (HLE 38.3, BrowseComp 58.3, BrowseComp-ZH 58.1)；§4.4 Pass@3 (BrowseComp 59.64, BrowseComp-ZH 63.67, HLE 45.9)
- **vs_grpo_delta**: arXiv 2510.24701 Table 1 主表：所有竞品对比；§4.2 文字描述 'narrowing and in some cases even surpassing frontier proprietary systems'
- **method_summary**: arXiv 2510.24701 §3.1 (ReAct + Context Management 公式 1-3) + §3.3 (Agentic Mid-training 两阶段 32K/128K) + §3.4.2 (Cold Start SFT 双模式) + §3.4.3 (Agentic RL 公式 4-5) + §3.4.4 (Model Merging 公式 6)
- **base_model**: arXiv 2510.24701 §3.2 'initialized from the pretrained base model Qwen3-30B-A3B-Base' + 30.5B 总参 / 3.3B 激活
- **stability_issue_addressed**: arXiv 2510.24701 §3.4.3 完整描述 + §4.4 Figure 8 (reward + entropy 稳定曲线)
- **effective_tricks**: arXiv 2510.24701 §3.4.3 RL Training Algorithm + Automatic Data Curation + Asynchronous Rollout Framework；§3.4.1 Data Synthesis；§3.4.2 SFT；§4.3 Heavy Mode；§3.1 Context Management
- **ineffective_tricks**: arXiv 2510.24701 §3.4.3 (negative sample 不过滤会 collapse；format reward 多余)；§3.1 (复杂 single/multi-agent 框架引 Bitter Lesson)；§4.4 (32K context 受限的反向激励)
- **reward_source**: arXiv 2510.24701 §3.4.3 'The reward is a pure 0 or 1 signal of answer correctness. We do not include a format reward'

### 🔗 参考来源
- <https://arxiv.org/abs/2510.24701>
- <https://arxiv.org/html/2510.24701v1>
- <https://arxiv.org/html/2510.24701v2>
- <https://arxiv.org/pdf/2510.24701>
- <https://huggingface.co/papers/2510.24701>
- <https://github.com/Alibaba-NLP/DeepResearch>
- <https://www.alphaxiv.org/overview/2510.24701v1>
- <https://huggingface.co/Qwen/Qwen3-30B-A3B-Base>

---

<a id="sspo-sspo-subsentence-level-policy-optimizat"></a>
## SSPO: Subsentence-level Policy Optimization
**2025** · arXiv preprint (2511.04256) · [uncertain: 机构归属未在 abstract 披露]

> 填补 GRPO (token-level) 与 GSPO (sequence-level) 之间的空缺粒度：提出 **subsentence-level importance ratio**，每个子句内的 token 共享一个 IS weight。论点：(1) GRPO 的 token-level ratio 存在 instability — 单 token ratio 可能极端；(2) GSPO 的 sequence-level ratio 会把极端 token ratio 稀释到整条序列；(3) subsentence 级别是二者之间的折中，既保留部分 token 粒度差异，又避免单 token 极端值。在 Qwen2.5-1.5B/7B-Math 上超过 GRPO (43.01) / GSPO (44.42)，SSPO 达 46.72（5 数据集平均）。7B-Math 在 5 个 baseline 上获最高平均分。

### 📄 论文基本信息
- **title** _论文完整标题_: SSPO: Subsentence-level Policy Optimization
- **authors** _作者列表_: Kun Yang、Zikang Chen、[其余作者 uncertain]
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2511.04256)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2511.04256
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2511.04256

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / importance ratio 粒度
- **key_contribution** _核心贡献（1-3 句话）_:

> 填补 GRPO (token-level) 与 GSPO (sequence-level) 之间的空缺粒度：提出 **subsentence-level importance ratio**，每个子句内的 token 共享一个 IS weight。论点：(1) GRPO 的 token-level ratio 存在 instability — 单 token ratio 可能极端；(2) GSPO 的 sequence-level ratio 会把极端 token ratio 稀释到整条序列；(3) subsentence 级别是二者之间的折中，既保留部分 token 粒度差异，又避免单 token 极端值。在 Qwen2.5-1.5B/7B-Math 上超过 GRPO (43.01) / GSPO (44.42)，SSPO 达 46.72（5 数据集平均）。7B-Math 在 5 个 baseline 上获最高平均分。
- **research_question** _论文试图回答的核心问题_: GRPO (token-level) 和 GSPO (sequence-level) 之间的 importance ratio 粒度是否存在最优中间点？subsentence 级别能否兼得二者优点？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: importance_ratio、loss_aggregation

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR (rule-based verifiable reward, critic-free)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> SSPO 核心结构：(1) **Subsentence 划分** — 将 response 切为若干子句（具体划分标准 [uncertain: 可能基于标点或语法]）；(2) **Subsentence-level IS weight** — 每个子句内的 token 共享单一 IS ratio，相当于 per-clause 几何平均或其他聚合；(3) **Subsentence-level clipping** — clipping 发生在子句级别而非 token 级别；(4) 保留 GRPO 的 group-relative baseline 与 rule-based reward 框架；(5) 效果上：兼具 GRPO 的 token 级精细度 (single token ratio 不被稀释到整句) 与 GSPO 的稳定性 (极端单 token ratio 被子句内其他 token 稀释，但不被整句稀释)。直接填补 token/sequence 粒度光谱。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO 家族 (subsentence-level importance ratio)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: group-relative (mean-std) on outcome reward
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: subsentence-level (per-clause) — 每个子句内的 token 共享一个 IS ratio
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: subsentence-level (每个子句按子句内 token 数聚合)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (critic-free)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable (RLVR)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen2.5-Math-1.5B, Qwen2.5-Math-7B
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- 5 个数学 benchmark 平均分 (具体包含哪 5 个未在 abstract 披露，推测含 AIME / MATH / AMC / OlympiadBench / Minerva)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Qwen2.5-Math-1.5B 上 5-dataset 平均：SSPO **46.72** vs GSPO 44.42 vs GRPO 43.01 (+3.71 over GRPO, +2.30 over GSPO)；Qwen2.5-Math-7B 上在 5 个 baseline 方法中获最高平均分
- **baselines** _对比的 baseline 方法_:
- vanilla GRPO (1.5B-Math: 43.01)
- GSPO (1.5B-Math: 44.42)
- Dr. GRPO
- GRPO + clip-high (Clip-Higher)
- GRPO + CLIP-Cov

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_: token-level ratio 的单 token 极端值不稳定 (GRPO 问题) 与 sequence-level ratio 的极端稀释 (GSPO 问题) 之间的权衡。subsentence 级别提供中间点。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Subsentence-level importance ratio (兼顾 token 粒度与 sequence 稳定性)
- Subsentence-level clipping
- 在 Qwen2.5-Math 两个 scale (1.5B / 7B) 跨 5 baseline 稳健超越
- 填补 token ↔ sequence 粒度光谱空缺
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 纯 token-level ratio (GRPO) 在 1.5B-Math 上只达 43.01，低于 SSPO 46.72
- 纯 sequence-level ratio (GSPO) 44.42，也低于 SSPO 46.72
- Clip-higher (DAPO trick) + GRPO 在 1.5B-Math 上被 SSPO 超越
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_: 粒度：token vs subsentence vs sequence、subsentence 划分方法、clip 阈值、[uncertain: 完整 ablation 需查 PDF]

### 📌 关键字段证据
- **key_contribution**: arXiv 2511.04256 Abstract：'computes importance ratios at the subsentence level'
- **headline_metric**: arXiv 2511.04256 Abstract：'SSPO achieved 46.72 across five datasets, compared to GRPO (43.01) and GSPO (44.42)'
- **base_model**: arXiv 2511.04256 Abstract：'Qwen2.5-1.5B-Math and Qwen2.5-7B-Math'
- **importance_ratio_level**: arXiv 2511.04256 Abstract：'strikes a balance' between token-level (GRPO) and sequence-level (GSPO)

### 🔗 参考来源
- <https://arxiv.org/abs/2511.04256>
- <https://arxiv.org/pdf/2511.04256>
- <https://huggingface.co/papers/2511.04256>

---

<a id="revisiting-entropy-revisiting-entropy-in-reinforcement-lear"></a>
## Revisiting Entropy in Reinforcement Learning for Large Reasoning Models
**2025** · arXiv preprint (2511.05993) · Xiaomi AI / TJU [uncertain: 候选搜索中提及的机构，具体完整列表需查 PDF]

> 系统分析 RLVR 训练中的 entropy collapse 现象，识别三大影响因素：(1) **Clipping thresholds** — clipping 上下限如何影响 entropy 动态；(2) **Off-policy update 数量** — 每个 rollout 被重复使用的次数；(3) **Data diversity** — 训练 prompt 的多样性。论文提出 **Positive-Advantage Reweighting** 作为新的 entropy 正则方法。同时揭示 entropy collapse 与 calibration miscalibration 的强相关（不是正则化太强，而是策略过度自信）。是 DAPO Clip-Higher 之后 entropy 机制最系统的实证研究。

### 📄 论文基本信息
- **title** _论文完整标题_: Revisiting Entropy in Reinforcement Learning for Large Reasoning Models
- **authors** _作者列表_: Renren Jin、[其余 8 位作者 uncertain]
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2511.05993)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2511.05993
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2511.05993

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: 系统 ablation / entropy 收敛动力学研究
- **key_contribution** _核心贡献（1-3 句话）_:

> 系统分析 RLVR 训练中的 entropy collapse 现象，识别三大影响因素：(1) **Clipping thresholds** — clipping 上下限如何影响 entropy 动态；(2) **Off-policy update 数量** — 每个 rollout 被重复使用的次数；(3) **Data diversity** — 训练 prompt 的多样性。论文提出 **Positive-Advantage Reweighting** 作为新的 entropy 正则方法。同时揭示 entropy collapse 与 calibration miscalibration 的强相关（不是正则化太强，而是策略过度自信）。是 DAPO Clip-Higher 之后 entropy 机制最系统的实证研究。
- **research_question** _论文试图回答的核心问题_: RLVR 训练中为什么 entropy 会崩溃？影响 entropy 动态的主要因素是什么？如何区分 'exploration collapse' 与 'miscalibration' 两种问题？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: advantage_normalization、clipping、sampling

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR (rule-based verifiable reward)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 本文不是新算法，而是系统 ablation 研究。方法学上：(1) 在固定 base model / 固定 reward 框架下，系统扫描 **clipping thresholds** (上下限)、**off-policy update 次数 per rollout**、**data diversity level** 三大维度；(2) 跟踪 entropy 动态曲线、benchmark 性能、calibration 指标；(3) 分析 entropy collapse 与 miscalibration 的相关性；(4) 提出 **Positive-Advantage Reweighting** — 一种对正 advantage token 按其概率 reweight 的方法，作为 entropy 正则替代。发现：用精心选择的 600 问题训练可与 17000 问题效果相当（数据多样性比数据量更重要）。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GRPO 家族 (作为 ablation 底座)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: group-relative (mean-std)，外加 Positive-Advantage Reweighting
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: 对 clipping thresholds 的上下限做系统 ablation，研究对 entropy 动态的影响
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: ablate off-policy update 次数 per rollout
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (critic-free RLVR 框架)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: **Positive-Advantage Reweighting** — 核心提案，对正 advantage token 按概率重加权以控制 entropy

### 📊 评估与结果
- **baselines** _对比的 baseline 方法_: vanilla GRPO / DAPO、[uncertain]
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 600 问题 vs 17000 问题的对比是本文核心效率 claim

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> **Entropy collapse** 在 RLVR 训练中的根源诊断：不是正则太强，而是 clipping / off-policy / data diversity 三因素的组合效应；同时 miscalibration (策略过度自信) 与 entropy collapse 是同一现象的两个侧面。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_: Clipping thresholds 精细调节 (上下限非对称)、限制 off-policy update 次数 per rollout、数据多样性 > 数据量 (600 > 17000 的说法)、Positive-Advantage Reweighting 作为新 entropy 正则
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- clipping thresholds (上下限独立扫描)
- off-policy update count per rollout
- data diversity (600 vs 17000 prompts)
- entropy regularization 方法
- calibration metrics (ECE) 与 entropy 相关性

### 📌 关键字段证据
- **key_contribution**: arXiv 2511.05993 Abstract：三大因素 'clipping thresholds / number of off-policy updates / diversity of training data'
- **entropy_regularization**: arXiv 2511.05993 Abstract：提出 Positive-Advantage Reweighting 方法
- **stability_issue_addressed**: arXiv 2511.05993 Abstract：分析 entropy 与 response diversity / calibration / performance 的相关性

### 🔗 参考来源
- <https://arxiv.org/abs/2511.05993>
- <https://arxiv.org/pdf/2511.05993>
- <https://huggingface.co/papers/2511.05993>

---

<a id="sapo-soft-adaptive-policy-optimization"></a>
## Soft Adaptive Policy Optimization
**2025** · arXiv 2025 · Qwen Team, Alibaba Inc.

> 提出 Soft Adaptive Policy Optimization (SAPO)：用温度控制的平滑 sigmoid 门控 f_{i,t}(x) = (4/τ) · σ(τ(x-1)) 替代 GRPO 的 token-level hard clip 和 GSPO 的 sequence-level hard clip，形成连续 trust region；并采用不对称温度 (τ_pos=1.0 / τ_neg=1.05) 让负 advantage token 的梯度衰减更快以抑制负梯度扩散到大词表引起的不稳定。SAPO 在 Qwen3-30B-A3B MoE 与 Qwen3-4B Dense 上均比 GSPO / GRPO-R2 训练更稳、Pass@1 更高，且已实际用于训练 Qwen3-VL 系列。

### 📄 论文基本信息
- **title** _论文完整标题_: Soft Adaptive Policy Optimization
- **authors** _作者列表_:
- Chang Gao
- Chujie Zheng
- Xiong-Hui Chen
- Kai Dang
- Shixuan Liu
- Bowen Yu
- An Yang
- Shuai Bai
- Jingren Zhou
- Junyang Lin
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2025
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2511.20347
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2511.20347
- **code_repo** _官方代码仓库链接_: 暂未公开代码仓库；SAPO 已集成到 Qwen3-VL 训练 pipeline，模型权重通过 Qwen3-VL 系列发布
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Qwen Team, Alibaba Inc.

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO/GSPO 变体 (hard clipping 的 soft 升级)
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 Soft Adaptive Policy Optimization (SAPO)：用温度控制的平滑 sigmoid 门控 f_{i,t}(x) = (4/τ) · σ(τ(x-1)) 替代 GRPO 的 token-level hard clip 和 GSPO 的 sequence-level hard clip，形成连续 trust region；并采用不对称温度 (τ_pos=1.0 / τ_neg=1.05) 让负 advantage token 的梯度衰减更快以抑制负梯度扩散到大词表引起的不稳定。SAPO 在 Qwen3-30B-A3B MoE 与 Qwen3-4B Dense 上均比 GSPO / GRPO-R2 训练更稳、Pass@1 更高，且已实际用于训练 Qwen3-VL 系列。
- **research_question** _论文试图回答的核心问题_:

> 当少数 off-policy token 把整个 sequence 推出 GSPO 的 hard clip band 时，GSPO 会抹掉该 sequence 全部 (包含大量 near-on-policy token 的) 梯度，伤害样本效率。能否设计一个既保持 sequence 层级连贯 (sequence-coherent)、又能对单 token 精细降权 (token-adaptive) 的连续 trust region，取代 hard clipping 的脆弱性？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: clipping、loss_aggregation、sampling

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: pure RL / RLVR (cold-start 后直接上 RL，数学与多模态推理)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> SAPO 的核心是把 PPO/GRPO/GSPO 里的 min(r·A, clip(r,1-ε,1+ε)·A) 硬剪裁替换为一个 sigmoid 平滑门：f_{i,t}(x) = σ(τ_{i,t}(x-1)) · (4/τ_{i,t})，其中 x = r_{i,t}(θ) 是 token 级重要性比，τ_{i,t} 按 advantage 正负分成 τ_pos 与 τ_neg (不对称设计)。其梯度权重 w_{i,t} = 4p(1-p) = sech²(τ/2 · (r-1))，在 r=1 处峰值为 1 (等价 unclipped)，偏离 1 时指数式平滑衰减，既防梯度消失也防大步更新。论文证明在小步 on-policy (A1) + 低序列内 log-ratio 方差 (A2) 假设下，SAPO 的 token 门会近似聚合为 sequence 门 sech²(τ/2 · log s_i(θ))，从而退化为一个带连续 trust region 的 GSPO-like 目标；当 A1/A2 被极端 token 破坏时，SAPO 退回 token 层面选择性降权，保留 near-on-policy token 的学习信号。不对称温度 τ_neg>τ_pos 的动机：正优势 token 梯度抬高自身 logit 而压低其他 token、局部化；负优势 token 则会扩散到整个大词表 (数十万 token)，大量无关 token logit 被抬高，在 off-policy 场景下极不稳定，故需更大 τ 让负梯度衰减更快。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: GSPO + soft adaptive gate (同时包含对 GRPO token-level hard clip 的软化)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: group-relative (mean-std)：A_i = (R_i - mean({R_j})) / std({R_j})，token 级优势 A_{i,t} = A_i 在序列内共享 (与 GRPO 一致)
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (但通过解析证明 SAPO 在 A1/A2 假设下会收敛到 GSPO-like 的 sequence-level 行为)；GSPO 用 s_i(θ) = (π_θ/π_old)^(1/|y_i|) 作为 sequence ratio，SAPO 在退化条件下与之对齐
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_:

> soft adaptive (temperature-controlled smooth gate)：f_{i,t}(x) = σ(τ_{i,t}(x-1)) · 4/τ_{i,t}，τ_pos=1.0、τ_neg=1.05；形成连续 trust region 替代 GRPO 的 hard band [1-ε, 1+ε] 与 GSPO 的 sequence-level hard band
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean (与 GRPO 同 1/|y_i| · Σ_t 形式，但 token 权重由 soft gate 平滑决定)；公式 J(θ) = E[1/G · Σ_i 1/|y_i| · Σ_t f_{i,t}(r_{i,t})·A_{i,t}]
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: 论文公式中未出现 KL penalty 项 (与 DAPO / GSPO 趋势一致，KL 通过软门控自然限制)
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> vanilla group RL (G 条 rollout per query)，每 batch 在 controlled 实验中被切分为 4 个 mini-batch 做梯度更新，Qwen3-VL 训练中采用更大 batch 并切成 2 个 mini-batch；多任务训练保持固定 sampling ratio 确保每 mini-batch 所有任务都有充足信号
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (critic-free，继承 GRPO/GSPO 设置)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable (数学 reasoning 可验证答案、代码通过测试用例)；Qwen3-VL 阶段混合文本与多模态 reasoning 任务 (数学/代码/逻辑推理)
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (论文公式无显式 entropy term；soft gate 本身的非零衰减提供隐式探索保持)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_:

> 控制实验: Qwen3-30B-A3B-Base (MoE，cold-start 后) 与 Qwen3-4B (dense，cold-start 后)；大规模应用: Qwen3-VL-30B-A3B (多模态 MoE，preliminary cold-start checkpoint) 以及 Qwen3-VL 系列多个 size / MoE+dense 架构
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:

> 控制实验: AIME25 (Pass@1, 16 样本) / HMMT25 / BeyondAIME；Qwen3-VL 实验: AIME25 (Pass@1, 32 样本) / LiveCodeBench v6 (Pass@1, 8 样本) / ZebraLogic (逻辑推理) / MathVision (多模态数学)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> 论文以训练曲线 (Figure 4/6) 展示结果而非最终 table 数字：(1) Qwen3-30B-A3B-Base cold-start 上 SAPO 在 AIME25/HMMT25/BeyondAIME 全程比 GSPO 和 GRPO-R2 更高且更稳，后两者出现 early-stage training collapse 而 SAPO 未崩溃；(2) Qwen3-VL-30B-A3B 上 SAPO 在 AIME25/LiveCodeBench v6/ZebraLogic/MathVision 四项平均 validation 曲线持续高于 GSPO 与 GRPO-R2 且同算力下更稳定；(3) 温度消融 Figure 5 显示 τ_neg=1.05 > τ_pos=1.0 最稳、τ_neg=τ_pos=1.0 中等、τ_neg=0.95 < τ_pos=1.0 显著不稳。论文未给出精确的 table 数字，仅有曲线。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 相对 GRPO-R2 (GRPO + routing replay 的强 baseline)：SAPO 延长稳定训练时长且达到更高 Pass@1；GRPO-R2 在 Qwen3-30B-A3B 上出现 early training collapse。相对 GSPO：SAPO 同样更稳、最终 Pass@1 更高，且 SAPO 不依赖 routing replay 就能稳定，减少工程复杂度。具体 delta 数字论文未以表格形式给出。
- **baselines** _对比的 baseline 方法_: GSPO (Zheng et al. 2025 arXiv 2507.18071)、GRPO-R2 (GRPO + routing replay，参照 Zheng et al. 同一配置)、GRPO (Shao et al. 2024, DeepSeekMath)
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 未披露具体 step 数；控制实验中每 batch 切 4 个 mini-batch，Qwen3-VL 中切 2 个 mini-batch
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 未披露 GPU 小时；论文强调 'under comparable training budgets' 与 'equal compute budgets' 做对比

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> (1) 硬 clipping 脆弱性：GSPO 一旦 sequence ratio 越过 [1-ε, 1+ε] 就抹掉整个 sequence 所有 token 梯度；SAPO 通过 soft gate 只对越界 token 降权，保留 near-on-policy token 信号；(2) MoE 训练不稳定：Qwen3-30B-A3B 由于 expert routing 异质性导致 token 级 importance ratio 方差更大，GRPO-R2/GSPO 早期 collapse，SAPO 依靠平滑门和不对称温度保持稳定且无需 routing replay；(3) 负梯度扩散：大词表下负 advantage token 的梯度会抬高数十万不相关 token 的 logit 导致不稳定，τ_neg > τ_pos 让负梯度更快衰减缓解此问题
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- sigmoid 平滑门 f_{i,t}(x) = σ(τ(x-1)) · 4/τ 替代 hard clipping，在 r=1 处精确等价无 clip 梯度，偏离时指数衰减——消除 gradient vanishing/explosion 二分法
- 不对称温度 τ_neg=1.05 > τ_pos=1.0：消融实验证实逆序 (τ_neg=0.95<τ_pos=1.0) 会导致显著不稳定
- sequence-level 一致性与 token-level 自适应的统一：在 A1/A2 假设下退化为 sech²(τ/2·log s_i) sequence gate，失效时回退到 token gate 精细降权
- 不依赖 routing replay 即可稳定训练 MoE (Qwen3-30B-A3B)，消除 GSPO/GRPO-R2 所需的 replay 工程开销
- 应用到 Qwen3-VL 训练：在 MoE 与 dense、数学/代码/逻辑/多模态四类任务上均获得一致提升
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- τ_neg < τ_pos (负 token 温度小于正 token)：消融中使训练在早期失稳
- τ_neg = τ_pos (对称温度)：介于中间，稳定性不如 τ_neg > τ_pos
- GRPO/GSPO 的 hard clipping：在 Qwen3-30B-A3B MoE 上直接导致 early training collapse
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- 不对称温度设置 (τ_neg > / = / < τ_pos)
- MoE 架构 (Qwen3-30B-A3B) vs Dense 架构 (Qwen3-4B) 的 soft gate 行为差异
- 与 GSPO / GRPO-R2 的同预算对比 (controlled experiment + Qwen3-VL large-scale)
- A1 (小步) / A2 (低序列内 log-ratio 方差) 假设的经验验证 (Figure 2/3)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> partial (公开论文完整公式与实验设置 (base 模型 Qwen3-30B-A3B-Base / Qwen3-4B、温度 1.0/1.05、benchmark)，但没有独立代码仓库或训练脚本，也没有 SAPO 专属模型 checkpoint；SAPO 已整合到 Qwen3-VL 训练 pipeline，效果通过 Qwen3-VL 发布模型间接可验证)
- **follow_up_citation_count** _被后续 GRPO 变体论文引用的次数（relative impact indicator）_: 2025 年 11 月首发、12 月 v2，发表时间不足 5 个月但作为 Qwen 团队的 GSPO 官方继任者，影响力预期较高；被 Qwen 官方 Twitter (Alibaba_Qwen) 公开推广

### 📌 关键字段证据
- **title**: arXiv abs 2511.20347 标题 'Soft Adaptive Policy Optimization'
- **authors**: arXiv v2 作者列表：Chang Gao, Chujie Zheng, Xiong-Hui Chen, Kai Dang, Shixuan Liu, Bowen Yu, An Yang, Shuai Bai, Jingren Zhou, Junyang Lin (Qwen Team, Alibaba Inc.)
- **key_contribution**: 论文 Abstract + Section 3 完整 SAPO 目标函数 Equation (5)-(8)
- **method_summary**: 论文 Section 3 (核心公式) + Section 4 (与 GRPO/GSPO 的统一视角) + Section 4.1 (SAPO→GSPO 退化证明) + Section 4.2 (SAPO vs GRPO 硬剪裁)
- **clip_strategy**: 论文 Equation (6)：f_{i,t}(x) = σ(τ_{i,t}(x-1)) · 4/τ_{i,t}，τ_{i,t} 按 A_{i,t} 正负取 τ_pos / τ_neg
- **base_model**: 论文 Section 5.1：Qwen3-30B-A3B-Base cold-start 与 Figure 3 dense Qwen3-4B cold-start；Section 5.2：Qwen3-VL-30B-A3B preliminary cold-start
- **benchmark_suite**: 论文 Section 5.1：AIME25/HMMT25/BeyondAIME；Section 5.2：AIME25 (32 samples)、LiveCodeBench v6 (8 samples)、ZebraLogic、MathVision
- **headline_metric**: 论文 Figure 4 (Qwen3-30B-A3B-Base 上 SAPO vs GSPO/GRPO-R2)、Figure 5 (温度消融)、Figure 6 (Qwen3-VL-30B-A3B 四 benchmark 验证曲线)
- **vs_grpo_delta**: 论文 Section 5.1-5.2：'SAPO exhibits consistently stable learning and achieves higher final performance compared with GSPO and GRPO-R2, both of which experience early training collapse'；'SAPO does not rely on routing replay'
- **stability_issue_addressed**: 论文 Section 1-3：高方差 token importance ratio、MoE 路由异质性、硬剪裁脆弱性；Section 3 '负梯度扩散到大词表' 的推导 Equation (9)
- **effective_tricks**: Figure 5 温度消融 + Section 5.2 Qwen3-VL 跨 size/架构收益
- **loss_aggregation**: 论文 Equation (5) 即 1/G · Σ_i 1/|y_i| · Σ_t f_{i,t}·A_{i,t}
- **advantage_computation**: 论文 Equation (2) 与 GRPO 一致：A_i = (R_i - mean)/std

### 🔗 参考来源
- <https://arxiv.org/abs/2511.20347>
- <https://arxiv.org/html/2511.20347v2>
- <https://huggingface.co/papers/2511.20347>
- <https://www.alphaxiv.org/overview/2511.20347>
- <https://x.com/Alibaba_Qwen/status/1998300361514500554>
- <https://qwen.ai/blog?id=sapo>

---

<a id="deepseekmath-v2-deepseekmath-v2-towards-self-verifiable"></a>
## DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning
**2025** · arXiv preprint (2025-11) · DeepSeek-AI

> DeepSeekMath 原团队（GRPO 起源团队）对自己 GRPO 路线的 v2 答卷。核心创新：将“静态规则奖励（final answer rule-based）”升级为“动态可验证奖励（LLM verifier + meta-verifier 联合打分）”，用 generator ↔ verifier 双模型迭代 GRPO 训练。首次在 685B MoE 规模实现开源权重的金牌级自然语言定理证明：Putnam 2024 118/120（超过人类最高 90 分）、IMO 2025 gold（6 题中做对 5 题）、CMO 2024 gold；并把 IMO-ProofBench 等 proof-based benchmark 作为核心评测。

### 📄 论文基本信息
- **title** _论文完整标题_: DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning
- **authors** _作者列表_:

> Zhihong Shao, Yuxiang Luo, Chengda Lu, Z.Z. Ren, Jiewen Hu, Tian Ye, Zhibin Gou, Shirong Ma, Xiaokang Zhang 等（DeepSeek-AI 团队；Zhihong Shao 与 Zhibin Gou 为原始 DeepSeekMath / GRPO 论文 arXiv:2402.03300 的核心作者）
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2025-11)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2511.22570
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2511.22570
- **code_repo** _官方代码仓库链接_: https://github.com/deepseek-ai/DeepSeek-Math-V2 ; 模型权重 https://huggingface.co/deepseek-ai/DeepSeek-Math-V2 （Apache 2.0，开源权重）
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: DeepSeek-AI

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / learned verifier-based reward / 自验证推理
- **key_contribution** _核心贡献（1-3 句话）_:

> DeepSeekMath 原团队（GRPO 起源团队）对自己 GRPO 路线的 v2 答卷。核心创新：将“静态规则奖励（final answer rule-based）”升级为“动态可验证奖励（LLM verifier + meta-verifier 联合打分）”，用 generator ↔ verifier 双模型迭代 GRPO 训练。首次在 685B MoE 规模实现开源权重的金牌级自然语言定理证明：Putnam 2024 118/120（超过人类最高 90 分）、IMO 2025 gold（6 题中做对 5 题）、CMO 2024 gold；并把 IMO-ProofBench 等 proof-based benchmark 作为核心评测。
- **research_question** _论文试图回答的核心问题_:

> 当最终答案奖励（rule-based final-answer reward）饱和后，如何继续提升模型的严格推理 / 证明能力？是否可以用 LLM 本身充当 reward model，用可扩展的 verifier + meta-verifier 联合为 proof-based 问题提供可靠奖励，并通过 generator ↔ verifier 的迭代优化实现“自可验证”的数学推理？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_:
- reward_design
- sampling
- advantage_normalization
- loss_aggregation
- infra

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR（verifiable reward）+ RL with learned LLM verifier（非静态 rule）+ 迭代自训练（generator/verifier 轮换）
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 基于 DeepSeek-V3.2-Exp-Base（685B 总参 MoE）。训练分为：(1) 用人类专家标注的 17,503 道 Art of Problem Solving + 奥数题（带 0/0.5/1 质量分）训练 LLM-based verifier（读题 + 候选证明 → 自然语言分析 + 离散分数）；(2) 训练 meta-verifier，读题 + 证明 + verifier 分析，评估 verifier 的分析是否忠实、是否真正指出了缺陷，使 meta-evaluated 平均分从 ≈0.85 提升到 ≈0.96；(3) 用 verifier + meta-verifier 的联合信号作为 reward，对 generator 做 GRPO 训练，奖励 = α·verifier_score + (1−α)·自评/meta 一致性，报告中 α=0.76 / β=0.24；(4) 用新 generator 产出的证明 + 自动化 meta 验证生成新的训练数据，进入下一轮 GRPO 迭代——“verifier 先行 → generator 跟进 → 数据自洽 → rejection fine-tune → 下一轮”；(5) 测试时对每题采 64 条候选证明 + 每条 64 份验证分析，保留 top-64 候选并进行 16 轮 refine 或直至通过全部 64 份验证。verifier 与 generator 共享同一 685B 基座权重，交替训练。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: iterative GRPO with learned verifier loop（vanilla GRPO + 动态 learned reward + curriculum self-training；verifier 与 meta-verifier 也用 GRPO 训练）

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: group-relative（标准 GRPO：组内归一化，无 value 网络）
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level（沿用 GRPO 标准 token-level importance ratio）[uncertain：论文未明确强调是否做改造]
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean（GRPO 默认）
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: per-token KL penalty（GRPO 默认，相对 reference policy）[uncertain：是否被 reward 内化]
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> 两段：(a) 训练期 group sampling；(b) 测试期显式做 test-time scaling——每题 64 条初始证明候选 + 每条 64 份独立验证分析，保留 top-64，随后每条 top proof 采 8 份随机分析进行 16 轮迭代 refine 或直至通过全部 64 份验证（该“pool-of-proofs + iterative refinement”是其 Putnam 118/120 的关键）
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no（沿用 GRPO 的无 critic 路线；但存在一个 LLM-based verifier 作为外部 reward model，二者是不同概念——verifier 不参与 policy 梯度，仅产生 reward）
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> learned verifier（iterative, self-generated）。具体是 ORM/OV-PRM 混合——verifier 对 **整篇证明** 输出 3 档离散分数（1 完整严谨 / 0.5 主线正确但局部有误 / 0 根本性错误），更接近 outcome-level 但通过自然语言分析实现了 step-level 诊断。Meta-verifier 再对 verifier 的分析本身打分，抑制幻觉式批判。reward = α · verifier_score + (1−α) · meta / self-agreement（α≈0.76, β≈0.24）。训练数据早期来自人类专家打分，后期通过自动化 meta 共识自举扩充。

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: DeepSeek-V3.2-Exp-Base（685B 总参数 MoE；官方 Hugging Face page 列出 Apache 2.0）
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- Putnam 2024 (120 分满分，undergraduate)
- IMO 2025 (国际数学奥林匹克，6 题 42 分满分)
- CMO 2024 (中国数学奥林匹克)
- IMO-ProofBench (proof-based evaluation)
- IMO 2024 [uncertain]
- HMMT / AIME [uncertain—论文重点不在 final-answer benchmark]
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Putnam 2024: 118/120（scaled test-time compute；人类最高为 90 分）；IMO 2025: 解出 6 题中的 5 题，gold medal 水平；CMO 2024: gold medal 水平（含部分得分）；IMO-ProofBench 上取得 SOTA [uncertain: 具体数值]；meta-verified 平均质量从 ≈0.85 提升到 ≈0.96。
- **baselines** _对比的 baseline 方法_:
- DeepSeek-R1 (原 final-answer GRPO reasoning 模型)
- DeepSeek-V3 base
- DeepSeekMath v1 (arXiv 2402.03300)
- Gemini 2.5 Pro (IMO 2025 对照) [uncertain]
- OpenAI o1 / o3 系列 (proof benchmark 对照) [uncertain]
- 人类 IMO / Putnam / CMO 选手得分
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 未披露 GPU 小时；测试时显式消耗大量算力（每题 64 条 proof × 64 份分析 × 16 轮 refine），“scaled test-time compute”是 Putnam 118/120 的前提 [uncertain: 具体 FLOPs]

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:
- final-answer RL 饱和后无法继续提升严格推理（reward saturation）
- rule-based reward 对 proof 无法评分（reward 可扩展性）
- verifier 幻觉 / 假批判（由 meta-verifier 的二级评估抑制，质量从 0.85 升到 0.96）
- reward hacking（verifier + meta 联合一致性约束）
- hard-to-verify proof 的自动化标注（自动化 meta 共识代替人工）
- 长证明的 context 限制（通过把前一轮 proof + analysis 作为上下文做 sequential refinement）
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- LLM-based verifier with 3-level discrete score (0/0.5/1)：将自然语言分析与离散 reward 解耦
- Meta-verifier 做 verifier 的二级一致性检查，压制幻觉式差评
- Verifier 与 generator 共享基座、交替 GRPO 训练（迭代 self-improvement）
- 奖励加权 α=0.76 给 verifier score, β=0.24 给自评一致性
- 17,503 道 AoPS 与 post-2010 奥数题 + 人类专家打分作为 verifier 冷启数据
- 自动化 meta 共识：n 次独立验证 + 每份分析 m 次 meta 验证 + 多数共识 → 为 hard-to-verify proof 自动打标
- Test-time scaling：pool of 64 proofs × 64 verifications × 16 轮 refinement（Putnam 118/120 的直接原因）
- Sequential refinement 把前一轮 proof + 分析作为下一轮 context（突破长证明的单次 context 限制）
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 单纯 final-answer rule reward（DeepSeek-R1 路线）：论文明确指出该路线在 proof-based 严格推理上已饱和、无法继续进步，是 V2 改造的动因
- 纯人工标注 verifier 数据：规模不可扩展，必须由 meta 共识自动化扩充 [uncertain: 论文是否明确以“无效”措辞
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- verifier vs no-verifier（是否使用 learned verifier 作为 reward）
- meta-verifier 的有无（质量从 0.85 → 0.96 的归因）
- reward 加权系数 α/β
- test-time pool 大小 / refinement 轮数（64 samples × 16 iters）
- verifier 训练数据规模 (17,503 人工样本 + 自动化扩充)
- GRPO 迭代轮数（verifier → generator → rejection FT）
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> partial → yes（模型权重在 Hugging Face 以 Apache 2.0 开源：https://huggingface.co/deepseek-ai/DeepSeek-Math-V2；GitHub https://github.com/deepseek-ai/DeepSeek-Math-V2 提供说明与推理代码；训练代码与 verifier 数据开源情况需进一步确认）

### 📌 关键字段证据
- **base_model**: HuggingFace deepseek-ai/DeepSeek-Math-V2 README + MarkTechPost: '685B parameter mixture of experts built on DeepSeek-V3.2-Exp-Base'
- **verifier_training**: arXiv 2511.22570 abstract + MarkTechPost: verifier trained with GRPO, reads problem + candidate proof, outputs natural language analysis + discrete score (0/0.5/1); 17,503 AoPS/olympiad problems with human expert labels
- **meta_verifier**: arXiv 2511.22570 + MarkTechPost: meta-verifier raises average meta-evaluated quality from ~0.85 to ~0.96
- **reward_weighting**: MarkTechPost: 'α = 0.76 for proof quality and β = 0.24 for self-analysis components'
- **putnam_score**: arXiv 2511.22570 abstract: '118/120 on Putnam 2024 with scaled test-time compute' (human max 90)
- **imo_cmo**: arXiv 2511.22570 abstract: 'gold-level scores on IMO 2025 and CMO 2024'; MarkTechPost: '5 of 6 problems on IMO 2025'
- **test_time_compute**: arXiv 2511.22570 HTML + MarkTechPost: 64 initial proofs × 64 verifications, iteratively refined top-64 over 16 iterations
- **vs_deepseek_r1**: arXiv 2511.22570: R1-style final-answer RL saturated on AIME/HMMT, does not develop proof-verification ability, motivates V2
- **open_weights**: HuggingFace deepseek-ai/DeepSeek-Math-V2: Apache 2.0 license; GitHub deepseek-ai/DeepSeek-Math-V2

### 🔗 参考来源
- <https://arxiv.org/abs/2511.22570>
- <https://arxiv.org/pdf/2511.22570>
- <https://arxiv.org/html/2511.22570v1>
- <https://huggingface.co/deepseek-ai/DeepSeek-Math-V2>
- <https://huggingface.co/papers/2511.22570>
- <https://github.com/deepseek-ai/DeepSeek-Math-V2>
- <https://www.marktechpost.com/2025/11/28/deepseek-ai-releases-deepseekmath-v2-the-open-weights-maths-model-that-scored-118-120-on-putnam-2024/>
- <https://www.emergentmind.com/papers/2511.22570>
- <https://zhihongshao.github.io/>

---

<a id="stabilizing-rl-stabilizing-reinforcement-learning-with"></a>
## Stabilizing Reinforcement Learning with LLMs: Formulation and Practices
**2025** · arXiv preprint (2025-12) · Qwen Team, Alibaba Inc

> 从一阶近似角度重新推导 token-level surrogate 对 sequence-level reward 的合理性条件：该近似仅在 training-inference discrepancy 和 policy staleness 同时最小化时成立。以此原理解释为何 importance sampling correction、clipping、以及 MoE 专用的 Routing Replay (R2/R3) 是稳定 RL 训练所必需的三要素。用 30B MoE 模型在数十万 GPU 小时上系统验证这套 recipe，并提出极简基线算法 MiniRL。

### 📄 论文基本信息
- **title** _论文完整标题_: Stabilizing Reinforcement Learning with LLMs: Formulation and Practices
- **authors** _作者列表_:
- Chujie Zheng
- Kai Dang
- Bowen Yu
- Mingze Li
- Huiqiang Jiang
- Junrong Lin
- Yuqiong Liu
- Hao Lin
- Chencan Wu
- Feng Hu
- An Yang
- Jingren Zhou
- Junyang Lin
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv preprint (2025-12)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2512.01374
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2512.01374
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Qwen Team, Alibaba Inc

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / 理论化的 GSPO 框架（GSPO Part II）
- **key_contribution** _核心贡献（1-3 句话）_:

> 从一阶近似角度重新推导 token-level surrogate 对 sequence-level reward 的合理性条件：该近似仅在 training-inference discrepancy 和 policy staleness 同时最小化时成立。以此原理解释为何 importance sampling correction、clipping、以及 MoE 专用的 Routing Replay (R2/R3) 是稳定 RL 训练所必需的三要素。用 30B MoE 模型在数十万 GPU 小时上系统验证这套 recipe，并提出极简基线算法 MiniRL。
- **research_question** _论文试图回答的核心问题_: 在 LLM RL 中，为什么使用 token-level surrogate 优化 sequence-level reward 是合理的？在什么条件下合理？不同稳定化技巧（IS 校正、clipping、Routing Replay）为何必要且如何协同？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: sampling、clipping、loss_aggregation、infra

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLVR
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 提出新的 RL with LLMs 理论框架：把 token-level IS-weighted REINFORCE 视为 sequence-level 目标的一阶 Taylor 展开。一阶近似的有效性依赖于 π_θ 与 μ_θ_old 差距足够小，该差距可分解为 training-inference discrepancy（训练/推理引擎数值差）与 policy staleness（rollout 策略与目标策略之差）。基于此提出 MiniRL：对 REINFORCE 加两处最小修改——(1) group-normalization 作为 advantage 估计；(2) decoupled PPO-style asymmetric clipping (ε_high=0.27, ε_low=0.2, 使用 π_θ_old 作为 proximal policy)。同时保留 token-level IS 校正 π_θ(y_t|x,y<t)/μ_θ_old(y_t|x,y<t) 与 Truncated IS (阈值 5)。对 MoE 模型，引入 Vanilla Routing Replay (R2) 与 Rollout Routing Replay (R3) 以固定推理期专家路由，恢复一阶近似的有效性。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: 理论化的 GSPO 框架 (GSPO Part II)；MiniRL 本质是带 token-level IS 校正与 decoupled clipping 的 REINFORCE，同族于 GRPO/GSPO

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (mean-only) — Â(x,y) = R(x,y) − E_{y'∼μ_θ_old}[R(x,y')]；只做中心化不做 std normalization，不做 length normalization。论文明确反对 length normalization，认为它破坏一阶近似，导致 biased objective
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level （论文核心论点是 token-level IS 作为 sequence-level 目标一阶近似是合理的；与 GSPO 的 sequence-level 采取了相反路线，但在理论上给出了统一解释）
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_:

> asymmetric decoupled PPO clipping，ε_high=0.27 / ε_low=0.2，使用 π_θ_old 作为 proximal policy 判断是否 clip（非 μ_θ_old）。On-policy 时 clipping 可省（因为 θ=θ_old），off-policy 时 clipping 不可省
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean（不做 length normalization，论文 Figure 1 明确证明加 length norm 会使性能次优）
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: no explicit KL penalty；但以训练-推理 KL 散度 D_KL[μ_θ_old || π_θ_old] 作为训练稳定性诊断指标，训练-推理 KL 暴涨往往预示 collapse
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> synchronous RL framework；每个 global step 采样 B 个 prompt、每个 prompt G=16 个 response，全局 batch size 64 prompts (1024 responses)。Off-policy 设置将 B 扩大到 128/256/512 形成 N=2/4/8 个 mini-batch 的 off-policy 更新；mini-batch size 固定 1024 responses；FP8 inference + BF16 training 作为强应力测试
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no — critic-free，论文明确声明不考虑 value-based PPO 设置，理由是 reliable value model 难以通用 scalable 获得
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable — 4096 个带验证答案的数学题作为 prompt set；R(x,y) ∈ {0,1} 二元 reward
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: no explicit entropy term；依靠 clip-higher (ε_high=0.27) 间接抑制高概率 token 的过快收敛；论文把 token-level entropy 作为诊断指标监控稳定性

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Qwen3-30B-A3B-Base (30B MoE, 3B active)；Section 4.5 另用早期小型 Qwen3Next MoE 做 cold-start ablation
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: HMMT25 (30 问题)、AIME25 (30 问题)、AIME24 (30 问题)，共 90 道竞赛数学题；报告每题 32 次采样的平均准确率 (avg@32)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> 未给出绝对分数的数字表，主要以曲线图呈现训练动态。On-policy 设置下 (gbs=mbs=1024)：MiniRL 最优，w/o IS correction 立即 collapse 且 entropy 陡降；w/ length-norm 稳定但次优。Off-policy 设置下 (gbs=2048/4096/8192)：MiniRL+R3 与 MiniRL+R2 均可稳定训练；低 off-policiness (gbs=2×mbs) R2 > R3；高 off-policiness (gbs=4×/8×mbs) R3 > R2；无 clipping 或无 Routing Replay 均会 collapse
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 论文未给出直接数字对比，但与 GRPO/CISPO 的核心差异在 Appendix A 中讨论：(1) 保留 token-level IS correction 对训练-推理差异的校正；(2) 反对 length normalization（与 GRPO/CISPO 默认做法相反）；(3) 使用 π_θ_old 而非 μ_θ_old 作为 proximal policy 判断 clipping；(4) 使用 mean-only 而非 mean-std 的 group baseline。消融表明：去掉 IS correction 立即 training collapse，加 length normalization 性能次优
- **baselines** _对比的 baseline 方法_:
- MiniRL wo_train-infer-is (去掉训练-推理 IS 校正)
- MiniRL w_length-norm (加 length normalization)
- MiniRL + R2 (Vanilla Routing Replay, from GSPO v1 Zheng et al. 2025)
- MiniRL + R3 (Rollout Routing Replay, from Ma et al. 2025 Xiaomi)
- 各组合去掉 clipping 的 off-policy 变体
- Appendix A: 对比 GRPO (Shao et al. 2024) 与 CISPO (MiniMax-M1, Chen et al. 2025)
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 每 gradient step 约 5-6 GPU 小时；总计数十万 GPU 小时；cold-start ablation 使用 65,536 生成长度、global batch size 4096、mini-batch 2048
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: hundreds of thousands of GPU hours 数十万 GPU 小时；每个 gradient step ≈ 5-6 GPU 小时；生成长度最大 32,768 (ablation 时 65,536)；FP8 inference + BF16 training；同步 RL 框架

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> training-inference discrepancy 与 policy staleness 是 LLM RL 不稳定的两大根源；MoE 模型因 dynamic expert routing 进一步放大这两个问题，导致 token-level IS ratio 失效、entropy collapse、训练突然崩溃。论文从理论角度统一解释了 IS correction、clipping、Routing Replay 三者的必要性。MoE RL instability、training-inference divergence、off-policy divergence 三类稳定性问题均被覆盖
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Token-level IS correction (训练-推理 IS 权重)—on-policy 必需，去掉立即 collapse
- Decoupled PPO-style asymmetric clipping (ε_high=0.27, ε_low=0.2, 使用 π_θ_old 为 proximal policy)—off-policy 必需
- Routing Replay (R2/R3)—MoE off-policy 训练必需，去掉即 collapse
- Rollout Routing Replay (R3) 在高 off-policiness (gbs≥4×mbs) 下优于 R2
- Vanilla Routing Replay (R2) 在低 off-policiness (gbs=2×mbs) 下优于 R3
- Truncated IS (TIS, threshold=5) 作为安全阈值
- mean-only group baseline (不做 std normalization)
- FP8 inference + BF16 training 是可行且更严苛的应力测试配置
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- Length normalization (1/|y| 加权)—破坏一阶近似，使目标 biased，训练虽稳定但性能次优，论文 Figure 1 直接证伪
- On-policy 训练下应用 R3—不仅无增益，反而因 target policy 偏移而降低收敛性能，论文明确与 Ma et al. 2025 R3 原论文的结论相反并归因于 FP8 vs BF16 + 长训练步数
- R3 + length normalization 组合—性能进一步劣化
- R3 + 去掉 IS correction 组合—仍然 fail rapidly
- 过分依赖特定 cold-start 初始化—三种不同 cold-start（Qwen3-Max-Thinking、DeepSeek-R1-0528、gpt-oss-120b）最终收敛到相近性能，cold-start 差异在充分 RL 后消失
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- IS correction on/off (4.3 On-policy)
- length normalization on/off (4.3)
- Routing Replay: none / R2 / R3 (4.3 on-policy + 4.4 off-policy)
- Clipping on/off (4.4 off-policy)
- Off-policiness 程度: gbs=1×/2×/4×/8×mbs (4.4)
- Cold-start 初始化: Qwen3-Max-Thinking / DeepSeek-R1-0528 / gpt-oss-120b (4.5)
- Appendix A: 与 GRPO / CISPO 算法级对比
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: no — 代码未开源；模型权重未发布；prompt set 未公开；MoE 实验基于 Qwen3-30B-A3B 公开基座但训练 pipeline 基于 Qwen 内部框架。属于结果可复核但过程不可复现的 tech report 型 paper
- **follow_up_citation_count** _被后续 GRPO 变体论文引用的次数（relative impact indicator）_: 作为 2025 年 12 月新作暂无稳定引用统计；但作为 GSPO 原作者 Chujie Zheng 的方法论续作，被视为 GSPO Part II，预期会被 GRPO/GSPO 家族的下游工作广泛引用

### ℹ️ 其他信息
- **reproducibility_notes**:

> 论文未提供代码/数据/模型权重；实验基于 Qwen 内部 RL 框架；公开的只有 Qwen3-30B-A3B-Base 基座模型。属于定性可信但定量不可复现的 tech-report 型工作。社区可参考 MiniRL 的算法描述 (Eq 7) 与超参 (ε_high=0.27, ε_low=0.2, TIS threshold=5, gbs/mbs 设置) 尝试复现

### 📌 关键字段证据
- **title**: arXiv 2512.01374 title page
- **authors**: arXiv HTML page, 13 作者均来自 Qwen Team, Alibaba Inc
- **year**: arXiv submission 2025-12-03 (v1), v3 latest
- **venue**: arXiv preprint cs.CL/cs.LG
- **arxiv_id**: 2512.01374
- **author_lab**: arXiv HTML 作者单位行 'Qwen Team, Alibaba Inc'
- **key_contribution**: Abstract + §1 Introduction + §5 Conclusion，两条 contribution 明确列出
- **method_summary**: §2 Formulation, §3 Routing Replay, §4.1 MiniRL 定义 Eq (7)
- **advantage_computation**: §4.1 Â(x,y) = R(x,y) − E[R(x,y')]，脚注 3 明确 mean-only；§4.3 长度归一化为次优
- **importance_ratio_level**: Eq (3) token-level IS weight；§2.3 首次给出 token-level 作为 sequence-level 一阶近似的推导
- **clip_strategy**: §4.1 decoupled PPO，使用 π_θ_old 为 proximal policy；§4.2 ε_high=0.27, ε_low=0.2
- **loss_aggregation**: §4.3 Figure 1 证明无 length-norm 最优
- **kl_handling**: §4.2 报告 D_KL[μ_θ_old || π_θ_old] 作为诊断指标
- **sampling_strategy**: §4.2 B=64, G=16, mbs=1024; §4.4 N=2/4/8 off-policy
- **critic_used**: §2.1 明确不考虑 value-based setting
- **reward_source**: §4.2 4096 verified 数学题，binary reward R∈{0,1}
- **base_model**: §4.2 Qwen3-30B-A3B-Base
- **benchmark_suite**: §4.2 HMMT25/AIME25/AIME24, 30 题 each, avg@32
- **headline_metric**: §4.3 Figure 1 on-policy, §4.4 Figures 2-4 off-policy, §4.5 Figure 5 cold-start
- **vs_grpo_delta**: Appendix A GRPO/CISPO 对比；§4.3 ablation 结论
- **compute_cost**: §4.2 '5∼6 GPU 小时 per gradient step'，'hundreds of thousands of GPU hours'
- **effective_tricks**: §4.3 on-policy 结论 + §4.4 off-policy 结论
- **ineffective_tricks**: §4.3 Figure 1 length-norm 劣化；§4.3 footnote 5 R3 on-policy 无增益，与 Ma et al. 2025 结论相反；§4.5 Figure 5 cold-start 收敛
- **stability_issue_addressed**: §2.4 两大根源 (training-inference discrepancy + policy staleness)；§3.1 MoE expert routing 放大两者

### 🔗 参考来源
- <https://arxiv.org/abs/2512.01374>
- <https://arxiv.org/html/2512.01374>
- <https://arxiv.org/html/2512.01374v3>
- <https://arxiv.org/pdf/2512.01374>
- <https://huggingface.co/papers/2512.01374>
- <https://www.alphaxiv.org/resources/2512.01374v3>
- <https://chujiezheng.github.io/>

---

<a id="deepseek-v3-2-deepseek-v32-pushing-the-frontier-of-o"></a>
## DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models
**2025** · arXiv 2025 (December) · DeepSeek-AI

> DeepSeek-V3.2 提出三大突破：(1) DeepSeek Sparse Attention (DSA) 把核心 attention 复杂度从 O(L²) 降到 O(Lk) (k=2048)，长上下文推理大幅提速且性能与 V3.1-Terminus 持平；(2) 可扩展 GRPO 训练框架，引入 Unbiased KL Estimate / Off-Policy Sequence Masking / Keep Routing / Keep Sampling Mask 四项稳定性技术，把 post-training 算力预算推到超过 pre-training 的 10%；(3) 1,800+ 合成 agent 环境与 85K+ 提示的大规模 agentic 任务合成 pipeline，把 reasoning 与 tool-use 融合于单一 RL 阶段。高算力变体 V3.2-Speciale 在 IMO 2025 / IOI 2025 / ICPC WF 2025 / CMO 2025 全部摘金，IMO 35/42、IOI 492/600 (排名第10)、ICPC 10/12 (排名第2)，与 Gemini-3.0-Pro 持平、超越 GPT-5。

### 📄 论文基本信息
- **title** _论文完整标题_: DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models
- **authors** _作者列表_:
- DeepSeek-AI
- Aixin Liu
- Aoxue Mei
- Bangcai Lin
- Bing Xue
- Bingxuan Wang
- Bochao Wu
- Chong Ruan
- Damai Dai
- Daya Guo
- Dejian Yang
- Deli Chen
- Haoran Wei
- Junxiao Song
- Peiyi Wang
- Qihao Zhu
- Runxin Xu
- Shirong Ma
- Wenfeng Liang
- Xiao Bi
- Yu Wu
- Zhihong Shao
- Zhewen Hao
- et al. (260+ co-authors)
- **year** _发表年份_: 2025
- **venue** _发表会议或期刊名称_: arXiv 2025 (December)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2512.02556
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2512.02556
- **code_repo** _官方代码仓库链接_: https://huggingface.co/deepseek-ai/DeepSeek-V3.2 (model weights); https://github.com/deepseek-ai/DeepSeek-Math-V2 (Speciale 数学评测)
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: DeepSeek-AI

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 变体 / 系统 + 框架 + 大规模工业报告
- **key_contribution** _核心贡献（1-3 句话）_:

> DeepSeek-V3.2 提出三大突破：(1) DeepSeek Sparse Attention (DSA) 把核心 attention 复杂度从 O(L²) 降到 O(Lk) (k=2048)，长上下文推理大幅提速且性能与 V3.1-Terminus 持平；(2) 可扩展 GRPO 训练框架，引入 Unbiased KL Estimate / Off-Policy Sequence Masking / Keep Routing / Keep Sampling Mask 四项稳定性技术，把 post-training 算力预算推到超过 pre-training 的 10%；(3) 1,800+ 合成 agent 环境与 85K+ 提示的大规模 agentic 任务合成 pipeline，把 reasoning 与 tool-use 融合于单一 RL 阶段。高算力变体 V3.2-Speciale 在 IMO 2025 / IOI 2025 / ICPC WF 2025 / CMO 2025 全部摘金，IMO 35/42、IOI 492/600 (排名第10)、ICPC 10/12 (排名第2)，与 Gemini-3.0-Pro 持平、超越 GPT-5。
- **research_question** _论文试图回答的核心问题_: 如何在开源框架下同时解决三大短板：(i) 长上下文 attention 算力瓶颈，(ii) post-training 算力投入不足导致复杂任务能力落后，(iii) tool-use 场景下泛化与指令跟随能力差距，从而把开源模型推到与闭源前沿持平的水平？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_:
- kl_regularization
- sampling
- infra
- reward_design
- loss_aggregation

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_:

> SFT + RL (specialist distillation cold-start → 单阶段混合 RL)，为 RLVR (rule-based outcome) + RLHF (generative reward model) 的混合 pipeline。Speciale 变体进一步整合 DeepSeekMath-V2 的 generate-verify-refine 数学证明 reward。
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 在已有 DeepSeek-V3.1-Terminus base (128K 上下文) 上做两步改造：(1) 架构层 — 引入 DSA：lightning indexer 用 ReLU + 多头评分 (FP8 实现) 计算 query-key 索引分数 I_{t,s}，top-k 选 2048 个 KV token 进行 sparse attention；DSA 实例化在 MLA 的 MQA 模式上，先 dense warm-up 1000 步 (2.1B tokens) 训练 indexer，再 sparse training 15000 步 (943.7B tokens) 联合优化全部参数。(2) Post-training 层 — specialist distillation 蒸馏八个领域 (math/code/reasoning/general QA/agent task/agent code/agent search/写作)，再走单一 mixed RL 阶段融合 reasoning + agent + alignment，绕开 multi-stage 灾难性遗忘。RL 算法仍是 GRPO，但叠加四项稳定性技术：(i) 用 importance-sampling 修正的 unbiased KL 估计 (修复 K3 估计在 π_θ ≪ π_ref 时的发散梯度)；(ii) Off-Policy Sequence Masking — 对负优势且 |log(π_old/π_θ)| > δ 的负样本 token mask 掉 loss；(iii) Keep Routing — MoE 训推 expert 路径一致；(iv) Keep Sampling Mask — top-p/top-k 的截断 mask 在 π_old 与 π_θ 间保持一致以维持相同 action subspace。在 reasoning/agent 任务用 rule-based outcome reward + length penalty + language consistency reward，general 任务用 generative reward model + per-prompt rubrics。Speciale 变体放宽长度约束、纯 reasoning 数据训练、整合 DeepSeekMath-V2 数学证明 reward。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_:

> GRPO (group-relative policy optimization)。继承 DeepSeekMath/DeepSeek-R1 路线，沿用 Equation 5 的标准 GRPO 目标，但在 (i) KL 估计、(ii) 负样本 mask、(iii) MoE routing、(iv) 采样 mask 四个方向增量稳定化。

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (mean-only)：对每个 question q 采样 G 个 response {o_1,...,o_G}，每个 outcome reward R_i 后 Â_{i,t} = R_i − mean(R)。论文 §3.1 公式 (5) 后明确指出『advantage of o_{i,t} 是 R_i − mean(R)』，未做标准差归一化 (与 R1/DAPO 一致)。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level，r_{i,t}(θ) = π_θ(o_{i,t}|q,o_{i,<t}) / π_old(o_{i,t}|q,o_{i,<t})，标准 GRPO/PPO token-level ratio (公式 6)。
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_:

> symmetric clipping clip(r_{i,t}, 1−ε, 1+ε) (§3.1 公式 5)。论文未在公开主体段落引入 DAPO 的 clip-higher 非对称设置，沿用对称 ε。但额外叠加 Off-Policy Sequence Masking：对负优势且 token 平均 KL log(π_old/π_θ) > δ 的样本，把 GRPO loss 的 min(...) 项乘 0 以剔除 (公式 8-9)。
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_:

> per-sequence-then-mean：(1/G) Σ_i (1/|o_i|) Σ_t [...]，与原始 GRPO 一致 (§3.1 公式 5)，论文未走 DAPO 的全 token 平均路线。但通过 length penalty reward 与 token efficiency 优化 trade-off。
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_:

> Unbiased KL penalty (§3.1)：保留 KL 项 −β D_KL(π_θ‖π_ref)，但用 importance-sampling 修正后的 unbiased K3 估计 (公式 7)，消除 π_θ ≪ π_ref 时的无界梯度爆炸。论文明确指出『不同领域受益于不同强度的 KL 正则；对于数学等领域，弱 KL 甚至完全去掉 KL 也能取得更好性能』，因此 β 是 per-domain 调节的。
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> vanilla group + Off-Policy Sequence Masking：每 prompt 采 G 个 rollout，把大 batch 切多个 mini-batch 做多步 update (引入 off-policyness)。引入 Off-Policy Sequence Masking 解决负样本在 off-policy 下的发散问题：M_{i,t}=0 当且仅当 Â_{i,t}<0 且 |o_i|^{−1} Σ log(π_old/π_θ) > δ；正样本永不 mask。论文动机：『模型从自己犯的错误里学习收益最大，但高度 off-policy 的负样本可能误导 / 破坏优化』。
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no — 继承 GRPO 的 critic-free 设计，整个 post-training 阶段不使用 value network。
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> mixed (3 类来源)：(i) reasoning/agent 任务用 rule-based outcome reward + length penalty + language consistency reward；(ii) general 任务用 generative reward model，每个 prompt 配独立 rubric；(iii) Speciale 变体额外整合 DeepSeekMath-V2 的数学证明数据集与 reward 方法 (generate-verify-refine 自评估循环)。论文 §3 明确为 mixed/specialist-driven multi-source reward。

### 📊 评估与结果
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- MMLU-Pro
- GPQA Diamond
- Humanity's Last Exam (HLE) text-only
- LiveCodeBench (2024.08-2025.04)
- Codeforces (Rating)
- AIME 2025
- HMMT Feb 2025 / HMMT Nov 2025
- IMOAnswerBench
- Aider-Polyglot
- Terminal Bench 2.0
- SWE-Verified / SWE Multilingual
- BrowseComp / BrowseCompZh
- τ²-bench (Airline/Retail/Telecom)
- MCP-Universe / MCP-Mark
- Tool-Decathlon
- IMO 2025 / CMO 2025 / IOI 2025 / ICPC WF 2025 (Speciale 变体竞赛评测)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> DeepSeek-V3.2 (thinking mode, Table 2)：MMLU-Pro 85.0 / GPQA Diamond 82.4 / HLE 25.1 / AIME 2025 93.1 / HMMT Feb 2025 92.5 / HMMT Nov 2025 90.2 / Codeforces Rating 2386 / LiveCodeBench 83.3 / IMOAnswerBench 78.3 / SWE Verified 73.1 / SWE Multilingual 70.2 / Terminal Bench 2.0 46.4 / BrowseComp 51.4 (67.6 with context mgmt) / BrowseCompZh 65.0 / τ²-bench 80.3 / MCP-Universe 45.9 / MCP-Mark 38.0 / Tool-Decathlon 35.2。DeepSeek-V3.2-Speciale (Table 4)：IMO 2025 = 35/42 (Gold)、CMO 2025 = 102/126 (Gold)、IOI 2025 = 492/600 (Gold，排名第 10)、ICPC WF 2025 = 10/12 (Gold，排名第 2)。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 本论文不是相对 naive GRPO 的 ablation 工作；其增益相对参考点：(1) vs DeepSeek-V3.1-Terminus — 在 128K 长上下文上速度大幅提升、AA-LCR 评测高 4 分，标准 benchmark 持平；(2) vs GPT-5-high — 推理任务持平 (HLE 25.1 vs 26.3，AIME 93.1 vs 94.6，HMMT Feb 92.5 vs 88.3 反超 4.2，Terminal Bench 2.0 46.4 vs 35.2 反超 11.2)；(3) vs Gemini-3.0-Pro — 略低 (HLE 25.1 vs 37.7，Codeforces 2386 vs 2708)；(4) vs Kimi-K2-Thinking — 持平精度但用更少 output token；(5) Speciale vs GPT-5/Gemini 3.0 Pro — 在 IMO/IOI/ICPC/CMO 上摘金，全面超过 GPT-5 reasoning，与 Gemini-3.0-Pro 持平。论文指出 RL post-training 算力扩到 pre-training 10% 以上后获得稳定性能提升 (Table 2 与 §4.1)。
- **baselines** _对比的 baseline 方法_:
- DeepSeek-V3.1-Terminus (内部 architecture parity baseline)
- Claude-4.5-Sonnet (closed)
- GPT-5-high (closed)
- Gemini-3.0-Pro (closed)
- Kimi-K2-Thinking (open)
- MiniMax-M2 (open)
- **training_steps** _总训练 step 数 / token 数 / sample 数_:

> Continued pre-training: dense warm-up 1000 steps × 16 sequences × 128K tokens = 2.1B tokens (lr=1e-3)；sparse training 15000 steps × 480 sequences × 128K tokens = 943.7B tokens (lr=7.3e-6)。Post-training RL: 论文未给出具体 step 数，仅声明 RL 阶段算力『超过 pre-training 算力的 10%』。

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> (1) K3 KL 估计在 π_θ ≪ π_ref 时无界梯度爆炸 → Unbiased KL Estimate (importance-sampling 修正)；(2) off-policy 负样本误导优化 → Off-Policy Sequence Masking (KL 阈值 δ)；(3) MoE 训推 expert routing 不一致引起的『参数子空间突变』和 off-policyness 加剧 → Keep Routing；(4) top-p/top-k 截断在 π_old 与 π_θ 间产生 action space mismatch、违反 importance sampling → Keep Sampling Mask；(5) Multi-stage post-training 灾难性遗忘 → 单阶段 mixed RL 融合 reasoning/agent/alignment；(6) 长上下文场景下 attention O(L²) 算力瓶颈 → DSA O(Lk)；(7) RL 训练 entropy collapse / training crash — 论文 Figure (未编号) 显示加上 stability 技术后训练曲线稳定。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- DeepSeek Sparse Attention (DSA) — top-k=2048 KV，FP8 lightning indexer，长上下文 O(L²)→O(Lk) 加速且不损精度 (§2.1, §2.3)
- Unbiased KL Estimate — importance-sampling 修正 K3，消除 π_θ ≪ π_ref 时的无界梯度，公式 7 (§3.1)
- Off-Policy Sequence Masking — 对负优势 + 高 KL 的负样本 mask loss，公式 8-9，论文称为关键稳定性 trick (§3.1)
- Keep Routing — MoE 训练阶段保留推理框架返回的 expert 路径，对 RL on MoE 至关重要 (§3.1，自 V3-0324 以来即采用)
- Keep Sampling Mask — 把 sampling 时的 top-p/top-k 截断 mask 同步到训练阶段，保持 action space 一致，配合 top-p 维持 language consistency (§3.1)
- 单阶段 Mixed RL (融合 reasoning/agent/alignment) — 避免 multi-stage 灾难性遗忘 (§3 Mixed RL Training)
- Specialist Distillation (8 领域专家蒸馏) — 训练数据 distillation cold-start，性能可被后续 RL 弥补 (§3 Specialist Distillation)
- 1800+ 合成 agent 环境 / 4417 general agent task / 24667 code task / 50275 search task / 5908 code interpreter task (§3.2.3 Table 1) — 解决 tool-use 泛化问题
- Thinking Context Management — 在 tool-call 场景仅在新 user message 时才丢弃 reasoning 痕迹，避免每轮 tool call 重新推理 (§3.2.1)
- DeepSeekMath-V2 generate-verify-refine 自评估闭环 — Speciale 变体在 IMO/CMO 数学证明上摘金 (§4.2)
- Length penalty reward + length constraint reward model — 控制 reasoning token 数 (§4.1，关掉则进一步提分)
- BrowseComp 上的 test-time context management (Summary / Discard-75% / Discard-all) — 序列化 test-time 扩展，BrowseComp 51.4 → 67.6 (§4.4)
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- K3 KL 估计 (原始 schulman2020) — 被论文证明在 π_θ ≪ π_ref 区段产生无界梯度，需替换为 unbiased 版本 (§3.1)
- Multi-stage post-training (reasoning → agent → alignment 顺序训练) — 引发 catastrophic forgetting，被单阶段 Mixed RL 替代 (§3 Mixed RL Training)
- DeepSeek-R1 风格的『下一轮 user message 即丢弃 reasoning』策略 — 在 tool-call 场景下导致严重 token 浪费 (§3.2.1)
- 在 RL 中只用 search/code 环境 (无 general agent 合成任务) — 在 Tau2Bench/MCP-Mark/MCP-Universe 上不能涨点 (§4.3 Figure 5)
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- DSA 长上下文 inference 加速曲线 (§2.3 Figure 3, vs V3.1-Terminus)
- Specialist distillation 蒸馏后 vs 专家原始性能 (§3 Specialist Distillation)
- Mixed RL 单阶段 vs 多阶段 (§3 Mixed RL Training，论文以定性陈述呈现)
- Synthesis agent task 难度评估 (§4.3 Table 5: V3.2-Exp 仅 12% vs frontier closed-source 最高 62%)
- Synthesis agent task 泛化 (§4.3 Figure 5: 仅用 synthesis general agent 数据 RL 在 Tau2Bench/MCP-Mark/MCP-Universe 全面提升)
- BrowseComp 上 test-time context management 策略对比 (§4.4 Figure 6: Summary 60.2 / Discard-all 67.6 / Discard-75% / Parallel-fewest-step)
- Length constraint reward 启用 vs 关闭 (§4.1 与 Speciale 对比)
- Speciale 在 IMO/IOI/ICPC/CMO 评测策略 (§4.2, Appendix D：IOI 50 submissions + 500 candidate 漏斗，ICPC 32 candidates，IMO/CMO generate-verify-refine)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> partial — 模型权重在 Hugging Face deepseek-ai/DeepSeek-V3.2 与 deepseek-ai/DeepSeek-V3.2-Speciale 公开 (Apache 风格许可)；DSA inference 实现开源在 deepseek-ai/DeepSeek-V3.2-Exp 的 inference 子目录；DeepSeekMath-V2 数据集与代码 (Speciale 数学评测) 单独开源；但 RL 训练框架代码、合成 agent 环境数据集、reward model、specialist 蒸馏 pipeline、训练超参与 GPU 节点数均未开源。Speciale 变体通过临时 endpoint 提供 (截止 2025-12-15 UTC)。

### 📌 关键字段证据
- **key_contribution**: arXiv 2512.02556 §1 Introduction 与 Abstract：三大突破 DSA + scalable RL + agentic synthesis；Speciale 在 IMO/IOI/ICPC/CMO 摘金
- **advantage_computation**: arXiv 2512.02556 §3.1 公式 5 后：『Â_{i,t} = R_i − mean(R)』
- **kl_handling**: arXiv 2512.02556 §3.1 Unbiased KL Estimate，公式 7；并指出 math 等领域弱 KL/无 KL 更优
- **sampling_strategy**: arXiv 2512.02556 §3.1 Off-Policy Sequence Masking，公式 8-9，M_{i,t}=0 if Â<0 且 token 平均 |log(π_old/π_θ)|>δ
- **headline_metric**: arXiv 2512.02556 Table 2 (V3.2 vs Claude/GPT-5/Gemini/Kimi/MiniMax) 与 Table 4 (Speciale 竞赛: IMO 35/42, IOI 492/600 第10, ICPC 10/12 第2, CMO 102/126)
- **vs_grpo_delta**: arXiv 2512.02556 §4.1：V3.2 与 GPT-5-high 在 reasoning 持平、略逊 Gemini-3.0-Pro；Speciale §4.2 Table 3 多个 reasoning benchmark 超 Gemini-3.0-Pro
- **method_summary**: arXiv 2512.02556 §2.1 DSA + §2.1.1 continued pre-training (dense warm-up 1000 step / 2.1B tokens; sparse 15000 step / 943.7B tokens, top-k=2048) + §3 post-training (specialist distillation + mixed RL) + §3.1 Scaling GRPO 四项稳定技术
- **training_steps**: arXiv 2512.02556 §2.1.1 dense warm-up 1000 steps × 16 seq × 128K = 2.1B tokens；sparse 15000 steps × 480 seq × 128K = 943.7B tokens
- **stability_issue_addressed**: arXiv 2512.02556 §3.1 各小节明确动机：Unbiased KL (K3 在 π_θ≪π_ref 时无界梯度) / Off-Policy Sequence Masking (off-policy 负样本误导) / Keep Routing (MoE 训推 expert 路径不一致) / Keep Sampling Mask (top-p/top-k 截断破坏 importance sampling)
- **effective_tricks**: arXiv 2512.02556 §2.1, §3.1, §3.2.3, §4.4 各节描述
- **ineffective_tricks**: arXiv 2512.02556 §3.1 (K3 KL 与 multi-stage), §3.2.1 (R1 风格 reasoning 丢弃), §4.3 Figure 5 (仅 search/code 环境无法泛化)
- **reward_source**: arXiv 2512.02556 §3 Mixed RL Training：reasoning/agent 用 rule-based outcome + length + language consistency；general 用 generative RM + per-prompt rubrics；Speciale 用 DeepSeekMath-V2
- **base_model**: arXiv 2512.02556 §2.1 与 §2.1.1：从 DeepSeek-V3.1-Terminus 128K checkpoint continued training；DSA 实例化在 MLA 的 MQA 模式上

### 🔗 参考来源
- <https://arxiv.org/abs/2512.02556>
- <https://arxiv.org/html/2512.02556v1>
- <https://arxiv.org/pdf/2512.02556>
- <https://huggingface.co/papers/2512.02556>
- <https://huggingface.co/deepseek-ai/DeepSeek-V3.2>
- <https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Speciale>
- <https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Exp>
- <https://github.com/deepseek-ai/DeepSeek-Math-V2>
- <https://api-docs.deepseek.com/news/news251201>
- <https://www.alphaxiv.org/overview/2512.02556v1>
- <https://kili-technology.com/blog/data-story-deepseek-v3-2>
- <https://www.theneuron.ai/explainer-articles/everything-to-know-about-deepseek-v32-two-new-models-that-make-long-context-cheap/>

---

<a id="math-shepherd-math-shepherd-verify-and-reinforce-llms"></a>
## Math-Shepherd: Verify and Reinforce LLMs Step-by-step without Human Annotations
**2024** · ACL 2024 (Long Papers) · Peking University (PKU) / DeepSeek-AI 联合

> 提出 Math-Shepherd: 首个无需人工标注即可训练的 process reward model (PRM)。核心思想是利用 Monte Carlo rollout 自动生成步骤正确性标签 —— 对每一步用 completer 模型采样 N 条后续推理路径, 根据最终答案是否正确统计该步的 potential。PRM 训练后用于 (1) Best-of-N reranking (在 MATH/GSM8K 上显著超越 ORM 与人标 PRM800K); (2) 步骤级 PPO 训练生成器。是整个 PRM 路线的起源文献。

### 📄 论文基本信息
- **title** _论文完整标题_: Math-Shepherd: Verify and Reinforce LLMs Step-by-step without Human Annotations
- **authors** _作者列表_:
- Peiyi Wang
- Lei Li
- Zhihong Shao
- R.X. Xu
- Damai Dai
- Yifei Li
- Deli Chen
- Y. Wu
- Zhifang Sui
- **year** _发表年份_: 2024
- **venue** _发表会议或期刊名称_: ACL 2024 (Long Papers)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_1
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2312.08935
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2312.08935
- **code_repo** _官方代码仓库链接_: https://huggingface.co/peiyi9979/math-shepherd-mistral-7b-prm (PRM 权重); https://huggingface.co/datasets/peiyi9979/Math-Shepherd (数据集)
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Peking University (PKU) / DeepSeek-AI 联合

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: process reward model (PRM) 开山; PPO + 步骤级信用分配
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 Math-Shepherd: 首个无需人工标注即可训练的 process reward model (PRM)。核心思想是利用 Monte Carlo rollout 自动生成步骤正确性标签 —— 对每一步用 completer 模型采样 N 条后续推理路径, 根据最终答案是否正确统计该步的 potential。PRM 训练后用于 (1) Best-of-N reranking (在 MATH/GSM8K 上显著超越 ORM 与人标 PRM800K); (2) 步骤级 PPO 训练生成器。是整个 PRM 路线的起源文献。
- **research_question** _论文试图回答的核心问题_: 能否在不依赖昂贵人工步骤标注的前提下, 训练高质量的 process reward model? 这样的 PRM 是否可以同时用于验证 (reranking) 和强化学习 (step-level PPO) 以提升 LLM 数学推理能力?
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design、critic

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: SFT+RL (先 SFT 生成器, 再用 PRM 反馈的 step-level PPO 进一步强化)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> (1) 数据构造: 用 LLemma-7B 等 completer 对 GSM8K/MATH 题目的 SFT 生成器输出的每一个中间步骤进行 N=8 次 Monte Carlo rollout, 得到 N 条后续推理路径; (2) 步骤标签: Hard Estimation (HE) 将步骤标为 1 当且仅当 N 条 rollout 中至少一条得到正确答案; Soft Estimation (SE) 则取 (正确路径数 / N) 作为软标签; (3) PRM 训练: 以步骤级 cross-entropy loss (HE) 或 MSE (SE) 在自动标注数据上微调 PRM (基于 Mistral-7B / DeepSeekMath-7B / LLaMA2-70B); (4) 用途 A: Best-of-N reranking, 对生成器采样的 N 个解按 PRM 各步打分聚合后取最高; (5) 用途 B: 步骤级 PPO, 将 PRM 每步的输出作为 dense process reward 送入 PPO 训练生成器。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: PPO + PRM 信用分配 (Actor-Critic, 以 PRM 提供 per-step dense reward 替代 sparse outcome reward)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: GAE with value (标准 PPO 的 GAE, 使用独立的 critic/value network; 创新点在 reward 来源而非 advantage 计算方式本身; PRM 的每步输出作为 dense process reward 进入 TD 目标)
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (沿用 PPO 的 per-token importance ratio 和 clipping; PRM 的信号在 step 边界上注入)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric (标准 PPO clipping, ε 默认值; 未修改)
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean (标准 PPO loss 聚合方式)
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: per-token KL penalty (标准 PPO 的 KL 惩罚项, 控制与 reference model 的偏离; PRM reward 和 KL 以加权组合形式进入 reward)
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla group (标准 PPO rollout, 每 prompt 采样若干 completion; 核心贡献不在采样策略而在 reward 标签自动化)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: yes (标准 PPO 的 value network, 用于 GAE advantage 计算; 与 PRM 并列, PRM 提供 dense reward, value network 做时序信用分配)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: process reward model (PRM, MC-derived): PRM 对解的每一步输出正确性分数, 无需人工步骤标注 (创新点); 额外配合 outcome reward 作为最终步骤锚定
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (沿用标准 PPO, 未引入额外 entropy 项)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: 生成器 / policy: Mistral-7B, DeepSeekMath-7B, LLaMA2-70B (SFT on MetaMATH); PRM: 同上规模; MC completer: LLemma-7B (在 MetaMATH 上微调)
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: GSM8K (小学数学), MATH (竞赛数学 5 个难度级); 主要评估 pass@1 (greedy) 与 maj@N / Best-of-N reranking 精度
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Mistral-7B 在 GSM8K: pass@1 77.9% → 84.1% (step-level PPO); + Math-Shepherd 验证 (Best-of-N reranking) 进一步到 89.1% (论文 Abstract 与 Table 4)。Mistral-7B 在 MATH: 28.6% → 33.0% (PPO) → 43.5% (+verification)。DeepSeek-67B + Math-Shepherd verification: GSM8K ~93.3%, MATH ~48.1% (Best-of-N N=256)。LLaMA2-70B 同样提升幅度显著。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 本文早于 GRPO (DeepSeekMath 2024 年 2 月), 属 PRM 路线的开山, 与 GRPO 在 reward source 上形成 process vs outcome 的对照。相对 baseline: Mistral-7B PPO 带来 GSM8K +6.2pp、MATH +4.4pp; Best-of-N 验证进一步 +5.0pp / +10.5pp。相对 OpenAI 人标 PRM800K: 在 MATH Best-of-N 上 Math-Shepherd 反超人标 PRM (论文 Table 2, 具体数值提升约 2-4pp)。历史意义: 是 DeepSeek-R1 之前 PRM 路线的标杆工作, R1 之后 rule-based RLVR 成为主流, 但 Math-Shepherd 的 MC rollout 标注法仍被后续 implicit PRM / GenPRM / RLTF 等继承。
- **baselines** _对比的 baseline 方法_:
- Self-consistency (majority voting)
- Outcome Reward Model (ORM, 只对最终答案打分)
- OpenAI PRM800K (人工标注的 step-level PRM)
- DPO / RFT (Rejection sampling Fine-Tuning)
- 标准 SFT (MetaMATH fine-tuned)
- **training_steps** _总训练 step 数 / token 数 / sample 数_: PRM 训练 1 epoch, lr 1e-6; 数据约 170k 解 (GSM8K) / 270k 解 (MATH); 每道题采样约 15 个解 + 每步 N=8 次 MC rollout

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> reward hacking (稀疏 outcome reward 下 PPO 容易学到凑答案的捷径, 步骤级 dense reward 缓解此问题); sparse credit assignment (outcome reward 难以区分长链推理中哪些中间步骤贡献了最终答案, PRM 提供 per-step 信号实现精细信用分配)
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Monte Carlo rollout 自动步骤标注 (N=8 即可达到高质量, 无需人工)
- Hard Estimation (HE) 二值标签 + cross-entropy loss 训练 PRM (比 Soft Estimation 更稳定)
- 自动标注 PRM 在 Best-of-N reranking 上反超人标 PRM800K
- PRM reward + PPO step-level 信用分配 显著提升 Mistral-7B / DeepSeekMath-7B 在 GSM8K/MATH 上的 pass@1
- 组合 verification (Best-of-N) + reinforcement (step-level PPO) 双重使用 PRM
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- N (MC rollout 数量): N=4/8/16 对 PRM 标注质量的影响
- HE vs SE (标签类型)
- PRM 训练数据规模
- 不同 completer 模型
- Best-of-N 中 N 的选择 (64/128/256)
- PRM vs ORM vs PRM800K 对比
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> partial (PRM 权重与数据集在 HuggingFace 开源: peiyi9979/math-shepherd-mistral-7b-prm 以及 peiyi9979/Math-Shepherd 数据集; step-level PPO 训练代码未完整开源; 训练 recipe 在论文中有描述)

### 📌 关键字段证据
- **authors**: arXiv 2312.08935 页面作者列表, ACL 2024 long.510
- **key_contribution**: 论文 Abstract: '敬请自动构造 process-wise supervision 突破人工标注瓶颈'
- **advantage_computation**: 论文 Section 4 (Step-level PPO): 沿用标准 PPO 的 GAE + value network, 核心贡献在于 PRM 提供的 dense per-step reward
- **headline_metric**: 论文 Abstract 与 Table 4: Mistral-7B 77.9→84.1 (GSM8K PPO), 28.6→33.0 (MATH PPO), +verification 89.1/43.5
- **reward_source**: 论文 Section 3: MC rollout + HE/SE 自动生成 step label, 训练 PRM
- **ablation_dimensions**: 论文 Section 5 Ablation: N=4/8/16 对比, HE vs SE, 不同 PRM 基座
- **reproducibility**: HuggingFace peiyi9979/Math-Shepherd 数据集与 mistral-7b-prm 权重公开
- **base_model**: 论文 Experiments 章节: Mistral-7B, DeepSeekMath-7B, LLaMA2-70B; completer LLemma-7B
- **author_lab**: 论文作者信息: Peiyi Wang (PKU), Zhihong Shao/Damai Dai/Deli Chen (DeepSeek-AI) 联合
- **vs_grpo_delta**: Table 2/4: Math-Shepherd PRM 在 Best-of-N 上超越 OpenAI PRM800K; 相对 ORM 提升 2-4pp

### 🔗 参考来源
- <https://arxiv.org/abs/2312.08935>
- <https://arxiv.org/html/2312.08935v1>
- <https://arxiv.org/pdf/2312.08935>
- <https://aclanthology.org/2024.acl-long.510/>
- <https://huggingface.co/papers/2312.08935>
- <https://huggingface.co/datasets/peiyi9979/Math-Shepherd>
- <https://ritvik19.medium.com/papers-explained-366-math-shepherd-234b1bdfbcae>
- <https://www.alphaxiv.org/overview/2312.08935>

---

<a id="deepseekmath-deepseekmath-pushing-the-limits-of-math"></a>
## DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models
**2024** · arXiv preprint (2024) · DeepSeek AI（含清华大学、北京大学合作者）

> 提出 Group Relative Policy Optimization (GRPO)：PPO 的一种 critic-free 变体,通过在同一 prompt 下采样 G 个输出,用组内均值-方差对 reward 做归一化作为 baseline,从而省去价值网络、大幅降低 RL 训练的内存开销。同时构建了 120B tokens 数学预训练语料,训练出 7B 规模的 DeepSeekMath,在 MATH benchmark 上达到 51.7% (不用工具),接近 Gemini-Ultra / GPT-4 水平。

### 📄 论文基本信息
- **title** _论文完整标题_: DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models
- **authors** _作者列表_:
- Zhihong Shao
- Peiyi Wang
- Qihao Zhu
- Runxin Xu
- Junxiao Song
- Xiao Bi
- Haowei Zhang
- Mingchuan Zhang
- Y.K. Li
- Y. Wu
- Daya Guo
- **year** _发表年份_: 2024
- **venue** _发表会议或期刊名称_: arXiv preprint (2024)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2402.03300
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2402.03300
- **code_repo** _官方代码仓库链接_: https://github.com/deepseek-ai/DeepSeek-Math
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: DeepSeek AI（含清华大学、北京大学合作者）

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: GRPO 原始
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 Group Relative Policy Optimization (GRPO)：PPO 的一种 critic-free 变体,通过在同一 prompt 下采样 G 个输出,用组内均值-方差对 reward 做归一化作为 baseline,从而省去价值网络、大幅降低 RL 训练的内存开销。同时构建了 120B tokens 数学预训练语料,训练出 7B 规模的 DeepSeekMath,在 MATH benchmark 上达到 51.7% (不用工具),接近 Gemini-Ultra / GPT-4 水平。
- **research_question** _论文试图回答的核心问题_: 如何在保持数学推理能力增益的同时,大幅削减 PPO 式 RLHF 的计算/内存成本(特别是 critic 网络)?如何结合数据工程与 RL 让 7B 级开源模型逼近闭源前沿模型的数学推理能力?
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: critic、advantage_normalization、reward_design

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: SFT+RL
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> DeepSeekMath 分三步:(1) 基于 DeepSeek-Coder-Base-v1.5 7B 继续预训练 120B 数学 tokens 得到 DeepSeekMath-Base;(2) 用 776K 数学指令数据做 SFT 得到 DeepSeekMath-Instruct;(3) 用新提出的 GRPO 算法做 RL 得到 DeepSeekMath-RL。GRPO 相对 PPO 的核心修改:去掉 value/critic 网络,对每个 prompt 采样 G 个输出,将组内 reward 做 (r_i - mean)/std 归一化后作为每个 token 的 advantage;importance ratio 仍是 token-level 的 π_θ/π_old;保留对称 clipping;KL 作为惩罚直接加到 loss(非 reward),采用 Schulman 的无偏估计器 k3 = π_ref/π_θ - log(π_ref/π_θ) - 1。奖励来自在 DeepSeekMath-Instruct 基础上训练的 outcome reward model。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: PPO

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> group-relative (mean-std)；对每个 prompt 采样 G 个输出后，用组内归一化 Ã_i = (r_i - mean(r)) / std(r) 作为序列级优势，并广播到该序列的每个 token（outcome supervision）；论文同时给出 process supervision 变体，此时 token t 的优势为该 token 之后所有 step 归一化 reward 的累加和。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric；沿用标准 PPO 的对称 clipping：clip(π_θ/π_old, 1-ε, 1+ε)，ε 为固定超参数。未引入 clip-higher 或 dynamic clipping。
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-sequence-then-mean；按论文公式 (1/G) Σ_i (1/|o_i|) Σ_t {min(ratio·A, clip(ratio, 1-ε, 1+ε)·A) - β·KL}，即先在每个序列内部对 token 求平均，再在组内对 G 个序列求平均。
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_:

> KL 作为 loss 中的显式惩罚项（非加到 reward），系数 β=0.04；使用无偏 KL 估计器 k3 = π_ref/π_θ - log(π_ref/π_θ) - 1，而非 PPO 的 log-ratio 估计。参考策略 π_ref 为 SFT 后的 DeepSeekMath-Instruct。
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla group；对每个 question 从旧策略 π_old 中采样 G=64 个独立 outputs 构成一组，max length 1024。未做动态过滤(全对/全错)或按难度筛选,属于普通组采样。
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no；GRPO 的核心卖点之一就是去除 value/critic 网络,直接用组内 baseline (mean-std) 替代价值函数估计,将 RL 训练的显存占用从【同时 4 个大模型】(policy+ref+reward+value)降到【3 个大模型】(policy+ref+reward)。
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> outcome reward model；在 DeepSeekMath-Instruct 基础上、用 Wang et al. 2023b 方法训练的 outcome/process reward model(论文同时给出 outcome 和 process 两个变体对比)；RL 期间 reward model 会持续迭代更新,并保留 10% 历史样本 replay。注：DeepSeekMath 并未使用纯 rule-based 的 verifiable reward,这一点与后续的 DeepSeek-R1 不同。
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none；论文未引入显式熵正则项,也未用 clip-higher 来提升熵。

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: DeepSeekMath-Instruct 7B（由 DeepSeek-Coder-Base-v1.5 7B 继续预训练 120B 数学 tokens 再 SFT 得到）
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- MATH
- GSM8K
- CMATH
- MGSM-zh
- Minerva Math
- SAT
- MMLU-STEM
- OCW
- AGIEval
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> DeepSeekMath-RL 7B（GRPO 后）: MATH 51.7% pass@1, GSM8K 88.2% pass@1, CMATH 88.8% pass@1；配合 self-consistency (maj@64) 后 MATH 提升到 60.9%（论文 Table 5）。这是 7B 级别开源模型在 MATH 上首次突破 50%，接近 Gemini-Ultra / GPT-4 水平。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 该论文即是 GRPO 的首次提出,没有【vs GRPO】的概念。论文内部对比:GRPO 相对 SFT baseline (DeepSeekMath-Instruct) 的增益为 MATH +4.9% (46.8%→51.7%), GSM8K +5.3% (82.9%→88.2%), CMATH +4.2% (84.6%→88.8%)（论文 Table 5)。论文同时对比了 RFT / DPO / online RFT / PPO,结论是 GRPO 与 online RFT 和 PPO 效果相近,但显著更省内存。
- **baselines** _对比的 baseline 方法_:
- DeepSeekMath-Instruct (SFT)
- RFT (Rejection Finetuning)
- DPO
- online RFT
- PPO (with critic)
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 训练数据: GSM8K 和 MATH 的 CoT 格式 prompt 共约 144K 条；batch size 1024, max length 1024, G=64 采样/prompt；具体总 step 数和 token 数论文未明确报告。

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> none（主要目标不是稳定性而是内存效率）；GRPO 的核心动机是去除 critic 以削减显存,次要收益是组内归一化提供了更稳健的 baseline 估计。论文未声称解决 entropy collapse / length explosion / reward hacking 等稳定性问题,这些问题要到 DAPO、Dr. GRPO 等后续工作才被明确识别与修复。
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- 去 critic、用组内 mean-std 归一化做 baseline（核心贡献,ablation 显示显存和效果兼顾）
- KL 作为 loss 惩罚项 + k3 无偏估计器 (相比把 KL 加到 reward 更稳定)
- reward model 迭代训练 + 10% 历史 replay (防止 reward model 过时)
- outcome supervision 已足够强, process supervision 收益有限（论文同时给出两种变体）
- 120B tokens 数学预训练语料(Common Crawl 筛选 + fastText 二阶段迭代)是比 RL 算法本身更大的增益来源
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- process supervision 相对 outcome supervision 仅带来边际提升,不值得其 PRM 标注成本(论文 Section 5.2.2 讨论)
- iterative RL（反复更新 reward model）相对单次 RL 提升有限,主要在 in-distribution 上体现
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- outcome vs process supervision
- iterative RL vs single-round RL
- reward model vs 直接监督
- GRPO vs PPO vs RFT vs online RFT vs DPO 的横向对比（论文 Table 10）
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: partial；模型权重(DeepSeekMath-Base / Instruct / RL 7B)完全开源在 HuggingFace, 预训练语料筛选 pipeline 有详细说明但未完整放出, GRPO 的训练代码未独立开源(需参考社区实现如 TRL、OpenRLHF)。

### 📌 关键字段证据
- **advantage_computation**: DeepSeekMath paper Section 4.1.2, Equation for outcome supervision: Ã_i = (r_i - mean(r)) / std(r), applied uniformly to all tokens in sequence i
- **clip_strategy**: DeepSeekMath paper Section 4.1.2, PPO-style objective with clip(ratio, 1-ε, 1+ε), symmetric epsilon
- **kl_handling**: DeepSeekMath paper Section 4.1.2, KL added directly to loss with coefficient β=0.04, using unbiased estimator D_KL[π_θ||π_ref] = π_ref/π_θ - log(π_ref/π_θ) - 1 (Schulman k3)
- **sampling_strategy**: DeepSeekMath paper Section 4.2.2, training config: G=64 samples per prompt, max_length=1024, batch_size=1024
- **reward_source**: DeepSeekMath paper Section 5.2, outcome/process reward model trained following Wang et al. 2023b, with 10% historical replay during iterative training
- **headline_metric**: DeepSeekMath paper Table 5, DeepSeekMath-RL 7B: MATH 51.7% (maj@1), 60.9% (maj@64); GSM8K 88.2%; CMATH 88.8%
- **vs_grpo_delta**: DeepSeekMath paper Table 5, DeepSeekMath-Instruct → DeepSeekMath-RL: MATH 46.8→51.7 (+4.9), GSM8K 82.9→88.2 (+5.3), CMATH 84.6→88.8 (+4.2)
- **training_steps**: DeepSeekMath paper Section 5.2.2, learning rate 1e-6, batch 1024, KL β=0.04, G=64, max length 1024, training on ~144K GSM8K+MATH CoT prompts
- **critic_used**: DeepSeekMath paper Section 4.1.2, 'GRPO foregoes the critic model, instead estimating the baseline from group scores'

### 🔗 参考来源
- <https://arxiv.org/abs/2402.03300>
- <https://arxiv.org/pdf/2402.03300>
- <https://arxiv.org/html/2402.03300v3>
- <https://github.com/deepseek-ai/DeepSeek-Math>
- <https://huggingface.co/papers/2402.03300>
- <https://cameronrwolfe.substack.com/p/grpo>
- <https://www.oxen.ai/blog/how-deepseek-r1-grpo-and-previous-deepseek-models-work>

---

<a id="rloo-back-to-basics-revisiting-reinforce-sty"></a>
## Back to Basics: Revisiting REINFORCE-Style Optimization for Learning from Human Feedback in LLMs
**2024** · ACL 2024 (Long Papers) · Cohere / Cohere For AI

> 论证 PPO 中的诸多组件 (value function、GAE、clipping 等) 在 RLHF 场景下并非必要; 提出 RLOO (REINFORCE Leave-One-Out), 使用 k 个同 prompt 采样中去除当前样本的其余 k-1 个样本的平均 reward 作为无偏 baseline, 以极简的 REINFORCE-style 目标同时击败 PPO 与 DPO; 是后续 critic-free / group-based advantage (GRPO 等) 路线的历史起源文献。

### 📄 论文基本信息
- **title** _论文完整标题_: Back to Basics: Revisiting REINFORCE-Style Optimization for Learning from Human Feedback in LLMs
- **authors** _作者列表_:
- Arash Ahmadian
- Chris Cremer
- Matthias Gallé
- Marzieh Fadaee
- Julia Kreutzer
- Olivier Pietquin
- Ahmet Üstün
- Sara Hooker
- **year** _发表年份_: 2024
- **venue** _发表会议或期刊名称_: ACL 2024 (Long Papers)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_1
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2402.14740
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2402.14740
- **code_repo** _官方代码仓库链接_: https://huggingface.co/collections/vwxyzjn/rloo-ppov2-tl-dr-summarize-checkpoints-66679a3bfd95ddf66c97420d (TRL 官方实现与检查点)
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Cohere / Cohere For AI

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: critic-free (PPO 组件必要性重新审视 / RLOO 方法提出)
- **key_contribution** _核心贡献（1-3 句话）_:

> 论证 PPO 中的诸多组件 (value function、GAE、clipping 等) 在 RLHF 场景下并非必要; 提出 RLOO (REINFORCE Leave-One-Out), 使用 k 个同 prompt 采样中去除当前样本的其余 k-1 个样本的平均 reward 作为无偏 baseline, 以极简的 REINFORCE-style 目标同时击败 PPO 与 DPO; 是后续 critic-free / group-based advantage (GRPO 等) 路线的历史起源文献。
- **research_question** _论文试图回答的核心问题_: 在 RLHF 场景下, PPO 的哪些组件 (value function / GAE / clipping / token-level modeling) 是真正必需的? 是否可以用更简单的 REINFORCE-style 算法取得更好效果?
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: critic、advantage_normalization、loss_aggregation

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLHF
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> RLOO 将整条 completion 视为单个 action (sequence-level), 采用经典 REINFORCE 的 policy gradient ∇logπ(y|x) · (R-b)。关键创新在于 baseline b 的构造: 对同一 prompt 采样 k 个 completion, 第 i 个样本的 baseline 为其他 k-1 个样本 reward 的均值 (leave-one-out), 这是无偏且方差较低的估计。KL 惩罚作为 per-token reward 项加入到最终奖励中, 不再使用独立的 value network 与 GAE。相对 PPO, RLOO 去掉了 critic 与 clipping, 只保留 policy 与 reference 两个核心模型, vRAM 节省 50-70%, 在 Pythia 6.9B 上训练速度快约 3 倍。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: REINFORCE

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> REINFORCE leave-one-out baseline (sequence-level): 对同一 prompt 采样 k 个 completion, 第 i 个样本的 advantage = R_i − (1/(k−1)) · Σ_{j≠i} R_j。即以组内其他 k−1 个样本的平均 reward 作为 baseline, 无偏且方差较低。是 GRPO group-mean baseline 的直接前身 (GRPO 的 group-mean-std 可看作 RLOO 的 online 归一化变体)。
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: sequence-level (整条 completion 作为单个 action, 不使用 token-level importance ratio)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: none (论文明确指出 PPO clipping 在 RLHF 中平均触发率 < 5%, 因此移除; 属于 on-policy REINFORCE, 没有 importance ratio 与 clip 机制)
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-sequence-then-mean (整条 completion 作为单个 action, 一个序列一个 advantage 值, 对 batch 求平均)
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: KL in reward (将 per-token KL(π || π_ref) 作为 per-token reward 的一部分累加到最终 reward 中, 不使用独立的 KL penalty 项, 也不使用 critic 估计 KL)
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla group (每个 prompt 采 k 个 completion, 论文中测试 k=2 和 k=4; 不做 dynamic filtering)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (完全移除 value network, 仅保留 policy 与 reference 两个模型)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: outcome reward model (使用预训练好的二元偏好分类 RM, 对整条 completion 输出 scalar reward; TL;DR 与 HH 各自有对应 RM)
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (未使用显式 entropy bonus; KL 惩罚作为隐式正则)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Pythia-6.9B, Pythia-1B, LLaMA-7B (SFT 后的 checkpoint 作为初始策略)
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: TL;DR Summarize (Reddit 摘要, 116k 指令 / 93k 偏好对); Anthropic HH (Helpful & Harmless, 112k 对话偏好对)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> RLOO (k=4) vs baselines 的 GPT-4 win-rate (Table 1): TL;DR 77.9% vs PPO 67.6% vs DPO 66.6% vs RAFT 73.2%; HH-Pythia 43.7% vs PPO 29.2% vs DPO 39.0%; HH-Llama 64.1% vs PPO 32.0% vs DPO 61.9%。RLOO (k=2) 在 Pythia 6.9B 上也显著超过 PPO。
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 该论文早于 GRPO (DeepSeekMath 2024 年 2 月), 但其 leave-one-out baseline 是 GRPO group-mean baseline 的直接前身。相对 PPO: TL;DR +10.3pp, HH-Pythia +14.5pp, HH-Llama +32.1pp (Table 1); 相对 DPO: TL;DR +11.3pp, HH-Pythia +4.7pp, HH-Llama +2.2pp。训练效率: vRAM −50~70%, Pythia-6.9B 上 wall-clock 约 3× 加速 (HuggingFace TRL 复现报告)。
- **baselines** _对比的 baseline 方法_:
- PPO (含 value function 和 clipping)
- DPO (Direct Preference Optimization, offline)
- RAFT (Reward rAnked FineTuning, SFT-on-best-of-k)
- Vanilla REINFORCE (单样本, 无 leave-one-out baseline)
- Vanilla REINFORCE + moving-average baseline
- **training_steps** _总训练 step 数 / token 数 / sample 数_: TL;DR 约 1 epoch; HH 类似; 具体 step 数论文未单独列出, 但强调相比 PPO 收敛更快、wall-clock 更短
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: RLOO 相比 PPO 节省 50-70% vRAM (仅需 policy + reference + reward 3 个模型, 无 value network); Pythia-1B 上 2× 加速, Pythia-6.9B 上约 3× 加速 (HuggingFace TRL 复现报告)

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> off-policy divergence (通过 KL-in-reward 约束); variance reduction (通过 leave-one-out baseline 替代 critic 的 GAE 估计); 未观察到 entropy collapse / length explosion 等 GRPO 时代才出现的问题
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Leave-one-out baseline (RLOO, k=2/4): 相比 vanilla REINFORCE 显著降低方差, 击败 PPO
- 将整条 completion 作为单个 action (sequence-level), 而非 token-level
- KL 惩罚直接加入 per-token reward, 不独立建模
- 移除 value network: 参数无偏 baseline (leave-one-out) 足够
- 移除 clipping: PPO clipping 在 RLHF 中平均触发率 < 5%, 属冗余
- 使用高方差无偏估计 (λ=1.0) 优于 GAE 低 λ
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_: PPO 的 clipping 机制 (触发率 < 5%, 对 RLHF 帮助有限)、独立的 value network 与 GAE (高成本, 无显著收益)、token-level action 建模 (sequence-level 足够)、Vanilla REINFORCE without baseline (方差过大, 难收敛)
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- k 值选择 (k=2 vs k=4)
- baseline 类型 (leave-one-out vs moving average vs none)
- 是否使用 value function
- 是否使用 clipping
- GAE 的 λ 选择 (1.0 vs 低 λ)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes (TRL 官方实现已集成 RLOOTrainer, HuggingFace 提供 Pythia 1B/6.9B checkpoints; 论文代码遵循 Cohere For AI 开源协议)

### 📌 关键字段证据
- **authors**: arXiv 2402.14740 页面作者列表
- **key_contribution**: 论文 Abstract; Ahmadian et al. 2024 引言部分明确声明 PPO 的 motivational principles 在 RLHF 下不再关键
- **advantage_computation**: HuggingFace TRL 官方博客 putting_rl_back_in_rlhf_with_rloo 中给出 baseline = (rlhf_reward.sum(0) - rlhf_reward) / (rloo_k - 1) 的实现代码
- **headline_metric**: ACL 2024 Long Paper PDF Table 1: RLOO (k=4) TL;DR 77.9%, HH-Pythia 43.7%, HH-Llama 64.1%
- **vs_grpo_delta**: Table 1 计算: 77.9-67.6=10.3pp, 43.7-29.2=14.5pp, 64.1-32.0=32.1pp
- **compute_cost**: HuggingFace putting_rl_back_in_rlhf_with_rloo 博客: 50-70% vRAM 节省, 2-3× 速度提升
- **kl_handling**: HuggingFace TRL 代码: per_token_reward[-1] += score_from_rm, KL 作为 per-token reward 项
- **effective_tricks**: 论文 Ablation 章节: clipping 触发率 < 5%, 高方差无偏估计 (λ=1.0) 最佳
- **base_model**: 论文 Experimental Setup 章节: Pythia-1B/6.9B, LLaMA-7B
- **benchmark_suite**: 论文 Experimental Setup 章节: TL;DR Summarize (116k/93k), Anthropic HH (112k)

### 🔗 参考来源
- <https://arxiv.org/abs/2402.14740>
- <https://arxiv.org/html/2402.14740>
- <https://aclanthology.org/2024.acl-long.662/>
- <https://aclanthology.org/2024.acl-long.662.pdf>
- <https://huggingface.co/blog/putting_rl_back_in_rlhf_with_rloo>
- <https://huggingface.co/papers/2402.14740>

---

<a id="rto-dpo-meets-ppo-reinforced-token-optimiza"></a>
## DPO Meets PPO: Reinforced Token Optimization for RLHF
**2024** · ICML 2025 (Spotlight); arXiv 2404.18922 (v1 2024-04-29, v4 2025-05-21) · 北京大学 (Peking University) + Microsoft Research Asia + UIUC,以 Han Zhong、Liwei Wang (PKU) 与 Li Zhao、Jiang Bian (Microsoft) 为主导

> 首次把 RLHF 建模为 token-level MDP 而非 contextual bandit,理论证明 DPO 最优解隐式给出了 token-wise reward r_φ(s_t,a_t)=β·log(π_DPO(a_t|s_t)/π_ref(a_t|s_t));基于此提出 RTO,先用偏好数据跑 DPO 得到 token-level reward 函数,再用这一 dense reward 在 PPO 中做 token-level 优化,超越纯 DPO 和纯 PPO,并在 1/8 数据量即可达到 PPO 水平

### 📄 论文基本信息
- **title** _论文完整标题_: DPO Meets PPO: Reinforced Token Optimization for RLHF
- **authors** _作者列表_:
- Han Zhong
- Zikang Shan
- Guhao Feng
- Wei Xiong
- Xinle Cheng
- Li Zhao
- Di He
- Jiang Bian
- Liwei Wang
- **year** _发表年份_: 2024
- **venue** _发表会议或期刊名称_: ICML 2025 (Spotlight); arXiv 2404.18922 (v1 2024-04-29, v4 2025-05-21)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_1
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2404.18922
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2404.18922
- **code_repo** _官方代码仓库链接_: https://github.com/zkshan2002/RTO
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: 北京大学 (Peking University) + Microsoft Research Asia + UIUC,以 Han Zhong、Liwei Wang (PKU) 与 Li Zhao、Jiang Bian (Microsoft) 为主导

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: PPO 变体 (DPO+PPO 混合 loss) — 把 DPO 隐式 token-level reward 接入 PPO 做 token-level 优化,属于 RLHF 领域非 GRPO 族但与 token-level credit assignment 维度高度相关的工作
- **key_contribution** _核心贡献（1-3 句话）_:

> 首次把 RLHF 建模为 token-level MDP 而非 contextual bandit,理论证明 DPO 最优解隐式给出了 token-wise reward r_φ(s_t,a_t)=β·log(π_DPO(a_t|s_t)/π_ref(a_t|s_t));基于此提出 RTO,先用偏好数据跑 DPO 得到 token-level reward 函数,再用这一 dense reward 在 PPO 中做 token-level 优化,超越纯 DPO 和纯 PPO,并在 1/8 数据量即可达到 PPO 水平
- **research_question** _论文试图回答的核心问题_: 如何把 DPO 的离线偏好信号转化为 PPO 可用的 dense token-level reward 信号,从而同时享受 DPO 的稳定性和 PPO 的 on-policy 优化能力?RLHF 的正确粒度是 sentence-level bandit 还是 token-level MDP?
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design、advantage_normalization、loss_aggregation

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLHF (offline preference → online RL two-stage pipeline)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 方法分两阶段: (1) 在偏好数据上先训练 DPO 得到 π_DPO,理论证明 DPO 最优解等价于在 token-level MDP 下解 KL-正则化 MDP,其隐含的 token 级 reward 为 β·log(π_DPO/π_ref);(2) 把该 token-level reward r_RTO 作为 dense reward 信号代入 PPO,对 SFT 模型做 on-policy token-level RL。实际形式 (eq 4.6): r_RTO(s_t,a_t)=β₁·log(π_DPO/π_ref) - β₂·log(π/π_ref),第一项是 DPO 隐式 reward,第二项是逐 token KL 正则(β₂=dpo_reward_scale 推荐 0.05)。不再使用显式 outcome reward model,用 DPO 的 log-ratio 直接充当 process reward。算法上是对原版 PPO 的 reward 源替换: 把 sparse sentence-level reward 换成 dense token-level implicit reward
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: PPO with DPO-extracted token-level reward (不是 GRPO,但与 token-level credit assignment 这一维度高度相关)

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_: GAE with value function (标准 PPO 设置,保留 critic/value head;advantage 在 token 级计算,基于 dense 的 DPO implicit reward 而非 sparse 的 sequence reward)
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level (与 PPO 标准一致,每个 token 独立计算 π_θ(a_t|s_t)/π_old(a_t|s_t))
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: symmetric (标准 PPO clip,ε≈0.2,未对 clip 做改动,核心 novelty 在 reward 源而非 clipping) [uncertain: 论文未在正文列出具体 ε 值,但 Llama-3-8B 配置沿用 OpenRLHF 默认]
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean (PPO 标准设置,对每个 token 独立累加并取均值;由于 reward 本身是 token-level dense 的,信号自然分布在每个 token 上,无需 sequence-level 聚合)
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_:

> KL in reward (reward 本身就包含 KL 项: r_RTO = β₁·log(π_DPO/π_ref) - β₂·log(π/π_ref),第二项等价于 per-token KL 正则。论文不再在 PPO loss 外额外加 KL penalty,因为 KL 已经被嵌入 reward 定义) — 这是典型的 KL-in-reward shaping
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: vanilla online PPO rollout (从当前 π 在线采样,没有 dynamic sampling 过滤;数据规模实验显示 RTO 只需 1/8 数据就能匹配 PPO 全量数据的性能)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: yes (标准 PPO critic/value head,与原始 PPO 一致,MSE 回归 value target)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> implicit PRM (DPO-derived token-level implicit reward) — 这是论文最关键的贡献。不需要训练显式 reward model,而是利用 DPO 最优解的数学性质: r_φ(s_t,a_t)=β·log(π_DPO(a_t|s_t)/π_ref(a_t|s_t)),直接把 DPO 的 log-ratio 当 dense 的 process reward 用。这是最早把 DPO 隐式 reward 接入 online RL 的工作,与后续 PRIME (2502.01456) 的 online implicit PRM 是一个族的两种范式: RTO 是 offline implicit PRM (DPO 一次训好后冻结),PRIME 是 online implicit PRM (边 RL 边更新 PRM)
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (未显式使用 entropy 项,通过 KL-to-ref 隐式控制分布)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_:

> (1) 学术实验: Pythia-2.8B(最早版本, HH-RLHF 单轮对话);(2) 工程化版本 (GitHub 与 ICML 2025 final): Llama-3-8B (OpenRLHF/Llama-3-8b-sft-mixture 作为 SFT 起点), 在 UltraFeedback 上训练
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:

> AlpacaEval 2 (Length-Controlled Win Rate 与 Win Rate),Arena-Hard (Style-Controlled Win Rate 与 Win Rate),MT-Bench;早期 Pythia-2.8B 版本用 HH-RLHF + GPT-4 win rate + Oracle reward 评估 (非 math/code 基准,与 GRPO 系主要 AIME/MATH 基准不同)
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Llama-3-8B + UltraFeedback (GitHub README 披露): AlpacaEval 2 Length-Controlled Win Rate = 27.00, Win Rate = 22.45; Arena-Hard Style-Controlled = 20.3, Win Rate = 21.4。 Pythia-2.8B + HH-RLHF (Table 1): 对比 DPPO 的 Oracle Reward 胜率 61.1%、GPT-4 评估胜率 56%;对比 SFT 的 Oracle Reward 胜率 62.9%、GPT-4 胜率 61%
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 相对 PPO: AlpacaEval 2 提升 +7.5 分 (LC win rate), Arena-Hard 提升 +4.1 分 (paper 摘要及 ICML 2025 final 版明确数字);相对 DPO 也在多数 benchmark 上胜出。数据效率: 仅用 1/8 preference data 就能达到 PPO 全量数据的水平,且持续随数据量扩大而提升,而 PPO 早期饱和。注意: 论文不直接 report vs GRPO,因为发表时 GRPO (DeepSeek Math, 2402) 属同期工作,两者目标域也不同 (RTO 侧重开放对话 AlpacaEval / Arena-Hard,GRPO 侧重数学推理 AIME/MATH)
- **baselines** _对比的 baseline 方法_:
- SFT
- DPO
- PPO
- DPPO (PPO with DPO-derived sentence-level reward)
- R-DPO
- SimPO
- IPO [uncertain]
- KTO [uncertain]

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> sparse reward 导致的 credit assignment 困难 (传统 PPO 只在 sequence 末尾拿到 reward 信号,token 级 advantage 完全靠 GAE backpropagation 扩散,信号稀疏且噪声大);reward hacking (通过 KL-in-reward 与 DPO log-ratio 的 KL 对称性得到天然抑制);off-policy 的 DPO 与 on-policy 的 PPO 之间的数据分布错位 (DPO 用离线偏好,PPO 用在线采样,RTO 把 DPO 编码成 reward 之后再 on-policy rollout,绕过这一矛盾)
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- DPO-derived token-level implicit reward 替代 sparse outcome reward (最核心 trick,被后续 PRIME 等工作沿用)
- KL 项嵌入 reward 定义本身 (r 自带 -β₂·log(π/π_ref)),而不是在 loss 外单独加 KL penalty
- 两阶段 pipeline: DPO 只用于提取 reward,之后冻结;PPO 在此 reward 上 on-policy 学习
- 只需调一个新超参 β₁ (dpo_reward_scale,推荐 0.05),其余沿用 PPO 默认
- 数据缩放性: 1/8 preference data 即达 PPO 全量水平
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 纯 DPPO (PPO with DPO-derived sentence-level reward) 效果弱于 RTO — 证明必须把 DPO 的 log-ratio 下放到 token 级才有效,sentence 级聚合破坏了信号结构
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- reward source: 原始 outcome RM vs DPO-derived sentence level (DPPO) vs DPO-derived token level (RTO)
- reward scale β₁ 的选择
- data scaling: 1/8 → 1/4 → 1/2 → full 下的性能曲线
- base model 规模: Pythia-2.8B (学术版) vs Llama-3-8B (工程版)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> yes (GitHub https://github.com/zkshan2002/RTO 提供完整训练脚本,基于 OpenRLHF;模型权重使用公开 Llama-3-8b-sft-mixture,数据用公开 UltraFeedback;超参披露完整,只有 dpo_reward_scale=0.05 一个新超参)

### 📌 关键字段证据
- **title/authors/venue**: arxiv.org/abs/2404.18922 (ICML 2025 Spotlight)
- **key_contribution**: 论文 Abstract 与 Theorem 4.2 (token-wise reward 的 DPO 推导)
- **reward_source**: 论文 eq (4.6): r_RTO = β₁·log(π_DPO/π_ref) - β₂·log(π/π_ref)
- **headline_metric (Llama-3-8B)**: GitHub README https://github.com/zkshan2002/RTO 的 AlpacaEval 2 / Arena-Hard 分数表
- **headline_metric (Pythia-2.8B)**: 论文 Table 1 的 HH-RLHF Oracle Reward 与 GPT-4 胜率
- **vs_grpo_delta**: Abstract: 'outperforms PPO by 7.5 points on AlpacaEval 2 and by 4.1 points on Arena-Hard'; 'reaches PPO performance with 1/8 of the data'
- **base_model**: GitHub README 明确 Llama-3-8B-sft-mixture;论文正文早期实验用 Pythia-2.8B
- **code_repo**: GitHub zkshan2002/RTO README

### 🔗 参考来源
- <https://arxiv.org/abs/2404.18922>
- <https://arxiv.org/html/2404.18922v4>
- <https://arxiv.org/pdf/2404.18922>
- <https://ar5iv.labs.arxiv.org/html/2404.18922>
- <https://github.com/zkshan2002/RTO>
- <https://icml.cc/virtual/2025/poster/45726>
- <https://proceedings.mlr.press/v267/zhong25b.html>
- <https://huggingface.co/papers/2404.18922>
- <https://www.themoonlight.io/en/review/dpo-meets-ppo-reinforced-token-optimization-for-rlhf>

---

<a id="omegaprm-improve-mathematical-reasoning-in-langua"></a>
## Improve Mathematical Reasoning in Language Models by Automated Process Supervision (OmegaPRM)
**2024** · arXiv 预印本 2024-06（Google DeepMind / Google Research），v2 更新于 2024-12 · Google DeepMind / Google Research（Liangchen Luo 第一作者；Abhinav Rastogi 等资深作者；Gemini 系列模型作为训练对象）

> 提出 OmegaPRM：一种基于 divide-and-conquer MCTS 的自动 process supervision 数据收集算法。核心创新有三：(1) 用二分搜索在 CoT 上快速定位第一个错误 step，把原本 O(kM) 的 per-step MC rollout 成本降为 O(k log M)；(2) 用 MCTS 树结构在多次 error-finding 迭代之间复用 rollout，自然平衡正负样本；(3) 无需任何人工标注，自动收集 1.5M 规模的 process supervision 数据，用于训练 PRM。把 fine-tuned Gemini Pro 在 MATH500 上从 51% 提升到 69.4%（weighted majority voting + PRM），并且在 Gemma2 27B 上也证明通用性（MATH500 42.3% → 58.2%，GSM8K 74.0% → 92.2%）。OmegaPRM PRM 的质量显著超越 PRM800K (人工) 和 Math-Shepherd (per-step MC) 训练的 PRM。

### 📄 论文基本信息
- **title** _论文完整标题_: Improve Mathematical Reasoning in Language Models by Automated Process Supervision (OmegaPRM)
- **authors** _作者列表_:
- Liangchen Luo
- Yinxiao Liu
- Rosanne Liu
- Samrat Phatale
- Harsh Lara
- Yunxuan Li
- Lei Shu
- Yun Zhu
- Lei Meng
- Jiao Sun
- Abhinav Rastogi
- **year** _发表年份_: 2024
- **venue** _发表会议或期刊名称_: arXiv 预印本 2024-06（Google DeepMind / Google Research），v2 更新于 2024-12
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_4
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2406.06592
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2406.06592
- **code_repo** _官方代码仓库链接_: 无官方代码发布；社区非官方实现 https://github.com/sanowl/OmegaPRM（标记为 'test implementation for educational purposes'）
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Google DeepMind / Google Research（Liangchen Luo 第一作者；Abhinav Rastogi 等资深作者；Gemini 系列模型作为训练对象）

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: 系统/框架——自动化 PRM 数据标注 pipeline（不是 RL 算法本身，是为 RLHF/rerank 生成高质量 process supervision 的数据生成方法；输出 PRM 用于 Best-of-N / weighted majority voting 推理）
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 OmegaPRM：一种基于 divide-and-conquer MCTS 的自动 process supervision 数据收集算法。核心创新有三：(1) 用二分搜索在 CoT 上快速定位第一个错误 step，把原本 O(kM) 的 per-step MC rollout 成本降为 O(k log M)；(2) 用 MCTS 树结构在多次 error-finding 迭代之间复用 rollout，自然平衡正负样本；(3) 无需任何人工标注，自动收集 1.5M 规模的 process supervision 数据，用于训练 PRM。把 fine-tuned Gemini Pro 在 MATH500 上从 51% 提升到 69.4%（weighted majority voting + PRM），并且在 Gemma2 27B 上也证明通用性（MATH500 42.3% → 58.2%，GSM8K 74.0% → 92.2%）。OmegaPRM PRM 的质量显著超越 PRM800K (人工) 和 Math-Shepherd (per-step MC) 训练的 PRM。
- **research_question** _论文试图回答的核心问题_:

> 在缺乏人工 process annotation 的前提下，能否以低成本、高质量地大规模收集 chain-of-thought 步骤级标注以训练 PRM？Math-Shepherd 式的 per-step MC rollout 成本过高，PRM800K 式的人工标注难以扩展——能否用 MCTS + 二分搜索在保留 PRM800K 质量的同时获得 Math-Shepherd 的自动化优势？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_:

> SFT+RL（准确地说是 SFT 加 reward-guided inference）——先在自动收集的 1.5M process annotation 上 fine-tune PRM；policy model（Gemini Pro 或 Gemma2）保持不变（已 SFT），在推理时用 PRM 做 weighted majority voting / rerank。不是 online RL，不更新 policy
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> OmegaPRM 由数据收集（MCTS + 二分搜索）、PRM 训练（point-wise cross-entropy on soft MC labels）、推理时使用（weighted majority voting）三阶段组成。(1) 数据收集——对每道题，policy 先 sample k 条 solution；每条 solution 用二分搜索定位第一个错误 step：在 CoT 的 midpoint 做 rollout，若至少有一次 rollout 能到正确答案（MC(s)>0）则错误在后半；若全部失败（MC(s)=0）则错误在前半，递归二分直到定位到 single step，从而把原本需要 O(kM) 次 rollout 的 per-step Math-Shepherd 降到 O(k log M)。(2) MCTS 树结构把每个问题的二分搜索组织成一棵 state-action tree：每个 state 保存 (question, prefix solution)，rollout 统计 N(s) (访问次数)、MC(s) (MC 估计值)、Q(s,r)=α^(1-MC(s))·β^(len(r)/L) (value，α、β ∈ (0,1))——Q 值偏向奖励'看起来正确但 rollout 失败'的高不确定 state，鼓励探索；selection 用 PUCT: (s,r) = argmax [Q(s,r) + U(s)]；search limit 设为 100 次/题。(3) 所有经过的 state 带着它们的 MC(s) 值构成 1.5M 的 process annotation 数据集，step 的切分不受硬规则限制（任意 token 子序列都可作为 step）。(4) PRM 训练用 point-wise 交叉熵 ℒ = Σ ŷ_i log y_i + (1-ŷ_i) log(1-y_i)，ŷ_i = MC(s_i) 为 soft label，作者对比了 soft label (70.1%) / hard label (63.3%) / pairwise Bradley-Terry (64.2%) 三种训练目标，soft label 最优。(5) 推理时用 weighted self-consistency（weighted majority voting，把 PRM 给出的 step-wise 分数聚合成 solution-level weight）对 k=64 条 sampled solution 做加权多数投票，取最终答案。(6) policy 与 PRM 同 backbone（fine-tuned Gemini Pro 或 Gemma2 27B），PRM 训练数据来自 12K 个 MATH 训练问题的 1.5M process annotation。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: other——Best-of-N / weighted majority voting + PRM rerank，不继承 RL 算法。OmegaPRM 本身是 PRM 数据生成 + 训练 pipeline，不直接做 policy optimization

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> 不适用——OmegaPRM 只做 PRM 数据收集 + PRM 训练 + 推理期 rerank，没有 policy optimization 阶段，因此没有 advantage function。严格来说 MCTS 里的 Q(s,r) = α^(1-MC(s))·β^(len(r)/L) 是 data collection 的 exploration score，与 RL advantage 无关
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: 不适用——不做 policy update，没有 importance sampling
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: none——不做 policy update
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-step pointwise BCE——PRM 训练用 point-wise 交叉熵 ℒ_pointwise = Σ [ŷ_i log y_i + (1-ŷ_i)log(1-y_i)]，ŷ_i = MC(s_i) (soft label)，per step 独立计算
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: no KL——不做 policy update；PRM 训练纯监督
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> vanilla group sampling——每题 sample k 条 solution（每条完整 CoT），用 MCTS 在每条 solution 上进行二分搜索定位错误。search limit = 100 iterations/题，总数据集 1.5M process annotation from 12K MATH training questions
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no——不用 value network。PRM 本身可以看作 step-level 的 reward predictor，但它只用于推理期 rerank，不参与 RL 训练
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> MCTS-derived process reward (soft MC label 训练的 PRM)——reward 来自 PRM 对 CoT 每个 step 给出的 0-1 分数，而该 PRM 由 MCTS 自动收集的 process supervision 数据训练得到，本质是'下一步能到正确答案的概率'的估计。最终用于 weighted majority voting，不是 rule-based outcome reward
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none——不做 policy update

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_:

> Fine-tuned Gemini Pro（指令化的 Gemini Pro，已在数学数据上 distill 自 Gemini Ultra，MATH500 base 51%），以及 pretrained Gemma2 27B（MATH500 base 42.3%）。PRM 与 policy 共享 backbone，policy 冻结不更新，PRM 用 OmegaPRM 收集的 1.5M 数据做 fine-tune
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: MATH500（MATH benchmark 的 500 题子集）+ GSM8K，两个数学推理 benchmark。没有竞赛级（AIME/AMC/Olympiad）报告
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Fine-tuned Gemini Pro 在 MATH500 上 pass@1 / weighted majority voting @ 64 samples: 51% → 69.4% (+18.4 点，相对 36% 提升)；GSM8K: 86.4% → 93.6% (+7.2 点)。Pretrained Gemma2 27B: MATH500 42.3% → 58.2% (+15.9 点)；GSM8K 74.0% → 92.2% (+18.2 点)。所有数值均为 PRM-weighted self-consistency @ k=64 推理策略
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 不适用于 GRPO 直接对比（不是 RL 算法）。但作为 PRM 数据集 quality 对比：在同一 policy（Gemini Pro）+ 同一 weighted majority voting 推理设置下，用 OmegaPRM 数据训练的 PRM 在 MATH500 上超越 PRM800K (人工) 和 Math-Shepherd (per-step MC) 训练的 PRM。Math-Shepherd 约 67.2%，OmegaPRM 达 69.4%（相对 +2.2 点 [uncertain: 具体数值需再对核]）。效率上 OmegaPRM 的 O(k log M) 显著优于 Math-Shepherd 的 O(kM)：同等计算预算下 OmegaPRM 可收集 1.5M annotation vs brute-force 约 200K annotation（约 7.5× 效率）
- **baselines** _对比的 baseline 方法_:
- Majority voting @ 64 samples（无 PRM，纯 self-consistency）
- ORM（outcome reward model）+ weighted majority voting
- PRM800K-trained PRM + weighted majority voting（人工标注数据）
- Math-Shepherd-trained PRM + weighted majority voting（per-step MC 数据）
- MiPS-trained PRM + weighted majority voting

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> none（不是 RL 训练，没有稳定性问题）——但解决了'人工 process annotation 成本高'（PRM800K）与'自动 per-step MC 标注成本高'（Math-Shepherd）之间的 trade-off；间接缓解了 PRM reward hacking 的一个前置问题：低质量 PRM 会放大 policy 的系统性错误
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- Divide-and-conquer 二分搜索定位第一个错误 step，把 per-step O(kM) rollout 降为 O(k log M)，效率约 7.5×
- MCTS 树结构在多次 error-finding 迭代之间复用 rollout，平衡正负样本
- Q(s,r) = α^(1-MC(s)) · β^(len(r)/L) 的 UCT 变体——α 偏向低 MC 的 state（高不确定区域），β 偏向短 rollout（降低 bias），α、β ∈ (0,1) 超参
- 用 soft label（ŷ=MC(s)）代替 hard label 训练 PRM：70.1% vs 63.3% (MATH500 rerank accuracy)
- point-wise BCE 损失优于 Bradley-Terry pairwise 损失（70.1% vs 64.2%）
- 基于 MC(s) 的二分搜索 decision rule: cm=0 则 error 在前半，cm>0 则在后半
- step 切分灵活化（任意 token 子序列都是合法 step），摆脱规则式分步对 PRM 训练的限制
- search limit = 100/题 作为 budget 上限；只在 0 < MC(s) < 1 的 state 上继续 MCTS 探索（确定性 state 无信息量）
- 推理期用 weighted self-consistency @ k=64 替代普通 majority voting，PRM 分数作为 solution 权重
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- Hard label（1[MC>0]）训练：63.3% vs soft label 70.1%（Table 1）——把 soft MC score 丢弃变成 binary 会显著损失信息
- Bradley-Terry pairwise 损失：64.2% vs pointwise BCE 70.1%（Table 1）——对于 PRM 这种 step-level scoring 任务，pointwise 比 pairwise 更优
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- PRM 训练目标：soft label / hard label / pairwise Bradley-Terry 三种（Table 1）
- Policy model: Gemini Pro (instruction-tuned) vs Gemma2 27B (pretrained) 两种 backbone
- PRM 数据集: OmegaPRM vs PRM800K (人工) vs Math-Shepherd (per-step MC) vs MiPS（Figure 3）
- Step 切分分布比较：step 数量分布、step 长度（tokens）分布（Figures 4-5）
- 随 sample 数 k 变化的 PRM 优势稳定性——作者声明'as the number of samples increases, the performance of other PRMs gradually converges to majority vote. In contrast, our PRM model continues to demonstrate a clear margin of accuracy'
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_:

> no——无官方代码/权重/数据发布。社区有非官方 educational 实现 sanowl/OmegaPRM，但不是作者发布。1.5M process annotation 数据集未公开；Gemini Pro 作为 closed-source 基座模型使得完整复现对外部研究者几乎不可行。Gemma2 27B 部分可由社区重建
- **follow_up_citation_count** _被后续 GRPO 变体论文引用的次数（relative impact indicator）_:

> 作为 2024 年 automated PRM data collection 的代表方法，被 PRIME (Shanghai AI Lab/Tsinghua)、rStar-Math (MSRA)、Qwen2.5-Math-PRM (Qwen Team)、ProcessBench (Qwen Team) 等后续 PRM 工作广泛引用；Qwen2.5-Math-PRM 在其评测表中直接把 OmegaPRM 的 7B 变体（OmegaPRM-7B）作为对比基线列出 [uncertain: 具体引用总数需 Semantic Scholar 查询]

### 📌 关键字段证据
- **key_contribution**: arXiv 2406.06592 Abstract + Section 3：divide-and-conquer MCTS + 二分搜索 + 1.5M annotation + Gemini Pro MATH500 51%→69.4%
- **method_summary**: arXiv 2406.06592 Section 3.1 (MCTS tree)、Section 3.2 (binary search)、Section 3.3 (training objective)，Algorithm 伪代码
- **advantage_computation**: Section 3.1 MCTS Q-value: Q(s,r) = α^(1-MC(s)) · β^(len(r)/L)，注意这是 exploration score，非 RL advantage
- **sampling_strategy**: arXiv 2406.06592 实验 setup：12K MATH questions × search_limit=100 → 1.5M annotations
- **headline_metric**: arXiv 2406.06592 Figure 3 / Table: Gemini Pro MATH500 51%→69.4%，GSM8K 86.4%→93.6%；Gemma2 27B MATH500 42.3%→58.2%，GSM8K 74.0%→92.2%
- **base_model**: Section 4 / 实验 setup：fine-tuned Gemini Pro (已从 Gemini Ultra distill) 和 pretrained Gemma2 27B
- **effective_tricks**: Table 1 (training objective ablation)：soft 70.1% / hard 63.3% / pairwise 64.2%
- **benchmark_suite**: Section 4 MATH500 + GSM8K 为主评测
- **reward_source**: Section 3.3 point-wise BCE + soft label from MCTS-derived MC(s)
- **vs_grpo_delta**: Figure 3 PRM 数据集对比 (PRM800K / Math-Shepherd / MiPS / OmegaPRM)；efficiency claim 来自 emergentmind 二手汇总: O(k log M) vs O(kM) 约 7.5× 数据效率
- **reproducibility**: arXiv 2406.06592 无 'code available' 声明；github.com/sanowl/OmegaPRM 是非官方第三方实现，自述为 'test implementation for educational purposes'

### 🔗 参考来源
- <https://arxiv.org/abs/2406.06592>
- <https://arxiv.org/html/2406.06592v2>
- <https://www.emergentmind.com/papers/2406.06592>
- <https://arxiv.org/html/2503.22233>
- <https://huggingface.co/papers/2501.07301>
- <https://github.com/sanowl/OmegaPRM>

---

<a id="vineppo-vineppo-unlocking-rl-potential-for-llm"></a>
## VinePPO: Unlocking RL Potential For LLM Reasoning Through Refined Credit Assignment
**2024** · ICML 2025 (arXiv 预印本 2024-10) · McGill University / Mila / Microsoft Research（McGill-NLP，Amirhossein Kazemnejad 主导，Nicolas Le Roux 通讯）

> 系统实证 PPO 中 value network 在多步推理任务上的信用分配能力显著弱，甚至与随机 baseline 接近（在识别正确 vs 错误 reasoning step 上表现近 chance level）。提出 VinePPO——利用语言环境可重置 (resettable) 的独特性质，对每个 reasoning step 做 K 条 MC rollout 并平均 return 作为无偏 value 估计，完全替代 critic 网络。在 RhoMath-1.1B 和 DeepSeekMath-7B 上，VinePPO 在 MATH/GSM8K 上 peak test accuracy 一致高于 PPO、RestEM、DPO-Positive、RLOO 等 baseline，且达到 PPO peak 所需梯度步数至多 9× 更少、wall-clock 时间至多 3.0× 更短。

### 📄 论文基本信息
- **title** _论文完整标题_: VinePPO: Unlocking RL Potential For LLM Reasoning Through Refined Credit Assignment
- **authors** _作者列表_:
- Amirhossein Kazemnejad
- Milad Aghajohari
- Eva Portelance
- Alessandro Sordoni
- Siva Reddy
- Aaron Courville
- Nicolas Le Roux
- **year** _发表年份_: 2024
- **venue** _发表会议或期刊名称_: ICML 2025 (arXiv 预印本 2024-10)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_1
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2410.01679
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2410.01679
- **code_repo** _官方代码仓库链接_: https://github.com/McGill-NLP/VinePPO
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: McGill University / Mila / Microsoft Research（McGill-NLP，Amirhossein Kazemnejad 主导，Nicolas Le Roux 通讯）

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: PPO 变体 / critic-free（用 MC 估计替代 value network，非 group-relative 路线）
- **key_contribution** _核心贡献（1-3 句话）_:

> 系统实证 PPO 中 value network 在多步推理任务上的信用分配能力显著弱，甚至与随机 baseline 接近（在识别正确 vs 错误 reasoning step 上表现近 chance level）。提出 VinePPO——利用语言环境可重置 (resettable) 的独特性质，对每个 reasoning step 做 K 条 MC rollout 并平均 return 作为无偏 value 估计，完全替代 critic 网络。在 RhoMath-1.1B 和 DeepSeekMath-7B 上，VinePPO 在 MATH/GSM8K 上 peak test accuracy 一致高于 PPO、RestEM、DPO-Positive、RLOO 等 baseline，且达到 PPO peak 所需梯度步数至多 9× 更少、wall-clock 时间至多 3.0× 更短。
- **research_question** _论文试图回答的核心问题_: PPO 的 value network 真的能为 LLM 多步推理提供有效的 step 级信用分配吗？若 value network 其实做不到更好于随机，那么只要把 value 替换成更准的估计，PPO 能否解锁被低估的 RL 潜力？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: critic、advantage_normalization、infra

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: SFT+RL（先在 GSM8K/MATH 训练集做 SFT，再进入 RL 阶段；任务为 RLVR 的数学推理）
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> VinePPO 保留 PPO 的 clip surrogate loss 与 per-token 重要性比框架，但把 GAE+value network 的 advantage 估计换为 Monte-Carlo Vine 估计：对生成轨迹按 reasoning step 切分（按换行或解题步骤边界分组），在每个 step 起始状态 s_t 利用语言环境可重置特性直接 re-feed partial context，并从当前 policy π_θ 采 K 条独立 rollout（默认 K=9），用平均终端 reward 作为 V̂_MC(s_t) = (1/K) Σ R(η_k)。Advantage 写为 Â(s_t, a_t) = V̂_MC(s_{t+1}) − V̂_MC(s_t)，并共享到该 reasoning step 内所有 token。训练完全不使用 value/critic 网络，因此省掉 ~N 参数的 critic 及其优化开销；KL 以 per-token KL penalty 形式出现在目标函数中（β·KL[π_θ‖π_ref]）；reward 为终端二值正确性奖励（1/0）。PPO 的其他组件（per-token ratio clipping ε=0.2、per-token loss 平均、on-policy sampling）均不变。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: PPO（Vine 版 — 用 MC rollout 替代 value network，保留 clip surrogate loss）

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> MC with vine——对 reasoning step 起点 s_t 从当前策略 π_θ 独立采样 K=9 条 auxiliary rollout，V̂_MC(s_t) = (1/K) Σ_{k=1..K} R(η_k)；Â = V̂_MC(s_{t+1}) − V̂_MC(s_t)，同一 reasoning step 内 token 共享同一 advantage。不使用 group mean-std 归一化，也不使用 GAE+value
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: token-level（沿用 PPO 的 per-token importance ratio，同 step 内 token 共享 advantage 但 ratio 独立计算）
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: per-token mean——沿用 PPO 的 token-level loss 平均；advantage 在 reasoning step 内共享后仍按 token 聚合
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: per-token KL penalty（在目标中作为 β·KL[π_θ‖π_ref] 的 penalty 项出现，β 为 PPO 标准 KL 系数） [uncertain:β 具体数值需查 configs]
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> vanilla group on-policy + MC re-simulation——主 rollout 为 vanilla on-policy group 采样；为估计每个 reasoning step 的 value，额外从中间状态做 K=9 条独立 MC rollout（利用 language env 可重置特性 reset 到任意 partial context）
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (replaced by MC vine estimates)——完全不使用 value/critic 网络，节省相当于 policy 大小的额外参数以及 critic 训练开销
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: rule-based verifiable——二值终端奖励 R ∈ {0,1}，仅评估最终答案与 ground truth 是否匹配（binary task reward）

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: RhoMath-1.1B（SFT 于 GSM8K/MATH 子集）与 DeepSeekMath-7B（SFT 于 GSM8K/MATH 子集）两条模型家族；每个家族的 GSM8K 和 MATH 有独立 SFT checkpoint
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:

> 数学推理：MATH、GSM8K。评测指标为 test pass@1（peak accuracy across training）。Ablation 还包括 action identification（value network 区分正确 vs 错误 step 的准确率）、value prediction MSE、K ∈ {1,3,9} 的 scaling 曲线
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> RhoMath-1.1B: PPO MATH ~23% vs VinePPO ~28%；PPO GSM8K ~73% vs VinePPO ~76%。DeepSeekMath-7B: PPO MATH ~40% vs VinePPO ~46%；PPO GSM8K ~88% vs VinePPO ~90%（数值来自 Figure 4 / README 摘要，论文无单一总表 Table 1，具体百分数以 paper Figure 4 为准） [uncertain:精确到小数点后两位数值需以 paper Figure 4 标注为准]
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 相对 PPO：MATH +3~6 点 pass@1、GSM8K +2~3 点 pass@1；达 PPO peak 所需梯度步 RhoMath-1.1B 上 9× 更少、DeepSeekMath-7B 上 2.8× 更少；wall-clock 达 PPO peak RhoMath-1.1B 上 3.0× 更快、DeepSeekMath-7B 上 1.51× 更快。相对 GRPO/RLOO 等 critic-free baseline 也一致更高（Figure 4）。paper 主打对比 PPO 而非 DeepSeekMath-GRPO [uncertain:VinePPO 发表早于 DeepSeek-R1，未与 DeepSeek-R1 GRPO 直接比]
- **baselines** _对比的 baseline 方法_:
- PPO（带 value network）
- DPO-Positive
- RestEM
- RLOO（作为 critic-free baseline）
- GRPO（Figure 4 中列出）
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 训练到 PPO peak 的步数 RhoMath-1.1B 比 PPO 少 ~9×、DeepSeekMath-7B 比 PPO 少 ~2.8×（具体绝对步数以 paper Figure 4 / configs Jsonnet 为准）[uncertain:绝对数值]
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: RhoMath-1.1B 在 4×A100-80G 上训练；DeepSeekMath-7B 在 8×H100-80G 上训练。推理吞吐 ~40K tok/sec（7B 模型，8×H100）。总 GPU-hour 未列具体数字 [uncertain:具体 GPU-hour]

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> off-policy divergence / value bias——核心问题是 PPO value network 对 long-horizon reasoning 的 step-level value 学不好（action identification 近随机），导致 advantage estimate 有偏，梯度方向噪声大、收敛慢。VinePPO 用 on-policy 的 MC rollout 提供无偏 value estimate，从而把梯度更新变得更有效 (higher test accuracy per step)。不针对 entropy collapse / length explosion / reward hacking
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- 用 K=9 条 on-policy Monte-Carlo rollout 估计每个 reasoning step 的 value V̂_MC(s_t)（默认设置，K↑ 一致提升效果）
- 按 reasoning step（换行/解题步骤边界）对 token 分组，同组共享单一 advantage，压缩 MC 估计成本 9×
- 利用 language environment 可重置特性直接 re-feed partial context 到 intermediate state，使 MC rollout 成本近似于额外生成一段序列，而非 generic RL 意义下的 environment simulation
- 完全丢掉 value/critic 网络，节省相当于 policy 大小的参数与优化开销，同时消除 value bias
- 保留 PPO 的 clip surrogate loss 与 per-token KL penalty 以保持与 PPO 的同构，便于直接替换 value network 分量而不需重写整个训练栈
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- PPO 默认的 value network 在多步推理的 step-level credit assignment 上被论文明确判定为无效——action identification 实验显示 PPO value network 在训练期间仅略高于随机 chance level，远不足以支撑精确 advantage 估计
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- MC 样本数 K ∈ {1, 3, 9}（Figure 7）
- Value network 估计质量 vs 随机 baseline（action identification task）
- Test accuracy vs 训练 step / wall-clock 曲线对比 PPO / DPO / RestEM / RLOO / GRPO（Figure 4）
- 跨模型规模 scaling (RhoMath-1.1B vs DeepSeekMath-7B)
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes（全栈开源：代码 McGill-NLP/VinePPO、SFT checkpoint 于 HuggingFace、configs 为 Jsonnet，已被 VAPO/PRIME 等后续工作引用为对比对象）
- **follow_up_citation_count** _被后续 GRPO 变体论文引用的次数（relative impact indicator）_: 被 VAPO (2504.05118)、PRIME (2502.01456)、DAPO 等后续 GRPO/PPO 变体论文直接引用为 critic-free / MC-based 路线的代表 [uncertain:具体 citation 计数]

### 📌 关键字段证据
- **advantage_computation**: arXiv 2410.01679 Section 4 + Figure 4，V̂_MC 公式见 Section 4；K=9 默认值见 Section 5
- **critic_used**: arXiv 2410.01679 Abstract + Section 3：'without relying on a separate critic'，用 MC-based unbiased estimates 替代
- **headline_metric**: arXiv 2410.01679 Figure 4 (RhoMath-1.1B / DeepSeekMath-7B 在 MATH 与 GSM8K 上对 PPO/VinePPO 的 peak test accuracy 对比)；数值为从 Figure 读取的近似值
- **vs_grpo_delta**: arXiv 2410.01679 Abstract + README：'RhoMath 1.1B and DeepSeekMath 7B require about 3.0x and 1.51x less time and 9x and 2.8x fewer steps compared to PPO'
- **reward_source**: arXiv 2410.01679 Section 5：'We adopt a binary task reward ℛ that evaluates final answer correctness against ground truth'
- **stability_issue_addressed**: arXiv 2410.01679 Section 7 + 摘要：'value network performs near chance levels for most of the training'
- **effective_tricks**: arXiv 2410.01679 Section 4 (reasoning step 分组) + Section 5 (K=9 ablation) + McGill-NLP/VinePPO src/treetune/episode_generators/math_episode_generator_with_mc_advantages.py
- **base_model**: McGill-NLP/VinePPO README：'DeepSeekMath 7B (with SFT variants for GSM8K and MATH), RhoMath 1.1B (with SFT variants for GSM8K and MATH)'
- **compute_cost**: McGill-NLP/VinePPO README：'Rho models: 4x A100 80GB GPUs, DeepSeek models: 8x H100 80GB GPUs'
- **reproducibility**: McGill-NLP/VinePPO 完整 repo 含代码、configs (Jsonnet)、SFT checkpoint 于 HuggingFace

### 🔗 参考来源
- <https://arxiv.org/abs/2410.01679>
- <https://arxiv.org/html/2410.01679v2>
- <https://github.com/McGill-NLP/VinePPO>
- <https://github.com/McGill-NLP/VinePPO/blob/main/README.md>
- <https://icml.cc/virtual/2025/poster/45526>
- <https://proceedings.mlr.press/v267/kazemnejad25a.html>
- <https://openreview.net/forum?id=Myx2kJFzAn>
- <https://www.semanticscholar.org/paper/5652ec62eb6aee72e09f6c38704b3187972a0589>
- <https://www.themoonlight.io/en/review/vineppo-unlocking-rl-potential-for-llm-reasoning-through-refined-credit-assignment>

---

<a id="ma-rlhf-ma-rlhf-reinforcement-learning-from-hum"></a>
## MA-RLHF: Reinforcement Learning from Human Feedback with Macro Actions
**2024** · ICLR 2025 (accepted as conference paper); arXiv 2410.02743 (v1 2024-10-03, v2 2025-02-14) · Baidu Inc. (ERNIE Research / NLP team), Chai 与 Sun 并列一作, Sun 为在 Baidu 实习期间完成

> 把 RLHF 的 action 粒度从单 token 提升到 macro action (token 块),形成 Semi-MDP 框架: 每个 macro action 作为一次决策,使 reward 到 action 的时间距离显著缩短,缓解 token-level 长序列 credit assignment 的方差放大问题。在 summarization / dialogue / QA / code 四类任务上一致超过 vanilla RLHF,并且训练速度快 1.7-2 倍,不增加推理开销

### 📄 论文基本信息
- **title** _论文完整标题_: MA-RLHF: Reinforcement Learning from Human Feedback with Macro Actions
- **authors** _作者列表_:
- Yekun Chai
- Haoran Sun
- Huang Fang
- Shuohuan Wang
- Yu Sun
- Hua Wu
- **year** _发表年份_: 2024
- **venue** _发表会议或期刊名称_: ICLR 2025 (accepted as conference paper); arXiv 2410.02743 (v1 2024-10-03, v2 2025-02-14)
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_1
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2410.02743
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2410.02743
- **code_repo** _官方代码仓库链接_: https://github.com/ernie-research/MA-RLHF
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: Baidu Inc. (ERNIE Research / NLP team), Chai 与 Sun 并列一作, Sun 为在 Baidu 实习期间完成

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_:

> PPO 变体 (temporal abstraction / macro-action granularity) — 通过 Semi-MDP 粒度改变 PPO 的 action 单位,不是 GRPO 家族但针对 token-level credit assignment 维度提出 token-level 与 sequence-level 之间的第三种粒度
- **key_contribution** _核心贡献（1-3 句话）_:

> 把 RLHF 的 action 粒度从单 token 提升到 macro action (token 块),形成 Semi-MDP 框架: 每个 macro action 作为一次决策,使 reward 到 action 的时间距离显著缩短,缓解 token-level 长序列 credit assignment 的方差放大问题。在 summarization / dialogue / QA / code 四类任务上一致超过 vanilla RLHF,并且训练速度快 1.7-2 倍,不增加推理开销
- **research_question** _论文试图回答的核心问题_:

> token-level PPO 在 RLHF 中受长距离 credit assignment 之苦,gradient 方差大且收敛慢;能否用 macro action (token 块) 作为中间粒度,在保留细粒度信用分配的同时降低 episode 有效长度?哪种 segmentation 方法 (n-gram / perplexity / parsing) 效果最好?
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: loss_aggregation、advantage_normalization、sampling

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: RLHF (标准 SFT → Reward Model → PPO 三段式,与 MA 改动只在 PPO 阶段)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 方法在 Semi-MDP 框架下工作: state s_τ={s_0,a_0,...,a_{t_τ-1}},macro action ω_τ={a_{t_τ},a_{t_τ+1},...,a_{t_{τ+1}-1}} 是一段连续 tokens。Macro advantage A^π(s_τ,ω_τ)=Q^π(s_τ,ω_τ)-V^π(s_τ),macro reward R_τ=Σ ρ^i r_{t_τ+i} (ρ=1)。重要性比在 macro action 级聚合: π_θ(ω_τ|s_τ)/π_θ_old(ω_τ|s_τ)=Π_t π_θ(a_t|a_<t)/π_θ_old(a_t|a_<t) (即 macro 内每 token 概率的连乘)。MA-PPO loss: E_τ[min(ratio·Â_τ, clip(ratio,1-ε,1+ε)·Â_τ)],clipping 发生在 macro action 粒度。核心 trick 是 segmentation: 提供 n-gram (固定长度 n∈{3,5,10,∞})、perplexity-based (PBS: 加入 token 使 ppl 上升即终止)、parsing-based (constituency parser DFS,每非终端节点阈值 C=5) 三种 segmenter。与 GSPO (sequence-level) 和 DAPO (token-level clip-higher) 构成 granularity 光谱的完整三点 (sequence / macro / token)
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: PPO (standard three-stage RLHF) — 不是 GRPO 家族,但与 GRPO 里的 token/sequence level 争议高度相关,属于 RLHF 粒度维度的中间方案

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> GAE with value function on macro-action Semi-MDP (critic 估计 V^π(s_τ),Â_τ 通过 macro-action level GAE 得到。这是 group-relative 之外的另一路,仍保留 critic,但 action 粒度改变)
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_:

> macro-action level (每个 macro action 的 ratio 是其内部 token 概率乘积: π_θ(ω_τ|s_τ)/π_θ_old(ω_τ|s_τ)=Π_t π_θ(a_t)/π_θ_old(a_t),实际是 token-level ratio 的乘积,但在 macro 粒度做一次 clip/advantage 乘法;与 token-level PPO 逐 token 独立 clip 不同,也与 GSPO 的 sequence-level 完整 clip 不同)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_:

> symmetric macro-action level clip (L^MA-PPO(θ)=E_τ[min(ratio·Â_τ, clip(ratio,1-ε,1+ε)·Â_τ)]) — 同 PPO 一样的对称 ε-clip,但在 macro 粒度而非 token 粒度。ε 沿用 PPO 默认 [uncertain: 具体 ε 值未披露,推断为 0.2]
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_:

> macro-action level (per-segment) — 论文的核心创新维度。每个 macro action 贡献一条 loss 项,与 token-level PPO (每 token 一条) 和 sequence-level (每 sequence 一条) 形成三种粒度。宏动作内部 k 个 token 的梯度通过 log-prob 求和汇总成单个粒度的 advantage 乘法,显著降低 episode 长度与 gradient 方差
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_:

> KL in reward (reshaping): R(x,y)=r_φ(x,y) - β·D_KL(π_θ(·|x)||π_sft(·|x)),与经典 RLHF-PPO 完全一致,KL 在 reward 外层加入 (InstructGPT / Anthropic 做法)。未在 loss 中额外加 KL,粒度改动不涉及 KL
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> vanilla online PPO rollout (正常 on-policy 采样,没有 dynamic sampling / 难度过滤;但由于 macro action 把有效序列长度缩短,每次 rollout 包含的决策点更少,等价于更少 steps 就能走完一个 trajectory,提速 1.7-2 倍)
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: yes (保留 value function V^π(s_τ) 并在 macro-action 粒度上估计 critic。Appendix D.1 披露 critic 架构细节)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_:

> outcome reward model (标准 RLHF reward model: TL;DR 用 Stiennon 2020 RM,HH-RLHF 用 Anthropic RM,WebGPT 用 OpenAI WebGPT RM,APPS 用 code correctness/unit test rule-based reward) — 与 GRPO 的 rule-based 差异在任务域,非算法创新点
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (未显式使用 entropy bonus,依赖 macro action 粒度自身的梯度稳定性)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Gemma-2B 与 Gemma-7B (TL;DR / HH-RLHF / WebGPT);CodeGemma-1.1-2B 与 CodeGemma-1.1-7B (APPS);Gemma-2-27B (部分扩展实验) — 全部走 SFT → RM → PPO 标准流程
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:

> TL;DR summarization (Stiennon 2020),HH-RLHF helpful+harmless dialogue (Bai 2022),WebGPT ELI5 QA (Nakano 2021),APPS program synthesis (Hendrycks 2021);评估指标: Reward Model 分数、GPT-4 win rate、Human win rate、APPS pass@1/pass@5 — 与 GRPO 系主流 AIME/MATH 基准完全不同,属于 RLHF 开放文本与 code 生成评估
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> TL;DR (Gemma-7B): RM score 2.47 (+30% vs vanilla PPO), GPT-4 win rate 86%, Human win rate 69%. HH-RLHF (Gemma-7B): RM score 1.24 (+18%), GPT-4 win rate 72%, Human win rate 56%. WebGPT (Gemma-7B): RM score -0.56 (+8%), GPT-4 win rate 64%. APPS code (CodeGemma-7B): pass@1 6.22 vs 4.26 (+46%), pass@5 8.37 vs 6.57 (+27%)。训练效率: Gemma-2B 在 TL;DR 上 1.7k MA-PPO steps 即达 vanilla PPO 3.7k steps 水平 (1.7-2x 加速)
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 相对 vanilla token-level PPO: TL;DR 与 code 任务上 +30%,HH dialogue +18%,WebGPT QA +8%。训练速度达到等效 RM 分数快 1.7-2 倍。注: 论文未直接对比 GRPO,因为评估域(summarization/dialogue/QA/code) 与 GRPO 主战场 (AIME/MATH) 正交。不过从粒度维度看,MA-RLHF 填补了 GSPO (sequence-level) 与 DAPO (token-level) 之间的中间粒度空白,是 granularity 维度的关键参考点
- **baselines** _对比的 baseline 方法_: Vanilla RLHF / token-level PPO (主要对比)、SFT (起点)、不同 n (macro length) 的 MA-PPO 变体、不同 segmenter (n-gram / PBS / parsing) 的变体

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_:

> token-level credit assignment 在长序列下的 gradient 高方差与慢收敛 (MA-PPO 通过降低有效 episode 长度直接缓解);sequence-level reward 稀疏导致的无效 token 级噪声 (macro action 把稀疏信号批量聚合);reward hacking 风险 (论文声称 macro-level 评估对 token-level 的 Goodhart 攻击有部分抑制,但未做系统研究) [uncertain: 后半点论文未正式讨论,由第三方解读推出]
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- 固定长度 n-gram segmentation (n∈{3,5,10,∞}) 简单且效果强,是推荐默认
- 随机化 n (n ∈ {2,3,5,10} uniformly sampled) 变体,进一步增强鲁棒性
- perplexity-based segmentation (PBS): 当加入下一 token 会使 ppl 上升即终止,自适应边界
- parsing-based segmentation: constituency parser DFS,阈值 C=5 leaf tokens per non-terminal
- macro action 粒度的 clip (而非 token 级或 sequence 级) 提升梯度稳定性
- critic 也在 macro 粒度估计 value
- n=5 在 HH / WebGPT 上兼顾 coherence 与 RM,n=∞ (full sequence) 在 TL;DR 上 RM 分最高
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- n 过大 (如 n=∞) 在 dialogue / code 上失去粒度优势,偶尔不如中等 n;不同任务需要不同 n,没有一个 one-size-fits-all 的 n
- [uncertain] 论文未显式 report 明确无效的 trick
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- segmentation strategy: n-gram vs PBS vs parsing-based
- macro length n ∈ {3,5,10,∞,randomized}
- model size: Gemma-2B / 7B / 2-27B
- task domain: summarization / dialogue / QA / code
- 训练效率(step 数 vs RM score 曲线) 对比 vanilla PPO
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes (GitHub https://github.com/ernie-research/MA-RLHF 开源,代码、数据链接、训练脚本、主要超参均披露;base model 使用公开 Gemma / CodeGemma)

### 📌 关键字段证据
- **title/authors/venue**: arXiv 2410.02743 v2; ICLR 2025 poster page; Yekun Chai 个人主页
- **semi_mdp_formalism**: arxiv html v2 Section 3: state s_τ={s_0,a_0,...,a_{t_τ-1}}, macro action ω_τ={a_{t_τ},...,a_{t_{τ+1}-1}}
- **advantage_computation**: v2 Eq: A^π(s_τ,ω_τ)=Q^π(s_τ,ω_τ)-V^π(s_τ), R_τ=Σ ρ^i r_{t_τ+i} with ρ=1
- **importance_ratio**: π_θ(ω_τ|s_τ)/π_θ_old(ω_τ|s_τ)=Π_t π_θ(a_t|a_<t)/π_θ_old(a_t|a_<t)
- **clip_strategy**: L^MA-PPO(θ)=E_τ[min(ratio·Â_τ, clip(ratio,1-ε,1+ε)·Â_τ)] macro action level clipping
- **segmentation**: (1) n-gram 固定 n; (2) perplexity-based ppl(ω_τ)∝-1/|ω_τ|·Σ log p_a; (3) parsing-based DFS with threshold C=5
- **base_model**: Gemma-2B/7B/2-27B + CodeGemma-1.1-2B/7B
- **headline_metric**: Arxiv html v2 Table 1-4: TL;DR RM 2.47, GPT-4 win 86%, human 69%; HH RM 1.24, win 72%/56%; WebGPT RM -0.56, win 64%; APPS pass@1 6.22 vs 4.26
- **training_speedup**: Section 5: 'reaches parity with vanilla RLHF 1.7-2x faster', Gemma-2B TL;DR 1.7k vs 3.7k steps
- **kl_handling**: Section 3: R(x,y)=r_φ(x,y)-β·D_KL(π_θ||π_sft) reshaping reward, standard RLHF-PPO formulation
- **code_repo**: https://github.com/ernie-research/MA-RLHF (ERNIE Research)

### 🔗 参考来源
- <https://arxiv.org/abs/2410.02743>
- <https://arxiv.org/html/2410.02743v2>
- <https://openreview.net/forum?id=WWXjMYZxfH>
- <https://openreview.net/pdf?id=WWXjMYZxfH>
- <https://github.com/ernie-research/MA-RLHF>
- <https://iclr.cc/virtual/2025/poster/29359>
- <https://www.semanticscholar.org/paper/MA-RLHF:-Reinforcement-Learning-from-Human-Feedback-Chai-Sun/0d49552b54a1c2e064047d332018a898fcf6d9cb>
- <https://cyk1337.github.io/>

---

<a id="pav-rewarding-progress-scaling-automated-pr"></a>
## Rewarding Progress: Scaling Automated Process Verifiers for LLM Reasoning
**2024** · ICLR 2025 · CMU (Amrith Setlur / Aviral Kumar) + Google Research / Google DeepMind (Chirag Nagpal / Adam Fisch / Xinyang Geng / Jacob Eisenstein / Rishabh Agarwal / Alekh Agarwal / Jonathan Berant)

> 首次从 RL 理论给 process reward 一个形式化定义：'过程奖励 = 在一个 prover 策略下的 step-level advantage'，即 step 前后对未来成功率的改变量。据此训练 Process Advantage Verifier (PAV)，比 ORM 在 test-time search 上 >8% 更准 + 1.5–5× 更省算力，在 online RL 上 5–6× 样本效率 + >6% 准确率。关键洞察：测量 progress 应在与 learner 不同的 prover 策略下进行，且 weak prover 可以改进 strong base policy。

### 📄 论文基本信息
- **title** _论文完整标题_: Rewarding Progress: Scaling Automated Process Verifiers for LLM Reasoning
- **authors** _作者列表_:
- Amrith Setlur
- Chirag Nagpal
- Adam Fisch
- Xinyang Geng
- Jacob Eisenstein
- Rishabh Agarwal
- Alekh Agarwal
- Jonathan Berant
- Aviral Kumar
- **year** _发表年份_: 2024
- **venue** _发表会议或期刊名称_: ICLR 2025
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_1
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2410.08146
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2410.08146
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_:

> CMU (Amrith Setlur / Aviral Kumar) + Google Research / Google DeepMind (Chirag Nagpal / Adam Fisch / Xinyang Geng / Jacob Eisenstein / Rishabh Agarwal / Alekh Agarwal / Jonathan Berant)

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: PRM 理论基础 + 为 GRPO/PPO 提供 process reward 设计准则
- **key_contribution** _核心贡献（1-3 句话）_:

> 首次从 RL 理论给 process reward 一个形式化定义：'过程奖励 = 在一个 prover 策略下的 step-level advantage'，即 step 前后对未来成功率的改变量。据此训练 Process Advantage Verifier (PAV)，比 ORM 在 test-time search 上 >8% 更准 + 1.5–5× 更省算力，在 online RL 上 5–6× 样本效率 + >6% 准确率。关键洞察：测量 progress 应在与 learner 不同的 prover 策略下进行，且 weak prover 可以改进 strong base policy。
- **research_question** _论文试图回答的核心问题_: 什么样的 process reward 定义在理论上是正确的（会引导出更好的 base policy），以及如何 scale 其自动化训练？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: PRM 训练 + online RL（同一篇论文既讲 verifier 训练，又跑 base policy 的 RL）
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 理论上，把 process reward 定义为 step 在 prover policy μ 下的 advantage A^μ(s_t, a_t) = Q^μ(s_t, a_t) − V^μ(s_t)，即 '该 step 对最终成功概率的改变量'。Prover 可以与 learner base π 不同——论文证明 weak prover（甚至 SFT 基线）即可帮助 stronger learner，即 prover 与 learner '互补'而非 '等价'。PAV 训练为一个 verifier 网络，通过 MC rollout 在 prover policy 下估计 A^μ 并回归。使用时把 PAV 每步输出 + outcome reward 线性组合成密集 reward，喂给 base policy 的 online RL（REINFORCE / policy gradient 风格）或 test-time beam search。基座：Gemma 2B / 9B / 27B。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: policy gradient / REINFORCE 风格 online RL（使用 PAV 提供 dense process reward），非 GRPO 原生；理论贡献适用于任何 critic-free RL 变体（包括 GRPO）

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> step-level advantage under a prover policy: A^μ(s_t, a_t) = Q^μ(s_t, a_t) − V^μ(s_t)，即 step 前后 prover policy 下未来成功率的变化；关键是 prover μ 不需等于 learner base π，甚至可以是 weak prover。PAV 通过 MC rollout 在 prover 上估计该 advantage 并拟合 verifier。下游 RL 时把 PAV + outcome 组合为 dense reward
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: N/A — 本文理论框架独立于 importance ratio 选择；可与 token-level / sequence-level 任一组合使用
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_: 训练 PAV: 在 prover policy 下做 step-wise MC rollout 估计未来成功率；RL 阶段: online rollout from learner base policy，每 step 获得 PAV 密集 reward
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: yes — PAV 本身扮演 learned advantage/critic 的角色（在 prover 分布下），替代经典 value network 或 outcome-only baseline
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: process reward model (PAV) — 以 prover 策略下的 step-level advantage 为训练目标；可与 outcome reward 混合

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Gemma 2B / Gemma 9B / Gemma 27B（三种规模均做实验）
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_: MATH (主要数学推理 benchmark)、GSM8K [uncertain, 部分来源提及]
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> test-time search (beam search with PAV) 在 Gemma 2B/9B/27B 上相对 ORM：+8–10% 准确率 & 1.5–5× compute 节省。Online RL with PAV 相对 ORM：5–6× 样本效率 & >6% 绝对准确率提升。[精确绝对 accuracy 数值 uncertain，未在本次 scrape 的来源中找到完整 Table]
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 本文不直接对比 GRPO（发表于 DeepSeek-R1 GRPO 浪潮之前），但其 dense PAV reward 可直接替换 GRPO 的 verifier-only reward；理论上 +5–6× 样本效率 / >6% accuracy over ORM-RL baseline 即是 'vs vanilla PPO/REINFORCE with sparse outcome reward' 的 delta。是 GRPO 后续变体（PRIME 为代表）将 dense process reward 接入 group-relative advantage 的重要理论锚点
- **baselines** _对比的 baseline 方法_: ORM (Outcome Reward Model)、sparse outcome-only RL、test-time best-of-N with ORM、test-time beam search with ORM
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_: 相对 ORM：test-time search 1.5–5× 更省 compute；online RL 5–6× 更省 sample；绝对 GPU 时数未披露

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_: sparse-reward online RL 的低样本效率与 exploration 缺失；提供 dense 但理论自洽的 step reward，使 RL 能收敛更快且泛化更好。同时揭示 '强 verifier ≠ 对 learner 最有帮助' 的 prover-learner 不一致性问题
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- 用 prover policy μ 下的 step-advantage 作为 process reward (RL 理论正确的定义)
- prover 可以与 learner base 不同 — 甚至使用 weak prover 即可提升 strong base policy
- PAV + outcome reward 线性组合 dense 化 RL reward
- test-time beam search 使用 PAV 每步 rerank，相对 ORM BoN 效果显著
- theoretical insight: step reward 应是 'advantage' 而非 'Q-value'，否则会偏置到模仿 prover
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 用 learner 自身作为 prover 会使 process reward 退化（互补 prover 优于同 prover）
- 使用 step 级 Q-value 而非 advantage 作 reward 在理论和实验中都劣于 advantage 定义
- 仅用 ORM 做 online RL 在相同 sample budget 下大幅落后 PAV-RL
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- prover policy 的强度 / 与 learner 的相似度（weak vs strong prover, same vs different）
- test-time search (BoN vs beam search) 下 PAV vs ORM
- online RL 下 PAV vs ORM 的样本效率曲线
- base model scale (Gemma 2B/9B/27B) 下的一致性
- process reward 定义: advantage vs Q-value
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: partial (理论完整发表于 ICLR 2025; 官方代码仓库未在本次检索中确认开源；Gemma 权重官方开源但 PAV 权重未见发布；社区第三方实现存在)

### 📌 关键字段证据
- **title**: arxiv 2410.08146 + ICLR 2025 proceedings 标题一致
- **authors**: arxiv abs + semantic scholar + dblp (Amrith Setlur) + Google at ICLR 2025 交叉确认
- **venue**: proceedings.iclr.cc + iclr.cc/virtual/2025/poster/30649 确认 ICLR 2025
- **author_lab**: Amrith Setlur 主页 (CMU PhD student, Aviral Kumar 合作) + Google Research at ICLR 2025 页面
- **base_model**: 多来源确认 Gemma 2B/9B/27B (sciencestack / semantic scholar / bohrium summaries)
- **headline_metric**: 多来源一致报告: beam search +8–10% / 1.5–5× compute; online RL 5–6× sample efficiency + >6% accuracy (sciencestack / bohrium / ICLR poster)
- **key_contribution**: arxiv abs: 'process reward = change in likelihood of producing correct response, corresponding to step-level advantages in RL, measured under prover policy distinct from base policy'
- **ineffective_tricks**: arxiv abs + sciencestack 总结: weak prover 可改进 strong base 说明 prover-learner 互补；advantage 优于 Q-value 在正文理论部分

### 🔗 参考来源
- <https://arxiv.org/abs/2410.08146>
- <https://proceedings.iclr.cc/paper_files/paper/2025/hash/98711dea460bdefe0e651ca23ec98ba2-Abstract-Conference.html>
- <https://proceedings.iclr.cc/paper_files/paper/2025/file/98711dea460bdefe0e651ca23ec98ba2-Paper-Conference.pdf>
- <https://iclr.cc/virtual/2025/poster/30649>
- <https://openreview.net/forum?id=A6Y7AqlzLW>
- <https://www.semanticscholar.org/paper/Rewarding-Progress:-Scaling-Automated-Process-for-Setlur-Nagpal/66d9550a51cb493aaeeae72d396b0bdb1ca47fe9>
- <https://www.sciencestack.ai/paper/2410.08146>
- <https://www.bohrium.com/en/paper-details/rewarding-progress-scaling-automated-process-verifiers-for-llm-reasoning/1051743025903960150-108614>
- <https://ars22.github.io/ (Amrith Setlur 主页)>
- <https://research.google/conferences-and-events/google-at-iclr-2025/>

---

<a id="implicit-prm-free-process-rewards-without-process-lab"></a>
## Free Process Rewards without Process Labels
**2024** · ICML 2025 · UIUC (Hao Peng 组) + Tsinghua C3I (Zhiyuan Liu / Bowen Zhou / Ning Ding 组) + Shanghai AI Lab

> 提出 Implicit PRM：证明只用 response 级 outcome label 训练的 ORM，只要将 reward 参数化为 log π_φ/π_ref，即可在 token 级天然得到 process reward，无需任何 step 级标注或 MCTS rollout。是 PRIME (2502.01456) 作为 GRPO reward 源的直接理论前置，将 PRM 从 '昂贵标注 / MCTS 构造' 解放为 '零新增数据成本'。

### 📄 论文基本信息
- **title** _论文完整标题_: Free Process Rewards without Process Labels
- **authors** _作者列表_:
- Lifan Yuan
- Wendi Li
- Huayu Chen
- Ganqu Cui
- Ning Ding
- Kaiyan Zhang
- Bowen Zhou
- Zhiyuan Liu
- Hao Peng
- **year** _发表年份_: 2024
- **venue** _发表会议或期刊名称_: ICML 2025
- **venue_tier** _venue 层级: tier_1/tier_2/tier_3/tier_4，参考 venue-prior.yaml_: tier_1
- **arxiv_id** _arXiv ID（如 2301.12345）_: 2412.01981
- **url** _论文链接（优先 arXiv/OpenReview/venue page）_: https://arxiv.org/abs/2412.01981
- **code_repo** _官方代码仓库链接_: https://github.com/PRIME-RL/ImplicitPRM
- **author_lab** _主要作者隶属机构（如 DeepSeek / ByteDance Seed / Qwen Team / Moonshot AI / HKUST-NLP / BAAI）_: UIUC (Hao Peng 组) + Tsinghua C3I (Zhiyuan Liu / Bowen Zhou / Ning Ding 组) + Shanghai AI Lab

### 🎯 研究定位
- **problem_type** _问题类型: GRPO 原始 / GRPO 变体 / PPO 变体 / critic-free / 复现/ablation / 系统/框架_: reward 建模 (PRM) — 作为 GRPO/RLOO 的 reward 来源理论基础
- **key_contribution** _核心贡献（1-3 句话）_:

> 提出 Implicit PRM：证明只用 response 级 outcome label 训练的 ORM，只要将 reward 参数化为 log π_φ/π_ref，即可在 token 级天然得到 process reward，无需任何 step 级标注或 MCTS rollout。是 PRIME (2502.01456) 作为 GRPO reward 源的直接理论前置，将 PRM 从 '昂贵标注 / MCTS 构造' 解放为 '零新增数据成本'。
- **research_question** _论文试图回答的核心问题_: 能否不依赖 step 级标注或 MCTS 搜索构造的 process supervision，仅用 outcome label 就训练出有效的 process reward model？
- **improvement_axis** _改进维度: sampling / clipping / advantage_normalization / kl_regularization / loss_aggregation / reward_design / critic / infra。可多选_: reward_design

### 🧭 方法概述
- **learning_paradigm** _学习范式: SFT+RL / pure RL / RLHF / RLVR / RL-zero_: PRM training (非 RL 本身，而是作为 RL reward 的来源)
- **method_summary** _方法简述（3-5 句话），重点说明相对 GRPO 的修改_:

> 把 outcome reward 参数化为策略与参考模型的 log 似然比 r_φ(y) = β·log[π_φ(y)/π_ref(y)]（DPO 视角）。命题 3.1 证明该参数化下 Q^t_φ(y_<t, y_t) = β·log E[exp(r_φ(y)/β)]，是 outcome reward 在 prefix 下的精确期望。因而 q^t_φ − q^(t-1)_φ = β·log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)] 就是 token 级 process reward——无需 step label 即可获得。作者在 CE / DPO / KTO / NCA 四种 loss 下均验证有效。作为 RL 的 reward 源时（PRIME 使用），只需用 CE loss 训 ORM，前向两次（policy + ref）即可得 token 级密集 reward。
- **base_algorithm** _继承自哪个算法（GRPO / PPO / REINFORCE / DPO / other）_: DPO 派生（作为 reward model 训练范式；本身不是 RL 算法）

### ⚙️ GRPO 核心设计
- **advantage_computation** _优势计算: group-relative (mean-std) / group-relative (mean-only) / GAE with value / MC with vine / REINFORCE baseline_:

> 本文不直接做 RL；其输出的 token-level reward r^t_φ = β·log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)] 可被下游 RL (PRIME-style GRPO/RLOO) 用于 per-token advantage，与 outcome baseline 组合；在 PRIME (2502.01456) 中实际采用 group-relative (mean-std) 对 process reward 单独 normalize 后与 outcome advantage 相加
- **importance_ratio_level** _重要性比: token-level / sequence-level / mixed_: N/A (本文为 reward model 训练；下游 PRIME 使用时为 token-level)
- **clip_strategy** _clipping 策略: symmetric / asymmetric (clip-higher) / dynamic (token-prior) / none_: N/A (本文非 RL；下游 PRIME 默认沿用 GRPO symmetric clip)
- **loss_aggregation** _loss 聚合: per-token mean / per-sequence-then-mean / group-level_: PRM 训练 loss: L_CE(φ) = -E[(r_o(y)·log σ(r_φ(y))) + (1 - r_o(y))·log(1 - σ(r_φ(y)))]，即标准 cross-entropy over response-level labels
- **kl_handling** _KL 处理: per-token KL penalty / sequence-level KL / KL in reward / no KL_: 通过 β·log(π_φ/π_ref) 参数化自然蕴含隐式 KL 约束（β = 0.05 经验选定）；本文不做显式 KL penalty
- **sampling_strategy** _rollout 采样: vanilla group / dynamic (skip all-correct/all-wrong) / difficulty-filtered / off-policy_:

> 训练数据: 33K 数学 instruction × 8 rollout/instruction（UltraInteract math rollouts），base policy 为 Llama-3.1-8B-Instruct；研究表明 CE loss 即使 1 response/instruction 也能持续提升 generator
- **critic_used** _是否使用 value/critic 网络: yes (and how) / no_: no (本文是 PRM 训练；PRM 本身即替代 value/critic 角色，下游 RL 可 critic-free)
- **reward_source** _reward 来源: rule-based verifiable / outcome reward model / process reward model (PRM) / implicit PRM / mixed_: implicit PRM via DPO-derived log-ratio (只需 outcome label)
- **entropy_regularization** _entropy 正则: explicit term / clip-higher induced / none_: none (非 RL 算法)

### 📊 评估与结果
- **base_model** _基础模型（如 Qwen2.5-7B / Qwen2.5-32B / LLaMA-3-8B / DeepSeek-Math-7B / DeepSeek-V3-Base）_: Llama-3.1-8B-Instruct (PRM 的起点与 reference model)；下游 generator 评估使用三个模型（具体列表见原文 Table 1）
- **benchmark_suite** _评测基准: AIME24 / AIME25 / MATH500 / GPQA-Diamond / LiveCodeBench / HumanEval / Minerva / OlympiadBench / 其他_:
- MATH-500 (best-of-N reranking 主实验)
- GSM8K
- OlympiadBench
- TheoremQA
- CollegeMath
- **headline_metric** _标志性指标数值（如 AIME24 pass@1）_:

> Best-of-64 on MATH-500 三 generator 平均: Implicit PRM + DPO = 50.4%；Implicit PRM + CE = 48.4%（不配对数据）；Implicit PRM + NCA = 49.4%；KTO = 45.7%。Math-Shepherd baseline = 47.8%。DPO 变体 '超越 previous SOTA'
- **vs_grpo_delta** _相对原始 GRPO 的增益或相对 PPO 的差异（数值/百分比）_:

> 本文不直接对比 GRPO（论文范畴是 PRM 训练）。核心量化增益是 vs Math-Shepherd: CE 变体 38.6×–38.8× 更省 FLOPs，DPO 变体在 8 responses 时 146.5× 更省 FLOPs；准确率同时 +2.6pt (DPO) / +0.6pt (CE 不配对)。作为 RL reward 源被 PRIME 接入后，PRIME 自报相对 verifier-only GRPO 在 AIME/AMC/MATH 平均 +2–5pt (见 2502.01456)
- **baselines** _对比的 baseline 方法_:
- Math-Shepherd (MCTS-based 显式 PRM)
- EurusRM
- ArmoRM
- SkyworkRM
- GRM-Llama
- RLHFlow 系列 PRM
- OmegaPRM (作为概念对照)
- **training_steps** _总训练 step 数 / token 数 / sample 数_: 33K instructions × 8 responses = 264K response-level samples；相比 Math-Shepherd 的 MCTS 构造节省约 38.8× 数据量
- **compute_cost** _GPU 小时 / 节点数 / 总 tokens 消耗_:

> 相比 Math-Shepherd 38.6×–38.8× 更省 FLOPs (CE 变体)，146.5× 更省 FLOPs (DPO 变体 @ 8 responses)；参考模型前向开销在 Llama-3.1-70B generator 下约占 reward 计算的 9.1%（总 reward 开销 22.2%）

### 🔧 稳定性与有效性
- **stability_issue_addressed** _解决的稳定性问题: entropy collapse / length explosion / reward hacking / training crash / MoE instability / off-policy divergence / none_: 解决 process reward 数据获取瓶颈（过度依赖 MCTS 或人工 step 标注）；间接稳定 RL：PRIME 使用后可缓解纯 outcome RL 的稀疏奖励与 entropy collapse 问题
- **effective_tricks** _论文本身验证有效的具体 trick 列表（经 ablation 证实）_:
- log-ratio 参数化 r_φ = β·log(π_φ/π_ref) 是 token-level reward 的来源
- CE loss 即使只有 1 response/instruction 也能持续提升 generator（解决 label imbalance）
- scaling responses 比 scaling instructions 更有效（更多 rollout 比更多 prompt 更值得）
- β = 0.05 为经验最优
- majority voting 与 implicit PRM 正交，可直接组合增益
- DPO loss 在配对数据充足时给出最佳 Best-of-N (50.4%)
- CE loss 在数据稀缺时最稳健（下游 PRIME 采用此配置）
- **ineffective_tricks** _论文指出无效/有害的 trick（reported negative results）_:
- 在 outcome-trained 基础上额外加 Math-Shepherd step label 不带来任何增益（说明 outcome label 已足够）
- 加入 off-domain (通用 / 代码) instructions 反而损害数学 PRM 性能（任务相关性重要）
- policy 能力（PRM 对 token 的 likelihood）与 PRM classifier 能力不强相关——KTO 作为 PRM 最弱，但作为 policy 下游提升却是最佳，提示 '强 PRM ≠ 强 policy improver'
- **ablation_dimensions** _做了哪些维度的 ablation（clipping / KL / normalization / sampling / loss / reward）_:
- loss function (CE / DPO / KTO / NCA 四选一)
- 数据规模 (instructions × responses)
- 有无 step label (对照 Math-Shepherd)
- 有无 reference model (实验发现移除 ref 不一定害 implicit PRM)
- 任务相关性 (数学 vs 跨域)
- majority voting 组合
- **reproducibility** _代码/模型权重/数据是否开源（yes/partial/no）_: yes (代码 + 训练数据 + 权重均开源: https://github.com/PRIME-RL/ImplicitPRM 与 lifan-yuan/ImplicitPRM 镜像；训练数据 UltraInteract math rollouts 发布于 Hugging Face)

### 📌 关键字段证据
- **title**: arxiv 2412.01981 标题 + ICML 2025 proceedings 标题一致
- **authors**: arxiv abs 页 + Tsinghua C3I 官方页 + ICML 作者列表交叉确认
- **venue**: icml.cc/virtual/2025/poster/46278 + proceedings.mlr.press/v267/yuan25c.html 确认 ICML 2025
- **reward_formula**: arxiv html v1 Proposition 3.1 与 PRIME (2502.01456) 交叉引用，两文公式一致: r_φ(y_t) = β log[π_φ(y_t|y_<t)/π_ref(y_t|y_<t)]
- **base_model_and_data**: GitHub PRIME-RL/ImplicitPRM README 明示 Llama-3.1-8B-Instruct + 33K UltraInteract math rollouts
- **headline_metric**: arxiv html v1 Table 1: DPO 50.4% / CE 48.4% / NCA 49.4% / KTO 45.7% / Math-Shepherd 47.8% (三 generator 平均 Best-of-64 MATH-500)
- **efficiency_gains**: arxiv html v1 Table / 讨论: 38.6-38.8× FLOPs 节约 (CE)，146.5× (DPO @ 8 responses)
- **loss_functions**: arxiv abs + html v1 讨论 CE/DPO/KTO/NCA 四种
- **ineffective_tricks**: arxiv html v1 Section 5 讨论：添加 Math-Shepherd step label 无增益；off-domain instruction 有害；KTO 作为 PRM 最弱但 policy 提升最佳
- **reproducibility**: GitHub PRIME-RL/ImplicitPRM 与 lifan-yuan/ImplicitPRM README
- **prime_integration**: arxiv html 2502.01456v1 PRIME 方法节明示采用 r_φ = β log(π_φ/π_ref) 作为 GRPO reward 源

### 🔗 参考来源
- <https://arxiv.org/abs/2412.01981>
- <https://arxiv.org/html/2412.01981v1>
- <https://icml.cc/virtual/2025/poster/46278>
- <https://proceedings.mlr.press/v267/yuan25c.html>
- <https://openreview.net/forum?id=8ThnPFhGm8>
- <https://github.com/PRIME-RL/ImplicitPRM>
- <https://github.com/lifan-yuan/ImplicitPRM>
- <https://deep-diver.github.io/ai-paper-reviewer/paper-reviews/2412.01981/>
- <https://c3i.ee.tsinghua.edu.cn/en/publication/lifan_yuan_free-process-rewards-without-process-labels_arxiv2024/>
- <https://arxiv.org/html/2502.01456v1 (PRIME 交叉验证)>

---
