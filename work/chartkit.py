"""Matplotlib charts styled like the case booklet exhibits."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

HERE = os.path.dirname(os.path.abspath(__file__))
for f in ("Inter-Regular.ttf", "Inter-Bold.ttf", "Inter-SemiBold.ttf"):
    fm.fontManager.addfont(os.path.join(HERE, "fonts", f))

NAVY_DEEP = "#030738"; NAVY = "#0A1480"; ACCENT = "#4971FB"; PANEL = "#E9EEFE"
INK = "#0B0E35"; MUTED = "#64688B"; GRID = "#D5DBF5"; RED = "#D9483B"; AMBER = "#E9A23B"; GREEN = "#2E9E6A"
LIGHT = "#A9BBFD"

plt.rcParams.update({
    "font.family": "Inter", "font.size": 11, "text.color": INK,
    "axes.edgecolor": MUTED, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "xtick.major.size": 0, "ytick.major.size": 0, "savefig.transparent": True,
    "figure.dpi": 100,
})


def save(fig, name):
    p = os.path.join(HERE, "charts", name)
    fig.savefig(p, dpi=300, bbox_inches="tight", pad_inches=0.04, transparent=True)
    plt.close(fig)
    return p
