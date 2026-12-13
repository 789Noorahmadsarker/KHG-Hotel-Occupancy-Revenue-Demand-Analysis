# © 2026 Noor Ahmad Sarker. All rights reserved. For viewing only; see the LICENSE file.
# %% [markdown]
# # Task 15: Can We See a Soft Week Coming? Demand Forecasting with Booking Pace
#
# **Problem statement:** Hotels set staffing, purchasing and prices roughly two weeks before guests
# arrive, so they need a forecast of daily occupancy that is made that early. Task 12 showed that
# demand follows a steady weekly rhythm, interrupted by "soft weeks" that are about 11 points
# weaker. Can anything warn us about a soft week in advance? Build and fairly test three
# forecasting methods, and measure how accurate each one is for the whole chain, for each city and
# for each hotel.
#
# **Plain-English terms**
# - **Booking pace:** how many bookings for a future date are already on the books. Revenue teams
#   watch it as an early-warning signal.
# - **Early bookings:** bookings made 20 or more days before arrival (about 6% of all bookings).
#   For any arrival date they are completely known 20 days ahead.
# - **Backtest:** pretend it is a past date, forecast the weeks that follow using only what was known
#   then, and compare with what really happened. This is the honest way to test a forecast.
# - **Average miss:** the average gap between forecast and actual occupancy, in percentage points.
#
# **The three methods**
# 1. **Same weekday, last finished week:** repeat what happened on that weekday in the newest
#    finished week.
# 2. **Typical weekday:** the average occupancy of that weekday over all finished weeks.
# 3. **Booking pace:** start from the typical weekday, then scale it up or down depending on how
#    many early bookings the coming week has compared with past weeks.
#
# **Fair-test rules:** every forecast is made 14 days before its week starts and uses only data that
# was available at that moment. We forecast "booked occupancy" (all bookings / rooms available),
# as in Tasks 3 to 5 and 12.
#
# **Run Tasks 1 and 2 first.**
#
# *© 2026 Noor Ahmad Sarker. All rights reserved. For viewing only; see the LICENSE file.*

# %%
# Tools: pandas works with tables, numpy does the maths, matplotlib and seaborn draw charts.
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.dates import DateFormatter

# ---- Folder settings (usually nothing to change) ----
# These lines tell Python where your project folders are. Each name is a folder inside the
# main project folder, and the code must be run from that main folder.
# You only need to edit a name if you renamed the folder in your own copy of the project.
# (In Google Colab, use the notebooks: their first cell connects to your Google Drive folder for you.)
DATA_DIR = Path("data")             # folder holding the 6 original csv files (this public copy keeps the first 100 rows of each)
CLEAN_DIR = Path("cleaned_data")    # folder for the cleaned files that the tasks create and reuse
OUT_DIR = Path("outputs")           # folder where the charts (PNG pictures) are saved
OUT_DIR.mkdir(exist_ok=True)        # create the outputs folder if it does not exist yet

# Chart look: one clean, colour-blind-friendly style used by every chart in this project.
INK, SOFT, GRID = "#0b0b0b", "#52514e", "#e3e2de"
BLUE, ORANGE, GRAY, LIGHT_GRAY = "#2a78d6", "#eb6834", "#a8a7a1", "#d3d2cc"
sns.set_theme(style="white", rc={
    "figure.facecolor": "#fcfcfb", "axes.facecolor": "#fcfcfb", "axes.edgecolor": GRID,
    "axes.labelcolor": SOFT, "text.color": INK, "xtick.color": SOFT, "ytick.color": SOFT,
    "axes.spines.top": False, "axes.spines.right": False, "font.size": 10,
    "axes.titleweight": "bold", "axes.titlesize": 11, "axes.titlelocation": "left"})

# %% [markdown]
# ## Step 1: Load the data and set up the calendar

# %%
bookings = pd.read_csv(CLEAN_DIR / "clean_bookings.csv", parse_dates=["booking_date", "check_in_date"])
agg = pd.read_csv(CLEAN_DIR / "clean_aggregated_bookings.csv", parse_dates=["check_in_date"])
hotels = pd.read_csv(DATA_DIR / "dim_hotels.csv")

