---
type: paper
title: Tongyi DeepResearch Technical Report
authors:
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
year: 2025
venue: arXiv 2025 (October)
venue_tier: tier_4
url: https://arxiv.org/abs/2510.24701
arxiv_id: '2510.24701'
code_repo: https://github.com/Alibaba-NLP/DeepResearch
status: extracted
---

## Claim
Tongyi DeepResearch 提出首个端到端开源 deep research agent 训练范式：(1) 把 agent 训练拆为 mid-training (Agentic CPT) + post-training (cold-start SFT + agentic RL) 两阶段，并在 Qwen3-30B-A3B-Base (MoE 30.5B 总参 / 3.3B 激活) 上构建；(2) 一个全自动、零人工标注的多阶段数据合成 pipeline (entity-anchored open-world memory → set-theoretic 难度递增 → PhD-level 知识图谱 random-walk QA)；(3) 严格 on-policy 的『定制化 GRPO + token-level loss + leave-one-out advantage + 负样本选择性过滤』训练算法，把 RL 训练稳定性归因于环境与数据质量而非算法新颖性；(4) Heavy Mode 测试时 parallel-then-synthesize 扩展。在仅 3.3B 激活参数下取得 HLE 32.9 / BrowseComp 43.4 / BrowseComp-ZH 46.7 / GAIA 70.9 / xbench-DeepSearch 75.0 / WebWalkerQA 72.2 / FRAMES 90.6 / xbench-DeepSearch-2510 55.0，超越 OpenAI o3、DeepSeek-V3.1、Gemini DeepResearch 等开源/闭源系统，成为首个全栈开源的 SOTA deep research agent。

## Research question
如何在不依赖昂贵人工标注、不依赖 off-policy 经验回放、无需大模型的前提下，端到端训练一个能在长时域多轮 tool use + 信息检索任务中达到 SOTA 的 small-MoE agent？算法应如何最简化、稳定性应来自哪里 (算法 vs 数据 vs 环境)？

## Method
(1) 模型: Qwen3-30B-A3B-Base，MoE 30.5B 总参 / 3.3B 激活 / 128K 上下文。(2) Mid-training: 两阶段 Agentic CPT，第一阶段 32K 上下文用大规模合成 agent 行为数据 (问题/规划/推理/决策动作 4 类) + 函数调用环境扩展数据预训练；第二阶段扩到 128K 引入 64K-128K 长序列 agentic 数据，全程混入少量通用预训练数据保持泛化。(3) Cold-start SFT: 用 ReAct + Context Management (Markovian state reconstruction，仅依赖 q + 演化报告 S_t + 当前 (a_t, o_t)) 双模式数据 SFT，先 40K 后 128K 两阶段。20%+ SFT 样本超过 32K 且涉及 10+ 次工具调用。(4) Agentic RL: 严格 on-policy，定制化 GRPO 目标 J(θ) = E[(1/Σ|H^i|) Σ_i Σ_j min(r_{i,j} Â, clip(r_{i,j}, 1−ε_low, 1+ε_high) Â)]，其中 r_{i,j}=π_θ/π_old 在严格 on-policy 下恒为 1.0；advantage 用 leave-one-out: Â_{i,j} = R_i − mean({R_i}_{i=1}^G) (来自 Chen et al. 2025 RLOO 风格)；reward 为纯 0/1 (无 format reward，因 cold-start 已学会格式)；继承 DAPO 的 token-level policy gradient loss + clip-higher 探索。负样本选择性过滤：未给出最终答案 (超长被截断) 的负 rollout 直接从 loss 排除以防 policy collapse。无 KL 项 (公式 4 显式无 KL penalty)。(5) Automatic Data Curation: 实时根据 rollout 把过易/全错题剔除 D'，后台用 intermediate checkpoint 从 D 重新筛出『中等难度 backup pool』，每达到一定 step 或 reward plateau 替换 D'；filtering 与 RL loop 解耦，永不中断主 RL。(6) Model Merging: 对同 base 派生的多个能力变体 θ^(k) 加权平均合并 θ_merged = Σ α_k θ^(k)。(7) Infra: 基于 rLLM 的 step-level 异步 RL，分离 inference server + tool server + 中央 interaction handler，支持多 agent instance 并行 rollout。Real-world 工具走 5 类 sandbox: Search/Visit/Python/Google Scholar/File Parser；Simulated 环境用 2024 Wiki 离线 RAG 作为 'wind tunnel laboratory'。(8) Heavy Mode (test-time): n 个 parallel agent → synthesis model 整合为最终答案。

