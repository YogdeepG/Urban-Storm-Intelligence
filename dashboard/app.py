
import streamlit as st
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Urban Storm Intelligence",
    page_icon="🌆",
    layout="wide"
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
GOLD_DIR = PROJECT_ROOT / "data" / "gold" / "nyc311"

# ==========================================
# LOAD GOLD DATASETS
# ==========================================

@st.cache_data
def load_data():
    borough = pd.read_csv(GOLD_DIR / "complaints_by_borough.csv")
    complaint = pd.read_csv(GOLD_DIR / "complaints_by_type.csv")
    monthly = pd.read_csv(GOLD_DIR / "monthly_complaints.csv")
    agency = pd.read_csv(GOLD_DIR / "complaints_by_agency.csv")
    resolution = pd.read_csv(GOLD_DIR / "average_resolution_time.csv")

    return borough, complaint, monthly, agency, resolution


borough, complaint, monthly, agency, resolution = load_data()

# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("🌆 Urban Storm Intelligence")
st.subheader("NYC 311 Public Service Complaint Analytics")

st.markdown(
    "An analytical dashboard for understanding "
    "urban complaints, service demand and resolution patterns."
)

st.divider()

# ==========================================
# KEY PERFORMANCE INDICATORS
# ==========================================

total_complaints = complaint["complaint_count"].sum()

top_borough = borough.iloc[0]["borough"]
top_complaint = complaint.iloc[0]["complaint_type"]

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Complaints",
    f"{total_complaints:,}"
)

col2.metric(
    "Top Borough",
    str(top_borough)
)

col3.metric(
    "Most Common Complaint",
    str(top_complaint)
)

st.divider()

# ==========================================
# COMPLAINTS BY BOROUGH
# ==========================================

st.header("1. Complaints by Borough")

st.bar_chart(
    borough.set_index("borough")["complaint_count"]
)

# ==========================================
# TOP COMPLAINT TYPES
# ==========================================

st.header("2. Top 10 Complaint Types")

top_types = complaint.head(10)

st.bar_chart(
    top_types.set_index("complaint_type")["complaint_count"]
)

# ==========================================
# MONTHLY COMPLAINT TRENDS
# ==========================================

st.header("3. Monthly Complaint Trends")

monthly = monthly.sort_values("month")

st.line_chart(
    monthly.set_index("month")["complaint_count"]
)

# ==========================================
# COMPLAINTS BY AGENCY
# ==========================================

st.header("4. Complaints by Agency")

st.bar_chart(
    agency.head(10).set_index("agency")["complaint_count"]
)

# ==========================================
# RESOLUTION TIME
# ==========================================

st.header("5. Average Resolution Time")

st.dataframe(
    resolution,
    use_container_width=True
)

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Urban Storm Intelligence | NYC 311 Data Engineering Project"
)


# ==========================================
# 6. WEATHER IMPACT ANALYSIS
# ==========================================

st.divider()

st.header("6. Weather Impact Analysis")

weather_impact = pd.read_csv(
    "data/gold/storm_impact_analysis.csv"
)

st.subheader("Monthly Complaints and Rainfall")

st.line_chart(
    weather_impact.set_index("month")[
        ["complaint_count", "total_rainfall"]
    ]
)

st.subheader("Monthly Complaints and Snowfall")

st.line_chart(
    weather_impact.set_index("month")[
        ["complaint_count", "average_snowfall"]
    ]
)

st.subheader("Monthly Temperature Trends")

st.line_chart(
    weather_impact.set_index("month")[
        ["average_max_temp", "average_min_temp"]
    ]
)

st.subheader("Weather Impact Data")

st.dataframe(
    weather_impact,
    use_container_width=True
)


# ==========================================
# 7. WEATHER AND COMPLAINT CORRELATION
# ==========================================

st.divider()

st.header("7. Weather and Complaint Correlation")

correlation = weather_impact[
    [
        "complaint_count",
        "total_rainfall",
        "average_snowfall",
        "average_max_temp"
    ]
].corr(method="pearson")

st.subheader("Correlation Matrix")

st.dataframe(
    correlation.round(3),
    use_container_width=True
)

st.caption(
    "Correlation values range from -1 to +1. "
    "Positive values indicate variables tend to increase together; "
    "negative values indicate they tend to move in opposite directions. "
    "These results are exploratory, based on only 9 matching months, "
    "and do not prove that weather causes complaints."
)
# Street Obstruction Analysis
st.header("8. Street Obstruction Analysis")

obstruction_dir = GOLD_DIR

obstruction_borough = pd.read_csv(
    obstruction_dir / "obstructions_by_borough.csv"
)

obstruction_types = pd.read_csv(
    obstruction_dir / "obstruction_types.csv"
)

st.subheader("Street Obstruction Complaints by Borough")
st.bar_chart(
    obstruction_borough.set_index("borough")["obstruction_complaints"]
)

st.subheader("Street Obstruction Complaint Types")
st.dataframe(obstruction_types, use_container_width=True)