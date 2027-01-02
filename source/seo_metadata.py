"""Human-edited SEO descriptions and titles for important GTA VI user intents.

Do not fabricate game details or use search-volume claims. Metadata must summarize
content visible on each page, and search rankings cannot be guaranteed.
"""
import re

TITLE_OVERRIDES = {
    '/guides/gta-6-editions-compared/': 'GTA 6 Standard vs Ultimate: Price & Extras | GTASIX',
    '/guides/gta-6-how-to-save/': 'How to Save in GTA 6: Autosave & 15 Slots | GTASIX',
    '/guides/gta-6-how-to-switch-characters/': 'GTA 6: How to Switch Jason & Lucia | GTASIX',
    '/guides/gta-6-jason-lucia-voice-actors/': 'GTA 6 Jason Voice Actor: Dylan Rourke | GTASIX',
    '/guides/gta-6-reviews-scores/': 'GTA 6 Metacritic Score: 98 on PS5, Awards & Reviews | GTASIX',
    '/': 'GTA 6 Mission Help, Guides & Leonida Map | GTASIX',
    '/map/': 'GTA 6 Map: Detailed Leonida & Vice City | GTASIX',
    '/characters/': 'GTA 6 Characters: Jason, Lucia & More | GTASIX',
    '/buy/': 'Where to Buy GTA 6: PS5 & Xbox Prices | GTASIX',
    '/videos/': 'Official GTA 6 Trailers & Gameplay Videos | GTASIX',
    '/tools/': 'GTA 6 Storage Calculator & Download Timer | GTASIX',
    '/guides/': 'GTA 6 Guide Library: Gameplay, Settings & Fixes | GTASIX',
    '/guides/gta-6-best-settings/': 'GTA 6 Best Settings: PS5, Xbox, Controls & Camera | GTASIX',
    '/gta-6-facts/': 'GTA 6 Confirmed Facts: Launch, Map & Cast | GTASIX',
    '/guides/gta-6-download-size-ps5-xbox/': 'GTA 6 Download Size: PS5 & Xbox Storage | GTASIX',
    '/guides/best-ps5-ssd-requirements-for-gta-6/': 'Best PS5 SSD Specs for GTA 6 | GTASIX',
    '/guides/gta-6-pc-release-system-requirements/': 'GTA 6 PC Release Date, Specs & Download Safety | GTASIX',
    '/guides/gta-6-release-date-and-time/': 'GTA 6 Out Now: Release Date & Platforms | GTASIX',
    '/guides/gta-6-console-performance-fps/': 'GTA 6 FPS & Console Performance: Confirmed | GTASIX',
    '/guides/gta-6-leonida-vice-city-map/': 'GTA 6 Map: Leonida Regions Explained | GTASIX',
    '/guides/gta-6-cheat-codes/': 'GTA 6 Cheats: PS5, Xbox Codes & Unlocks | GTASIX',
    '/guides/gta-6-vehicles-best-cars/': "GTA 6 Key Cloner & Advanced Tracker Removal | GTASIX",
    '/guides/gta-6-missions-walkthroughs/': 'GTA 6 Missions & Walkthroughs: Guide Hub | GTASIX',
    '/guides/gta-6-best-price-where-to-buy/': 'GTA 6 Price Comparison & Buying Tips | GTASIX',
    '/guides/gta-6-jason-lucia-characters/': 'GTA 6 Jason & Lucia: Characters and Relationship System | GTASIX',
    '/guides/gta-6-preload-not-working/': 'GTA 6 Preload Not Working? PS5 & Xbox Fixes | GTASIX',
}

