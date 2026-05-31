# 机器人具身预训练与强化学习方向全景报告

## 1. 研究背景与问题定义

2023-2026 年机器人具身智能的核心问题已经从“单任务策略能否跑通”转向“如何把跨任务、跨机器人、跨模态的数据变成可复用策略”。本 run 聚焦可迁移学习方法，因此排除了机器人本体、机械结构和平台工程论文。

- 覆盖论文：24 篇
- 时间跨度：2023-2026
- 质量约束：全部为 tier_1 venue accepted 论文

## 2. 方法分类与演进

### trajectory/action representation (6 篇)
- **Diffusion Policy: Visuomotor Policy Learning via Action Diffusion** (RSS 2023): 用条件扩散模型表示动作序列，解决机器人示教数据中多峰动作分布和动作序列一致性问题。
- **Any-Point Trajectory Modeling for Policy Learning** (RSS 2024): 提出任意点到任意点的 trajectory modeling，使策略学习能从轨迹中挖掘更密集、更灵活的监督信号。
- **Any2Policy: Learning Visuomotor Policies with Any-Modality Prompts** (NeurIPS 2024): 把语言、图像、轨迹等不同 prompt 形式统一为 policy conditioning，使机器人策略能用任意模态指定任务。
- **Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers** (NeurIPS 2024): 研究异构预训练 Transformer 如何统一 proprioception 与视觉输入，并给出机器人控制中的 scaling evidence。
- **FAST: Efficient Action Tokenization for Vision-Language-Action Models** (RSS 2025): 提出面向 VLA 的高效动作 tokenization，降低连续动作表示的序列长度和训练/推理成本。
- **UniVLA: Learning to Act Anywhere with Task-centric Latent Actions** (RSS 2025): 提出 task-centric latent actions，把不同机器人动作映射到共享任务动作空间，提升 VLA 跨 embodiment 泛化。

### RL fine-tuning / reward synthesis / RL-generated data (7 篇)
- **Language to Rewards for Robotic Skill Synthesis** (CoRL 2023): 将自然语言任务说明转换为 reward functions，再通过 RL 合成机器人技能，是 LLM reward design 的早期代表。
- **Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language Robotic Manipulation** (CoRL 2023): 把 Transformer 与离散化 Q-learning 结合，使大规模离线机器人数据可用于 value-based manipulation policy 学习。
- **Eureka: Human-Level Reward Design via Coding Large Language Models** (ICLR 2024): 让 LLM 生成 reward code，并通过 evolutionary search/reflection 迭代奖励，使 RL 在大量任务上达到或超过人类设计奖励。
- **LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks** (ICLR 2024): 通过 RL 将 LLM 适配为可泛化具身策略，强调 LLM 可直接承担 policy 而不只是高层 planner。
- **ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy** (RSS 2025): 用 reinforced fine-tuning 与 consistency policy 结合，让 VLA 在任务反馈下提升成功率并保持动作一致性。
- **RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning** (RSS 2025): 先用任务级 RL 生成高质量数据，再蒸馏到 generalist policy，缓解通用策略在精细任务中缺少高质量示教的问题。
- **Translating Flow to Policy via Hindsight Online Imitation** (ICLR 2026): 提出 hindsight flow-conditioned online imitation，把强 flow model 翻译成可执行策略，并通过在线交互修正 covariate shift。

