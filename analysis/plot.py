"""Draw the paper figure directly from the values computed by evidence.py."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import to_rgb


def draw(report, out):
    ink, muted, grid = "#152d43", "#465b6d", "#d9e3eb"
    blue, orange, purple = "#006994", "#ac4619", "#613c91"
    plt.rcParams.update({"pdf.fonttype": 42, "font.family": "DejaVu Sans", "font.size": 7.6})
    fig = plt.figure(figsize=(7.4, 2.32), facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 740), ylim=(0, 232))
    ax.set_axis_off()

    def txt(x, y, s, color=ink, size=7.6, weight="normal", ha="left"):
        ax.text(x, y, s, color=color, fontsize=size, weight=weight, ha=ha, va="center")

    def line(x0, x1, y, color=grid, lw=.6):
        ax.plot([x0, x1], [y, y], color=color, lw=lw, zorder=0)

    txt(2, 218, "A   Hardware trials by domain", size=9.2, weight="bold")
    txt(385, 218, "B   Evidence by paradigm", size=9.2, weight="bold")
    ax.plot([370, 370], [4, 227], color=grid, lw=.85)
    for x, marker, label, color in [(9, "o", "Robotics", blue), (110, "s", "Driving", orange)]:
        ax.plot(x, 194, marker=marker, ms=4.5, color=color)
        txt(x+10, 194, label, color, weight="bold")
    txt(350, 194, "Gap (pp)", muted, ha="right")
    left, span = 143, 143
    ys = [168, 145, 122, 89, 66, 43, 20]
    for t in [0, 50, 100]:
        x = left + span*t/100
        ax.plot([x, x], [12, 179], color=grid, lw=.5, zorder=0)
        txt(x, 4.8, f"{t}%", muted, 6.7, ha="center")
    line(2, 353, 181)
    line(2, 353, 106)
    labels = ["All systems", "Agentic only", "  Excl. open-loop only",
              "  Excl. programmatic", "  Excl. dual-system", "  Excl. unified", "  Excl. self-evolving"]
    for i, (lab, case, y) in enumerate(zip(labels, report["sensitivity"].values(), ys)):
        txt(2, y, lab, weight="bold" if i == 1 else "normal")
        points = []
        for domain, color, marker, dx, ha in (("driving", orange, "s", 7, "left"),
                                             ("robotics", blue, "o", -7, "right")):
            d = case[domain]
            x = left + span*d["hardware"]/d["n"]
            points.append(x)
            ax.plot(x, y, marker=marker, ms=4.6, color=color)
            txt(x+dx, y+1, f'{d["hardware"]}/{d["n"]}', color, 7.1, "bold", ha)
        txt(344, y, f'{case["gap_pp"]:.1f}', ink, 7.7, "bold" if i == 1 else "normal", "right")

    centers = [533, 618, 700]
    colors = [blue, "#246c61", purple]
    for x, name, c in zip(centers, ["Hardware", "Resource", "Both"], colors):
        txt(x, 194, name, c, 7.6, "bold", "center")
    line(385, 738, 181)
    line(385, 738, 106)
    values = [("All systems", report["all_systems"]), ("Agentic only", report["agentic"]),
              *report["paradigms"].items()]
    for i, ((label, counts), y) in enumerate(zip(values, ys)):
        txt(385, y, label, weight="bold" if i == 1 else "normal")
        for x, k, color in zip(centers, ["hardware", "resource", "both"], colors):
            n, hits = counts["n"], counts[k]
            fill = [1-(1-u)*(.04+.48*hits/n) for u in to_rgb(color)]
            ax.add_patch(Rectangle((x-37, y-9.8), 74, 19.6, fc=fill, ec="none"))
            txt(x, y, f"{hits}/{n}", ink, 7.7, "bold" if i == 1 else "normal", "center")
    fig.savefig(out / "evidence.pdf", metadata={"CreationDate": None, "Creator": "Agentic4PAI"})
    fig.savefig(out / "evidence.png", dpi=240)
    plt.close(fig)
