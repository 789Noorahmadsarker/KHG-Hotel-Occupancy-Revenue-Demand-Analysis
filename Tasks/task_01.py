# © 2026 Noor Ahmad Sarker. All rights reserved. For viewing only; see the LICENSE file.
# %% [markdown]
# # Task 1: Prepare the Daily Room-Availability Table
#
# **Problem statement:** The aggregated bookings table records, for every hotel, day and
# room type, how many rooms were sold and how many rooms were available (capacity).
# Before any analysis, can we trust this table? Find the gaps and errors, fix them, and
# add an occupancy percentage that later tasks can rely on.
#
# **What this task does**
# 1. Gets to know the table (hotels, total bookings, largest capacity).
# 2. Fills in missing capacity values.
# 3. Removes impossible records (more rooms sold than rooms available).
# 4. Creates the occupancy percentage (`occ_pct`) column.
# 5. Saves a clean file for the next tasks.
#
# *© 2026 Noor Ahmad Sarker. All rights reserved. For viewing only; see the LICENSE file.*

# %%
# Tools we need: pandas is the library used to work with tables of data.
from pathlib import Path
import pandas as pd

# ---- Folder settings (usually nothing to change) ----
# These lines tell Python where your project folders are. Each name is a folder inside the
# main project folder, and the code must be run from that main folder.
# You only need to edit a name if you renamed the folder in your own copy of the project.
DATA_DIR = Path("Dataset")          # folder holding the 6 original csv files (this public copy keeps the first 100 rows of each)
CLEAN_DIR = Path("cleaned_data")    # folder for the cleaned files; created when this task runs (not stored in the repository)
CLEAN_DIR.mkdir(exist_ok=True)      # create the cleaned_data folder if it does not exist yet

# %% [markdown]
# ## Step 1: Load and explore the data

# %%
# Read the aggregated bookings file into a table (called a "DataFrame").
# The public copy names this file "fact_aggregated_bookings_sample_datatable.csv"; the full dataset uses the plain name.
agg_file = DATA_DIR / "fact_aggregated_bookings.csv"
if not agg_file.exists():
    agg_file = DATA_DIR / "fact_aggregated_bookings_sample_datatable.csv"
agg = pd.read_csv(agg_file)

# Show how many rows and columns the table has, then the first five rows.
print("Rows, columns:", agg.shape)
agg.head()

# %%
# List every unique hotel (property) ID that appears in the table.
property_ids = sorted(int(pid) for pid in agg["property_id"].unique())
print(f"Number of hotels: {len(property_ids)}")
print(property_ids)

# %%
# Add up all successful bookings for each hotel and rank from highest to lowest.
bookings_per_property = (
    agg.groupby("property_id")["successful_bookings"].sum().sort_values(ascending=False)
)
print(bookings_per_property)

# %%
# Find the largest capacity in the table, and which hotel / room type has it.
max_capacity = agg["capacity"].max()
print("Highest capacity:", max_capacity)

# Show which hotel and room type reach that capacity (duplicates removed for readability).
print(
    agg.loc[agg["capacity"] == max_capacity, ["property_id", "room_category"]]
    .drop_duplicates()
    .to_string(index=False)
)

# %% [markdown]
# ## Step 2: Fill in missing capacity values
#
# A few rows have no capacity written down. A hotel's capacity for a room type is almost
# always the same number every day, so we fill each gap with the most common
# capacity recorded for that same hotel and room type.

# %%
# Count the empty (missing) cells in every column.
print("Missing values per column:")
print(agg.isna().sum())

# Show the rows that have no capacity.
print("\nRows with missing capacity:")
print(agg[agg["capacity"].isna()].to_string(index=False))

# %%
# For every hotel + room type, find its most common (typical) capacity.
typical_capacity = agg.groupby(["property_id", "room_category"])["capacity"].agg(
    lambda values: values.mode().iloc[0]
)

# Use it to fill each gap, then check that nothing is missing any more.
missing_rows = agg["capacity"].isna()
agg.loc[missing_rows, "capacity"] = [
    typical_capacity[(pid, room)]
    for pid, room in zip(agg.loc[missing_rows, "property_id"], agg.loc[missing_rows, "room_category"])
]
print("Missing capacity values left:", int(agg["capacity"].isna().sum()))

# %% [markdown]
# ## Step 3: Remove impossible records
#
# A hotel cannot sell more rooms than it has. Any row where successful bookings are higher
# than capacity is a data error, so we list those rows and remove them.

# %%
# Find the impossible rows (more rooms sold than rooms available).
impossible = agg["successful_bookings"] > agg["capacity"]
print("Impossible rows found:", int(impossible.sum()))
print(agg[impossible].to_string(index=False))

# Keep only the valid rows.
agg = agg[~impossible].copy()
print("Rows after removal:", len(agg))

# %% [markdown]
# ## Step 4: Create the occupancy percentage
#
# Occupancy % = rooms sold divided by rooms available, times 100. We also turn the date text
# (for example "1-May-22") into a real date so that days can be sorted and grouped later.

# %%
# Turn the date text into real dates.
agg["check_in_date"] = pd.to_datetime(agg["check_in_date"], format="%d-%b-%y")

# Calculate occupancy as a percentage, rounded to 2 decimal places.
agg["occ_pct"] = (agg["successful_bookings"] / agg["capacity"] * 100).round(2)

# A final safety check: occupancy must now be between 0 and 100 for every row.
assert agg["occ_pct"].between(0, 100).all()
agg.head()

# %% [markdown]
# ## Step 5: Save the clean file

# %%
# Save the clean table. Tasks 3, 4, 5, 8, 12 and 15 read this file.
agg.to_csv(CLEAN_DIR / "clean_aggregated_bookings.csv", index=False)
print("Saved:", CLEAN_DIR / "clean_aggregated_bookings.csv", "| rows:", len(agg))
