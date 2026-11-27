import streamlit as st

from streamlit_dashboard.utils.charts import plot_birth_decades, plot_sex_ratio
from streamlit_dashboard.utils.database import get_redis_client, load_data

st.set_page_config(page_title="Test Dashboard", layout="wide")

redis_client = get_redis_client()
data = load_data(redis_client)

st.title("Test Dashboard")

options = ["Sex Distribution", "Birth Decades"]
selection = st.pills("Charts to display", options, default=options, selection_mode="multi")

if len(selection) == 1:
  if selection[0] == "Sex Distribution":
    st.plotly_chart(plot_sex_ratio(data), use_container_width=True)
  elif selection[0] == "Birth Decades":
    st.plotly_chart(plot_birth_decades(data), use_container_width=True)
elif len(selection) == 2:
  col1, col2 = st.columns(2)
  with col1:
    st.plotly_chart(plot_sex_ratio(data), use_container_width=True)
  with col2:
    st.plotly_chart(plot_birth_decades(data), use_container_width=True)

on = st.toggle("Show data table")

if on:
  st.dataframe(data)
