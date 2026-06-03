from youtube_transcript_api import YouTubeTranscriptApi
import unicodedata
import re

VIDEO_IDS = {
    "qhv_gXqNfN4": "Tudor Ciuleanu - Altfel de Leadership",
    "Sw_qQY9GziU": "Oliviu Matei - Încotro se îndreaptă IT-ul românesc?"
}

# Expanded keywords to catch how YouTube's AI phonetically transcribes spoken acronyms
KEYWORDS = [
    "utcn", 
    "universitatea tehnica", 
    "automatica si calculatoare", 
    "airi",
    "u te ce n",
    "u te ce",
    "uti cine"
]

def normalize_text(text: str) -> str:
    if not text:
        return ""
    # Replace newlines with spaces and clear multiple spaces
    text = text.replace('\n', ' ')
    text = re.sub(r'\s+', ' ', text)
    # Strip diacritics
    text = ''.join(c for c in unicodedata.normalize('NFD', text)
                   if unicodedata.category(c) != 'Mn')
    return text.lower()

def run_youtube_poc():
    print("Starting Tier 2 PoC: YouTube Auto-Captions + Context\n")
    ytt_api = YouTubeTranscriptApi()
    
    for video_id, title in VIDEO_IDS.items():
        print(f"📡 Fetching transcripts for: {title}")
        try:
            fetched_transcript = ytt_api.fetch(video_id, languages=['ro'])
            full_text = " ".join([snippet.text for snippet in fetched_transcript])
            clean_text = normalize_text(full_text)
            
            match_found = False
            print(f"Searching text length: {len(clean_text)} characters...")
            
            for kw in KEYWORDS:
                # Use regex to find the exact position of the keyword match
                for match in re.finditer(re.escape(kw), clean_text):
                    match_found = True
                    start_idx = max(0, match.start() - 60)
                    end_idx = min(len(clean_text), match.end() + 60)
                    
                    # Extract the sentence snippet around the match
                    snippet = clean_text[start_idx:end_idx]
                    
                    print(f"\n🎯 MATCH FOUND FOR KEYWORD: [{kw}]")
                    print(f"🔗 Context: \"...{snippet}...\"")
            
            if not match_found:
                print("❌ No keywords found in this video's transcript.")
                
        except Exception as e:
            print(f"⚠️ Error: {e}")
            
        print("\n" + "-" * 60 + "\n")

if __name__ == "__main__":
    run_youtube_poc()