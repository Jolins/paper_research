# 机器人具身预训练与强化学习论文深度分析报告

## 目录

- [Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](#diffusion-policy-visuomotor-policy-learning-via-action-diffusion) - RSS 2023；imitation learning / behavior cloning with diffusion
- [Language to Rewards for Robotic Skill Synthesis](#language-to-rewards-for-robotic-skill-synthesis) - CoRL 2023；LLM reward synthesis + reinforcement learning
- [PaLM-E: An Embodied Multimodal Language Model](#palm-e-an-embodied-multimodal-language-model) - ICML 2023；web-scale 多模态预训练 + 机器人任务监督微调
- [Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language Robotic Manipulation](#q-transformer-scalable-offline-reinforcement-learning-for-vision-language-roboti) - CoRL 2023；offline RL / value-based RL
- [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](#rt-2-vision-language-action-models-transfer-web-knowledge-to-robotic-control) - CoRL 2023；VLA 预训练 + 行为克隆式 robot action fine-tuning
- [Any-Point Trajectory Modeling for Policy Learning](#any-point-trajectory-modeling-for-policy-learning) - RSS 2024；trajectory representation pretraining + imitation learning
- [Any2Policy: Learning Visuomotor Policies with Any-Modality Prompts](#any2policy-learning-visuomotor-policies-with-any-modality-prompts) - NeurIPS 2024；multi-modal prompt pretraining + imitation learning
- [Eureka: Human-Level Reward Design via Coding Large Language Models](#eureka-human-level-reward-design-via-coding-large-language-models) - ICLR 2024；online RL + LLM reward synthesis
- [GR-1: Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](#gr-1-unleashing-large-scale-video-generative-pre-training-for-visual-robot-manip) - ICLR 2024；self-supervised video generative pretraining + imitation learning
- [LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks](#llarp-large-language-models-as-generalizable-policies-for-embodied-tasks) - ICLR 2024；reinforcement learning fine-tuning of LLM policy
- [Octo: An Open-Source Generalist Robot Policy](#octo-an-open-source-generalist-robot-policy) - RSS 2024；multi-task behavior cloning / robot policy pretraining
- [Open X-Embodiment: Robotic Learning Datasets and RT-X Models](#open-x-embodiment-robotic-learning-datasets-and-rt-x-models) - ICRA 2024；large-scale behavior cloning / multi-task policy pretraining
- [OpenVLA: An Open-Source Vision-Language-Action Model](#openvla-an-open-source-vision-language-action-model) - CoRL 2024；VLA pretraining / supervised fine-tuning on robot trajectories
- [Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers](#scaling-proprioceptive-visual-learning-with-heterogeneous-pre-trained-transforme) - NeurIPS 2024；heterogeneous transformer pretraining + imitation / policy learning
- [ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy](#conrft-a-reinforced-fine-tuning-method-for-vla-models-via-consistency-policy) - RSS 2025；reinforcement learning fine-tuning / consistency policy
- [FAST: Efficient Action Tokenization for Vision-Language-Action Models](#fast-efficient-action-tokenization-for-vision-language-action-models) - RSS 2025；action representation learning / VLA pretraining component
- [Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success](#fine-tuning-vision-language-action-models-optimizing-speed-and-success) - RSS 2025；VLA supervised fine-tuning / policy optimization
- [Latent Action Pretraining from Videos](#latent-action-pretraining-from-videos) - ICLR 2025；self-supervised video pretraining + latent action imitation
- [RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning](#rldg-robotic-generalist-policy-distillation-via-reinforcement-learning) - RSS 2025；reinforcement learning data generation + policy distillation
- [UniVLA: Learning to Act Anywhere with Task-centric Latent Actions](#univla-learning-to-act-anywhere-with-task-centric-latent-actions) - RSS 2025；VLA pretraining + latent action representation learning
- [Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets](#unified-world-models-coupling-video-and-action-diffusion-for-pretraining-on-larg) - RSS 2025；world model pretraining + video/action diffusion
- [pi0: A Vision-Language-Action Flow Model for General Robot Control](#pi0-a-vision-language-action-flow-model-for-general-robot-control) - RSS 2025；VLA pretraining + flow matching action modeling
- [Disentangled Robot Learning via Separate Forward and Inverse Dynamics Pretraining](#disentangled-robot-learning-via-separate-forward-and-inverse-dynamics-pretrainin) - ICLR 2026；dynamics pretraining + imitation/policy learning
- [Translating Flow to Policy via Hindsight Online Imitation](#translating-flow-to-policy-via-hindsight-online-imitation) - ICLR 2026；flow model pretraining + online imitation learning

## 总体结论

本轮 24 篇论文显示，机器人具身智能的技术路线正在收敛到“预训练通用策略 + 更好的动作接口 + 任务反馈后训练”。其中，VLA 负责把语言和视觉知识接入策略，diffusion/flow/latent action 负责连续动作建模，RL 则更多承担 reward synthesis、policy refinement 和 data generation。

若按研究投入优先级排序，最值得跟进的是：OpenVLA/pi0 代表的通用策略底座，ConRFT/RLDG 代表的 VLA 后训练，LAPA/UWM/HinFlow/DeFI 代表的 action-free 或 dynamics pretraining。

## 单篇分析

### Diffusion Policy: Visuomotor Policy Learning via Action Diffusion

- Venue：RSS 2023；Tier：tier_1；优先级：P0；质量分：0.952
- 方法定位：imitation learning / behavior cloning with diffusion
- 任务：视觉运动控制、机器人操作和高维连续动作序列生成
- 核心贡献：用条件扩散模型表示动作序列，解决机器人示教数据中多峰动作分布和动作序列一致性问题。
- 方法摘要：Diffusion Policy 将 visuomotor policy 表示为条件 denoising diffusion process，对未来一段动作序列进行迭代去噪。相比单步回归，它能建模多峰分布并保持时序动作一致性，后续大量 VLA/robot policy 把 diffusion 或 flow 作为 action head。
- 预训练信号：robot trajectories
- RL 创新：none；核心是动作扩散式 IL
- 动作接口：diffusion action
- 评测摘要：论文报告在 12 个机器人 benchmark/real-world tasks 上平均成功率优于 LSTM-GMM、IBC、BET 等 baseline；具体成功率见 RSS 论文表格。
- 局限：推理需要多步 denoising，实时控制开销高于直接回归；本身不解决语言泛化。
- 来源：https://www.roboticsproceedings.org/rss19/p026.html, https://diffusion-policy.cs.columbia.edu/, https://github.com/real-stanford/diffusion_policy

### Language to Rewards for Robotic Skill Synthesis

- Venue：CoRL 2023；Tier：tier_1；优先级：P0；质量分：0.973
- 方法定位：LLM reward synthesis + reinforcement learning
- 任务：从自然语言合成机器人技能和奖励函数
- 核心贡献：将自然语言任务说明转换为 reward functions，再通过 RL 合成机器人技能，是 LLM reward design 的早期代表。
- 方法摘要：方法用 LLM 根据语言指令生成 reward code，并在仿真或机器人环境中用 RL 训练策略。它把 LLM 的语义理解用于 reward specification，而不是直接输出动作。
- 预训练信号：LLM code/language pretraining + simulator rollouts
- RL 创新：language-to-reward translation for downstream RL
- 动作接口：continuous control optimized by RL
- 评测摘要：论文报告 LLM-generated rewards 可在多个机器人技能上训练出有效策略；具体成功率见 CoRL/arXiv。
- 局限：reward code 的安全性和可迁移性依赖环境 API；复杂接触任务仍需人工检查。
- 来源：https://arxiv.org/abs/2306.08647, https://language-to-reward.github.io/

### PaLM-E: An Embodied Multimodal Language Model

- Venue：ICML 2023；Tier：tier_1；优先级：P0；质量分：0.964
- 方法定位：web-scale 多模态预训练 + 机器人任务监督微调
- 任务：多模态机器人规划、视觉问答、移动操作和桌面操作
- 核心贡献：提出 embodied multimodal language model，把视觉、语言和具身观测接入 PaLM，使 web-scale 语义知识能迁移到机器人任务推理。
- 方法摘要：PaLM-E 将连续视觉/状态观测编码为可注入 LLM 的 multimodal tokens，在同一个语言模型中完成问答、规划和机器人相关决策。它保留 PaLM 的语言能力，同时加入 embodied data 训练，使模型能处理视觉目标、空间关系和机器人任务上下文。
- 预训练信号：web-scale VLM/LLM + robot trajectories
- RL 创新：none；主要贡献是多模态具身预训练
- 动作接口：language-conditioned high-level action
- 评测摘要：论文报告在具身问答、规划和机器人任务上相对非具身 VLM/LLM baseline 提升；具体数值见 ICML/PMLR 论文表格。
- 局限：动作层主要依赖高层接口或既有控制栈，低层连续控制不是本文重点。
- 来源：https://proceedings.mlr.press/v202/driess23a.html, https://palm-e.github.io/

### Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language Robotic Manipulation

- Venue：CoRL 2023；Tier：tier_1；优先级：P0；质量分：0.976
- 方法定位：offline RL / value-based RL
- 任务：视觉-语言机器人操作的离线强化学习
- 核心贡献：把 Transformer 与离散化 Q-learning 结合，使大规模离线机器人数据可用于 value-based manipulation policy 学习。
- 方法摘要：Q-Transformer 将动作维度离散化为 bins，并用 transformer 表示 Q 函数，从大规模离线数据中学习动作选择。它是 VLA 时代之前少数面向真实机器人视觉语言操作的可扩展离线 RL 方法。
- 预训练信号：offline robot trajectories
- RL 创新：scalable offline Q-learning with transformer and action discretization
- 动作接口：Q bins
- 评测摘要：论文报告在真实机器人操作评测中相对 BC 和 prior offline RL baselines 提升成功率；具体数值见 CoRL/arXiv 实验表。
- 局限：动作离散化和 Q 值估计对动作维度/精度敏感；需要大规模离线数据。
- 来源：https://arxiv.org/abs/2309.10150

### RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control

- Venue：CoRL 2023；Tier：tier_1；优先级：P0；质量分：0.991
- 方法定位：VLA 预训练 + 行为克隆式 robot action fine-tuning
- 任务：真实机器人视觉语言操作和开放词汇指令执行
- 核心贡献：把机器人动作离散化为 token 并与 web-scale VLM 联合训练，证明网页语义知识能迁移到真实机器人控制。
- 方法摘要：RT-2 在 PaLI-X/PaLM-E 等 VLM 基础上加入机器人动作 token，将动作预测转化为语言建模问题。模型在 web data 与 robot trajectory data 上联合训练，既保留语义推理能力，又能输出可执行机器人动作。
- 预训练信号：web VLM + robot trajectories
- RL 创新：none；主要是 VLA supervised policy learning
- 动作接口：language-tokenized action
- 评测摘要：论文报告 RT-2 在 unseen objects、unseen backgrounds 和 emergent semantic reasoning tasks 上显著优于 RT-1/BC-Z；具体成功率见原文实验表。
- 局限：依赖大型私有机器人数据和 web-scale VLM；动作 token 化对高频灵巧控制仍有限。
- 来源：https://arxiv.org/abs/2307.15818, https://robotics-transformer2.github.io/

### Any-Point Trajectory Modeling for Policy Learning

- Venue：RSS 2024；Tier：tier_1；优先级：P0；质量分：0.958
- 方法定位：trajectory representation pretraining + imitation learning
- 任务：从演示轨迹学习可重用的机器人策略表征
- 核心贡献：提出任意点到任意点的 trajectory modeling，使策略学习能从轨迹中挖掘更密集、更灵活的监督信号。
- 方法摘要：ATM 从演示轨迹中构造任意时间点之间的条件化预测问题，让模型学习可组合的时序动态和目标到达能力。该方式增强了 demonstration 数据的可用监督信号。
- 预训练信号：robot trajectories
- RL 创新：none；核心是 trajectory pretraining / IL
- 动作接口：continuous action / trajectory segment
- 评测摘要：论文报告在多个 policy learning benchmarks 上相对标准 BC/trajectory baselines 提升；具体数值见 RSS 论文。
- 局限：仍依赖示教轨迹质量；真实长时序泛化需要进一步验证。
- 来源：https://www.roboticsproceedings.org/rss20/p023.html, https://xingyu-lin.github.io/atm/

### Any2Policy: Learning Visuomotor Policies with Any-Modality Prompts

- Venue：NeurIPS 2024；Tier：tier_1；优先级：P0；质量分：0.8575
- 方法定位：multi-modal prompt pretraining + imitation learning
- 任务：多模态 prompt 条件下的机器人视觉运动策略
- 核心贡献：把语言、图像、轨迹等不同 prompt 形式统一为 policy conditioning，使机器人策略能用任意模态指定任务。
- 方法摘要：Any2Policy 将不同模态 prompt 对齐到共享表示，再条件化 visuomotor policy 输出动作。它关注任务接口而不是机器人硬件，使同一策略可由多种提示驱动。
- 预训练信号：multi-modal prompts + robot trajectories
- RL 创新：none；核心是多模态条件策略预训练
- 动作接口：continuous action
- 评测摘要：论文报告在多种 prompt modality 和操作任务中优于单模态或任务特化 baseline；具体结果见 NeurIPS/OpenReview。
- 局限：依赖 prompt 表示质量；真实开放环境泛化仍需更多验证。
- 来源：https://openreview.net/forum?id=8lcW9ltJx9

### Eureka: Human-Level Reward Design via Coding Large Language Models

- Venue：ICLR 2024；Tier：tier_1；优先级：P0；质量分：0.985
- 方法定位：online RL + LLM reward synthesis
- 任务：机器人技能学习、灵巧手操作和复杂控制任务
- 核心贡献：让 LLM 生成 reward code，并通过 evolutionary search/reflection 迭代奖励，使 RL 在大量任务上达到或超过人类设计奖励。
- 方法摘要：Eureka 使用 GPT-4 等代码模型根据任务描述生成 reward function，在仿真中训练策略并用反馈迭代改写 reward。它把 LLM 作为 reward proposal/search engine，而低层技能仍由 RL 优化得到。
- 预训练信号：LLM code pretraining + simulator feedback
- RL 创新：LLM-generated reward + evolutionary reward search
- 动作接口：continuous control optimized by RL
- 评测摘要：论文报告在多个任务中 LLM 生成奖励可达到 human-level，且在多数任务上超过专家手写 reward；具体任务成功率见 ICLR 原文。
- 局限：依赖可执行模拟器和可观测状态变量；真实机器人 reward transfer 仍需额外验证。
- 来源：https://openreview.net/forum?id=IEduRUO55F, https://eureka-research.github.io/, https://github.com/eureka-research/Eureka

### GR-1: Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation

- Venue：ICLR 2024；Tier：tier_1；优先级：P0；质量分：0.97
- 方法定位：self-supervised video generative pretraining + imitation learning
- 任务：视觉机器人操作和长时序 manipulation
- 核心贡献：将大规模视频生成式预训练引入机器人操作策略，利用未来帧预测/生成信号改善视觉控制。
- 方法摘要：GR-1 先在大规模视频上学习生成式时序表示，再迁移到机器人 manipulation policy。它代表 action-labeled robot data 之外的 video pretraining 路线，为后续 latent action/world model 方法提供背景。
- 预训练信号：large-scale video generative prediction
- RL 创新：none；核心是视频预训练到策略迁移
- 动作接口：continuous action
- 评测摘要：论文报告在视觉机器人操作 benchmark 上相对从头训练和非生成式预训练 baseline 提升；具体数值见 ICLR/OpenReview。
- 局限：从视频生成到动作控制存在 action grounding gap；对真实机器人高精度接触控制仍需动作数据。
- 来源：https://openreview.net/forum?id=NxoFmGgWC9, https://gr1-manipulation.github.io/

### LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks

- Venue：ICLR 2024；Tier：tier_1；优先级：P0；质量分：0.952
- 方法定位：reinforcement learning fine-tuning of LLM policy
- 任务：语言条件具身任务和泛化策略学习
- 核心贡献：通过 RL 将 LLM 适配为可泛化具身策略，强调 LLM 可直接承担 policy 而不只是高层 planner。
- 方法摘要：LLaRP 将 LLM 置于具身任务决策循环中，用强化学习微调其策略输出，使模型在语言描述任务上学习可执行行为。它连接 LLM planning 与 RL policy learning。
- 预训练信号：LLM language pretraining
- RL 创新：RL fine-tuning transforms LLM into embodied policy
- 动作接口：language-tokenized high-level action
- 评测摘要：论文报告 LLM policy 经 RL 后在多种 embodied tasks 上泛化优于非 RL 或非 LLM baseline；具体指标见 ICLR/arXiv。
- 局限：低层控制通常依赖离散/抽象动作空间；与真实机器人连续控制仍有差距。
- 来源：https://arxiv.org/abs/2310.17722

### Octo: An Open-Source Generalist Robot Policy

- Venue：RSS 2024；Tier：tier_1；优先级：P0；质量分：0.985
- 方法定位：multi-task behavior cloning / robot policy pretraining
- 任务：开放式多任务机器人操作和语言/目标条件策略
- 核心贡献：发布开放 generalist robot policy 和训练管线，为后续开放 VLA 和通用策略研究提供强基线。
- 方法摘要：Octo 使用 transformer policy 从多来源机器人数据中学习，并支持多种任务条件输入。相比封闭 RT 系列，它的开源模型和训练代码让研究者可以复现实验、微调和作为后续 VLA baseline。
- 预训练信号：robot trajectories
- RL 创新：none；后续可作为 RL fine-tuning backbone
- 动作接口：continuous action chunk
- 评测摘要：论文报告在多种仿真和真实机器人任务上优于或接近 prior open policies；具体成功率见 RSS 论文。
- 局限：主要依赖示教数据；对高难长时序任务仍需后训练或 RL。
- 来源：https://www.roboticsproceedings.org/rss20/p037.html, https://octo-models.github.io/, https://github.com/octo-models/octo

### Open X-Embodiment: Robotic Learning Datasets and RT-X Models

- Venue：ICRA 2024；Tier：tier_1；优先级：P0；质量分：0.988
- 方法定位：large-scale behavior cloning / multi-task policy pretraining
- 任务：跨机器人、跨任务真实机器人操作策略学习
- 核心贡献：汇聚多机构跨 embodiment 数据集并训练 RT-X 模型，验证跨机器人数据合训可提升策略泛化。
- 方法摘要：Open X-Embodiment 标准化多来源机器人数据，并训练 RT-1-X/RT-2-X 等模型。核心价值是证明数据多样性和跨 embodiment 合训能让策略在多个机器人与任务上具备更好迁移能力。
- 预训练信号：robot trajectories across embodiments
- RL 创新：none；核心是大规模多任务策略预训练
- 动作接口：heterogeneous normalized action / action token
- 评测摘要：论文报告 RT-X 系列在多机器人评测中相对单数据集模型取得更好平均成功率；具体结果见 ICRA/arXiv 表格。
- 局限：数据标准化成本高；跨 embodiment 动作空间仍需工程映射。
- 来源：https://arxiv.org/abs/2310.08864, https://robotics-transformer-x.github.io/, https://github.com/google-deepmind/open_x_embodiment

### OpenVLA: An Open-Source Vision-Language-Action Model

- Venue：CoRL 2024；Tier：tier_1；优先级：P0；质量分：0.994
- 方法定位：VLA pretraining / supervised fine-tuning on robot trajectories
- 任务：开放源码 VLA 通用机器人操作
- 核心贡献：训练并开源 7B 级 VLA 模型和微调栈，使研究社区拥有可复用的 vision-language-action baseline。
- 方法摘要：OpenVLA 基于开放 VLM backbone，使用 Open X-Embodiment 等机器人数据训练 action-generating policy。它成为后续 VLA fine-tuning、RLFT 和 action tokenizer 研究的公共基线。
- 预训练信号：open VLM + robot trajectories
- RL 创新：none in base paper；后续用于 RL fine-tuning
- 动作接口：language-tokenized / VLA action
- 评测摘要：论文报告在多任务机器人操作评测中优于或接近封闭/专用模型；具体成功率见 CoRL/arXiv。
- 局限：动作频率和推理延迟限制高频控制；需要任务数据微调达到最佳性能。
- 来源：https://arxiv.org/abs/2406.09246, https://openvla.github.io/, https://github.com/openvla/openvla

### Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers

- Venue：NeurIPS 2024；Tier：tier_1；优先级：P0；质量分：0.8778
- 方法定位：heterogeneous transformer pretraining + imitation / policy learning
- 任务：视觉-本体感知机器人控制和多任务策略预训练
- 核心贡献：研究异构预训练 Transformer 如何统一 proprioception 与视觉输入，并给出机器人控制中的 scaling evidence。
- 方法摘要：HPT 将视觉和本体感知等异构输入映射到统一 transformer 表示，在多任务机器人数据上预训练，再迁移到控制任务。它补上了 VLA 之外对 proprioceptive low-level control 的扩展分析。
- 预训练信号：robot trajectories with vision and proprioception
- RL 创新：none；核心是预训练 scaling
- 动作接口：continuous action
- 评测摘要：论文报告随模型/数据规模增加，多个机器人控制任务性能提升；具体 scaling 曲线见 NeurIPS 论文。
- 局限：公开信息中跨真实机器人部署细节有限；依赖多源数据标准化。
- 来源：https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html

### ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy

- Venue：RSS 2025；Tier：tier_1；优先级：P1；质量分：0.844
- 方法定位：reinforcement learning fine-tuning / consistency policy
- 任务：VLA 模型的强化微调和一致性策略学习
- 核心贡献：用 reinforced fine-tuning 与 consistency policy 结合，让 VLA 在任务反馈下提升成功率并保持动作一致性。
- 方法摘要：ConRFT 将 RL fine-tuning 用于 VLA，并引入 consistency policy 来缓解强化更新导致的策略不稳定。它是机器人 VLA 后训练从 BC 走向 RL feedback 的代表。
- 预训练信号：pretrained VLA + task feedback
- RL 创新：reinforced fine-tuning with consistency policy
- 动作接口：VLA action
- 评测摘要：RSS 摘要报告 ConRFT 在 LIBERO benchmark 达到 96.3% 成功率，在 SimplerEnv 比 OpenVLA-OFT 提升约 144%，真实机器人效率提升约 1.9x。
- 局限：RL fine-tuning 的奖励/成功信号和探索成本仍限制真实机器人规模化。
- 来源：https://www.roboticsproceedings.org/rss21/p019.html

### FAST: Efficient Action Tokenization for Vision-Language-Action Models

- Venue：RSS 2025；Tier：tier_1；优先级：P0；质量分：0.883
- 方法定位：action representation learning / VLA pretraining component
- 任务：VLA 连续动作序列的高效 tokenization
- 核心贡献：提出面向 VLA 的高效动作 tokenization，降低连续动作表示的序列长度和训练/推理成本。
- 方法摘要：FAST 针对 VLA 中 action token 过长、离散化粗糙或控制低效的问题，设计更紧凑的动作 tokenizer。它是模型结构组件论文，但直接影响 VLA 的可扩展训练和部署。
- 预训练信号：robot action trajectories
- RL 创新：none；核心是 action tokenizer
- 动作接口：language-tokenized action / efficient action tokens
- 评测摘要：论文报告 FAST 在保持任务成功率的同时提升动作 tokenization/推理效率；具体效率和成功率见 RSS 论文。
- 局限：主要解决动作接口，不单独提供完整通用策略训练范式。
- 来源：https://www.roboticsproceedings.org/rss21/p012.html

### Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success

- Venue：RSS 2025；Tier：tier_1；优先级：P0；质量分：0.877
- 方法定位：VLA supervised fine-tuning / policy optimization
- 任务：VLA 模型微调、执行速度和成功率优化
- 核心贡献：系统研究 VLA fine-tuning 策略，强调不仅要优化成功率，还要优化机器人执行速度和控制效率。
- 方法摘要：该工作围绕 OpenVLA 等模型设计微调策略和评测，比较不同 fine-tuning choices 对成功率、速度和部署成本的影响。它把 VLA 从 foundation model 训练推进到实际任务适配问题。
- 预训练信号：OpenVLA pretrained robot trajectories
- RL 创新：fine-tuning for speed-success tradeoff; primarily supervised/policy fine-tuning
- 动作接口：VLA action / continuous action chunk
- 评测摘要：RSS 摘要和论文报告 fine-tuning 可改善速度-成功率权衡；具体数值见 RSS 论文和代码仓库。
- 局限：仍主要依赖任务级示教/微调数据；不是完全在线 RL。
- 来源：https://www.roboticsproceedings.org/rss21/p017.html, https://github.com/moojink/openvla-oft

### Latent Action Pretraining from Videos

- Venue：ICLR 2025；Tier：tier_1；优先级：P0；质量分：0.8778
- 方法定位：self-supervised video pretraining + latent action imitation
- 任务：从无动作视频学习可迁移机器人 action representation
- 核心贡献：从 action-free videos 中学习 latent action，再迁移到机器人控制，降低对昂贵机器人动作标签的依赖。
- 方法摘要：LAPA 对视频帧变化学习离散或连续 latent action 表示，再将该表示作为 downstream robot policy 的动作/技能接口。它把大量无动作视频转化为可用于控制的预训练资源。
- 预训练信号：action-free videos / latent dynamics
- RL 创新：none；核心是 latent action pretraining
- 动作接口：latent action
- 评测摘要：论文报告 latent action pretraining 在多个机器人任务上提升数据效率和成功率；具体数值见 ICLR/OpenReview。
- 局限：latent action 到真实机器人动作的 grounding 仍依赖少量有动作数据；视频域偏移会影响迁移。
- 来源：https://openreview.net/forum?id=VYOe2eBQeh

### RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning

- Venue：RSS 2025；Tier：tier_1；优先级：P1；质量分：0.838
- 方法定位：reinforcement learning data generation + policy distillation
- 任务：用 RL 生成数据并蒸馏到通用机器人策略
- 核心贡献：先用任务级 RL 生成高质量数据，再蒸馏到 generalist policy，缓解通用策略在精细任务中缺少高质量示教的问题。
- 方法摘要：RLDG 针对特定任务训练 RL expert 或数据生成策略，再将生成数据并入通用策略训练。它将 RL 的探索和优化能力作为数据引擎，而最终部署使用 generalist distilled policy。
- 预训练信号：robot trajectories + RL-generated data
- RL 创新：reinforcement learning from generated data / policy distillation
- 动作接口：continuous action
- 评测摘要：RSS 摘要报告 RLDG 在精密操作上显著提升 generalist policy，相比仅 imitation 数据训练更稳健；具体成功率见 RSS 论文。
- 局限：生成高质量 RL 数据仍依赖可用奖励和仿真/环境；扩展到开放真实任务需要成本控制。
- 来源：https://www.roboticsproceedings.org/rss21/p028.html, https://generalist-distillation.github.io/

### UniVLA: Learning to Act Anywhere with Task-centric Latent Actions

- Venue：RSS 2025；Tier：tier_1；优先级：P0；质量分：0.8598
- 方法定位：VLA pretraining + latent action representation learning
- 任务：跨机器人、跨场景任务中心 latent action VLA
- 核心贡献：提出 task-centric latent actions，把不同机器人动作映射到共享任务动作空间，提升 VLA 跨 embodiment 泛化。
- 方法摘要：UniVLA 将低层机器人动作抽象为任务中心 latent actions，使模型学习更接近任务语义的行动接口。它面向跨 embodiment 和跨场景行动能力，而非单一硬件控制器。
- 预训练信号：robot trajectories + latent action abstraction
- RL 创新：none；核心是 latent action VLA
- 动作接口：latent action
- 评测摘要：RSS 摘要报告 UniVLA 在多仿真和真实世界 benchmark 上用少于 1/20 的训练计算达到 SOTA，并在真实任务上相对 OpenVLA 提升约 20%。
- 局限：latent action 的可解释性和跨机器人动作映射质量仍是关键风险。
- 来源：https://www.roboticsproceedings.org/rss21/p014.html, https://arxiv.org/abs/2505.06111

### Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets

- Venue：RSS 2025；Tier：tier_1；优先级：P1；质量分：0.8462
- 方法定位：world model pretraining + video/action diffusion
- 任务：大规模机器人数据上的世界模型预训练和策略/动力学统一建模
- 核心贡献：耦合 video diffusion 与 action diffusion，在同一个 transformer 中统一表示 policy、forward dynamics、inverse dynamics 和 video generator。
- 方法摘要：UWM 使用共享 transformer 结合视觉扩散和动作扩散，使模型既能生成视频也能生成动作。统一建模让 action-free video pretraining 可以帮助机器人策略学习，是 video pretraining 和 control 的交叉路线。
- 预训练信号：video prediction + action diffusion + dynamics
- RL 创新：none；核心是 world model pretraining
- 动作接口：diffusion action
- 评测摘要：RSS 摘要报告 UWM 在 policy、inverse dynamics、forward dynamics 和 video generation 等多种 downstream 设置中有效；具体数值见 RSS 论文。
- 局限：多目标训练复杂；大模型预训练成本较高。
- 来源：https://www.roboticsproceedings.org/rss21/p015.html, https://weirdlabuw.github.io/uwm/

### pi0: A Vision-Language-Action Flow Model for General Robot Control

- Venue：RSS 2025；Tier：tier_1；优先级：P0；质量分：0.994
- 方法定位：VLA pretraining + flow matching action modeling
- 任务：通用机器人控制、多任务操作和高频连续动作生成
- 核心贡献：用 flow matching/action chunking 构建 VLA policy，提升通用机器人控制中连续动作生成的表达力。
- 方法摘要：pi0 将 VLA 表示与 flow model 动作生成结合，对未来动作 chunk 建模。相比逐 token 语言化动作，它更强调连续控制的平滑性和高频 action sequence 表达。
- 预训练信号：multi-robot trajectories + vision-language data
- RL 创新：none in base model；action modeling innovation dominates
- 动作接口：flow action
- 评测摘要：RSS 页面和论文报告 pi0 在多种真实机器人任务上展示高成功率和跨任务泛化；具体任务结果见 RSS 论文。
- 局限：训练数据和部分实现细节未完全开放；大规模真实机器人数据门槛高。
- 来源：https://www.roboticsproceedings.org/rss21/p010.html, https://www.physicalintelligence.company/blog/pi0

### Disentangled Robot Learning via Separate Forward and Inverse Dynamics Pretraining

- Venue：ICLR 2026；Tier：tier_1；优先级：P1；质量分：0.8177
- 方法定位：dynamics pretraining + imitation/policy learning
- 任务：机器人 forward/inverse dynamics 预训练和策略迁移
- 核心贡献：将 forward dynamics 与 inverse dynamics 预训练解耦，减少 joint dynamics-policy modeling 的干扰，提升策略学习迁移。
- 方法摘要：DeFI 分别学习 forward dynamics 表示和 inverse dynamics/action inference 表示，再组合用于策略学习。它回应了 world model/VLA 中常见的联合建模问题，强调结构化预训练目标。
- 预训练信号：forward dynamics + inverse dynamics
- RL 创新：none；核心是 dynamics pretraining structure
- 动作接口：continuous action via inverse dynamics
- 评测摘要：OpenReview 摘要报告 DeFI 在 CALVIN 平均任务长度 4.51、SimplerEnv 成功率 51.2%、真实世界任务成功率 81.3%，优于若干 baseline。
- 局限：2026 新工作，作者和代码细节仍需随正式版本复核；依赖预训练数据覆盖。
- 来源：https://openreview.net/forum?id=DdrsHWobR1

### Translating Flow to Policy via Hindsight Online Imitation

- Venue：ICLR 2026；Tier：tier_1；优先级：P1；质量分：0.8237
- 方法定位：flow model pretraining + online imitation learning
- 任务：把 flow 生成模型迁移为机器人策略
- 核心贡献：提出 hindsight flow-conditioned online imitation，把强 flow model 翻译成可执行策略，并通过在线交互修正 covariate shift。
- 方法摘要：HinFlow 先利用 flow model 生成或评估目标轨迹，再通过 hindsight online imitation 将其转换成策略。它瞄准 video/flow model 到 policy 的转换瓶颈，减少直接 RL 的负担。
- 预训练信号：flow trajectory/model prior
- RL 创新：online imitation as RL-light adaptation; not value-based RL
- 动作接口：flow action
- 评测摘要：OpenReview 摘要报告 HinFlow 在 RLBench 和 CALVIN 上超过 Diffusion Policy / 3D Diffuser Actor / GR-1 / UniPi 等 baseline，并在真实机器人任务上超过 2x。
- 局限：2026 新工作，长期社区复现和真实机器人广泛评测仍待观察。
- 来源：https://openreview.net/forum?id=vnJjr3QIrp