### VLA / generalist robot policy (7 篇)
- **PaLM-E: An Embodied Multimodal Language Model** (ICML 2023): 提出 embodied multimodal language model，把视觉、语言和具身观测接入 PaLM，使 web-scale 语义知识能迁移到机器人任务推理。
- **RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control** (CoRL 2023): 把机器人动作离散化为 token 并与 web-scale VLM 联合训练，证明网页语义知识能迁移到真实机器人控制。
- **Octo: An Open-Source Generalist Robot Policy** (RSS 2024): 发布开放 generalist robot policy 和训练管线，为后续开放 VLA 和通用策略研究提供强基线。
- **Open X-Embodiment: Robotic Learning Datasets and RT-X Models** (ICRA 2024): 汇聚多机构跨 embodiment 数据集并训练 RT-X 模型，验证跨机器人数据合训可提升策略泛化。
- **OpenVLA: An Open-Source Vision-Language-Action Model** (CoRL 2024): 训练并开源 7B 级 VLA 模型和微调栈，使研究社区拥有可复用的 vision-language-action baseline。
- **Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success** (RSS 2025): 系统研究 VLA fine-tuning 策略，强调不仅要优化成功率，还要优化机器人执行速度和控制效率。
- **pi0: A Vision-Language-Action Flow Model for General Robot Control** (RSS 2025): 用 flow matching/action chunking 构建 VLA policy，提升通用机器人控制中连续动作生成的表达力。

### video / latent action / world model pretraining (4 篇)
- **GR-1: Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation** (ICLR 2024): 将大规模视频生成式预训练引入机器人操作策略，利用未来帧预测/生成信号改善视觉控制。
- **Latent Action Pretraining from Videos** (ICLR 2025): 从 action-free videos 中学习 latent action，再迁移到机器人控制，降低对昂贵机器人动作标签的依赖。
- **Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets** (RSS 2025): 耦合 video diffusion 与 action diffusion，在同一个 transformer 中统一表示 policy、forward dynamics、inverse dynamics 和 video generator。
- **Disentangled Robot Learning via Separate Forward and Inverse Dynamics Pretraining** (ICLR 2026): 将 forward dynamics 与 inverse dynamics 预训练解耦，减少 joint dynamics-policy modeling 的干扰，提升策略学习迁移。

## 3. 时间线与趋势

### 2023
- **Diffusion Policy: Visuomotor Policy Learning via Action Diffusion** (RSS 2023): robot trajectories；none；核心是动作扩散式 IL
- **Language to Rewards for Robotic Skill Synthesis** (CoRL 2023): LLM code/language pretraining + simulator rollouts；language-to-reward translation for downstream RL
- **PaLM-E: An Embodied Multimodal Language Model** (ICML 2023): web-scale VLM/LLM + robot trajectories；none；主要贡献是多模态具身预训练
- **Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language Robotic Manipulation** (CoRL 2023): offline robot trajectories；scalable offline Q-learning with transformer and action discretization
- **RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control** (CoRL 2023): web VLM + robot trajectories；none；主要是 VLA supervised policy learning

### 2024
- **Any-Point Trajectory Modeling for Policy Learning** (RSS 2024): robot trajectories；none；核心是 trajectory pretraining / IL
- **Any2Policy: Learning Visuomotor Policies with Any-Modality Prompts** (NeurIPS 2024): multi-modal prompts + robot trajectories；none；核心是多模态条件策略预训练
- **Eureka: Human-Level Reward Design via Coding Large Language Models** (ICLR 2024): LLM code pretraining + simulator feedback；LLM-generated reward + evolutionary reward search
- **GR-1: Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation** (ICLR 2024): large-scale video generative prediction；none；核心是视频预训练到策略迁移
- **LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks** (ICLR 2024): LLM language pretraining；RL fine-tuning transforms LLM into embodied policy
- **Octo: An Open-Source Generalist Robot Policy** (RSS 2024): robot trajectories；none；后续可作为 RL fine-tuning backbone
- **Open X-Embodiment: Robotic Learning Datasets and RT-X Models** (ICRA 2024): robot trajectories across embodiments；none；核心是大规模多任务策略预训练
- **OpenVLA: An Open-Source Vision-Language-Action Model** (CoRL 2024): open VLM + robot trajectories；none in base paper；后续用于 RL fine-tuning
- **Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers** (NeurIPS 2024): robot trajectories with vision and proprioception；none；核心是预训练 scaling

