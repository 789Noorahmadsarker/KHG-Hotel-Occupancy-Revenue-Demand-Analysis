# © 2026 Noor Ahmad Sarker. All rights reserved. For viewing only; see the LICENSE file.
# %% [markdown]
# # Task 14: Hotel Performance Matrix and Ranking
#
# **Problem statement:** The chain has 25 hotels, and no single number tells the whole story.
# Combine occupancy, price, guest rating and cancellations into one fair performance score, place
# every hotel in a simple four-box matrix, and test whether the ranking is trustworthy or just an
# accident of how we chose to weigh each measure.
#
# **How the score works**
# 1. Each measure is rescaled to 0 to 100 across the 25 hotels (best hotel = 100, weakest = 0).
#    Cancellations are flipped, because fewer is better.
# 2. The four scores are blended with weights (occupancy 30%, price 25%, rating 25%, cancellations 20%).
# 3. To check fairness, we repeat the ranking 2,000 times with random weights. A hotel that stays near
#    the top whatever the weights is a **robust leader**.
#
# **Two things to know before reading the ranking**
# - Net occupancy and guest rating move almost in lock-step across the 25 hotels (see Step 3), so
#   together they put 55% of the weight on what is really one signal: hotels that guests like are
#   the fullest.
# - Cancellation rates differ by only about two points between hotels, and Task 10 showed those gaps
#   are within normal chance. Rescaling them to 0-100 exaggerates tiny differences, which is why this
#   measure gets the smallest weight, and why the random-weights test in Step 5 matters.
#
# **Four-box matrix:** hotels are split at the chain median of net occupancy and ADR (price per room).
# - **Stars:** busy and well priced. **Premium niche:** quieter but well priced.
# - **Volume players:** busy but cheaper. **Needs attention:** quieter and cheaper.
#
# **Run Tasks 2 and 8 first** (Task 8 creates the hotel KPI file used here).
#
# *© 2026 Noor Ahmad Sarker. All rights reserved. For viewing only; see the LICENSE file.*

# %%
# Tools: pandas works with tables, numpy does the maths, matplotlib and seaborn draw charts.
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---- Folder settings (usually nothing to change) ----
# These lines tell Python where your project folders are. Each name is a folder inside the
# main project folder, and the code must be run from that main folder.
# You only need to edit a name if you renamed the folder in your own copy of the project.
# (In Google Colab, use the notebooks: their first cell connects to your Google Drive folder for you.)
CLEAN_DIR = Path("cleaned_data")    # folder for the cleaned files that the tasks create and reuse
OUT_DIR = Path("outputs")           # folder where the charts (PNG pictures) are saved
OUT_DIR.mkdir(exist_ok=True)        # create the outputs folder if it does not exist yet

# Chart look: one clean, colour-blind-friendly style used by every chart in this project.
INK, SOFT, GRID = "#0b0b0b", "#52514e", "#e3e2de"
BLUE, ORANGE, GRAY = "#2a78d6", "#eb6834", "#a8a7a1"
sns.set_theme(style="white", rc={
    "figure.facecolor": "#fcfcfb", "axes.facecolor": "#fcfcfb", "axes.edgecolor": GRID,
    "axes.labelcolor": SOFT, "text.color": INK, "xtick.color": SOFT, "ytick.color": SOFT,
    "axes.spines.top": False, "axes.spines.right": False, "font.size": 10,
    "axes.titleweight": "bold", "axes.titlesize": 11, "axes.titlelocation": "left"})

# %% [markdown]
# ## Step 1: Gather the four measures for every hotel

# %%
kpis = pd.read_csv(CLEAN_DIR / "hotel_kpis.csv")          # created by Task 8
bookings = pd.read_csv(CLEAN_DIR / "clean_bookings.csv")

# Average guest rating for each hotel.
rating = bookings.groupby("property_id")["ratings_given"].agg(avg_rating="mean", ratings="count")
table = kpis.merge(rating, on="property_id", how="left", validate="one_to_one")
assert len(table) == 25 and table["avg_rating"].notna().all()

# For every measure: the label we show, whether higher is better, and its weight.
METRICS = {
    "net_occ_pct": ("Net occupancy", True, 0.30),
    "adr": ("Price per used room (ADR)", True, 0.25),
    "avg_rating": ("Guest rating", True, 0.25),
    "cancel_rate_pct": ("Cancellation rate", False, 0.20),
}
weights = np.array([w for _, _, w in METRICS.values()])
assert np.isclose(weights.sum(), 1.0)
print(table[["property_id", "city", "category", "net_occ_pct", "adr", "avg_rating", "cancel_rate_pct"]]
      .round(2).sort_values("property_id").to_string(index=False))
print(f"\nCancellation rates range only from {table['cancel_rate_pct'].min():.1f}% to "
      f"{table['cancel_rate_pct'].max():.1f}% across the 25 hotels.")

# %% [markdown]
# ## Step 2: Build the performance score

