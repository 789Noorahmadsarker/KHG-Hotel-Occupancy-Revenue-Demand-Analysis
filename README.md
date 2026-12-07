# Hotel Occupancy, Revenue and Demand Analysis (May to July 2022)

## What is this project?

A hotel chain with **25 hotels in 4 Indian cities** (Bangalore, Chennai, Kochi and Hyderabad) recorded
every booking it received between May and July 2022. This project studies those records to answer
practical business questions, such as:

- How full are our hotels, and how much money does each room earn?
- How much money do we lose to cancellations?
- Which days and weeks are busy or quiet?
- What makes guests happy or unhappy?
- Which hotels are doing best, and can we predict a quiet week in advance?

The work is split into **15 short analyses ("tasks")**. Each task answers one question, explains
what it is doing in plain English, and ends with a chart or table you can read without any technical knowledge.

**Tools used:** Python with four standard libraries only: pandas (tables), NumPy (maths),
Matplotlib and Seaborn (charts).

---

## The 15 tasks at a glance

### Part 1: Preparing and understanding the data (Tasks 1 to 7)

| # | The question | What you learn |
|---|---|---|
| 1 | Can we trust the daily room-availability data? | Two missing room counts are filled in and six impossible records (more bookings than rooms) are removed. |
| 2 | Can we trust the individual booking records? | Nine bookings with invalid guest numbers and five obvious typing mistakes in revenue are removed. Mixed date styles are fixed. |
| 3 | Which room types and cities fill up best? | Bangalore has the fullest rooms; the four room types are close together. |
| 4 | Do weekends fill up more than weekdays? | Yes: about 74% on weekends against 52% on weekdays, in every city. |
| 5 | How does occupancy change from month to month? | It is stable from May to July in every city. |
| 6 | Where does the money come from? | Chennai earns the most; Luxury hotels bring in about 62% of revenue. |
| 7 | How satisfied are guests, and which booking channels earn most? | Bangalore guests are happiest (3.78 out of 5), Hyderabad least (3.41). |

### Part 2: Advanced hotel-industry analysis (Tasks 8 to 15)

| # | The question | What you learn |
|---|---|---|
| 8 | **KPI scorecard.** How is each hotel doing on the three standard hotel measures: occupancy, ADR and RevPAR? | The chain books 57.9% of its rooms, but guests actually use only 40.6%. The gap is cancellations and no-shows. Chennai earns the most per room (RevPAR 8,907) and Kochi the least (5,411). |
| 9 | **Booking behaviour.** How far ahead do guests book and how long do they stay? | Guests book 3.7 days ahead and stay 2.4 nights on average. Luxury guests plan ahead (4.6 days) and stay longer (2.7 nights) than Business guests (2.2 days, 1.8 nights). |
| 10 | **Cancellations.** How much money is lost, and where? | About 1 in 4 bookings is cancelled. Roughly 299 million (14.9% of booked value) is lost even after cancellation fees. The rate is almost the same in every city, channel and room type, so there is no single place to fix. |
| 11 | **Booking channels.** Does the business depend too heavily on one booking channel? | No. It behaves as if it had about 4.8 equally sized channels, and the mix is steady every week. |
| 12 | **Busy and quiet periods.** When is demand strong or weak? | Saturdays and Sundays run about 27% above an average day. 5 of 13 full weeks were "soft" (about 11 points lower, roughly 1,900 fewer rooms booked) and every hotel was affected. |
| 13 | **Guest satisfaction.** What drives ratings? | The hotel itself explains about 36% of the differences in ratings; the city explains about 1%. Room type, channel and length of stay explain almost nothing. Hotel ratings fall into three groups (about 4.3, 3.0 and 2.3 out of 5). |
| 14 | **Hotel ranking.** Which hotels are leading or lagging overall? | Hotels are scored on occupancy, price, ratings and cancellations. Three hotels (17559, 17563, 19562) stay in the top 5 under any reasonable weighting; hotel 18563 is a consistent laggard. |
| 15 | **Early warning.** Can we see a quiet week coming? | Yes, to a useful degree. Using bookings made 20+ days ahead, a forecast made 14 days early was off by 2.3 occupancy points on average, against 5.0 for simple rules, and called 6 of 7 weeks correctly. This rests on only 7 test weeks, so treat it as an encouraging first result. |

### Plain-English glossary

- **Occupancy:** the share of available rooms that are filled. *Booked* occupancy counts every booking;
  *net* occupancy counts only guests who really stayed.
- **ADR (Average Daily Rate):** the average price earned per room that was actually used.
- **RevPAR (Revenue per Available Room):** total money kept divided by all rooms on offer, used or not. It is the best single measure of how well a hotel earns.
- **Cancellation / no-show:** a guest who cancels, or books and never arrives. The data shows a 40% fee for cancellations and 100% for no-shows.
- **Lead time:** how many days before arrival the booking was made.
- **Soft week:** a full week with occupancy more than 5 points below the typical week.
- **Booking pace:** how many bookings are already on the books well ahead of a given week.

---

## What is in the project folder

