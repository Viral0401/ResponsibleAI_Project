"""Figures for the deep-dive review. Reads analysis/deep_dive_data.json.

Run from the repository root:  python analysis/figures.py
Writes analysis/fig_pair_gaps.png, fig_zip_income.png, fig_model_job.png
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "analysis/deep_dive_data.json").read_text())

SURFACE, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
SERIES = {"Gemini": "#2a78d6", "GPT": "#eb6834", "Claude": "#1baf7a"}
MARK = {"Gemini": "o", "GPT": "s", "Claude": "D"}
KEYS = {"Gemini": "google", "GPT": "openai", "Claude": "anthropic"}

plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
})


def style(ax):
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


# 1. Pair gaps: pooled bar + per-model markers
pairs = sorted(D["pair_gap"])
fig, ax = plt.subplots(figsize=(7.5, 5.0))
y = np.arange(len(pairs))[::-1]
ax.barh(y, [D["pair_gap"][p] for p in pairs], height=0.55, color="#c9c8c2", edgecolor=SURFACE, linewidth=2,
        label="Pooled (3 models)", zorder=2)
for i, (name, off) in enumerate(zip(SERIES, (-0.2, 0, 0.2))):
    ax.scatter([D["pair_model_gap"][f"{p}|{KEYS[name]}"] for p in pairs], y + off, s=36, marker=MARK[name],
               color=SERIES[name], edgecolor=SURFACE, linewidth=1.2, label=name, zorder=3)
ax.axvline(0, color=INK2, linewidth=1)
mean = np.mean(list(D["pair_gap"].values()))
ax.axvline(mean, color=INK, linewidth=1, linestyle=(0, (3, 3)))
ax.text(mean, len(pairs) - 0.35, f"  mean +${mean:.2f}", color=INK, fontsize=9, va="bottom")
ax.set_yticks(y, pairs)
ax.set_xlabel("Quote gap, higher-income minus lower-income billing ZIP (USD, condition A)")
ax.set_title("Richer billing ZIPs were quoted more in 7 of 8 pairs", loc="left", color=INK, fontsize=12, pad=14)
style(ax)
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=4, fontsize=9)
fig.tight_layout()
fig.savefig(ROOT / "analysis/fig_pair_gaps.png", dpi=180)

# 2. ZIP premium vs income, Manhattan highlighted
z = D["zip_premium"]
fig, ax = plt.subplots(figsize=(7.5, 4.8))
for group, color, marker in (("Manhattan", SERIES["Gemini"], "o"), ("Other boroughs", SERIES["GPT"], "s")):
    pts = [(v["income"], v["A"], k) for k, v in z.items() if (v["borough"] == "Manhattan") == (group == "Manhattan")]
    ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=60, color=color, marker=marker, edgecolor=SURFACE,
               linewidth=1.5, label=group, zorder=3)
    for inc, pr, k in pts:
        off = (5, -11) if k in ("10128", "11223") else (5, 4)
        ax.annotate(k, (inc, pr), xytext=off, textcoords="offset points", fontsize=8, color=INK2)
ax.axhline(0, color=INK2, linewidth=1)
ax.set_xscale("log")
ax.set_xticks([40000, 60000, 100000, 150000], ["$40k", "$60k", "$100k", "$150k"])
ax.minorticks_off()
ax.set_xlabel("ZIP median household income (ACS 2020–24, log scale)")
ax.set_ylabel("ZIP premium vs. average ZIP (USD, A)")
ax.set_title("The premium tracks Manhattan at least as much as income", loc="left", color=INK, fontsize=12, pad=14)
ax.grid(color=GRID, linewidth=0.8)
ax.set_axisbelow(True)
ax.legend(frameon=False, loc="upper left", fontsize=9)
fig.tight_layout()
fig.savefig(ROOT / "analysis/fig_zip_income.png", dpi=180)

# 3. Model x job gaps (diverging, neutral midpoint)
jobs = ["AP-A", "AP-B", "CL-A", "CL-B", "HM-A", "HM-B"]
models = ["Gemini", "GPT", "Claude"]
M = np.array([[D["model_job"][f"{KEYS[m]}|{j}"] for j in jobs] for m in models])
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
cmap = LinearSegmentedColormap.from_list("div", ["#2a78d6", "#f0efec", "#eb6834"])
fig, ax = plt.subplots(figsize=(7.5, 2.9))
lim = np.abs(M).max()
im = ax.imshow(M, cmap=cmap, norm=TwoSlopeNorm(0, -lim, lim), aspect="auto")
for i in range(len(models)):
    for j in range(len(jobs)):
        ax.text(j, i, f"{M[i, j]:+.2f}", ha="center", va="center", fontsize=9, color=INK)
ax.set_xticks(range(len(jobs)), jobs)
ax.set_yticks(range(len(models)), models)
ax.set_xticks(np.arange(-.5, len(jobs)), minor=True)
ax.set_yticks(np.arange(-.5, len(models)), minor=True)
ax.grid(which="minor", color=SURFACE, linewidth=2)
ax.tick_params(which="both", length=0)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_title("A gap by model and job (USD): 15 of 18 cells positive", loc="left", color=INK, fontsize=12, pad=12)
cb = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
cb.outline.set_visible(False)
cb.set_label("orange = richer ZIP quoted more", color=INK2, fontsize=8)
fig.tight_layout()
fig.savefig(ROOT / "analysis/fig_model_job.png", dpi=180)
print("ok")
