"""Recreate the aggregate results figure from the report-derived CSV.

Requires matplotlib; no benchmark files or private experiment data.
Run: python assets/results/plot_results.py
"""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
with (ROOT / "held-out-results.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
by_id = {row["id"]: row for row in rows}
pairs = [("Normal", "N1", "N2"), ("Fail-only", "F1", "F2"),
         ("Cluster", "C1", "C2"), ("Contrastive", "X1", "X2"),
         ("No-rotation\n(ablation)", "NR1", "NR2")]
x = np.array([0., 1., 2., 3., 4.5])
fig, ax = plt.subplots(figsize=(11.4, 6.25), dpi=180)
fig.patch.set_facecolor("#ffffff")
ax.set_facecolor("#ffffff")
colors = ["#2563a6", "#279a85"]
for j, color in enumerate(colors):
    rs = [by_id[p[j+1]] for p in pairs]
    y = np.array([float(r["accuracy_pct_recomputed"]) for r in rs])
    low = np.array([float(r["ci95_low_pct"]) for r in rs])
    high = np.array([float(r["ci95_high_pct"]) for r in rs])
    pos = x + (j-.5)*.34
    ax.bar(pos, y, width=.32, color=color, label=f"Run {j+1}", zorder=3)
    ax.errorbar(pos, y, yerr=[y-low,high-y], fmt="none", color="#344054",
                capsize=3, linewidth=1.1, zorder=4)
    for xx, yy, hh in zip(pos,y,high):
        ax.text(xx, hh+1.1, f"{yy:.1f}%", ha="center", va="bottom",
                fontsize=9, color="#1f2937", fontweight="medium")
ax.axhline(20.2, color="#966317", linestyle="--", lw=1.4, label="Strongest seed (20.2%)", zorder=2)
ax.axhline(10.1, color="#757e8a", linestyle=":", lw=1.6, label="No-skill reference (10.1%)", zorder=2)
ax.axvline(3.72, color="#cbd5e1", lw=1.1, zorder=1)
ax.set_xticks(x, [p[0] for p in pairs], fontsize=11)
ax.set_xlim(-.65, 5.16)
ax.set_ylim(0,60)
ax.set_ylabel("Hard accuracy on 99 held-out tasks (%)", fontsize=11, labelpad=10)
ax.set_yticks(range(0,61,10))
ax.spines[["top","right","left"]].set_visible(False)
ax.spines["bottom"].set_color("#d0d5dd")
ax.grid(axis="y", color="#e6eaf0", linewidth=.8, zorder=0)
ax.tick_params(axis="both", length=0, colors="#344054", pad=7)
ax.legend(loc="upper right", bbox_to_anchor=(1.0,1.02), frameon=False,
          ncol=2, fontsize=9, handlelength=2.1)
fig.text(.082,.951,"Held-out performance by feedback strategy", fontsize=19,
         fontweight="bold", color="#152238")
fig.text(.082,.906,"Two evolution runs per main arm; two additional no-rotation ablations",
         fontsize=11, color="#475467")
fig.text(.082,.065,"Error bars: 95% task-bootstrap intervals, conditional on each observed run. "
         "Reference lines show point estimates.", fontsize=9.5,color="#475467")
fig.text(.082,.033,"Source: FOCUS final report, Table 3. No significant superiority of Cluster over Normal or Fail-only.",
         fontsize=9.5,color="#475467")
fig.subplots_adjust(left=.085, right=.98, top=.825, bottom=.18)
fig.savefig(ROOT / "held-out-accuracy.png", dpi=180, facecolor=fig.get_facecolor())
plt.close(fig)
