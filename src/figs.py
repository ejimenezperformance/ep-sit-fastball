"""README figures: swing timing by pitch group (EP colors, same style as the other EP repos).
Run from results/ (reads results.json and hitter_seasons.csv)."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

NAVY, GOLD, GRAY, OFF, INK, LIGHT = "#0B1B33", "#B8862A", "#8A8F98", "#F5F3EC", "#1E2530", "#C9CED8"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def style(ax):
    ax.set_facecolor(OFF)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(INK)
    ax.tick_params(colors=INK, length=0)
    ax.set_axisbelow(True)


R = json.load(open("results.json"))
h = R["H1"]["2026"]

# Figure 1: how swings are timed, by pitch group
fig, ax = plt.subplots(figsize=(10.5, 5.6), dpi=170)
fig.patch.set_facecolor(OFF)
style(ax)
cats = ["Early", "On time", "Late"]
keys = ["early", "on_time", "late"]
fb = [h["fb"][k] * 100 for k in keys]
nf = [h["nf"][k] * 100 for k in keys]
x = np.arange(3)
w = 0.36
b1 = ax.bar(x - w / 2, fb, w, color=NAVY, label="Fastballs")
b2 = ax.bar(x + w / 2, nf, w, color=GOLD, label="Breaking balls + offspeed")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1.2, f"{b.get_height():.0f}%",
                ha="center", fontsize=10, fontweight="bold", color=INK)
ax.set_xticks(x)
ax.set_xticklabels(cats, fontsize=11, color=INK)
ax.set_ylabel("Share of swings (median hitter, %)", color=INK)
ax.set_ylim(0, 85)
ax.spines["left"].set_visible(False)
ax.grid(axis="y", color=LIGHT, lw=0.6)
ax.legend(loc="upper right", frameon=False, fontsize=9.5)
ax.set_title("Rarely early on a fastball (3%), early on 42% of swings vs breaking balls and offspeed",
             loc="left", fontsize=10.5, color=INK)
fig.suptitle("Hitters time the fastball and adjust to everything else",
             x=0.01, ha="left", fontsize=13, fontweight="bold", color=NAVY)
fig.text(0.01, 0.015, "Baseball Savant swing timing (bat tracking), 2026 regular season, 325 hitters; "
         "medians across hitters.  ·  Emerson Performance", fontsize=8, color=INK)
fig.tight_layout(rect=(0, 0.035, 1, 0.94))
fig.savefig("fig1_league.png", facecolor=OFF)
plt.close(fig)

# Figure 2: the trade-off, one dot per hitter
d = pd.read_csv("hitter_seasons.csv")
s = d[d.season == 2026].copy()
s["lf"] = s.late_percent_fb * 100
s["en"] = s.early_percent_nf * 100
fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=170)
fig.patch.set_facecolor(OFF)
style(ax)
ax.scatter(s.lf, s.en, s=22, color=GRAY, alpha=0.7, edgecolors="none")
ax.axvline(s.lf.median(), color=GRAY, lw=1, ls="--")
ax.axhline(s.en.median(), color=GRAY, lw=1, ls="--")
lab = {"Arraez, Luis": (-5.6, -0.4), "Ramírez, José": (1.0, -1.6), "Soto, Juan": (1.0, 1.0),
       "Frelick, Sal": (-1.5, -3.2), "Simpson, Chandler": (0.8, 1.2), "Lewis, Royce": (0.8, 1.0),
       "Bichette, Bo": (-5.5, 1.8), "Goodman, Hunter": (-7.5, 1.5)}
for n, (dx, dy) in lab.items():
    r = s[s.name == n].iloc[0]
    ax.scatter(r.lf, r.en, s=55, color=NAVY, zorder=3)
    first = n.split(", ")[1] + " " + n.split(", ")[0]
    ax.annotate(first, (r.lf, r.en), (r.lf + dx, r.en + dy), fontsize=9, color=INK, fontweight="bold")
ax.set_xlabel("Late vs fastballs (% of swings)", color=INK)
ax.set_ylabel("Early vs breaking balls + offspeed (% of swings)", color=INK)
ax.set_title("Rarely late on the fastball usually means early on the slow pitch (r = −0.27); "
             "adjusting added little beyond xwOBA (0.07 SD)", loc="left", fontsize=10, color=INK)
fig.suptitle("The fastball trade-off: few hitters are on time to both",
             x=0.01, ha="left", fontsize=13, fontweight="bold", color=NAVY)
fig.text(0.01, 0.015, "Baseball Savant swing timing + pitch arsenal stats, 2026; each dot is a hitter; "
         "dashed lines are medians; bottom-left = on time to both.  ·  Emerson Performance",
         fontsize=8, color=INK)
fig.tight_layout(rect=(0, 0.035, 1, 0.94))
fig.savefig("fig2_tradeoff.png", facecolor=OFF)
plt.close(fig)
print("ok")
