"""Clean Titanic data, store it in SQLite, train a model and serve one endpoint."""

import sqlite3
from pathlib import Path

import pandas as pd
from fastapi import FastAPI
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

FOLDER = Path(__file__).parent

# 1. Clean the data with pandas
raw = pd.read_csv(FOLDER / "titanic.csv")
print("Before:", len(raw), "rows,", raw["Age"].isna().sum(), "missing ages")

data = raw.drop_duplicates()
data.columns = data.columns.str.lower()
data["age"] = data["age"].fillna(data["age"].median())
data = data[["passengerid", "survived", "pclass", "sex", "age", "fare"]]

print("After:", len(data), "rows,", data["age"].isna().sum(), "missing ages")
data.to_csv(FOLDER / "titanic_clean.csv", index=False)

# 2. Load it into a database
db = sqlite3.connect(FOLDER / "titanic.db")
data.to_sql("passengers", db, index=False, if_exists="replace")
db.close()

# 3. Machine learning: train/test split and overfitting
X = data[["pclass", "age", "fare"]].assign(female=data["sex"] == "female")
y = data["survived"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

scores = {}
for name, depth in [("simple_tree", 3), ("unlimited_tree", None)]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)
    scores[name] = {
        "train_accuracy": round(model.score(X_train, y_train), 2),
        "test_accuracy": round(model.score(X_test, y_test), 2),
    }

# 4. One REST endpoint that returns JSON
app = FastAPI(title="Titanic Summary API")


@app.get("/summary")
def summary():
    db = sqlite3.connect(FOLDER / "titanic.db")
    db.row_factory = sqlite3.Row
    rows = db.execute("""
        SELECT pclass AS passenger_class,
               COUNT(*) AS passengers,
               SUM(survived) AS survivors,
               ROUND(AVG(survived) * 100, 1) AS survival_percent
        FROM passengers
        GROUP BY pclass
        ORDER BY pclass
    """).fetchall()
    db.close()
    return {"by_class": [dict(row) for row in rows], "model_scores": scores}