META_OVERRIDES = {
    '/guides/gta-6-achievements-trophies-100-percent/': 'Track GTA 6 100% completion, study animals with binoculars, plan stunts, protect your save and understand PS5 trophies and Xbox achievements.',
    "/guides/gta-6-vehicles-best-cars/": "Unlock the Key Cloner, learn when Randy enables advanced tracker removal, and register or sell cars at Pay ’n’ Spray in GTA VI.",
    '/guides/gta-6-editions-compared/': 'GTA 6 Standard ($79.99) vs Ultimate ($99.99) U.S. launch prices, bonus vehicles and cosmetics, upgrade steps and code-in-box differences.',
    '/guides/gta-6-release-date-and-time/': 'GTA 6 launched November 19, 2026 on PS5 and Xbox Series X|S. Learn Xbox One cloud play, Remote Play on PC or mobile, and native PC release status.',
    '/guides/gta-6-cheat-codes/': 'GTA 6 cheats reported by hands-on reviewers: story unlocks, how to enter them, money codes, and warnings about saving and trophies.',
    '/guides/gta-6-how-to-save/': 'How to save GTA 6 on PS5 and Xbox: 15 manual save slots, autosave, and why Save Game is greyed out during missions.',
    '/guides/gta-6-how-to-switch-characters/': 'GTA 6 controls for switching Jason and Lucia on PS5 and Xbox, when the Partner Menu unlocks, and why swapping is unavailable.',
    '/guides/gta-6-jason-lucia-voice-actors/': "Dylan Rourke voices Jason in GTA 6; Manni L. Perez plays Lucia and won Best Performance at The Game Awards 2026. See the official cast credits.",
    '/guides/gta-6-reviews-scores/': 'December 12 reporting puts GTA 6 at 98 on PS5, down from 99. Compare critic scores, the mixed review and all eight Game Awards wins.',
    '/': "Stuck in GTA 6? Find mission hints, a next-step checklist, driving tips, a Leonida map and PS5 or Xbox fixes. Free, spoiler-conscious player guides.",
    '/map/': 'Explore the GTA 6 Leonida and Vice City community map with street-level zoom, location search and saved pins. Unofficial reconstruction, clearly labeled.',
    '/characters/': 'Meet GTA 6 characters Jason Duval, Lucia Caminos, Cal Hampton and more. Read verified backgrounds, connections and official Rockstar sources.',
    '/buy/': 'Compare GTA 6 PS5 and Xbox retailer listings, Standard and Ultimate editions, legitimate discounts and code-in-box warnings. Prices are dated snapshots.',
    '/videos/': 'Watch official GTA 6 trailers, extended gameplay footage and launch videos from Rockstar Games. Find real sources, not fake gameplay or leaks.',
    '/tools/': 'Use free GTA 6 mission help, settings tools, a storage calculator, download estimator and saved checklist. Useful on PS5 and Xbox, without an account.',
    '/guides/': 'Browse GTA 6 settings, gameplay tips, maps, PS5 and Xbox guides, characters, storage fixes, walkthroughs and official-source answers.',
    '/guides/gta-6-best-settings/': 'Best GTA 6 settings for PS5, PS5 Pro and Xbox: tune aim assist, motion blur, driving camera, HDR and comfort. Use our interactive settings finder.',
    '/gta-6-facts/': 'GTA 6 confirmed facts: November 19, 2026 launch, PS5 and Xbox platforms, Leonida regions, Jason and Lucia, storage, editions and open questions.',
    '/guides/gta-6-download-size-ps5-xbox/': 'PS5 recommends at least 212 GB free for GTA 6. Learn what that number means, how to check Xbox storage and how to make space safely.',
    '/guides/best-ps5-ssd-requirements-for-gta-6/': 'Need more GTA 6 space on PS5? Check Sony-compatible M.2 SSD specifications, heatsink requirements and installation guidance before you buy.',
    '/guides/gta-6-pc-release-system-requirements/': 'Is GTA 6 on PC? Check the official release status, ViceBox and Vodka Continued reports, PC spec uncertainty and safe streaming alternatives.',
    '/guides/gta-6-console-performance-fps/': 'What is confirmed about GTA 6 frame rates and PS5, PS5 Pro and Xbox performance? Separate official statements from benchmark guesses.',
    '/guides/gta-6-leonida-vice-city-map/': 'Explore Rockstar-named GTA 6 locations including Vice City and Leonida Keys. Compare official regions with the unofficial fan-made interactive map.',
    '/guides/gta-6-missions-walkthroughs/': 'Get GTA 6 mission help, spoiler-controlled early hints and an objective checklist. Find your next step or open the linked walkthrough directory.',
    '/guides/gta-6-best-price-where-to-buy/': 'Compare GTA 6 Standard Edition prices on PS5 and Xbox, digital versus code-in-box copies and safe ways to save at checkout.',
    '/guides/gta-6-jason-lucia-characters/': 'Meet Jason and Lucia, and check the reported GTA 6 relationship changes, decay timer, Check In and what Rockstar has confirmed.',
    '/guides/gta-6-preload-not-working/': 'GTA 6 preload missing or stuck? Check store entitlement, console storage, download queues, network status and safer first troubleshooting steps.',
}

# Canonical titles and descriptions for new diagnostic guides.
import json as _intent_json
from pathlib import Path as _IntentPath
for _item in _intent_json.loads((_IntentPath(__file__).with_name("issue_guides.json")).read_text(encoding="utf8")):
    _p = "/guides/" + _item["slug"] + "/"
    TITLE_OVERRIDES[_p] = _item["seoTitle"]
    META_OVERRIDES[_p] = _item["metaDesc"]

for _item in _intent_json.loads((_IntentPath(__file__).with_name("gameplay_guides.json")).read_text(encoding="utf8")):
    _p = "/guides/" + _item["slug"] + "/"
    TITLE_OVERRIDES[_p] = _item["seoTitle"]
    META_OVERRIDES[_p] = _item["metaDesc"]

# Canonical, intent-specific metadata for newly published player questions.
for _guide in _intent_json.loads((_IntentPath(__file__).with_name("trend_guides.json")).read_text(encoding="utf8")):
    _path="/guides/"+_guide["slug"]+"/"
    TITLE_OVERRIDES[_path]=_guide["seoTitle"]
    META_OVERRIDES[_path]=_guide["metaDesc"]

for _guide in _intent_json.loads((_IntentPath(__file__).with_name("week48_guides.json")).read_text(encoding="utf8")):
    _p="/guides/"+_guide["slug"]+"/"
    TITLE_OVERRIDES[_p]=_guide["seoTitle"]
    META_OVERRIDES[_p]=_guide["metaDesc"]

def _tidy(text, limit=158):
    text = ' '.join(text.split())
    if len(text) <= limit:
        return text
    candidate = text[:limit].rsplit(' ', 1)[0].rstrip(' ,;:-')
    return candidate + '…'


def meta_for(path, title, description, articles):
    t = TITLE_OVERRIDES.get(path, title)
    if path.startswith('/guides/') and path.endswith('/') and path not in ('/guides/',):
        # Brand should not consume the useful query phrase.
        if path not in TITLE_OVERRIDES:
            t = re.sub(r'\s*\| GTASIX GTA VI$', ' | GTASIX', t)
    d = META_OVERRIDES.get(path)
    if not d:
        d = description
        if len(' '.join(d.split())) < 102 and path.startswith('/guides/'):
            slug = path.strip('/').split('/')[-1]
            matching = next((a for a in articles if a['slug'] == slug), None)
            if matching:
                d = matching['answer']
                if len(d) < 90:
                    d += ' ' + matching['summary']
    return t, _tidy(d)
