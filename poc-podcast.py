import feedparser
import re
import unicodedata

# 1. Configuration (Mocking your DB/sites.json)
PODCAST_RSS_URL = "https://media.rss.com/hackingwork/feed.xml"
KEYWORDS = ["utcn", "universitatea tehnica", "automatica si calculatoare"]

# 2. Transform: Romanian Diacritic Normalizer (mimicking your text.py)
def normalize_text(text: str) -> str:
    if not text:
        return ""
    # Remove HTML tags that might be in the RSS description
    text = re.sub(r'<[^>]+>', ' ', text)
    # Strip diacritics
    text = ''.join(c for c in unicodedata.normalize('NFD', text)
                   if unicodedata.category(c) != 'Mn')
    return text.lower()

# 3. Extract & Match Pipeline
def run_podcast_poc():
    print(f"Fetching RSS feed from: {PODCAST_RSS_URL}...")
    feed = feedparser.parse(PODCAST_RSS_URL)
    
    if feed.bozo:
        print("Error parsing feed.")
        return

    print(f"Found {len(feed.entries)} episodes. Scanning for keywords...\n")
    print("-" * 40)

    match_count = 0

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
            match_count += 1
            print(f"✅ MATCH FOUND IN EPISODE: {title}")
            print(f"🔗 Link: {link}")
            print(f"🔑 Matched Keywords: {', '.join(found_keywords)}")
            print("-" * 40)

    print(f"PoC Complete. Found {match_count} UTCN-related episodes.")

if __name__ == "__main__":
    run_podcast_poc()