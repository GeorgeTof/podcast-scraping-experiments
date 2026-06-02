## Tier 1 scraping
*proof by `poc-podcast-1.py`*

This proof-of-concept validates the feasibility of scraping podcast episodes for mentions of the Technical University of Cluj-Napoca (UTCN) using parsing RSS feeds and episode descriptions.
- The script bypasses frontend websites and targets the raw XML feeds hosted on podcast CDNs (Content Delivery Networks) to avoid anti-bot blockers.
- **Extraction:** Downloads the XML feed and extracts the `<title>` and `<description>` tags for each episode.

This experiment operates independently of the main scraping pipeline but mirrors its Extract and Transform stages, specifically utilizing `feedparser` to demonstrate how easily podcasts can be integrated into the existing architecture.
#### Results:

| **Podcast Name**            | **RSS Host** | **Total Episodes** | **Matches Found** |
| --------------------------- | ------------ | ------------------ | ----------------- |
| **Hacking Work**            | RSS.com      | 406                | **6**             |
| **IGDLCC (George Buhnici)** | Simplecast   | 334                | **0**             |
| **TechVolution**            | Anchor       | 65                 | **0**             |

The PoC successfully identified relevant episodes spanning multiple keywords:
- **universitatea tehnica:** 2 matches (e.g., _Oliviu Matei_, _Ciprian Costea_)
- **automatica si calculatoare:** 1 match (_Bogdan Lucaciu_)
- **utcn & automatica si calculatoare:** 1 match (_Tudor Ciuleanu_)
- **utcn:** 1 match (_Alex Bodea_)
- **airi:** 1 match (_Ideile Hacking Work_)

#### Strengths:
- **Zero Computational Cost:** The script bypasses downloading or analyzing heavy `.mp3` files.
- **High Speed:** Processing hundreds of episodes takes fractions of a second.
- **Architectural Compatibility:** Since the main project already uses `feedparser` for RSS-based news extraction, this tier of podcast scraping requires zero new dependencies and can be added directly via the `rss_url` field in the existing configuration.
#### Limitations:
- **Dependent on Show Notes:** This method strictly relies on the podcast host explicitly writing the keywords into the episode description. If a guest verbally mentions UTCN but it is not documented in the summary, the scraper will not detect it.