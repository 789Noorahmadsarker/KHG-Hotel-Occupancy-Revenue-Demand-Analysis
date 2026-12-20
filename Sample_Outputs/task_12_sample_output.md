# Task 12: Demand Seasonality and "Soft Weeks"

*© 2026 Noor Ahmad Sarker. All rights reserved. For viewing only; see the [LICENSE](../LICENSE) file.*

Sample output from running `Tasks/task_12.py` on the project data.

## Sample output

```text
Days: 92 | Average booked occupancy: 57.9 %
           avg_occupancy_pct  seasonality_index
weekday                                        
Sunday                  73.3              127.0
Monday                  51.4               89.0
Tuesday                 51.2               88.0
Wednesday               51.4               89.0
Thursday                51.3               89.0
Friday                  51.4               89.0
Saturday                73.9              128.0
Median week: 61.8%  | Soft weeks: 5 of 13
             start  occ_pct    week_type
week no                                 
W 19    2022-05-01     61.9  Normal week
W 20    2022-05-08     61.9  Normal week
W 21    2022-05-15     51.1    Soft week
W 22    2022-05-22     61.8  Normal week
W 23    2022-05-29     51.4    Soft week
W 24    2022-06-05     62.4  Normal week
W 25    2022-06-12     61.8  Normal week
W 26    2022-06-19     51.0    Soft week
W 27    2022-06-26     61.9  Normal week
W 28    2022-07-03     61.8  Normal week
W 29    2022-07-10     62.3  Normal week
W 30    2022-07-17     51.0    Soft week
W 31    2022-07-24     51.0    Soft week
Normal week: 62.0% | Soft week: 51.1% | dip: 10.9 points
Roughly 1,929 fewer rooms booked in a soft week
week_type  Normal week  Soft week  dip_points
city                                         
Bangalore         64.7       53.5        11.2
Chennai           62.0       51.1        10.9
Hyderabad         59.7       49.3        10.4
Kochi             62.3       51.1        11.2

Hotels hit by soft weeks: 25 of 25 (dip ranges from 7.7 to 13.9 points)
Five busiest days
check_in_date  weekday week no  occ_pct
   2022-06-11 Saturday    W 24     80.2
   2022-07-16 Saturday    W 29     79.8
   2022-06-18 Saturday    W 25     79.7
   2022-05-08   Sunday    W 20     79.6
   2022-06-05   Sunday    W 24     79.5

Five quietest days
check_in_date   weekday week no  occ_pct
   2022-07-19   Tuesday    W 30     44.3
   2022-06-23  Thursday    W 26     44.6
   2022-05-17   Tuesday    W 21     44.8
   2022-05-18 Wednesday    W 21     45.0
   2022-06-22 Wednesday    W 26     45.0

High-demand days (75% or more): 16 of 92
weekday
Sunday      8
Saturday    8
```

[task12 weekday pattern and heatmap](../Visual_Outputs/task12_weekday_pattern_and_heatmap.png)

[task12 weekly demand](../Visual_Outputs/task12_weekly_demand.png)

---
*© Noor Ahmad Sarker*