# %%
# Rescale each measure to 0-100 across the 25 hotels. Lower-is-better measures are flipped.
scores = pd.DataFrame(index=table.index)
for column, (label, higher_is_better, _) in METRICS.items():
    scaled = (table[column] - table[column].min()) / (table[column].max() - table[column].min()) * 100
    scores[column] = scaled if higher_is_better else 100 - scaled

# Blend the four scores with the weights (a "dot product": multiply each score by its weight, add up).
table["performance_index"] = scores.to_numpy() @ weights
table["index_rank"] = table["performance_index"].rank(ascending=False).astype(int)
table["revpar_rank"] = table["revpar"].rank(ascending=False).astype(int)

show = ["property_id", "property_name", "city", "category", "performance_index", "index_rank", "revpar_rank"]
ranked = table.sort_values("index_rank")
print("Top 5 hotels")
print(ranked[show].head(5).round(1).to_string(index=False))
print("\nBottom 5 hotels")
print(ranked[show].tail(5).round(1).to_string(index=False))

# How closely does the score agree with plain RevPAR ranking? (1 = identical ranking)
agreement = table["index_rank"].corr(table["revpar_rank"])
print(f"\nAgreement between the score ranking and the RevPAR ranking: {agreement:.2f}")

# %% [markdown]
# ## Step 3: Do the measures move together?
#
# A correlation runs from -1 to +1. Near +1 means two measures rise together, near 0 means they are
# unrelated, and near -1 means one rises as the other falls. A correlation shows that numbers move
# together; it does not prove that one causes the other.

# %%
labels = {"net_occ_pct": "Net occupancy", "adr": "ADR", "avg_rating": "Guest rating",
          "cancel_rate_pct": "Cancellation rate", "revpar": "RevPAR"}
relations = table[list(labels)].corr().rename(index=labels, columns=labels)
print(relations.round(2).to_string())

# Group the 25 hotels by how guests rate them, then compare the group averages.
table["rating_band"] = pd.cut(table["avg_rating"], bins=[0, 2.75, 3.75, 5],
                              labels=["Weak (under 2.75)", "Middle (2.75 to 3.75)", "Strong (over 3.75)"])
by_band = table.groupby("rating_band", observed=True).agg(
    hotels=("property_id", "size"), avg_rating=("avg_rating", "mean"),
    net_occ_pct=("net_occ_pct", "mean"), adr=("adr", "mean"), revpar=("revpar", "mean"),
    cancel_rate_pct=("cancel_rate_pct", "mean"),
)
print("\nAverages by guest-rating band")
print(by_band.round(2).to_string())

# %% [markdown]
# **What this shows:** guest rating and net occupancy rise together almost perfectly, while price
# (ADR) has no relationship with rating. Hotels that guests rate poorly charge about as much as the
# best-rated ones, yet sell far fewer rooms. This is a pricing-versus-quality mismatch worth
# investigating, although the data alone cannot say whether poor service empties the rooms or
# empty rooms lead to poor service.

# %% [markdown]
# ## Step 4: The four-box matrix

# %%
occ_cut = table["net_occ_pct"].median()
adr_cut = table["adr"].median()
busy = table["net_occ_pct"] >= occ_cut
pricey = table["adr"] >= adr_cut
table["segment"] = np.select(
    [busy & pricey, ~busy & pricey, busy & ~pricey],
    ["Stars", "Premium niche", "Volume players"],
    default="Needs attention",
)
print(f"Split points: net occupancy {occ_cut:.1f}% | ADR {adr_cut:,.0f}")
summary = table.groupby("segment").agg(
    hotels=("property_id", "size"),
    avg_revpar=("revpar", "mean"),
    avg_rating=("avg_rating", "mean"),
    hotel_ids=("property_id", lambda ids: ", ".join(str(i) for i in sorted(ids))),
)
print(summary.round(1).to_string())

# %% [markdown]
# ## Step 5: Is the ranking trustworthy? (random-weights test)

# %%
rng = np.random.default_rng(7)                      # fixed seed so results repeat exactly
random_weights = rng.dirichlet(np.ones(len(METRICS)), size=2000)   # 2,000 different, valid weightings
all_index = scores.to_numpy() @ random_weights.T                    # hotels x 2,000 scores
all_ranks = (-all_index).argsort(axis=0).argsort(axis=0) + 1        # rank 1 = best, in every run

stability = pd.DataFrame({
    "property_id": table["property_id"],
    "city": table["city"],
    "avg_rank": all_ranks.mean(axis=1),
    "best_rank": np.percentile(all_ranks, 5, axis=1),
    "worst_rank": np.percentile(all_ranks, 95, axis=1),
    "top5_pct": (all_ranks <= 5).mean(axis=1) * 100,
    "bottom5_pct": (all_ranks > len(table) - 5).mean(axis=1) * 100,
}).sort_values("avg_rank")

leaders = stability[stability["top5_pct"] >= 90]
laggards = stability[stability["bottom5_pct"] >= 90]
print(stability.round(1).to_string(index=False))
print(f"\nRobust leaders (top 5 in at least 90% of weightings): {', '.join(map(str, leaders['property_id']))}")
print(f"Robust laggards (bottom 5 in at least 90% of weightings): {', '.join(map(str, laggards['property_id']))}")

