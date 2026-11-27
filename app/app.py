import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
# -------------------------
# Page Configuration
# -------------------------

st.set_page_config(
    page_title="Bike Sharing Analysis",
    page_icon="🚲",
    layout="wide"
)

# -------------------------
# Load Dataset
# -------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "hour.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df['dteday'] = pd.to_datetime(df['dteday'])

    df['season'] = df['season'].map({
        1: 'Spring',
        2: 'Summer',
        3: 'Fall',
        4: 'Winter'
    })

    df['weathersit'] = df['weathersit'].map({
        1: 'Clear',
        2: 'Mist',
        3: 'Light Rain/Snow',
        4: 'Heavy Rain/Snow'
    })

    return df


df = load_data()

# -------------------------
# Sidebar Filters
# -------------------------

st.sidebar.title("Dashboard Filters")

years = st.sidebar.multiselect(
    "Year",
    options=sorted(df['yr'].unique()),
    default=sorted(df['yr'].unique()),
    format_func=lambda x: str(2011 + x)
)

seasons = st.sidebar.multiselect(
    "Season",
    options=df['season'].unique(),
    default=df['season'].unique()
)

weather = st.sidebar.multiselect(
    "Weather",
    options=df['weathersit'].unique(),
    default=df['weathersit'].unique()
)

filtered_df = df[
    (df['yr'].isin(years)) &
    (df['season'].isin(seasons)) &
    (df['weathersit'].isin(weather))
]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# -------------------------
# Dashboard Header
# -------------------------

st.title("🚲 Bike Sharing Analysis Dashboard")

st.markdown(
    """
    Explore bike rental patterns and investigate how time,
    weather, and working days influence rental demand.
    """
)

st.divider()

# -------------------------
# Key Metrics
# -------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Rentals",
    f"{filtered_df['cnt'].sum():,}"
)

col2.metric(
    "Average Hourly Rentals",
    f"{filtered_df['cnt'].mean():.1f}"
)

col3.metric(
    "Registered Rentals",
    f"{filtered_df['registered'].sum():,}"
)

col4.metric(
    "Casual Rentals",
    f"{filtered_df['casual'].sum():,}"
)

st.divider()

# -------------------------
# Rental Trends Over Time
# -------------------------

st.subheader("Rental Trends Over Time")

daily_rentals = (
    filtered_df.groupby('dteday')['cnt']
    .sum()
    .reset_index()
)

fig = px.line(
    daily_rentals,
    x='dteday',
    y='cnt',
    title="Daily Bike Rental Demand",
    labels={
        'dteday': 'Date',
        'cnt': 'Total Rentals'
    }
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------
# Hourly Demand
# -------------------------

st.subheader("Hourly Rental Patterns")

hourly_rentals = (
    filtered_df.groupby('hr')['cnt']
    .mean()
    .reset_index()
)

fig = px.line(
    hourly_rentals,
    x='hr',
    y='cnt',
    markers=True,
    title="Average Rentals by Hour",
    labels={
        'hr': 'Hour of Day',
        'cnt': 'Average Rentals'
    }
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------
# Working vs Non-working Days
# -------------------------

st.subheader("Working Days vs Non-working Days")

working_rentals = (
    filtered_df.groupby(['hr', 'workingday'])['cnt']
    .mean()
    .reset_index()
)

working_rentals['workingday'] = working_rentals['workingday'].map({
    0: 'Non-working Day',
    1: 'Working Day'
})

fig = px.line(
    working_rentals,
    x='hr',
    y='cnt',
    color='workingday',
    markers=True,
    title="Hourly Demand: Working vs Non-working Days",
    labels={
        'hr': 'Hour',
        'cnt': 'Average Rentals',
        'workingday': 'Day Type'
    }
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------
# Weather Analysis
# -------------------------

st.subheader("Weather and Rental Demand")

weather_rentals = (
    filtered_df.groupby('weathersit')['cnt']
    .mean()
    .reset_index()
)

fig = px.bar(
    weather_rentals,
    x='weathersit',
    y='cnt',
    title="Average Rentals by Weather Condition",
    labels={
        'weathersit': 'Weather Condition',
        'cnt': 'Average Rentals'
    }
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------
# User Type Analysis
# -------------------------

st.subheader("Casual vs Registered Users")

user_rentals = filtered_df[['casual', 'registered']].sum()

user_rentals = user_rentals.reset_index()
user_rentals.columns = ['User Type', 'Rentals']

fig = px.pie(
    user_rentals,
    names='User Type',
    values='Rentals',
    title="Distribution of Rental Users",
    hole=0.4
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------
# Footer
# -------------------------

st.divider()

st.caption(
    "Bike Sharing Dataset | Data Exploration and Visualization Project"
)