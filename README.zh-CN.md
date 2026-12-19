<h1 align="center">Agentic4PAI · Agentic Physical AI 综述与论文索引 🤖🚗</h1>

<p align="center">
  <a href="https://zenodo.org/records/25022311"><img src="https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25022311-1682D4?logo=zenodo&amp;logoColor=white" alt="Zenodo 预印本 DOI 10.5281/zenodo.25022311"></a>
  <a href="https://github.com/curryqka/Awesome-Agentic-Physical-AI/stargazers"><img src="https://img.shields.io/github/stars/curryqka/Awesome-Agentic-Physical-AI?style=social" alt="GitHub 星标数"></a>
  <a href="https://github.com/curryqka/Awesome-Agentic-Physical-AI/forks"><img src="https://img.shields.io/github/forks/curryqka/Awesome-Agentic-Physical-AI?style=social" alt="GitHub Fork 数"></a>
  <a href="https://github.com/curryqka/Awesome-Agentic-Physical-AI/issues"><img src="https://img.shields.io/github/issues/curryqka/Awesome-Agentic-Physical-AI" alt="GitHub 开放议题"></a>
</p>

[English](README.md) | **简体中文**

[Agentic4PAI 中文导读](https://curryqka.github.io/Awesome-Agentic-Physical-AI/zh/) · [英文项目主页](https://curryqka.github.io/Awesome-Agentic-Physical-AI/) · [对比 55 个系统](https://curryqka.github.io/Awesome-Agentic-Physical-AI/agentic4pai-systems.html) · [预印本 PDF](https://curryqka.github.io/Awesome-Agentic-Physical-AI/assets/agentic-systems-survey.pdf) · [完整文献索引 · 783 条](PAPERS.md) · [AI 阅读入口](https://curryqka.github.io/Awesome-Agentic-Physical-AI/llms.txt)

**[Agentic4PAI](https://curryqka.github.io/Awesome-Agentic-Physical-AI/)** 是 Kangan Qian 等人撰写的《物理世界中的智能体系统综述：从快慢控制到自进化》的配套阅读清单。

**首版预印本引用** · Qian, K., et al. (2026). *A Survey of Agentic Systems in the Physical World: From Fast-Slow Control to Self-Evolution* [Preprint]. [Zenodo](https://zenodo.org/records/25022311). https://doi.org/10.5281/zenodo.25022311 · [BibTeX](docs/citation.bib)

这篇具身智能与自动驾驶综述比较了机器人操作、移动导航和自动驾驶中的 55 个系统。**快慢控制**关注执行过程中何时需要慢速推理，**自进化**关注系统如何把执行经验转化为下次任务仍然有效的改变。

**[V2 作者预印本，2026 年 12 月 19 日](https://curryqka.github.io/Awesome-Agentic-Physical-AI/assets/Agentic4PAI-V2.pdf)** · [数据、代码和图表](analysis/README.md) · [逐行标注](data/evidence_annotations.csv)

在 45 个符合文中智能体定义的系统中，机器人操作与导航有 22/31 报告实机测试，自动驾驶有 1/14 报告实车测试。依次去掉任一智能体范式，两组的差距为 59.0–73.9 个百分点。统计沿用原预印本的表 3 和表 4，仅描述所选样本。

🤝 **欢迎一起完善这份清单！** 如果你想推荐论文、数据集、评测基准或工具，或发现已有条目需要更正，欢迎[提交 Issue](https://github.com/curryqka/Awesome-Agentic-Physical-AI/issues/new) 或[发起 Pull Request](https://github.com/curryqka/Awesome-Agentic-Physical-AI/compare)。

📬 **有问题或建议？** 欢迎邮件联系 Kangan Qian（<kqian10@ucsc.edu>）、Zilin Huang（<zilin.huang@wisc.edu>）或 Qijun Han（<qhan16@ucsc.edu>）。

## 目录

- [代表作导读](#代表作导读)
- [完整文献索引](PAPERS.md)
- [系统框架](#系统框架)
- [流式控制](#流式控制)
- [代表系统](#代表系统)
- [基准与评测](#基准与评测)
- [训练与评估](#训练与评估)
- [参与贡献](#参与贡献)
- [引用](#引用)

## 代表作导读

| 主题 | 阅读问题 | 推荐阅读 |
|---|---|---|
| 语言引导的规划 | 语言指令如何转化为机器人能执行的技能或程序？ | [SayCan](https://proceedings.mlr.press/v205/ichter23a.html) · [Code as Policies](https://ieeexplore.ieee.org/document/10160591) · [PaLM-E](https://proceedings.mlr.press/v202/driess23a.html) |
| 机器人策略 | 扩散策略和视觉语言动作模型如何表示动作？ | [Diffusion Policy](https://journals.sagepub.com/doi/10.1177/02783649241273668) · [RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html) · [OpenVLA](https://proceedings.mlr.press/v270/kim25c.html) · [π₀](https://www.roboticsproceedings.org/rss21/p010.html) |
| 自动驾驶与规划 | 驾驶系统如何将感知与规划、控制连接起来？ | [TransFuser](https://doi.org/10.1109/TPAMI.2022.3200245) · [UniAD](https://openaccess.thecvf.com/content/CVPR2023/html/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.html) · [DriveVLM](https://proceedings.mlr.press/v270/tian25c.html) |
| 数据与评测 | 数据集、仿真器与闭环基准分别能评估什么？ | [Open X-Embodiment](https://ieeexplore.ieee.org/document/10611477) · [LIBERO](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) · [CARLA](https://proceedings.mlr.press/v78/dosovitskiy17a.html) · [nuScenes](https://openaccess.thecvf.com/content_CVPR_2020/html/Caesar_nuScenes_A_Multimodal_Dataset_for_Autonomous_Driving_CVPR_2020_paper.html) · [Bench2Drive](https://proceedings.neurips.cc/paper_files/paper/2024/hash/017761f94a1cd66d01c041aff85492c4-Abstract-Datasets_and_Benchmarks_Track.html) |
| 从经验中学习 | 怎样利用策略执行中采集的数据改善后续行为？ | [DAgger](https://proceedings.mlr.press/v15/ross11a.html) · [RoboCat](https://arxiv.org/abs/2306.11706) |

## 系统框架

- **快速执行器（S1）** 生成可执行动作或轨迹。
- **慢速推理系统（S2）** 提供任务、子目标或驾驶机动层面的指导。
- **调度器（scheduler）** 决定何时调用 S2，触发方式包括固定间隔、事件以及价值或不确定性；统一模型由模型自身承担这一角色。
- **运行时支撑系统（runtime harness）** 在执行期间提供记忆、工具、验证器和防护机制。
- **系统改进器（system improver）** 利用已有回合的经验生成更新，并将更新保留到后续回合。

如果系统在部署后的回合中根据 S2 的指导行动，或由改进器根据执行经验生成修改并保留到后续回合，我们就将其归为智能体系统。

综述比较四种回合内设计。前智能体基线运行单一执行器，其中可以包含每步或按固定间隔进行的内联推理，或运行时护栏。程序化与工具调用智能体通过编写程序、组合技能或调用工具来完成任务。在快慢双系统中，慢分支在控制过程中为生成动作或轨迹的执行器提供指导。在统一快慢模型中，执行器自行决定何时推理、投入多少计算，或让推理在多大程度上影响动作。**自进化描述的是跨回合保留更新的能力**，可与上述任一设计结合。系统列表将保留更新的系统归入自进化组，其余系统按部署时的回合内设计归类。

## 流式控制

夹爪伸向杯子时，杯子在桌上滑动了。最晚在哪一刻，新的观测还能改变这次抓取？V2 第 6.2 和 7.3 节沿着控制过程讨论这个问题。

- [RTC](https://proceedings.neurips.cc/paper_files/paper/2025/hash/300ccb2187dedd4edcc07f7e76d8e553-Abstract-Conference.html) 在机器人执行当前动作段时预测下一段动作。[DynamicVLA](https://arxiv.org/abs/2601.22153) 跳过已错过执行时刻的动作。[PACT-VLA](https://arxiv.org/abs/2610.28019) 在执行前利用最新观测从候选动作段中做出选择。
- [StreamRUA](https://arxiv.org/abs/2612.26902) 根据实时观测检查排队中的指令，必要时中断动作。在 [SuperServo](https://arxiv.org/abs/2612.28275) 的仿真实验中，规划器通过 [Skydive 接口](https://openai.com/index/meet-skydive/) 持续观察机械臂运动，修订后续路径点。
- [RUABench](https://arxiv.org/abs/2612.25287) 让仿真场景在推理时继续变化，检验多花时间推理能带来多少收益。在给定的 S2 预算下，有多少次修正能赶在截止时间前生效？

## 代表系统

本节按五种范式列出 **167 个系统**。每组先列论文表 3 的对照条目（共 55 项），再列配套仓库增补的系统（共 112 项），并说明它们如何生成动作、规划轨迹或利用执行经验。表 3 的比较样本于 2026 年 12 月上旬确定。V2 另选录了截至 12 月 17 日的相关工作。

架构列按 S1、S2 的顺序排列。E2E 指不使用语言的端到端学习策略，VLA 指视觉语言动作模型，WAM 指世界动作模型，MoT 指混合 Transformer。“共享权重”表示 S2 与 S1 共享参数，但可独立调度。“统一模型”表示同一模型在部署时自行决定推理的时机、多少或影响，无需单独调度 S2；慢通路只在训练中使用、或内联推理按固定间隔进行的模型归入前智能体基线。“启动时”涵盖任务起点和子任务边界，场景变化或执行反馈可以触发“事件”类调用。“冻结”表示没有跨回合保留的更新。

### 前智能体基线

| 系统 | 领域与评测 | S1 / S2 架构 | 触发与调度 | 更新对象与反馈 |
|---|---|---|---|---|
| [OpenVLA](https://proceedings.mlr.press/v270/kim25c.html) | 操作 · 仿真与实机 | VLA | 无 | 冻结 |
| [ECoT](https://proceedings.mlr.press/v270/zawalski25a.html) | 操作 · 实机 | VLA | 固定间隔 | 冻结 |
| [π₀](https://www.roboticsproceedings.org/rss21/p010.html) | 操作 · 实机 | VLA | 无 | 冻结 |
| [Fast-WAM](https://arxiv.org/abs/2603.16666) | 操作 · 仿真与实机 | WAM | 无 | 冻结 |
| [GigaWorld-Policy](https://link.springer.com/chapter/10.1007/978-3-032-37553-7_18) | 操作 · 仿真与实机 | WAM | 无 | 冻结 |
| [DiffusionDrive](https://openaccess.thecvf.com/content/CVPR2025/html/Liao_DiffusionDrive_Truncated_Diffusion_Model_for_End-to-End_Autonomous_Driving_CVPR_2025_paper.html) | 自动驾驶 · 开环评测 | E2E | 无 | 冻结 |
| [EMMA](https://openreview.net/forum?id=kH3t5lmOU8) | 自动驾驶 · 开环评测 | VLA | 无 | 冻结 |
| [DiMA](https://openaccess.thecvf.com/content/CVPR2025/html/Hegde_Distilling_Multi-modal_Large_Language_Models_for_Autonomous_Driving_CVPR_2025_paper.html) | 自动驾驶 · 开环评测 | E2E | 无 | 冻结 |
| [DRIFT](https://arxiv.org/abs/2611.24719) | 自动驾驶 · 开环评测 · 闭环仿真 | E2E | 无 | 冻结 |
| [Neuro-symbolic guard](https://arxiv.org/abs/2608.11451) | 自动驾驶 · 闭环仿真 | E2E | 无 | 冻结 |

| 增补系统 | 应用领域 | 系统如何工作 |
|---|---|---|
| [RT-1](https://www.roboticsproceedings.org/rss19/p025.html) | 机器人操作 | Transformer 根据相机观测历史和语言指令预测离散化的机器人动作。 |
| [RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html) | 机器人操作 | 把机器人动作编码为词元，使视觉语言模型能同时学习机器人控制与网络图文任务。 |
| [π₀.₅](https://proceedings.mlr.press/v305/black25a.html) | 机器人操作 | 在异构机器人数据与网络数据上联合训练的 VLA，用同一模型先推断高层子任务，再生成低层动作。 |
| [π₀.₆](https://www.roboticsproceedings.org/rss22/p087.html) | 机器人操作 | π*₀.₆ 的基础 VLA，由 π₀.₅ 演进而来，把观测和指令直接映射为动作。 |
| [Diffusion Policy](https://journals.sagepub.com/doi/10.1177/02783649241273668) | 机器人操作 | 条件扩散模型对动作序列去噪，并随新观测到来重新规划。 |
| [ACT (ALOHA)](https://www.roboticsproceedings.org/rss19/p016.html) | 机器人操作 | 策略从遥操作示范中学习成段预测动作，协调双臂完成精细操作。 |
| [PerAct](https://proceedings.mlr.press/v205/shridhar23a.html) | 机器人操作 | 策略根据语言指令，从体素化场景中选择三维操作动作。 |
| [VIMA](https://arxiv.org/abs/2210.03094) | 机器人操作 | 用交错排列的文字和图像指定操作任务，策略结合提示与交互历史预测动作。 |
| [Octo](https://roboticsproceedings.org/rss20/p090.html) | 机器人操作 | 通用策略在多种机器人的轨迹上预训练，再适配新的观测类型和动作空间。 |
| [GR-1](https://proceedings.iclr.cc/paper_files/paper/2024/hash/2c37c5bcef24b9541550261dcd63261b-Abstract-Conference.html) | 机器人操作 | 经过视频生成式预训练后，一个 GPT 式模型同时预测未来画面与机器人动作。 |
| [3D Diffusion Policy (DP3)](https://www.roboticsproceedings.org/rss20/p067.html) | 机器人操作 | 从点云中提取紧凑的三维表示，用它引导扩散策略生成操作动作。 |
| [DD-PPO PointGoal agent](https://openreview.net/forum?id=H1gX8C4YPr) | 移动导航 | 用分布式强化学习训练导航策略，在未见过的仿真环境中到达指定目标点。 |
| [HAMT](https://arxiv.org/abs/2110.13309) | 移动导航 | 导航模型结合语言指令与历史全景观测，选择下一步移动方向。 |
| [ViNT](https://proceedings.mlr.press/v229/shah23a.html) | 移动导航 | 同一个视觉策略在多个机器人平台的数据上学习，根据目标图像预测航路点。 |
| [NoMaD](https://arxiv.org/abs/2310.07896) | 移动导航 | 通过遮蔽目标图像，让同一个扩散策略既能朝已知目标导航，也能在未知环境中探索。 |
| [Learning by Cheating](https://proceedings.mlr.press/v100/chen20a.html) | 自动驾驶 | 视觉驾驶策略通过模仿能够读取仿真器特权状态的教师学习控制。 |
| [TransFuser](https://doi.org/10.1109/TPAMI.2022.3200245) | 自动驾驶 | 用 Transformer 融合相机与激光雷达特征，引导驾驶策略。 |
| [TCP](https://arxiv.org/abs/2206.08129) | 自动驾驶 | 利用轨迹预测分支引导控制量预测，实现端到端驾驶。 |
| [UniAD](https://openaccess.thecvf.com/content/CVPR2023/html/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.html) | 自动驾驶 | 将跟踪、建图、运动预测和占用预测连接到自车规划目标。 |
| [VAD](https://openaccess.thecvf.com/content/ICCV2023/html/Jiang_VAD_Vectorized_Scene_Representation_for_Efficient_Autonomous_Driving_ICCV_2023_paper.html) | 自动驾驶 | 用向量表示道路几何和交通参与者运动，约束自车轨迹规划。 |
| [GenAD](https://link.springer.com/chapter/10.1007/978-3-031-73650-6_6) | 自动驾驶 | 把端到端驾驶写成在学习得到的隐空间中生成未来轨迹。 |
| [Hierarchical end-to-end DRL](https://arxiv.org/abs/2409.17659) | 自动驾驶 | 深度强化学习驾驶策略以环视相机的 BEV 语义分割特征为输入，使特征提取与感知环节直接对应。 |
| [DriveTransformer](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a7afc9957f1190223763b6ea93218f98-Abstract-Conference.html) | 自动驾驶 | 一个 Transformer 让智能体、地图与规划查询彼此交互，并直接读取原始传感器特征和自身历史。 |
| [Diffusion Planner](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5c0cd43063f087eb32e572d040a19cd2-Abstract-Conference.html) | 自动驾驶 | 扩散 Transformer 将自车规划与周边车辆的未来运动一并去噪，推理时用分类器引导调整驾驶行为。 |
| [OpenDriveVLA](https://ojs.aaai.org/index.php/AAAI/article/view/38386) | 自动驾驶 | 开源驾驶 VLA，依据二维与三维实例级视觉 token、自车状态和驾驶指令生成轨迹。 |
| [DriveAdapter](https://arxiv.org/abs/2308.00398) | 自动驾驶 | 用适配器将感知特征对齐到已训练驾驶规划器所需的表示。 |
| [Commit2Drive](https://arxiv.org/abs/2611.34614) | 自动驾驶 | 驾驶 VLA 把语言决策当作规划轨迹必须满足的承诺，使决策与轨迹保持一致。 |
| [SilentWAM](https://arxiv.org/abs/2611.29125) | 自动驾驶 | 驾驶世界动作模型直接从被掩码未来词元的隐状态做规划，不解码未来画面。 |
| [FastWorld](https://arxiv.org/abs/2611.28779) | 自动驾驶 | 面向决策的高效驾驶世界模型，规划速度达到每秒 132 帧。 |
| [CausalPlanner](https://doi.org/10.1109/LRA.2026.3671558) | 自动驾驶 | 通过反事实推理与因果干预找出对自车规划影响最大的交通要素，缓解模仿学习规划器的因果混淆。 |
| [iDriveVLA](https://arxiv.org/abs/2609.30818) | 自动驾驶 | 视觉语言模型按场景设定安全感知评分器的准则权重，再由评分器从多模态规划器的候选轨迹中选出一条。 |
| [Dynamic Forcing](https://arxiv.org/abs/2611.33799) | 机器人操作 | 世界动作模型只保留少量动态词元，稠密未来画面只在训练时作为引导。 |
| [ζ₀](https://arxiv.org/abs/2611.29277) | 人形机器人 | 人形世界动作模型联合预测场景变化与身体响应。 |
| [nanoAstra](https://arxiv.org/abs/2611.29338) | 机器人操作 | 把 9B 视觉语言模型训练成操作基础模型，通过参数化语义动作原语输出动作。 |
| [VLA ≈ kNN](https://arxiv.org/abs/2611.13160) | 机器人操作 | 不训练、只检索示范动作块，为 VLA 评测提供有力的参照基线。 |
| [FLARE](https://proceedings.mlr.press/v305/zheng25a.html) | 机器人操作 | 扩散策略在预测动作时学习未来观测的潜在表示。 |
| [ReCogDrive](https://iclr.cc/virtual/2026/poster/10010169) | 自动驾驶 | 驾驶 VLM 在每一步为扩散轨迹规划器提供条件，再用强化学习训练规划器。 |
| [RAFT](https://arxiv.org/abs/2611.04368) | 机器人操作 | 先训练推理适配器，再在冻结适配器的条件下微调动作。 |

### 程序化与工具调用智能体

| 系统 | 领域与评测 | S1 / S2 架构 | 触发与调度 | 更新对象与反馈 |
|---|---|---|---|---|
| [Code as Policies](https://ieeexplore.ieee.org/document/10160591) | 操作 · 仿真与实机 | 规则 · 程序或工具 | 启动时 | 冻结 |
| [SO-101 agent](https://arxiv.org/abs/2610.36420) | 操作 · 仿真与实机 | VLA · 程序或工具 | 启动时 | 冻结 |
| [Reins arm harness](https://arxiv.org/abs/2611.16632) | 操作 · 实机 | 规则 · 程序或工具 | 启动时 | 冻结 |
| [HITCH](https://arxiv.org/abs/2611.08039) | 操作 · 仿真与实机 | E2E · 程序或工具 | 启动时 | 冻结 |
| [ForceHarness](https://arxiv.org/abs/2611.21099) | 操作 · 仿真与实机 | 规则 · 程序或工具 | 启动时 | 冻结 |
| [ZAP](https://arxiv.org/abs/2610.35817) | 操作 · 仿真与实机 | 规则 · 程序或工具 | 事件 | 冻结 |
| [Robo-MOPD](https://arxiv.org/abs/2611.30997) | 操作 · 闭环仿真 | VLA · 程序或工具 | 事件 | 冻结 |
| [MTRDrive](https://doi.org/10.1109/ICRA57385.2026.11697309) | 自动驾驶 · 开环评测 | VLA · 程序或工具 | 启动时 | 冻结 |

| 增补系统 | 应用领域 | 系统如何工作 |
|---|---|---|
| [SayCan](https://proceedings.mlr.press/v205/ichter23a.html) | 移动操作 | 把语言模型对任务相关性的判断与机器人对技能可执行性的估计结合起来，选择下一项技能。 |
| [Inner Monologue](https://proceedings.mlr.press/v205/huang23c.html) | 机器人操作 | 语言规划器根据场景与技能执行结果的反馈决定下一步行动。 |
| [VoxPoser](https://proceedings.mlr.press/v229/huang23b.html) | 机器人操作 | 语言模型生成代码来构建三维价值图，运动规划器据此生成机器人轨迹。 |
| [ReKep](https://proceedings.mlr.press/v270/huang25g.html) | 机器人操作 | 视觉语言模型将任务步骤写成关键点约束，优化器据此求解机器人运动。 |
| [SayPlan](https://proceedings.mlr.press/v229/rana23a.html) | 移动操作 | 语言规划器搜索三维场景图，利用仿真反馈修订跨房间任务计划。 |
| [LLM-Planner](https://arxiv.org/abs/2212.04088) | 移动操作 | 语言规划器利用少量示例生成子目标，并在执行家居指令时依据观测更新计划。 |
| [SayNav](https://arxiv.org/abs/2309.04077) | 移动导航 | 用场景图约束语言模型生成的子目标，再由局部导航策略逐个执行。 |
| [Agent-Driver](https://openreview.net/forum?id=UPE6WYE8vg) | 自动驾驶 | 语言智能体在规划自车轨迹前调用驾驶工具并检索过往经验。 |
| [LanguageMPC](https://arxiv.org/abs/2310.03026) | 自动驾驶 | 语言模型将高层驾驶决策转换为模型预测控制器的参数。 |
| [RoboHarness-RL](https://arxiv.org/abs/2611.32016) | 机器人操作 | 紧凑视觉语言模型通过基于任务结果的强化学习，学会用多轮工具调用操作机器人。 |
| [EmbodyAgent](https://arxiv.org/abs/2611.26196) | 机器人操作 | 代码即策略的视觉语言模型智能体经教师蒸馏、监督微调和强化学习后训练。 |
| [ACAP](https://arxiv.org/abs/2611.31205) | 机器人操作 | 多个编码智能体异步并行地控制同一台机器人，降低控制的时间成本。 |
| [SketchMate](https://arxiv.org/abs/2610.41844) | 机器人操作 | 视觉语言模型用几何工具测出几何基元和配合坐标系，由规划器完成精密插装。 |
| [WorldSketch](https://arxiv.org/abs/2611.00513) | 移动操作 | 视觉语言模型搭建最小运动学世界模型，几何规划器在其上优化接触与运动。 |
| [Objectives as Policies](https://arxiv.org/abs/2611.18298) | 机器人操作 | 视觉语言模型编写分阶段代价程序，由共享的采样式模型预测控制器执行。 |
| [3D skill envelopes](https://arxiv.org/abs/2611.32245) | 机器人操作 | 把冻结 VLA 成功执行时扫过的三维体积作为工具，用于技能排序与代码修复。 |
| [PyRUA-Dex](https://arxiv.org/abs/2611.33144) | 机器人操作 | 多个编码智能体并行探索技能，再凝练为程序化的双手灵巧策略。 |
| [CodeWAM](https://arxiv.org/abs/2611.32483) | 自动驾驶 | 用可执行代码表示自车动力学，嵌入驾驶世界动作模型为候选规划打分。 |

### 快慢双系统架构

| 系统 | 领域与评测 | S1 / S2 架构 | 触发与调度 | 更新对象与反馈 |
|---|---|---|---|---|
| [OpenHelix](https://arxiv.org/abs/2505.03912) | 操作 · 闭环仿真 | E2E · 独立视觉语言模型 | 固定间隔 | 冻结 |
| [Fast-in-Slow](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8cf3760422b9d4505589a97c8f9569e7-Abstract-Conference.html) | 操作 · 仿真与实机 | VLA · 共享权重 | 固定间隔 | 冻结 |
| [Astra on RoboMME](https://arxiv.org/abs/2611.06184) | 操作 · 闭环仿真 | VLA · 独立视觉语言模型 | 事件 | 冻结 |
| [TUD](https://arxiv.org/abs/2610.05025) | 操作 · 仿真与实机 | VLA · 独立视觉语言模型 | 价值或不确定性 | 冻结 |
| [ASPEN](https://arxiv.org/abs/2610.36285) | 导航 · 闭环仿真 | 规则 · 独立视觉语言模型 | 价值或不确定性 | 冻结 |
| [LOGIV](https://arxiv.org/abs/2610.40016) | 操作 · 仿真与实机 | VLA · 规则 | 事件 | 冻结 |
| [RePlan-VLA](https://arxiv.org/abs/2611.23843) | 操作 · 仿真与实机 | WAM · 独立视觉语言模型 | 事件 | 冻结 |
| [RoC](https://arxiv.org/abs/2611.26341) | 操作 · 仿真与实机 | WAM · 独立视觉语言模型 | 事件 | 冻结 |
| [DriveVLM-Dual](https://proceedings.mlr.press/v270/tian25c.html) | 自动驾驶 · 仿真与实机 | E2E · 独立视觉语言模型 | 固定间隔 | 冻结 |
| [Senna](https://link.springer.com/article/10.1007/s11263-026-03002-y) | 自动驾驶 · 开环评测 | E2E · 独立视觉语言模型 | 未报告 | 冻结 |
| [FASIONAD](https://doi.org/10.1109/ICRA57385.2026.11696634) | 自动驾驶 · 开环评测 · 闭环仿真 | E2E · 独立视觉语言模型 | 价值或不确定性 | 冻结 |
| [SIGMA](https://arxiv.org/abs/2610.09520) | 自动驾驶 · 闭环仿真 | 规则 · 独立视觉语言模型 | 价值或不确定性 | 冻结 |
| [AutoAgent0](https://arxiv.org/abs/2610.18866) | 自动驾驶 · 闭环仿真 | E2E · 程序或工具 | 事件 | 冻结 |
| [Dual-process planner](https://arxiv.org/abs/2610.04088) | 自动驾驶 · 闭环仿真 | E2E · 规则 | 价值或不确定性 | 冻结 |

| 增补系统 | 应用领域 | 系统如何工作 |
|---|---|---|
| [RoboDual](https://arxiv.org/abs/2410.08001) | 机器人操作 | 低频通用策略提供指导，高频专用策略负责生成机器人动作。 |
| [HiRT](https://proceedings.mlr.press/v270/zhang25b.html) | 机器人操作 | 快速控制器复用最近一次视觉语言表示，慢速模型按较低频率更新该表示。 |
| [Hi Robot](https://proceedings.mlr.press/v267/shi25d.html) | 机器人操作 | 高层 VLA 将开放式请求或口头纠正转换为低层 VLA 可执行的指令。 |
| [GR00T N1](https://arxiv.org/abs/2503.14734) | 机器人操作 | 以较低频率运行的视觉语言主干为快速动作模块提供条件，驱动人形机器人。 |
| [Galaxea G0](https://arxiv.org/abs/2509.00576) | 移动操作 | 视觉语言模型规划子任务指令，由 VLA 在移动双臂机器人上执行。 |
| [ThinkAct](https://papers.neurips.cc/paper_files/paper/2025/hash/7749f9c0d5ff109231be21e910a3ced2-Abstract-Conference.html) | 机器人操作 | 推理模型将视觉计划编码为潜在表示，再交给独立的动作策略执行。 |
| [CoT-WAM](https://arxiv.org/abs/2611.23803) | 机器人操作 | 联合训练的视觉语言模型在每个重规划步做一次前向计算，得到计划潜变量；世界动作模型据此先预测目标图像，再生成动作。 |
| [NaVILA](https://www.roboticsproceedings.org/rss21/p018.html) | 移动导航 | VLA 给出前进距离等空间指令，由足式运动策略转换为关节动作。 |
| [AsyncDriver](https://link.springer.com/chapter/10.1007/978-3-031-72764-1_2) | 自动驾驶 | 大语言模型按固定帧间隔向实时规划器提供指令特征，规划器保持原有频率。 |
| [SOLVE](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_SOLVE_Synergy_of_Language-Vision_and_End-to-End_Networks_for_Autonomous_Driving_CVPR_2025_paper.html) | 自动驾驶 | 驾驶规划器与视觉语言模型共享视觉特征，并按各自的频率运行。 |
| [ETA](https://openaccess.thecvf.com/content/ICCV2025/html/Hamdan_ETA_Efficiency_through_Thinking_Ahead_A_Dual_Approach_to_Self-Driving_ICCV_2025_paper.html) | 自动驾驶 | 快速驾驶策略利用对慢模型特征的预测，在等待下一次慢速推理时继续决策。 |
| [AdaDrive](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_AdaDrive_Self-Adaptive_Slow-Fast_System_for_Language-Grounded_Autonomous_Driving_ICCV_2025_paper.html) | 自动驾驶 | 学习得到的激活机制决定何时调用大语言模型，以及其输出对轻量规划器的影响强度。 |
| [DASH](https://arxiv.org/abs/2611.11854) | 机器人操作 | 人形 VLA 把视觉语言主干与动作头拆成独立进程，控制频率不受主干大小影响。 |
| [Leap-VLA](https://arxiv.org/abs/2611.01011) | 机器人操作 | 高频动作专家以低频视觉语言模型缓存状态的时效为条件出动作。 |
| [CauSyncVLA](https://arxiv.org/abs/2611.25667) | 机器人操作 | 因果潜世界模型从延迟的视觉锚点预测当前感知，支撑异步控制。 |
| [Asynchronous Robot Policies](https://arxiv.org/abs/2611.05155) | 机器人操作 | 轻量动作专家读取语义视觉语言模型最新的键值记忆，并针对记忆陈旧进行训练。 |
| [REA](https://arxiv.org/abs/2610.42053) | 机器人操作 | 按事先测得的成功率在策略间路由，每次策略返回后由视觉判官检查，并通过共享预算的升级阶梯恢复。 |
| [RoboHarness-Zero](https://arxiv.org/abs/2611.30550) | 机器人操作 | 冻结 VLA 负责连续控制，零样本视觉语言模型负责规划与监控，卡住时退回原语代码。 |
| [EmboEagle](https://arxiv.org/abs/2611.31173) | 机器人操作 | 带持久几何记忆的视觉语言模型编排器驱动按子任务条件化的世界动作模型，完成长时程操作。 |
| [InteractVLA](https://arxiv.org/abs/2611.22584) | 机器人操作 | 把流匹配 VLA 变成可引导的工具，按智能体给定的末端目标执行。 |
| [AgenticJevNav](https://arxiv.org/abs/2611.19912) | 移动导航 | 导航智能体只在受阻、失败或进展不足时请判官复核。 |
| [LeaP-VLN](https://arxiv.org/abs/2611.20676) | 移动导航 | 独立进度验证器确认子任务完成后，导航智能体才继续推进。 |
| [MATCH](https://arxiv.org/abs/2610.38248) | 移动导航 | 规划器与执行器在连续环境的指令导航中同步在线联合训练。 |
| [LLM-guided planar loco-manipulation](https://arxiv.org/abs/2610.40248) | 移动操作 | 大语言模型规划器为推物的四足机器人输出技能、物体和几何目标。 |
| [VG-Steer](https://arxiv.org/abs/2611.25199) | 机器人操作 | 视觉语言模型挑出与任务相关的实体对，迁移成功轨迹中的细微运动来引导冻结策略。 |
| [Robo-MLT](https://arxiv.org/abs/2611.13039) | 机器人操作 | 双系统框架协调高层规划与底层执行，完成医学检验实验室的长时程操作。 |
| [Blind-spot cooperative perception](https://arxiv.org/abs/2611.10819) | 自动驾驶 | 视觉语言模型推断盲区，并通过对话向其他车辆索取感知结果。 |

### 统一快慢模型

| 系统 | 领域与评测 | S1 / S2 架构 | 触发与调度 | 更新对象与反馈 |
|---|---|---|---|---|
| [OneTwoVLA](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ebfabf372037aaa4a8d92c9b457ece3e-Abstract-Conference.html) | 操作 · 实机 | 统一模型 | 价值或不确定性 | 冻结 |
| [AutoVLA](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2843fccca5bedd369a4764848b9bd546-Abstract-Conference.html) | 自动驾驶 · 开环评测 · 闭环仿真 | 统一模型 | 价值或不确定性 | 冻结 |
| [CoC-CFG](https://arxiv.org/abs/2610.40002) | 自动驾驶 · 开环评测 · 闭环仿真 | 统一模型 | 价值或不确定性 | 冻结 |
| [Scene-Adaptive VLA](https://arxiv.org/abs/2610.24590) | 自动驾驶 · 闭环仿真 | 统一模型 | 价值或不确定性 | 冻结 |

| 增补系统 | 应用领域 | 系统如何工作 |
|---|---|---|
| [AdaThinkDrive](https://arxiv.org/abs/2509.13769) | 自动驾驶 | 模型学习在哪些场景下显式推理能改善轨迹，从而决定何时启用慢思考模式。 |
| [Bind-WAM](https://arxiv.org/abs/2611.15368) | 机器人操作 | 路由器只在语言与物体的绑定不确定时，才让世界动作模型想象未来画面。 |

### 自进化智能体

| 系统 | 领域与评测 | S1 / S2 架构 | 触发与调度 | 更新对象与反馈 |
|---|---|---|---|---|
| [LWD](https://arxiv.org/abs/2605.00416) | 操作 · 实机 | VLA | 跨回合 | 权重 · 人工反馈 |
| [TwinBridge](https://arxiv.org/abs/2611.06442) | 操作 · 仿真与实机 | E2E | 跨回合 | 权重 · 仿真器特权信息 · 人工反馈 |
| [FailBank](https://arxiv.org/abs/2609.39820) | 操作 · 闭环仿真 | VLA | 跨回合 | 权重 · 规则验证 |
| [CoachSI](https://arxiv.org/abs/2611.25529) | 操作 · 闭环仿真 | WAM | 跨回合 | 权重 · 仿真器特权信息 |
| [PyRUA-REAL](https://arxiv.org/abs/2611.06768) | 操作 · 仿真与实机 | 规则 · 程序或工具 | 跨回合 | 技能 · 规则验证 |
| [ACE-CaP-0](https://arxiv.org/abs/2611.16872) | 操作 · 实机 | 规则 · 程序或工具 | 跨回合 | 技能 · 人工反馈 · 仿真器特权信息 |
| [ReSkill](https://arxiv.org/abs/2611.10510) | 操作 · 仿真与实机 | 规则 · 程序或工具 | 跨回合 | 技能 · 仿真器特权信息 |
| [LEXP](https://arxiv.org/abs/2610.41320) | 操作 · 实机 | 规则 · 独立视觉语言模型 | 跨回合 | 记忆或规则 · 学习型评估器 |
| [RoboACE](https://arxiv.org/abs/2611.13034) | 操作 · 闭环仿真 | VLA · 独立视觉语言模型 | 跨回合 | 运行时支撑系统 · 固定评测快照 |
| [FastHarness](https://arxiv.org/abs/2610.31427) | 操作 · 闭环仿真 | VLA · 独立视觉语言模型 | 价值或不确定性 · 跨回合 | 运行时支撑系统 · 学习型评估器 |
| [SOLVE (keyposes)](https://arxiv.org/abs/2611.34750) | 操作 · 仿真与实机 | 规则 · 程序或工具 | 事件 · 跨回合 | 记忆或规则 · 仿真器特权信息 |
| [ESI](https://arxiv.org/abs/2611.18176v2) | 操作 · 闭环仿真 | VLA · 独立视觉语言模型 | 启动时 · 跨回合 | 权重 · 学习型评估器 |
| [RoboEvo²](https://arxiv.org/abs/2611.34675) | 操作 · 仿真与实机 | VLA · 程序或工具 | 跨回合 | 权重 · 技能 · 仿真器特权信息 |
| [TinyAstral](https://arxiv.org/abs/2610.41216) | 操作 · 仿真与实机 | 规则 · 程序或工具 | 跨回合 | 运行时支撑系统 · 权重 · 仿真器特权信息 |
| [JiL](https://arxiv.org/abs/2611.30188) | 操作 · 仿真与实机 | WAM · 独立视觉语言模型 | 价值或不确定性 · 跨回合 | 权重 · 仿真器特权信息 |
| [REINS](https://arxiv.org/abs/2611.10748) | 自动驾驶 · 闭环仿真 · 开环评测 | 规则 · 独立视觉语言模型 | 事件 · 跨回合 | 记忆或规则 · 规则验证 |
| [EvoAD](https://arxiv.org/abs/2610.23886) | 自动驾驶 · 开环评测 · 闭环仿真 | E2E · WAM | 跨回合 | 记忆或规则 · 学习型评估器 |
| [ROSE-Drive](https://arxiv.org/abs/2611.30438) | 自动驾驶 · 闭环仿真 | E2E · 独立视觉语言模型 | 固定间隔 · 跨回合 | 技能 · 运行时支撑 · 规则验证 |
| [AgentMoT](https://arxiv.org/abs/2611.30389) | 自动驾驶 · 闭环仿真 | MoT · 共享权重 | 事件 · 价值或不确定性 · 跨回合 | 权重 · 技能 · 规则验证 |

| 增补系统 | 应用领域 | 系统如何工作 |
|---|---|---|
| [RoboCat](https://arxiv.org/abs/2306.11706) | 机器人操作 | 适配新任务的智能体采集机器人轨迹，扩充下一轮通用策略的训练数据。 |
| [π*₀.₆ (RECAP)](https://www.roboticsproceedings.org/rss22/p087.html) | 机器人操作 | 利用真实机器人的执行轨迹与专家纠正，通过优势条件化训练更新策略。 |
| [DiLu](https://proceedings.iclr.cc/paper_files/paper/2024/hash/93c936b9e492def9c00782cab79dbc6d-Abstract-Conference.html) | 自动驾驶 | 驾驶智能体复盘决策，将所得经验存入记忆，并在后续场景中检索。 |
| [LeapAD](https://proceedings.neurips.cc/paper_files/paper/2024/hash/df04a35d907e894d59d4eab1f92bc87b-Abstract-Conference.html) | 自动驾驶 | 慢速分析过程将经验写入记忆库，为后续驾驶决策提供指导。 |
| [DTCCL](https://arxiv.org/abs/2512.18988) | 自动驾驶 | 自动驾驶公交线路上的每次接管都会触发云端增强以扰动周边交通参与者，再由对比持续学习在云边闭环中更新规划器。 |
| [Teaching a Tree to Recover](https://arxiv.org/abs/2610.39775) | 移动导航 | 把大语言模型监督者在线蒸馏成决策树，并用反事实回放淘汰不需要的规则。 |
| [XMind](https://arxiv.org/abs/2611.32209) | 自动驾驶 | 大语言模型驾驶智能体在经反事实验证的风险记忆与初判冲突时改判。 |
| [Ask to Evolve](https://arxiv.org/abs/2610.39446) | 移动导航 | 导航运行时支撑系统结合主动求助与持久空间记忆，表现随保留的经验提升。 |
| [Agentic-Teacher](https://arxiv.org/abs/2611.17394) | 机器人操作 | 编码智能体从 VLA 的失败状态出发编写示范生成器，冻结的基座模型负责过滤数据。 |
| [Gated recursive self-improvement](https://arxiv.org/abs/2611.36868) | 机器人操作 | 语言模型改写策略的训练程序，门控只保留不劣于父代的候选。 |
| [Failure-driven data flywheel](https://arxiv.org/abs/2611.34698) | 自动驾驶 | 用失败图谱指导在重建真实场景中生成数据，用于后训练驾驶 VLA。 |
| [RoboCoEvo](https://arxiv.org/abs/2611.19081) | 机器人操作 | 智能体编写的恢复程序为 VLA 产生纠正经验，VLA 的新失败再引导程序修改。 |
| [Embodied-Harness](https://arxiv.org/abs/2611.27689) | 机器人操作 | 执行者与反思者根据执行证据只修改运行时支撑系统。 |
| [Skeptic](https://arxiv.org/abs/2611.33560) | 机器人操作 | 用有依据的事件日志做失败诊断，技能经独立复现后才进入技能库。 |
| [Sequential recovery updates](https://arxiv.org/abs/2611.02555) | 机器人操作 | 每次更新新增一个恢复技能，前提是所有已成功轨迹仍能精确重放。 |
| [ReWeave](https://arxiv.org/abs/2611.31053) | 机器人操作 | 运行时支撑系统与从交互中生长出的物理任务拓扑一起优化。 |
| [VISTA](https://arxiv.org/abs/2610.35051) | 机器人操作 | 元智能体先运行探查失败的回合，再修改具身运行时支撑系统。 |
| [RESET](https://arxiv.org/abs/2611.31894) | 机器人操作 | 由一条真实示范构建经核验的仿真世界，编码智能体在其中改进技能。 |
| [EvoTER](https://arxiv.org/abs/2611.27797) | 机器人操作 | 具身智能体通过工具使用经验与反思跨回合进化。 |
| [Agent on Guard](https://arxiv.org/abs/2611.30101) | 机器人操作 | 编程智能体对冻结策略的介入时机、恢复技能和交还条件随经验不断修订。 |
| [NavRSI](https://arxiv.org/abs/2611.27499) | 移动导航 | 掌握特权诊断信息的设计者智能体修改导航运行时支撑系统。 |
| [ELEVATE](https://arxiv.org/abs/2610.38388) | 移动操作 | 缺少物理能力时，编码智能体编写奖励与课程，训练新的四足控制器。 |
| [Exoskeleton assistance RSI](https://arxiv.org/abs/2611.01581) | 可穿戴机器人 | 智能体根据用户反馈与肌电信号改写外骨骼助力代码。 |
| [Compounding Physical RSI](https://arxiv.org/abs/2611.06654) | 机器人操作 | 把失败定位到任务阶段，用离线强化学习修复，经全套件评测后再晋升。 |
| [Weight-space programming](https://arxiv.org/abs/2611.31715) | 机器人操作 | 大语言模型智能体只改写 VLA 动作专家中极少量的参数，修复反复出现的卡死状态。 |
| [Closed-form instruction distillation](https://arxiv.org/abs/2611.11894) | 机器人操作 | 把清晰改写后指令的逐层效应以闭式写入 VLA 权重。 |
| [RoboBuilder](https://arxiv.org/abs/2611.23855) | 机器人操作 | 编码智能体协同设计机器人，并根据实机测量与视频修正仿真器。 |

## 基准与评测

论文表 4 收录 34 个基准与评测协议，其中有 8 个通用闭环基准、18 个专项与诊断性评测，以及 8 个人形机器人全身移动操作基准。“跨回合协议”列标出持续学习或修订机制，横线表示所列协议未包含这项机制。

### 第一层：通用闭环基准

| 基准 | 领域与任务 | 设置与规模 | 跨回合协议 | 验证方式与评测重点 |
|---|---|---|---|---|
| [CALVIN](https://ieeexplore.ieee.org/document/9788026) | 操作 · 指令链 | 闭环仿真 · 34 项任务，1,000 条指令链 | — | 仿真器特权信息 · 已完成的指令链长度 |
| [RoboTwin 2.0](https://proceedings.mlr.press/v306/chen26j.html) | 操作 · 双臂协作 | 闭环仿真 · 50 项任务，5 种机器人形态 | — | 仿真器特权信息 · 域随机化条件下的成功率 |
| [VLA-Arena](https://proceedings.mlr.press/v306/zhang26cp.html) | 操作 · 鲁棒执行 | 仿真与实机 · 11 个套件含 170 项仿真任务 | — | 仿真器特权信息 · 不同难度下的成功率与安全性 |
| [RoboDojo](https://arxiv.org/abs/2607.04434) | 操作 · 通用任务 | 仿真与实机 · 42 项仿真任务、18 项实机任务 | — | 仿真器特权信息 · 成功率与部分完成度 |
| [Bench2Drive](https://proceedings.neurips.cc/paper_files/paper/2024/hash/017761f94a1cd66d01c041aff85492c4-Abstract-Datasets_and_Benchmarks_Track.html) | 自动驾驶 · 交互驾驶 | 闭环仿真 · 220 条路线、44 类场景 | — | 规则验证 · 驾驶得分与路线成功率 |
| [nuPlan](https://arxiv.org/abs/2106.11810v4) | 自动驾驶 · 运动规划 | 闭环仿真 · 四座城市的日志，交通参与者可采用反应式或非反应式模型 | — | 规则验证 · 安全、行驶进度与驾驶质量 |
| [LIBERO](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) | 操作 · 持续学习任务 | 闭环仿真 · 130 项任务，四个套件 | 持续学习 | 仿真器特权信息 · 成功率、迁移与任务间干扰 |
| [RoboCasa365](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a05003fdb1e9562ab0c0a9719ea4de10-Abstract-Conference.html) | 操作 · 家务技能 | 闭环仿真 · 365 项任务，2,500 个厨房环境 | 持续学习 | 仿真器特权信息 · 成功率与跨任务迁移 |

### 第二层：专项与诊断性评测

| 基准 | 领域与任务 | 设置与规模 | 跨回合协议 | 验证方式与评测重点 |
|---|---|---|---|---|
| [LIBERO-PRO](https://arxiv.org/abs/2510.03827) | 操作 · 鲁棒性 | 闭环仿真 · 五类扰动 | — | 仿真器特权信息 · 物体、场景及指令变化下的成功率 |
| [BEHAVIOR-Spatial](https://arxiv.org/abs/2610.34051) | 操作与导航 · 空间动作 | 闭环仿真 · 24 项动作任务 | — | 仿真器特权信息 · 布局和目标变化下的软成功指标 |
| [VA-Bench](https://arxiv.org/abs/2609.19554) | 操作 · 度量空间控制 | 闭环仿真 · 14 类任务 | — | 仿真器特权信息 · 视点选择及与场景对应的执行 |
| [NAVSIM](https://proceedings.neurips.cc/paper_files/paper/2024/hash/32768f7faf1995026ef9821c696f3404-Abstract-Datasets_and_Benchmarks_Track.html) | 自动驾驶 · 轨迹规划 | 开环评测 · 10.3 万个训练样本、1.2 万个测试样本 | — | 规则验证 · 非反应式交通日志上的 PDMS |
| [4DLidarOpen](https://arxiv.org/abs/2605.18074) | 自动驾驶 · 自车规划 | 开环评测 · 1 秒传感器观测、3 秒预测时域 | — | 记录轨迹 · 位移和航向误差 |
| [Fail2Drive](https://ieeexplore.ieee.org/abstract/document/11777025) | 自动驾驶 · 长尾场景 | 闭环仿真 · 100 对路线、17 类新场景 | — | 规则验证 · 路线发生变化时的得分与成功率 |
| [Bench2Drive-VL](https://arxiv.org/abs/2604.01259) | 自动驾驶 · VLM 轨迹控制 | 闭环仿真 · Bench2Drive 交互路线 | — | 规则验证 · 执行赛道上的驾驶得分 |
| [DriveHierarchy](https://arxiv.org/abs/2609.31814) | 自动驾驶 · VLM 执行 | 闭环仿真 · 100 个精选驾驶场景 | — | 仿真器指标 · 闭环执行层的表现 |
| [NavSafe-∞](https://arxiv.org/abs/2609.26618) | 自动驾驶 · 行车安全 | 闭环仿真 · 280 个场景、28 类事件 | — | 规则验证 · 事件层面的安全与行驶进度 |
| [ReactBench-AD](https://arxiv.org/abs/2611.20011) | 自动驾驶 · 危险响应 | 开环评测 · 3,228 个 NAVSIM 场景和 1,045 个 PAI-AV 场景 | — | 轨迹响应 · 对新增危险因素的反应 |
| [Failure-boundary profiles](https://arxiv.org/abs/2611.06453) | 自动驾驶与导航 · 受限通道 | 闭环仿真 · 7 类 CARLA 场景、3 类仓储场景 | — | 规则验证 · 是否决定通行及能否无接触通过 |
| [SO-101 Bench](https://arxiv.org/abs/2610.36420) | 操作 · 空间动作 | 仿真与实机 · 45 组配对布局 | — | 仿真与实机之间的成功率及排名一致性 |
| [SimplerEnv](https://proceedings.mlr.press/v270/li25c.html) | 操作 · 仿真保真度 | 仿真与实机 · Google Robot 和 WidowX 的配对设置 | — | 任务成功率 · 仿真与实机结果的相关性 |
| [LLM4Robot-Bench](https://arxiv.org/abs/2610.34527) | 操作 · 接触密集型任务 | 仿真与实机 · 三种接触程度，16 项任务 | — | 人工与仿真器特权信息 · 不同接触要求下的成功率 |
| [RoboMME](https://proceedings.mlr.press/v306/dai26c.html) [补充论文](https://arxiv.org/abs/2606.22338) | 操作 · 记忆 | 仿真与实机 · 16 项仿真任务，其中 4 项有对应实机任务 | — | 仿真器特权信息 · 感知干扰与跨会话干扰下的成功率 |
| [RoboRisk](https://arxiv.org/abs/2611.14115) | 操作 · 安全 | 仿真与实机 · 92 项仿真任务、13 项实机任务 | — | 人工评估 · 危害与安全完成任务的比例 |
| [EmbodiedCLBench](https://arxiv.org/abs/2610.13021) | 操作 · 持续决策 | 离线回放 · 168 项基础任务、100 项组合任务 | 持续学习 | 状态转移检查 · 未参与训练的任务组合 |
| [VABAR](https://arxiv.org/abs/2611.06881) | 操作 · 程序修订 | 闭环仿真 · 六类任务、33 项可复用技能 | 修订 | 仿真器特权信息 · 利用执行反馈修订后在留出任务上的成功率 |

### 正文讨论的其他评测

以下评测出现在正文中，未列入论文表 4。

| 评测 | 领域与任务 | 评测重点 |
|---|---|---|
| [Mind2Act World](https://arxiv.org/abs/2611.26444) | 操作 · 双臂任务 | 分开评测认知、执行与两者衔接，并做失败归因 |
| [HospitalBench](https://arxiv.org/abs/2611.19274) | 操作 · 医院杂务 | 因果任务链在哪里断开、智能体如何应对 |
| [RoboPRO](https://arxiv.org/abs/2611.26971) | 操作 · 双臂任务 | 80 项任务上的扰动与避障 |
| [LIBERO-MOR](https://arxiv.org/abs/2611.28867) | 操作 · 鲁棒性 | 22 类扰动下的干净与扰动配对评测 |
| [DTU-Bench](https://arxiv.org/abs/2611.34538) | 操作 · 运行时任务变更 | 执行中更换目标后的任务适应 |
| [Mirror test](https://arxiv.org/abs/2611.33010) | 操作 · 视觉鲁棒性 | RoboDojo 上加入镜面桌面 |
| [RoboARC](https://arxiv.org/abs/2611.33390) | 操作 · 空间约束 | 分特权状态与真实传感两种设定的物理拼图 |
| [Embodied First Exam](https://arxiv.org/abs/2611.12177) | 操作 · 智能体控制 | 编码智能体在 456 项核心任务上控制机器人 |
| [ROAM-Bench](https://arxiv.org/abs/2611.33143) | 操作 · 导航 · 主动空间取证 | 对照仿真状态检查主动取证 |
| [LEAF](https://arxiv.org/abs/2611.36670) | 操作 · 从失败中学习 | 干净成功、回合内修复与跨回合恢复分开计分 |
| [RoboARCade](https://arxiv.org/abs/2611.08209) | 操作 · 智能体直接当策略 | 长时程控制与虚假成功声明 |
| [CRONOS](https://arxiv.org/abs/2611.05080) | 操作 · 非回合式强化学习 | 无重置的强化学习 |
| [ContinualDrive](https://arxiv.org/abs/2611.32529) | 自动驾驶 · 规划器持续更新 | 以已部署版本为锚的发布判定 |
| [Geographic overlap in NAVSIM](https://arxiv.org/abs/2611.28177) | 自动驾驶 · 评测划分 | 地理不相交的测试划分 |
| [Road understanding in driving VLAs](https://arxiv.org/abs/2611.33878) | 自动驾驶 · 道路理解 | 已见与未见道路、地图合规 |
| [GWMDriveVLA](https://arxiv.org/abs/2611.40897) | 自动驾驶 · 驾驶 VLA | 十类 VLA 在图像退化下的统一评测 |
| [DriveOddsBench](https://arxiv.org/abs/2611.29275) | 自动驾驶 · 世界模型校准 | 世界模型生成的未来是否符合真实概率 |
| [Plan response of driving world models](https://arxiv.org/abs/2611.15260) | 自动驾驶 · 世界模型 | 对未执行规划的场景响应 |
| [VGGT-VLA-World](https://arxiv.org/abs/2610.11161v2)（VGGTWorld-VLA） | 自动驾驶 · 世界模型 | 在 NAVSIM 上改变自车动作输入，检验未来三维场景预测是否随之变化 |
| [CriticalScenes](https://arxiv.org/abs/2611.33255) | 自动驾驶 · 场景生成 | 用于闭环适应的照片级危险交互 |
| [RoboColosseum](https://arxiv.org/abs/2611.02497) | 操作 · 真实场景实机 | 124 个站点的成对比较 |
| [ScaleEvals](https://arxiv.org/abs/2611.28411) | 操作 · 实机评测 | 免重置自主游玩并由视觉语言模型评分 |
| [Stochastic challenges](https://arxiv.org/abs/2611.12804) | 操作 · 实机评测 | 在可复现真实场景中随机抽取任务 |
| [Genie Sim Benchmark](https://arxiv.org/abs/2611.15020) | 操作 · 真实到仿真保真度 | 真机与仿真配对任务 |
| [ManiLadder](https://arxiv.org/abs/2611.16374) | 操作 · 难度分级 | 难度经校准并在实机上检验 |
| [RoboColiseum](https://arxiv.org/abs/2611.27042) | 操作 · 仿真评测平台 | 综合进度、资源使用与完成度的预算感知计分 |
| [RoboDyna](https://arxiv.org/abs/2611.26969) | 操作 · 动态场景 | 同步与异步两种评测协议 |
| [SWEEP-Bench](https://arxiv.org/abs/2611.30637) | 操作 · 传送带速度 | 策略是否按看到的速度行动 |
| [RoboClock](https://arxiv.org/abs/2611.32233) | 操作 · 时间约束任务 | 时间窗、事件响应与吞吐约束 |
| [RoboLiveMem](https://arxiv.org/abs/2611.30047) | 操作 · 时间压力下的记忆 | 世界不等待时的记忆能力 |
| [Answering Without Arriving](https://arxiv.org/abs/2611.01958) | 导航 · 具身问答审计 | 未到达目标也能答题 |
| [SayDo](https://arxiv.org/abs/2611.30957) | 操作 · 安全 | 同一隐患从对话到闭环控制 |
| [ArmedAgent](https://arxiv.org/abs/2611.11438) | 操作 · 编码智能体安全 | 鲁棒性、滥用与间接注入 |
| [RoboDx](https://arxiv.org/abs/2611.23816) | 导航 · 软件修复与诊断 | 注入故障的修复与隐藏验证 |

### 人形机器人全身移动操作

以下基准均在正文 §4.1 中讨论，其中前八个构成论文表 4 的人形机器人分组。

| 评测 | 领域与任务 | 评测重点 |
|---|---|---|
| [HumanoidBench](https://roboticsproceedings.org/rss20/p061.html) | 人形 · 15 个全身操作任务与 12 个移动任务 | 扁平强化学习与调用稳健低层技能的分层策略之间的差距 |
| [HUMANO](https://arxiv.org/abs/2611.41337) | 人形 · Unitree G1 上八个能力套件共 100 个任务 | 多任务能力、条件决策套件与七类受控分布偏移（HUMANO-Plus） |
| [SIMPLE](https://arxiv.org/abs/2606.08278) | 人形 · 50 个室内场景中的全身移动操作 | 仿真与实机中策略表现的相关性 |
| [LocoManiLab](https://arxiv.org/abs/2610.30876) | 人形 · 234 个家庭任务 | 同一全身控制器下比较十二种策略；两种 VLA 跨五种控制器 |
| [LocoMan](https://arxiv.org/abs/2612.01678) | 人形 · 六类能力共 121 个任务 | 统一评测协议下的 14,510 条遥操作示范 |
| [BiGym 2.0](https://arxiv.org/abs/2610.07594) | 人形 · 20 个家务任务 | 学习策略与编程智能体经同一冻结的全身控制器执行 |
| [HumanoidArena](https://arxiv.org/abs/2606.17833) | 人形 · 七个依赖腿部的任务 | 高层策略能否跨全身跟踪器迁移 |
| [HumanoidToolBench](https://arxiv.org/abs/2610.02089) | 人形 · 工具选择、原地使用与移动使用 | 选对工具是否带来任务完成 |
| [FetchMan-Bench](https://arxiv.org/abs/2608.17027) | 人形 · 走到物体前并拾起 | 从抓取起始位开始的抓取与完整移动操作分开计分 |
| [HumanoidMimicGen 基准](https://arxiv.org/abs/2605.27724) | 人形 · 九个任务 | 成功取决于底盘落位与全身协调 |
| [SkillBench](https://arxiv.org/abs/2506.09366) | 人形 · 三种本体上的八个任务 | 同时评估任务精度与动作可行性 |
| [LeVERB-Bench](https://arxiv.org/abs/2506.13751) | 人形 · 150 多个视觉语言任务 | 10 Hz 视觉语言模型向 50 Hz 全身控制器发送潜在动词 |
| [Humanoid Everyday](https://arxiv.org/abs/2510.08807) | 人形 · 260 个实机任务 | 10.3k 条轨迹与实体人形机器人上的远程评测 |

## 训练与评估

综述讨论模仿学习、强化学习、同策略蒸馏、非参数优化、奖励建模与验证。评估时可将任务成功率与推理延迟、模型调用次数和计算成本并列报告，并在留出任务上检验跨回合保留的更新。训练与挑战两章讨论的近期工作：

- **数据生成与模仿学习:** [DriveDreamer-RSI](https://arxiv.org/abs/2611.30671) · [Robot-aligned 3D Gaussian splatting](https://arxiv.org/abs/2610.35626) · [Set-valued relabeling](https://arxiv.org/abs/2611.24273) · [Robotic Data Inoculation](https://arxiv.org/abs/2610.39054) · [GUILD](https://arxiv.org/abs/2611.05368) · [PAD](https://arxiv.org/abs/2611.25604)
- **强化学习与人工介入:** [PHIL](https://arxiv.org/abs/2611.05667) · [Generalist robot policy RL](https://arxiv.org/abs/2611.06905) · [ExRL](https://arxiv.org/abs/2611.13482) · [Reasoning models trained in simulation](https://arxiv.org/abs/2611.18562) · [CoRAct](https://arxiv.org/abs/2610.39543) · [PrimeSim](https://arxiv.org/abs/2611.04870)
- **蒸馏:** [DelayOPSD](https://arxiv.org/abs/2611.30534) · [Hindsight self-distillation](https://arxiv.org/abs/2611.25777) · [Embodied-Corrector](https://arxiv.org/abs/2611.15651) · [Robo-MOPD](https://arxiv.org/abs/2611.30997) · [Pisco Sour](https://arxiv.org/abs/2611.37909) · [DiffMPC students with DAgger](https://arxiv.org/abs/2611.25197) · [World-model-guided navigation distillation](https://arxiv.org/abs/2611.07730)
- **非参数优化:** [X-Harness study](https://arxiv.org/abs/2611.34778) · [F³](https://arxiv.org/abs/2611.24708) · [A Matrix with Steps](https://arxiv.org/abs/2611.20230) · [CRAFT robot-agent harness](https://arxiv.org/abs/2611.19952) · [EmbodiExp](https://arxiv.org/abs/2610.39180) · [World In-Context Learning](https://arxiv.org/abs/2611.12885)
- **奖励建模与验证:** [PROVE](https://arxiv.org/abs/2611.33733) · [Robotic reward models review](https://arxiv.org/abs/2611.20741) · [AgentRoboCritic](https://arxiv.org/abs/2611.26613) · [Rollout then Recycle](https://arxiv.org/abs/2611.03168) · [Progress through errors and recovery](https://arxiv.org/abs/2610.39125) · [Auditing imagined rewards](https://arxiv.org/abs/2611.04873) · [WAM-Sim0.1](https://arxiv.org/abs/2611.07939)
- **评测协议:** [Success rates are not model properties](https://arxiv.org/abs/2611.38676) · [Validation loss and real-robot success](https://arxiv.org/abs/2611.00283) · [Reset dependence](https://arxiv.org/abs/2611.29518) · [Camera equalisation of illuminance](https://arxiv.org/abs/2611.13810) · [RACE](https://arxiv.org/abs/2611.05838)
- **推理落地为动作:** [Auriga](https://arxiv.org/abs/2611.01112) · [Synonym robustness of a VLA](https://arxiv.org/abs/2611.24076) · [Quantize by Doing](https://arxiv.org/abs/2610.38661) · [CPNav](https://arxiv.org/abs/2611.10366) · [Neural Fidelity Calibration](https://arxiv.org/abs/2611.28260)
- **调度与延迟:** [Serving agentic robot fleets](https://arxiv.org/abs/2611.01404) · [Scaling VLA serving](https://arxiv.org/abs/2611.14969) · [When Delay Meets Drift](https://arxiv.org/abs/2611.02101) · [VLALagBench](https://arxiv.org/abs/2611.03103) · [SAGE-Drive](https://arxiv.org/abs/2611.29947) · [Cognitive-Horizon Action Chunking](https://arxiv.org/abs/2611.25587) · [FastRoverVLA](https://arxiv.org/abs/2611.26242) · [Sample-and-verify driving plans](https://arxiv.org/abs/2611.33621) · [Full-ledger audit of adaptive reasoning (digital)](https://arxiv.org/abs/2611.22778)
- **验证与诊断:** [Streaming failure forecasting](https://arxiv.org/abs/2611.11688) · [EgoOddball](https://arxiv.org/abs/2611.38981) · [Best-of-N reward hacking](https://arxiv.org/abs/2611.33398) · [Detecting is not choosing](https://arxiv.org/abs/2611.29553) · [Goodhart in the Planner](https://arxiv.org/abs/2611.09670) · [Grasp-feasibility audit](https://arxiv.org/abs/2611.09130) · [RAVEL](https://arxiv.org/abs/2611.01139) · [Seeing Is Not Steering](https://arxiv.org/abs/2611.27638) · [Action-conditioned VLM monitoring](https://arxiv.org/abs/2611.07540) · [Simulator contact artifacts](https://arxiv.org/abs/2610.41857) · [Grounded robot self-improvement](https://arxiv.org/abs/2611.39595) · [Resolution Hypothesis (digital)](https://arxiv.org/abs/2611.23068)
- **安全与人工监督:** [PhysVLMM](https://arxiv.org/abs/2610.40539) · [CATWAY](https://arxiv.org/abs/2611.31694) · [WAtcher](https://arxiv.org/abs/2611.34124) · [EVOLVE guardrail tools](https://arxiv.org/abs/2611.02516) · [Recoverability policy editing](https://arxiv.org/abs/2611.34403) · [AlpaSafe](https://arxiv.org/abs/2611.28509)

[完整文献索引](PAPERS.md) 另列作者论文追踪候选池中属于综述范围的 254 篇拓展阅读。

## 参与贡献

欢迎通过 issue 或 pull request 推荐文献或纠正条目。请附上原论文或项目链接，注明对应的领域、系统设计或评测协议，并用一手来源支持新增论述。

## 引用

查看[项目页的引用信息](https://curryqka.github.io/Awesome-Agentic-Physical-AI/#citation)，或在 GitHub 右侧点击 **Cite this repository** 获取[首版论文的引用](CITATION.cff)。
