"""Clean titanic.csv with pandas and load it into a SQLite database."""

import sqlite3
from pathlib import Path

import pandas as pd

FOLDER = Path(__file__).parent

data = pd.read_csv(FOLDER / "titanic.csv")
data = data.drop_duplicates()
data = data[["PassengerId", "Survived", "Pclass", "Sex", "Age", "Fare", "Embarked"]]
data.columns = data.columns.str.lower()
data["age"] = data["age"].fillna(data["age"].median())  # fill missing ages
data["embarked"] = data["embarked"].fillna(data["embarked"].mode()[0])

data.to_csv(FOLDER / "titanic_clean.csv", index=False)

db = sqlite3.connect(FOLDER / "titanic.db")
data.to_sql("passengers", db, index=False, if_exists="replace")
db.close()
print(f"Loaded {len(data)} clean rows into titanic.db")
