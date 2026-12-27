
import streamlit as st
import pandas as pd
import plotly.express as px
import re

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Course Sales Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. PROFESSIONAL STYLING
# ==================================================

st.markdown("""
<style>

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

h1 {
    font-size: 2.3rem !important;
    font-weight: 750 !important;
}

h2, h3 {
    font-weight: 650 !important;
}

[data-testid="stMetric"] {
    background-color: rgba(128, 128, 128, 0.08);
    border: 1px solid rgba(128, 128, 128, 0.25);
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    font-size: 1.8rem;
    font-weight: 700;
}

[data-testid="stSidebar"] {
    border-right: 1px solid rgba(128, 128, 128, 0.2);
}

[data-testid="stPlotlyChart"] {
    border-radius: 12px;
}

div[data-testid="stDataFrame"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. LOAD DATA
# ==================================================

DATA_FILE = "data/processed/course_forecast_master.csv"


@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)


try:
    df = load_data()
except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()


# ==================================================
# 4. DATA PREPARATION
# ==================================================

required_columns = [
    "Course",
    "Historical_Sales_Total",
    "Historical_Recorded_Payment",
    "Forecast_Sales_3M",
    "Forecast_Recorded_Payment_3M"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns in dataset: {missing_columns}")
    st.stop()

numeric_columns = [
    "Historical_Sales_Total",
    "Historical_Recorded_Payment",
    "Forecast_Sales_3M",
    "Forecast_Recorded_Payment_3M"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Historical_Sales_Total"] = (
    df["Historical_Sales_Total"].fillna(0)
)

df["Historical_Recorded_Payment"] = (
    df["Historical_Recorded_Payment"].fillna(0)
)

forecast_df = df.dropna(
    subset=["Forecast_Sales_3M"]
).copy()

month_columns = sorted([
    col for col in df.columns
    if re.fullmatch(r"\d{4}-\d{2}", str(col))
])

for col in month_columns:
    df[col] = pd.to_numeric(
        df[col], errors="coerce"
    ).fillna(0)


# ==================================================
# 5. SIDEBAR
# ==================================================

st.sidebar.title("📊 Course Intelligence")

st.sidebar.caption("Sales & Forecast Analytics")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigate Dashboard",
    [
        "Overview",
        "Monthly Sales Trend",
        "Course Performance",
        "Sales Forecast",
        "Payment Forecast",
        "Recommendations",
        "Complete Dataset"
    ]
)

st.sidebar.divider()

course_list = ["All Courses"] + sorted(
    df["Course"].dropna().unique().tolist()
)

selected_course = st.sidebar.selectbox(
    "Filter by Course",
    course_list
)

if selected_course == "All Courses":
    filtered_df = df.copy()
else:
    filtered_df = df[
        df["Course"] == selected_course
    ].copy()


# ==================================================
# 6. HEADER
# ==================================================

st.title("📊 Course Sales Intelligence Dashboard")

st.caption(
    "Historical Course Performance | Monthly Sales Trend | "
    "Sales Forecast | Recorded Payment Forecast"
)

st.divider()


# ==================================================
# 7. BUSINESS OVERVIEW
# ==================================================

total_sales = int(df["Historical_Sales_Total"].sum())

total_courses = df["Course"].nunique()

forecast_courses = len(forecast_df)

forecast_sales = forecast_df[
    "Forecast_Sales_3M"
].sum()

forecast_payment = forecast_df[
    "Forecast_Recorded_Payment_3M"
].sum()

if page == "Overview":

    st.subheader("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Historical Sales Records",
        f"{total_sales:,}"
    )

    col2.metric(
        "Courses Analysed",
        f"{total_courses}"
    )

    col3.metric(
        "Forecasted Courses",
        f"{forecast_courses}"
    )

    col4.metric(
        "Top 5 Sales Forecast (3M)",
        f"{forecast_sales:.1f}"
    )

    st.caption(
        "Historical records cover Paid and Paid Partial registrations "
        "from May 2025 to November 2026. Forecast covers five courses "
        "for January–March 2027."
    )

    st.divider()

    st.subheader("Top 10 Courses")

    top_courses = filtered_df.sort_values(
        "Historical_Sales_Total",
        ascending=False
    ).head(10)

    fig = px.bar(
        top_courses,
        x="Course",
        y="Historical_Sales_Total",
        color="Historical_Sales_Total",
        text_auto=True,
        title="Top Courses by Historical Sales Records"
    )

    fig.update_layout(
        xaxis_title="Course",
        yaxis_title="Sales Records",
        xaxis_tickangle=-35
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top Recorded Payment Courses")

    payment_courses = filtered_df.sort_values(
        "Historical_Recorded_Payment",
        ascending=False
    ).head(10)

    fig2 = px.bar(
        payment_courses,
        x="Course",
        y="Historical_Recorded_Payment",
        color="Historical_Recorded_Payment",
        text_auto=True,
        title="Top Courses by Recorded Payment"
    )

    fig2.update_layout(
        xaxis_title="Course",
        yaxis_title="Recorded Payment (₹)",
        xaxis_tickangle=-35
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.info(
        "Profit analysis requires verified course-wise expense data, "
        "which is not currently available."
    )


# ==================================================
# 8. MONTHLY SALES TREND
# ==================================================

elif page == "Monthly Sales Trend":

    st.subheader("Monthly Sales Trend Analysis")

    if month_columns:

        monthly_data = (
            filtered_df[month_columns]
            .sum()
            .reset_index()
        )

        monthly_data.columns = [
            "Month",
            "Sales_Records"
        ]

        monthly_data["Month"] = pd.to_datetime(
            monthly_data["Month"],
            format="%Y-%m"
        )

        fig = px.line(
            monthly_data,
            x="Month",
            y="Sales_Records",
            markers=True,
            text="Sales_Records",
            title="Month-wise Historical Sales Trend"
        )

        fig.update_traces(
            line=dict(width=3),
            marker=dict(size=8)
        )

        fig.update_layout(
            xaxis_title="Month",
            yaxis_title="Sales Records",
            hovermode="x unified"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.dataframe(
            monthly_data,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.warning("Monthly sales data is unavailable.")


# ==================================================
# 9. COURSE PERFORMANCE
# ==================================================

elif page == "Course Performance":

    st.subheader("Historical Course Performance")

    top_courses = filtered_df.sort_values(
        "Historical_Sales_Total",
        ascending=False
    ).head(15)

    fig = px.bar(
        top_courses,
        x="Course",
        y="Historical_Sales_Total",
        color="Historical_Sales_Total",
        text_auto=True,
        title="Course-wise Historical Sales"
    )

    fig.update_layout(
        xaxis_title="Course",
        yaxis_title="Sales Records",
        xaxis_tickangle=-40
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Historical Recorded Payments")

    payment_courses = filtered_df.sort_values(
        "Historical_Recorded_Payment",
        ascending=False
    ).head(15)

    fig2 = px.bar(
        payment_courses,
        x="Course",
        y="Historical_Recorded_Payment",
        color="Historical_Recorded_Payment",
        text_auto=True,
        title="Course-wise Recorded Payments"
    )

    fig2.update_layout(
        xaxis_title="Course",
        yaxis_title="Recorded Payment (₹)",
        xaxis_tickangle=-40
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.caption(
        "Recorded payment is based on AMOUNT PAID grouped by "
        "registration month. It is not verified total cash collection."
    )


# ==================================================
# 10. SALES FORECAST
# ==================================================

elif page == "Sales Forecast":

    st.subheader("January – March 2027 Sales Forecast")

    if not forecast_df.empty:

        sales_forecast = forecast_df[
            ["Course", "Forecast_Sales_3M"]
        ].sort_values(
            "Forecast_Sales_3M",
            ascending=False
        )

        fig = px.bar(
            sales_forecast,
            x="Course",
            y="Forecast_Sales_3M",
            color="Forecast_Sales_3M",
            text_auto=".2f",
            title="Top 5 Course Sales Forecast"
        )

        fig.update_layout(
            xaxis_title="Course",
            yaxis_title="Forecast Sales Records",
            xaxis_tickangle=-35
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            sales_forecast,
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Combined 3-Month Forecast",
            f"{forecast_sales:.1f} registrations"
        )

    else:
        st.warning("Forecast data unavailable.")


# ==================================================
# 11. PAYMENT FORECAST
# ==================================================

elif page == "Payment Forecast":

    st.subheader("Course-wise Recorded Payment Forecast")

    if not forecast_df.empty:

        payment_forecast = forecast_df[
            ["Course", "Forecast_Recorded_Payment_3M"]
        ].sort_values(
            "Forecast_Recorded_Payment_3M",
            ascending=False
        )

        fig = px.bar(
            payment_forecast,
            x="Course",
            y="Forecast_Recorded_Payment_3M",
            color="Forecast_Recorded_Payment_3M",
            text_auto=".2s",
            title="January – March 2027 Payment Forecast"
        )

        fig.update_layout(
            xaxis_title="Course",
            yaxis_title="Forecast Amount (₹)",
            xaxis_tickangle=-35
        )

        st.plotly_chart(fig, use_container_width=True)

        st.metric(
            "Top 5 Recorded Payment Forecast",
            f"₹{forecast_payment:,.0f}"
        )

        st.caption(
            "This is a forecast of historical recorded initial/partial "
            "payments, not guaranteed future cash collections."
        )


# ==================================================
# 12. RECOMMENDATIONS
# ==================================================

elif page == "Recommendations":

    st.subheader("Courses to Consider Promoting")

    recommendations = forecast_df.sort_values(
        "Forecast_Sales_3M",
        ascending=False
    )

    st.dataframe(
        recommendations[
            [
                "Course",
                "Historical_Sales_Total",
                "Forecast_Sales_3M",
                "Forecast_Recorded_Payment_3M"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Candidates are ranked by forecast sales activity. "
        "These are not guaranteed marketing recommendations."
    )

    st.info(
        "Profit analysis is unavailable until verified course-wise "
        "cost and expense data is provided."
    )


# ==================================================
# 13. COMPLETE DATASET
# ==================================================

elif page == "Complete Dataset":

    st.subheader("Complete Course Dataset")

    st.write(
        f"Total Courses: {len(filtered_df)}"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=500
    )


# ==================================================
# 14. FOOTER
# ==================================================

st.divider()

st.caption(
    "Course Sales Intelligence Dashboard | "
    "Historical data: May 2025 – November 2026 | "
    "Forecast period: January – March 2027"
)
