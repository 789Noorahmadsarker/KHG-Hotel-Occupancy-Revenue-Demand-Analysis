# KHG Hotel Occupancy, Revenue & Demand Analysis

**A Python data-analysis project on 134,573 hotel bookings · Tourism & Hospitality domain**

By **Noor Ahmad Sarker**, Analytics Engineer · © 2026 Noor Ahmad Sarker, all rights reserved · view-only ([see License](#license-and-use))

---

## About this project

Kaveri Hospitality Group (KHG) is a South Indian hospitality company with 25 hotels across Bangalore, Chennai, Kochi and Hyderabad. This Python project studies 134,573 bookings from May to July 2022 to answer practical business questions in 15 simple tasks. Each task starts with a plain question and ends with a clear chart.

First, the data is cleaned and checked so the results can be trusted. Then the project measures how full the hotels are, how much each room earns, and how much money is lost to cancellations. It also shows which days and weeks are busy or quiet, what drives guest satisfaction, and which hotels lead or lag. The project ends with a forecast that flags weak weeks two weeks ahead.

> KHG is an imaginary company, created for this portfolio project.

| | |
|---|---|
| **Domain / Function** | Tourism & Hospitality |
| **Business** | 25 hotels in 4 South Indian cities (Bangalore, Chennai, Kochi, Hyderabad); 2 hotel categories (Luxury, Business); 4 room types |
| **Period** | 1 May to 31 July 2022 (plus one extra day, 1 August) |
| **Size** | 134,573 clean bookings and 9,194 clean daily room records |
| **Delivered** | 15 analyses (tasks), 20 charts, 15 printed-result pages, commented Python code |
| **Tools** | Python, pandas, NumPy, Matplotlib, Seaborn, GitHub |

---

## Key findings

1. **Booked is not the same as used.** 57.9% of rooms are booked, but guests actually use only 40.6%. The gap is cancellations and no-shows.
2. **Chennai earns the most per room, Kochi the least.** Occupancy is similar in all cities, so the difference comes from price, not from how full the rooms are.
3. **About 1 booking in 4 is cancelled.** Even after cancellation fees, about 15% of booked money is lost. Every city, channel and room type looks alike, so the fix is one chain-wide policy, such as deposits.
4. **Demand follows a weekly rhythm.** Weekends run about 27% above an average day, and 5 of 13 full weeks were "soft".
5. **The hotel decides the guest experience.** The hotel explains about 36% of the differences in ratings; the city explains about 1%.
6. **Early bookings warn of weak weeks.** A booking-pace forecast made 14 days ahead misses by 2.3 points, against 5.0 for simple rules.

![Booked vs used occupancy, and revenue per room](outputs/task8_occupancy_gap_and_revpar_heatmap.png)

![Forecast vs actual occupancy](outputs/task15_forecast_vs_actual.png)

---

## The dataset

The project uses **six data files**. Four describe the business (hotels, rooms, calendar), and two record what happened (daily room availability, individual bookings), plus a small August supplement.

| File | What it holds | Rows in full data | Key columns |
|---|---|---|---|
| `dim_hotels.csv` | The 25 hotels | 25 | `property_id`, `property_name`, `category`, `city` |
| `dim_rooms.csv` | Room codes and names | 4 | `room_id` (RT1 to RT4), `room_class` (Standard, Elite, Premium, Presidential) |
| `dim_date.csv` | Calendar for May to July 2022 | 92 | `date`, `mmm yy`, `week no`, `day_type` (weekday or weekend) |
| `fact_aggregated_bookings.csv` | Rooms sold and rooms available, per hotel, day and room type | 9,200 | `property_id`, `check_in_date`, `room_category`, `successful_bookings`, `capacity` |
| `fact_bookings.csv` | One row per guest booking | 134,590 | `booking_id`, `property_id`, `booking_date`, `check_in_date`, `checkout_date`, `no_guests`, `room_category`, `booking_platform`, `ratings_given`, `booking_status`, `revenue_generated`, `revenue_realized` |
| `new_data_august.csv` | Extra figures for 1 August 2022 (7 hotels) | 7 | Same hotel, room and calendar details, plus `successful_bookings`, `capacity`, `occ%` |

**How the tables connect.** `property_id` links bookings to `dim_hotels`, `room_category` links to `dim_rooms.room_id`, and `check_in_date` links to `dim_date.date`.

**What one booking looks like** (one row of `fact_bookings.csv`):

| booking_id | property_id | check_in_date | booking_platform | booking_status | revenue_generated | revenue_realized |
|---|---|---|---|---|---|---|
| May012216558RT12 | 16558 | 1/5/2022 | others | Cancelled | 9100 | 3640 |

A booking worth 9,100 was cancelled, so only 3,640 (40%) was kept. This is the hotel rule: a cancellation pays 40% of the booking value, and a no-show pays 100%.

**What the raw data needed before analysis** (all handled in Tasks 1 and 2):

- 2 missing room-capacity values (filled from the same hotel and room type).
- 6 daily records with more rooms sold than rooms available (removed).
- 9 bookings with zero or negative guest numbers (removed).
- 5 bookings with extra digits in the revenue, for example 9,100,000 instead of 9,100 (removed).
- Dates written in mixed styles. Joining them as text would silently lose 2,700 rows, so every date is converted properly first.
- About 40% of guests leave no rating, so rating averages use only the ratings received.

### About the sample data in this repository

The `data` folder holds **the first 100 rows of each file** (the small files are complete). It lets you see the structure and the columns, not reproduce the full results. The [sample outputs](sample_outputs) and the [charts](outputs) show the results of the **full-data run**. The scripts are written for the full dataset and several will not run on the 100-row sample. The full dataset is available on request.

---

## The 15 tasks

Each task has a Python file with the code and a short page with the printed results and charts.

### Part 1: Preparing and understanding the data (Tasks 1 to 7)

| # | The question | What the analysis found | Open |
|---|---|---|---|
| 1 | Can we trust the daily room-availability data? | Two missing room counts are filled in, and six impossible records (more bookings than rooms) are removed. | [Code](tasks/task_1_prepare_aggregated_bookings.py) · [Results](sample_outputs/task_1_sample_output.md) |
| 2 | Can we trust the individual booking records? | Nine bookings with invalid guest numbers and five obvious typing mistakes in revenue are removed. Mixed date styles are fixed. | [Code](tasks/task_2_clean_booking_transactions.py) · [Results](sample_outputs/task_2_sample_output.md) |
| 3 | Which room types and cities fill up best? | Bangalore has the fullest rooms (61.5%) and Hyderabad the emptiest (56.3%). The four room types are close together. | [Code](tasks/task_3_occupancy_by_room_class_and_city.py) · [Results](sample_outputs/task_3_sample_output.md) |
| 4 | Do weekends fill up more than weekdays? | Yes: about 74% on weekends against 52% on weekdays, in every city. | [Code](tasks/task_4_weekday_vs_weekend_occupancy.py) · [Results](sample_outputs/task_4_sample_output.md) |
| 5 | How does occupancy change from month to month? | It is stable from May to July in every city. | [Code](tasks/task_5_monthly_occupancy_with_august.py) · [Results](sample_outputs/task_5_sample_output.md) |
| 6 | Where does the money come from? | Chennai earns the most (about 39% of revenue). Luxury hotels bring in about 62% of revenue. | [Code](tasks/task_6_revenue_analysis.py) · [Results](sample_outputs/task_6_sample_output.md) |
| 7 | How satisfied are guests, and which booking channels earn most? | Bangalore guests are happiest (3.78 out of 5) and Hyderabad guests least (3.41). | [Code](tasks/task_7_guest_satisfaction_and_booking_channels.py) · [Results](sample_outputs/task_7_sample_output.md) |

### Part 2: Advanced hotel-industry analysis (Tasks 8 to 15)

| # | The question | What the analysis found | Open |
|---|---|---|---|
| 8 | **KPI scorecard.** How is each hotel doing on occupancy, ADR and RevPAR? | The chain books 57.9% of its rooms, but guests actually use only 40.6%. Chennai earns the most per room (RevPAR 8,907) and Kochi the least (5,411). | [Code](tasks/task_8_hotel_kpi_scorecard.py) · [Results](sample_outputs/task_8_sample_output.md) |
| 9 | **Booking behaviour.** How far ahead do guests book, and how long do they stay? | Guests book 3.7 days ahead and stay 2.4 nights on average. Luxury guests plan earlier (4.6 days) and stay longer (2.7 nights) than Business guests (2.2 days, 1.8 nights). | [Code](tasks/task_9_booking_behaviour_lead_time_and_stay.py) · [Results](sample_outputs/task_9_sample_output.md) |
| 10 | **Cancellations.** How much money is lost, and where? | About 1 booking in 4 is cancelled. Roughly 299 million (14.9% of booked value) is lost even after cancellation fees. The rate is almost the same in every city, channel and room type, so there is no single place to fix. | [Code](tasks/task_10_cancellations_and_revenue_leakage.py) · [Results](sample_outputs/task_10_sample_output.md) |
| 11 | **Booking channels.** Does the business depend too much on one channel? | No. It behaves as if it had about 4.8 equally sized channels, and the mix is steady every week. | [Code](tasks/task_11_booking_channel_mix_and_dependency.py) · [Results](sample_outputs/task_11_sample_output.md) |
| 12 | **Busy and quiet periods.** When is demand strong or weak? | Saturdays and Sundays run about 27% above an average day. 5 of 13 full weeks were "soft" (about 11 points lower, roughly 1,900 fewer rooms booked), and every hotel was affected. | [Code](tasks/task_12_demand_seasonality_and_soft_weeks.py) · [Results](sample_outputs/task_12_sample_output.md) |
| 13 | **Guest satisfaction.** What drives ratings? | The hotel itself explains about 36% of the differences in ratings; the city explains about 1%. Hotel ratings fall into three groups (about 4.3, 3.0 and 2.3 out of 5). | [Code](tasks/task_13_guest_satisfaction_drivers.py) · [Results](sample_outputs/task_13_sample_output.md) |
| 14 | **Hotel ranking.** Which hotels lead or lag overall? | Hotels are scored on occupancy, price, ratings and cancellations. Three hotels (17559, 17563, 19562) stay in the top 5 under any reasonable weighting; hotel 18563 is a consistent laggard. | [Code](tasks/task_14_hotel_performance_matrix_and_ranking.py) · [Results](sample_outputs/task_14_sample_output.md) |
| 15 | **Early warning.** Can we see a quiet week coming? | Yes, to a useful degree. A forecast made 14 days early from bookings made 20+ days ahead was off by 2.3 occupancy points on average (5.0 for simple rules) and called 6 of 7 weeks correctly. It rests on only 7 test weeks, so treat it as an encouraging first result. | [Code](tasks/task_15_demand_forecasting_with_booking_pace.py) · [Results](sample_outputs/task_15_sample_output.md) |

---

## How to explore this repository in 2 minutes

1. Read the **Key findings** above.
2. Open a page in [`sample_outputs`](sample_outputs), for example [Task 8](sample_outputs/task_8_sample_output.md), to see the printed results and charts.
3. Browse the 20 finished charts in [`outputs`](outputs). Each carries the author's mark.
4. Read the code in [`tasks`](tasks). Every step has a plain-English comment.

---

## What is in this repository

```
hotel-occupancy-revenue-eda/
├── README.md          This guide
├── LICENSE            View-only license (© 2026 Noor Ahmad Sarker)
├── data/              Sample of the 6 data files (first 100 rows of each)
├── tasks/             The 15 tasks as plain Python files
├── sample_outputs/    Printed results and charts for each task, readable as web pages
└── outputs/           The 20 charts, as images
```

When the tasks are run on the full dataset, they also create a `cleaned_data` folder (clean versions of the data, created by Tasks 1, 2 and 8). That folder is not included here.

---

## Running the code (full dataset)

The full dataset is available on request. With it, the tasks run in number order:

1. Put the six full data files in `data/`.
2. Run **Task 1** and **Task 2**, which create the clean files in `cleaned_data/`.
3. Run **Task 8** before **Task 14** (Task 14 uses the hotel scorecard from Task 8). The other tasks can run in any order after Tasks 1 and 2.

The Python files are run from the project folder, for example `python tasks/task_1_prepare_aggregated_bookings.py`. Python with `pandas`, `numpy`, `matplotlib` and `seaborn` is needed.

---

## Things to know about the data

- **"Successful bookings" is a misleading name.** In the availability table, this figure counts all bookings, including cancellations and no-shows. So it measures *booked* occupancy. Task 8 calculates the more realistic *net* occupancy from guest records.
- **Totals differ slightly between tasks, on purpose.** Tasks 3 to 5 average each day's percentage; Tasks 8 to 15 divide total rooms booked by total rooms available, the standard hotel method. Both are correct for their question.
- **August covers a single day** (1 August 2022, 7 hotels), so it is shown but not compared with full months.
- **Two hotels share a name** ("Kaveri Exotica" in Chennai), so results are grouped by hotel ID number.
- **The calendar file** spells "weekday" as "weekeday"; this is corrected where used.
- **Limits.** The data covers only three months and no holiday periods. The findings, especially the forecast in Task 15, should be re-checked on a longer history before they are used for real decisions.

---

## Plain-English glossary

- **Occupancy:** the share of available rooms that are filled. *Booked* occupancy counts every booking; *net* occupancy counts only guests who really stayed.
- **ADR (Average Daily Rate):** the average price earned per room that was actually used.
- **RevPAR (Revenue per Available Room):** total money kept divided by all rooms on offer, used or not. It is the best single measure of how well a hotel earns.
- **Cancellation / no-show:** a guest who cancels, or books and never arrives. Cancellations pay a 40% fee and no-shows pay 100%.
- **Lead time:** how many days before arrival the booking was made.
- **Soft week:** a full week with occupancy more than 5 points below the typical week.
- **Booking pace:** how many bookings are already on the books well ahead of a given week.

---

## Skills shown in this project

Data cleaning and validation · hospitality KPIs (occupancy, ADR, RevPAR) · plain-NumPy statistics · forecasting with a fair backtest · clear data visualisation · reproducible, documented delivery.

---

## About the author

**Noor Ahmad Sarker** is an Analytics Engineer who works with business intelligence, data analytics and data warehousing, using Power BI, SQL, Snowflake and Python.

- LinkedIn: <add your LinkedIn link>
- Portfolio: <add your portfolio link>
- Email: <add your email>

---

## License and use

© 2026 Noor Ahmad Sarker. All rights reserved. This repository is published **for viewing and evaluation only**. Please do not copy, republish, modify or present any part of it as your own work without written permission. See the [LICENSE](LICENSE) file for the full terms. To ask for permission, or to request the full dataset, please use the contact details above.
