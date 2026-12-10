Original data:
  member       plan   fee  visit    join_date  age
0   riya       Gold  3000   22.0   2026-07-05   24
1   aman     silver  1500   10.0   2026-07-18   31
2  kunal       GOLD  3000    NaN   2026-08-02   28
3   sana     Silver  1500   15.0   2026-08-20   22
4    dev   platinum  5000   28.0   2026-09-01   35
5   isha       gold  3000    NaN   2026-09-15   27
6   neel     Silver  1500    8.0   2026-10-03   40
7   tara   Platinum  5000   25.0   2026-10-21   30

a) Plan after cleaning:
plan
Gold        3
Silver      3
Platinum    2
Name: count, dtype: int64

b) Median visits per plan (before filling, NaN ignored):
plan
Gold        22.0
Platinum    26.5
Silver      10.0
Name: visit, dtype: float64

Members that were filled:
  member  plan  visit
2  kunal  Gold   22.0
5   isha  Gold   22.0

c) After date columns:
  member  join_date join_month  days_member
0   riya 2026-07-05       July          149
1   aman 2026-07-18       July          136
2  kunal 2026-08-02     August          121
3   sana 2026-08-20     August          103
4    dev 2026-09-01  September           91
5   isha 2026-09-15  September           77
6   neel 2026-10-03    October           59
7   tara 2026-10-21    October           41

d) fee_per_visit:
  member      plan   fee  visit  fee_per_visit
0   riya      Gold  3000   22.0         136.36
1   aman    Silver  1500   10.0         150.00
2  kunal      Gold  3000   22.0         136.36
3   sana    Silver  1500   15.0         100.00
4    dev  Platinum  5000   28.0         178.57
5   isha      Gold  3000   22.0         136.36
6   neel    Silver  1500    8.0         187.50
7   tara  Platinum  5000   25.0         200.00

Plan summary:
       plan  members  avg_visits  total_fee
0  Platinum        2        26.5      10000
1      Gold        3        22.0       9000
2    Silver        3        11.0       4500

e) Pivot table (number of members):
plan        Gold  Platinum  Silver
join_month                        
July           1         0       1
August         1         0       1
September      1         1       0
October        0         1       1

Final cleaned dataframe:
  member      plan   fee  visit  join_date  age join_month  days_member  fee_per_visit
0   riya      Gold  3000   22.0 2026-07-05   24       July          149         136.36
1   aman    Silver  1500   10.0 2026-07-18   31       July          136         150.00
2  kunal      Gold  3000   22.0 2026-08-02   28     August          121         136.36
3   sana    Silver  1500   15.0 2026-08-20   22     August          103         100.00
4    dev  Platinum  5000   28.0 2026-09-01   35  September           91         178.57
5   isha      Gold  3000   22.0 2026-09-15   27  September           77         136.36
6   neel    Silver  1500    8.0 2026-10-03   40    October           59         187.50
7   tara  Platinum  5000   25.0 2026-10-21   30    October           41         200.00