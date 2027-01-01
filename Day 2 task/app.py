"""Simple web UI for the Day 2 task."""

import os
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

os.chdir(Path(__file__).parent)  # work in this script's folder

st.title("Student Data Dashboard")

# Clean the data
raw = pd.read_csv("students_raw.csv")
data = raw.copy()
data["name"] = data["name"].str.strip().str.title()
data = data.drop_duplicates()
data = data.dropna(subset=["marks"])
data = data[data["marks"].between(0, 100)].sort_values("id")

tab1, tab2, tab3 = st.tabs(["Data", "SQL", "Maths"])

with tab1:
    st.subheader(f"Raw data ({len(raw)} rows)")
    st.dataframe(raw, hide_index=True)
    st.subheader(f"Cleaned data ({len(data)} rows)")
    st.dataframe(data, hide_index=True)
    st.download_button("Download clean CSV", data.to_csv(index=False),
                       "students_clean.csv")

with tab2:
    db = sqlite3.connect(":memory:")
    data.to_sql("students", db, index=False)
    classes = pd.DataFrame({"class_id": [1, 2], "class_name": ["AI", "CS"]})
    classes.to_sql("classes", db, index=False)
    with open("queries.sql") as file:
        queries = [q.strip() for q in file.read().split(";") if q.strip()]
    number = st.selectbox("Choose a query", range(1, len(queries) + 1))
    query = queries[number - 1]
    st.code(query, language="sql")
    st.dataframe(pd.read_sql(query, db), hide_index=True)
    db.close()

with tab3:
    st.metric("Mean", f"{np.mean(data['marks']):.2f}")
    st.metric("Variance", f"{np.var(data['marks']):.2f}")
    st.write("Matrix multiplication")
    st.write(np.array([[1, 2], [3, 4]]) @ np.array([[5, 6], [7, 8]]))
