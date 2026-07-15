import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="ENA Metadata Dashboard", layout="wide")

st.title("🧬 ENA Metadata Dashboard")

conn = sqlite3.connect("database/ena.db")

df = pd.read_sql_query("SELECT * FROM samples", conn)

st.metric("Total Samples", len(df))

st.subheader("Sample Metadata")
st.dataframe(df)

st.subheader("Sequencing Platforms")
st.bar_chart(df["sequencing_platform"].value_counts())

st.subheader("Countries")
st.bar_chart(df["country"].value_counts())

st.subheader("Organisms")
st.bar_chart(df["organism"].value_counts())

conn.close()
