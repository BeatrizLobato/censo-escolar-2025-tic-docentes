import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.patheffects as pe
from matplotlib.gridspec import GridSpec
import numpy as np

# ── COLOR PALETTE ────────────────────────────────────────────
TERRACOTA     = "#C0603A"
TERRACOTA_L   = "#D4845E"
ARDOSIA       = "#4A6FA5"
ARDOSIA_L     = "#7A9EC4"
CREME         = "#FAF3E0"
CREME_D       = "#EDE3CC"
GRAFITE       = "#2D2D2D"
GRAFITE_L     = "#5A5A5A"

REGION_COLORS = {
    "Sul":          ARDOSIA,
    "Nordeste":     TERRACOTA,
    "Centro-Oeste": "#8F3F22",
    "Norte":        ARDOSIA_L,
    "Sudeste":      TERRACOTA_L,
}

# ── DATA ─────────────────────────────────────────────────────
by_state  = pd.read_csv("data_by_state.csv", sep=";")
by_region = pd.read_csv("data_by_region.csv", sep=";")

by_state = by_state.sort_values("PCT_TIC", ascending=True)

NATIONAL_AVG = 0.80

# ── GLOBAL CONFIG ────────────────────────────────────────────
plt.rcParams.update({
    "font.family":      "sans-serif",
    "font.sans-serif":  ["Helvetica Neue", "Arial", "DejaVu Sans"],
    "axes.facecolor":   CREME,
    "figure.facecolor": CREME,
    "text.color":       GRAFITE,
    "axes.edgecolor":   CREME_D,
    "axes.spines.top":  False,
    "axes.spines.right":False,
    "axes.spines.left": False,
    "xtick.color":      GRAFITE_L,
    "ytick.color":      GRAFITE,
    "grid.color":       CREME_D,
    "grid.linewidth":   0.8,
})

def add_brand(fig, y=0.01):
    fig.text(0.98, y, "Analysis by Beatriz Lobato  ·  Censo Escolar 2025 / INEP",
             ha="right", va="bottom", fontsize=7, color=GRAFITE_L, style="italic")

def add_title_block(ax, title, subtitle):
    ax.set_title(subtitle, fontsize=10, color=GRAFITE_L, pad=6, loc="left")
    ax.annotate(title, xy=(0, 1), xycoords="axes fraction",
                xytext=(0, 28), textcoords="offset points",
                fontsize=15, fontweight="bold", color=GRAFITE, ha="left")

# ════════════════════════════════════════════════════════════
# VIZ 1 — HORIZONTAL BAR RANKING BY STATE
# ════════════════════════════════════════════════════════════
fig1, ax1 = plt.subplots(figsize=(10, 11))
fig1.patch.set_facecolor(CREME)
ax1.set_facecolor(CREME)

colors = [REGION_COLORS[r] for r in by_state["REGIAO"]]
bars = ax1.barh(by_state["SG_UF"], by_state["PCT_TIC"],
                color=colors, height=0.65, zorder=3)

# national average line
ax1.axvline(NATIONAL_AVG, color=GRAFITE, linewidth=1.2, linestyle="--", zorder=4, alpha=0.7)
ax1.text(NATIONAL_AVG + 0.04, 0.5, f"National avg\n{NATIONAL_AVG}%",
         fontsize=8, color=GRAFITE, va="bottom", alpha=0.8)

# bar labels
for bar, val in zip(bars, by_state["PCT_TIC"]):
    ax1.text(val + 0.03, bar.get_y() + bar.get_height()/2,
             f"{val:.2f}%", va="center", fontsize=8, color=GRAFITE_L)

ax1.set_xlim(0, 3.2)
ax1.set_xlabel("% of teachers with ICT specialization", fontsize=9, color=GRAFITE_L, labelpad=8)
ax1.grid(axis="x", zorder=0)
ax1.tick_params(axis="y", labelsize=9)
ax1.tick_params(axis="x", labelsize=8)

# region legend
legend_patches = [mpatches.Patch(color=c, label=r) for r, c in REGION_COLORS.items()]
ax1.legend(handles=legend_patches, fontsize=8, frameon=False,
           loc="lower right", title="Region", title_fontsize=8)

add_title_block(ax1,
    "Teacher ICT training by state",
    "% of teachers with specialization in education & technology · Brazil, 2025")
add_brand(fig1)

plt.tight_layout(rect=[0, 0.02, 1, 1])
fig1.savefig("viz1_ranking_states.png", dpi=180, bbox_inches="tight", facecolor=CREME)
plt.close()
print("✓ viz1 saved")

# ════════════════════════════════════════════════════════════
# VIZ 2 — REGIONAL AVERAGES
# ════════════════════════════════════════════════════════════
by_region_sorted = by_region.sort_values("PCT_TIC", ascending=False)

fig2, ax2 = plt.subplots(figsize=(9, 5))
fig2.patch.set_facecolor(CREME)
ax2.set_facecolor(CREME)

colors2 = [REGION_COLORS[r] for r in by_region_sorted["REGIAO"]]
bars2 = ax2.bar(by_region_sorted["REGIAO"], by_region_sorted["PCT_TIC"],
                color=colors2, width=0.55, zorder=3)

ax2.axhline(NATIONAL_AVG, color=GRAFITE, linewidth=1.2, linestyle="--", zorder=4, alpha=0.7)
ax2.text(4.6, NATIONAL_AVG + 0.02, f"Nat. avg {NATIONAL_AVG}%", fontsize=8, color=GRAFITE, alpha=0.8)

