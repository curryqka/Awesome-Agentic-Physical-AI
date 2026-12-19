<h1 align="center">Agentic4PAI · Agentic Physical AI Survey 🤖🚗</h1>

<p align="center">
  <a href="https://zenodo.org/records/25022311"><img src="https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25022311-1682D4?logo=zenodo&amp;logoColor=white" alt="Zenodo preprint DOI 10.5281/zenodo.25022311"></a>
  <a href="https://github.com/curryqka/Awesome-Agentic-Physical-AI/stargazers"><img src="https://img.shields.io/github/stars/curryqka/Awesome-Agentic-Physical-AI?style=social" alt="GitHub stars"></a>
  <a href="https://github.com/curryqka/Awesome-Agentic-Physical-AI/forks"><img src="https://img.shields.io/github/forks/curryqka/Awesome-Agentic-Physical-AI?style=social" alt="GitHub forks"></a>
  <a href="https://github.com/curryqka/Awesome-Agentic-Physical-AI/issues"><img src="https://img.shields.io/github/issues/curryqka/Awesome-Agentic-Physical-AI" alt="Open GitHub issues"></a>
</p>

**English** | [简体中文](README.zh-CN.md) · [中文论文导读](https://curryqka.github.io/Awesome-Agentic-Physical-AI/zh/)

[Agentic4PAI project page](https://curryqka.github.io/Awesome-Agentic-Physical-AI/) · [Compare 55 systems](https://curryqka.github.io/Awesome-Agentic-Physical-AI/agentic4pai-systems.html) · [Preprint PDF](https://curryqka.github.io/Awesome-Agentic-Physical-AI/assets/agentic-systems-survey.pdf) · [Full paper index · 783 entries](PAPERS.md) · [Plain-text resource guide](https://curryqka.github.io/Awesome-Agentic-Physical-AI/llms.txt)

**[Agentic4PAI](https://curryqka.github.io/Awesome-Agentic-Physical-AI/)** is the companion reading list and data repository for the survey by Kangan Qian et al.

**Original preprint** · Qian, K., et al. (2026). *A Survey of Agentic Systems in the Physical World: From Fast-Slow Control to Self-Evolution* [Preprint]. [Zenodo](https://zenodo.org/records/25022311). https://doi.org/10.5281/zenodo.25022311 · [BibTeX](docs/citation.bib)

The Agentic Physical AI survey compares 55 systems for robot manipulation, mobile navigation and autonomous driving. **Fast-slow control** asks when slow reasoning should guide a fast executor. **Self-evolution** asks which changes from experience survive into the next episode.

**[V2 author preprint, 19 December 2026](https://curryqka.github.io/Awesome-Agentic-Physical-AI/assets/Agentic4PAI-V2.pdf)** · [Reproduce the figure and counts](analysis/README.md) · [Inspect the annotations](data/evidence_annotations.csv)

Among 45 agentic systems, 22 of 31 in manipulation and navigation report hardware trials, compared with one of 14 in driving. Omitting each agentic paradigm in turn leaves a gap of 59.0–73.9 percentage points. The analysis uses the same systems and benchmarks as Tables 3 and 4 of the original preprint.

🤝 **Contributions welcome!** Know a paper, dataset, benchmark, or tool we should include? [Open an issue](https://github.com/curryqka/Awesome-Agentic-Physical-AI/issues/new) or [submit a pull request](https://github.com/curryqka/Awesome-Agentic-Physical-AI/compare). Corrections to existing entries are welcome too.

📬 **Questions or suggestions?** Email Kangan Qian (<kqian10@ucsc.edu>), Zilin Huang (<zilin.huang@wisc.edu>), or Qijun Han (<qhan16@ucsc.edu>).

## Contents

- [Landmark reading guide](#landmark-reading-guide)
- [Full paper index](PAPERS.md)
- [Overview](#overview)
- [Streaming control](#streaming-control)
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
- **Slow deliberator (S2):** generates task-, subgoal- or maneuver-level guidance.
- **Scheduler:** decides when S2 runs, with fixed, event, or value and uncertainty triggers; in a unified model the model itself takes this role.
- **Runtime harness:** supplies memory, tools, verifiers and guards during execution.
- **System improver:** uses experience to produce updates that persist into later episodes.

A system counts as agentic if its deployed configuration uses S2 guidance during an episode or if its improver uses execution experience to generate and retain revisions across episodes.

The survey compares four within-episode designs. A pre-agentic baseline runs a single executor, which may include inline reasoning at every step or at a set interval, or a runtime guard. Programmatic and tool-using agents write code, compose skills or call tools to carry out a task. In a fast-slow dual system, a slow branch guides an action or trajectory executor during control. In a unified fast-slow model, the executor controls the timing, amount or influence of its own deliberation. **Self-evolution is a cross-episode property** that can extend any of these designs. The list groups systems with retained updates under self-evolving agents and all others by their deployed within-episode design.

## Streaming control

A cup slides as the gripper approaches. How late can a new observation still change the grasp? The V2 discussion in §§6.2 and 7.3 follows this question through the control loop.

- [RTC](https://proceedings.neurips.cc/paper_files/paper/2025/hash/300ccb2187dedd4edcc07f7e76d8e553-Abstract-Conference.html) predicts the next action chunk while the robot executes the current one. [DynamicVLA](https://arxiv.org/abs/2601.22153) skips actions whose execution times have passed. [PACT-VLA](https://arxiv.org/abs/2610.28019) uses a fresh observation to choose among candidate chunks before execution.
- [StreamRUA](https://arxiv.org/abs/2612.26902) checks queued commands against live observations and can interrupt motion. In [SuperServo](https://arxiv.org/abs/2612.28275), the [Skydive interface](https://openai.com/index/meet-skydive/) lets the planner observe a simulated arm in motion and revise upcoming waypoints.
- [RUABench](https://arxiv.org/abs/2612.25287) tests how much extra reasoning helps when a simulated scene can change during inference. For a given S2 budget, how often does the correction reach the robot in time?

## Representative systems

This section lists **167 systems** across five paradigms. Each group starts with the comparison rows from the survey’s Table 3 (55 systems in total), followed by additional systems in the companion guide (112 in total). Each added entry describes how the system produces actions, plans a trajectory or learns from execution. We fixed the Table 3 comparison in early December 2026. V2 discusses selected related work through December 17.

**Domain:** Manip. = manipulation; Nav. = navigation; AD = autonomous driving. **Evaluation:** Sim-OL = open-loop simulation or logged-scene scoring; Sim-CL = closed-loop simulation; Real = real-world; S+R = simulation and real-world. **Updates:** Frozen = no retained update; Cross-Ep = computation across episodes. **Architecture:** E2E = learned policy without language; VLA = vision-language-action model; WAM = world-action model; MoT = mixture of transformers; Ext-VLM = separate S2 model; Shared = S2 shares weights with S1; Code/Tool = program or tool-based guidance; Unified = one model sets the timing, amount or influence of its own deliberation at deployment, with no separate S2 call; models whose slow pathway serves only training, or whose inline reasoning follows a fixed interval, are listed as pre-agentic baselines. **Triggers:** Setup = task start or subtask boundary; Event = scene change or execution feedback; Val/Unc = value- or uncertainty-driven; Fixed = set interval. **Signals:** Sim-Priv = privileged simulator information; Rule Verif. = rule verifier; Judge = learned evaluator; Frozen Snap. = fixed evaluation snapshots. A dash denotes no such protocol in the named evaluation. Consult the manuscript for full definitions and context.

### Pre-agentic baselines

| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |
|---|---|---|---|---|
| [OpenVLA](https://proceedings.mlr.press/v270/kim25c.html) | Manip. · S+R | VLA | None | Frozen |
| [ECoT](https://proceedings.mlr.press/v270/zawalski25a.html) | Manip. · Real | VLA | Fixed | Frozen |
| [π₀](https://www.roboticsproceedings.org/rss21/p010.html) | Manip. · Real | VLA | None | Frozen |
| [Fast-WAM](https://arxiv.org/abs/2603.16666) | Manip. · S+R | WAM | None | Frozen |
| [GigaWorld-Policy](https://link.springer.com/chapter/10.1007/978-3-032-37553-7_18) | Manip. · S+R | WAM | None | Frozen |
| [DiffusionDrive](https://openaccess.thecvf.com/content/CVPR2025/html/Liao_DiffusionDrive_Truncated_Diffusion_Model_for_End-to-End_Autonomous_Driving_CVPR_2025_paper.html) | AD · Sim-OL | E2E | None | Frozen |
| [EMMA](https://openreview.net/forum?id=kH3t5lmOU8) | AD · Sim-OL | VLA | None | Frozen |
| [DiMA](https://openaccess.thecvf.com/content/CVPR2025/html/Hegde_Distilling_Multi-modal_Large_Language_Models_for_Autonomous_Driving_CVPR_2025_paper.html) | AD · Sim-OL | E2E | None | Frozen |
| [DRIFT](https://arxiv.org/abs/2611.24719) | AD · Sim-OL · Sim-CL | E2E | None | Frozen |
| [Neuro-symbolic guard](https://arxiv.org/abs/2608.11451) | AD · Sim-CL | E2E | None | Frozen |

| Additional system | Domain | How it works |
|---|---|---|
| [RT-1](https://www.roboticsproceedings.org/rss19/p025.html) | Manipulation | A transformer maps a camera history and a language instruction to discretized robot actions. |
| [RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html) | Manipulation | Robot actions are encoded as tokens so a vision-language model can learn control alongside web tasks. |
| [π₀.₅](https://proceedings.mlr.press/v305/black25a.html) | Manipulation | A VLA co-trained on heterogeneous robot and web data infers a high-level subtask and then low-level actions with one model. |
| [π₀.₆](https://www.roboticsproceedings.org/rss22/p087.html) | Manipulation | The base VLA of π*₀.₆, an evolution of π₀.₅, maps observations and instructions to actions. |
| [Diffusion Policy](https://journals.sagepub.com/doi/10.1177/02783649241273668) | Manipulation | A conditional diffusion model denoises an action sequence and replans as new observations arrive. |
| [ACT (ALOHA)](https://www.roboticsproceedings.org/rss19/p016.html) | Manipulation | A policy trained on teleoperated demonstrations predicts action chunks for coordinated two-arm manipulation. |
| [PerAct](https://proceedings.mlr.press/v205/shridhar23a.html) | Manipulation | A language-conditioned policy selects a 3D action from a voxelized scene. |
| [VIMA](https://arxiv.org/abs/2210.03094) | Manipulation | Interleaved text and images specify manipulation tasks, and the policy predicts actions from the prompt and interaction history. |
| [Octo](https://roboticsproceedings.org/rss20/p090.html) | Manipulation | A generalist policy pretrained on trajectories from multiple robots can be adapted to new observations and action spaces. |
| [GR-1](https://proceedings.iclr.cc/paper_files/paper/2024/hash/2c37c5bcef24b9541550261dcd63261b-Abstract-Conference.html) | Manipulation | After video generative pretraining, one GPT-style model predicts future frames together with robot actions. |
| [3D Diffusion Policy (DP3)](https://www.roboticsproceedings.org/rss20/p067.html) | Manipulation | A compact point-cloud representation conditions a diffusion policy for manipulation. |
| [DD-PPO PointGoal agent](https://openreview.net/forum?id=H1gX8C4YPr) | Navigation | Distributed reinforcement learning trains a navigation policy to reach a specified goal in unseen simulated environments. |
| [HAMT](https://arxiv.org/abs/2110.13309) | Navigation | A navigation transformer uses the instruction and a history of panoramic observations to choose the next move. |
| [ViNT](https://proceedings.mlr.press/v229/shah23a.html) | Navigation | One goal-conditioned visual policy learns from several robot platforms and predicts waypoints toward a goal image. |
| [NoMaD](https://arxiv.org/abs/2310.07896) | Navigation | Masking the goal image lets one diffusion policy generate navigation or exploration actions. |
| [Learning by Cheating](https://proceedings.mlr.press/v100/chen20a.html) | Driving | A vision-based driver imitates a teacher that can observe the privileged simulator state. |
| [TransFuser](https://doi.org/10.1109/TPAMI.2022.3200245) | Driving | Transformer fusion combines camera and LiDAR features to guide the driving policy. |
| [TCP](https://arxiv.org/abs/2206.08129) | Driving | A trajectory prediction branch guides direct control prediction for end-to-end driving. |
| [UniAD](https://openaccess.thecvf.com/content/CVPR2023/html/Hu_Planning-Oriented_Autonomous_Driving_CVPR_2023_paper.html) | Driving | Tracking, mapping, motion forecasting and occupancy prediction support a shared planning objective. |
| [VAD](https://openaccess.thecvf.com/content/ICCV2023/html/Jiang_VAD_Vectorized_Scene_Representation_for_Efficient_Autonomous_Driving_ICCV_2023_paper.html) | Driving | Vectorized road geometry and agent motion constrain the planned ego trajectory. |
| [GenAD](https://link.springer.com/chapter/10.1007/978-3-031-73650-6_6) | Driving | End-to-end driving is cast as generating future trajectories in a learned latent space. |
| [Hierarchical end-to-end DRL](https://arxiv.org/abs/2409.17659) | Driving | A deep reinforcement learning driving policy reads features from a BEV semantic segmentation of the surround-view cameras, so its feature extractor maps onto perception. |
| [DriveTransformer](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a7afc9957f1190223763b6ea93218f98-Abstract-Conference.html) | Driving | One transformer lets agent, map and planning queries attend to each other, to raw sensor features and to their own history. |
| [Diffusion Planner](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5c0cd43063f087eb32e572d040a19cd2-Abstract-Conference.html) | Driving | A diffusion transformer denoises the ego plan together with the future motion of nearby vehicles, and classifier guidance adjusts driving behavior at inference time. |
| [OpenDriveVLA](https://ojs.aaai.org/index.php/AAAI/article/view/38386) | Driving | An open-source driving VLA generates trajectories from 2D and 3D instance-aware visual tokens, ego state and driver commands. |
| [DriveAdapter](https://arxiv.org/abs/2308.00398) | Driving | An adapter aligns learned perception features with the representations expected by a trained driving planner. |
| [Commit2Drive](https://arxiv.org/abs/2611.34614) | Driving | A driving VLA treats its language decision as a commitment that the planned trajectory must satisfy. |
| [SilentWAM](https://arxiv.org/abs/2611.29125) | Driving | A driving world action model plans from the hidden states of masked future tokens instead of decoding future frames. |
| [FastWorld](https://arxiv.org/abs/2611.28779) | Driving | A decision-aware driving world model supports planning at 132 frames per second. |
| [CausalPlanner](https://doi.org/10.1109/LRA.2026.3671558) | Driving | Counterfactual reasoning and causal intervention pick out the traffic elements that most affect the ego plan, which counters the causal confusion of imitation-learned planners. |
| [iDriveVLA](https://arxiv.org/abs/2609.30818) | Driving | A VLM sets scene-specific criterion weights for a safety-aware scorer, which selects one trajectory from the candidates of a multi-modal planner. |
| [Dynamic Forcing](https://arxiv.org/abs/2611.33799) | Manipulation | A world action model keeps a few dynamic tokens and uses dense future frames only as training-time guidance. |
| [ζ₀](https://arxiv.org/abs/2611.29277) | Humanoid control | A humanoid world action model jointly predicts the scene and the body’s response. |
| [nanoAstra](https://arxiv.org/abs/2611.29338) | Manipulation | A 9B VLM is trained as a manipulation foundation model that acts through parameterized semantic action primitives. |
| [VLA ≈ kNN](https://arxiv.org/abs/2611.13160) | Manipulation | Retrieving demonstration action chunks without training gives a strong reference point for VLA evaluation. |
| [FLARE](https://proceedings.mlr.press/v305/zheng25a.html) | Manipulation | A diffusion policy learns to anticipate future observations in latent space while predicting actions. |
| [ReCogDrive](https://iclr.cc/virtual/2026/poster/10010169) | Driving | A driving VLM conditions a diffusion trajectory planner at every step, which is further trained with reinforcement learning. |
| [RAFT](https://arxiv.org/abs/2611.04368) | Manipulation | Reasoning adapters are trained first and kept frozen while actions are fine-tuned. |

### Programmatic and tool-using agents

| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |
|---|---|---|---|---|
| [Code as Policies](https://ieeexplore.ieee.org/document/10160591) | Manip. · S+R | Rule · Code/Tool | Setup | Frozen |
| [SO-101 agent](https://arxiv.org/abs/2610.36420) | Manip. · S+R | VLA · Code/Tool | Setup | Frozen |
| [Reins arm harness](https://arxiv.org/abs/2611.16632) | Manip. · Real | Rule · Code/Tool | Setup | Frozen |
| [HITCH](https://arxiv.org/abs/2611.08039) | Manip. · S+R | E2E · Code/Tool | Setup | Frozen |
| [ForceHarness](https://arxiv.org/abs/2611.21099) | Manip. · S+R | Rule · Code/Tool | Setup | Frozen |
| [ZAP](https://arxiv.org/abs/2610.35817) | Manip. · S+R | Rule · Code/Tool | Event | Frozen |
| [Robo-MOPD](https://arxiv.org/abs/2611.30997) | Manip. · Sim-CL | VLA · Code/Tool | Event | Frozen |
| [MTRDrive](https://doi.org/10.1109/ICRA57385.2026.11697309) | AD · Sim-OL | VLA · Code/Tool | Setup | Frozen |

| Additional system | Domain | How it works |
|---|---|---|
| [SayCan](https://proceedings.mlr.press/v205/ichter23a.html) | Mobile manipulation | Skill selection combines a language model’s estimate of task relevance with the robot’s estimate of skill feasibility. |
| [Inner Monologue](https://proceedings.mlr.press/v205/huang23c.html) | Manipulation | A language planner uses feedback about the scene and skill outcomes to choose what the robot should do next. |
| [VoxPoser](https://proceedings.mlr.press/v229/huang23b.html) | Manipulation | Language-generated code builds 3D value maps that a motion planner uses to synthesize robot trajectories. |
| [ReKep](https://proceedings.mlr.press/v270/huang25g.html) | Manipulation | A vision-language model expresses task stages as constraints on keypoints. An optimizer turns them into motions. |
| [SayPlan](https://proceedings.mlr.press/v229/rana23a.html) | Mobile manipulation | A language planner searches a 3D scene graph and revises multi-room robot plans using simulator feedback. |
| [LLM-Planner](https://arxiv.org/abs/2212.04088) | Mobile manipulation | Few-shot language planning uses observations to update subgoals during household instruction following. |
| [SayNav](https://arxiv.org/abs/2309.04077) | Navigation | A scene graph grounds language-generated subgoals that a local navigation policy executes. |
| [Agent-Driver](https://openreview.net/forum?id=UPE6WYE8vg) | Driving | A language agent queries driving tools and retrieves past experience before planning an ego trajectory. |
| [LanguageMPC](https://arxiv.org/abs/2310.03026) | Driving | A language model translates high-level driving decisions into parameters for a model-predictive controller. |
| [RoboHarness-RL](https://arxiv.org/abs/2611.32016) | Manipulation | A compact VLM learns multi-turn tool calls for manipulation through reinforcement learning on task outcomes. |
| [EmbodyAgent](https://arxiv.org/abs/2611.26196) | Manipulation | A code-as-policy VLM agent is post-trained with teacher distillation, supervised fine-tuning and reinforcement learning. |
| [ACAP](https://arxiv.org/abs/2611.31205) | Manipulation | Several coding agents control one robot asynchronously to reduce the time cost of control. |
| [SketchMate](https://arxiv.org/abs/2610.41844) | Manipulation | A VLM measures geometric primitives and mate frames with tools, and a planner performs precision insertion. |
| [WorldSketch](https://arxiv.org/abs/2611.00513) | Mobile manipulation | A VLM builds a minimal kinematic world model on which a geometric planner optimizes contact and motion. |
| [Objectives as Policies](https://arxiv.org/abs/2611.18298) | Manipulation | A VLM writes staged cost programs that a shared sampling-based model-predictive controller executes. |
| [3D skill envelopes](https://arxiv.org/abs/2611.32245) | Manipulation | The volume swept by a frozen VLA’s successful executions becomes a tool for skill ordering and code repair. |
| [PyRUA-Dex](https://arxiv.org/abs/2611.33144) | Manipulation | Skills explored by parallel coding agents are distilled into programmatic bimanual dexterous policies. |
| [CodeWAM](https://arxiv.org/abs/2611.32483) | Driving | Executable code represents ego dynamics inside a driving world action model that scores candidate plans. |

### Fast-slow dual-system architectures

| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |
|---|---|---|---|---|
| [OpenHelix](https://arxiv.org/abs/2505.03912) | Manip. · Sim-CL | E2E · Ext-VLM | Fixed | Frozen |
| [Fast-in-Slow](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8cf3760422b9d4505589a97c8f9569e7-Abstract-Conference.html) | Manip. · S+R | VLA · Shared | Fixed | Frozen |
| [Astra on RoboMME](https://arxiv.org/abs/2611.06184) | Manip. · Sim-CL | VLA · Ext-VLM | Event | Frozen |
| [TUD](https://arxiv.org/abs/2610.05025) | Manip. · S+R | VLA · Ext-VLM | Val/Unc | Frozen |
| [ASPEN](https://arxiv.org/abs/2610.36285) | Nav. · Sim-CL | Rule · Ext-VLM | Val/Unc | Frozen |
| [LOGIV](https://arxiv.org/abs/2610.40016) | Manip. · S+R | VLA · Rule | Event | Frozen |
| [RePlan-VLA](https://arxiv.org/abs/2611.23843) | Manip. · S+R | WAM · Ext-VLM | Event | Frozen |
| [RoC](https://arxiv.org/abs/2611.26341) | Manip. · S+R | WAM · Ext-VLM | Event | Frozen |
| [DriveVLM-Dual](https://proceedings.mlr.press/v270/tian25c.html) | AD · S+R | E2E · Ext-VLM | Fixed | Frozen |
| [Senna](https://link.springer.com/article/10.1007/s11263-026-03002-y) | AD · Sim-OL | E2E · Ext-VLM | Unreported | Frozen |
| [FASIONAD](https://doi.org/10.1109/ICRA57385.2026.11696634) | AD · Sim-OL · Sim-CL | E2E · Ext-VLM | Val/Unc | Frozen |
| [SIGMA](https://arxiv.org/abs/2610.09520) | AD · Sim-CL | Rule · Ext-VLM | Val/Unc | Frozen |
| [AutoAgent0](https://arxiv.org/abs/2610.18866) | AD · Sim-CL | E2E · Code/Tool | Event | Frozen |
| [Dual-process planner](https://arxiv.org/abs/2610.04088) | AD · Sim-CL | E2E · Rule | Val/Unc | Frozen |

| Additional system | Domain | How it works |
|---|---|---|
| [RoboDual](https://arxiv.org/abs/2410.08001) | Manipulation | A slower generalist supplies guidance to a faster specialist that produces the robot’s actions. |
| [HiRT](https://proceedings.mlr.press/v270/zhang25b.html) | Manipulation | The fast controller reuses the most recent vision-language representation while the slow model refreshes it. |
| [Hi Robot](https://proceedings.mlr.press/v267/shi25d.html) | Manipulation | A high-level VLA translates an open-ended request or verbal correction into instructions for a low-level VLA. |
| [GR00T N1](https://arxiv.org/abs/2503.14734) | Manipulation | A slower vision-language backbone conditions a fast action module for humanoid control. |
| [Galaxea G0](https://arxiv.org/abs/2509.00576) | Mobile manipulation | A VLM plans subtask instructions that a VLA executes on a mobile bimanual robot. |
| [ThinkAct](https://papers.neurips.cc/paper_files/paper/2025/hash/7749f9c0d5ff109231be21e910a3ced2-Abstract-Conference.html) | Manipulation | A reasoning model encodes a visual plan into a latent representation used by a separate action policy. |
| [CoT-WAM](https://arxiv.org/abs/2611.23803) | Manipulation | A jointly trained VLM computes plan latents in one forward pass at every replanning step, and a world action model predicts a goal image from them before generating actions. |
| [NaVILA](https://www.roboticsproceedings.org/rss21/p018.html) | Navigation | A VLA issues spatial commands, such as a forward distance, for a learned legged-locomotion policy to execute. |
| [AsyncDriver](https://link.springer.com/chapter/10.1007/978-3-031-72764-1_2) | Driving | An LLM supplies instruction features to a real-time planner at a fixed frame interval, so the planner keeps its rate. |
| [SOLVE](https://openaccess.thecvf.com/content/CVPR2025/html/Chen_SOLVE_Synergy_of_Language-Vision_and_End-to-End_Networks_for_Autonomous_Driving_CVPR_2025_paper.html) | Driving | A driving planner and a vision-language model share visual features and run on different schedules. |
| [ETA](https://openaccess.thecvf.com/content/ICCV2025/html/Hamdan_ETA_Efficiency_through_Thinking_Ahead_A_Dual_Approach_to_Self-Driving_ICCV_2025_paper.html) | Driving | A fast driving policy uses a forecast of slow-model features while the next expensive inference is pending. |
| [AdaDrive](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_AdaDrive_Self-Adaptive_Slow-Fast_System_for_Language-Grounded_Autonomous_Driving_ICCV_2025_paper.html) | Driving | A learned activation decides when the LLM is called and how strongly its output steers a lightweight planner. |
| [DASH](https://arxiv.org/abs/2611.11854) | Manipulation | A humanoid VLA runs its vision-language backbone and action head as separate processes, so control keeps its rate. |
| [Leap-VLA](https://arxiv.org/abs/2611.01011) | Manipulation | A high-rate action expert is conditioned on the age of a cached low-rate VLM state. |
| [CauSyncVLA](https://arxiv.org/abs/2611.25667) | Manipulation | A causal latent world model predicts current perception from delayed visual anchors for asynchronous control. |
| [Asynchronous Robot Policies](https://arxiv.org/abs/2611.05155) | Manipulation | A lightweight action expert reads the latest key-value memory of a semantic VLM and is trained for its staleness. |
| [REA](https://arxiv.org/abs/2610.42053) | Manipulation | Policies are routed by success rates measured in advance, a visual judge checks each policy return, and a shared-budget ladder escalates recovery. |
| [RoboHarness-Zero](https://arxiv.org/abs/2611.30550) | Manipulation | A frozen VLA handles continuous control while a zero-shot VLM plans, monitors and falls back to primitive code. |
| [EmboEagle](https://arxiv.org/abs/2611.31173) | Manipulation | A VLM orchestrator with persistent geometric memory runs a subtask-conditioned world action model in long-horizon manipulation. |
| [InteractVLA](https://arxiv.org/abs/2611.22584) | Manipulation | A flow-based VLA becomes a steerable tool that follows agent-specified end-effector targets. |
| [AgenticJevNav](https://arxiv.org/abs/2611.19912) | Navigation | A navigation agent consults a judge only when it is blocked, fails or makes little progress. |
| [LeaP-VLN](https://arxiv.org/abs/2611.20676) | Navigation | An independent progress verifier confirms subtask completion before the navigation agent advances. |
| [MATCH](https://arxiv.org/abs/2610.38248) | Navigation | Planner and executor are trained jointly on-policy for instruction following in continuous environments. |
| [LLM-guided planar loco-manipulation](https://arxiv.org/abs/2610.40248) | Mobile manipulation | An LLM planner outputs skills, objects and geometric targets for a quadruped that pushes objects. |
| [VG-Steer](https://arxiv.org/abs/2611.25199) | Manipulation | A VLM selects task-relevant entity pairs and transfers fine motions from successful trajectories to steer a frozen policy. |
| [Robo-MLT](https://arxiv.org/abs/2611.13039) | Manipulation | A dual-system design coordinates high-level planning and low-level execution in long-horizon laboratory tasks. |
| [Blind-spot cooperative perception](https://arxiv.org/abs/2611.10819) | Driving | A VLM infers blind spots and requests perception from other vehicles through dialogue. |

### Unified fast-slow models

| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |
|---|---|---|---|---|
| [OneTwoVLA](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ebfabf372037aaa4a8d92c9b457ece3e-Abstract-Conference.html) | Manip. · Real | Unified | Val/Unc | Frozen |
| [AutoVLA](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2843fccca5bedd369a4764848b9bd546-Abstract-Conference.html) | AD · Sim-OL · Sim-CL | Unified | Val/Unc | Frozen |
| [CoC-CFG](https://arxiv.org/abs/2610.40002) | AD · Sim-OL · Sim-CL | Unified | Val/Unc | Frozen |
| [Scene-Adaptive VLA](https://arxiv.org/abs/2610.24590) | AD · Sim-CL | Unified | Val/Unc | Frozen |

| Additional system | Domain | How it works |
|---|---|---|
| [AdaThinkDrive](https://arxiv.org/abs/2509.13769) | Driving | The model learns when explicit reasoning improves a trajectory enough to use its slow mode. |
| [Bind-WAM](https://arxiv.org/abs/2611.15368) | Manipulation | A router lets a world action model imagine future frames only when language-object binding is uncertain. |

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
| [SOLVE (keyposes)](https://arxiv.org/abs/2611.34750) | Manip. · S+R | Rule · Code/Tool | Event · Cross-Ep | Mem/Rule · Sim-Priv |
| [ESI](https://arxiv.org/abs/2611.18176v2) | Manip. · Sim-CL | VLA · Ext-VLM | Setup · Cross-Ep | Weights · Judge |
| [RoboEvo²](https://arxiv.org/abs/2611.34675) | Manip. · S+R | VLA · Code/Tool | Cross-Ep | Weights · Skill · Sim-Priv |
| [TinyAstral](https://arxiv.org/abs/2610.41216) | Manip. · S+R | Rule · Code/Tool | Cross-Ep | Harness · Weights · Sim-Priv |
| [JiL](https://arxiv.org/abs/2611.30188) | Manip. · S+R | WAM · Ext-VLM | Val/Unc · Cross-Ep | Weights · Sim-Priv |
| [REINS](https://arxiv.org/abs/2611.10748) | AD · Sim-CL · Sim-OL | Rule · Ext-VLM | Event · Cross-Ep | Mem/Rule · Rule Verif. |
| [EvoAD](https://arxiv.org/abs/2610.23886) | AD · Sim-OL · Sim-CL | E2E · WAM | Cross-Ep | Mem/Rule · Judge |
| [ROSE-Drive](https://arxiv.org/abs/2611.30438) | AD · Sim-CL | E2E · Ext-VLM | Fixed · Cross-Ep | Skill · Harness · Rule Verif. |
| [AgentMoT](https://arxiv.org/abs/2611.30389) | AD · Sim-CL | MoT · Shared | Event · Val/Unc · Cross-Ep | Weights · Skill · Rule Verif. |

| Additional system | Domain | How it works |
|---|---|---|
| [RoboCat](https://arxiv.org/abs/2306.11706) | Manipulation | A task-adapted agent collects new robot trajectories that are added to the data for the next generalist policy. |
| [π*₀.₆ (RECAP)](https://www.roboticsproceedings.org/rss22/p087.html) | Manipulation | Real robot rollouts and expert corrections supply experience for advantage-conditioned policy updates. |
| [DiLu](https://proceedings.iclr.cc/paper_files/paper/2024/hash/93c936b9e492def9c00782cab79dbc6d-Abstract-Conference.html) | Driving | The driving agent reflects on its decisions, stores the resulting experience and retrieves it in later scenarios. |
| [LeapAD](https://proceedings.neurips.cc/paper_files/paper/2024/hash/df04a35d907e894d59d4eab1f92bc87b-Abstract-Conference.html) | Driving | A slower analytical process contributes experience to a memory bank that guides later driving decisions. |
| [DTCCL](https://arxiv.org/abs/2512.18988) | Driving | Each disengagement on an autonomous bus route triggers cloud-side augmentation that perturbs the surrounding agents, and contrastive continual learning then updates the planner in a cloud–edge loop. |
| [Teaching a Tree to Recover](https://arxiv.org/abs/2610.39775) | Navigation | An LLM supervisor is distilled online into a decision tree whose unneeded rules counterfactual replay retires. |
| [XMind](https://arxiv.org/abs/2611.32209) | Driving | An LLM driving agent revises its decision when counterfactually verified risk memories conflict with it. |
| [Ask to Evolve](https://arxiv.org/abs/2610.39446) | Navigation | A navigation harness combines help-seeking with persistent spatial memory that improves with retained experience. |
| [Agentic-Teacher](https://arxiv.org/abs/2611.17394) | Manipulation | A coding agent writes demonstration generators from VLA failure states, and the frozen base model filters the data. |
| [Gated recursive self-improvement](https://arxiv.org/abs/2611.36868) | Manipulation | A language model adapts a policy’s training program, and a gate keeps a candidate only if it matches or beats its parent. |
| [Failure-driven data flywheel](https://arxiv.org/abs/2611.34698) | Driving | Failure maps guide data generation in reconstructed real scenes for post-training driving VLAs. |
| [RoboCoEvo](https://arxiv.org/abs/2611.19081) | Manipulation | Agent-written recovery programs generate corrective experience for a VLA, whose new failures redirect the programs. |
| [Embodied-Harness](https://arxiv.org/abs/2611.27689) | Manipulation | An actor and a reflector revise only the harness from execution evidence. |
| [Skeptic](https://arxiv.org/abs/2611.33560) | Manipulation | Grounded event logs guide failure diagnosis, and a skill enters the library only after independent reproduction. |
| [Sequential recovery updates](https://arxiv.org/abs/2611.02555) | Manipulation | Each update adds a recovery skill only if all previously successful trajectories still replay exactly. |
| [ReWeave](https://arxiv.org/abs/2611.31053) | Manipulation | A harness is optimized together with a physical task topology grown from interaction. |
| [VISTA](https://arxiv.org/abs/2610.35051) | Manipulation | A meta-agent runs probing rollouts before it edits an embodied harness. |
| [RESET](https://arxiv.org/abs/2611.31894) | Manipulation | One real demonstration yields a verified simulation world in which a coding agent improves skills. |
| [EvoTER](https://arxiv.org/abs/2611.27797) | Manipulation | An embodied agent evolves through tool-use experience and reflection across episodes. |
| [Agent on Guard](https://arxiv.org/abs/2611.30101) | Manipulation | A programming agent’s intervention timing, recovery skills and hand-back conditions for a frozen policy are revised over time. |
| [NavRSI](https://arxiv.org/abs/2611.27499) | Navigation | A designer agent with privileged diagnostics revises a navigation harness. |
| [ELEVATE](https://arxiv.org/abs/2610.38388) | Mobile manipulation | A coding agent writes rewards and curricula to train new quadruped controllers when a physical capability is missing. |
| [Exoskeleton assistance RSI](https://arxiv.org/abs/2611.01581) | Wearable robotics | An agent rewrites exoskeleton assistance code from user feedback and muscle activity. |
| [Compounding Physical RSI](https://arxiv.org/abs/2611.06654) | Manipulation | A failure is localized to a task stage, repaired with offline reinforcement learning and promoted after full-suite evaluation. |
| [Weight-space programming](https://arxiv.org/abs/2611.31715) | Manipulation | An LLM agent edits a tiny fraction of a VLA’s action-expert weights to repair recurring stuck states. |
| [Closed-form instruction distillation](https://arxiv.org/abs/2611.11894) | Manipulation | The layer-wise effect of a clarified instruction is written into a VLA’s weights in closed form. |
| [RoboBuilder](https://arxiv.org/abs/2611.23855) | Manipulation | Coding agents co-design robots and learn the simulator from measurements and videos of real runs. |

## Benchmarks and evaluations

Table 4 lists 34 benchmarks and evaluation protocols in three groups: eight general-purpose closed-loop benchmarks, 18 targeted and diagnostic evaluations, and eight humanoid whole-body loco-manipulation benchmarks. Settings and focus refer to the specific protocol discussed in the survey; a benchmark can support additional uses.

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

### More evaluations discussed in the text

These evaluations appear in the manuscript text but not in Table 4. Domain abbreviations follow the tables above.

| Evaluation | Domain & task | Focus |
|---|---|---|
| [Mind2Act World](https://arxiv.org/abs/2611.26444) | Manip. · bimanual tasks | Separate mind, act and mind-to-act views with failure attribution |
| [HospitalBench](https://arxiv.org/abs/2611.19274) | Manip. · hospital chores | Where causal task chains break and how agents respond |
| [RoboPRO](https://arxiv.org/abs/2611.26971) | Manip. · bimanual tasks | Perturbations and obstacles across 80 tasks |
| [LIBERO-MOR](https://arxiv.org/abs/2611.28867) | Manip. · robustness | Paired clean and perturbed versions under 22 perturbation types |
| [DTU-Bench](https://arxiv.org/abs/2611.34538) | Manip. · runtime task change | Adapting when the target changes during execution |
| [Mirror test](https://arxiv.org/abs/2611.33010) | Manip. · visual robustness | Mirrored tabletops on RoboDojo |
| [RoboARC](https://arxiv.org/abs/2611.33390) | Manip. · spatial constraints | Physical puzzles with privileged and real-sensor regimes |
| [Embodied First Exam](https://arxiv.org/abs/2611.12177) | Manip. · agent control | Coding agents controlling robots on 456 core tasks |
| [ROAM-Bench](https://arxiv.org/abs/2611.33143) | Manip. · Nav. · active spatial evidence | Evidence gathering checked against simulator state |
| [LEAF](https://arxiv.org/abs/2611.36670) | Manip. · learning from failure | Clean success, in-attempt repair and cross-attempt recovery |
| [RoboARCade](https://arxiv.org/abs/2611.08209) | Manip. · agent-as-policy | Long-horizon control and false success claims |
| [CRONOS](https://arxiv.org/abs/2611.05080) | Manip. · non-episodic RL | Reinforcement learning without resets |
| [ContinualDrive](https://arxiv.org/abs/2611.32529) | AD · continual planner updates | Release verdicts anchored to the deployed checkpoint |
| [Geographic overlap in NAVSIM](https://arxiv.org/abs/2611.28177) | AD · evaluation splits | Geographically disjoint test splits |
| [Road understanding in driving VLAs](https://arxiv.org/abs/2611.33878) | AD · road knowledge | Seen versus unseen roads and map compliance |
| [GWMDriveVLA](https://arxiv.org/abs/2611.40897) | AD · driving VLAs | Ten VLA families under image degradation |
| [DriveOddsBench](https://arxiv.org/abs/2611.29275) | AD · world-model calibration | Whether world-model futures match real-world odds |
| [Plan response of driving world models](https://arxiv.org/abs/2611.15260) | AD · world models | Scene response to unexecuted plans |
| [VGGT-VLA-World](https://arxiv.org/abs/2610.11161v2) (VGGTWorld-VLA) | AD · world models | NAVSIM interventions test whether future 3D scene forecasts respond to supplied ego actions |
| [CriticalScenes](https://arxiv.org/abs/2611.33255) | AD · scenario generation | Photorealistic critical interactions for closed-loop adaptation |
| [RoboColosseum](https://arxiv.org/abs/2611.02497) | Manip. · in-the-wild hardware | Pairwise comparisons from 124 sites |
| [ScaleEvals](https://arxiv.org/abs/2611.28411) | Manip. · hardware evaluation | Reset-free autonomous play scored by a VLM |
| [Stochastic challenges](https://arxiv.org/abs/2611.12804) | Manip. · hardware evaluation | Sampled tasks in reproducible real scenes |
| [Genie Sim Benchmark](https://arxiv.org/abs/2611.15020) | Manip. · real-to-sim fidelity | Paired real and simulated tasks |
| [ManiLadder](https://arxiv.org/abs/2611.16374) | Manip. · difficulty levels | Calibrated difficulty checked on hardware |
| [RoboColiseum](https://arxiv.org/abs/2611.27042) | Manip. · simulation platform | Budget-aware scoring of progress, resource use and completion |
| [RoboDyna](https://arxiv.org/abs/2611.26969) | Manip. · dynamic scenes | Synchronous and asynchronous protocols |
| [SWEEP-Bench](https://arxiv.org/abs/2611.30637) | Manip. · conveyor speeds | Whether policies act on the speed they see |
| [RoboClock](https://arxiv.org/abs/2611.32233) | Manip. · time-aware tasks | Time windows, event responses and throughput |
| [RoboLiveMem](https://arxiv.org/abs/2611.30047) | Manip. · memory under time pressure | Memory when the world does not wait |
| [Answering Without Arriving](https://arxiv.org/abs/2611.01958) | Nav. · embodied QA audit | Answers without reaching the target |
| [SayDo](https://arxiv.org/abs/2611.30957) | Manip. · safety | The same hazards from chat to closed-loop control |
| [ArmedAgent](https://arxiv.org/abs/2611.11438) | Manip. · safety of coding agents | Robustness, misuse and indirect injection |
| [RoboDx](https://arxiv.org/abs/2611.23816) | Nav. · software repair and diagnosis | Fault-injected repair with hidden verification |

### Humanoid whole-body loco-manipulation

All of these benchmarks are discussed in §4.1 of the manuscript; the first eight form the humanoid group of Table 4.

| Evaluation | Domain & task | Focus |
|---|---|---|
| [HumanoidBench](https://roboticsproceedings.org/rss20/p061.html) | Humanoid · 15 whole-body manipulation and 12 locomotion tasks | Flat reinforcement learning versus hierarchical policies that call robust low-level skills |
| [HUMANO](https://arxiv.org/abs/2611.41337) | Humanoid · 100 tasks in eight suites on a Unitree G1 | Multi-task competence, a conditional suite and seven controlled shifts (HUMANO-Plus) |
| [SIMPLE](https://arxiv.org/abs/2606.08278) | Humanoid · whole-body loco-manipulation in 50 indoor scenes | Correlation between policy performance in simulation and on hardware |
| [LocoManiLab](https://arxiv.org/abs/2610.30876) | Humanoid · 234 household tasks | Twelve policies under one whole-body controller; two VLAs across five controllers |
| [LocoMan](https://arxiv.org/abs/2612.01678) | Humanoid · 121 tasks in six capability categories | 14,510 teleoperated demonstrations under a unified evaluation protocol |
| [BiGym 2.0](https://arxiv.org/abs/2610.07594) | Humanoid · 20 household tasks | Learned policies and coding agents run through the same frozen whole-body controller |
| [HumanoidArena](https://arxiv.org/abs/2606.17833) | Humanoid · seven leg-critical tasks | Whether a high-level policy transfers across whole-body trackers |
| [HumanoidToolBench](https://arxiv.org/abs/2610.02089) | Humanoid · tool selection, stationary use and mobile use | Whether choosing a suitable tool leads to task completion |
| [FetchMan-Bench](https://arxiv.org/abs/2608.17027) | Humanoid · walk to an object and pick it up | Grasping from a standoff scored separately from the full loco-manipulation task |
| [HumanoidMimicGen benchmark](https://arxiv.org/abs/2605.27724) | Humanoid · nine tasks | Success that depends on base placement and whole-body coordination |
| [SkillBench](https://arxiv.org/abs/2506.09366) | Humanoid · eight tasks on three embodiments | Task accuracy together with motion feasibility |
| [LeVERB-Bench](https://arxiv.org/abs/2506.13751) | Humanoid · over 150 vision-language tasks | A 10 Hz vision-language model sends latent verbs to a 50 Hz whole-body controller |
| [Humanoid Everyday](https://arxiv.org/abs/2510.08807) | Humanoid · 260 real-robot tasks | 10.3k trajectories and remote evaluation on a physical humanoid |

## Training and evaluation

The survey covers imitation learning, reinforcement learning, on-policy distillation, non-parametric optimization, reward modeling and verification. It also discusses reporting task success alongside latency, model calls and inference cost, and evaluating retained revisions on held-out tasks. Recent works discussed in the training and challenge sections:

- **Data generation and imitation:** [DriveDreamer-RSI](https://arxiv.org/abs/2611.30671) · [Robot-aligned 3D Gaussian splatting](https://arxiv.org/abs/2610.35626) · [Set-valued relabeling](https://arxiv.org/abs/2611.24273) · [Robotic Data Inoculation](https://arxiv.org/abs/2610.39054) · [GUILD](https://arxiv.org/abs/2611.05368) · [PAD](https://arxiv.org/abs/2611.25604)
- **Reinforcement learning and human intervention:** [PHIL](https://arxiv.org/abs/2611.05667) · [Generalist robot policy RL](https://arxiv.org/abs/2611.06905) · [ExRL](https://arxiv.org/abs/2611.13482) · [Reasoning models trained in simulation](https://arxiv.org/abs/2611.18562) · [CoRAct](https://arxiv.org/abs/2610.39543) · [PrimeSim](https://arxiv.org/abs/2611.04870)
- **Distillation:** [DelayOPSD](https://arxiv.org/abs/2611.30534) · [Hindsight self-distillation](https://arxiv.org/abs/2611.25777) · [Embodied-Corrector](https://arxiv.org/abs/2611.15651) · [Robo-MOPD](https://arxiv.org/abs/2611.30997) · [Pisco Sour](https://arxiv.org/abs/2611.37909) · [DiffMPC students with DAgger](https://arxiv.org/abs/2611.25197) · [World-model-guided navigation distillation](https://arxiv.org/abs/2611.07730)
- **Non-parametric optimization:** [X-Harness study](https://arxiv.org/abs/2611.34778) · [F³](https://arxiv.org/abs/2611.24708) · [A Matrix with Steps](https://arxiv.org/abs/2611.20230) · [CRAFT robot-agent harness](https://arxiv.org/abs/2611.19952) · [EmbodiExp](https://arxiv.org/abs/2610.39180) · [World In-Context Learning](https://arxiv.org/abs/2611.12885)
- **Reward modeling and verification:** [PROVE](https://arxiv.org/abs/2611.33733) · [Robotic reward models review](https://arxiv.org/abs/2611.20741) · [AgentRoboCritic](https://arxiv.org/abs/2611.26613) · [Rollout then Recycle](https://arxiv.org/abs/2611.03168) · [Progress through errors and recovery](https://arxiv.org/abs/2610.39125) · [Auditing imagined rewards](https://arxiv.org/abs/2611.04873) · [WAM-Sim0.1](https://arxiv.org/abs/2611.07939)
- **Evaluation protocols:** [Success rates are not model properties](https://arxiv.org/abs/2611.38676) · [Validation loss and real-robot success](https://arxiv.org/abs/2611.00283) · [Reset dependence](https://arxiv.org/abs/2611.29518) · [Camera equalisation of illuminance](https://arxiv.org/abs/2611.13810) · [RACE](https://arxiv.org/abs/2611.05838)
- **Grounding reasoning in action:** [Auriga](https://arxiv.org/abs/2611.01112) · [Synonym robustness of a VLA](https://arxiv.org/abs/2611.24076) · [Quantize by Doing](https://arxiv.org/abs/2610.38661) · [CPNav](https://arxiv.org/abs/2611.10366) · [Neural Fidelity Calibration](https://arxiv.org/abs/2611.28260)
- **Scheduling and latency:** [Serving agentic robot fleets](https://arxiv.org/abs/2611.01404) · [Scaling VLA serving](https://arxiv.org/abs/2611.14969) · [When Delay Meets Drift](https://arxiv.org/abs/2611.02101) · [VLALagBench](https://arxiv.org/abs/2611.03103) · [SAGE-Drive](https://arxiv.org/abs/2611.29947) · [Cognitive-Horizon Action Chunking](https://arxiv.org/abs/2611.25587) · [FastRoverVLA](https://arxiv.org/abs/2611.26242) · [Sample-and-verify driving plans](https://arxiv.org/abs/2611.33621) · [Full-ledger audit of adaptive reasoning (digital)](https://arxiv.org/abs/2611.22778)
- **Verification and diagnosis:** [Streaming failure forecasting](https://arxiv.org/abs/2611.11688) · [EgoOddball](https://arxiv.org/abs/2611.38981) · [Best-of-N reward hacking](https://arxiv.org/abs/2611.33398) · [Detecting is not choosing](https://arxiv.org/abs/2611.29553) · [Goodhart in the Planner](https://arxiv.org/abs/2611.09670) · [Grasp-feasibility audit](https://arxiv.org/abs/2611.09130) · [RAVEL](https://arxiv.org/abs/2611.01139) · [Seeing Is Not Steering](https://arxiv.org/abs/2611.27638) · [Action-conditioned VLM monitoring](https://arxiv.org/abs/2611.07540) · [Simulator contact artifacts](https://arxiv.org/abs/2610.41857) · [Grounded robot self-improvement](https://arxiv.org/abs/2611.39595) · [Resolution Hypothesis (digital)](https://arxiv.org/abs/2611.23068)
- **Safety and human oversight:** [PhysVLMM](https://arxiv.org/abs/2610.40539) · [CATWAY](https://arxiv.org/abs/2611.31694) · [WAtcher](https://arxiv.org/abs/2611.34124) · [EVOLVE guardrail tools](https://arxiv.org/abs/2611.02516) · [Recoverability policy editing](https://arxiv.org/abs/2611.34403) · [AlpaSafe](https://arxiv.org/abs/2611.28509)

The [full paper index](PAPERS.md) adds 254 further in-scope works from the authors’ paper-tracking pool.

## Contributing

Suggestions and corrections are welcome. Please include the original paper or project link and indicate the relevant domain, system design or benchmark protocol. Review entries against primary sources before adding claims.

## Citation

See the [citation on the project page](https://curryqka.github.io/Awesome-Agentic-Physical-AI/#citation) or select **Cite this repository** on GitHub for the [preferred citation](CITATION.cff).
