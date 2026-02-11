import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------------
# Page Configuration
# ----------------------------------
st.set_page_config(
    page_title="Analysis Report Dashboard",
    layout="wide"
)

st.title("📊 Analysis Report Dashboard")

# ----------------------------------
# Load Data
# ----------------------------------
@st.cache_data
def load_data():
    return pd.read_excel("8429483417-Analysis_Report.xlsx")

df = load_data()

# ----------------------------------
# Column Detection
# ----------------------------------
numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()

# ----------------------------------
# Sidebar Filters
# ----------------------------------
st.sidebar.header("Filters")

filtered_df = df.copy()

if categorical_cols:
    filter_col = st.sidebar.selectbox(
        "Filter by Column",
        options=["None"] + categorical_cols
    )

    if filter_col != "None":
        filter_val = st.sidebar.multiselect(
            f"Select {filter_col}",
            options=df[filter_col].unique(),
            default=df[filter_col].unique()
        )
        filtered_df = filtered_df[filtered_df[filter_col].isin(filter_val)]

# ----------------------------------
# KPI Section
# ----------------------------------
st.subheader("Key Metrics")

if numeric_cols:
    kpi_cols = st.columns(min(4, len(numeric_cols)))

    for i, col in enumerate(numeric_cols[:4]):
        kpi_cols[i].metric(
            label=col,
            value=f"{filtered_df[col].sum():,.2f}"
        )
else:
    st.info("No numeric columns found for KPI metrics.")

# ----------------------------------
# Charts Section
# ----------------------------------
st.subheader("Visual Analysis")

if numeric_cols and categorical_cols:
    col1, col2 = st.columns(2)

    with col1:
        x_col = st.selectbox("Category (X-axis)", categorical_cols)
        y_col = st.selectbox("Metric (Y-axis)", numeric_cols)

        fig1 = px.bar(
            filtered_df,
            x=x_col,
            y=y_col,
            color=x_col,
            title=f"{y_col} by {x_col}"
        )

        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = px.box(
            filtered_df,
            y=y_col,
            title=f"Distribution of {y_col}"
        )
        st.plotly_chart(fig2, use_container_width=True)

elif numeric_cols:
    y_col = st.selectbox("Select Numeric Column", numeric_cols)

    fig = px.histogram(
        filtered_df,
        x=y_col,
        nbins=20,
        title=f"Distribution of {y_col}"
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------
# Data Table
# ----------------------------------
with st.expander("📄 View Data"):
    st.dataframe(filtered_df)

# ----------------------------------
# Footer
# ----------------------------------
st.markdown("---")
st.caption("Analysis Report Dashboard | Built with Streamlit & Plotly")