# %% [markdown]
# ## Step 6: Charts

# %%
# Chart 1: the four-box matrix. Bubble size = total money kept.
fig, ax = plt.subplots(figsize=(10, 6.4))
sns.scatterplot(data=table, x="net_occ_pct", y="adr", size="revenue", sizes=(90, 900), hue="category",
                palette={"Luxury": BLUE, "Business": ORANGE}, alpha=0.85, edgecolor="#fcfcfb",
                linewidth=1.5, legend=False, ax=ax)
# Label each bubble with its hotel ID, just to the right of the bubble. If two labels would
# collide, the later one is nudged up or down a little so every ID stays readable.
rev = table["revenue"]
bubble_area = 90 + (rev - rev.min()) / (rev.max() - rev.min()) * (900 - 90)   # same sizing as above
placed = []                                                                   # label spots already used (pixels)
for row, area in zip(table.sort_values("revenue", ascending=False).itertuples(),
                     bubble_area[table.sort_values("revenue", ascending=False).index]):
    radius = (area / np.pi) ** 0.5                                            # bubble radius in points
    px, py = ax.transData.transform((row.net_occ_pct, row.adr))
    for nudge in [0, 9, -9, 18, -18, 27, -27]:
        spot = (px + (radius + 2) * fig.dpi / 72, py + nudge * fig.dpi / 72)
        if all(abs(spot[0] - q[0]) > 45 * fig.dpi / 100 or abs(spot[1] - q[1]) > 9 * fig.dpi / 72 for q in placed):
            break
    placed.append(spot)
    ax.annotate(str(row.property_id), (row.net_occ_pct, row.adr), xytext=(radius + 2, nudge),
                textcoords="offset points", ha="left", va="center", fontsize=7.5, color=SOFT)
ax.axvline(occ_cut, color=SOFT, linestyle=":", linewidth=1.2)
ax.axhline(adr_cut, color=SOFT, linestyle=":", linewidth=1.2)
x0, x1 = ax.get_xlim()
y0, y1 = ax.get_ylim()
for text, x, y, ha, va in [("STARS", x1, y1, "right", "top"), ("PREMIUM NICHE", x0, y1, "left", "top"),
                           ("VOLUME PLAYERS", x1, y0, "right", "bottom"), ("NEEDS ATTENTION", x0, y0, "left", "bottom")]:
    ax.text(x, y, text, ha=ha, va=va, fontsize=10, fontweight="bold", color=GRAY)
ax.set_xlabel("Net occupancy (% of rooms used by guests who stayed)")
ax.set_ylabel("ADR (average price per used room)")
ax.set_title("Hotel performance matrix", pad=26)
ax.legend(handles=[plt.Line2D([], [], marker="o", color=BLUE, linestyle="", markersize=9, label="Luxury"),
                   plt.Line2D([], [], marker="o", color=ORANGE, linestyle="", markersize=9, label="Business")],
          frameon=False, ncol=2, loc="lower left", bbox_to_anchor=(0, 1.0))
fig.tight_layout()
# Add the author's copyright mark in the bottom-right corner of the chart.
fig.text(0.995, 0.003, "© Noor Ahmad Sarker", ha="right", va="bottom", fontsize=7.5, color="#7a7a7a")
fig.savefig(OUT_DIR / "task14_performance_matrix.png", dpi=150)
plt.show()

# %%
# Chart 2: how stable is each hotel's rank when the weights change? (line = typical range of ranks)
fig, ax = plt.subplots(figsize=(9, 7.2))
ordered = stability.reset_index(drop=True)
for y, row in ordered.iterrows():
    colour = BLUE if row["top5_pct"] >= 90 else ORANGE if row["bottom5_pct"] >= 90 else GRAY
    ax.plot([row["best_rank"], row["worst_rank"]], [y, y], color=colour, linewidth=3, solid_capstyle="round")
    ax.plot(row["avg_rank"], y, "o", color=colour, markersize=7, markeredgecolor="#fcfcfb")
ax.set_yticks(range(len(ordered)), [f"{r.property_id}  {r.city}" for r in ordered.itertuples()])
ax.invert_yaxis()
ax.set_xlim(0, len(table) + 1)
ax.set_xlabel("Rank among the 25 hotels (1 = best). Dot = average, line = typical range")
ax.set_title(f"{len(leaders)} steady leaders (blue) and {len(laggards)} steady laggard"
             f"{'s' if len(laggards) != 1 else ''} (orange)", pad=14)
ax.xaxis.grid(True, color=GRID, linewidth=0.6)
ax.set_axisbelow(True)
fig.tight_layout()
# Add the author's copyright mark in the bottom-right corner of the chart.
fig.text(0.995, 0.003, "© Noor Ahmad Sarker", ha="right", va="bottom", fontsize=7.5, color="#7a7a7a")
fig.savefig(OUT_DIR / "task14_rank_stability.png", dpi=150)
plt.show()
