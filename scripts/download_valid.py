import requests
import json
import time
from pathlib import Path

OUTPUT_DIR = Path("fs_world_data")
OUTPUT_DIR.mkdir(exist_ok=True)
VALID_FILE = "valid_events.json"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

with open(VALID_FILE, encoding="utf-8") as f:
    events = json.load(f)

events.sort(key=lambda x: (x[0], x[1]))
print(f"دانلود {len(events)} رویداد معتبر...\n")

for i, (cat, eid) in enumerate(events, 1):
    filepath = OUTPUT_DIR / f"{cat}_{eid}.json"
    if filepath.exists():
        continue
    print(f"[{i}/{len(events)}] {cat}/{eid} ...", end=" ", flush=True)
    url = f"https://fs-world.org/ranking/{cat}/{eid}/data"
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                data = r.json()
                if data.get("list"):
                    with open(filepath, "w", encoding="utf-8") as f:
                        json.dump(data, f, ensure_ascii=False, indent=2)
                    print(f"✅ {len(data['list'])} تیم")
                else:
                    print("خالی")
                break
            else:
                print(f"❌ {r.status_code}")
                break
        except Exception as e:
            if attempt < 2:
                time.sleep(3)
            else:
                print(f"⚠️ {e}")
    time.sleep(1.5)