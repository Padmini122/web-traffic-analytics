import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from datetime import datetime, date
from data_loader import load_and_clean_data
from analytics import calculate_metrics

# ========== PAGE CONFIG ==========
st.set_page_config(
    page_title="Web Traffic Analytics",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========== CUSTOM DARK GLASS CSS ==========
st.markdown("""
    <style>
    /* Dark gradient background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #ffffff;
    }
    
    /* Glassmorphism card effect for metrics */
    div[data-testid="stMetric"] {
        background: rgba(255,255,255,0.08);
        backdrop-filter: blur(12px);
        border-radius: 24px;
        padding: 20px;
        border: 1px solid rgba(255,255,255,0.2);
        box-shadow: 0 8px 32px rgba(0,0,0,0.2);
        transition: transform 0.3s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-5px);
        border-color: rgba(0,255,255,0.5);
        box-shadow: 0 12px 40px rgba(0,255,255,0.2);
    }
    
    /* Metric labels and values */
    div[data-testid="stMetric"] label {
        color: #a0c0ff !important;
        font-weight: 500;
    }
    div[data-testid="stMetric"] .stMetricValue {
        color: #ffffff !important;
        font-size: 2rem !important;
        font-weight: bold;
    }
    
    /* Headers with neon glow */
    h1, h2, h3 {
        color: #ffffff;
        font-weight: 600;
        text-shadow: 0 0 5px rgba(0,255,255,0.5);
        letter-spacing: 1px;
    }
    
    /* Sidebar dark glass */
    section[data-testid="stSidebar"] {
        background: rgba(15, 12, 41, 0.7);
        backdrop-filter: blur(16px);
        border-right: 1px solid rgba(0,255,255,0.2);
    }
    
    /* Sidebar text */
    section[data-testid="stSidebar"] .stMarkdown, 
    section[data-testid="stSidebar"] label {
        color: #e0e0ff;
    }
    
    /* Date input styling */
    .stDateInput input {
        background: rgba(255,255,255,0.1);
        color: white;
        border: 1px solid rgba(0,255,255,0.3);
        border-radius: 12px;
    }
    
    /* Dataframe */
    .dataframe {
        background: rgba(0,0,0,0.4);
        border-radius: 16px;
        color: white;
    }
    
    /* Info/warning boxes */
    .stAlert {
        background: rgba(0,0,0,0.6);
        border-left: 4px solid #00ffff;
        border-radius: 12px;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(255,255,255,0.05);
        border-radius: 12px;
        color: #00ffff;
    }
    </style>
""", unsafe_allow_html=True)

# ========== LOAD DATA ==========
@st.cache_data
def get_data():
    df = load_and_clean_data()
    return df

df = get_data()

# ========== SIDEBAR FILTERS ==========
st.sidebar.header("🔍 Filter Data")
min_date = df['timestamp'].min().date()
max_date = df['timestamp'].max().date()

# Show available date range in sidebar
st.sidebar.info(f"📅 Data available from {min_date} to {max_date}")

# Date input - always returns a tuple if range=True
date_range = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Handle single date or tuple safely
if isinstance(date_range, (pd.Timestamp, datetime, date, str)):
    # Single date selected
    start_date = pd.to_datetime(date_range).date()
    end_date = start_date
else:
    # Tuple of two dates (default)
    try:
        start_date, end_date = date_range[0], date_range[1]
    except:
        start_date, end_date = min_date, max_date

# Filter data
mask = (df['timestamp'].dt.date >= start_date) & (df['timestamp'].dt.date <= end_date)
filtered_df = df[mask]

if filtered_df.empty:
    st.warning("⚠️ No data for the selected date range. Please choose a different range.")
    st.stop()

# ========== RECALCULATE METRICS ==========
metrics = calculate_metrics(filtered_df)

# ========== METRICS ROW (safe from NaN) ==========
st.title("✨ Web Traffic Analytics Dashboard")
st.markdown("---")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sessions", metrics['total_sessions'])
col2.metric("Bounce Rate", f"{metrics['bounce_rate']:.1%}")

# Safe handling of mean session duration
mean_duration = metrics['session_duration'].get('mean', np.nan)
if pd.isna(mean_duration):
    mean_duration_display = "No data"
else:
    mean_duration_display = f"{mean_duration:.1f} sec"
col3.metric("Avg Session Duration", mean_duration_display)

st.markdown("---")

# ========== PAGE VIEWS BAR CHART ==========
st.subheader("📈 Page Views")
if metrics['page_views']:
    page_view_df = pd.DataFrame(metrics['page_views'].items(), columns=['Page', 'Views'])
    fig1 = px.bar(page_view_df, x='Page', y='Views', 
                  title="Page Views per Page",
                  color='Views', color_continuous_scale='Viridis',
                  text='Views')
    fig1.update_traces(textposition='outside', marker_line_width=1, marker_line_color='cyan')
    fig1.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        title_font_color='cyan',
        xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
        yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
    )
    st.plotly_chart(fig1, width='stretch')  # <-- fixed
else:
    st.info("No page view data for selected filters.")

# ========== TOP USER JOURNEYS ==========
st.subheader("🧭 Most Common User Journeys")
if metrics['journeys']:
    journey_strings = [' → '.join(j) for j in metrics['journeys'].values()]
    journey_counts = pd.Series(journey_strings).value_counts().head(10)
    st.bar_chart(journey_counts)  # bar_chart doesn't use use_container_width
else:
    st.info("No journey data available.")

# ========== DROP-OFF / EXIT PAGES ==========
st.subheader("🚪 Top Exit Pages (Drop-offs)")
if metrics['drop_offs']:
    drop_df = pd.DataFrame(metrics['drop_offs'].items(), columns=['Exit Page', 'Count'])
    drop_df = drop_df.sort_values('Count', ascending=False)
    fig2 = px.bar(drop_df, x='Exit Page', y='Count', 
                  title="Where users leave the site",
                  color='Count', color_continuous_scale='Inferno')
    fig2.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        title_font_color='cyan',
        xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
        yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
    )
    st.plotly_chart(fig2, width='stretch')  # <-- fixed
else:
    st.info("No exit data for selected filters.")

# ========== RAW DATA EXPANDER ==========
with st.expander("📄 View Raw Data (filtered)"):
    st.dataframe(filtered_df, width='stretch')  # <-- fixed (replaces use_container_width)

# ========== FOOTER NOTE ==========
st.markdown("---")
st.markdown("💡 **Pro tip:** High bounce rate? Improve landing pages. Frequent exit at `/cart`? Simplify checkout. Dark magic at work ✨")