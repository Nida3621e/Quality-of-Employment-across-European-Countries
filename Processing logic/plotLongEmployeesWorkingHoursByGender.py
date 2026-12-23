import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Import CSV
df = pd.read_csv("Cleaned data/QOE_LongWorkingHoursByGender_Cleaned.csv")

df = df[
    (df["is_aggregate"] == False) &
    (df["unreliable_records"] == False)
]

# Set bar positions
x = np.arange(len(df["Country"]))
width = 0.4

# Plot grouped bars
plt.figure(figsize=(16, 7))

plt.bar(x - width/2, df["Males"], width, label="Male")
plt.bar(x + width/2, df["Females"], width, label="Female", color="#B35300")

plt.xlabel("Country")
plt.ylabel("Percentage of Employees")
plt.title("Long Working Hours by Gender Across European Countries")

plt.xticks(x, df["Country"], rotation=90)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()