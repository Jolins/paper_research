---
type: paper
title: Neuro-Cognitive Reward Modeling for Human-Centered Autonomous Vehicle Control
authors:
- Zhuoli Zhuang
- Yu-Cheng Chang
- Yu-Kai Wang
- Thomas Do
- Chin-Teng Lin
year: 2026
venue: CVPR 2026（IEEE/CVF Conference on Computer Vision and Pattern Recognition，主会议）
venue_tier: tier_1
doi: 未公开
url: https://arxiv.org/abs/2603.25968
arxiv_id: '2603.25968'
code_repo: 未公开（项目主页标注 'Coming Soon'）
status: extracted
---

## Claim
提出基于 EEG 脑电信号的 reward 建模框架：收集 20 名被试在 VR 驾驶模拟器中的 EEG 数据，分析事件相关电位（ERP）响应，训练轻量 CNN 从语义分割图像预测 ERP 强度作为认知 reward 信号，融入 RL 训练循环。推理时无需 EEG 设备，实现了从神经认知信号到视觉模型的知识蒸馏。

## Research question
能否利用人类大脑的事件相关电位（ERP）作为自然的认知反馈信号来构建 reward model，从而替代传统 RLHF 中耗时的人工偏好排序？

## Method
框架分为三个阶段：(1) 数据收集——20 名被试在 VR 驾驶模拟器中驾驶，同步记录 64 通道 EEG（1000Hz）、眼动追踪和驾驶行为，共收集 720,000 帧数据；(2) ERP 分析与认知预测器训练——分析 300-500ms 时间窗内的 ERP 响应，以 1.7μV 峰-峰值为阈值将试次分为高/低 ERP 两类，训练轻量 3 层 CNN 从语义分割图像序列预测 ERP 强度（5 折交叉验证准确率 82%，204 FPS）；(3) RL 训练——将认知预测器输出作为 reward 分量（β=-1 惩罚高认知负荷），结合碰撞惩罚、怠速惩罚和时间间距奖励训练策略网络（浅层 CNN + 自注意力 + 双 MLP 头，辅助 TTC 预测任务）。

## Evidence
- EEG 预测器：5 折交叉验证平均准确率 82%，204 FPS（Table 2）。驾驶性能（Table 3）：紧急制动场景——route completion 85±43%，driving score 79±31，infraction score 0.84±0.14；左转场景——route completion 67±8%，driving score 57±10，infraction score 0.77±0.05。所有指标均为最优（来源：论文 Table 3）。
- venue: 项目主页明确标注 'Accepted to IEEE/CVF CVPR 2026 Main Track'；arXiv 分类为 cs.CV
- eeg_collection: 论文方法章节：64 通道 Ag/AgCl 电极（10-20 系统），Synamps2 系统，1000Hz 采样率，HTC Vive Pro Eye VR
- erp_analysis: 论文结果章节：ERP 峰值潜伏期与反应时间正相关（p=0.0438），300-500ms 时间窗内显著差异（10,000 次排列检验）
- predictor_performance: 论文 Table 2：轻量 CNN 平均准确率 82%（5 折：80/85/77/86/81），204 FPS；对比 ResNet-18 (81%, 73fps), Swin-ViT (79%, 62fps), ConvNeXt (80%, 74fps)
- driving_performance: 论文 Table 3：紧急制动——RC 85±43, DS 79±31, Inf 0.84±0.14；左转——RC 67±8, DS 57±10, Inf 0.77±0.05
- baselines_detail: 论文实验章节：RLHF baseline 使用 Bradley-Terry 损失，3 名参与者约 2000 对查询，约 10 小时人工标注
- reward_formula: 论文方法章节：r_t = βr_cog(s_t) + r_collide·1(C_collide) + ωr_idle·1(C_idle) + δr_gap(s_t)，β=-1, r_collide=-100, r_idle=-1
- ttc_task: 论文方法章节：TTC = clip(Dis/(V_ego - V_front), 0, 5)，MSE 损失权重 α=0.1
- dataset_stats: 论文 Table 1 比较：720,000 帧，20 名被试，首个同时包含 EEG+眼动+主动控制的驾驶数据集
- carla_config: 紧急制动：Town07 训练 → Town04 测试；左转：Town01 训练 → Town05 测试

## Strengths
(待填写)

## Limitation
样本量有限（初始招募 32 人，12 人因晕动症或注意力不足被排除，最终仅 20 人）；EEG 预测器具有场景特异性，尚未验证跨场景泛化能力；仅覆盖紧急制动和左转两个场景，场景多样性有限。

## Key fields
- learning_paradigm: RL（结合 EEG 认知信号作为 reward）
- rl_paradigm: online RL（off-policy，基于 TD3 架构）
- il_paradigm: 不适用（非 IL 方法；BC 仅作为 baseline 对比）
- policy_type: actor-critic（浅层 CNN 编码器 + 自注意力层 + 双 MLP 头，辅助 TTC 预测）
- policy_architecture: CNN + self-attention + MLP（浅层 3 层 CNN 编码器 → 自注意力层 → 双 MLP 头：动作预测 + TTC 预测）
- reward_design: hybrid（EEG 认知信号 learned reward + 手工设计环境 reward）
- action_space: 连续（纵向控制 a_t ∈ [-1,1]，-1 为最大制动，1 为全油门）
- observation_space: raw sensor（语义分割图像序列）：s_t = {I_{t-2}, I_{t-1}, I_t}，每帧 I ∈ R^{h×w×1}，前向摄像头 90° FOV，CARLA 语义分割输出
- simulator_or_real_world: CARLA（训练：Town07/Town01；测试：Town04/Town05）
- closed_loop_eval: yes
- model_type: 不适用（非世界模型论文）
- generation_modality: 不适用
- downstream_use: 不适用

## Sources
- https://arxiv.org/abs/2603.25968
- https://arxiv.org/html/2603.25968v2
- https://alex95gogo.github.io/Cognitive-Reward/
