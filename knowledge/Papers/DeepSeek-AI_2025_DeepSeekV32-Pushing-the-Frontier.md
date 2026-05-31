---
type: paper
title: 'DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models'
authors:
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
year: 2025
venue: arXiv 2025 (December)
venue_tier: tier_4
url: https://arxiv.org/abs/2512.02556
arxiv_id: '2512.02556'
code_repo: https://huggingface.co/deepseek-ai/DeepSeek-V3.2 (model weights); https://github.com/deepseek-ai/DeepSeek-Math-V2
  (Speciale 数学评测)
status: extracted
---

## Claim
DeepSeek-V3.2 提出三大突破：(1) DeepSeek Sparse Attention (DSA) 把核心 attention 复杂度从 O(L²) 降到 O(Lk) (k=2048)，长上下文推理大幅提速且性能与 V3.1-Terminus 持平；(2) 可扩展 GRPO 训练框架，引入 Unbiased KL Estimate / Off-Policy Sequence Masking / Keep Routing / Keep Sampling Mask 四项稳定性技术，把 post-training 算力预算推到超过 pre-training 的 10%；(3) 1,800+ 合成 agent 环境与 85K+ 提示的大规模 agentic 任务合成 pipeline，把 reasoning 与 tool-use 融合于单一 RL 阶段。高算力变体 V3.2-Speciale 在 IMO 2025 / IOI 2025 / ICPC WF 2025 / CMO 2025 全部摘金，IMO 35/42、IOI 492/600 (排名第10)、ICPC 10/12 (排名第2)，与 Gemini-3.0-Pro 持平、超越 GPT-5。

## Research question
如何在开源框架下同时解决三大短板：(i) 长上下文 attention 算力瓶颈，(ii) post-training 算力投入不足导致复杂任务能力落后，(iii) tool-use 场景下泛化与指令跟随能力差距，从而把开源模型推到与闭源前沿持平的水平？

## Method
在已有 DeepSeek-V3.1-Terminus base (128K 上下文) 上做两步改造：(1) 架构层 — 引入 DSA：lightning indexer 用 ReLU + 多头评分 (FP8 实现) 计算 query-key 索引分数 I_{t,s}，top-k 选 2048 个 KV token 进行 sparse attention；DSA 实例化在 MLA 的 MQA 模式上，先 dense warm-up 1000 步 (2.1B tokens) 训练 indexer，再 sparse training 15000 步 (943.7B tokens) 联合优化全部参数。(2) Post-training 层 — specialist distillation 蒸馏八个领域 (math/code/reasoning/general QA/agent task/agent code/agent search/写作)，再走单一 mixed RL 阶段融合 reasoning + agent + alignment，绕开 multi-stage 灾难性遗忘。RL 算法仍是 GRPO，但叠加四项稳定性技术：(i) 用 importance-sampling 修正的 unbiased KL 估计 (修复 K3 估计在 π_θ ≪ π_ref 时的发散梯度)；(ii) Off-Policy Sequence Masking — 对负优势且 |log(π_old/π_θ)| > δ 的负样本 token mask 掉 loss；(iii) Keep Routing — MoE 训推 expert 路径一致；(iv) Keep Sampling Mask — top-p/top-k 的截断 mask 在 π_old 与 π_θ 间保持一致以维持相同 action subspace。在 reasoning/agent 任务用 rule-based outcome reward + length penalty + language consistency reward，general 任务用 generative reward model + per-prompt rubrics。Speciale 变体放宽长度约束、纯 reasoning 数据训练、整合 DeepSeekMath-V2 数学证明 reward。

