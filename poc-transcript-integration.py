import feedparser

# YouTube channel ID for Hacking Work
# Found via viewing the source of their channel page and looking for "channel_id"
CHANNEL_ID = "UCC3z-L5RhcXGvJ4Wd2E3T8Q"
YOUTUBE_RSS_URL = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"

# Mocking a database cache of videos we've already processed yesterday
# (These are real recent Hacking Work video IDs)
MOCK_DB_CACHE = [
    "Otzw7xJ8_R8", 
    "VlK018a1a3g",
    "Sw_qQY9GziU" # The Oliviu Matei clip tested earlier
]

def run_latest_n_poc():
    print(f"📡 Fetching YouTube RSS for channel: {CHANNEL_ID}")
    
    feed = feedparser.parse(YOUTUBE_RSS_URL)
    
    print(f"Found {len(feed.entries)} latest videos in the feed.\n")
    print("-" * 50)
    
    videos_to_process = 0
    videos_skipped = 0

    for entry in feed.entries:
        # YouTube RSS uses 'yt_videoid' to store the ID
        video_id = entry.yt_videoid
        title = entry.title
        
        if video_id in MOCK_DB_CACHE:
            print(f"⏭️  SKIPPING (Cached): {title} [{video_id}]")
            videos_skipped += 1
        else:
            print(f"✅ NEW UPLOAD (Send to Tier 2): {title} [{video_id}]")
            videos_to_process += 1

    print("-" * 50)
    print(f"Simulation Complete:")
    print(f"- Videos skipped (already in DB): {videos_skipped}")
    print(f"- Videos needing transcript extraction: {videos_to_process}")

if __name__ == "__main__":
    run_latest_n_poc()