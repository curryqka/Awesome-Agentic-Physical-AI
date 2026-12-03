# Awesome Agentic Physical AI 🤖🚗

**English** | [简体中文](README.zh-CN.md)

[Full paper index · 282 works](PAPERS.md)

A curated companion reading list for **A Survey of Agentic Physical AI for Embodied Systems: From Fast-Slow Control to Self-Evolution**.

> **Working draft.** This repository follows the current manuscript and is intended for author review. Paper, project and citation links will be added when available. Individual bibliography links and table entries should be checked against their primary sources before release.

This survey brings together work on robot manipulation, mobile navigation and autonomous driving. It examines how systems coordinate fast execution with deliberation within an episode, and how an improver uses experience to retain changes across episodes.

## Contents

- [Landmark reading guide](#landmark-reading-guide)
- [Full paper index](PAPERS.md)
- [Overview](#overview)
- [Representative systems](#representative-systems)
- [Benchmarks and evaluations](#benchmarks-and-evaluations)
- [Training and evaluation](#training-and-evaluation)
- [Contributing](#contributing)
- [Citation](#citation)

## Landmark reading guide

| Topic | Reading question | Start with |
|---|---|---|
| Language-guided planning | How does a language instruction become an executable skill or program? | [SayCan](https://proceedings.mlr.press/v205/ichter23a.html) · [Code as Policies](https://ieeexplore.ieee.org/document/10160591) · [PaLM-E](https://proceedings.mlr.press/v202/driess23a.html) |
| Robot policies | How do diffusion policies and vision-language-action models represent actions? | [Diffusion Policy](https://journals.sagepub.com/doi/10.1177/02783649241273668) · [RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html) · [OpenVLA](https://proceedings.mlr.press/v270/kim25c.html) · [π₀](https://www.roboticsproceedings.org/rss21/p010.html) |
| Driving and planning | How does a driving system connect perception to planning and control? | [TransFuser](https://doi.org/10.1109/TPAMI.2022.3200245) · [UniAD](https://openaccess.thecvf.com/content/CVPR2023/html/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.html) · [DriveVLM](https://proceedings.mlr.press/v270/tian25c.html) |
| Data and evaluation | What can a dataset, a simulator and a closed-loop benchmark each measure? | [Open X-Embodiment](https://ieeexplore.ieee.org/document/10611477) · [LIBERO](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) · [CARLA](https://proceedings.mlr.press/v78/dosovitskiy17a.html) · [nuScenes](https://openaccess.thecvf.com/content_CVPR_2020/html/Caesar_nuScenes_A_Multimodal_Dataset_for_Autonomous_Driving_CVPR_2020_paper.html) · [Bench2Drive](https://proceedings.neurips.cc/paper_files/paper/2024/hash/017761f94a1cd66d01c041aff85492c4-Abstract-Datasets_and_Benchmarks_Track.html) |
| Learning from experience | How can data collected by a policy improve later behavior? | [DAgger](https://proceedings.mlr.press/v15/ross11a.html) · [RoboCat](https://arxiv.org/abs/2306.11706) |

## Overview

- **Fast executor (S1):** produces actions or trajectories.
- **Slow deliberator (S2):** generates task-, subgoal- or maneuver-level guidance when the system invokes it.
- **Runtime harness:** supplies supporting functions such as memory, tools, checks and guards during execution.
- **System improver:** uses experience to produce updates that persist into later episodes.

The survey distinguishes four within-episode designs: pre-agentic baselines, programmatic and tool-using agents, fast-slow dual-system architectures, and unified fast-slow models. **Self-evolution is a cross-episode property**, and can be combined with any of these designs. In the system list, a system appears under self-evolving agents when it retains updates; otherwise it appears under its within-episode design.

## Representative systems

The list below follows the manuscript's Table 2: 44 systems that output executable actions or trajectories. The entries reflect the settings reviewed in the manuscript, not necessarily all settings in each original work. Source links are taken from its bibliography. Coverage extends through late November 2026.

**Domain:** Manip. = manipulation; Nav. = navigation; AD = autonomous driving. **Evaluation:** Sim-OL = open-loop simulation or logged-scene scoring; Sim-CL = closed-loop simulation; Real = real-world; S+R = simulation and real-world. **Updates:** Frozen = no retained update; Cross-Ep = computation across episodes. **Architecture:** E2E = learned policy without language; VLA = vision-language-action model; WAM = world-action model; Ext-VLM = separate S2 model; Shared = S2 shares weights with S1; Code/Tool = program or tool-based guidance; Unified = no separately scheduled S2 call. **Triggers:** Setup = task start or subtask boundary; Event = execution event; Val/Unc = value- or uncertainty-driven; Fixed = set interval. **Signals:** Sim-Priv = privileged simulator information; Rule Verif. = rule verifier; Judge = learned evaluator; Frozen Snap. = fixed evaluation snapshots. A dash denotes no such protocol in the named evaluation. Consult the manuscript for full definitions and context.

### Pre-agentic baselines

| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |
|---|---|---|---|---|
| [OpenVLA](https://proceedings.mlr.press/v270/kim25c.html) | Manip. · S+R | VLA | None | Frozen |
| [π₀](https://www.roboticsproceedings.org/rss21/p010.html) | Manip. · Real | VLA | None | Frozen |
| [ECoT](https://proceedings.mlr.press/v270/zawalski25a.html) | Manip. · Real | VLA | Fixed | Frozen |
| [DiffusionDrive](https://openaccess.thecvf.com/content/CVPR2025/html/Liao_DiffusionDrive_Truncated_Diffusion_Model_for_End-to-End_Autonomous_Driving_CVPR_2025_paper.html) | AD · Sim-OL | E2E | None | Frozen |
| [EMMA](https://openreview.net/forum?id=kH3t5lmOU8) | AD · Sim-OL | VLA | None | Frozen |
| [Neuro-symbolic guard](https://arxiv.org/abs/2608.11451) | AD · Sim-CL | E2E | None | Frozen |

### Programmatic and tool-using agents

| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |
|---|---|---|---|---|
| [Code as Policies](https://ieeexplore.ieee.org/document/10160591) | Manip. · S+R | Rule · Code/Tool | Setup | Frozen |
| [SO-101 agent](https://arxiv.org/abs/2610.36420) | Manip. · S+R | VLA · Code/Tool | Setup | Frozen |
| [Reins arm harness](https://arxiv.org/abs/2611.16632) | Manip. · Real | Rule · Code/Tool | Setup | Frozen |
| [HITCH](https://arxiv.org/abs/2611.08039) | Manip. · S+R | E2E · Code/Tool | Setup | Frozen |
| [ForceHarness](https://arxiv.org/abs/2611.21099) | Manip. · S+R | Rule · Code/Tool | Setup | Frozen |
| [MTRDrive](https://doi.org/10.1109/ICRA57385.2026.11697309) | AD · Sim-OL | VLA · Code/Tool | Setup | Frozen |

### Fast-slow dual-system architectures

| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |
|---|---|---|---|---|
| [OpenHelix](https://arxiv.org/abs/2505.03912) | Manip. · Sim-CL | E2E · Ext-VLM | Fixed | Frozen |
| [Fast-in-Slow](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8cf3760422b9d4505589a97c8f9569e7-Abstract-Conference.html) | Manip. · S+R | VLA · Shared | Fixed | Frozen |
| [Astra on RoboMME](https://arxiv.org/abs/2611.06184) | Manip. · Sim-CL | VLA · Ext-VLM | Event | Frozen |
| [TUD](https://arxiv.org/abs/2610.05025) | Manip. · S+R | VLA · Ext-VLM | Val/Unc | Frozen |
| [ASPEN](https://arxiv.org/abs/2610.36285) | Nav. · Sim-CL | Rule · Ext-VLM | Val/Unc | Frozen |
| [LOGIV](https://arxiv.org/abs/2610.40016) | Manip. · S+R | VLA · Rule | Event | Frozen |
| [DriveVLM-Dual](https://proceedings.mlr.press/v270/tian25c.html) | AD · S+R | E2E · Ext-VLM | Fixed | Frozen |
| [Senna](https://link.springer.com/article/10.1007/s11263-026-03002-y) | AD · Sim-OL | E2E · Ext-VLM | Unreported | Frozen |
| [FASIONAD++](https://doi.org/10.1109/ICRA57385.2026.11696634) | AD · Sim-OL · Sim-CL | E2E · Ext-VLM | Val/Unc | Frozen |
| [SIGMA](https://arxiv.org/abs/2610.09520) | AD · Sim-CL | Rule · Ext-VLM | Val/Unc | Frozen |
| [AutoAgent0](https://arxiv.org/abs/2610.18866) | AD · Sim-CL | E2E · Code/Tool | Event | Frozen |
| [Dual-process planner](https://arxiv.org/abs/2610.04088) | AD · Sim-CL | E2E · Rule | Val/Unc | Frozen |

### Unified fast-slow models

| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |
|---|---|---|---|---|
| [OneTwoVLA](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ebfabf372037aaa4a8d92c9b457ece3e-Abstract-Conference.html) | Manip. · Real | Unified | Val/Unc | Frozen |
| [Fast-WAM](https://arxiv.org/abs/2603.16666) | Manip. · S+R | WAM | None | Frozen |
| [GigaWorld-Policy](https://link.springer.com/chapter/10.1007/978-3-032-37553-7_18) | Manip. · S+R | WAM | None | Frozen |
| [DiMA](https://openaccess.thecvf.com/content/CVPR2025/html/Hegde_Distilling_Multi-modal_Large_Language_Models_for_Autonomous_Driving_CVPR_2025_paper.html) | AD · Sim-OL | Unified | None | Frozen |
| [DRIFT](https://arxiv.org/abs/2611.24719) | AD · Sim-OL · Sim-CL | Unified | None | Frozen |
| [AutoVLA](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2843fccca5bedd369a4764848b9bd546-Abstract-Conference.html) | AD · Sim-OL · Sim-CL | Unified | Val/Unc | Frozen |
| [CoC-CFG](https://arxiv.org/abs/2610.40002) | AD · Sim-OL · Sim-CL | Unified | Val/Unc | Frozen |
| [Scene-Adaptive VLA](https://arxiv.org/abs/2610.24590) | AD · Sim-CL | Unified | Val/Unc | Frozen |

### Self-evolving agents

| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |
|---|---|---|---|---|
| [LWD](https://arxiv.org/abs/2605.00416) | Manip. · Real | VLA | Cross-Ep | Weights · Human |
| [TwinBridge](https://arxiv.org/abs/2611.06442) | Manip. · S+R | E2E | Cross-Ep | Weights · Sim-Priv · Human |
| [FailBank](https://arxiv.org/abs/2609.39820) | Manip. · Sim-CL | VLA | Cross-Ep | Weights · Rule Verif. |
| [CoachSI](https://arxiv.org/abs/2611.25529) | Manip. · Sim-CL | WAM | Cross-Ep | Weights · Sim-Priv |
| [PyRUA-REAL](https://arxiv.org/abs/2611.06768) | Manip. · S+R | Rule · Code/Tool | Cross-Ep | Skill · Rule Verif. |
| [ACE-CaP-0](https://arxiv.org/abs/2611.16872) | Manip. · Real | Rule · Code/Tool | Cross-Ep | Skill · Human · Sim-Priv |
| [ReSkill](https://arxiv.org/abs/2611.10510) | Manip. · S+R | Rule · Code/Tool | Cross-Ep | Skill · Sim-Priv |
| [LEXP](https://arxiv.org/abs/2610.41320) | Manip. · Real | Rule · Ext-VLM | Cross-Ep | Mem/Rule · Judge |
| [RoboACE](https://arxiv.org/abs/2611.13034) | Manip. · Sim-CL | VLA · Ext-VLM | Cross-Ep | Harness · Frozen Snap. |
| [FastHarness](https://arxiv.org/abs/2610.31427) | Manip. · Sim-CL | VLA · Ext-VLM | Val/Unc · Cross-Ep | Harness · Judge |
| [REINS](https://arxiv.org/abs/2611.10748) | AD · Sim-CL · Sim-OL | Rule · Ext-VLM | Event · Cross-Ep | Mem/Rule · Rule Verif. |
| [EvoAD](https://arxiv.org/abs/2610.23886) | AD · Sim-OL · Sim-CL | E2E · WAM | Cross-Ep | Mem/Rule · Judge |

## Benchmarks and evaluations

The manuscript separates general-purpose closed-loop benchmarks from targeted and diagnostic evaluations. Settings and focus refer to the specific protocol discussed in the survey; a benchmark can support additional uses.

### Tier 1: general-purpose closed-loop benchmarks

| Benchmark | Domain & task | Setting & scale | Cross-episode protocol | Verifier & focus |
|---|---|---|---|---|
| [CALVIN](https://ieeexplore.ieee.org/document/9788026) | Manip. · instruction chains | Sim-CL · 34 tasks, 1,000 chains | -- | Sim-Priv · length of completed chains |
| [RoboTwin 2.0](https://proceedings.mlr.press/v306/chen26j.html) | Manip. · bimanual tasks | Sim-CL · 50 tasks, five embodiments | -- | Sim-Priv · success under domain randomization |
| [VLA-Arena](https://proceedings.mlr.press/v306/zhang26cp.html) | Manip. · robust execution | S+R · 170 simulation tasks in 11 suites | -- | Sim-Priv · success and safety across difficulty levels |
| [RoboDojo](https://arxiv.org/abs/2607.04434) | Manip. · generalist tasks | S+R · 42 simulated and 18 hardware tasks | -- | Sim-Priv · success and partial progress |
| [Bench2Drive](https://proceedings.neurips.cc/paper_files/paper/2024/hash/017761f94a1cd66d01c041aff85492c4-Abstract-Datasets_and_Benchmarks_Track.html) | AD · interactive driving | Sim-CL · 220 routes, 44 scenario types | -- | Rule Verif. · driving score and route success |
| [nuPlan](https://arxiv.org/abs/2106.11810v4) | AD · motion planning | Sim-CL · logs from four cities, non-reactive or reactive traffic | -- | Rule Verif. · safety, progress and driving quality |
| [LIBERO](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) | Manip. · continual tasks | Sim-CL · 130 tasks in four suites | Continual | Sim-Priv · success, transfer and interference |
| [RoboCasa365](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a05003fdb1e9562ab0c0a9719ea4de10-Abstract-Conference.html) | Manip. · household skills | Sim-CL · 365 tasks, 2,500 kitchens | Continual | Sim-Priv · success and transfer across tasks |

### Tier 2: targeted and diagnostic evaluations

| Benchmark | Domain & task | Setting & scale | Cross-episode protocol | Verifier & focus |
|---|---|---|---|---|
| [LIBERO-PRO](https://arxiv.org/abs/2510.03827) | Manip. · robustness | Sim-CL · five perturbation types | -- | Sim-Priv · success under object, scene and instruction shifts |
| [BEHAVIOR-Spatial](https://arxiv.org/abs/2610.34051) | Manip. · Nav. · spatial actions | Sim-CL · 24 action tasks | -- | Sim-Priv · soft success under layout and target shifts |
| [VA-Bench](https://arxiv.org/abs/2609.19554) | Manip. · metric control | Sim-CL · 14 task families | -- | Sim-Priv · viewpoint selection and grounded execution |
| [NAVSIM](https://proceedings.neurips.cc/paper_files/paper/2024/hash/32768f7faf1995026ef9821c696f3404-Abstract-Datasets_and_Benchmarks_Track.html) | AD · trajectory planning | Sim-OL · 103k training and 12k test samples | -- | Rule Verif. · PDMS on non-reactive traffic logs |
| [4DLidarOpen](https://arxiv.org/abs/2605.18074) | AD · ego planning | Sim-OL · one-second sensor context, three-second forecasts | -- | Logged trajectories · displacement and heading errors |
| [Fail2Drive](https://ieeexplore.ieee.org/abstract/document/11777025) | AD · long-tail driving | Sim-CL · 100 route pairs, 17 new scenario classes | -- | Rule Verif. · shifted-route score and success |
| [Bench2Drive-VL](https://arxiv.org/abs/2604.01259) | AD · VLM trajectory control | Sim-CL · interactive Bench2Drive routes | -- | Rule Verif. · driving score on the execution track |
| [DriveHierarchy](https://arxiv.org/abs/2609.31814) | AD · VLM execution | Sim-CL · 100 curated driving scenarios | -- | Simulator metrics · closed-loop execution tier |
| [NavSafe-∞](https://arxiv.org/abs/2609.26618) | AD · driving safety | Sim-CL · 280 scenarios, 28 event types | -- | Rule Verif. · event-level safety and progress |
| [ReactBench-AD](https://arxiv.org/abs/2611.20011) | AD · hazard response | Sim-OL · 3,228 NAVSIM and 1,045 PAI-AV scenes | -- | Trajectory response · inserted hazards |
| [Failure-boundary profiles](https://arxiv.org/abs/2611.06453) | AD · Nav. · constrained passage | Sim-CL · seven CARLA and three warehouse scenario families | -- | Rule Verif. · commitment and passage without contact |
| [SO-101 Bench](https://arxiv.org/abs/2610.36420) | Manip. · spatial actions | S+R · 45 paired layouts | -- | Success and rank agreement across simulation and hardware |
| [SimplerEnv](https://proceedings.mlr.press/v270/li25c.html) | Manip. · simulator fidelity | S+R · paired Google Robot and WidowX setups | -- | Task success · sim-real correlation |
| [LLM4Robot-Bench](https://arxiv.org/abs/2610.34527) | Manip. · contact-rich tasks | S+R · 16 tasks across three contact levels | -- | Human · Sim-Priv · success by contact demand |
| [RoboMME](https://proceedings.mlr.press/v306/dai26c.html) [additional source](https://arxiv.org/abs/2606.22338) | Manip. · memory | S+R · 16 simulated tasks, four hardware counterparts | -- | Sim-Priv · success with perceptual and cross-session interference |
| [RoboRisk](https://arxiv.org/abs/2611.14115) | Manip. · safety | S+R · 92 simulated and 13 hardware tasks | -- | Human · harm and safe task success |
| [EmbodiedCLBench](https://arxiv.org/abs/2610.13021) | Manip. · continual decisions | Offline replay · 168 basic and 100 compositional tasks | Continual | State-transition checks · held-out composition |
| [VABAR](https://arxiv.org/abs/2611.06881) | Manip. · program revision | Sim-CL · six task classes, 33 reusable skills | Revision | Sim-Priv · held-out success after execution feedback |

## Training and evaluation

The survey covers imitation learning, reinforcement learning, on-policy distillation, non-parametric optimization, reward modeling and verification. It also discusses reporting task success alongside latency, model calls and inference cost, and evaluating retained revisions on held-out tasks.

## Contributing

Suggestions and corrections are welcome. Please include the original paper or project link and indicate the relevant domain, system design or benchmark protocol. Review entries against primary sources before adding claims.

## Citation

Citation details will be added when the survey is publicly available.
