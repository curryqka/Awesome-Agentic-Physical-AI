"""Regression checks for the fixed 55-system and 34-benchmark sample."""
import json
import unittest
from evidence import ROOT, load, analyze


class Snapshot(unittest.TestCase):
    def setUp(self):
        self.rows, self.benchmarks = load()
        self.report = analyze(self.rows, self.benchmarks)

    def test_companion(self):
        systems = json.loads((ROOT / "docs/agentic4pai-systems.json").read_text(encoding="utf-8"))["systems"]
        self.assertEqual([{k: r[k] for k in systems[0]} for r in self.rows], systems)
        self.assertEqual(len({r["cite_key"] for r in self.rows}), 55)

    def test_counts(self):
        self.assertEqual(self.report["all_systems"], dict(n=55, hardware=28, resource=19, both=10))
        self.assertEqual(self.report["agentic"], dict(n=45, hardware=23, resource=15, both=7))
        self.assertEqual(self.report["matched_improver"], {"na": 36, "no": 19})
        self.assertEqual([r["system"] for r in self.rows if r["driving"] and r["hardware"]], ["DriveVLM-Dual"])
        self.assertEqual([g["resource"] for g in self.report["paradigms"].values()], [4, 1, 7, 1, 6])

    def test_sensitivity(self):
        cases = list(self.report["sensitivity"].values())
        self.assertEqual([(x["robotics"]["hardware"], x["robotics"]["n"],
                           x["driving"]["hardware"], x["driving"]["n"]) for x in cases[:3]],
                         [(27, 36, 1, 19), (22, 31, 1, 14), (22, 31, 1, 12)])
        self.assertEqual([x["gap_pp"] for x in cases[3:]], [58.97, 73.91, 60.91, 65.0])

    def test_benchmarks(self):
        b = self.report["benchmarks"]
        self.assertEqual(b["groups"], dict(general=8, targeted=18, humanoid=8))
        self.assertEqual((b["n"], b["hardware"], b["continual_or_revision"], b["both"]), (34, 12, 4, 0))

    def test_saved_results(self):
        self.assertEqual(self.report, json.loads((ROOT / "results/statistics.json").read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
