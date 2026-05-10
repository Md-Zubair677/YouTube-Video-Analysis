from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, explode, split, lower, regexp_replace,
    avg, sum as _sum, count, round as _round,
    hour, dayofweek, to_timestamp, desc, rank
)
from pyspark.sql.window import Window
from config import OUTPUT_PATH

# Category ID → Name mapping (YouTube standard)
CATEGORY_MAP = {
    "1": "Film & Animation", "2": "Autos & Vehicles", "10": "Music",
    "15": "Pets & Animals", "17": "Sports", "20": "Gaming",
    "22": "People & Blogs", "23": "Comedy", "24": "Entertainment",
    "25": "News & Politics", "26": "Howto & Style", "27": "Education",
    "28": "Science & Technology", "29": "Nonprofits & Activism"
}

def get_spark():
    return SparkSession.builder.appName("YouTubeAnalytics").getOrCreate()

def load_data(spark):
    df = spark.read.option("multiline", "true").json(OUTPUT_PATH)
    df = df.withColumn("publish_time", to_timestamp("publish_time"))
    df = df.withColumn("engagement_rate",
        _round((col("likes") + col("comments")) / (col("views") + 1) * 100, 2))
    return df

# --- Analysis 1: Top Performing Categories ---
def top_categories(df):
    print("\n===== Top Performing Categories =====")
    cat_df = df.groupBy("category_id").agg(
        count("video_id").alias("video_count"),
        _round(avg("views"), 0).alias("avg_views"),
        _round(avg("likes"), 0).alias("avg_likes"),
        _round(avg("engagement_rate"), 2).alias("avg_engagement")
    ).orderBy(desc("avg_views"))

    # Map category IDs to names
    from pyspark.sql.functions import create_map, lit
    from itertools import chain
    mapping = create_map([lit(x) for x in chain(*CATEGORY_MAP.items())])
    cat_df = cat_df.withColumn("category_name", mapping[col("category_id")])
    cat_df.select("category_name", "video_count", "avg_views", "avg_likes", "avg_engagement").show(10, truncate=False)

# --- Analysis 2: Trending Keywords ---
def trending_keywords(df):
    print("\n===== Top Trending Keywords =====")
    keywords_df = df.select(
        explode(split(lower(regexp_replace(col("title"), r"[^a-zA-Z0-9\s]", "")), " ")).alias("word")
    ).filter(col("word").rlike("^[a-z]{4,}$"))  # only meaningful words (4+ chars)

    # Simple stopword filter
    stopwords = ["this", "that", "with", "from", "your", "have", "will", "what",
                 "they", "their", "about", "just", "like", "more", "than", "when"]
    keywords_df = keywords_df.filter(~col("word").isin(stopwords))
    keywords_df.groupBy("word").count().orderBy(desc("count")).show(15, truncate=False)

# --- Analysis 3: Best Publish Time ---
def best_publish_time(df):
    print("\n===== Best Publish Hour (by Avg Views) =====")
    df.withColumn("publish_hour", hour("publish_time")) \
      .groupBy("publish_hour").agg(_round(avg("views"), 0).alias("avg_views")) \
      .orderBy(desc("avg_views")).show(10)

    print("\n===== Best Publish Day (by Avg Views) =====")
    day_map = {1: "Sun", 2: "Mon", 3: "Tue", 4: "Wed", 5: "Thu", 6: "Fri", 7: "Sat"}
    from pyspark.sql.functions import create_map, lit
    from itertools import chain
    mapping = create_map([lit(x) for x in chain(*{str(k): v for k, v in day_map.items()}.items())])
    df.withColumn("day_num", dayofweek("publish_time").cast("string")) \
      .withColumn("day_name", mapping[col("day_num")]) \
      .groupBy("day_name").agg(_round(avg("views"), 0).alias("avg_views")) \
      .orderBy(desc("avg_views")).show(7)

# --- Analysis 4: Top Videos by Engagement ---
def top_videos(df):
    print("\n===== Top 10 Videos by Engagement Rate =====")
    df.select("title", "channel", "views", "likes", "comments", "engagement_rate") \
      .orderBy(desc("engagement_rate")).show(10, truncate=False)

def run_analysis():
    spark = get_spark()
    spark.sparkContext.setLogLevel("ERROR")
    df = load_data(spark)
    print(f"Total videos loaded: {df.count()}")

    top_categories(df)
    trending_keywords(df)
    best_publish_time(df)
    top_videos(df)

    spark.stop()