# Early bookings = made 20 or more days before arrival.
bookings["lead_days"] = (bookings["check_in_date"] - bookings["booking_date"]).dt.days
early = bookings[bookings["lead_days"] >= 20]
print(f"Early bookings: {len(early):,} of {len(bookings):,} ({len(early) / len(bookings) * 100:.1f}%)")

# Weeks run Sunday to Saturday, as in Task 12. 1 May 2022 was a Sunday, so week 0 starts there.
START = pd.Timestamp("2022-05-01")
assert START.dayofweek == 6
LAST_WEEK = 12          # 13 complete weeks (1 May to 30 July). 31 July is a lone Sunday, so we skip it.


def add_calendar(table):
    """Number each date's week (0 = first week) and weekday (0 = Sunday ... 6 = Saturday)."""
    days = (table["check_in_date"] - START).dt.days
    table = table.assign(week=days // 7, weekday_no=days % 7)
    return table[table["week"] <= LAST_WEEK].copy()


# Availability table with hotel details. "scope" lets us treat the whole chain as one group.
base = agg.merge(hotels, on="property_id", how="left", validate="many_to_one")
base["scope"] = "Whole chain"


def daily_table(group_columns):
    """Rooms booked, rooms available and occupancy % for every day and every group."""
    table = base.groupby(group_columns + ["check_in_date"], as_index=False).agg(
        booked=("successful_bookings", "sum"), rooms=("capacity", "sum")
    )
    table["occ_pct"] = table["booked"] / table["rooms"] * 100
    return add_calendar(table)


# %% [markdown]
# ## Step 2: Is there an early-warning signal?
#
# For each week we compare its average occupancy with the number of early bookings it received.

# %%
chain_daily = daily_table(["scope"])
early_per_day = early.groupby("check_in_date").size().rename("early").reset_index()
chain_daily = chain_daily.merge(early_per_day, on="check_in_date", how="left", validate="one_to_one")
chain_daily["early"] = chain_daily["early"].fillna(0)

weekly = chain_daily.groupby("week").agg(
    start=("check_in_date", "min"), level=("occ_pct", "mean"), early=("early", "sum")
)
assert len(weekly) == 13 and (chain_daily.groupby("week").size() == 7).all()

# Same rule as Task 12: a soft week is more than 5 points below the median week.
weekly["week_type"] = np.where(weekly["level"] < weekly["level"].median() - 5, "Soft week", "Normal week")
weekly["label"] = [f"{d.day} {d:%b}" for d in weekly["start"]]
print(weekly.assign(start=weekly["start"].dt.strftime("%d %b"))[["start", "early", "level", "week_type"]]
      .round({"level": 1}).to_string())

# %%
# How different are early bookings in soft and normal weeks?
by_type = weekly.groupby("week_type")["early"].agg(["min", "mean", "max"]).round(0)
print(by_type.to_string())

lowest_normal = weekly.loc[weekly["week_type"] == "Normal week", "early"].min()
highest_soft = weekly.loc[weekly["week_type"] == "Soft week", "early"].max()
separated = highest_soft < lowest_normal
print(f"\nBusiest soft week had {highest_soft:.0f} early bookings; quietest normal week had {lowest_normal:.0f}.")
print("Early bookings separate the two kinds of week" + (" completely, but the margin is narrow." if separated
                                                          else ", but not perfectly."))
print("Correlation between a week's early bookings and its occupancy:",
      round(np.corrcoef(weekly["early"], weekly["level"])[0, 1], 2))

# %% [markdown]
# ## Step 3: Build the forecasting engine and run the backtest
#
# For each test week we pretend to stand 14 days before it starts. At that moment:
# - weeks up to three weeks earlier are finished, so we can learn the typical pattern from them;
# - every early booking for the coming week is already known: the week's last day is 6 days after
#   it starts, and a booking made 20 days before that day was made no later than 14 days before
#   the week starts.
#
# The **booking-pace** method works in three simple moves:
# 1. From finished weeks, learn how much occupancy comes with each early booking.
# 2. Use the coming week's early bookings to estimate how busy that week will be overall.
# 3. Scale each typical weekday up or down by that week's "pace factor" (1.0 = a typical week).

# %%
FIRST_TEST_WEEK = 6     # first week we forecast; four finished weeks are available to learn from
ORIGIN_GAP = 3          # forecast is made 14 days before the week starts, when weeks up to (week - 3) are finished


def pace_factor(week, last_finished):
    """How much busier or quieter than a typical week do early bookings say the coming week will be?"""
    past = weekly.loc[:last_finished]                                   # finished weeks only
    occupancy_per_early_booking = past["level"].sum() / past["early"].sum()
    expected_level = occupancy_per_early_booking * weekly.loc[week, "early"]
    return expected_level / past["level"].mean(), expected_level


def backtest(group_columns):
    """Forecast every test week with all three methods. Returns one row per day and per group."""
    table = daily_table(group_columns)
    keys = group_columns + ["weekday_no"]
    pieces = []
    for week in range(FIRST_TEST_WEEK, LAST_WEEK + 1):
        last_finished = week - ORIGIN_GAP
        history = table[table["week"] <= last_finished]           # only what was known at the cut-off
        target = table[table["week"] == week].copy()

        # Method 2: the average occupancy of each weekday in the finished weeks.
        typical = history.groupby(keys, as_index=False)["occ_pct"].mean().rename(
            columns={"occ_pct": "typical_weekday"})
        # Method 1: the same weekday in the newest finished week.
        newest = history[history["week"] == last_finished][keys + ["occ_pct"]].rename(
            columns={"occ_pct": "last_week"})
        target = target.merge(typical, on=keys, how="left", validate="many_to_one")
        target = target.merge(newest, on=keys, how="left", validate="many_to_one")

        # Method 3: the typical weekday, scaled by what early bookings say about the coming week.
        factor, expected_level = pace_factor(week, last_finished)
        target["pace"] = target["typical_weekday"] * factor
        target["expected_level"] = expected_level
        pieces.append(target)
    result = pd.concat(pieces, ignore_index=True)
    assert result[["typical_weekday", "last_week", "pace"]].notna().all().all()
    return result


METHODS = {"last_week": "Same weekday, last finished week", "typical_weekday": "Typical weekday",
           "pace": "Booking pace"}


def average_miss(result):
    """Average size of the miss (in occupancy points) for each method."""
    return pd.Series({name: (result[col] - result["occ_pct"]).abs().mean() for col, name in METHODS.items()})


chain_result = backtest(["scope"])
first_day, last_day = chain_result["check_in_date"].min(), chain_result["check_in_date"].max()
print(f"Test period: {len(chain_result)} days, {first_day:%d %b} to {last_day:%d %b} "
      f"({chain_result['week'].nunique()} weeks never seen by the model when forecasting)")

# %% [markdown]
# ## Step 4: How accurate is each method for the whole chain?

# %%
miss = average_miss(chain_result)
rooms_per_day = chain_daily["rooms"].median()
summary = pd.DataFrame({
    "avg_miss_points": miss,
    "rooms_off_per_day": miss / 100 * rooms_per_day,
    "days_within_3_points_pct": [((chain_result[col] - chain_result["occ_pct"]).abs() <= 3).mean() * 100
                                 for col in METHODS],
})
print(summary.round(1).to_string())

# %%
# Where do the misses come from? Compare normal weeks with soft weeks.
chain_result["week_type"] = chain_result["week"].map(weekly["week_type"])
errors = pd.DataFrame({name: (chain_result[col] - chain_result["occ_pct"]).abs()
                       for col, name in METHODS.items()})
errors["week_type"] = chain_result["week_type"]
print("Average miss (points) by type of week")
print(errors.groupby("week_type").mean().round(2).to_string())

# %%
# Week by week: did early bookings correctly call each week "soft" or "normal"?
def soft_cutoff(last_finished):
    """Halfway point between the typical soft week and typical normal week seen so far."""
    past = weekly.loc[:last_finished, "level"]
    soft = past < past.median() - 5
    assert soft.any() and (~soft).any()            # we need to have seen both kinds of week
    return (past[soft].mean() + past[~soft].mean()) / 2


calls = chain_result.groupby("week").agg(expected_level=("expected_level", "first"),
                                         actual_level=("occ_pct", "mean"))
calls["cut_off"] = [soft_cutoff(w - ORIGIN_GAP) for w in calls.index]
calls["call"] = np.where(calls["expected_level"] < calls["cut_off"], "Soft week", "Normal week")
calls["actual_type"] = weekly.loc[calls.index, "week_type"]
calls["correct"] = calls["call"] == calls["actual_type"]
calls.insert(0, "starts", weekly.loc[calls.index, "start"].dt.strftime("%d %b"))
print(calls.round(1).to_string())

closest = (calls["expected_level"] - calls["cut_off"]).abs().idxmin()
print(f"\nWeeks called correctly: {int(calls['correct'].sum())} of {len(calls)}. Closest call: week starting "
      f"{calls.loc[closest, 'starts']} (forecast level {calls.loc[closest, 'expected_level']:.2f}% "
      f"against a cut-off of {calls.loc[closest, 'cut_off']:.2f}%).")

# %% [markdown]
# ## Step 5: Does it still work for single cities and single hotels?
#
# Smaller groups are noisier, so every method misses by more. The question is whether booking pace
# still beats the simple methods.

# %%
levels = {"Whole chain": chain_result, "City": backtest(["city"]), "Hotel": backtest(["property_id"])}
level_table = pd.DataFrame({name: average_miss(result) for name, result in levels.items()}).T
best_simple = level_table[["Same weekday, last finished week", "Typical weekday"]].min(axis=1)
level_table["improvement_vs_best_simple_pct"] = (1 - level_table["Booking pace"] / best_simple) * 100
level_table.insert(0, "forecasts_tested", [len(result) for result in levels.values()])
print(level_table.round(2).to_string())

# %%
# A planning range: how far off can a booking-pace forecast be on a bad day?
# (With only 7 test weeks these ranges are rough guides, not guarantees.)
for name, result in levels.items():
    errors_90 = np.percentile((result["pace"] - result["occ_pct"]).abs(), 90)
    print(f"{name:<12} 9 out of 10 forecasts were within +/- {errors_90:.1f} occupancy points")

# %% [markdown]
# **Limits of this test.** It covers 13 weeks of data, so only 7 weeks could be forecast, and only 3 of
# them were soft weeks. There are no holidays, events or price changes in the data. Treat the result as
# strong evidence that booking pace carries useful information, and re-test it as more months of
# history become available.

# %% [markdown]
# ## Step 6: Charts

# %%
# Chart 1: the early-warning signal (left) and how much it improves the forecast (right).
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.25, 1]})

