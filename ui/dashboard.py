import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Chess Insight Engine", layout="wide")
st.title("♟️ Chess Insight Engine (L3 Project)")

user = st.text_input("Enter Chess.com Username", "hikaru")

if st.button("Run Analytics"):
    with st.spinner("Parsing game archives..."):
        res = requests.get(f"http://127.0.0.1:8000/analyze/{user}").json()
        
        if "error" in res:
            st.error("User not found.")
        else:
            col1, col2 = st.columns(2)
            col1.metric("Avg Move Time", f"{res['avg_move_time']:.2f}s")
            col2.metric("Panic Moves (<2s)", res['time_pressure_moves'])
            st.write("Project Logic: Analyzing the 'Panic Moves' shows how the player performs under time pressure—a metric Chess.com doesn't show directly.")