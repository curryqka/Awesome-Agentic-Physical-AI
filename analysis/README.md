# Deployment evidence in Agentic4PAI

[System data](../data/systems.csv) · [Row annotations](../data/evidence_annotations.csv) · [Benchmark data](../data/benchmarks.csv) · [Results](../results/statistics.json) · [Vector figure](../results/evidence.pdf)

Among 45 agentic systems, 22 of 31 in manipulation and navigation and one of 14 in driving report a physical trial. The 55 systems and 34 benchmark protocols come from Tables 3 and 4 of the [December 9 preprint](https://zenodo.org/records/25022311). The V2 analysis keeps that sample fixed.

![Hardware testing, numerical resource reporting and their overlap in the selected systems](../results/evidence.png)

## Reproduce the analysis

Run these commands at the repository root with Python 3.9 or newer. The counts and tests use only the standard library.

~~~sh
python3 analysis/test_evidence.py
python3 analysis/evidence.py --output /tmp/agentic4pai-check
diff results/statistics.json /tmp/agentic4pai-check/statistics.json
~~~

To regenerate the PDF and PNG as well, install Matplotlib in your Python environment. We used version 3.9.4.

~~~sh
python3 -m pip install matplotlib==3.9.4
python3 analysis/evidence.py --plot
~~~

## What each row measures

- **Systems.** Each system appears once. Those retaining revisions across episodes are grouped as self-evolving. The remaining entries follow the deployed within-episode design. The 45 agentic systems exclude ten pre-agentic baselines. System names join the two CSV files. Source links and citation keys identify each row.
- **Hardware.** Real and S+R count as physical trials, including deployments without a reported hardware success rate. Sim-OL indicates open-loop scoring, Sim-CL closed-loop simulation. A row listing both is eligible for the closed-loop sensitivity check. Robotics groups 35 manipulation systems and one navigation system. The driving sample has 19 entries. Percentages use systems as the denominator, irrespective of trial counts.
- **Resources.** We coded the Key Result column in Table 3 for numerical measures of rate, time, calls, tokens, compute and money. A theoretical frequency or an estimated compute saving qualifies. An imposed delay, reuse interval or data collection budget alone does not. A value of "none" concerns the selected result only. "Both" means the same system has hardware trials and a quantitative resource measure. These can come from separate runs. The analysis never pools the magnitudes of unlike measures.
- **Improver.** A matched test compares the revised improvement procedure with a fixed procedure given the same starting acting system and matched interaction and compute budgets. Each of the 19 eligible rows has a short description of the contrast or outcome its selected result actually reports. The other 36 rows use "na". Full papers may contain other experiments.
- **Benchmarks.** Each protocol in Table 4 counts once. S+R denotes hardware coverage. Continual or Revision marks an explicit cross-episode protocol. The scope is the named configuration. In this sample, 12 include physical tests and four evaluate continual learning or retained revisions. Their intersection is empty.

## Sensitivity checks

The gap in percentage points equals 100 times the difference between the robotics and driving hardware fractions. Each exclusion starts independently with all 45 agentic entries.

| Sample | Robotics | Driving | Gap (pp) |
|---|---:|---:|---:|
| All systems | 27/36 | 1/19 | 69.7 |
| Agentic only | 22/31 | 1/14 | 63.8 |
| Exclude open-loop-only entries | 22/31 | 1/12 | 62.6 |
| Exclude programmatic agents | 16/24 | 1/13 | 59.0 |
| Exclude dual systems | 17/23 | 0/8 | 73.9 |
| Exclude unified models | 21/30 | 1/11 | 60.9 |
| Exclude self-evolving agents | 12/16 | 1/10 | 65.0 |

The selection covers the five paradigms in robotics and driving. These counts describe that selection. They do not estimate field-wide deployment rates, relative task performance or the safety of deployed systems. The four exclusions measure sensitivity to the mix of paradigms. They provide no statistical confidence interval.
