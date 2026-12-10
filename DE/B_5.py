import numpy as np
import pandas as pd

gym = pd.DataFrame({
    "member": ["riya", "aman", "kunal", "sana", "dev", "isha", "neel", "tara"],
    "plan": ["Gold", "silver", "GOLD", "Silver", "platinum", "gold", "Silver", " Platinum"],
    "fee": [3000, 1500, 3000, 1500, 5000, 3000, 1500, 5000],
    "visit": [22, 10, np.nan, 15, 28, np.nan, 8, 25],
    "join_date": [
        " 2026-07-05", " 2026-07-18", " 2026-08-02", " 2026-08-20",
        " 2026-09-01", " 2026-09-15", " 2026-10-03", " 2026-10-21"
    ],
    "age": [24, 31, 28, 22, 35, 27, 40, 30]
})

# Use the same cleaned plan labels as in B_4.py.
gym["plan"] = gym["plan"].str.strip().str.title()

plan_summary = (
    gym.groupby("plan")
    .agg(
        members=("member", "count"),
        avg_age=("age", "mean"),
        total_fee=("fee", "sum")
    )
    .round({"avg_age": 1})
    .sort_values("total_fee", ascending=False)
)

print(plan_summary)
