# 2023-2026 机器人具身智能高质量论文检索：预训练与强化学习创新

检索日期：2026-05-19  
范围：2023-01-01 至 2026-05-19  
路由：`robot-learning + embodied-intelligence + llm-vla`  
过滤原则：保留策略预训练、VLA/通用策略、RL 后训练、奖励设计、自动课程、动作表示和世界模型论文；排除机器人机械结构、本体设计、硬件平台介绍类论文。

## 筛选摘要

`paper_screen.py` 结果：

| 指标 | 数值 |
|---|---:|
| 输入候选 | 24 |
| 版本家族合并后 | 24 |
| Accepted | 24 |
| Override | 0 |
| Tier cut | 0 |
| Citation cut | 0 |
| tier_1+2 占比 | 100% |

结论：本轮主 reading list 全部来自项目白名单 tier_1 venue（ICML / ICLR / NeurIPS / CoRL / RSS / ICRA），没有 arXiv-only 论文进入主列表。

## 关键判断

1. 2023-2024 的核心转折是从“VLM/LLM 做 planner”转向“VLM/LLM 直接输出或条件化 robot action”。代表线索是 PaLM-E -> RT-2 -> Open X-Embodiment / Octo -> OpenVLA。
2. 预训练创新正在从 robot trajectory imitation 扩展到 video / latent action / world model：GR-1、Any-Point Trajectory Modeling、LAPA、Unified World Models、HinFlow、DeFI 是这一条线的重点。
3. RL 创新主要集中在三类：离线 RL/Q-learning（Q-Transformer）、LLM reward synthesis（Language to Rewards、Eureka）、VLA 后训练和 RL 数据生成（OpenVLA-OFT、ConRFT、RLDG）。
4. 2025-2026 的重点不再只是“大模型更大”，而是 action interface 和后训练机制：pi0 的 flow action、FAST 的 action tokenization、UniVLA 的 latent action、ConRFT/RLDG 的 RL fine-tuning。

## 推荐阅读路线

先读通用策略主线：RT-2、Open X-Embodiment、Octo、OpenVLA、pi0。  
再读 RL 主线：Q-Transformer、Language to Rewards、Eureka、OpenVLA-OFT、ConRFT、RLDG。  
最后读预训练机制：GR-1、Any-Point Trajectory Modeling、LAPA、Unified World Models、HinFlow、DeFI。  
如果只想快速建立 action representation 背景，读 Diffusion Policy、FAST、UniVLA。

## Reading List

