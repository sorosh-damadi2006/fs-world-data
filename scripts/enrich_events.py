"""Extract event metadata from DATE_EVENTS + previous chain for archived events."""
import requests
import json
import re
import time
from pathlib import Path

OUTPUT_DIR = Path("fs_world_data")
MAPPING_FILE = "event_metadata.json"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}


def fetch_date_events():
    url = "https://fs-world.org/ranking/cv/1"
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    r.encoding = "utf-8"
    m = re.search(r"const DATE_EVENTS\s*=\s*(\[[\s\S]*?\]);", r.text)
    if not m:
        raise RuntimeError("DATE_EVENTS not found")
    return json.loads(m.group(1))


def extract_from_previous(category, event_id):
    """Build approximate metadata using the previous-event chain in the JSON."""
    filepath = OUTPUT_DIR / f"{category}_{event_id}.json"
    if not filepath.exists():
        return None
    try:
        with open(filepath, encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        return None

    prev = data.get("previous") or {}
    max_pts = data.get("officialMaxPoints") or {}

    prev_short = prev.get("short")
    prev_date = prev.get("date")
    rule_start = max_pts.get("start_date")
    rule_year = rule_start[:4] if rule_start else None

    # Build a placeholder name
    if prev_short and prev_date:
        name = f"Event after {prev_short} ({prev_date})"
    elif rule_year:
        name = f"Event {category.upper()}/{event_id} (rules {rule_year})"
    else:
        name = f"Event {category.upper()}/{event_id}"

    return {
        "name": name,
        "short": None,
        "date": prev_date,
        "country": None,
        "iso2": None,
        "rule_year": rule_year,
        "source": "previous_chain",
    }


def main():
    events = fetch_date_events()
    print(f"Found {len(events)} events in DATE_EVENTS")

    class_map = {"1": "cv", "2": "ev", "3": "dc", "12": "afv"}
    mapping = {}
    for e in events:
        classes = str(e.get("classes", "")).split(",")
        for cls in classes:
            cat = class_map.get(cls.strip())
            if not cat:
                continue
            mapping[f"{cat}_{e['uid']}"] = {
                "name": e.get("name"),
                "short": e.get("short"),
                "date": e.get("date"),
                "country": e.get("country"),
                "iso2": e.get("iso2"),
                "source": "DATE_EVENTS",
            }

    downloaded = set()
    for f in OUTPUT_DIR.glob("*.json"):
        if f.name.startswith("_"):
            continue
        try:
            cat, eid = f.stem.split("_", 1)
            downloaded.add((cat, int(eid)))
        except ValueError:
            pass

    mapped_keys = set((k.split("_")[0], int(k.split("_")[1])) for k in mapping)
    missing = sorted(downloaded - mapped_keys)
    print(f"Downloaded: {len(downloaded)}, in DATE_EVENTS: {len(mapping)}, missing: {len(missing)}")

    filled = 0
    for i, (cat, eid) in enumerate(missing, 1):
        meta = extract_from_previous(cat, eid)
        if meta:
            mapping[f"{cat}_{eid}"] = meta
            filled += 1
            print(f"[{i}/{len(missing)}] {cat}/{eid} -> {meta['name']} | {meta['date']}")
        else:
            mapping[f"{cat}_{eid}"] = None
            print(f"[{i}/{len(missing)}] {cat}/{eid} -> NULL")

    with open(MAPPING_FILE, "w", encoding="utf-8") as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2)

    good = sum(1 for v in mapping.values() if v and v.get("name"))
    print(f"\nSaved {MAPPING_FILE}: {good}/{len(mapping)} with names")
    print(f"Approximate metadata filled via previous_chain: {filled}")


if __name__ == "__main__":
    main()