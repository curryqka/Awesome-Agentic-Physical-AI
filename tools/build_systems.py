"""Rebuild the static Agentic4PAI comparison and JSON from the English README."""

import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
HOME = "https://curryqka.github.io/Awesome-Agentic-Physical-AI/"
DOI = "10.5281/zenodo.25022311"
STEM = "agentic4pai-systems"
DOMAINS = {"Manip.": "Robot manipulation", "Nav.": "Mobile navigation", "AD": "Autonomous driving"}
HEADER = "| System | Domain & evaluation | S1 / S2 architecture | Trigger / schedule | Update & signal |"


def read_rows():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("\n## Representative systems\n")[1].split("\n## Benchmarks and evaluations\n")[0]
    for group in section.split("\n### ")[1:]:
        name, table, *_ = group.split("\n\n")
        header, _, *rows = table.splitlines()
        if header != HEADER:
            raise ValueError(f"Unexpected comparison header in {name}")
        for row in rows:
            paper, setting, architecture, trigger, update = row.strip("| ").split(" | ")
            match = re.fullmatch(r"\[(.+?)\]\((https://\S+)\)", paper)
            if not match:
                raise ValueError(f"Unrecognized paper link {paper}")
            domain, evaluation = setting.split(" · ", 1)
            yield dict(system=match[1], source=match[2], paradigm=name, domain=DOMAINS[domain],
                       evaluation=evaluation, architecture=architecture, schedule=trigger,
                       update_and_signal=update)


def render_group(name, rows):
    fields = ("domain", "evaluation", "architecture", "schedule", "update_and_signal")
    body = []
    for row in rows:
        link = f'<a href="{escape(row["source"])}">{escape(row["system"])}</a>'
        cells = "".join(f"<td>{escape(row[key])}</td>" for key in fields)
        body.append(f'          <tr><th scope="row">{link}</th>{cells}</tr>')
    return f"""      <tbody>
        <tr class="group"><th colspan="6" scope="rowgroup">{escape(name)} <span>({len(rows)})</span></th></tr>
{chr(10).join(body)}
      </tbody>"""


def main():
    rows = list(read_rows())
    groups = list(dict.fromkeys(r["paradigm"] for r in rows))
    if len(rows) != 55 or len(set(r["system"] for r in rows)) != 55 or len(groups) != 5:
        raise ValueError("Check the Table 3 snapshot, counts and labels before publishing.")
    data = {"project": "Agentic4PAI", "doi": DOI, "table": 3, "url": HOME + STEM + ".html",
            "systems": rows}
    template = Path(__file__).with_name("systems.template.html").read_text(encoding="utf-8")
    tables = "\n".join(render_group(g, [r for r in rows if r["paradigm"] == g]) for g in groups)
    if template.count("<!-- SYSTEMS -->") != 1:
        raise ValueError("Missing or duplicate table placeholder")
    (DOCS / (STEM + ".html")).write_text(template.replace("<!-- SYSTEMS -->", tables), encoding="utf-8")
    (DOCS / (STEM + ".json")).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
