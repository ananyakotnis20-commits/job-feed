"""Write the cleaned fresher feed for the static page: docs/feed.json."""
import json, os
from jobfeed.feed import load, search

os.makedirs("docs", exist_ok=True)
feed = search(load(), fresher_only=True)   # deduped, cities normalized, newest first
with open("docs/feed.json", "w", encoding="utf-8") as f:
    json.dump(feed, f, ensure_ascii=False, indent=1)
print(f"Wrote {len(feed)} jobs to docs/feed.json")