## Evidence
- key_contribution: arXiv 2510.24701 Abstract + §1 Introduction + Table 1 (Avg@3 主表) + §3 Tongyi DeepResearch + §4.3 Heavy Mode
- advantage_computation: arXiv 2510.24701 §3.4.3 公式 5：Â_{i,j} = R_i − mean({R_i}_{i=1}^G)；明确 'leave-one-out strategy (Chen et al. 2025)'
- kl_handling: arXiv 2510.24701 §3.4.3 公式 4：GRPO 目标无 −β D_KL 项；论文段落显式不引入 KL
- sampling_strategy: arXiv 2510.24701 §3.4.3 'We employ a strict on-policy regimen' + 'Selective filtering of negative samples for instance those that do not yield a final answer because they exceed a length limit'
- headline_metric: arXiv 2510.24701 Table 1 (Tongyi DeepResearch 30B-A3B): HLE 32.9, BrowseComp 43.4, BrowseComp-ZH 46.7, GAIA 70.9, xbench-DS 75.0, WebWalkerQA 72.2, FRAMES 90.6；Figure 6 Heavy Mode (HLE 38.3, BrowseComp 58.3, BrowseComp-ZH 58.1)；§4.4 Pass@3 (BrowseComp 59.64, BrowseComp-ZH 63.67, HLE 45.9)
- vs_grpo_delta: arXiv 2510.24701 Table 1 主表：所有竞品对比；§4.2 文字描述 'narrowing and in some cases even surpassing frontier proprietary systems'
- method_summary: arXiv 2510.24701 §3.1 (ReAct + Context Management 公式 1-3) + §3.3 (Agentic Mid-training 两阶段 32K/128K) + §3.4.2 (Cold Start SFT 双模式) + §3.4.3 (Agentic RL 公式 4-5) + §3.4.4 (Model Merging 公式 6)
- base_model: arXiv 2510.24701 §3.2 'initialized from the pretrained base model Qwen3-30B-A3B-Base' + 30.5B 总参 / 3.3B 激活
- stability_issue_addressed: arXiv 2510.24701 §3.4.3 完整描述 + §4.4 Figure 8 (reward + entropy 稳定曲线)
- effective_tricks: arXiv 2510.24701 §3.4.3 RL Training Algorithm + Automatic Data Curation + Asynchronous Rollout Framework；§3.4.1 Data Synthesis；§3.4.2 SFT；§4.3 Heavy Mode；§3.1 Context Management
- ineffective_tricks: arXiv 2510.24701 §3.4.3 (negative sample 不过滤会 collapse；format reward 多余)；§3.1 (复杂 single/multi-agent 框架引 Bitter Lesson)；§4.4 (32K context 受限的反向激励)
- reward_source: arXiv 2510.24701 §3.4.3 'The reward is a pure 0 or 1 signal of answer correctness. We do not include a format reward'

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: Agentic mid-training (continual pre-training, NTP loss) → Agentic post-training (cold-start SFT → on-policy RLVR)。整体为 SFT+RL 但 SFT 是 cold-start 用以稳定 format，RL 是主要能力提升阶段，reward 为 0/1 verifiable 答案匹配 (RLVR)。
- base_model: Qwen3-30B-A3B-Base (MoE，30.5B 总参 / 3.3B 激活 / token，128K 上下文)。链接：https://huggingface.co/Qwen/Qwen3-30B-A3B-Base。来自 Yang et al. 2025 'Qwen3 Technical Report' arXiv:2505.09388。

## Sources
- https://arxiv.org/abs/2510.24701
- https://arxiv.org/html/2510.24701v1
- https://arxiv.org/html/2510.24701v2
- https://arxiv.org/pdf/2510.24701
- https://huggingface.co/papers/2510.24701
- https://github.com/Alibaba-NLP/DeepResearch
- https://www.alphaxiv.org/overview/2510.24701v1
- https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
