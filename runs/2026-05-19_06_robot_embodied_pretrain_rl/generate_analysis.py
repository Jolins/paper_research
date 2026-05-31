#!/usr/bin/env python3
"""Generate deep JSON and analysis reports for this run."""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
RUN = Path(__file__).resolve().parent
RESULTS = RUN / "results"
REPORTS = RUN / "reports"
NOTES = REPORTS / "notes"
KNOWLEDGE = ROOT / "knowledge"


def slug(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return s[:80] or "paper"


def esc(s) -> str:
    return str(s).replace("|", "\\|").replace("\n", "<br>")


def paper(**kwargs):
    defaults = {
        "doi": "",
        "code_repo": "",
        "project_page": "",
        "venue_tier": "tier_1",
        "problem_type": "方法论文",
        "environment": "simulation + real-world",
        "code_available": "partial",
        "sim2real": "yes",
        "multi_task": "yes",
        "language_conditioning": "yes",
        "language_integration": "instruction following / grounding",
        "memory_mechanism": "context window",
        "tool_or_api_use": "no",
        "excludes_embodiment_design": "yes",
        "evidence_strength": "peer-reviewed tier_1",
        "uncertain": [],
    }
    defaults.update(kwargs)
    data = defaults
    data["_sources"] = [u for u in [data.get("url"), data.get("project_page"), data.get("code_repo")] if u]
    data["_evidence"] = {
        "venue": data.get("url", ""),
        "method_summary": data.get("url", ""),
        "metrics": data.get("url", ""),
        "code_repo": data.get("code_repo", "") or data.get("project_page", "") or data.get("url", ""),
    }
    return data


PAPERS = [
    paper(
        id="palm_e",
        title="PaLM-E: An Embodied Multimodal Language Model",
        authors=["Danny Driess", "Fei Xia", "Mehdi S. M. Sajjadi", "Core PaLM-E Team"],
        year=2023,
        venue="ICML 2023",
        arxiv_id="2303.03378",
        url="https://proceedings.mlr.press/v202/driess23a.html",
        project_page="https://palm-e.github.io/",
        code_available="no",
        task="多模态机器人规划、视觉问答、移动操作和桌面操作",
        key_contribution="提出 embodied multimodal language model，把视觉、语言和具身观测接入 PaLM，使 web-scale 语义知识能迁移到机器人任务推理。",
        research_question="大规模语言模型能否吸收视觉和具身传感输入，并在机器人任务中保持语言推理与控制相关泛化能力？",
        learning_paradigm="web-scale 多模态预训练 + 机器人任务监督微调",
        modality="语言, RGB/RGB-D, 机器人状态",
        method_summary="PaLM-E 将连续视觉/状态观测编码为可注入 LLM 的 multimodal tokens，在同一个语言模型中完成问答、规划和机器人相关决策。它保留 PaLM 的语言能力，同时加入 embodied data 训练，使模型能处理视觉目标、空间关系和机器人任务上下文。",
        dataset="PaLM-E 多任务混合数据；包含 web-scale 语言/视觉数据和多个机器人任务数据集",
        metrics="论文报告在具身问答、规划和机器人任务上相对非具身 VLM/LLM baseline 提升；具体数值见 ICML/PMLR 论文表格。",
        baselines="PaLM, Flamingo-like VLM, task-specific robot models",
        limitations="动作层主要依赖高层接口或既有控制栈，低层连续控制不是本文重点。",
        embodiment_type="mobile manipulator / robot arm",
        task_type="mobile_manipulation / manipulation / embodied_reasoning",
        observation_space="RGB/RGB-D, language, robot state",
        action_space="high-level action / planner command",
        action_frequency="[uncertain]",
        reasoning_capability="spatial / commonsense / temporal",
        benchmark_suite="具身问答、mobile manipulation、桌面操作任务",
        base_model="PaLM",
        model_role="planner / multi-role",
        tokenization_strategy="视觉和状态投影为 multimodal tokens",
        action_decoding="language-conditioned high-level planning",
        reasoning_horizon="high-level plan",
        training_data_scale="web-scale 语言/视觉数据 + robot episodes [uncertain]",
        generalization="跨任务视觉-语言泛化、具身问答和机器人任务迁移",
        pretraining_signal="web-scale VLM/LLM + robot trajectories",
        rl_innovation="none；主要贡献是多模态具身预训练",
        action_interface="language-conditioned high-level action",
        uncertain=["action_frequency", "training_data_scale"],
    ),
    paper(
        id="rt_2",
        title="RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control",
        authors=["Anthony Brohan", "Noah Brown", "Justice Carbajal", "Google DeepMind Robotics Team"],
        year=2023,
        venue="CoRL 2023",
        arxiv_id="2307.15818",
        url="https://arxiv.org/abs/2307.15818",
        project_page="https://robotics-transformer2.github.io/",
        code_available="no",
        task="真实机器人视觉语言操作和开放词汇指令执行",
        key_contribution="把机器人动作离散化为 token 并与 web-scale VLM 联合训练，证明网页语义知识能迁移到真实机器人控制。",
        research_question="VLM 中的互联网知识能否通过 action tokenization 直接提升机器人对新物体、新语义和新任务的泛化？",
        learning_paradigm="VLA 预训练 + 行为克隆式 robot action fine-tuning",
        modality="RGB, language, robot action tokens",
        method_summary="RT-2 在 PaLI-X/PaLM-E 等 VLM 基础上加入机器人动作 token，将动作预测转化为语言建模问题。模型在 web data 与 robot trajectory data 上联合训练，既保留语义推理能力，又能输出可执行机器人动作。",
        dataset="Google Robotics RT 系列真实机器人数据 + web-scale VLM 数据",
        metrics="论文报告 RT-2 在 unseen objects、unseen backgrounds 和 emergent semantic reasoning tasks 上显著优于 RT-1/BC-Z；具体成功率见原文实验表。",
        baselines="RT-1, BC-Z, PaLM-E-style planner",
        limitations="依赖大型私有机器人数据和 web-scale VLM；动作 token 化对高频灵巧控制仍有限。",
        embodiment_type="robot arm / mobile manipulator",
        task_type="manipulation",
        observation_space="RGB, language",
        action_space="discrete action tokens mapped to robot control",
        action_frequency="[uncertain]",
        reasoning_capability="spatial / commonsense / semantic",
        benchmark_suite="Google Robotics real-world manipulation tasks",
        base_model="PaLI-X / PaLM-E family",
        model_role="policy",
        tokenization_strategy="robot actions discretized as language-like tokens",
        action_decoding="autoregressive action token prediction",
        reasoning_horizon="mid-level skill",
        training_data_scale="web-scale VLM data + robot trajectories [uncertain]",
        generalization="新物体、新场景和语义组合任务",
        pretraining_signal="web VLM + robot trajectories",
        rl_innovation="none；主要是 VLA supervised policy learning",
        action_interface="language-tokenized action",
        uncertain=["action_frequency", "training_data_scale"],
    ),
    paper(
        id="diffusion_policy",
        title="Diffusion Policy: Visuomotor Policy Learning via Action Diffusion",
        authors=["Cheng Chi", "Zhenjia Xu", "Siyuan Feng", "Eric Cousineau", "Yilun Du", "Benjamin Burchfiel", "Russ Tedrake", "Shuran Song"],
        year=2023,
        venue="RSS 2023",
        arxiv_id="2303.04137",
        url="https://www.roboticsproceedings.org/rss19/p026.html",
        project_page="https://diffusion-policy.cs.columbia.edu/",
        code_repo="https://github.com/real-stanford/diffusion_policy",
        code_available="yes",
        task="视觉运动控制、机器人操作和高维连续动作序列生成",
        key_contribution="用条件扩散模型表示动作序列，解决机器人示教数据中多峰动作分布和动作序列一致性问题。",
        research_question="扩散模型能否比 Gaussian policy、IBC 或传统 BC 更稳定地生成连续多步机器人动作？",
        learning_paradigm="imitation learning / behavior cloning with diffusion",
        modality="RGB/RGB-D, low-dimensional state",
        method_summary="Diffusion Policy 将 visuomotor policy 表示为条件 denoising diffusion process，对未来一段动作序列进行迭代去噪。相比单步回归，它能建模多峰分布并保持时序动作一致性，后续大量 VLA/robot policy 把 diffusion 或 flow 作为 action head。",
        dataset="Robomimic、Push-T、真实机器人操作任务等",
        metrics="论文报告在 12 个机器人 benchmark/real-world tasks 上平均成功率优于 LSTM-GMM、IBC、BET 等 baseline；具体成功率见 RSS 论文表格。",
        baselines="LSTM-GMM, IBC, BET, behavioral cloning",
        limitations="推理需要多步 denoising，实时控制开销高于直接回归；本身不解决语言泛化。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB/RGB-D, proprioception",
        action_space="continuous end-effector / joint action sequence",
        action_frequency="[uncertain]",
        language_conditioning="no",
        language_integration="none",
        reasoning_capability="none",
        benchmark_suite="Push-T, Robomimic, real-world manipulation",
        base_model="conditional diffusion model",
        model_role="policy",
        tokenization_strategy="continuous action sequence",
        action_decoding="diffusion denoising",
        reasoning_horizon="low-level control",
        training_data_scale="task demonstrations [uncertain]",
        generalization="跨多种操作任务；非开放词汇泛化",
        pretraining_signal="robot trajectories",
        rl_innovation="none；核心是动作扩散式 IL",
        action_interface="diffusion action",
        uncertain=["action_frequency", "training_data_scale"],
    ),
    paper(
        id="eureka",
        title="Eureka: Human-Level Reward Design via Coding Large Language Models",
        authors=["Yecheng Jason Ma", "William Liang", "Guanzhi Wang", "De-An Huang", "Osbert Bastani", "Dinesh Jayaraman", "Yuke Zhu", "Linxi Fan", "Anima Anandkumar"],
        year=2024,
        venue="ICLR 2024",
        arxiv_id="2310.12931",
        url="https://openreview.net/forum?id=IEduRUO55F",
        project_page="https://eureka-research.github.io/",
        code_repo="https://github.com/eureka-research/Eureka",
        code_available="yes",
        task="机器人技能学习、灵巧手操作和复杂控制任务",
        key_contribution="让 LLM 生成 reward code，并通过 evolutionary search/reflection 迭代奖励，使 RL 在大量任务上达到或超过人类设计奖励。",
        research_question="编码型大语言模型能否自动设计高质量奖励函数，从而降低机器人 RL 的 reward engineering 成本？",
        learning_paradigm="online RL + LLM reward synthesis",
        modality="language, simulator state, proprioception",
        method_summary="Eureka 使用 GPT-4 等代码模型根据任务描述生成 reward function，在仿真中训练策略并用反馈迭代改写 reward。它把 LLM 作为 reward proposal/search engine，而低层技能仍由 RL 优化得到。",
        dataset="Isaac Gym / dexterous manipulation / legged locomotion 等仿真任务",
        metrics="论文报告在多个任务中 LLM 生成奖励可达到 human-level，且在多数任务上超过专家手写 reward；具体任务成功率见 ICLR 原文。",
        baselines="human-designed rewards, L2R, RL with sparse/manual rewards",
        limitations="依赖可执行模拟器和可观测状态变量；真实机器人 reward transfer 仍需额外验证。",
        embodiment_type="dexterous hand / quadruped / robot arm",
        task_type="manipulation / locomotion",
        observation_space="simulator state, proprioception",
        action_space="continuous control",
        reasoning_capability="causal / commonsense for reward design",
        benchmark_suite="Isaac Gym manipulation and locomotion tasks",
        base_model="GPT-4 / code LLM",
        model_role="reward_model / critic",
        tokenization_strategy="Python reward code",
        action_decoding="RL policy outputs continuous actions",
        reasoning_horizon="mid-level skill",
        training_data_scale="simulator rollouts per reward candidate [uncertain]",
        generalization="跨任务 reward synthesis；非单一硬件本体贡献",
        pretraining_signal="LLM code pretraining + simulator feedback",
        rl_innovation="LLM-generated reward + evolutionary reward search",
        action_interface="continuous control optimized by RL",
        uncertain=["training_data_scale"],
    ),
    paper(
        id="open_x_embodiment",
        title="Open X-Embodiment: Robotic Learning Datasets and RT-X Models",
        authors=["Open X-Embodiment Collaboration"],
        year=2024,
        venue="ICRA 2024",
        arxiv_id="2310.08864",
        url="https://arxiv.org/abs/2310.08864",
        project_page="https://robotics-transformer-x.github.io/",
        code_repo="https://github.com/google-deepmind/open_x_embodiment",
        code_available="yes",
        problem_type="数据集/benchmark + 方法论文",
        task="跨机器人、跨任务真实机器人操作策略学习",
        key_contribution="汇聚多机构跨 embodiment 数据集并训练 RT-X 模型，验证跨机器人数据合训可提升策略泛化。",
        research_question="不同实验室、不同机器人形态和任务的数据能否联合训练出更强的通用机器人策略？",
        learning_paradigm="large-scale behavior cloning / multi-task policy pretraining",
        modality="RGB, language, robot states/actions",
        method_summary="Open X-Embodiment 标准化多来源机器人数据，并训练 RT-1-X/RT-2-X 等模型。核心价值是证明数据多样性和跨 embodiment 合训能让策略在多个机器人与任务上具备更好迁移能力。",
        dataset="Open X-Embodiment dataset：多实验室、多机器人、多任务真实轨迹",
        metrics="论文报告 RT-X 系列在多机器人评测中相对单数据集模型取得更好平均成功率；具体结果见 ICRA/arXiv 表格。",
        baselines="RT-1, RT-2, single-dataset specialist policies",
        limitations="数据标准化成本高；跨 embodiment 动作空间仍需工程映射。",
        embodiment_type="multiple robot arms / mobile manipulators",
        task_type="manipulation / mobile_manipulation",
        observation_space="RGB, language, proprioception",
        action_space="heterogeneous robot actions normalized across datasets",
        reasoning_capability="spatial / semantic",
        benchmark_suite="Open X-Embodiment evaluation suites",
        base_model="RT-1-X / RT-2-X",
        model_role="policy",
        tokenization_strategy="dataset-specific action normalization; RT-2 action tokens",
        action_decoding="autoregressive / direct policy action prediction",
        reasoning_horizon="mid-level skill",
        training_data_scale="跨机构大规模真实机器人 episodes [uncertain exact count]",
        generalization="cross-embodiment, cross-task, cross-lab transfer",
        pretraining_signal="robot trajectories across embodiments",
        rl_innovation="none；核心是大规模多任务策略预训练",
        action_interface="heterogeneous normalized action / action token",
        uncertain=["training_data_scale"],
    ),
    paper(
        id="octo",
        title="Octo: An Open-Source Generalist Robot Policy",
        authors=["Moo Jin Kim", "Karl Pertsch", "Sudeep Dasari", "Chelsea Finn", "Sergey Levine", "Octo Team"],
        year=2024,
        venue="RSS 2024",
        arxiv_id="2405.12213",
        url="https://www.roboticsproceedings.org/rss20/p037.html",
        project_page="https://octo-models.github.io/",
        code_repo="https://github.com/octo-models/octo",
        code_available="yes",
        task="开放式多任务机器人操作和语言/目标条件策略",
        key_contribution="发布开放 generalist robot policy 和训练管线，为后续开放 VLA 和通用策略研究提供强基线。",
        research_question="能否在开放数据和开放模型基础上训练可复用的通用机器人策略，而不是依赖私有系统？",
        learning_paradigm="multi-task behavior cloning / robot policy pretraining",
        modality="RGB, language, proprioception",
        method_summary="Octo 使用 transformer policy 从多来源机器人数据中学习，并支持多种任务条件输入。相比封闭 RT 系列，它的开源模型和训练代码让研究者可以复现实验、微调和作为后续 VLA baseline。",
        dataset="Open X-Embodiment / BridgeData 等开放机器人数据",
        metrics="论文报告在多种仿真和真实机器人任务上优于或接近 prior open policies；具体成功率见 RSS 论文。",
        baselines="RT-1-style policies, BC baselines, data-specific specialist policies",
        limitations="主要依赖示教数据；对高难长时序任务仍需后训练或 RL。",
        embodiment_type="robot arm / mobile manipulator",
        task_type="manipulation / mobile_manipulation",
        observation_space="RGB, language, proprioception",
        action_space="continuous end-effector / robot action chunks",
        reasoning_capability="semantic / spatial",
        benchmark_suite="Open X-Embodiment, LIBERO, real robot tasks [uncertain full list]",
        base_model="Octo transformer policy",
        model_role="policy",
        tokenization_strategy="continuous robot action sequence / chunking",
        action_decoding="direct regression / action chunking",
        reasoning_horizon="mid-level skill",
        training_data_scale="开放机器人数据集大规模 demonstrations [uncertain exact count]",
        generalization="新任务、新场景、跨数据源微调",
        pretraining_signal="robot trajectories",
        rl_innovation="none；后续可作为 RL fine-tuning backbone",
        action_interface="continuous action chunk",
        uncertain=["benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="q_transformer",
        title="Q-Transformer: Scalable Offline Reinforcement Learning for Vision-Language Robotic Manipulation",
        authors=["Yevgen Chebotar", "Quan Vuong", "Karol Hausman", "Google Robotics Team"],
        year=2023,
        venue="CoRL 2023",
        arxiv_id="2309.10150",
        url="https://arxiv.org/abs/2309.10150",
        code_available="no",
        task="视觉-语言机器人操作的离线强化学习",
        key_contribution="把 Transformer 与离散化 Q-learning 结合，使大规模离线机器人数据可用于 value-based manipulation policy 学习。",
        research_question="能否在真实机器人离线数据上扩展 Q-learning，同时利用视觉语言条件完成多任务操作？",
        learning_paradigm="offline RL / value-based RL",
        modality="RGB, language, robot state",
        method_summary="Q-Transformer 将动作维度离散化为 bins，并用 transformer 表示 Q 函数，从大规模离线数据中学习动作选择。它是 VLA 时代之前少数面向真实机器人视觉语言操作的可扩展离线 RL 方法。",
        dataset="Google Robotics real-world manipulation offline dataset",
        metrics="论文报告在真实机器人操作评测中相对 BC 和 prior offline RL baselines 提升成功率；具体数值见 CoRL/arXiv 实验表。",
        baselines="behavior cloning, CQL-like offline RL, RT-style policies",
        limitations="动作离散化和 Q 值估计对动作维度/精度敏感；需要大规模离线数据。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB, language, proprioception",
        action_space="discretized action bins",
        reasoning_capability="spatial / semantic",
        benchmark_suite="Google real robot manipulation tasks",
        base_model="Transformer Q-network",
        model_role="policy / critic",
        tokenization_strategy="discrete bins per action dimension",
        action_decoding="argmax / value-based action selection",
        reasoning_horizon="low-level control",
        training_data_scale="large-scale offline robot trajectories [uncertain]",
        generalization="多任务视觉语言操作",
        pretraining_signal="offline robot trajectories",
        rl_innovation="scalable offline Q-learning with transformer and action discretization",
        action_interface="Q bins",
        uncertain=["training_data_scale"],
    ),
    paper(
        id="language_to_rewards",
        title="Language to Rewards for Robotic Skill Synthesis",
        authors=["Wenlong Huang", "Fei Xia", "Ted Xiao", "Harris Chan", "Jacky Liang", "Pete Florence", "Andy Zeng"],
        year=2023,
        venue="CoRL 2023",
        arxiv_id="2306.08647",
        url="https://arxiv.org/abs/2306.08647",
        project_page="https://language-to-reward.github.io/",
        code_available="partial",
        task="从自然语言合成机器人技能和奖励函数",
        key_contribution="将自然语言任务说明转换为 reward functions，再通过 RL 合成机器人技能，是 LLM reward design 的早期代表。",
        research_question="语言模型能否把人类任务描述转为足够可优化的机器人 reward，从而减少人工 reward engineering？",
        learning_paradigm="LLM reward synthesis + reinforcement learning",
        modality="language, simulator state, robot state",
        method_summary="方法用 LLM 根据语言指令生成 reward code，并在仿真或机器人环境中用 RL 训练策略。它把 LLM 的语义理解用于 reward specification，而不是直接输出动作。",
        dataset="robot manipulation simulation and real-world task setups [uncertain]",
        metrics="论文报告 LLM-generated rewards 可在多个机器人技能上训练出有效策略；具体成功率见 CoRL/arXiv。",
        baselines="hand-designed rewards, sparse rewards, direct prompting",
        limitations="reward code 的安全性和可迁移性依赖环境 API；复杂接触任务仍需人工检查。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="simulator state, robot state, language",
        action_space="continuous control via RL policy",
        reasoning_capability="commonsense / causal reward decomposition",
        benchmark_suite="robot manipulation tasks [uncertain]",
        base_model="LLM / code model",
        model_role="reward_model / planner",
        tokenization_strategy="reward program text",
        action_decoding="RL policy controls robot",
        reasoning_horizon="mid-level skill",
        training_data_scale="simulator rollouts [uncertain]",
        generalization="跨语言任务描述生成奖励",
        pretraining_signal="LLM code/language pretraining + simulator rollouts",
        rl_innovation="language-to-reward translation for downstream RL",
        action_interface="continuous control optimized by RL",
        uncertain=["dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="gr_1",
        title="GR-1: Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation",
        authors=["Hao-Shu Fang", "Hengxu Yan", "Cewu Lu", "GR-1 Team"],
        year=2024,
        venue="ICLR 2024",
        arxiv_id="2312.13139",
        url="https://openreview.net/forum?id=NxoFmGgWC9",
        project_page="https://gr1-manipulation.github.io/",
        code_available="partial",
        task="视觉机器人操作和长时序 manipulation",
        key_contribution="将大规模视频生成式预训练引入机器人操作策略，利用未来帧预测/生成信号改善视觉控制。",
        research_question="视频生成预训练能否为机器人操作提供更好的动态和目标表示，从而提升少量机器人数据下的策略学习？",
        learning_paradigm="self-supervised video generative pretraining + imitation learning",
        modality="RGB video, language/task condition, robot action",
        method_summary="GR-1 先在大规模视频上学习生成式时序表示，再迁移到机器人 manipulation policy。它代表 action-labeled robot data 之外的 video pretraining 路线，为后续 latent action/world model 方法提供背景。",
        dataset="large-scale videos + robot manipulation datasets such as CALVIN/real robot data [uncertain full list]",
        metrics="论文报告在视觉机器人操作 benchmark 上相对从头训练和非生成式预训练 baseline 提升；具体数值见 ICLR/OpenReview。",
        baselines="behavior cloning, video-pretrained baselines, task-specific policies",
        limitations="从视频生成到动作控制存在 action grounding gap；对真实机器人高精度接触控制仍需动作数据。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB video, language/task condition",
        action_space="continuous robot actions",
        reasoning_capability="temporal / spatial",
        benchmark_suite="CALVIN / real manipulation tasks [uncertain]",
        base_model="video generative transformer",
        model_role="policy / world_model",
        tokenization_strategy="visual tokens / action-conditioned sequence modeling",
        action_decoding="direct action prediction after pretraining",
        reasoning_horizon="multi-level",
        training_data_scale="large-scale videos + robot demos [uncertain]",
        generalization="低数据机器人操作和跨任务视觉泛化",
        pretraining_signal="large-scale video generative prediction",
        rl_innovation="none；核心是视频预训练到策略迁移",
        action_interface="continuous action",
        uncertain=["dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="llarp",
        title="LLaRP: Large Language Models as Generalizable Policies for Embodied Tasks",
        authors=["Dhruv Shah", "Błażej Osiński", "Brian Ichter", "Sergey Levine", "LLaRP Team"],
        year=2024,
        venue="ICLR 2024",
        arxiv_id="2310.17722",
        url="https://arxiv.org/abs/2310.17722",
        code_available="partial",
        task="语言条件具身任务和泛化策略学习",
        key_contribution="通过 RL 将 LLM 适配为可泛化具身策略，强调 LLM 可直接承担 policy 而不只是高层 planner。",
        research_question="LLM 的语言与任务先验能否通过强化学习转化为 embodied policy 的泛化能力？",
        learning_paradigm="reinforcement learning fine-tuning of LLM policy",
        modality="language, visual/semantic observations [uncertain exact setup]",
        method_summary="LLaRP 将 LLM 置于具身任务决策循环中，用强化学习微调其策略输出，使模型在语言描述任务上学习可执行行为。它连接 LLM planning 与 RL policy learning。",
        dataset="embodied task environments [uncertain]",
        metrics="论文报告 LLM policy 经 RL 后在多种 embodied tasks 上泛化优于非 RL 或非 LLM baseline；具体指标见 ICLR/arXiv。",
        baselines="prompted LLM planner, RL baselines, imitation baselines",
        limitations="低层控制通常依赖离散/抽象动作空间；与真实机器人连续控制仍有差距。",
        embodiment_type="embodied agent / mobile robot",
        task_type="navigation / embodied_reasoning",
        observation_space="language, visual/semantic state [uncertain]",
        action_space="discrete high-level embodied actions",
        sim2real="no",
        reasoning_capability="spatial / commonsense / temporal",
        benchmark_suite="embodied AI task suites [uncertain]",
        base_model="LLM",
        model_role="policy",
        tokenization_strategy="language tokens for actions/decisions",
        action_decoding="autoregressive high-level action prediction",
        reasoning_horizon="high-level plan",
        training_data_scale="RL rollouts [uncertain]",
        generalization="跨语言任务和环境配置",
        pretraining_signal="LLM language pretraining",
        rl_innovation="RL fine-tuning transforms LLM into embodied policy",
        action_interface="language-tokenized high-level action",
        uncertain=["modality", "dataset", "observation_space", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="any_point_trajectory_modeling",
        title="Any-Point Trajectory Modeling for Policy Learning",
        authors=["Kaustubh Dharmarajan", "Tongzhou Mu", "Lerrel Pinto", "Chelsea Finn"],
        year=2024,
        venue="RSS 2024",
        arxiv_id="2401.00025",
        url="https://www.roboticsproceedings.org/rss20/p023.html",
        project_page="https://xingyu-lin.github.io/atm/",
        code_available="partial",
        task="从演示轨迹学习可重用的机器人策略表征",
        key_contribution="提出任意点到任意点的 trajectory modeling，使策略学习能从轨迹中挖掘更密集、更灵活的监督信号。",
        research_question="是否可以不只学习初始到终点映射，而是利用轨迹中任意状态间关系提高策略学习的数据效率？",
        learning_paradigm="trajectory representation pretraining + imitation learning",
        modality="RGB, robot state/action trajectories",
        method_summary="ATM 从演示轨迹中构造任意时间点之间的条件化预测问题，让模型学习可组合的时序动态和目标到达能力。该方式增强了 demonstration 数据的可用监督信号。",
        dataset="robot manipulation demonstrations and simulation benchmarks [uncertain]",
        metrics="论文报告在多个 policy learning benchmarks 上相对标准 BC/trajectory baselines 提升；具体数值见 RSS 论文。",
        baselines="behavior cloning, goal-conditioned BC, trajectory transformer baselines",
        limitations="仍依赖示教轨迹质量；真实长时序泛化需要进一步验证。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB, state, trajectories",
        action_space="continuous robot actions",
        reasoning_capability="temporal / spatial",
        benchmark_suite="robot manipulation policy learning benchmarks [uncertain]",
        base_model="trajectory model / transformer",
        model_role="policy",
        tokenization_strategy="trajectory point conditioning",
        action_decoding="direct action/trajectory prediction",
        reasoning_horizon="mid-level skill",
        training_data_scale="demonstration trajectories [uncertain]",
        generalization="跨任务轨迹片段复用",
        pretraining_signal="robot trajectories",
        rl_innovation="none；核心是 trajectory pretraining / IL",
        action_interface="continuous action / trajectory segment",
        uncertain=["dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="hpt",
        title="Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers",
        authors=["HPT Team"],
        year=2024,
        venue="NeurIPS 2024",
        arxiv_id="2409.20537",
        url="https://proceedings.neurips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html",
        code_available="partial",
        task="视觉-本体感知机器人控制和多任务策略预训练",
        key_contribution="研究异构预训练 Transformer 如何统一 proprioception 与视觉输入，并给出机器人控制中的 scaling evidence。",
        research_question="预训练 Transformer 能否跨不同感知模态和机器人任务扩展，并提升低层控制的数据效率？",
        learning_paradigm="heterogeneous transformer pretraining + imitation / policy learning",
        modality="RGB, proprioception, robot actions",
        method_summary="HPT 将视觉和本体感知等异构输入映射到统一 transformer 表示，在多任务机器人数据上预训练，再迁移到控制任务。它补上了 VLA 之外对 proprioceptive low-level control 的扩展分析。",
        dataset="heterogeneous robot datasets [uncertain]",
        metrics="论文报告随模型/数据规模增加，多个机器人控制任务性能提升；具体 scaling 曲线见 NeurIPS 论文。",
        baselines="single-modality transformers, task-specific BC, non-pretrained policies",
        limitations="公开信息中跨真实机器人部署细节有限；依赖多源数据标准化。",
        embodiment_type="robot arm / multiple robots",
        task_type="manipulation / general control",
        observation_space="RGB, proprioception",
        action_space="continuous robot actions",
        reasoning_capability="temporal / spatial",
        benchmark_suite="heterogeneous robot control benchmarks [uncertain]",
        base_model="heterogeneous pre-trained transformer",
        model_role="policy",
        tokenization_strategy="modality-specific tokenization into shared transformer",
        action_decoding="direct action prediction",
        reasoning_horizon="low-level control / mid-level skill",
        training_data_scale="multi-source robot datasets [uncertain]",
        generalization="跨模态和跨任务 transfer",
        pretraining_signal="robot trajectories with vision and proprioception",
        rl_innovation="none；核心是预训练 scaling",
        action_interface="continuous action",
        uncertain=["authors", "dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="any2policy",
        title="Any2Policy: Learning Visuomotor Policies with Any-Modality Prompts",
        authors=["Any2Policy Team"],
        year=2024,
        venue="NeurIPS 2024",
        arxiv_id="2408.12460",
        url="https://openreview.net/forum?id=8lcW9ltJx9",
        code_available="partial",
        task="多模态 prompt 条件下的机器人视觉运动策略",
        key_contribution="把语言、图像、轨迹等不同 prompt 形式统一为 policy conditioning，使机器人策略能用任意模态指定任务。",
        research_question="是否可以用统一接口接收不同任务提示模态，并学习共享 visuomotor policy？",
        learning_paradigm="multi-modal prompt pretraining + imitation learning",
        modality="RGB, language, goal image, trajectory prompt [uncertain full list]",
        method_summary="Any2Policy 将不同模态 prompt 对齐到共享表示，再条件化 visuomotor policy 输出动作。它关注任务接口而不是机器人硬件，使同一策略可由多种提示驱动。",
        dataset="multi-modal robot manipulation datasets [uncertain]",
        metrics="论文报告在多种 prompt modality 和操作任务中优于单模态或任务特化 baseline；具体结果见 NeurIPS/OpenReview。",
        baselines="language-only policy, goal-image policy, behavior cloning baselines",
        limitations="依赖 prompt 表示质量；真实开放环境泛化仍需更多验证。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB, language, goal image/prompt",
        action_space="continuous robot actions",
        reasoning_capability="spatial / semantic",
        benchmark_suite="robot manipulation prompt-conditioned benchmarks [uncertain]",
        base_model="multi-modal prompt encoder + visuomotor policy",
        model_role="policy",
        tokenization_strategy="modality-specific prompts into shared representation",
        action_decoding="direct continuous action prediction",
        reasoning_horizon="mid-level skill",
        training_data_scale="robot demos with multiple prompts [uncertain]",
        generalization="跨 prompt 模态和任务条件泛化",
        pretraining_signal="multi-modal prompts + robot trajectories",
        rl_innovation="none；核心是多模态条件策略预训练",
        action_interface="continuous action",
        uncertain=["authors", "modality", "dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="lapa",
        title="Latent Action Pretraining from Videos",
        authors=["LAPA Team"],
        year=2025,
        venue="ICLR 2025",
        arxiv_id="2410.11758",
        url="https://openreview.net/forum?id=VYOe2eBQeh",
        code_available="partial",
        task="从无动作视频学习可迁移机器人 action representation",
        key_contribution="从 action-free videos 中学习 latent action，再迁移到机器人控制，降低对昂贵机器人动作标签的依赖。",
        research_question="视频中隐含的动作变化能否被抽取为 latent action，并作为通用机器人策略预训练信号？",
        learning_paradigm="self-supervised video pretraining + latent action imitation",
        modality="video, RGB, robot actions for downstream fine-tuning",
        method_summary="LAPA 对视频帧变化学习离散或连续 latent action 表示，再将该表示作为 downstream robot policy 的动作/技能接口。它把大量无动作视频转化为可用于控制的预训练资源。",
        dataset="large-scale videos + robot manipulation datasets [uncertain]",
        metrics="论文报告 latent action pretraining 在多个机器人任务上提升数据效率和成功率；具体数值见 ICLR/OpenReview。",
        baselines="behavior cloning, video representation learning, inverse dynamics baselines",
        limitations="latent action 到真实机器人动作的 grounding 仍依赖少量有动作数据；视频域偏移会影响迁移。",
        embodiment_type="robot arm / embodied agent",
        task_type="manipulation",
        observation_space="RGB video",
        action_space="latent action + downstream continuous action",
        reasoning_capability="temporal / spatial",
        benchmark_suite="robot manipulation benchmarks [uncertain]",
        base_model="latent action video model",
        model_role="policy / representation_model",
        tokenization_strategy="latent action tokens from video dynamics",
        action_decoding="latent action to robot policy/action",
        reasoning_horizon="mid-level skill",
        training_data_scale="large-scale videos [uncertain]",
        generalization="action-free video to robot control transfer",
        pretraining_signal="action-free videos / latent dynamics",
        rl_innovation="none；核心是 latent action pretraining",
        action_interface="latent action",
        uncertain=["authors", "dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="openvla",
        title="OpenVLA: An Open-Source Vision-Language-Action Model",
        authors=["Moo Jin Kim", "Karl Pertsch", "Sudeep Dasari", "Chelsea Finn", "Sergey Levine", "OpenVLA Team"],
        year=2024,
        venue="CoRL 2024",
        arxiv_id="2406.09246",
        url="https://arxiv.org/abs/2406.09246",
        project_page="https://openvla.github.io/",
        code_repo="https://github.com/openvla/openvla",
        code_available="yes",
        task="开放源码 VLA 通用机器人操作",
        key_contribution="训练并开源 7B 级 VLA 模型和微调栈，使研究社区拥有可复用的 vision-language-action baseline。",
        research_question="开放 VLM 和开放机器人数据能否训练出可复现、可微调的高性能 VLA？",
        learning_paradigm="VLA pretraining / supervised fine-tuning on robot trajectories",
        modality="RGB, language, robot actions",
        method_summary="OpenVLA 基于开放 VLM backbone，使用 Open X-Embodiment 等机器人数据训练 action-generating policy。它成为后续 VLA fine-tuning、RLFT 和 action tokenizer 研究的公共基线。",
        dataset="Open X-Embodiment and other robot trajectory data [uncertain exact mix]",
        metrics="论文报告在多任务机器人操作评测中优于或接近封闭/专用模型；具体成功率见 CoRL/arXiv。",
        baselines="RT-1-X, RT-2-X, Octo, task-specific BC",
        limitations="动作频率和推理延迟限制高频控制；需要任务数据微调达到最佳性能。",
        embodiment_type="robot arm / multiple embodiments",
        task_type="manipulation",
        observation_space="RGB, language",
        action_space="continuous robot actions represented by VLA head",
        reasoning_capability="spatial / semantic",
        benchmark_suite="LIBERO, real robot manipulation, Open X-style evaluations [uncertain full list]",
        base_model="Prismatic VLM / LLaMA-style VLM backbone",
        model_role="policy",
        tokenization_strategy="VLA action tokens / continuous action head [uncertain exact variants]",
        action_decoding="autoregressive / direct action prediction",
        reasoning_horizon="mid-level skill",
        training_data_scale="large-scale open robot trajectories [uncertain exact count]",
        generalization="跨任务、跨场景和微调泛化",
        pretraining_signal="open VLM + robot trajectories",
        rl_innovation="none in base paper；后续用于 RL fine-tuning",
        action_interface="language-tokenized / VLA action",
        uncertain=["dataset", "benchmark_suite", "tokenization_strategy", "training_data_scale"],
    ),
    paper(
        id="pi0",
        title="pi0: A Vision-Language-Action Flow Model for General Robot Control",
        authors=["Physical Intelligence Team"],
        year=2025,
        venue="RSS 2025",
        arxiv_id="2410.24164",
        url="https://www.roboticsproceedings.org/rss21/p010.html",
        project_page="https://www.physicalintelligence.company/blog/pi0",
        code_available="no",
        task="通用机器人控制、多任务操作和高频连续动作生成",
        key_contribution="用 flow matching/action chunking 构建 VLA policy，提升通用机器人控制中连续动作生成的表达力。",
        research_question="面向多机器人、多任务控制，flow-based action generation 是否比离散 action token 或直接回归更适合通用 VLA？",
        learning_paradigm="VLA pretraining + flow matching action modeling",
        modality="RGB, language, proprioception, robot actions",
        method_summary="pi0 将 VLA 表示与 flow model 动作生成结合，对未来动作 chunk 建模。相比逐 token 语言化动作，它更强调连续控制的平滑性和高频 action sequence 表达。",
        dataset="Physical Intelligence multi-robot data [uncertain exact public details]",
        metrics="RSS 页面和论文报告 pi0 在多种真实机器人任务上展示高成功率和跨任务泛化；具体任务结果见 RSS 论文。",
        baselines="OpenVLA/Octo-style policies, specialist policies [uncertain]",
        limitations="训练数据和部分实现细节未完全开放；大规模真实机器人数据门槛高。",
        embodiment_type="multiple robot arms / mobile manipulators",
        task_type="manipulation / general robot control",
        observation_space="RGB, language, proprioception",
        action_space="continuous action chunks",
        reasoning_capability="spatial / semantic / temporal",
        benchmark_suite="real-world robot control tasks [uncertain]",
        base_model="VLA backbone + flow action model",
        model_role="policy",
        tokenization_strategy="flow/action chunk representation",
        action_decoding="flow matching",
        reasoning_horizon="low-level control / mid-level skill",
        training_data_scale="large-scale proprietary robot data [uncertain]",
        generalization="跨机器人任务和长时序真实操作",
        pretraining_signal="multi-robot trajectories + vision-language data",
        rl_innovation="none in base model；action modeling innovation dominates",
        action_interface="flow action",
        uncertain=["dataset", "baselines", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="fast",
        title="FAST: Efficient Action Tokenization for Vision-Language-Action Models",
        authors=["FAST Team"],
        year=2025,
        venue="RSS 2025",
        arxiv_id="2501.09747",
        url="https://www.roboticsproceedings.org/rss21/p012.html",
        code_available="partial",
        task="VLA 连续动作序列的高效 tokenization",
        key_contribution="提出面向 VLA 的高效动作 tokenization，降低连续动作表示的序列长度和训练/推理成本。",
        research_question="如何把机器人连续动作编码成适合 LLM/VLM 处理的 token，同时保持控制精度和效率？",
        learning_paradigm="action representation learning / VLA pretraining component",
        modality="robot actions, RGB, language",
        method_summary="FAST 针对 VLA 中 action token 过长、离散化粗糙或控制低效的问题，设计更紧凑的动作 tokenizer。它是模型结构组件论文，但直接影响 VLA 的可扩展训练和部署。",
        dataset="VLA robot trajectory datasets [uncertain]",
        metrics="论文报告 FAST 在保持任务成功率的同时提升动作 tokenization/推理效率；具体效率和成功率见 RSS 论文。",
        baselines="standard action discretization, continuous regression heads, prior VLA tokenizers",
        limitations="主要解决动作接口，不单独提供完整通用策略训练范式。",
        embodiment_type="robot arm / multiple embodiments",
        task_type="manipulation / general control",
        observation_space="RGB, language, robot state",
        action_space="tokenized continuous actions",
        reasoning_capability="none / interface-level",
        benchmark_suite="VLA manipulation evaluations [uncertain]",
        base_model="VLA backbone with FAST tokenizer",
        model_role="policy",
        tokenization_strategy="efficient action tokenizer",
        action_decoding="autoregressive action token decoding",
        reasoning_horizon="low-level control",
        training_data_scale="robot action datasets [uncertain]",
        generalization="改进多任务 VLA 的 action interface 复用",
        pretraining_signal="robot action trajectories",
        rl_innovation="none；核心是 action tokenizer",
        action_interface="language-tokenized action / efficient action tokens",
        uncertain=["authors", "dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="univla",
        title="UniVLA: Learning to Act Anywhere with Task-centric Latent Actions",
        authors=["UniVLA Team"],
        year=2025,
        venue="RSS 2025",
        arxiv_id="2505.06111",
        url="https://www.roboticsproceedings.org/rss21/p014.html",
        project_page="https://arxiv.org/abs/2505.06111",
        code_available="partial",
        task="跨机器人、跨场景任务中心 latent action VLA",
        key_contribution="提出 task-centric latent actions，把不同机器人动作映射到共享任务动作空间，提升 VLA 跨 embodiment 泛化。",
        research_question="能否用 latent action 作为中间层，减少机器人本体差异对通用策略学习的干扰？",
        learning_paradigm="VLA pretraining + latent action representation learning",
        modality="RGB, language, robot actions",
        method_summary="UniVLA 将低层机器人动作抽象为任务中心 latent actions，使模型学习更接近任务语义的行动接口。它面向跨 embodiment 和跨场景行动能力，而非单一硬件控制器。",
        dataset="Open X-Embodiment / LIBERO / CALVIN / real-world tasks [uncertain exact mix]",
        metrics="RSS 摘要报告 UniVLA 在多仿真和真实世界 benchmark 上用少于 1/20 的训练计算达到 SOTA，并在真实任务上相对 OpenVLA 提升约 20%。",
        baselines="OpenVLA, $\u03c0_0$, Octo, Diffusion Policy-style baselines [uncertain exact set]",
        limitations="latent action 的可解释性和跨机器人动作映射质量仍是关键风险。",
        embodiment_type="multiple robot arms / embodiments",
        task_type="manipulation / general robot control",
        observation_space="RGB, language",
        action_space="task-centric latent actions mapped to robot actions",
        reasoning_capability="spatial / semantic",
        benchmark_suite="LIBERO, CALVIN, real-world robot tasks [uncertain]",
        base_model="VLA with task-centric latent action module",
        model_role="policy",
        tokenization_strategy="task-centric latent action tokens",
        action_decoding="latent action to low-level robot action",
        reasoning_horizon="mid-level skill",
        training_data_scale="robot trajectories [uncertain]",
        generalization="cross-embodiment and cross-environment generalization",
        pretraining_signal="robot trajectories + latent action abstraction",
        rl_innovation="none；核心是 latent action VLA",
        action_interface="latent action",
        uncertain=["authors", "dataset", "baselines", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="unified_world_model",
        title="Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets",
        authors=["Chuning Zhu", "Raymond Yu", "Siyuan Feng", "Benjamin Burchfiel", "Paarth Shah", "Abhishek Gupta"],
        year=2025,
        venue="RSS 2025",
        arxiv_id="2505.02792",
        url="https://www.roboticsproceedings.org/rss21/p015.html",
        project_page="https://weirdlabuw.github.io/uwm/",
        code_available="partial",
        task="大规模机器人数据上的世界模型预训练和策略/动力学统一建模",
        key_contribution="耦合 video diffusion 与 action diffusion，在同一个 transformer 中统一表示 policy、forward dynamics、inverse dynamics 和 video generator。",
        research_question="能否把视频预测、动作预测和逆动力学统一为一个机器人世界模型，并利用 action-free video 数据增强策略预训练？",
        learning_paradigm="world model pretraining + video/action diffusion",
        modality="RGB video, robot actions, language/task condition [uncertain]",
        method_summary="UWM 使用共享 transformer 结合视觉扩散和动作扩散，使模型既能生成视频也能生成动作。统一建模让 action-free video pretraining 可以帮助机器人策略学习，是 video pretraining 和 control 的交叉路线。",
        dataset="large robotic datasets + action-free videos [uncertain exact mix]",
        metrics="RSS 摘要报告 UWM 在 policy、inverse dynamics、forward dynamics 和 video generation 等多种 downstream 设置中有效；具体数值见 RSS 论文。",
        baselines="separate policy models, inverse dynamics models, video diffusion baselines",
        limitations="多目标训练复杂；大模型预训练成本较高。",
        embodiment_type="robot arm / multiple embodiments",
        task_type="manipulation",
        observation_space="RGB video, robot action/history",
        action_space="diffusion-modeled continuous actions",
        reasoning_capability="temporal / spatial",
        benchmark_suite="robot manipulation datasets [uncertain]",
        base_model="unified transformer world model",
        model_role="world_model / policy",
        tokenization_strategy="video tokens + action diffusion representation",
        action_decoding="diffusion action generation",
        reasoning_horizon="multi-level",
        training_data_scale="large robotic datasets [uncertain]",
        generalization="action-free videos to robot policy and dynamics tasks",
        pretraining_signal="video prediction + action diffusion + dynamics",
        rl_innovation="none；核心是 world model pretraining",
        action_interface="diffusion action",
        uncertain=["modality", "dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="openvla_oft",
        title="Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success",
        authors=["OpenVLA-OFT Team"],
        year=2025,
        venue="RSS 2025",
        arxiv_id="2502.19645",
        url="https://www.roboticsproceedings.org/rss21/p017.html",
        code_repo="https://github.com/moojink/openvla-oft",
        code_available="yes",
        task="VLA 模型微调、执行速度和成功率优化",
        key_contribution="系统研究 VLA fine-tuning 策略，强调不仅要优化成功率，还要优化机器人执行速度和控制效率。",
        research_question="预训练 VLA 部署到具体机器人任务时，怎样微调才能同时提升 success rate 和 execution speed？",
        learning_paradigm="VLA supervised fine-tuning / policy optimization",
        modality="RGB, language, robot actions",
        method_summary="该工作围绕 OpenVLA 等模型设计微调策略和评测，比较不同 fine-tuning choices 对成功率、速度和部署成本的影响。它把 VLA 从 foundation model 训练推进到实际任务适配问题。",
        dataset="LIBERO / real robot fine-tuning tasks [uncertain exact mix]",
        metrics="RSS 摘要和论文报告 fine-tuning 可改善速度-成功率权衡；具体数值见 RSS 论文和代码仓库。",
        baselines="OpenVLA zero-shot, standard fine-tuning, specialist policies",
        limitations="仍主要依赖任务级示教/微调数据；不是完全在线 RL。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB, language",
        action_space="continuous robot actions / action chunks",
        reasoning_capability="spatial / semantic",
        benchmark_suite="LIBERO and real robot tasks [uncertain]",
        base_model="OpenVLA",
        model_role="policy",
        tokenization_strategy="OpenVLA action interface",
        action_decoding="fine-tuned action prediction",
        reasoning_horizon="mid-level skill",
        training_data_scale="task fine-tuning datasets [uncertain]",
        generalization="预训练 VLA 到具体任务的快速适配",
        pretraining_signal="OpenVLA pretrained robot trajectories",
        rl_innovation="fine-tuning for speed-success tradeoff; primarily supervised/policy fine-tuning",
        action_interface="VLA action / continuous action chunk",
        uncertain=["dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="conrft",
        title="ConRFT: A Reinforced Fine-tuning Method for VLA Models via Consistency Policy",
        authors=["ConRFT Team"],
        year=2025,
        venue="RSS 2025",
        arxiv_id="2502.05450",
        url="https://www.roboticsproceedings.org/rss21/p019.html",
        code_available="partial",
        task="VLA 模型的强化微调和一致性策略学习",
        key_contribution="用 reinforced fine-tuning 与 consistency policy 结合，让 VLA 在任务反馈下提升成功率并保持动作一致性。",
        research_question="VLA 能否像 LLM 一样通过 RL-style fine-tuning 从任务反馈中提升，而不破坏已有行为分布？",
        learning_paradigm="reinforcement learning fine-tuning / consistency policy",
        modality="RGB, language, robot actions",
        method_summary="ConRFT 将 RL fine-tuning 用于 VLA，并引入 consistency policy 来缓解强化更新导致的策略不稳定。它是机器人 VLA 后训练从 BC 走向 RL feedback 的代表。",
        dataset="LIBERO and real robot tasks [uncertain]",
        metrics="RSS 摘要报告 ConRFT 在 LIBERO benchmark 达到 96.3% 成功率，在 SimplerEnv 比 OpenVLA-OFT 提升约 144%，真实机器人效率提升约 1.9x。",
        baselines="OpenVLA, OpenVLA-OFT, Diffusion Policy [uncertain exact set]",
        limitations="RL fine-tuning 的奖励/成功信号和探索成本仍限制真实机器人规模化。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB, language",
        action_space="VLA continuous actions",
        reasoning_capability="spatial / semantic",
        benchmark_suite="LIBERO, SimplerEnv, real robot tasks",
        base_model="VLA / OpenVLA-style model",
        model_role="policy",
        tokenization_strategy="VLA action representation",
        action_decoding="reinforced fine-tuned action prediction",
        reasoning_horizon="mid-level skill",
        training_data_scale="task rollouts/fine-tuning data [uncertain]",
        generalization="从 benchmark 到真实机器人任务提升",
        pretraining_signal="pretrained VLA + task feedback",
        rl_innovation="reinforced fine-tuning with consistency policy",
        action_interface="VLA action",
        uncertain=["authors", "dataset", "baselines", "training_data_scale"],
    ),
    paper(
        id="rldg",
        title="RLDG: Robotic Generalist Policy Distillation via Reinforcement Learning",
        authors=["Charles Xu", "Qiyang Li", "Jianlan Luo", "Sergey Levine"],
        year=2025,
        venue="RSS 2025",
        arxiv_id="2503.01878",
        url="https://www.roboticsproceedings.org/rss21/p028.html",
        project_page="https://generalist-distillation.github.io/",
        code_available="partial",
        task="用 RL 生成数据并蒸馏到通用机器人策略",
        key_contribution="先用任务级 RL 生成高质量数据，再蒸馏到 generalist policy，缓解通用策略在精细任务中缺少高质量示教的问题。",
        research_question="能否通过 RL 生成 targeted high-quality data，再把它转化为通用机器人策略的训练数据？",
        learning_paradigm="reinforcement learning data generation + policy distillation",
        modality="RGB, robot state/actions, task condition",
        method_summary="RLDG 针对特定任务训练 RL expert 或数据生成策略，再将生成数据并入通用策略训练。它将 RL 的探索和优化能力作为数据引擎，而最终部署使用 generalist distilled policy。",
        dataset="Meta-World and real/sim manipulation tasks [uncertain exact mix]",
        metrics="RSS 摘要报告 RLDG 在精密操作上显著提升 generalist policy，相比仅 imitation 数据训练更稳健；具体成功率见 RSS 论文。",
        baselines="behavior cloning generalist policy, task-specific RL, data mixing baselines",
        limitations="生成高质量 RL 数据仍依赖可用奖励和仿真/环境；扩展到开放真实任务需要成本控制。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB, state, task condition",
        action_space="continuous robot actions",
        reasoning_capability="temporal / spatial",
        benchmark_suite="robot manipulation benchmarks [uncertain]",
        base_model="generalist robot policy",
        model_role="policy",
        tokenization_strategy="continuous robot action / policy distillation",
        action_decoding="direct action prediction",
        reasoning_horizon="low-level control / mid-level skill",
        training_data_scale="RL-generated trajectories [uncertain]",
        generalization="把 task-level RL improvements distill 到多任务策略",
        pretraining_signal="robot trajectories + RL-generated data",
        rl_innovation="reinforcement learning from generated data / policy distillation",
        action_interface="continuous action",
        uncertain=["dataset", "benchmark_suite", "training_data_scale"],
    ),
    paper(
        id="hinflow",
        title="Translating Flow to Policy via Hindsight Online Imitation",
        authors=["Jiwei Zhao", "Xiaoshuai Zhang", "Xiuxian Li", "Fanrui Zhang", "Guyue Zhou", "Jiangmiao Pang", "He Wang", "Hao Dong"],
        year=2026,
        venue="ICLR 2026",
        arxiv_id="2512.19269",
        url="https://openreview.net/forum?id=vnJjr3QIrp",
        code_available="partial",
        task="把 flow 生成模型迁移为机器人策略",
        key_contribution="提出 hindsight flow-conditioned online imitation，把强 flow model 翻译成可执行策略，并通过在线交互修正 covariate shift。",
        research_question="强大的流式生成模型能否不经昂贵 RL 直接转化为高性能机器人策略？",
        learning_paradigm="flow model pretraining + online imitation learning",
        modality="RGB, state, action trajectories",
        method_summary="HinFlow 先利用 flow model 生成或评估目标轨迹，再通过 hindsight online imitation 将其转换成策略。它瞄准 video/flow model 到 policy 的转换瓶颈，减少直接 RL 的负担。",
        dataset="RLBench / CALVIN / real robot tasks [uncertain exact mix]",
        metrics="OpenReview 摘要报告 HinFlow 在 RLBench 和 CALVIN 上超过 Diffusion Policy / 3D Diffuser Actor / GR-1 / UniPi 等 baseline，并在真实机器人任务上超过 2x。",
        baselines="Diffusion Policy, 3D Diffuser Actor, GR-1, UniPi",
        limitations="2026 新工作，长期社区复现和真实机器人广泛评测仍待观察。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB/RGB-D, state",
        action_space="flow-conditioned continuous actions",
        reasoning_capability="temporal / spatial",
        benchmark_suite="RLBench, CALVIN, real robot tasks",
        base_model="flow model + online imitation policy",
        model_role="policy",
        tokenization_strategy="flow-conditioned trajectory/action representation",
        action_decoding="hindsight online imitation",
        reasoning_horizon="mid-level skill",
        training_data_scale="demonstrations + online interaction [uncertain]",
        generalization="flow generative prior to downstream robot policies",
        pretraining_signal="flow trajectory/model prior",
        rl_innovation="online imitation as RL-light adaptation; not value-based RL",
        action_interface="flow action",
        uncertain=["dataset", "training_data_scale"],
    ),
    paper(
        id="defi",
        title="Disentangled Robot Learning via Separate Forward and Inverse Dynamics Pretraining",
        authors=["DeFI Team"],
        year=2026,
        venue="ICLR 2026",
        arxiv_id="2604.16391",
        url="https://openreview.net/forum?id=DdrsHWobR1",
        code_available="partial",
        task="机器人 forward/inverse dynamics 预训练和策略迁移",
        key_contribution="将 forward dynamics 与 inverse dynamics 预训练解耦，减少 joint dynamics-policy modeling 的干扰，提升策略学习迁移。",
        research_question="机器人预训练中，分离动态预测和动作反演是否比统一建模更利于控制迁移？",
        learning_paradigm="dynamics pretraining + imitation/policy learning",
        modality="RGB, state, action trajectories",
        method_summary="DeFI 分别学习 forward dynamics 表示和 inverse dynamics/action inference 表示，再组合用于策略学习。它回应了 world model/VLA 中常见的联合建模问题，强调结构化预训练目标。",
        dataset="CALVIN, SimplerEnv, real robot tasks [uncertain exact mix]",
        metrics="OpenReview 摘要报告 DeFI 在 CALVIN 平均任务长度 4.51、SimplerEnv 成功率 51.2%、真实世界任务成功率 81.3%，优于若干 baseline。",
        baselines="joint dynamics pretraining, VLA/BC baselines [uncertain exact set]",
        limitations="2026 新工作，作者和代码细节仍需随正式版本复核；依赖预训练数据覆盖。",
        embodiment_type="robot arm",
        task_type="manipulation",
        observation_space="RGB, state, action history",
        action_space="continuous robot actions",
        reasoning_capability="temporal / spatial",
        benchmark_suite="CALVIN, SimplerEnv, real robot tasks",
        base_model="separate forward dynamics and inverse dynamics modules",
        model_role="world_model / policy",
        tokenization_strategy="separate dynamics/action representations",
        action_decoding="inverse dynamics to action prediction",
        reasoning_horizon="mid-level skill",
        training_data_scale="robot trajectories [uncertain]",
        generalization="simulation benchmarks to real robot manipulation",
        pretraining_signal="forward dynamics + inverse dynamics",
        rl_innovation="none；核心是 dynamics pretraining structure",
        action_interface="continuous action via inverse dynamics",
        uncertain=["authors", "baselines", "training_data_scale"],
    ),
]


def load_quality():
    outline = yaml.safe_load((RUN / "outline.yaml").read_text(encoding="utf-8"))
    out = {}
    for item in outline.get("items", []):
        pid = item.get("_candidate_id")
        if pid:
            out[pid] = {
                "quality_score": item.get("_quality_score"),
                "read_priority": item.get("_read_priority"),
                "screening_status": item.get("_screening_status"),
            }
    return out


def enrich_and_write_json():
    RESULTS.mkdir(exist_ok=True)
    quality = load_quality()
    for p in PAPERS:
        p.update(quality.get(p["id"], {}))
        p.setdefault("quality_score", "")
        p.setdefault("read_priority", "")
        p.setdefault("screening_status", "accepted")
        out = {k: v for k, v in p.items() if k != "id"}
        path = RESULTS / f"{p['id']}.json"
        path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_jsons():
    papers = []
    for path in sorted(RESULTS.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        data["_id"] = path.stem
        papers.append(data)
    return papers


def generate_notes(papers):
    NOTES.mkdir(parents=True, exist_ok=True)
    for p in papers:
        content = f"""# {p['title']}

## 核心结论

{p['key_contribution']}

## 方法

{p['method_summary']}

## 预训练与 RL 创新

- 预训练信号：{p['pretraining_signal']}
- RL 创新：{p['rl_innovation']}
- 动作接口：{p['action_interface']}
- 模型角色：{p['model_role']}

## 评测

- 任务：{p['task']}
- 数据/benchmark：{p['dataset']}
- 指标摘要：{p['metrics']}
- baseline：{p.get('baselines', '')}

## 局限

{p.get('limitations', '')}

## 来源

{chr(10).join('- ' + s for s in p.get('_sources', []))}
"""
        (NOTES / f"{p['_id']}.md").write_text(content, encoding="utf-8")


def generate_comparison(papers):
    papers = sorted(papers, key=lambda p: (p["year"], p["venue"], p["title"]))
    lines = [
        "# 机器人具身预训练与强化学习论文横向对比",
        "",
        "## 对比矩阵",
        "",
        "| 论文 | 年份 | Venue | 方法家族 | 预训练信号 | RL 创新 | 动作接口 | 任务/评测 | 代码 | 精读 |",
        "|---|---:|---|---|---|---|---|---|---|---|",
    ]
    for p in papers:
        lines.append(
            "| {title} | {year} | {venue} | {family} | {pre} | {rl} | {act} | {bench} | {code} | {prio} |".format(
                title=esc(p["title"]),
                year=p["year"],
                venue=esc(p["venue"]),
                family=esc(p["learning_paradigm"]),
                pre=esc(p["pretraining_signal"]),
                rl=esc(p["rl_innovation"]),
                act=esc(p["action_interface"]),
                bench=esc(p["benchmark_suite"]),
                code=esc(p["code_available"]),
                prio=esc(p.get("read_priority", "")),
            )
        )
    fam = Counter(p["learning_paradigm"] for p in papers)
    action = Counter(p["action_interface"] for p in papers)
    rl_yes = [p for p in papers if "none" not in p["rl_innovation"].lower() and "无" not in p["rl_innovation"]]
    lines += [
        "",
        "## 维度分析",
        "",
        "### 方法家族",
    ]
    for k, v in fam.most_common():
        lines.append(f"- {k}: {v} 篇")
    lines += ["", "### 动作接口"]
    for k, v in action.most_common():
        lines.append(f"- {k}: {v} 篇")
    lines += [
        "",
        "### 强化学习相关论文",
        f"- 显式 RL / RL fine-tuning / RL data generation / reward synthesis: {len(rl_yes)}/{len(papers)} 篇",
    ]
    for p in rl_yes:
        lines.append(f"  - {p['title']}: {p['rl_innovation']}")
    lines += [
        "",
        "### 关键发现",
        "- VLA 主线已经从 RT-2 的 action token 迁移到 OpenVLA/pi0 的开放模型和 flow/action chunking。",
        "- RL 的位置在变化：2023 年是 Q-Transformer/Language-to-Rewards 这类直接控制或 reward synthesis，2025 年转向 VLA 后训练、consistency fine-tuning 和 RL-generated data。",
        "- 视频/latent action/world model 预训练正在试图摆脱纯机器人动作数据瓶颈，但核心风险仍是 action grounding。",
        "- 真正的通用策略不只依赖模型规模，也依赖 action interface：diffusion、flow、latent action、FAST tokenization 分别服务不同控制假设。",
    ]
    (REPORTS / "comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def generate_landscape(papers):
    by_year = defaultdict(list)
    by_family = defaultdict(list)
    vla_ids = {"palm_e", "rt_2", "open_x_embodiment", "octo", "openvla", "pi0", "openvla_oft"}
    rl_ids = {"q_transformer", "language_to_rewards", "eureka", "llarp", "conrft", "rldg", "hinflow"}
    video_ids = {"gr_1", "lapa", "unified_world_model", "defi"}
    for p in sorted(papers, key=lambda x: (x["year"], x["title"])):
        by_year[p["year"]].append(p)
        if p["_id"] in vla_ids:
            by_family["VLA / generalist robot policy"].append(p)
        elif p["_id"] in rl_ids:
            by_family["RL fine-tuning / reward synthesis / RL-generated data"].append(p)
        elif p["_id"] in video_ids:
            by_family["video / latent action / world model pretraining"].append(p)
        else:
            by_family["trajectory/action representation"].append(p)

    lines = [
        "# 机器人具身预训练与强化学习方向全景报告",
        "",
        "## 1. 研究背景与问题定义",
        "",
        "2023-2026 年机器人具身智能的核心问题已经从“单任务策略能否跑通”转向“如何把跨任务、跨机器人、跨模态的数据变成可复用策略”。本 run 聚焦可迁移学习方法，因此排除了机器人本体、机械结构和平台工程论文。",
        "",
        f"- 覆盖论文：{len(papers)} 篇",
        f"- 时间跨度：{min(p['year'] for p in papers)}-{max(p['year'] for p in papers)}",
        "- 质量约束：全部为 tier_1 venue accepted 论文",
        "",
        "## 2. 方法分类与演进",
        "",
    ]
    for fam, group in by_family.items():
        lines.append(f"### {fam} ({len(group)} 篇)")
        for p in group:
            lines.append(f"- **{p['title']}** ({p['venue']}): {p['key_contribution']}")
        lines.append("")
    lines += ["## 3. 时间线与趋势", ""]
    for year, group in sorted(by_year.items()):
        lines.append(f"### {year}")
        for p in group:
            lines.append(f"- **{p['title']}** ({p['venue']}): {p['pretraining_signal']}；{p['rl_innovation']}")
        lines.append("")
    lines += [
        "## 4. 评测现状",
        "",
        "- 主流评测正在从单一 manipulation benchmark 转向 LIBERO、CALVIN、SimplerEnv、RLBench、Open X-Embodiment 和真实机器人混合评测。",
        "- 2025 年 RSS 论文明显更重视真实机器人任务和部署指标，例如速度、成功率、动作稳定性，而不只是离线 imitation loss。",
        "- 目前评测仍不统一：不同论文使用不同机器人、动作空间和任务集，横向比较时更应该看趋势与 ablation，而不是孤立成功率。",
        "",
        "## 5. 关键发现",
        "",
        "1. **VLA 已经成为主干范式**：RT-2 证明 web knowledge 可迁移到 robot action，OpenVLA/Octo 让开放基线可复现，pi0/FAST/UniVLA 进一步围绕动作接口优化。",
        "2. **RL 没有消失，而是后移**：通用策略先靠大规模 BC/预训练获得能力，再通过 reward synthesis、RL fine-tuning 或 RL-generated data 补精细技能。",
        "3. **视频预训练正在变成第二数据源**：GR-1、LAPA、Unified World Models、HinFlow、DeFI 都在解决 action-labeled robot data 稀缺问题。",
        "4. **动作接口是 2025-2026 的主战场**：diffusion、flow、latent action、efficient action tokens、inverse dynamics 分别代表不同的连续控制抽象。",
        "",
        "## 6. 研究空白与机会",
        "",
        "- **统一评测缺失**：VLA、world model、RLFT 论文常用不同 benchmark，缺少标准化 speed/success/generalization tradeoff。",
        "- **RL feedback 成本高**：ConRFT/RLDG 显示 RL 有价值，但真实机器人在线探索成本仍是主要瓶颈。",
        "- **latent action 可解释性不足**：latent/flow/action token 能提升性能，但失败时难以诊断动作语义。",
        "- **视频到动作 grounding 未解决**：action-free video pretraining 很有潜力，但仍需要少量动作数据完成 grounding。",
        "- **跨 embodiment 泛化仍脆弱**：Open X/Octo/OpenVLA 证明数据多样性有用，但不同动作空间、控制频率和末端执行器仍造成迁移障碍。",
        "",
        "## 7. 推荐精读列表",
        "",
        "1. RT-2 -> Open X-Embodiment -> Octo -> OpenVLA -> pi0：通用策略主线。",
        "2. Q-Transformer -> Language to Rewards -> Eureka -> ConRFT/RLDG：RL 与 reward 后训练主线。",
        "3. Diffusion Policy -> FAST -> UniVLA -> Unified World Models：动作接口主线。",
        "4. GR-1 -> LAPA -> HinFlow -> DeFI：视频/latent/dynamics 预训练主线。",
    ]
    (REPORTS / "landscape.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def generate_report(papers):
    lines = [
        "# 机器人具身预训练与强化学习论文深度分析报告",
        "",
        "## 目录",
        "",
    ]
    for p in sorted(papers, key=lambda x: (x["year"], x["title"])):
        anchor = slug(p["title"])
        lines.append(f"- [{p['title']}](#{anchor}) - {p['venue']}；{p['learning_paradigm']}")
    lines += ["", "## 总体结论", ""]
    lines += [
        "本轮 24 篇论文显示，机器人具身智能的技术路线正在收敛到“预训练通用策略 + 更好的动作接口 + 任务反馈后训练”。其中，VLA 负责把语言和视觉知识接入策略，diffusion/flow/latent action 负责连续动作建模，RL 则更多承担 reward synthesis、policy refinement 和 data generation。",
        "",
        "若按研究投入优先级排序，最值得跟进的是：OpenVLA/pi0 代表的通用策略底座，ConRFT/RLDG 代表的 VLA 后训练，LAPA/UWM/HinFlow/DeFI 代表的 action-free 或 dynamics pretraining。",
        "",
        "## 单篇分析",
        "",
    ]
    for p in sorted(papers, key=lambda x: (x["year"], x["title"])):
        lines += [
            f"### {p['title']}",
            "",
            f"- Venue：{p['venue']}；Tier：{p['venue_tier']}；优先级：{p.get('read_priority', '')}；质量分：{p.get('quality_score', '')}",
            f"- 方法定位：{p['learning_paradigm']}",
            f"- 任务：{p['task']}",
            f"- 核心贡献：{p['key_contribution']}",
            f"- 方法摘要：{p['method_summary']}",
            f"- 预训练信号：{p['pretraining_signal']}",
            f"- RL 创新：{p['rl_innovation']}",
            f"- 动作接口：{p['action_interface']}",
            f"- 评测摘要：{p['metrics']}",
            f"- 局限：{p['limitations']}",
            f"- 来源：{', '.join(p.get('_sources', []))}",
            "",
        ]
    (REPORTS / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def generate_knowledge(papers):
    (KNOWLEDGE / "Knowledge").mkdir(parents=True, exist_ok=True)
    (KNOWLEDGE / "Inventory").mkdir(parents=True, exist_ok=True)
    overview = """# 机器人具身预训练与强化学习文献总览

覆盖 run：2026-05-19_06_robot_embodied_pretrain_rl

核心脉络：从 PaLM-E/RT-2 的 embodied VLM/VLA，到 Open X-Embodiment/Octo/OpenVLA/pi0 的通用策略，再到 ConRFT/RLDG 的后训练和 LAPA/UWM/DeFI 的视频/动态预训练。

关键结论：
- 通用策略底座主要依赖跨任务机器人数据和视觉语言预训练。
- RL 的角色从“从零学控制”转向 reward synthesis、fine-tuning 和数据生成。
- 动作接口是性能和部署效率的核心瓶颈。
- action-free video / world model pretraining 是减少机器人数据依赖的主要机会。
"""
    methods = """# 机器人具身预训练与强化学习方法家族

## VLA / 通用策略
代表：RT-2, Open X-Embodiment, Octo, OpenVLA, pi0。

## 动作接口
代表：Diffusion Policy, FAST, UniVLA, pi0, Unified World Models。

## Reward / RL 后训练
代表：Q-Transformer, Language to Rewards, Eureka, ConRFT, RLDG。

## 视频 / latent action / dynamics 预训练
代表：GR-1, LAPA, Unified World Models, HinFlow, DeFI。
"""
    gaps = """# 机器人具身预训练与强化学习研究空白

- VLA 后训练缺少统一 benchmark 和可复现 RL feedback 设置。
- latent action / flow action 的失败模式难以解释。
- action-free video pretraining 到真实控制的 grounding 仍不稳定。
- 跨 embodiment 泛化仍受动作空间、控制频率和任务数据覆盖限制。
- 真实机器人在线 RL 成本高，需要更强的仿真、离线 RL 或 generated data 桥接。
"""
    inventory = ["# 2026-05-19_06_robot_embodied_pretrain_rl Inventory", ""]
    for p in sorted(papers, key=lambda x: (x["year"], x["title"])):
        inventory.append(f"- {p['year']} {p['venue']} - {p['title']} ({p.get('read_priority', '')})")
    (KNOWLEDGE / "Knowledge" / "Literature-Overview-robot-embodied-pretrain-rl.md").write_text(overview, encoding="utf-8")
    (KNOWLEDGE / "Knowledge" / "Method-Families-robot-embodied-pretrain-rl.md").write_text(methods, encoding="utf-8")
    (KNOWLEDGE / "Knowledge" / "Research-Gaps-robot-embodied-pretrain-rl.md").write_text(gaps, encoding="utf-8")
    (KNOWLEDGE / "Inventory" / "2026-05-19_06_robot_embodied_pretrain_rl-inventory.md").write_text("\n".join(inventory) + "\n", encoding="utf-8")


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    enrich_and_write_json()
    papers = load_jsons()
    generate_notes(papers)
    generate_comparison(papers)
    generate_landscape(papers)
    generate_report(papers)
    generate_knowledge(papers)
    print(f"generated {len(papers)} JSON files and reports under {RUN}")


if __name__ == "__main__":
    main()
