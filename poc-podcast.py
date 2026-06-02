import feedparser
import re
import unicodedata

PODCAST_FEEDS = [
    "https://media.rss.com/hackingwork/feed.xml",     # Hacking Work
    "https://feeds.simplecast.com/HM_Uj0jQ",          # George Buhnici | #IGDLCC
    "https://anchor.fm/s/2118ce48/podcast/rss"        # TechVolution
]

KEYWORDS = ["utcn", "universitatea tehnica", "automatica si calculatoare", "airi"]

def normalize_text(text: str) -> str:
    if not text:
        return ""
    # Strip HTML tags
    text = re.sub(r'<[^>]+>', ' ', text)
    # Strip diacritics
    text = ''.join(c for c in unicodedata.normalize('NFD', text)
                   if unicodedata.category(c) != 'Mn')
    return text.lower()

def run_podcast_poc():
    total_matches = 0
    
    for feed_url in PODCAST_FEEDS:
        print(f"\n📡 Fetching RSS feed from: {feed_url}...")
        
        # Injecting a standard User-Agent header to bypass basic anti-bot filters
        feed = feedparser.parse(feed_url, agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)")
        
        if feed.bozo:
            print(f"❌ Error parsing feed. Bozo exception: {feed.bozo_exception}")
            continue

        print(f"Found {len(feed.entries)} episodes. Scanning for keywords...")
        print("-" * 50)

        feed_match_count = 0

        for entry in feed.entries:
            title = entry.get('title', '')
            link = entry.get('link', '')
            # Podcasts use 'summary', 'description', or 'content' for show notes
            description = entry.get('description', '') or entry.get('summary', '')
            
            # Normalize the text for matching
            clean_text = normalize_text(title + " " + description)
            
            # Find which keywords exist in the normalized text
            found_keywords = [kw for kw in KEYWORDS if kw in clean_text]
            
            if found_keywords:
                feed_match_count += 1
                total_matches += 1
                print(f"✅ MATCH: {title}")
                print(f"🔗 Link: {link}")
                print(f"🔑 Matched: {', '.join(found_keywords)}")
                print("-" * 50)
                
        if feed_match_count == 0:
            print("No matches found in this podcast.")

    print(f"\n🎯 PoC Complete. Found {total_matches} total episodes across all podcasts.")

if __name__ == "__main__":
    run_podcast_poc()