## Evidence
- key_contribution: arXiv 2512.02556 §1 Introduction 与 Abstract：三大突破 DSA + scalable RL + agentic synthesis；Speciale 在 IMO/IOI/ICPC/CMO 摘金
- advantage_computation: arXiv 2512.02556 §3.1 公式 5 后：『Â_{i,t} = R_i − mean(R)』
- kl_handling: arXiv 2512.02556 §3.1 Unbiased KL Estimate，公式 7；并指出 math 等领域弱 KL/无 KL 更优
- sampling_strategy: arXiv 2512.02556 §3.1 Off-Policy Sequence Masking，公式 8-9，M_{i,t}=0 if Â<0 且 token 平均 |log(π_old/π_θ)|>δ
- headline_metric: arXiv 2512.02556 Table 2 (V3.2 vs Claude/GPT-5/Gemini/Kimi/MiniMax) 与 Table 4 (Speciale 竞赛: IMO 35/42, IOI 492/600 第10, ICPC 10/12 第2, CMO 102/126)
- vs_grpo_delta: arXiv 2512.02556 §4.1：V3.2 与 GPT-5-high 在 reasoning 持平、略逊 Gemini-3.0-Pro；Speciale §4.2 Table 3 多个 reasoning benchmark 超 Gemini-3.0-Pro
- method_summary: arXiv 2512.02556 §2.1 DSA + §2.1.1 continued pre-training (dense warm-up 1000 step / 2.1B tokens; sparse 15000 step / 943.7B tokens, top-k=2048) + §3 post-training (specialist distillation + mixed RL) + §3.1 Scaling GRPO 四项稳定技术
- training_steps: arXiv 2512.02556 §2.1.1 dense warm-up 1000 steps × 16 seq × 128K = 2.1B tokens；sparse 15000 steps × 480 seq × 128K = 943.7B tokens
- stability_issue_addressed: arXiv 2512.02556 §3.1 各小节明确动机：Unbiased KL (K3 在 π_θ≪π_ref 时无界梯度) / Off-Policy Sequence Masking (off-policy 负样本误导) / Keep Routing (MoE 训推 expert 路径不一致) / Keep Sampling Mask (top-p/top-k 截断破坏 importance sampling)
- effective_tricks: arXiv 2512.02556 §2.1, §3.1, §3.2.3, §4.4 各节描述
- ineffective_tricks: arXiv 2512.02556 §3.1 (K3 KL 与 multi-stage), §3.2.1 (R1 风格 reasoning 丢弃), §4.3 Figure 5 (仅 search/code 环境无法泛化)
- reward_source: arXiv 2512.02556 §3 Mixed RL Training：reasoning/agent 用 rule-based outcome + length + language consistency；general 用 generative RM + per-prompt rubrics；Speciale 用 DeepSeekMath-V2
- base_model: arXiv 2512.02556 §2.1 与 §2.1.1：从 DeepSeek-V3.1-Terminus 128K checkpoint continued training；DSA 实例化在 MLA 的 MQA 模式上

## Strengths
(待填写)

## Limitation
(待填写)

## Key fields
- learning_paradigm: SFT + RL (specialist distillation cold-start → 单阶段混合 RL)，为 RLVR (rule-based outcome) + RLHF (generative reward model) 的混合 pipeline。Speciale 变体进一步整合 DeepSeekMath-V2 的 generate-verify-refine 数学证明 reward。
- base_model: DeepSeek-V3.1-Terminus (685B 总参数 MoE，37B 激活；架构与 V3.2-Exp 完全相同；从已扩展到 128K 上下文的 Terminus checkpoint 继续训练。架构细节：MoE + MLA (Multi-head Latent Attention)，DSA 实例化在 MLA 的 MQA 模式之上)。[uncertain: 685B 与 37B 是 V3 系列公开数据，论文正文未重申精确参数量]

## Sources
- https://arxiv.org/abs/2512.02556
- https://arxiv.org/html/2512.02556v1
- https://arxiv.org/pdf/2512.02556
- https://huggingface.co/papers/2512.02556
- https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Speciale
- https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Exp
- https://github.com/deepseek-ai/DeepSeek-Math-V2
- https://api-docs.deepseek.com/news/news251201
- https://www.alphaxiv.org/overview/2512.02556v1
- https://kili-technology.com/blog/data-story-deepseek-v3-2
- https://www.theneuron.ai/explainer-articles/everything-to-know-about-deepseek-v32-two-new-models-that-make-long-context-cheap/
