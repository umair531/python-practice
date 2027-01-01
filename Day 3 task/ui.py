"""Web page that sends study hours to the API and shows the result."""

import requests
import streamlit as st

st.title("Pass or Fail Predictor")
hours = st.slider("Study hours", 0.0, 24.0, 5.0, 0.5)

if st.button("Predict"):
    try:
        reply = requests.post("http://127.0.0.1:8000/predict",
                              json={"hours": hours}, timeout=5)
        reply.raise_for_status()
        result = reply.json()["result"]
        if result == "Pass":
            st.success("Prediction: Pass")
        else:
            st.error("Prediction: Fail")
    except requests.RequestException:
        st.warning("The API is not running. Start it first.")
