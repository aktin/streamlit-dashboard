import streamlit as st

from streamlit_dashboard.utils.charts import plot_birth_decades, plot_sex_ratio
from streamlit_dashboard.utils.database import get_redis_client, load_data

st.set_page_config(page_title="Test Dashboard", layout="wide")

redis_client = get_redis_client()
data = load_data(redis_client)
plots = {"Sex Distribution": plot_sex_ratio, "Birth Decades": plot_birth_decades}

st.title("Test Dashboard")

options = plots.keys()
selection = st.pills("Charts to display", options, default=options, selection_mode="multi")

cols = st.columns(len(selection))
for i in range(len(selection)):
  with cols[i]:
    plot_name = str(selection[i])
    st.plotly_chart(plots[plot_name](data), use_container_width=True)

on = st.toggle("Show data table")

if on:
  st.dataframe(data)
