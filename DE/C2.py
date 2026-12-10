# C2 - Pandas wrangling pipeline on gym dataframe

import pandas as pd
import numpy as np

pd.set_option('display.width', 200)
pd.set_option('display.max_columns', 20)

# note: in the given code there were 2 typos -> pd.datafeame and  ; Silver'
# fixed them to pd.DataFrame and ' Silver'
gym = pd.DataFrame({
    'member': ['riya', 'aman', 'kunal', 'sana', 'dev', 'isha', 'neel', 'tara'],
    'plan': ['Gold', 'silver', 'GOLD', 'Silver', 'platinum', 'gold', ' Silver', ' Platinum'],
    'fee': [3000, 1500, 3000, 1500, 5000, 3000, 1500, 5000],
    'visit': [22, 10, np.nan, 15, 28, np.nan, 8, 25],
    'join_date': [' 2026-07-05', ' 2026-07-18', ' 2026-08-02', ' 2026-08-20',
                  ' 2026-09-01', ' 2026-09-15', ' 2026-10-03', ' 2026-10-21'],
    'age': [24, 31, 28, 22, 35, 27, 40, 30]
})

print("Original data:")
print(gym)


# ---------- a) clean plan ----------
gym['plan'] = gym['plan'].str.strip().str.title()
print("\na) Plan after cleaning:")
print(gym['plan'].value_counts())


# ---------- b) fill missing visits with median of same plan ----------
missing_mask = gym['visit'].isna()          # remember which rows were empty

print("\nb) Median visits per plan (before filling, NaN ignored):")
print(gym.groupby('plan')['visit'].median())   # Gold has only riya (22) as non-missing

gym['visit'] = gym['visit'].fillna(gym.groupby('plan')['visit'].transform('median'))
print("\nMembers that were filled:")
print(gym.loc[missing_mask, ['member', 'plan', 'visit']])


# ---------- c) join_date to datetime, join_month, days_member ----------
gym['join_date'] = pd.to_datetime(gym['join_date'].str.strip())
gym['join_month'] = gym['join_date'].dt.month_name()

ref_date = pd.Timestamp('2026-12-01')
gym['days_member'] = (ref_date - gym['join_date']).dt.days

print("\nc) After date columns:")
print(gym[['member', 'join_date', 'join_month', 'days_member']])


# ---------- d) fee_per_visit + plan summary ----------
gym['fee_per_visit'] = (gym['fee'] / gym['visit']).round(2)
print("\nd) fee_per_visit:")
print(gym[['member', 'plan', 'fee', 'visit', 'fee_per_visit']])

plan_summary = (gym.groupby('plan')
                   .agg(members=('member', 'count'),
                        avg_visits=('visit', 'mean'),
                        total_fee=('fee', 'sum'))
                   .round(2)
                   .sort_values('total_fee', ascending=False)
                   .reset_index())

print("\nPlan summary:")
print(plan_summary)


# ---------- e) pivot table ----------
month_order = ['July', 'August', 'September', 'October']

pivot = pd.pivot_table(gym,
                       index='join_month',
                       columns='plan',
                       values='member',
                       aggfunc='count',
                       fill_value=0)
pivot = pivot.reindex(month_order)   # so months come in calendar order, not alphabetical

print("\ne) Pivot table (number of members):")
print(pivot)

print("\nFinal cleaned dataframe:")
print(gym)