| 优先级 | 论文 | Venue | 方向 | 为什么重要 | 来源 |
|---|---|---|---|---|---|
| P0 | OpenVLA: An Open-Source Vision-Language-Action Model | CoRL 2024 | VLA/通用策略 | 开源 VLA 关键基线，后续 fine-tuning 和 RL 后训练大量围绕它展开。 | [arXiv](https://arxiv.org/abs/2406.09246) |
| P0 | pi0: A Vision-Language-Action Flow Model for General Robot Control | RSS 2025 | VLA/动作生成 | 将 VLA 与 flow/action chunking 结合，是 2025 通用机器人控制的重要模型。 | [RSS](https://www.roboticsproceedings.org/rss21/p010.html) |
| P0 | RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control | CoRL 2023 | VLA/网页知识迁移 | 证明 web-scale VLM 知识可以通过 action token 迁移到机器人控制。 | [arXiv](https://arxiv.org/abs/2307.15818) |
| P0 | Open X-Embodiment: Robotic Learning Datasets and RT-X Models | ICRA 2024 | 跨机器人数据 | 跨 embodiment 数据合训和 RT-X 模型，是通用机器人策略的数据锚点。 | [arXiv](https://arxiv.org/abs/2310.08864) |
| P0 | Octo: An Open-Source Generalist Robot Policy | RSS 2024 | 通用策略 | 开放通用机器人策略，连接 Open X 数据和后续开放 VLA。 | [RSS](https://www.roboticsproceedings.org/rss20/p037.html) |
| P0 | Eureka: Human-Level Reward Design via Coding Large Language Models | ICLR 2024 | LLM 奖励/RL | 用 LLM 自动生成 reward code 并通过 RL 学技能，是 reward synthesis 的标志性工作。 | [OpenReview](https://openreview.net/forum?id=IEduRUO55F) |
| P0 | Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language Robotic Manipulation | CoRL 2023 | 离线 RL | 将 Q-learning 与 Transformer/action bins 结合，是 VLA 前后都值得读的 RL control 方案。 | [arXiv](https://arxiv.org/abs/2309.10150) |
| P0 | Language to Rewards for Robotic Skill Synthesis | CoRL 2023 | LLM 奖励/RL | 语言任务转 reward，再由 RL 合成技能，是 Eureka 之前的重要前置线索。 | [arXiv](https://arxiv.org/abs/2306.08647) |
| P0 | GR-1: Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation | ICLR 2024 | 视频预训练 | 把视频生成式预训练用于视觉机器人操作，打开 video pretraining -> control 的方向。 | [OpenReview](https://openreview.net/forum?id=NxoFmGgWC9) |
| P0 | PaLM-E: An Embodied Multimodal Language Model | ICML 2023 | 具身多模态预训练 | VLM/LLM 融合具身观测和机器人任务的早期代表。 | [PMLR](https://proceedings.mlr.press/v202/driess23a.html) |
| P0 | Any-Point Trajectory Modeling for Policy Learning | RSS 2024 | 轨迹预训练 | 学任意轨迹点之间的条件化模型，增强策略学习的数据利用方式。 | [RSS](https://www.roboticsproceedings.org/rss20/p023.html) |
| P0 | Diffusion Policy: Visuomotor Policy Learning via Action Diffusion | RSS 2023 | 动作生成 | 扩散式动作序列建模是后续 robot policy / VLA action head 的强基线。 | [RSS](https://www.roboticsproceedings.org/rss19/p026.html) |
| P0 | LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks | ICLR 2024 | LLM policy/RL | 用 RL 适配 LLM 为具身策略，强调 LLM 不只是 planner，也可以承载 policy。 | [arXiv](https://arxiv.org/abs/2310.17722) |
| P0 | FAST: Efficient Action Tokenization for Vision-Language-Action Models | RSS 2025 | 动作 tokenization | 解决 VLA 连续动作 tokenization 效率问题，是 action interface 基础组件。 | [RSS](https://www.roboticsproceedings.org/rss21/p012.html) |
| P0 | Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers | NeurIPS 2024 | 视觉-本体预训练 | 研究预训练 Transformer 在 proprioception+vision 控制中的扩展规律。 | [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html) |
| P0 | Latent Action Pretraining from Videos | ICLR 2025 | latent action 预训练 | 从无动作标注视频中学 latent action，降低机器人动作数据依赖。 | [OpenReview](https://openreview.net/forum?id=VYOe2eBQeh) |
| P0 | Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success | RSS 2025 | VLA 后训练 | 系统研究 VLA fine-tuning 的成功率和执行速度权衡，是 VLA 落地关键论文。 | [RSS](https://www.roboticsproceedings.org/rss21/p017.html) |
| P0 | Learning to Act Anywhere with Task-centric Latent Actions | RSS 2025 | latent action/VLA | 用 task-centric latent actions 提升跨任务行动能力。 | [RSS](https://www.roboticsproceedings.org/rss21/p014.html) |
| P0 | Any2Policy: Learning Visuomotor Policies with Any-Modality Prompts | NeurIPS 2024 | 多模态 prompt policy | 统一多种 prompt 到 visuomotor policy conditioning，扩展任务接口。 | [OpenReview](https://openreview.net/forum?id=8lcW9ltJx9) |
| P1 | Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets | RSS 2025 | 世界模型预训练 | 用统一模型耦合 video diffusion 和 action diffusion，支持 action-free video pretraining。 | [RSS](https://www.roboticsproceedings.org/rss21/p015.html) |
| P1 | ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy | RSS 2025 | VLA RL fine-tuning | 将 reinforced fine-tuning 用于 VLA，并用 consistency policy 稳定训练。 | [RSS](https://www.roboticsproceedings.org/rss21/p019.html) |
| P1 | RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning | RSS 2025 | RL 数据生成/蒸馏 | 先用任务级 RL 生成高质量数据，再蒸馏到 generalist policy。 | [RSS](https://www.roboticsproceedings.org/rss21/p028.html) |
| P1 | Translating Flow to Policy via Hindsight Online Imitation | ICLR 2026 | flow-to-policy | 2026 新线索：把 flow model 转成 policy，并用 hindsight online imitation 在线适配。 | [OpenReview](https://openreview.net/forum?id=vnJjr3QIrp) |
| P1 | Disentangled Robot Learning via Separate Forward and Inverse Dynamics Pretraining | ICLR 2026 | dynamics 预训练 | 2026 新线索：解耦 forward/inverse dynamics 预训练，提升表征和策略迁移。 | [OpenReview](https://openreview.net/forum?id=EgDQoNTkgr) |

## 不纳入范围

本轮没有收录以下类型论文：

- 机器人机械结构、本体设计、手爪/腿足/执行器硬件设计论文。
- 只介绍新平台或新数据采集系统、缺少预训练/RL 方法创新的论文。
- 纯导航 benchmark、纯感知/分割/检测论文。
- arXiv-only VLA 技术报告；这些可以作为后续 frontier watch 单独扩展，但没有进入本轮主 reading list。

## 适合后续深挖的问题

1. VLA 后训练中，behavior cloning、offline RL、online RL、consistency fine-tuning 的收益边界在哪里？
2. latent action / flow action / action tokenization 哪种接口最适合高频连续控制？
3. action-free video pretraining 到真实机器人策略迁移时，瓶颈在表示、动作反演还是数据分布？
4. LLM reward synthesis 是否能稳定替代人工 reward engineering，还是只适合作为 reward proposal generator？
5. 通用策略的跨 embodiment 泛化到底来自模型规模、数据多样性，还是任务/动作接口设计？
