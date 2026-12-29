
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="SmartCityX | Traffic Analytics",
    page_icon="🚦",
    layout="wide"
)

DATA_PATH = Path(__file__).parent / "data" / "traffic.csv"

st.markdown("""
<style>
.block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
[data-testid="stMetric"] {
    background: #f0f5ff;
    border: 1px solid #d8e4f5;
    padding: 16px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    required = {
        "date_time", "traffic_volume", "weather_main",
        "temp", "rain_1h", "snow_1h", "clouds_all"
    }
    missing = required.difference(df.columns)
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))

    df["date_time"] = pd.to_datetime(df["date_time"], errors="coerce")
    for col in ["traffic_volume", "temp", "rain_1h", "snow_1h", "clouds_all"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["date_time", "traffic_volume"]).copy()
    df["hour"] = df["date_time"].dt.hour
    df["day_of_week"] = df["date_time"].dt.day_name()
    df["date"] = df["date_time"].dt.date
    return df

st.title("🚦 SmartCityX")
st.caption("Traffic Analytics and Traffic Volume Analysis | Apache Spark Project")

if not DATA_PATH.exists():
    st.error(f"Dataset not found: {DATA_PATH}")
    st.info("Place traffic.csv inside the project's data folder.")
    st.stop()

try:
    df = load_data(str(DATA_PATH))
except Exception as exc:
    st.error(f"Could not load the dataset: {exc}")
    st.stop()

st.sidebar.title("Dashboard Controls")
st.sidebar.caption("Filter the traffic dataset")

weather_options = sorted(df["weather_main"].dropna().unique().tolist())
selected_weather = st.sidebar.multiselect(
    "Weather conditions",
    weather_options,
    default=weather_options
)

min_date = df["date_time"].min().date()
max_date = df["date_time"].max().date()

date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered = df[df["weather_main"].isin(selected_weather)].copy()

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[
        (filtered["date_time"].dt.date >= start_date) &
        (filtered["date_time"].dt.date <= end_date)
    ]

if filtered.empty:
    st.warning("No records match the selected filters. Change the filters to continue.")
    st.stop()

total_records = len(filtered)
average_traffic = filtered["traffic_volume"].mean()
maximum_traffic = filtered["traffic_volume"].max()
weather_count = filtered["weather_main"].nunique()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Traffic Records", f"{total_records:,}")
c2.metric("Average Traffic Volume", f"{average_traffic:,.1f}")
c3.metric("Maximum Traffic Volume", f"{maximum_traffic:,.0f}")
c4.metric("Weather Categories", f"{weather_count:,}")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Traffic Volume Over Time")
    trend = (
        filtered.set_index("date_time")["traffic_volume"]
        .resample("D").mean().reset_index()
        .dropna()
    )
    fig = px.line(
        trend,
        x="date_time",
        y="traffic_volume",
        labels={
            "date_time": "Date",
            "traffic_volume": "Average hourly traffic volume"
        },
        template="plotly_white"
    )
    fig.update_traces(line_color="#2675e8")
    fig.update_layout(margin=dict(l=10, r=10, t=20, b=10))
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Average Traffic by Weather")
    weather_summary = (
        filtered.groupby("weather_main", dropna=False)
        ["traffic_volume"].mean()
        .reset_index()
        .sort_values("traffic_volume", ascending=False)
    )
    fig = px.bar(
        weather_summary,
        x="weather_main",
        y="traffic_volume",
        color="weather_main",
        labels={
            "weather_main": "Weather",
            "traffic_volume": "Average traffic volume"
        },
        template="plotly_white"
    )
    fig.update_layout(
        showlegend=False,
        margin=dict(l=10, r=10, t=20, b=10)
    )
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)

with left:
    st.subheader("Rush-Hour Analysis")
    hourly = (
        filtered.groupby("hour")["traffic_volume"]
        .mean().reset_index()
    )
    fig = px.bar(
        hourly,
        x="hour",
        y="traffic_volume",
        labels={
            "hour": "Hour of day (0–23)",
            "traffic_volume": "Average traffic volume"
        },
        template="plotly_white"
    )
    fig.update_traces(marker_color="#13a89e")
    fig.update_layout(margin=dict(l=10, r=10, t=20, b=10))
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Traffic Volume Distribution")
    fig = px.histogram(
        filtered,
        x="traffic_volume",
        nbins=40,
        labels={"traffic_volume": "Traffic volume"},
        template="plotly_white"
    )
    fig.update_traces(marker_color="#8b5cf6")
    fig.update_layout(margin=dict(l=10, r=10, t=20, b=10))
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("Dataset Explorer")
st.write(f"Showing {min(100, len(filtered)):,} of {len(filtered):,} filtered records.")

st.dataframe(
    filtered[
        [
            "date_time", "traffic_volume", "weather_main",
            "temp", "rain_1h", "snow_1h", "clouds_all"
        ]
    ].head(100),
    use_container_width=True,
    hide_index=True
)

csv_bytes = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download filtered dataset",
    data=csv_bytes,
    file_name="smartcityx_filtered_traffic.csv",
    mime="text/csv"
)

st.caption(
    "SmartCityX | Historical dataset analysis. "
    "Charts reflect the selected records; they do not represent live traffic."
)
