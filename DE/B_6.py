import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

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

# Match the cleaned plan labels used in B_4.py.
gym["plan"] = gym["plan"].str.strip().str.title()

sns.scatterplot(data=gym, x="age", y="visit", hue="plan")
plt.title("Gym Members: Age vs Visits by Plan")
plt.xlabel("Age (years)")
plt.ylabel("Visits")
plt.tight_layout()
plt.savefig("B6_scatter.png", dpi=150)
plt.show()
