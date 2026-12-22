import pandas as pd
import numpy as np

data = {
    "Name": ["A", "B", "C", "C", "D"],
    "Age": [20, 21, np.nan, np.nan, 23],
    "Marks": [80, 90, 70, 70, 85]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

df = df.drop_duplicates()
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Age"] = df["Age"].astype(int)

print("\nFiltered Data:")
print(df[df["Marks"] > 80])

print("\nSorted Data:")
print(df.sort_values("Marks"))

print("\nGrouped Data:")
print(df.groupby("Age")["Marks"].mean())

arr = np.array([10, 20, 30, 40])

print("\nNumPy Result:")
print(arr * 2)

print("\nPython Loop Result:")
for i in arr:
    print(i * 2, end=" ")
