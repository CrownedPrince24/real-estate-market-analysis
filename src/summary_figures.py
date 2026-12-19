"""
Summary figures for the Real Estate Market Analysis.

The numbers below are copied verbatim from the saved outputs of
notebooks/real_estate_market_analysis.ipynb (cells: sold_by_state,
sold_by_age, all_properties_by_price). They are not recomputed here, so the
figures always match the notebook exactly.

Run:  python src/summary_figures.py   ->  reports/figures/summary.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG = Path(__file__).resolve().parents[1] / "reports" / "figures"
FIG.mkdir(parents=True, exist_ok=True)
NAVY, GOLD, GREY, INK = "#1a3d7c", "#b8862b", "#9aa5b8", "#0b1b33"
plt.rcParams.update({
    "figure.dpi": 140, "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#c9d1de", "axes.labelcolor": INK, "xtick.color": "#46536a",
    "ytick.color": "#46536a", "axes.grid": True, "grid.color": "#e2e7ef", "grid.linewidth": .8,
})

# --- notebook output: sold_by_state (US sales only) ---
states = ["California", "Nevada", "Colorado", "Oregon", "Arizona", "Utah", "Virginia", "Kansas", "Wyoming"]
state_sold = [118, 17, 11, 11, 9, 5, 4, 1, 1]
# --- notebook output: sold_by_age (age at purchase, 10 equal-width bins) ---
ages = ["19–25", "25–31", "31–36", "36–42", "42–48", "48–54", "54–59", "59–65", "65–71", "71–76"]
age_sold = [4, 16, 26, 33, 22, 22, 22, 11, 16, 6]
# --- notebook output: all_properties_by_price (USD, 10 equal-width bins) ---
prices = ["117–160k", "160–202k", "202–244k", "244–286k", "286–328k", "328–370k", "370–412k", "412–454k", "454–496k", "496–538k"]
sold = [2, 28, 68, 34, 24, 12, 13, 4, 7, 3]
not_sold = [1, 4, 20, 13, 7, 6, 8, 3, 4, 6]

fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2), gridspec_kw={"width_ratios": [1, 1.1, 1.25]})

ax = axes[0]
ax.barh(states[::-1], state_sold[::-1], color=[NAVY] * 8 + [GOLD], height=.62)
ax.set_title("US sales by state: California is 67%", loc="left", fontsize=10.5)
ax.set_xlabel("Properties sold"); ax.grid(axis="y", visible=False)

ax = axes[1]
ax.bar(ages, age_sold, color=[GOLD if a == max(age_sold) else NAVY for a in age_sold], width=.65)
ax.set_title("Buyers by age at purchase: peak at 36–42", loc="left", fontsize=10.5)
ax.set_ylabel("Properties sold"); ax.grid(axis="x", visible=False)
ax.tick_params(axis="x", rotation=45, labelsize=8)

ax = axes[2]
ax.bar(prices, sold, color=NAVY, width=.65, label="Sold")
ax.bar(prices, not_sold, bottom=sold, color=GREY, width=.65, label="Not sold")
ax.set_title("Inventory by price: most stock at $202–244k", loc="left", fontsize=10.5)
ax.set_ylabel("Properties"); ax.grid(axis="x", visible=False)
ax.tick_params(axis="x", rotation=45, labelsize=8); ax.legend(frameon=False)

fig.suptitle("Real estate market analysis: 267 properties, 195 sold, 8 countries", x=.01, ha="left",
             fontsize=12, fontweight="bold", color=INK)
fig.tight_layout()
fig.savefig(FIG / "summary.png")
print("saved", FIG / "summary.png")
