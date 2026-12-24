
import streamlit as st
import pandas as pd
import statistics
import plotly.express as px

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Groww Analytics Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PROFESSIONAL RESPONSIVE CSS
# ==========================================

st.markdown("""
<style>

/* Main theme */
:root {
    --primary: #00b386;
    --primary-dark: #008f6b;
    --background: #f5f8f7;
    --white: #ffffff;
    --text: #172b35;
    --muted: #718096;
}

.stApp {
    background-color: var(--background);
    color: var(--text);
    font-family: Arial, sans-serif;
}

/* Main layout */
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 1rem;
    max-width: 1500px;
    margin-top:5%;
}

/* Header */
.main-heading {
    font-size: clamp(23px, 3vw, 34px);
    font-weight: 800;
    color: #172b35;
}

.sub-heading {
    font-size: 14px;
    color: #718096;
    margin-top: 5px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #102c27;
}

section[data-testid="stSidebar"] * {
    color: #ffffff;
}

section[data-testid="stSidebar"] .stRadio label {
    color: #ffffff !important;
}

/* KPI Cards */
div[data-testid="stMetric"] {
    background: #ffffff;
    padding: 20px 16px;
    border: 1px solid #e5eeea;
    border-radius: 14px;
    box-shadow: 0 4px 14px rgba(0, 70, 50, 0.05);
    min-height: 115px;
}

div[data-testid="stMetricLabel"] {
    color: #718096;
    font-weight: 600;
    font-size: 13px;
}

div[data-testid="stMetricValue"] {
    color: #008f6b;
    font-size: clamp(20px, 2.3vw, 28px);
    font-weight: 800;
}

div[data-testid="stMetricDelta"] {
    font-size: 12px;
}

/* Section headings */
.section-title {
    font-size: 21px;
    font-weight: 750;
    color: #172b35;
    margin-top: 2% !important;
    margin-bottom: 14px;
}

/* Cards */
.custom-card {
    background: white;
    border: 1px solid #e5eeea;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 4px 14px rgba(0,70,50,0.04);
    margin-bottom: 12px;
}

.card-label {
    color: #718096;
    font-size: 13px;
}

.card-value {
    color: #008f6b;
    font-size: 24px;
    font-weight: 800;
    margin-top: 8px;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    background: #00b386;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    min-height: 40px;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #008f6b;
    color: white;
    border: none;
}

/* Inputs */
.stTextInput input {
    border-radius: 9px;
    border: 1px solid #dce7e2;
}

/* Select */
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

/* Tables */
div[data-testid="stDataFrame"] {
    border: 1px solid #e5eeea;
    border-radius: 12px;
    overflow: hidden;
}

/* Alerts */
.stAlert {
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #e1ebe6;
}

/* Footer */
.footer {
    text-align: center;
    color: #84948e;
    padding: 18px 5px;
    font-size: 12px;
}

/* Mobile and tablet */
@media screen and (max-width: 768px) {

    .block-container {
        padding: 1rem 0.8rem;
    }

    .main-heading {
        font-size: 24px;
    }

    .section-title {
        font-size: 18px;
    }

    div[data-testid="stMetric"] {
        padding: 13px 10px;
        min-height: 95px;
    }

    div[data-testid="stMetricValue"] {
        font-size: 20px;
    }

    .custom-card {
        padding: 14px;
    }

    .card-value {
        font-size: 20px;
    }

}

/* Small mobile */
@media screen and (max-width: 480px) {

    .block-container {
        padding: 0.8rem 0.5rem;
    }

    div[data-testid="stMetric"] {
        padding: 11px 8px;
    }

    div[data-testid="stMetricLabel"] {
        font-size: 11px;
    }

    div[data-testid="stMetricValue"] {
        font-size: 17px;
    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================
# DATASET
# ==========================================

data = {
    "Name": ["divesh", "krish", "brijesh", "het", "hetvi", "nimesh"],
    "Qty": [10, 2, 15, 35, 17, 18],
    "price": [1500, 12500, 35500, 17500, 18500, 17800]
}

df = pd.DataFrame(data)

# ==========================================
# STATISTICS
# ==========================================

total = df["price"].sum()
max_exp = df["price"].max()
min_exp = df["price"].min()
avg_exp = df["price"].mean()
total_count = df["Name"].count()
total_qty = df["Qty"].sum()

median_exp = statistics.median(df["price"])
mode_exp = statistics.mode(df["price"])
deviation_exp = statistics.stdev(df["price"])


# ==========================================
# PLOTLY THEME
# ==========================================

chart_layout = dict(
    template="plotly_white",
    paper_bgcolor="#ffffff",
    plot_bgcolor="#ffffff",
    font=dict(
        family="Arial",
        color="#172b35"
    ),
    margin=dict(l=20, r=20, t=55, b=25),
    height=350
)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("""
    <h1 style="color:#00d09c;font-size:30px;">
        📈 GROWW
    </h1>
    <p style="color:#b8d1c9;font-size:12px;">
        FINANCIAL ANALYTICS PLATFORM
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📊 Analytics",
            "👥 Customers",
            "📈 Statistics",
            "ℹ️ About"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### SETTINGS")

    show_details = st.toggle(
        "Show detailed analysis",
        value=True
    )

    st.caption("Version 1.0.0")
    st.caption("© 2026 Groww Analytics")


# ==========================================
# TOP HEADER
# ==========================================

header1, header2 = st.columns([4, 1])

with header1:
    st.markdown(
        '<div class="main-heading">Groww Dashboard 🚀</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-heading">Financial performance and business insights</div>',
        unsafe_allow_html=True
    )

with header2:
    st.markdown(
        "<div style='text-align:right;color:#00a878;font-weight:700;'>🟢 ACTIVE</div>",
        unsafe_allow_html=True
    )

st.write("")

# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "🏠 Dashboard":

    st.markdown(
        '<div class="section-title">📌 Key Performance Indicators</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Total Revenue",
            f"₹{total:,.0f}",
            "+10%"
        )

    with c2:
        st.metric(
            "Maximum Price",
            f"₹{max_exp:,.0f}"
        )

    with c3:
        st.metric(
            "Minimum Price",
            f"₹{min_exp:,.0f}"
        )

    with c4:
        st.metric(
            "Total Customers",
            total_count
        )

    st.divider()

    # Revenue charts

    st.markdown(
        '<div class="section-title">📊 Revenue Analysis</div>',
        unsafe_allow_html=True
    )

    chart1, chart2 = st.columns([1.5, 1])

    with chart1:

        bar_fig = px.bar(
            df,
            x="Name",
            y="price",
            color_discrete_sequence=["#00b386"],
            text="price",
            title="Customer-wise Revenue"
        )

        bar_fig.update_traces(
            texttemplate="₹%{text:,.0f}",
            textposition="outside",
            marker_line_width=0
        )

        bar_fig.update_layout(
            **chart_layout,
            showlegend=False,
            xaxis_title="Customer",
            yaxis_title="Revenue (₹)"
        )

        st.plotly_chart(
            bar_fig,
            use_container_width=True
        )

    with chart2:

        pie_fig = px.pie(
            df,
            names="Name",
            values="price",
            hole=0.55,
            title="Revenue Distribution",
            color_discrete_sequence=px.colors.sequential.Teal
        )

        pie_fig.update_traces(
            textinfo="percent+label"
        )

        pie_fig.update_layout(
            **chart_layout
        )

        st.plotly_chart(
            pie_fig,
            use_container_width=True
        )

    # Revenue summary

    st.divider()

    st.markdown("### 💰 Revenue Summary")

    s1, s2, s3 = st.columns(3)

    with s1:
        st.metric("Average Revenue", f"₹{avg_exp:,.2f}")

    with s2:
        st.metric("Total Quantity", total_qty)

    with s3:
        st.metric("Total Sales Records", total_count)

    # Data table

    st.divider()

    st.markdown("### 📋 Recent Customer Records")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# ANALYTICS PAGE
# ==========================================

elif page == "📊 Analytics":

    st.title("📊 Business Analytics")

    a1, a2, a3 = st.columns(3)

    a1.metric("Total Revenue", f"₹{total:,.0f}")
    a2.metric("Average Revenue", f"₹{avg_exp:,.2f}")
    a3.metric("Total Quantity", total_qty)

    st.divider()

    st.subheader("Customer Revenue Trend")

    line_fig = px.line(
        df,
        x="Name",
        y="price",
        markers=True,
        title="Revenue Trend",
        color_discrete_sequence=["#00b386"]
    )

    line_fig.update_layout(**chart_layout)

    st.plotly_chart(
        line_fig,
        use_container_width=True
    )

    st.subheader("Quantity Analysis")

    qty_fig = px.bar(
        df,
        x="Name",
        y="Qty",
        color_discrete_sequence=["#00b386"],
        title="Customer-wise Quantity"
    )

    qty_fig.update_layout(**chart_layout)

    st.plotly_chart(
        qty_fig,
        use_container_width=True
    )


# ==========================================
# CUSTOMERS PAGE
# ==========================================

elif page == "👥 Customers":

    st.title("👥 Customer Management")

    search = st.text_input(
        "🔍 Search Customer",
        placeholder="Enter customer name..."
    )

    filtered_df = df[
        df["Name"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

    st.caption(f"Total records found: {len(filtered_df)}")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇️ Download Customer CSV",
        data=df.to_csv(index=False),
        file_name="groww_customers.csv",
        mime="text/csv",
        use_container_width=True
    )


# ==========================================
# STATISTICS PAGE
# ==========================================

elif page == "📈 Statistics":

    st.title("📈 Statistical Analysis")

    c1, c2, c3 = st.columns(3)

    c1.metric("Mean", f"₹{avg_exp:,.2f}")
    c2.metric("Median", f"₹{median_exp:,.2f}")
    c3.metric("Mode", f"₹{mode_exp:,.2f}")

    c4, c5 = st.columns(2)

    c4.metric(
        "Standard Deviation",
        f"₹{deviation_exp:,.2f}"
    )

    c5.metric(
        "Total Revenue",
        f"₹{total:,.0f}"
    )

    st.divider()

    st.subheader("Descriptive Statistics")

    st.dataframe(
        df["price"].describe().to_frame(),
        use_container_width=True
    )

    if show_details:

        st.info("""
        MEAN: Average of all values.

        MEDIAN: Middle value of sorted data.

        MODE: Most frequently occurring value.

        STANDARD DEVIATION: Measures how far
        data values spread from the mean.
        """)


# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "ℹ️ About":

    st.title("ℹ️ About Groww Analytics")

    st.markdown("""
    ### Groww Analytics Platform 🚀

    A professional business analytics dashboard
    developed using Python and Streamlit.

    **Technology Stack**

    - Python
    - Streamlit
    - Pandas
    - Statistics
    - Plotly Express

    **Features**

    - KPI Cards
    - Interactive Visualizations
    - Customer Management
    - Statistical Analysis
    - CSV Export
    - Responsive Design
    - Sidebar Navigation
    """)

    st.success("Dashboard developed successfully!")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    <b style="color:#00a878;">GROWW ANALYTICS</b><br>
    © 2026 All Rights Reserved |
    Built with Python, Streamlit & Plotly 🚀
</div>
""", unsafe_allow_html=True)