### 2025
- **ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy** (RSS 2025): pretrained VLA + task feedback；reinforced fine-tuning with consistency policy
- **FAST: Efficient Action Tokenization for Vision-Language-Action Models** (RSS 2025): robot action trajectories；none；核心是 action tokenizer
- **Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success** (RSS 2025): OpenVLA pretrained robot trajectories；fine-tuning for speed-success tradeoff; primarily supervised/policy fine-tuning
- **Latent Action Pretraining from Videos** (ICLR 2025): action-free videos / latent dynamics；none；核心是 latent action pretraining
- **RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning** (RSS 2025): robot trajectories + RL-generated data；reinforcement learning from generated data / policy distillation
- **UniVLA: Learning to Act Anywhere with Task-centric Latent Actions** (RSS 2025): robot trajectories + latent action abstraction；none；核心是 latent action VLA
- **Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets** (RSS 2025): video prediction + action diffusion + dynamics；none；核心是 world model pretraining
- **pi0: A Vision-Language-Action Flow Model for General Robot Control** (RSS 2025): multi-robot trajectories + vision-language data；none in base model；action modeling innovation dominates

### 2026
- **Disentangled Robot Learning via Separate Forward and Inverse Dynamics Pretraining** (ICLR 2026): forward dynamics + inverse dynamics；none；核心是 dynamics pretraining structure
- **Translating Flow to Policy via Hindsight Online Imitation** (ICLR 2026): flow trajectory/model prior；online imitation as RL-light adaptation; not value-based RL

## 4. 评测现状

- 主流评测正在从单一 manipulation benchmark 转向 LIBERO、CALVIN、SimplerEnv、RLBench、Open X-Embodiment 和真实机器人混合评测。
- 2025 年 RSS 论文明显更重视真实机器人任务和部署指标，例如速度、成功率、动作稳定性，而不只是离线 imitation loss。
- 目前评测仍不统一：不同论文使用不同机器人、动作空间和任务集，横向比较时更应该看趋势与 ablation，而不是孤立成功率。

## 5. 关键发现

1. **VLA 已经成为主干范式**：RT-2 证明 web knowledge 可迁移到 robot action，OpenVLA/Octo 让开放基线可复现，pi0/FAST/UniVLA 进一步围绕动作接口优化。
2. **RL 没有消失，而是后移**：通用策略先靠大规模 BC/预训练获得能力，再通过 reward synthesis、RL fine-tuning 或 RL-generated data 补精细技能。
3. **视频预训练正在变成第二数据源**：GR-1、LAPA、Unified World Models、HinFlow、DeFI 都在解决 action-labeled robot data 稀缺问题。
4. **动作接口是 2025-2026 的主战场**：diffusion、flow、latent action、efficient action tokens、inverse dynamics 分别代表不同的连续控制抽象。

## 6. 研究空白与机会

- **统一评测缺失**：VLA、world model、RLFT 论文常用不同 benchmark，缺少标准化 speed/success/generalization tradeoff。
- **RL feedback 成本高**：ConRFT/RLDG 显示 RL 有价值，但真实机器人在线探索成本仍是主要瓶颈。
- **latent action 可解释性不足**：latent/flow/action token 能提升性能，但失败时难以诊断动作语义。
- **视频到动作 grounding 未解决**：action-free video pretraining 很有潜力，但仍需要少量动作数据完成 grounding。
- **跨 embodiment 泛化仍脆弱**：Open X/Octo/OpenVLA 证明数据多样性有用，但不同动作空间、控制频率和末端执行器仍造成迁移障碍。

## 7. 推荐精读列表

1. RT-2 -> Open X-Embodiment -> Octo -> OpenVLA -> pi0：通用策略主线。
2. Q-Transformer -> Language to Rewards -> Eureka -> ConRFT/RLDG：RL 与 reward 后训练主线。
3. Diffusion Policy -> FAST -> UniVLA -> Unified World Models：动作接口主线。
4. GR-1 -> LAPA -> HinFlow -> DeFI：视频/latent/dynamics 预训练主线。
