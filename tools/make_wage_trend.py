#!/usr/bin/env python3
"""Draw Chapter 2's Figure 2.9 (the wage trend line) from Table 2.8's data.

Usage: python3 tools/make_wage_trend.py chapter2-job-analysis-and-personnel-products/img/Original/wage-trend-line.png
Then convert it with tools/optimize_images.py ("wage-trend-line.png=wage-trend-line").

The best-fit line runs through the tester, artist and game designer only; the coder is the
job the chapter flags as paid above what its points predict.
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY, TEAL, AMBER, INK, MUTED, GRID = "#1E3A6E", "#0F9488", "#B45309", "#1F2937", "#6B7280", "#E5E7EB"
JOBS = {"Tester": (225, 20), "Coder": (400, 52), "Artist": (430, 32), "Game designer": (505, 38)}
BAND = 4  # dollars either side of the line

fit = [JOBS[j] for j in ("Tester", "Artist", "Game designer")]
slope, icpt = np.polyfit([p for p, _ in fit], [w for _, w in fit], 1)
xs = np.array([200, 550])
ys = slope * xs + icpt

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15})
fig, ax = plt.subplots(figsize=(15.36, 10.24), dpi=100)
fig.subplots_adjust(left=0.09, right=0.97, top=0.95, bottom=0.11)

ax.fill_between(xs, ys - BAND, ys + BAND, color=TEAL, alpha=0.13, linewidth=0, zorder=1)
ax.plot(xs, ys, color=TEAL, linewidth=3, zorder=2)
ax.set_xlim(200, 550)
ax.set_ylim(15, 60)
fig.canvas.draw()
p0, p1 = ax.transData.transform([(200, ys[0]), (550, ys[1])])
angle = np.degrees(np.arctan2(p1[1] - p0[1], p1[0] - p0[0]))   # slope of the line on screen
ax.text(540, slope * 540 + icpt - BAND - 0.8, "Acceptable range", color=TEAL, fontsize=16,
        fontweight="bold", ha="right", va="top", rotation=angle, rotation_mode="anchor")
ax.text(300, slope * 300 + icpt + 0.8, "Wage trend line", color=TEAL, fontsize=15, ha="left", va="bottom",
        rotation=angle, rotation_mode="anchor")

for job, (pts, wage) in JOBS.items():
    color = AMBER if job == "Coder" else NAVY
    ax.scatter(pts, wage, s=260, color=color, edgecolor="white", linewidth=2.5, zorder=4)
    dx, dy, ha, va = {"Tester": (4, -16, "left", "top"), "Game designer": (-4, 16, "right", "bottom")}.get(
        job, (14, 0, "left", "center"))
    ax.annotate(f"{job}\n{pts} pts, ${wage:.0f}/hr", (pts, wage), xytext=(dx, dy), textcoords="offset points",
                ha=ha, va=va, fontsize=15, color=INK, zorder=5)

ax.annotate("Above the line: paid more\nthan its points predict", xy=(400, 52), xytext=(250, 54),
            ha="left", va="center", fontsize=17, fontweight="bold", color=AMBER,
            arrowprops=dict(arrowstyle="-|>", color=AMBER, linewidth=2, shrinkA=4, shrinkB=14))

ax.set_xlabel("Job valuation points", fontsize=17, color=INK, labelpad=10)
ax.set_ylabel("Hourly pay ($)", fontsize=17, color=INK, labelpad=10)
ax.tick_params(colors=MUTED, labelsize=14, length=0)
ax.grid(color=GRID, linewidth=1)
ax.set_axisbelow(True)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for side in ("left", "bottom"):
    ax.spines[side].set_color("#9CA3AF")

fig.savefig(sys.argv[1], facecolor="white")
print(f"line: pay = {slope:.4f} x points + {icpt:.2f}; at 400 points: ${slope*400+icpt:.2f}")
