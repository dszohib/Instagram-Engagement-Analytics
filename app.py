import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = "outputs/cleaned_instagram_data.csv"

st.set_page_config(page_title="Instagram Engagement Dashboard", layout="wide")

st.title("📊 Instagram Engagement Analytics Dashboard")
st.write("Analyze engagement patterns like a real social media analyst.")

df = pd.read_csv(DATA_PATH)

# Filters
st.sidebar.header("🔍 Filters")

post_type_filter = st.sidebar.multiselect(
    "Select Post Type", df["post_type"].unique(), default=df["post_type"].unique()
)

category_filter = st.sidebar.multiselect(
    "Select Category", df["category"].unique(), default=df["category"].unique()
)

filtered_df = df[(df["post_type"].isin(post_type_filter)) & (df["category"].isin(category_filter))]

# KPI Metrics
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Posts", len(filtered_df))
col2.metric("Avg Engagement Rate (%)", round(filtered_df["engagement_rate"].mean(), 2))
col3.metric("Avg Likes", int(filtered_df["likes"].mean()))
col4.metric("Avg Comments", int(filtered_df["comments"].mean()))

st.divider()

# Charts
st.subheader("📈 Engagement Rate by Post Type")

fig, ax = plt.subplots()
filtered_df.groupby("post_type")["engagement_rate"].mean().sort_values().plot(kind="barh", ax=ax)
ax.set_xlabel("Avg Engagement Rate (%)")
st.pyplot(fig)

st.subheader("📈 Engagement Rate by Category")

fig2, ax2 = plt.subplots()
filtered_df.groupby("category")["engagement_rate"].mean().sort_values().plot(kind="barh", ax=ax2)
ax2.set_xlabel("Avg Engagement Rate (%)")
st.pyplot(fig2)

st.subheader("⏰ Best Posting Hours")

fig3, ax3 = plt.subplots()
filtered_df.groupby("hour")["engagement_rate"].mean().plot(kind="line", marker="o", ax=ax3)
ax3.set_ylabel("Avg Engagement Rate (%)")
ax3.set_xlabel("Hour")
st.pyplot(fig3)

st.subheader("📅 Best Posting Days")

fig4, ax4 = plt.subplots()
filtered_df.groupby("day")["engagement_rate"].mean().sort_values().plot(kind="barh", ax=ax4)
ax4.set_xlabel("Avg Engagement Rate (%)")
st.pyplot(fig4)

st.divider()

st.subheader("📌 Raw Data Preview")
st.dataframe(filtered_df.head(50))