for bar, val in zip(bars2, by_region_sorted["PCT_TIC"]):
    ax2.text(bar.get_x() + bar.get_width()/2, val + 0.02,
             f"{val:.2f}%", ha="center", fontsize=10, fontweight="bold", color=GRAFITE)

ax2.set_ylim(0, 1.6)
ax2.set_ylabel("% teachers with ICT specialization", fontsize=9, color=GRAFITE_L)
ax2.grid(axis="y", zorder=0)
ax2.tick_params(axis="x", labelsize=10)
ax2.tick_params(axis="y", labelsize=8)

# Southeast annotation
ax2.annotate("Southeast underperforms:\nlargest network, lowest %",
             xy=(4, by_region_sorted.loc[by_region_sorted.REGIAO=="Sudeste","PCT_TIC"].values[0]),
             xytext=(3.3, 1.3), fontsize=8, color=TERRACOTA,
             arrowprops=dict(arrowstyle="->", color=TERRACOTA, lw=1.2))

add_title_block(ax2,
    "South & Northeast lead; Southeast falls behind",
    "Average % of teachers with ICT specialization by region · Brazil, 2025")
add_brand(fig2)

plt.tight_layout(rect=[0, 0.02, 1, 1])
fig2.savefig("viz2_regions.png", dpi=180, bbox_inches="tight", facecolor=CREME)
plt.close()
print("✓ viz2 saved")

# ════════════════════════════════════════════════════════════
# VIZ 3 — SCATTERPLOT: ICT vs NO SPECIALIZATION
# ════════════════════════════════════════════════════════════
fig3, ax3 = plt.subplots(figsize=(10, 7))
fig3.patch.set_facecolor(CREME)
ax3.set_facecolor(CREME)

for _, row in by_state.iterrows():
    color = REGION_COLORS[row["REGIAO"]]
    ax3.scatter(row["PCT_TIC"], row["PCT_NENHUM"],
                color=color, s=80, zorder=4, alpha=0.9, edgecolors="white", linewidth=0.5)
    ax3.text(row["PCT_TIC"] + 0.04, row["PCT_NENHUM"] + 0.3,
             row["SG_UF"], fontsize=7.5, color=GRAFITE_L, zorder=5)

# quadrant lines
med_tic = by_state["PCT_TIC"].median()
med_nen = by_state["PCT_NENHUM"].median()
ax3.axvline(med_tic, color=CREME_D, linewidth=1, linestyle="--", zorder=2)
ax3.axhline(med_nen, color=CREME_D, linewidth=1, linestyle="--", zorder=2)

# quadrant labels
ax3.text(0.28, 82, "⚠ Double vulnerability\n(low ICT + high no-specialization)",
         fontsize=8, color=TERRACOTA, style="italic", alpha=0.85)
ax3.text(1.8, 22, "✓ Reference states\n(high ICT + low no-specialization)",
         fontsize=8, color=ARDOSIA, style="italic", alpha=0.85)

ax3.set_xlabel("% teachers with ICT specialization", fontsize=9, color=GRAFITE_L, labelpad=8)
ax3.set_ylabel("% teachers with no specialization at all", fontsize=9, color=GRAFITE_L, labelpad=8)
ax3.grid(zorder=0)

legend_patches3 = [mpatches.Patch(color=c, label=r) for r, c in REGION_COLORS.items()]
ax3.legend(handles=legend_patches3, fontsize=8, frameon=False, title="Region", title_fontsize=8)

add_title_block(ax3,
    "Which states are in a critical situation?",
    "ICT specialization vs. total absence of specialization · Brazilian states, 2025")
add_brand(fig3)

plt.tight_layout(rect=[0, 0.02, 1, 1])
fig3.savefig("viz3_scatterplot.png", dpi=180, bbox_inches="tight", facecolor=CREME)
plt.close()
print("✓ viz3 saved")

# ════════════════════════════════════════════════════════════
# VIZ 4 — SUMMARY CARD
# ════════════════════════════════════════════════════════════
fig4, axes = plt.subplots(1, 3, figsize=(12, 5))
fig4.patch.set_facecolor(GRAFITE)

card_data = [
    (f"{NATIONAL_AVG}%",  "of Brazilian teachers\nhave ICT training",              CREME,     TERRACOTA),
    ("SC leads",          "with 2.61% — nearly\n4× the national average",          TERRACOTA, CREME),
    ("TO ranks last",     "with only 0.26%\nof specialized teachers",              ARDOSIA,   CREME),
]

for ax, (num, txt, bg, fg) in zip(axes, card_data):
    ax.set_facecolor(bg)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis("off")
    ax.text(0.5, 0.62, num, ha="center", va="center",
            fontsize=28, fontweight="bold", color=fg, transform=ax.transAxes)
    ax.text(0.5, 0.30, txt, ha="center", va="center",
            fontsize=11, color=fg, transform=ax.transAxes,
            alpha=0.85, linespacing=1.6)

fig4.text(0.5, 0.96, "Teacher ICT Training in Brazil · Censo Escolar 2025",
          ha="center", fontsize=13, fontweight="bold", color=CREME)
add_brand(fig4, y=0.01)

plt.tight_layout(rect=[0, 0.04, 1, 0.93])
fig4.savefig("viz4_summary_card.png", dpi=180, bbox_inches="tight", facecolor=GRAFITE)
plt.close()
print("✓ viz4 saved")

print("\n✅ All visualizations saved successfully.")
