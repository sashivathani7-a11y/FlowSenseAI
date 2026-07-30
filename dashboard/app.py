import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import plotly.express as px
from src.prediction.predict import predict_congestion

# ---------------- Page Config ----------------

st.set_page_config(
    page_title="FlowSenseAI",
    page_icon="🚦",
    layout="wide"
)

st.title("🚦 FlowSenseAI")
st.subheader("Smart Traffic Monitoring Dashboard")

# ---------------- Load Dataset ----------------

df = pd.read_csv("data/processed/traffic_data_cleaned.csv")

# ---------------- Sidebar Filters ----------------

st.sidebar.title("Traffic Filters")

weather_filter = st.sidebar.multiselect(
    "Select Weather",
    options=sorted(df["Weather"].unique()),
    default=sorted(df["Weather"].unique())
)

congestion_filter = st.sidebar.multiselect(
    "Select Congestion Level",
    options=sorted(df["Congestion_Level"].unique()),
    default=sorted(df["Congestion_Level"].unique())
)

filtered_df = df[
    (df["Weather"].isin(weather_filter)) &
    (df["Congestion_Level"].isin(congestion_filter))
]

# ---------------- Prediction ----------------

st.sidebar.markdown("---")
st.sidebar.header("🚦 Traffic Prediction")

sensor = st.sidebar.selectbox(
    "Sensor",
    sorted(df["Sensor_ID"].unique())
)

road = st.sidebar.selectbox(
    "Road",
    sorted(df["Road_ID"].unique())
)

traffic = st.sidebar.selectbox(
    "Traffic Scenario",
    sorted(df["Traffic_Scenario"].unique())
)

weather = st.sidebar.selectbox(
    "Weather",
    sorted(df["Weather"].unique())
)

vehicle = st.sidebar.slider(
    "Vehicle Count",
    min_value=0,
    max_value=100,
    value=50
)

speed = st.sidebar.slider(
    "Average Speed",
    min_value=0,
    max_value=120,
    value=50
)

delay = st.sidebar.slider(
    "Signal Delay",
    min_value=0,
    max_value=120,
    value=20
)

accident = st.sidebar.selectbox(
    "Accident",
    [0, 1]
)

prediction = None
confidence = None

if st.sidebar.button("Predict Congestion"):
    prediction, confidence = predict_congestion(
        sensor,
        road,
        traffic,
        weather,
        vehicle,
        speed,
        delay,
        accident
    )

# ---------------- KPIs ----------------

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", len(filtered_df))
col2.metric("Total Sensors", filtered_df["Sensor_ID"].nunique())
col3.metric("Average Speed", round(filtered_df["Average_Speed"].mean(), 1))
col4.metric("Average Vehicles", round(filtered_df["Vehicle_Count"].mean(), 1))

st.divider()

# ---------------- Prediction Result ----------------

if prediction is not None:

    st.subheader("🚦 AI Prediction")

    if prediction == "Low":
        st.success("🟢 Predicted Congestion: LOW")

    elif prediction == "Medium":
        st.warning("🟡 Predicted Congestion: MEDIUM")

    else:
        st.error("🔴 Predicted Congestion: HIGH")

st.divider()

# ---------------- Dataset ----------------

st.subheader("Traffic Dataset")

st.dataframe(filtered_df, use_container_width=True)

st.divider()

# ---------------- Charts ----------------

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered_df,
        x="Weather",
        color="Weather",
        title="Weather Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.histogram(
        filtered_df,
        x="Traffic_Scenario",
        color="Traffic_Scenario",
        title="Traffic Scenario Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

col1, col2 = st.columns(2)

with col1:

    fig = px.scatter(
        filtered_df,
        x="Vehicle_Count",
        y="Average_Speed",
        color="Congestion_Level",
        title="Vehicle Count vs Average Speed"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    fig = px.box(
        filtered_df,
        x="Congestion_Level",
        y="Signal_Delay",
        color="Congestion_Level",
        title="Signal Delay Analysis"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

fig = px.pie(
    filtered_df,
    names="Congestion_Level",
    title="Congestion Distribution"
)

st.plotly_chart(fig, use_container_width=True)