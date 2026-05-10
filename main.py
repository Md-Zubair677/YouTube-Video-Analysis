from fetch_data import fetch_trending_videos
from analyze import run_analysis

if __name__ == "__main__":
    print("Step 1: Fetching trending videos from YouTube API...")
    fetch_trending_videos()

    print("\nStep 2: Running PySpark analysis...")
    run_analysis()
