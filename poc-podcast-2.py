from youtube_transcript_api import YouTubeTranscriptApi
import unicodedata
import re

# 1. Configuration: YouTube Video IDs mapped to their Titles
VIDEO_IDS = {
    "qhv_gXqNfN4": "Tudor Ciuleanu - Altfel de Leadership",
    "Sw_qQY9GziU": "Oliviu Matei - Încotro se îndreaptă IT-ul românesc?"
}

KEYWORDS = ["utcn", "universitatea tehnica", "automatica si calculatoare", "airi"]

# 2. Transform: Romanian Diacritic Normalizer
def normalize_text(text: str) -> str:
    if not text:
        return ""
    # Strip diacritics
    text = ''.join(c for c in unicodedata.normalize('NFD', text)
                   if unicodedata.category(c) != 'Mn')
    return text.lower()

# 3. Extract & Match Pipeline
def run_youtube_poc():
    print("Starting Tier 2 PoC: YouTube Auto-Captions\n")
    
    # Instantiate the new API client
    ytt_api = YouTubeTranscriptApi()
    
    for video_id, title in VIDEO_IDS.items():
        print(f"📡 Fetching transcripts for: {title} (Video ID: {video_id})")
        try:
            # The v1.2+ API uses .fetch() instead of .get_transcript()
            fetched_transcript = ytt_api.fetch(video_id, languages=['ro'])
            
            # fetched_transcript is an iterable of FetchedTranscriptSnippet objects
            # We extract the .text attribute from each snippet
            full_text = " ".join([snippet.text for snippet in fetched_transcript])
            
            # Normalize the giant string
            clean_text = normalize_text(full_text)
            
            # Match keywords
            found_keywords = [kw for kw in KEYWORDS if kw in clean_text]
            
            if found_keywords:
                print(f"✅ MATCH FOUND IN VIDEO!")
                print(f"🔗 Link: https://www.youtube.com/watch?v={video_id}")
                print(f"🔑 Matched: {', '.join(found_keywords)}")
            else:
                print("❌ No keywords found in this video's transcript.")
                
        except Exception as e:
            print(f"⚠️ Error fetching transcript for {video_id}: {e}")
            
        print("-" * 50)

if __name__ == "__main__":
    run_youtube_poc()