sns.barplot(data=weekly, x="label", y="early", hue="week_type", dodge=False, saturation=1,
            palette={"Normal week": BLUE, "Soft week": ORANGE}, ax=ax1)
for position, value in enumerate(weekly["early"]):          # bars sit at positions 0, 1, 2, ... in week order
    ax1.text(position, value + 8, f"{value:.0f}", ha="center", fontsize=8.5)
ax1.set_ylim(0, weekly["early"].max() * 1.15)
ax1.set_xlabel("Week starting (Sunday)")
ax1.set_ylabel("Bookings made 20+ days ahead")
ax1.tick_params(axis="x", rotation=45)
ax1.legend(frameon=False, title="", loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2)
ax1.set_title("Every soft week had fewer early bookings than every normal week" if separated
              else "Soft weeks tend to have fewer early bookings", pad=28)

chart_miss = miss.rename_axis("method").reset_index(name="miss")
sns.barplot(data=chart_miss, x="method", y="miss", hue="method", legend=False, saturation=1,
            palette={"Same weekday, last finished week": LIGHT_GRAY, "Typical weekday": GRAY,
                     "Booking pace": BLUE}, ax=ax2)
for position, value in enumerate(chart_miss["miss"]):
    ax2.text(position, value + 0.1, f"{value:.1f} pts\n(about {value / 100 * rooms_per_day:,.0f} rooms/day)",
             ha="center", fontsize=9)
