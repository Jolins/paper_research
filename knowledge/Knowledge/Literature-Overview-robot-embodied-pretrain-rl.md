# 机器人具身预训练与强化学习文献总览

覆盖 run：2026-05-19_06_robot_embodied_pretrain_rl

核心脉络：从 PaLM-E/RT-2 的 embodied VLM/VLA，到 Open X-Embodiment/Octo/OpenVLA/pi0 的通用策略，再到 ConRFT/RLDG 的后训练和 LAPA/UWM/DeFI 的视频/动态预训练。

关键结论：
- 通用策略底座主要依赖跨任务机器人数据和视觉语言预训练。
- RL 的角色从“从零学控制”转向 reward synthesis、fine-tuning 和数据生成。
- 动作接口是性能和部署效率的核心瓶颈。
- action-free video / world model pretraining 是减少机器人数据依赖的主要机会。
