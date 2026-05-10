# YouTube API Configuration
API_KEY = "YOUR_YOUTUBE_API_KEY"  # Replace with your actual API key from Google Cloud Console
API_SERVICE_NAME = "youtube"
API_VERSION = "v3"

# Fetch Settings
MAX_RESULTS = 50          # Max per request (API limit)
REGION_CODE = "US"        # Region for trending videos
MAX_PAGES = 5             # Number of pages to fetch (50 * 5 = 250 videos)

# Output
OUTPUT_PATH = "output/youtube_data.json"
