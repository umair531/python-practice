"""Day 2: clean a CSV, run five SQL queries, and do basic maths."""
import os
from pathlib import Path
os.chdir(Path(__file__).parent)  # work in this script's folder
import sqlite3

import numpy as np
import pandas as pd

# 1. Clean the CSV
data = pd.read_csv("students_raw.csv")
data["name"] = data["name"].str.strip().str.title()  # fix spaces and capitals
data = data.drop_duplicates()                        # remove repeated rows
data = data.dropna(subset=["marks"])                 # remove missing marks
data = data[data["marks"].between(0, 100)]           # remove impossible marks
data = data.sort_values("id")                        # arrange by id
data.to_csv("students_clean.csv", index=False)
print("Cleaned data:")
print(data.to_string(index=False))

# 2. Run the five SQL queries
db = sqlite3.connect(":memory:")
data.to_sql("students", db, index=False)
classes = pd.DataFrame({"class_id": [1, 2], "class_name": ["AI", "CS"]})
classes.to_sql("classes", db, index=False)

with open("queries.sql") as file:
    queries = [q.strip() for q in file.read().split(";") if q.strip()]

for query in queries:
    print("\n" + query)
    print(pd.read_sql(query, db).to_string(index=False))
db.close()


# 3. Mean, variance and matrix multiplication
def mean(numbers):
    return sum(numbers) / len(numbers)


def variance(numbers):
    average = mean(numbers)
    return sum((x - average) ** 2 for x in numbers) / len(numbers)


def multiply(a, b):
    if len(a[0]) != len(b):
        raise ValueError("Columns of A must equal rows of B")
    result = []
    for row in a:
        new_row = []
        for column in zip(*b):  # zip(*b) gives the columns of b
            new_row.append(sum(x * y for x, y in zip(row, column)))
        result.append(new_row)
    return result


marks = data["marks"].tolist()
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

print(f"\nMean: {mean(marks):.2f} (NumPy: {np.mean(marks):.2f})")
print(f"Variance: {variance(marks):.2f} (NumPy: {np.var(marks):.2f})")
print("Matrix product:", multiply(A, B))
print("NumPy check:", (np.array(A) @ np.array(B)).tolist())
