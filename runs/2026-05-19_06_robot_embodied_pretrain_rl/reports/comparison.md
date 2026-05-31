# 机器人具身预训练与强化学习论文横向对比

## 对比矩阵

| 论文 | 年份 | Venue | 方法家族 | 预训练信号 | RL 创新 | 动作接口 | 任务/评测 | 代码 | 精读 |
|---|---:|---|---|---|---|---|---|---|---|
| Language to Rewards for Robotic Skill Synthesis | 2023 | CoRL 2023 | LLM reward synthesis + reinforcement learning | LLM code/language pretraining + simulator rollouts | language-to-reward translation for downstream RL | continuous control optimized by RL | robot manipulation tasks [uncertain] | partial | P0 |
| Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language Robotic Manipulation | 2023 | CoRL 2023 | offline RL / value-based RL | offline robot trajectories | scalable offline Q-learning with transformer and action discretization | Q bins | Google real robot manipulation tasks | no | P0 |
| RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control | 2023 | CoRL 2023 | VLA 预训练 + 行为克隆式 robot action fine-tuning | web VLM + robot trajectories | none；主要是 VLA supervised policy learning | language-tokenized action | Google Robotics real-world manipulation tasks | no | P0 |
| PaLM-E: An Embodied Multimodal Language Model | 2023 | ICML 2023 | web-scale 多模态预训练 + 机器人任务监督微调 | web-scale VLM/LLM + robot trajectories | none；主要贡献是多模态具身预训练 | language-conditioned high-level action | 具身问答、mobile manipulation、桌面操作任务 | no | P0 |
| Diffusion Policy: Visuomotor Policy Learning via Action Diffusion | 2023 | RSS 2023 | imitation learning / behavior cloning with diffusion | robot trajectories | none；核心是动作扩散式 IL | diffusion action | Push-T, Robomimic, real-world manipulation | yes | P0 |
| OpenVLA: An Open-Source Vision-Language-Action Model | 2024 | CoRL 2024 | VLA pretraining / supervised fine-tuning on robot trajectories | open VLM + robot trajectories | none in base paper；后续用于 RL fine-tuning | language-tokenized / VLA action | LIBERO, real robot manipulation, Open X-style evaluations [uncertain full list] | yes | P0 |
| Eureka: Human-Level Reward Design via Coding Large Language Models | 2024 | ICLR 2024 | online RL + LLM reward synthesis | LLM code pretraining + simulator feedback | LLM-generated reward + evolutionary reward search | continuous control optimized by RL | Isaac Gym manipulation and locomotion tasks | yes | P0 |
| GR-1: Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation | 2024 | ICLR 2024 | self-supervised video generative pretraining + imitation learning | large-scale video generative prediction | none；核心是视频预训练到策略迁移 | continuous action | CALVIN / real manipulation tasks [uncertain] | partial | P0 |
| LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks | 2024 | ICLR 2024 | reinforcement learning fine-tuning of LLM policy | LLM language pretraining | RL fine-tuning transforms LLM into embodied policy | language-tokenized high-level action | embodied AI task suites [uncertain] | partial | P0 |
| Open X-Embodiment: Robotic Learning Datasets and RT-X Models | 2024 | ICRA 2024 | large-scale behavior cloning / multi-task policy pretraining | robot trajectories across embodiments | none；核心是大规模多任务策略预训练 | heterogeneous normalized action / action token | Open X-Embodiment evaluation suites | yes | P0 |
| Any2Policy: Learning Visuomotor Policies with Any-Modality Prompts | 2024 | NeurIPS 2024 | multi-modal prompt pretraining + imitation learning | multi-modal prompts + robot trajectories | none；核心是多模态条件策略预训练 | continuous action | robot manipulation prompt-conditioned benchmarks [uncertain] | partial | P0 |
| Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers | 2024 | NeurIPS 2024 | heterogeneous transformer pretraining + imitation / policy learning | robot trajectories with vision and proprioception | none；核心是预训练 scaling | continuous action | heterogeneous robot control benchmarks [uncertain] | partial | P0 |
| Any-Point Trajectory Modeling for Policy Learning | 2024 | RSS 2024 | trajectory representation pretraining + imitation learning | robot trajectories | none；核心是 trajectory pretraining / IL | continuous action / trajectory segment | robot manipulation policy learning benchmarks [uncertain] | partial | P0 |
| Octo: An Open-Source Generalist Robot Policy | 2024 | RSS 2024 | multi-task behavior cloning / robot policy pretraining | robot trajectories | none；后续可作为 RL fine-tuning backbone | continuous action chunk | Open X-Embodiment, LIBERO, real robot tasks [uncertain full list] | yes | P0 |
| Latent Action Pretraining from Videos | 2025 | ICLR 2025 | self-supervised video pretraining + latent action imitation | action-free videos / latent dynamics | none；核心是 latent action pretraining | latent action | robot manipulation benchmarks [uncertain] | partial | P0 |
| ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy | 2025 | RSS 2025 | reinforcement learning fine-tuning / consistency policy | pretrained VLA + task feedback | reinforced fine-tuning with consistency policy | VLA action | LIBERO, SimplerEnv, real robot tasks | partial | P1 |
| FAST: Efficient Action Tokenization for Vision-Language-Action Models | 2025 | RSS 2025 | action representation learning / VLA pretraining component | robot action trajectories | none；核心是 action tokenizer | language-tokenized action / efficient action tokens | VLA manipulation evaluations [uncertain] | partial | P0 |
| Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success | 2025 | RSS 2025 | VLA supervised fine-tuning / policy optimization | OpenVLA pretrained robot trajectories | fine-tuning for speed-success tradeoff; primarily supervised/policy fine-tuning | VLA action / continuous action chunk | LIBERO and real robot tasks [uncertain] | yes | P0 |
| RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning | 2025 | RSS 2025 | reinforcement learning data generation + policy distillation | robot trajectories + RL-generated data | reinforcement learning from generated data / policy distillation | continuous action | robot manipulation benchmarks [uncertain] | partial | P1 |
| UniVLA: Learning to Act Anywhere with Task-centric Latent Actions | 2025 | RSS 2025 | VLA pretraining + latent action representation learning | robot trajectories + latent action abstraction | none；核心是 latent action VLA | latent action | LIBERO, CALVIN, real-world robot tasks [uncertain] | partial | P0 |
| Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets | 2025 | RSS 2025 | world model pretraining + video/action diffusion | video prediction + action diffusion + dynamics | none；核心是 world model pretraining | diffusion action | robot manipulation datasets [uncertain] | partial | P1 |
| pi0: A Vision-Language-Action Flow Model for General Robot Control | 2025 | RSS 2025 | VLA pretraining + flow matching action modeling | multi-robot trajectories + vision-language data | none in base model；action modeling innovation dominates | flow action | real-world robot control tasks [uncertain] | no | P0 |
| Disentangled Robot Learning via Separate Forward and Inverse Dynamics Pretraining | 2026 | ICLR 2026 | dynamics pretraining + imitation/policy learning | forward dynamics + inverse dynamics | none；核心是 dynamics pretraining structure | continuous action via inverse dynamics | CALVIN, SimplerEnv, real robot tasks | partial | P1 |
| Translating Flow to Policy via Hindsight Online Imitation | 2026 | ICLR 2026 | flow model pretraining + online imitation learning | flow trajectory/model prior | online imitation as RL-light adaptation; not value-based RL | flow action | RLBench, CALVIN, real robot tasks | partial | P1 |

