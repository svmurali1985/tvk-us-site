"""Publish only explicitly approved, original bilingual summaries. No scraping."""
import datetime as dt
import json
from pathlib import Path
from urllib.parse import urlparse
ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {"tn", "tvk", "world", "culture", "education", "jobs", "events"}
def publish():
    records = json.loads((ROOT / "editorial.json").read_text())
    now = dt.datetime.now(dt.timezone.utc).date()
    out = []
    seen = set()
    for item in records:
        if item.get("approved") is not True:
            continue
        keys = ("id", "date", "category", "title_en", "title_ta", "summary_en", "summary_ta", "source", "url")
        if any(not isinstance(item.get(k), str) or not item[k].strip() for k in keys):
            raise ValueError("Missing required editorial field")
        if item["id"] in seen or item["category"] not in CATEGORIES:
            raise ValueError("Duplicate ID or invalid category")
        seen.add(item["id"])
        url = urlparse(item["url"])
        if url.scheme != "https" or not url.hostname or url.username or url.password:
            raise ValueError("Invalid source URL")
        if any(len(item[k]) > 600 for k in ("summary_en", "summary_ta")):
            raise ValueError("Summary exceeds 600 characters")
        if dt.date.fromisoformat(item["date"]) <= now:
            out.append({k: item[k] for k in keys})
    out.sort(key=lambda i: (i["date"], i["id"]), reverse=True)
    dest = ROOT / "public/data/news.json"
    payload = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
    if not dest.exists() or dest.read_text() != payload:
        dest.write_text(payload)
    print(f"Published {len(out)} approved entries")
if __name__ == "__main__":
    publish()