ax2.set_ylim(0, chart_miss["miss"].max() * 1.3)
ax2.set_xticks(range(3), ["Same weekday,\nlast finished week", "Typical\nweekday", "Booking\npace"])
ax2.set_xlabel("")
ax2.set_ylabel("Average miss (occupancy points)")
ax2.set_title(f"Booking pace cuts the average miss from {best_simple['Whole chain']:.1f} "
              f"to {miss['Booking pace']:.1f} points", fontsize=10.5, pad=28)
fig.tight_layout()
# Add the author's copyright mark in the bottom-right corner of the chart.
fig.text(0.995, 0.003, "© Noor Ahmad Sarker", ha="right", va="bottom", fontsize=7.5, color="#7a7a7a")
fig.savefig(OUT_DIR / "task15_signal_and_accuracy.png", dpi=150)
plt.show()

# %%
# Chart 2: forecast against reality for every test day (left) and accuracy at each level of detail (right).
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.7, 1]})

days = chain_result.sort_values("check_in_date")
for week in days["week"].unique():
    if weekly.loc[week, "week_type"] == "Soft week":
        start = weekly.loc[week, "start"]
        ax1.axvspan(start - pd.Timedelta(hours=12), start + pd.Timedelta(days=6, hours=12), color=ORANGE, alpha=0.13, lw=0)
