import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ---------- cleaning lines (same as in C2) ----------
gym = pd.DataFrame({
    'member': ['riya', 'aman', 'kunal', 'sana', 'dev', 'isha', 'neel', 'tara'],
    'plan': ['Gold', 'silver', 'GOLD', 'Silver', 'platinum', 'gold', ' Silver', ' Platinum'],
    'fee': [3000, 1500, 3000, 1500, 5000, 3000, 1500, 5000],
    'visit': [22, 10, np.nan, 15, 28, np.nan, 8, 25],
    'join_date': [' 2026-07-05', ' 2026-07-18', ' 2026-08-02', ' 2026-08-20',
                  ' 2026-09-01', ' 2026-09-15', ' 2026-10-03', ' 2026-10-21'],
    'age': [24, 31, 28, 22, 35, 27, 40, 30]
})

gym['plan'] = gym['plan'].str.strip().str.title()
gym['visit'] = gym['visit'].fillna(gym.groupby('plan')['visit'].transform('median'))
gym['join_date'] = pd.to_datetime(gym['join_date'].str.strip())
gym['join_month'] = gym['join_date'].dt.month_name()
gym['days_member'] = (pd.Timestamp('2026-12-01') - gym['join_date']).dt.days
gym['fee_per_visit'] = (gym['fee'] / gym['visit']).round(2)

plan_order = ['Silver', 'Gold', 'Platinum']   # keeping same order in every plot

# ---------- 2x2 figure ----------
fig, axes = plt.subplots(2, 2, figsize=(12, 9))

# a) top-left : matplotlib bar chart of total fee per plan
total_fee = gym.groupby('plan')['fee'].sum().reindex(plan_order)
axes[0, 0].bar(total_fee.index, total_fee.values, color=['silver', 'gold', 'slategray'])
axes[0, 0].set_title('Total Fee per Plan')
axes[0, 0].set_xlabel('Plan')
axes[0, 0].set_ylabel('Total Fee (Rs)')
for i, v in enumerate(total_fee.values):
    axes[0, 0].text(i, v + 150, str(v), ha='center')

# b) top-right : seaborn histogram of age
sns.histplot(data=gym, x='age', bins=5, ax=axes[0, 1])
axes[0, 1].set_title('Age Distribution of Members')
axes[0, 1].set_xlabel('Age')
axes[0, 1].set_ylabel('Count')

# c) bottom-left : seaborn scatter plot age vs visits coloured by plan
sns.scatterplot(data=gym, x='age', y='visit', hue='plan', hue_order=plan_order, s=90, ax=axes[1, 0])
axes[1, 0].set_title('Age vs Visits (by Plan)')
axes[1, 0].set_xlabel('Age')
axes[1, 0].set_ylabel('Visits')

# d) bottom-right : seaborn box plot of visits per plan
sns.boxplot(data=gym, x='plan', y='visit', order=plan_order, ax=axes[1, 1])
axes[1, 1].set_title('Visits per Plan')
axes[1, 1].set_xlabel('Plan')
axes[1, 1].set_ylabel('Visits')

plt.tight_layout()
plt.savefig('gym_report.png')
print("figure saved as gym_report.png")


# ---------- f) answers from the data ----------
fee_by_plan = gym.groupby('plan')['fee'].sum().sort_values(ascending=False)
avg_visits = gym.groupby('plan')['visit'].mean().round(2).sort_values(ascending=False)

print("\nTotal fee per plan:")
print(fee_by_plan)
print("\nAverage visits per plan:")
print(avg_visits)

print(f"\nHighest total fee  -> {fee_by_plan.idxmax()} (Rs {fee_by_plan.max()})")
print(f"Highest avg visits -> {avg_visits.idxmax()} ({avg_visits.max()} visits)")