## 维度分析

### 方法家族
- LLM reward synthesis + reinforcement learning: 1 篇
- offline RL / value-based RL: 1 篇
- VLA 预训练 + 行为克隆式 robot action fine-tuning: 1 篇
- web-scale 多模态预训练 + 机器人任务监督微调: 1 篇
- imitation learning / behavior cloning with diffusion: 1 篇
- VLA pretraining / supervised fine-tuning on robot trajectories: 1 篇
- online RL + LLM reward synthesis: 1 篇
- self-supervised video generative pretraining + imitation learning: 1 篇
- reinforcement learning fine-tuning of LLM policy: 1 篇
- large-scale behavior cloning / multi-task policy pretraining: 1 篇
- multi-modal prompt pretraining + imitation learning: 1 篇
- heterogeneous transformer pretraining + imitation / policy learning: 1 篇
- trajectory representation pretraining + imitation learning: 1 篇
- multi-task behavior cloning / robot policy pretraining: 1 篇
- self-supervised video pretraining + latent action imitation: 1 篇
- reinforcement learning fine-tuning / consistency policy: 1 篇
- action representation learning / VLA pretraining component: 1 篇
- VLA supervised fine-tuning / policy optimization: 1 篇
- reinforcement learning data generation + policy distillation: 1 篇
- VLA pretraining + latent action representation learning: 1 篇
- world model pretraining + video/action diffusion: 1 篇
- VLA pretraining + flow matching action modeling: 1 篇
- dynamics pretraining + imitation/policy learning: 1 篇
- flow model pretraining + online imitation learning: 1 篇

### 动作接口
- continuous action: 4 篇
- continuous control optimized by RL: 2 篇
- diffusion action: 2 篇
- latent action: 2 篇
- flow action: 2 篇
- Q bins: 1 篇
- language-tokenized action: 1 篇
- language-conditioned high-level action: 1 篇
- language-tokenized / VLA action: 1 篇
- language-tokenized high-level action: 1 篇
- heterogeneous normalized action / action token: 1 篇
- continuous action / trajectory segment: 1 篇
- continuous action chunk: 1 篇
- VLA action: 1 篇
- language-tokenized action / efficient action tokens: 1 篇
- VLA action / continuous action chunk: 1 篇
- continuous action via inverse dynamics: 1 篇

### 强化学习相关论文
- 显式 RL / RL fine-tuning / RL data generation / reward synthesis: 8/24 篇
  - Language to Rewards for Robotic Skill Synthesis: language-to-reward translation for downstream RL
  - Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language Robotic Manipulation: scalable offline Q-learning with transformer and action discretization
  - Eureka: Human-Level Reward Design via Coding Large Language Models: LLM-generated reward + evolutionary reward search
  - LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks: RL fine-tuning transforms LLM into embodied policy
  - ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy: reinforced fine-tuning with consistency policy
  - Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success: fine-tuning for speed-success tradeoff; primarily supervised/policy fine-tuning
  - RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning: reinforcement learning from generated data / policy distillation
  - Translating Flow to Policy via Hindsight Online Imitation: online imitation as RL-light adaptation; not value-based RL

### 关键发现
- VLA 主线已经从 RT-2 的 action token 迁移到 OpenVLA/pi0 的开放模型和 flow/action chunking。
- RL 的位置在变化：2023 年是 Q-Transformer/Language-to-Rewards 这类直接控制或 reward synthesis，2025 年转向 VLA 后训练、consistency fine-tuning 和 RL-generated data。
- 视频/latent action/world model 预训练正在试图摆脱纯机器人动作数据瓶颈，但核心风险仍是 action grounding。
- 真正的通用策略不只依赖模型规模，也依赖 action interface：diffusion、flow、latent action、FAST tokenization 分别服务不同控制假设。
