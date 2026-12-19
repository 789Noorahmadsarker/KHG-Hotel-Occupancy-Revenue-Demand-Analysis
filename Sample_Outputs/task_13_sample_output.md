# Task 13: What Drives Guest Satisfaction?

*© 2026 Noor Ahmad Sarker. All rights reserved. For viewing only; see the [LICENSE](../LICENSE) file.*

Sample output from running `tasks/task_13_guest_satisfaction_drivers.py` on the project data.

## Sample output

```text
Guests who stayed: 94,399 | left a rating: 56,676 (60.0%)

Share of guests who left a rating, by city (%):
city
Bangalore    60.3
Chennai      60.1
Hyderabad    59.9
Kochi        59.9
            ratings  avg_rating  pct_happy  pct_unhappy  net_satisfaction
All guests    56676        3.62       51.4        17.62             33.78

By city
           ratings  avg_rating  pct_happy  pct_unhappy  net_satisfaction
city                                                                    
Bangalore    10231        3.78      55.97        10.88             45.09
Kochi        14695        3.66      54.36        18.64             35.72
Chennai      18340        3.65      53.78        19.24             34.55
Hyderabad    13410        3.41      41.40        19.44             21.96

By room class
              ratings  avg_rating  pct_happy  pct_unhappy  net_satisfaction
room_class                                                                 
Presidential     6879        3.69      55.44        18.00             37.45
Standard        16235        3.63      51.70        17.28             34.43
Elite           20808        3.60      50.54        17.61             32.92
Premium         12754        3.59      50.23        17.87             32.36

By hotel category
          ratings  avg_rating  pct_happy  pct_unhappy  net_satisfaction
category                                                               
Business    21494        3.61      49.72        15.60             34.12
Luxury      35182        3.62      52.42        18.85             33.57
Share of rating variation explained (%)
Hotel (property ID)    36.447
City                    1.048
Room class              0.057
Hotel category          0.002
Party size              0.002
Arrival day             0.002
Length of stay          0.001
Booking channel         0.001
How early booked        0.001

Correlation of each number with the rating:
lead_days            0.002
nights               0.003
no_guests           -0.003
revenue_generated    0.004
room_class  Standard  Elite  Premium  Presidential
city                                              
Bangalore       3.76   3.74     3.78          3.95
Kochi           3.68   3.68     3.69          3.54
Chennai         3.71   3.65     3.56          3.68
Hyderabad       3.38   3.34     3.40          3.75

Smallest cell has 1,095 ratings
 property_id    city  avg_rating  std  ratings  margin
       16559 Chennai        4.32 1.05     3072    0.04
       17559 Chennai        4.32 1.04     2602    0.04
       18562   Kochi        4.30 1.06     3058    0.04
       17561 Chennai        4.30 1.07     2195    0.04
       17563 Chennai        4.29 1.09     2689    0.04
...
 property_id      city  avg_rating  std  ratings  margin
       16560 Bangalore        3.01 0.82     2046    0.04
       17562   Chennai        2.36 1.07     1419    0.06
       19558 Hyderabad        2.36 1.05     1858    0.05
       18559     Kochi        2.33 1.06     2229    0.04
       17564   Chennai        2.30 1.03     1671    0.05
```

[task13 satisfaction overview](../Visual_Outputs/task13_satisfaction_overview.png)

[task13 rating heatmap and hotels](../Visual_Outputs/task13_rating_heatmap_and_hotels.png)

---
*© Noor Ahmad Sarker*
