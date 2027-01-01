"""One endpoint that returns a survival summary using SQL."""

import sqlite3
from pathlib import Path

from fastapi import FastAPI

DATABASE = Path(__file__).parent / "titanic.db"
app = FastAPI(title="Titanic Summary API")


@app.get("/summary")
def summary():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row  # lets us read columns by name
    rows = db.execute("""
        SELECT pclass AS passenger_class,
               COUNT(*) AS passengers,
               SUM(survived) AS survivors,
               ROUND(AVG(survived) * 100, 1) AS survival_percent,
               ROUND(AVG(fare), 2) AS average_fare
        FROM passengers
        GROUP BY pclass
        ORDER BY pclass
    """).fetchall()
    db.close()
    return [dict(row) for row in rows]