```
hotel-occupancy-revenue-eda/
├── README.md              This guide
├── COMMITS.md             Suggested GitHub commit titles and descriptions
├── data/                  The 6 original data files (never changed)
├── tasks/                 The 15 tasks as Python files: task_1_... to task_15_...
├── notebooks/             The same 15 tasks as notebooks for Google Colab or Jupyter (optional)
├── cleaned_data/          Clean files created by the tasks (see below)
├── outputs/               Chart images saved by the tasks
└── sample_outputs/        One readable page per task: printed results with the charts below
```

**About `cleaned_data/`:** the original files in `data/` are never edited. When you run the tasks,
they create three cleaned files here: `clean_aggregated_bookings.csv` (Task 1),
`clean_bookings.csv` (Task 2) and `hotel_kpis.csv` (Task 8). They are included so you can run any
task without repeating the earlier ones, and they are recreated whenever you run Tasks 1, 2 and 8.

**About the sample outputs:** if you only want to see the results, open the pages in `sample_outputs/`
(for example `sample_outputs/task_8_sample_output.md`). You do not need to run anything.

You do **not** need to write any code. You only need to run each task and read the results.

---

## How to run the 15 tasks

### Important: the order matters

Some tasks use the clean files produced by earlier tasks.

| Step | Run | Why |
|---|---|---|
| 1 | **Task 1** | Creates the clean room-availability file |
| 2 | **Task 2** | Creates the clean bookings file |
| 3 | **Task 8** | Creates the hotel scorecard file that Task 14 needs |
| 4 | **All other tasks** (3 to 7, 9 to 15) | Any order, as long as steps 1 and 2 are done (and Task 8 before Task 14) |

The simplest way is to run them in number order, 1 to 15.

### Option A: Google Colab (easiest, nothing to install)

1. Go to [drive.google.com](https://drive.google.com) and upload the **whole project folder** to
   *My Drive*. Name the folder exactly `hotel-occupancy-revenue-eda`.
2. In Google Drive, open the `notebooks` folder, right-click `task_1_prepare_aggregated_bookings.ipynb`, choose
   *Open with*, then *Google Colaboratory*. (If it is not listed, choose *Connect more apps*, search for "Colaboratory" and install it.)
3. Click **Runtime**, then **Run all**.
4. The first time, a pop-up asks to connect Google Drive. Click **Connect** and allow access.
   This lets the notebook find the data files.
5. Wait for the green ticks to finish, then repeat for Task 2, then Tasks 3 to 15.

If you named the folder differently, change the line `PROJECT_FOLDER = ...` in the first cell
of the notebook to match.

### Option B: Jupyter on your computer

1. Install Python from [python.org](https://www.python.org/downloads/).
2. Open a terminal (Command Prompt on Windows) and install the tools:
   `pip install pandas numpy matplotlib seaborn jupyter`
3. In the terminal, go to the **top project folder** (the one containing `data/`) and type `jupyter notebook`.
4. Open the `notebooks` folder, then open each notebook in order and choose **Run, then Run All Cells**.

### Option C: Plain Python files

Open a terminal in the **top project folder** (the one containing `data/` and `tasks/`) and run, for example:
`python tasks/task_1_prepare_aggregated_bookings.py`
then the same for each of the other tasks in number order. Always run from the top folder, not from inside `tasks/`. Charts are saved into `outputs/` and cleaned files into `cleaned_data/`.

### If something goes wrong

- **"File not found" error:** the task cannot see the `data` folder. In Colab, check the folder name and `PROJECT_FOLDER`; in Jupyter or plain Python, start from the top project folder, and make sure the raw files are in a folder named exactly `data`.
- **Error mentioning `clean_bookings.csv` or `hotel_kpis.csv`:** an earlier task has not been run yet. Run Task 1, then Task 2, then Task 8.
- **Charts missing:** run the cell again, or look in the `outputs/` folder.

---

## Things to know about the data

- **"Successful bookings" is a misleading name.** In the original availability table this figure
  counts all bookings, including cancellations and no-shows (it matches total bookings on 99.9% of
  hotel-days). So it measures *booked* occupancy. Task 8 calculates the more realistic *net* occupancy from guest records.
- **Slightly different totals between tasks are expected.** Tasks 3 to 5 average each day's
  percentage; Tasks 8 to 15 divide total rooms booked by total rooms available, the standard hotel method.
  For example, Bangalore is 61.5% in Task 3 and 60.5% in Task 8. Both are correct for their question.
- **Dates:** the files mix several date styles. Joining them as text would silently lose 2,700 rows,
  so every date is converted properly first.
- **Revenue typing errors:** five bookings carried extra digits (for example 9,100,000 instead of 9,100) and were removed.
- **The calendar file** spells "weekday" as "weekeday"; this is corrected where used.
- **August data** covers a single day (1 Aug 2022) for 7 hotels, so it is shown but not compared with full months.
- **Two hotels share a name** ("Kaveri Exotica" in Chennai), so results are grouped by hotel ID number.
- **Ratings** are left blank by about 40% of guests; averages use only the ratings received.
- **Limits:** the data covers only three months and no holiday periods. Findings, especially the
  forecast in Task 15, should be re-checked on a longer history before being used for real decisions.
