import requests
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

CATEGORIES = ["cv", "ev", "dc", "afv"]
EVENT_ID_START = 1
EVENT_ID_END = 2500
OUTPUT_DIR = Path("fs_world_data")
VALID_FILE = "valid_events.json"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

# فایل‌های موجود
existing = set()
for f in OUTPUT_DIR.glob("*.json"):
    if f.name.startswith("_"):
        continue
    try:
        cat, eid = f.stem.split("_", 1)
        existing.add((cat, int(eid)))
    except ValueError:
        pass

session = requests.Session()
session.headers.update(HEADERS)

def check(cat, eid):
    if (cat, eid) in existing:
        return (cat, eid, "skip")
    url = f"https://fs-world.org/ranking/{cat}/{eid}/data"
    try:
        r = session.get(url, timeout=3, stream=True)
        status = r.status_code
        r.close()
        return (cat, eid, status)
    except Exception:
        return (cat, eid, "err")

combos = [(c, e) for c in CATEGORIES for e in range(EVENT_ID_START, EVENT_ID_END + 1)
          if (c, e) not in existing]
print(f"بررسی {len(combos)} ترکیب (قبلاً {len(existing)} فایل داریم)...\n")

valid = list(existing)
with ThreadPoolExecutor(max_workers=5) as ex:
    futures = {ex.submit(check, c, e): (c, e) for c, e in combos}
    for i, fut in enumerate(as_completed(futures), 1):
        cat, eid, status = fut.result()
        if status == 200:
            valid.append((cat, eid))
            print(f"[{i}/{len(combos)}] {cat}/{eid} ✅  (مجموع معتبر: {len(valid)})")
        elif i % 200 == 0:
            print(f"[{i}/{len(combos)}] ...  (مجموع معتبر: {len(valid)})")

valid.sort(key=lambda x: (x[0], x[1]))
with open(VALID_FILE, "w", encoding="utf-8") as f:
    json.dump(valid, f)

print(f"\n✅ {len(valid)} رویداد معتبر در {VALID_FILE} ذخیره شد.")