# ▶️ YouTube Video Analytics

A real-time YouTube trending video analytics pipeline that fetches data using the **YouTube Data API v3**, processes it with **PySpark**, and displays insights through an interactive **Streamlit dashboard**.

---

## 📌 Problem Statement
YouTube creators need insights into engagement patterns to optimize their content strategy. Manually analyzing hundreds of videos is time-consuming and inefficient.

## 🎯 Objective
Analyze large-scale YouTube video metadata (views, likes, comments) to identify top-performing categories, trending keywords, and audience preferences.

## ✅ Outcome
- Identify which video categories perform best
- Discover trending keywords in video titles
- Find the best time and day to publish videos
- Rank videos by engagement rate

---

## 🚀 Features
- 🔴 Real-time data fetching from YouTube Data API v3
- ⚡ Big data processing using Apache PySpark
- 📊 Interactive web dashboard using Streamlit
- ☁️ Word cloud of trending keywords
- 📅 Best publish time & day analysis
- 🏆 Top videos ranked by engagement rate

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.13 | Core programming language |
| YouTube Data API v3 | Real-time data source |
| Apache PySpark | Big data processing |
| Streamlit | Interactive dashboard |
| Plotly | Charts & visualizations |
| Pandas | Data manipulation |
| WordCloud | Keyword visualization |

---

## 📁 Project Structure

```
youtube_analytics/
├── config.py           → API key & settings
├── fetch_data.py       → Fetches trending videos from YouTube API
├── analyze.py          → PySpark analysis engine (terminal output)
├── dashboard.py        → Streamlit interactive dashboard
├── main.py             → Runs fetch + PySpark analysis together
├── requirements.txt    → Project dependencies
└── .gitignore          → Ignored files
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10 or higher
- Java 17 (required for PySpark)
- YouTube Data API v3 key

### Step 1 - Clone the repository
```bash
git clone https://github.com/your-username/youtube-analytics.git
cd youtube-analytics
```

### Step 2 - Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3 - Add your API key
Open `config.py` and replace the placeholder:
```python
API_KEY = "YOUR_YOUTUBE_API_KEY"
```
Get your free API key from 👉 https://console.cloud.google.com/

### Step 4 - Run the dashboard
```bash
streamlit run dashboard.py
```

### Step 4 (Optional) - Run PySpark analysis in terminal
```bash
python main.py
```

---

## 📊 Dashboard Preview

| Section | Description |
|---|---|
| KPI Metrics | Total videos, avg views, avg likes, avg engagement |
| Top Categories | Bar chart of categories by avg views |
| Trending Keywords | Word cloud from video titles |
| Best Publish Hour | Best hour of day to post |
| Best Publish Day | Best day of week to post |
| Top 10 Videos | Table ranked by engagement rate |
| Engagement vs Views | Scatter plot by category |

---

## 📈 Sample Results

- 🎬 **Film & Animation** gets the highest avg views (~6M)
- 🎵 **Music** has strong engagement rate (~7.5%)
- ⏰ **Best time to post:** 9 PM
- 📅 **Best day to post:** Thursday
- 🔑 **Trending keywords:** roblox, pokemon, trailer, brainrot

---

## 🔑 API Quota

| Operation | Quota Cost |
|---|---|
| Get trending videos | 1 unit |
| Daily free limit | 10,000 units |
| Videos fetched per run | 200 videos |

---

## 📚 References

- [YouTube Data API v3](https://developers.google.com/youtube/v3)
- [Apache PySpark Documentation](https://spark.apache.org/docs/latest/api/python/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Plotly Python](https://plotly.com/python/)
- [WordCloud Library](https://amueller.github.io/word_cloud/)

---

## 👤 Author
Built with ❤️ using Python, PySpark & Streamlit
