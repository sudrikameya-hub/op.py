"""
📊 Streamlit Data Analysis App
------------------------------
This app automatically analyzes your dataset:
✅ Upload CSV or use sample data
✅ View summary statistics
✅ Explore distributions & correlations
✅ Visualize numeric and categorical columns
✅ Download processed data
"""

import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import altair as alt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Data Analysis Dashboard", page_icon="📊", layout="wide")
st.title("📊 Streamlit Data Analysis App")
st.caption("Upload your CSV or use sample data for automatic exploration and insights.")

# ---------------- SIDEBAR ----------------
st.sidebar.header("⚙️ Controls")

data_mode = st.sidebar.radio("Select Data Source", ["Upload CSV", "Use Sample Data"])

if data_mode == "Upload CSV":
    uploaded_file = st.sidebar.file_uploader("Upload your CSV file", type=["csv"])
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
    else:
        st.warning("Please upload a CSV file to continue.")
        st.stop()
else:
    # Sample data
    np.random.seed(42)
    df = pd.DataFrame({
        "Age": np.random.randint(18, 70, 150),
        "Salary": np.random.randint(30000, 120000, 150),
        "Experience": np.random.randint(1, 20, 150),
        "Department": np.random.choice(["HR", "Finance", "IT", "Sales"], 150),
        "Gender": np.random.choice(["Male", "Female"], 150)
    })

# ---------------- BASIC INFO ----------------
st.subheader("📋 Dataset Overview")
st.write("Here’s a snapshot of your dataset:")
st.dataframe(df.head(10), use_container_width=True)

col1, col2, col3 = st.columns(3)
col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])
col3.metric("Missing Values", df.isna().sum().sum())

# ---------------- SUMMARY ----------------
st.subheader("📊 Summary Statistics")
st.dataframe(df.describe(include='all'), use_container_width=True)

# ---------------- CORRELATION ----------------
st.subheader("📈 Correlation Heatmap (Numeric Columns Only)")
num_cols = df.select_dtypes(include=np.number).columns.tolist()

if len(num_cols) >= 2:
    corr = df[num_cols].corr()
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
    st.pyplot(fig)
else:
    st.warning("Not enough numeric columns for correlation heatmap.")

# ---------------- DISTRIBUTION ----------------
st.subheader("📉 Distribution Analysis")
selected_col = st.selectbox("Select a column to visualize distribution:", df.columns)

if df[selected_col].dtype in [np.float64, np.int64]:
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.histplot(df[selected_col], kde=True, bins=20, ax=ax)
    st.pyplot(fig)
else:
    fig, ax = plt.subplots(figsize=(7, 4))
    df[selected_col].value_counts().plot(kind='bar', color='skyblue', ax=ax)
    ax.set_xlabel(selected_col)
    ax.set_ylabel("Count")
    st.pyplot(fig)

# ---------------- RELATIONSHIPS ----------------
st.subheader("🔗 Relationship Between Variables")

if len(num_cols) >= 2:
    x = st.selectbox("X-axis", num_cols)
    y = st.selectbox("Y-axis", num_cols, index=min(1, len(num_cols)-1))
    color = st.selectbox("Color by (optional)", [None] + df.select_dtypes(exclude=np.number).columns.tolist())

    chart = alt.Chart(df).mark_circle(size=60).encode(
        x=x, y=y,
        color=color if color else alt.value("steelblue"),
        tooltip=list(df.columns)
    ).interactive()
    st.altair_chart(chart, use_container_width=True)
else:
    st.info("Not enough numeric columns for scatter plots.")

# ---------------- CATEGORIC
