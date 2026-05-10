import json
import pandas as pd
import streamlit as st
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import re
from config import OUTPUT_PATH

CATEGORY_MAP = {
    "1": "Film & Animation", "2": "Autos & Vehicles", "10": "Music",
    "15": "Pets & Animals", "17": "Sports", "20": "Gaming",
    "22": "People & Blogs", "23": "Comedy", "24": "Entertainment",
    "25": "News & Politics", "26": "Howto & Style", "27": "Education",
    "28": "Science & Technology", "29": "Nonprofits & Activism"
}

STOPWORDS = {"this", "that", "with", "from", "your", "have", "will", "what",
             "they", "their", "about", "just", "like", "more", "than", "when",
             "video", "official", "trailer"}

@st.cache_data
def load_data():
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        data = json.load(f)
    df = pd.DataFrame(data)
    df["publish_time"] = pd.to_datetime(df["publish_time"])
    df["category_name"] = df["category_id"].map(CATEGORY_MAP).fillna("Unknown")
    df["engagement_rate"] = ((df["likes"] + df["comments"]) / (df["views"] + 1) * 100).round(2)
    df["publish_hour"] = df["publish_time"].dt.hour
    df["publish_day"] = df["publish_time"].dt.day_name()
    return df

def get_keywords(df):
    words = []
    for title in df["title"]:
        tokens = re.sub(r"[^a-zA-Z\s]", "", title.lower()).split()
        words += [w for w in tokens if len(w) >= 4 and w not in STOPWORDS]
    return pd.Series(words).value_counts().reset_index().rename(columns={"index": "word", 0: "count"})

# --- Page Config ---
st.set_page_config(page_title="YouTube Analytics", page_icon="▶️", layout="wide")
st.title("▶️ YouTube Video Analytics Dashboard")
st.markdown("Real-time insights from YouTube trending videos")

df = load_data()

# --- KPI Metrics ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Videos", len(df))
col2.metric("Avg Views", f"{int(df['views'].mean()):,}")
col3.metric("Avg Likes", f"{int(df['likes'].mean()):,}")
col4.metric("Avg Engagement", f"{df['engagement_rate'].mean():.2f}%")

st.divider()

# --- Row 1: Categories + Keywords ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Top Categories by Avg Views")
    cat_df = df.groupby("category_name").agg(
        avg_views=("views", "mean"),
        avg_engagement=("engagement_rate", "mean"),
        video_count=("video_id", "count")
    ).reset_index().sort_values("avg_views", ascending=False)
    fig = px.bar(cat_df, x="category_name", y="avg_views", color="avg_engagement",
                 color_continuous_scale="Viridis", labels={"avg_views": "Avg Views", "category_name": "Category"},
                 hover_data=["video_count", "avg_engagement"])
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🔑 Trending Keywords")
    kw_df = get_keywords(df).head(50)
    wc = WordCloud(width=800, height=400, background_color="black",
                   colormap="cool").generate_from_frequencies(dict(zip(kw_df["word"], kw_df["count"])))
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)

st.divider()

# --- Row 2: Publish Time Analysis ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("⏰ Best Publish Hour")
    hour_df = df.groupby("publish_hour")["views"].mean().reset_index().sort_values("views", ascending=False)
    fig = px.bar(hour_df, x="publish_hour", y="views", color="views",
                 color_continuous_scale="Blues", labels={"publish_hour": "Hour (24h)", "views": "Avg Views"})
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📅 Best Publish Day")
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    day_df = df.groupby("publish_day")["views"].mean().reindex(day_order).reset_index()
    fig = px.bar(day_df, x="publish_day", y="views", color="views",
                 color_continuous_scale="Oranges", labels={"publish_day": "Day", "views": "Avg Views"})
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# --- Row 3: Top Videos Table ---
st.subheader("🎯 Top 10 Videos by Engagement Rate")
top_df = df[["title", "channel", "views", "likes", "comments", "engagement_rate"]] \
    .sort_values("engagement_rate", ascending=False).head(10).reset_index(drop=True)
top_df.index += 1
st.dataframe(top_df, use_container_width=True)

# --- Row 4: Engagement vs Views Scatter ---
st.subheader("📊 Engagement Rate vs Views by Category")
fig = px.scatter(df, x="views", y="engagement_rate", color="category_name",
                 hover_data=["title", "channel"], size="likes",
                 labels={"views": "Views", "engagement_rate": "Engagement Rate (%)"})
st.plotly_chart(fig, use_container_width=True)
