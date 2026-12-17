"""Reproduce the descriptive counts in Sections 3.6, 3.7 and 4.5."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "Pre-agentic baselines": "Pre-agentic",
    "Programmatic and tool-using agents": "Programmatic",
    "Fast-slow dual-system architectures": "Dual-system",
    "Unified fast-slow models": "Unified",
    "Self-evolving agents": "Self-evolving",
}
EVALS = {"Real", "S+R", "Sim-CL", "Sim-OL", "Sim-OL · Sim-CL", "Sim-CL · Sim-OL"}
RESOURCES = {"rate", "time", "calls", "tokens", "compute", "money", "none"}


def read(name, index):
    with (ROOT / "data" / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or len({r[index] for r in rows}) != len(rows) or any(
            None in r or None in r.values() or not r[index] for r in rows):
        raise ValueError(f"Missing or duplicate entries in {name}")
    return {r[index]: r for r in rows}


def load():
    systems = read("systems", "system")
    labels = read("evidence_annotations", "system")
    benchmarks = read("benchmarks", "benchmark")
    if systems.keys() != labels.keys():
        raise ValueError("Unmatched annotations")
    rows = []
    for name, s in systems.items():
        a = labels[name]
        group = GROUPS[s["paradigm"]]
        eligible = group == "Self-evolving"
        if (s["evaluation"] not in EVALS or a["resource"] not in RESOURCES or
                s["domain"] not in {"Autonomous driving", "Robot manipulation", "Mobile navigation"} or
                not a["key_result"] or bool(a["reported_comparison"]) != eligible or
                a["matched_improver"] not in ({"yes", "no"} if eligible else {"na"})):
            raise ValueError(f"Check codes for {name}")
        rows.append(dict(group=group, driving=s["domain"] == "Autonomous driving",
                         hardware=s["evaluation"] in {"Real", "S+R"},
                         open_only=s["evaluation"] == "Sim-OL",
                         **s, **{k: v for k, v in a.items() if k != "system"}))
    for b in benchmarks.values():
        if (b["setting"] not in {"Sim-OL", "Sim-CL", "Offline replay", "S+R"} or
                b["protocol"] not in {"Continual", "Revision", "none"}):
            raise ValueError(f"Check codes for {b['benchmark']}")
    return rows, list(benchmarks.values())


def coverage(rows):
    return dict(n=len(rows), hardware=sum(r["hardware"] for r in rows),
                resource=sum(r["resource"] != "none" for r in rows),
                both=sum(r["hardware"] and r["resource"] != "none" for r in rows))


def split(rows):
    robotics, driving = [coverage([r for r in rows if r["driving"] == d]) for d in (False, True)]
    gap = 100 * (robotics["hardware"] / robotics["n"] - driving["hardware"] / driving["n"])
    return dict(robotics=robotics, driving=driving, gap_pp=round(gap, 2))


def analyze(rows, benchmarks):
    agentic = [r for r in rows if r["group"] != "Pre-agentic"]
    groups = {g: [r for r in rows if r["group"] == g] for g in GROUPS.values()}
    variants = {"All systems": rows, "Agentic only": agentic,
                "Agentic, excluding open-loop-only systems": [r for r in agentic if not r["open_only"]]}
    for g in list(groups)[1:]:
        variants["Agentic minus " + g] = [r for r in agentic if r["group"] != g]
    h = [b for b in benchmarks if b["setting"] == "S+R"]
    e = [b for b in benchmarks if b["protocol"] != "none"]
    return dict(
        all_systems=coverage(rows), agentic=coverage(agentic),
        paradigms={g: {**coverage(v), **split(v)} for g, v in groups.items()},
        sensitivity={label: split(v) for label, v in variants.items()},
        resource_types=dict(sorted(Counter(r["resource"] for r in rows).items())),
        matched_improver=dict(sorted(Counter(r["matched_improver"] for r in rows).items())),
        benchmarks=dict(n=len(benchmarks), groups=dict(sorted(Counter(b["group"] for b in benchmarks).items())),
                        hardware=len(h), continual_or_revision=len(e),
                        protocols={b["benchmark"]: b["protocol"] for b in e},
                        both=sum(b["setting"] == "S+R" for b in e)))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, default=ROOT / "results")
    p.add_argument("--plot", action="store_true", help="Also generate the vector PDF and PNG with Matplotlib")
    args = p.parse_args()
    report = analyze(*load())
    args.output.mkdir(parents=True, exist_ok=True)
    path = args.output / "statistics.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(path)
    if args.plot:
        from plot import draw
        draw(report, args.output)


if __name__ == "__main__":
    main()
