import feedparser
import re
import yt_dlp
 
# Using the RSS.com podcast feed — the YouTube channel RSS returns 404
# regardless of headers/cookies, likely due to handle migration or geo-restrictions.
# The RSS.com feed is the canonical audio source and contains all episodes.
PODCAST_RSS_URL = "https://media.rss.com/hackingwork/feed.xml"
 
# Mocking a database cache of episodes already processed.
# These are real rss.com podcast episode IDs (from the <guid> field in the feed).
MOCK_DB_CACHE = [
    "393eecf2-0f2b-40d9-9783-b17271928ea5"
]
 
def find_youtube_id(title: str, description: str) -> tuple[str | None, str]:
    query = f"ytsearch1:Hacking Work {title}"
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(query, download=False)
            entries = info.get("entries", [])
            if entries:
                return entries[0]["id"], "yt-dlp search"
    except Exception as e:
        print(f"   yt-dlp search failed: {e}")

    return None, "not found"

def run_latest_n_poc():
    print(f"📡 Fetching Hacking Work RSS from: {PODCAST_RSS_URL}")
    feed = feedparser.parse(PODCAST_RSS_URL, agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)")

    if not feed.entries:
        print("❌ No entries found.")
        return

    # RSS feeds return episodes newest-first; slice to only check the latest N
    LATEST_N = 15
    latest_entries = feed.entries[:LATEST_N]
    print(f"Checking latest {LATEST_N} of {len(feed.entries)} episodes.\n")
    print("-" * 60)

    to_process, skipped = 0, 0

    for entry in latest_entries:
        episode_id = entry.get("id") or entry.get("link", "")
        title      = entry.get("title", "(no title)")
        description = entry.get("summary", "") or entry.get("description", "")

        if episode_id in MOCK_DB_CACHE:
            print(f"⏭️  SKIPPING (Cached): {title}")
            skipped += 1
        else:
            print(f"✅ NEW: {title}")
            yt_id, method = find_youtube_id(title, description)
            if yt_id:
                print(f"   🔗 YouTube ID: {yt_id}  [{method}]")
                print(f"   🎬 https://www.youtube.com/watch?v={yt_id}")
            else:
                print(f"   ⚠️  No YouTube video found")
            to_process += 1

        print("-" * 60)

    print(f"\nDone. New: {to_process}  |  Cached: {skipped}")

if __name__ == "__main__":
    run_latest_n_poc()
