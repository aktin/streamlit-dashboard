import pandas as pd
import plotly.express as px
from plotly.graph_objs import Figure


def plot_sex_ratio(data: pd.DataFrame) -> Figure:
  sex_labels = {
    "M": "Male",
    "F": "Female",
    "X": "Unknown",
  }

  sex_counts = data["sex"].map(sex_labels).fillna("Unknown").value_counts().reindex(["Male", "Female", "Unknown"], fill_value=0).reset_index()

  sex_counts.columns = ["Sex", "Count"]

  fig = px.pie(
    sex_counts,
    names="Sex",
    values="Count",
    title="Sex Distribution of Patients",
    color="Sex",
    color_discrete_map={
      "Male": "#4285F4",
      "Female": "#E75480",
      "Unknown": "#A0A0A0",
    },
  )

  fig.update_traces(
    textposition="inside",
    textinfo="label+percent+value",
    hovertemplate="%{label}<br>Patients: %{value}<br>Percentage: %{percent}<extra></extra>",
  )
  return fig


def plot_birth_decades(data: pd.DataFrame) -> Figure:
  birth_dates = pd.to_datetime(data["birthdate"], errors="coerce")
  birth_years = birth_dates.map(lambda x: x.year if pd.notna(x) else pd.NA)
  decades = birth_years.floordiv(10).mul(10)
  decade_counts = decades.value_counts().sort_index()
  decade_counts.index = [f"{d}s" for d in decade_counts.index]

  fig = px.bar(
    x=decade_counts.index, y=decade_counts.values, labels={"x": "Birth decade", "y": "Number of patients"}, title="Number of Patients by Birth Decade"
  )

  fig.update_layout(xaxis_title="Birth decade", yaxis_title="Number of patients")
  return fig