ax1.plot(days["check_in_date"], days["typical_weekday"], color=GRAY, linestyle="--", linewidth=1.6)
ax1.plot(days["check_in_date"], days["pace"], color=BLUE, linewidth=2.2)
ax1.plot(days["check_in_date"], days["occ_pct"], color=INK, linewidth=1.8)
ax1.set_ylim(35, 90)
ax1.set_ylabel("Booked occupancy (%)")
ax1.set_xlabel("Day")
ax1.xaxis.set_major_formatter(DateFormatter("%d %b"))
ax1.legend(handles=[plt.Line2D([], [], color=INK, linewidth=1.8, label="Actual"),
                    plt.Line2D([], [], color=BLUE, linewidth=2.2, label="Booking pace forecast"),
                    plt.Line2D([], [], color=GRAY, linestyle="--", linewidth=1.6, label="Typical weekday forecast"),
                    plt.Rectangle((0, 0), 1, 1, color=ORANGE, alpha=0.25, label="Soft week")],
           frameon=False, ncol=4, loc="lower left", bbox_to_anchor=(0, 1.0), fontsize=9)
ax1.set_title("Forecast vs actual, test weeks only", pad=30)

long = level_table[list(METHODS.values())].rename_axis("level").reset_index().melt(
    id_vars="level", var_name="method", value_name="miss")
sns.barplot(data=long, x="level", y="miss", hue="method", saturation=1, ax=ax2,
            palette={"Same weekday, last finished week": LIGHT_GRAY, "Typical weekday": GRAY, "Booking pace": BLUE})
for container in ax2.containers:
    ax2.bar_label(container, fmt="%.1f", padding=2, fontsize=8.5)
ax2.set_ylim(0, long["miss"].max() * 1.22)
ax2.set_xlabel("")
ax2.set_ylabel("Average miss (occupancy points)")
ax2.legend(frameon=False, fontsize=8.5, title="", loc="upper left")
pace_wins_everywhere = bool((level_table["Booking pace"] < best_simple).all())
ax2.set_title("Booking pace wins at every level of detail" if pace_wins_everywhere
              else "Booking pace does not win at every level", pad=30)
fig.tight_layout()
# Add the author's copyright mark in the bottom-right corner of the chart.
fig.text(0.995, 0.003, "© Noor Ahmad Sarker", ha="right", va="bottom", fontsize=7.5, color="#7a7a7a")
fig.savefig(OUT_DIR / "task15_forecast_vs_actual.png", dpi=150)
plt.show()
