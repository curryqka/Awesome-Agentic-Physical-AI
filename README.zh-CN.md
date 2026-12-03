# 智能体物理 AI 综述资源 🤖🚗

[English](README.md) | **简体中文**

[完整文献索引 · 282 条](PAPERS.md)

本仓库是《面向具身系统的智能体物理 AI 综述：从快慢控制到自进化》的配套阅读清单。综述覆盖机器人操作、移动导航和自动驾驶，讨论系统如何在单个回合中协调快速执行与慢速推理，以及如何利用执行经验保留对后续回合有效的更新。

> **作者审阅稿。** 本页随当前稿件更新。论文公开后将补充论文链接与引用信息。文献链接取自稿件书目，发布前仍需对照原文核实。

## 目录

- [代表作导读](#代表作导读)
- [完整文献索引](PAPERS.md)
- [系统框架](#系统框架)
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
- **慢速推理系统（S2）** 在被调用时提供任务、子目标或驾驶机动层面的指导。
- **运行时支撑系统（runtime harness）** 在执行期间提供记忆、工具、检查和防护机制。
- **系统改进器（system improver）** 利用已有回合的经验生成更新，并将更新保留到后续回合。

综述比较四类回合内设计，包括前智能体基线、程序化与工具调用智能体、快慢双系统架构和统一快慢模型。**自进化描述的是跨回合保留更新的能力**，可与上述任一设计结合。为便于逐项对照，能跨回合保留更新的系统列入自进化一组，其余系统按回合内设计归类。

## 代表系统

以下 44 个系统来自论文表 2，均输出可执行动作或轨迹。表中列出综述具体讨论的评测设置，系统文献覆盖至 2026 年 11 月下旬。

架构列按 S1、S2 的顺序排列。E2E 指不使用语言的端到端学习策略，VLA 指视觉语言动作模型，WAM 指世界动作模型。“共享权重”表示 S2 与 S1 共享参数，但可独立调度。“统一模型”表示执行器无需单独调度 S2。“启动时”涵盖任务起点和子任务边界，“事件”指由执行过程中的反馈触发。“冻结”表示没有跨回合保留的更新。

### 前智能体基线

| 系统 | 领域与评测 | S1 / S2 架构 | 触发与调度 | 更新对象与反馈 |
|---|---|---|---|---|
| [OpenVLA](https://proceedings.mlr.press/v270/kim25c.html) | 操作 · 仿真与实机 | VLA | 无 | 冻结 |
| [π₀](https://www.roboticsproceedings.org/rss21/p010.html) | 操作 · 实机 | VLA | 无 | 冻结 |
| [ECoT](https://proceedings.mlr.press/v270/zawalski25a.html) | 操作 · 实机 | VLA | 固定间隔 | 冻结 |
| [DiffusionDrive](https://openaccess.thecvf.com/content/CVPR2025/html/Liao_DiffusionDrive_Truncated_Diffusion_Model_for_End-to-End_Autonomous_Driving_CVPR_2025_paper.html) | 自动驾驶 · 开环评测 | E2E | 无 | 冻结 |
| [EMMA](https://openreview.net/forum?id=kH3t5lmOU8) | 自动驾驶 · 开环评测 | VLA | 无 | 冻结 |
| [Neuro-symbolic guard](https://arxiv.org/abs/2608.11451) | 自动驾驶 · 闭环仿真 | E2E | 无 | 冻结 |

### 程序化与工具调用智能体

| 系统 | 领域与评测 | S1 / S2 架构 | 触发与调度 | 更新对象与反馈 |
|---|---|---|---|---|
| [Code as Policies](https://ieeexplore.ieee.org/document/10160591) | 操作 · 仿真与实机 | 规则 · 程序或工具 | 启动时 | 冻结 |
| [SO-101 agent](https://arxiv.org/abs/2610.36420) | 操作 · 仿真与实机 | VLA · 程序或工具 | 启动时 | 冻结 |
| [Reins arm harness](https://arxiv.org/abs/2611.16632) | 操作 · 实机 | 规则 · 程序或工具 | 启动时 | 冻结 |
| [HITCH](https://arxiv.org/abs/2611.08039) | 操作 · 仿真与实机 | E2E · 程序或工具 | 启动时 | 冻结 |
| [ForceHarness](https://arxiv.org/abs/2611.21099) | 操作 · 仿真与实机 | 规则 · 程序或工具 | 启动时 | 冻结 |
| [MTRDrive](https://doi.org/10.1109/ICRA57385.2026.11697309) | 自动驾驶 · 开环评测 | VLA · 程序或工具 | 启动时 | 冻结 |

### 快慢双系统架构

| 系统 | 领域与评测 | S1 / S2 架构 | 触发与调度 | 更新对象与反馈 |
|---|---|---|---|---|
| [OpenHelix](https://arxiv.org/abs/2505.03912) | 操作 · 闭环仿真 | E2E · 独立视觉语言模型 | 固定间隔 | 冻结 |
| [Fast-in-Slow](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8cf3760422b9d4505589a97c8f9569e7-Abstract-Conference.html) | 操作 · 仿真与实机 | VLA · 共享权重 | 固定间隔 | 冻结 |
| [Astra on RoboMME](https://arxiv.org/abs/2611.06184) | 操作 · 闭环仿真 | VLA · 独立视觉语言模型 | 事件 | 冻结 |
| [TUD](https://arxiv.org/abs/2610.05025) | 操作 · 仿真与实机 | VLA · 独立视觉语言模型 | 价值或不确定性 | 冻结 |
| [ASPEN](https://arxiv.org/abs/2610.36285) | 导航 · 闭环仿真 | 规则 · 独立视觉语言模型 | 价值或不确定性 | 冻结 |
| [LOGIV](https://arxiv.org/abs/2610.40016) | 操作 · 仿真与实机 | VLA · 规则 | 事件 | 冻结 |
| [DriveVLM-Dual](https://proceedings.mlr.press/v270/tian25c.html) | 自动驾驶 · 仿真与实机 | E2E · 独立视觉语言模型 | 固定间隔 | 冻结 |
| [Senna](https://link.springer.com/article/10.1007/s11263-026-03002-y) | 自动驾驶 · 开环评测 | E2E · 独立视觉语言模型 | 未报告 | 冻结 |
| [FASIONAD++](https://doi.org/10.1109/ICRA57385.2026.11696634) | 自动驾驶 · 开环评测 · 闭环仿真 | E2E · 独立视觉语言模型 | 价值或不确定性 | 冻结 |
| [SIGMA](https://arxiv.org/abs/2610.09520) | 自动驾驶 · 闭环仿真 | 规则 · 独立视觉语言模型 | 价值或不确定性 | 冻结 |
| [AutoAgent0](https://arxiv.org/abs/2610.18866) | 自动驾驶 · 闭环仿真 | E2E · 程序或工具 | 事件 | 冻结 |
| [Dual-process planner](https://arxiv.org/abs/2610.04088) | 自动驾驶 · 闭环仿真 | E2E · 规则 | 价值或不确定性 | 冻结 |

### 统一快慢模型

| 系统 | 领域与评测 | S1 / S2 架构 | 触发与调度 | 更新对象与反馈 |
|---|---|---|---|---|
| [OneTwoVLA](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ebfabf372037aaa4a8d92c9b457ece3e-Abstract-Conference.html) | 操作 · 实机 | 统一模型 | 价值或不确定性 | 冻结 |
| [Fast-WAM](https://arxiv.org/abs/2603.16666) | 操作 · 仿真与实机 | WAM | 无 | 冻结 |
| [GigaWorld-Policy](https://link.springer.com/chapter/10.1007/978-3-032-37553-7_18) | 操作 · 仿真与实机 | WAM | 无 | 冻结 |
| [DiMA](https://openaccess.thecvf.com/content/CVPR2025/html/Hegde_Distilling_Multi-modal_Large_Language_Models_for_Autonomous_Driving_CVPR_2025_paper.html) | 自动驾驶 · 开环评测 | 统一模型 | 无 | 冻结 |
| [DRIFT](https://arxiv.org/abs/2611.24719) | 自动驾驶 · 开环评测 · 闭环仿真 | 统一模型 | 无 | 冻结 |
| [AutoVLA](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2843fccca5bedd369a4764848b9bd546-Abstract-Conference.html) | 自动驾驶 · 开环评测 · 闭环仿真 | 统一模型 | 价值或不确定性 | 冻结 |
| [CoC-CFG](https://arxiv.org/abs/2610.40002) | 自动驾驶 · 开环评测 · 闭环仿真 | 统一模型 | 价值或不确定性 | 冻结 |
| [Scene-Adaptive VLA](https://arxiv.org/abs/2610.24590) | 自动驾驶 · 闭环仿真 | 统一模型 | 价值或不确定性 | 冻结 |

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
| [REINS](https://arxiv.org/abs/2611.10748) | 自动驾驶 · 闭环仿真 · 开环评测 | 规则 · 独立视觉语言模型 | 事件 · 跨回合 | 记忆或规则 · 规则验证 |
| [EvoAD](https://arxiv.org/abs/2610.23886) | 自动驾驶 · 开环评测 · 闭环仿真 | E2E · WAM | 跨回合 | 记忆或规则 · 学习型评估器 |

## 基准与评测

论文表 3 收录 26 个基准与评测协议。“跨回合协议”列标出持续学习或修订机制，横线表示所列协议未包含这项机制。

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

## 训练与评估

综述讨论模仿学习、强化学习、同策略蒸馏、非参数优化、奖励建模与验证。评估时可将任务成功率与推理延迟、模型调用次数和计算成本并列报告，并在留出任务上检验跨回合保留的更新。

## 参与贡献

欢迎通过 issue 或 pull request 推荐文献或纠正条目。请附上原论文或项目链接，注明对应的领域、系统设计或评测协议，并用一手来源支持新增论述。

## 引用

论文公开后将补充正式引用信息。
