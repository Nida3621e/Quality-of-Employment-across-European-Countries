import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Import CSV
df = pd.read_csv("Cleaned data/QOE_LongWorkingHoursByGender_Cleaned.csv")

df = df[
    (df["is_aggregate"] == False) &
    (df["unreliable_records"] == False)
]

# Plot Male and Female data
plt.figure(figsize=(14, 6))

plt.plot(df["Country"], df["Males"], marker="o", label="Male")
plt.plot(df["Country"], df["Females"], marker="o", label="Female")

plt.xlabel("Country")
plt.ylabel("Percentage of Employees")
plt.title("Long Working Hours by Gender Across European Countries")

plt.xticks(rotation=90)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()


# Set bar positions
x = np.arange(len(df["Country"]))
width = 0.4

# Plot grouped bars
plt.figure(figsize=(16, 7))

plt.bar(x - width/2, df["Males"], width, label="Male")
plt.bar(x + width/2, df["Females"], width, label="Female")

plt.xlabel("Country")
plt.ylabel("Percentage of Employees")
plt.title("Long Working Hours by Gender Across European Countries")

plt.xticks(x, df["Country"], rotation=90)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()