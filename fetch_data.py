import json
import os
from googleapiclient.discovery import build
from config import API_KEY, API_SERVICE_NAME, API_VERSION, MAX_RESULTS, REGION_CODE, MAX_PAGES, OUTPUT_PATH

def get_youtube_client():
    return build(API_SERVICE_NAME, API_VERSION, developerKey=API_KEY)

def fetch_trending_videos():
    youtube = get_youtube_client()
    videos = []
    next_page_token = None

    for _ in range(MAX_PAGES):
        request = youtube.videos().list(
            part="snippet,statistics",
            chart="mostPopular",
            regionCode=REGION_CODE,
            maxResults=MAX_RESULTS,
            pageToken=next_page_token
        )
        response = request.execute()

        for item in response.get("items", []):
            snippet = item.get("snippet", {})
            stats = item.get("statistics", {})
            videos.append({
                "video_id":      item["id"],
                "title":         snippet.get("title", ""),
                "channel":       snippet.get("channelTitle", ""),
                "category_id":   snippet.get("categoryId", ""),
                "tags":          snippet.get("tags", []),
                "publish_time":  snippet.get("publishedAt", ""),
                "views":         int(stats.get("viewCount", 0)),
                "likes":         int(stats.get("likeCount", 0)),
                "comments":      int(stats.get("commentCount", 0)),
            })

        next_page_token = response.get("nextPageToken")
        if not next_page_token:
            break

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(videos, f, indent=2)

    print(f"Fetched {len(videos)} videos → saved to {OUTPUT_PATH}")
    return videos
