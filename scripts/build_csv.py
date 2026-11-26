"""Build a single readable CSV from all downloaded JSON files."""
import json
import csv
from pathlib import Path

INPUT_DIR = Path("fs_world_data")
META_FILE = "event_metadata.json"
OUTPUT_FILE = "fs_world_all_data.csv"


def main():
    with open(META_FILE, encoding="utf-8") as f:
        meta_map = json.load(f)

    all_rows = []
    for filepath in sorted(INPUT_DIR.glob("*.json")):
        if filepath.name.startswith("_"):
            continue
        try:
            category, event_id_str = filepath.stem.split("_", 1)
            event_id = int(event_id_str)
        except ValueError:
            continue

        with open(filepath, encoding="utf-8") as f:
            data = json.load(f)

        meta = meta_map.get(f"{category}_{event_id}") or {}
        event_name = meta.get("name")
        event_date = meta.get("date")
        event_short = meta.get("short")
        event_country = meta.get("country")
        metadata_source = meta.get("source")

        for team in data.get("list", []):
            row = {
                "event_category": category,
                "event_id": event_id,
                "event_short": event_short,
                "event_name": event_name,
                "event_date": event_date,
                "event_country": event_country,
                "metadata_source": metadata_source,
                "university_id": team.get("university_id"),
                "university_name": team.get("university_name"),
                "country_iso2": team.get("country_iso2"),
                "country_name": team.get("country_name"),
                "team_class": team.get("team_class"),
                "wrl_class": team.get("wrl_class"),
                "rank": team.get("rank"),
                "prev_rank": team.get("prev_rank"),
                "total": team.get("total"),
                "penalty": team.get("penalty"),
                "bp": team.get("bp"), "bp_rank": team.get("bp_rank"),
                "cost": team.get("cost"), "cost_rank": team.get("cost_rank"),
                "ed": team.get("ed"), "ed_rank": team.get("ed_rank"),
                "sp": team.get("sp"), "sp_rank": team.get("sp_rank"),
                "acc": team.get("acc"), "acc_rank": team.get("acc_rank"),
                "autox": team.get("autox"), "autox_rank": team.get("autox_rank"),
                "endu": team.get("endu"), "endu_rank": team.get("endu_rank"),
                "eff": team.get("eff"), "eff_rank": team.get("eff_rank"),
                "dv_sp": team.get("dv_sp"), "dv_sp_rank": team.get("dv_sp_rank"),
                "dv_acc": team.get("dv_acc"), "dv_acc_rank": team.get("dv_acc_rank"),
                "lat": team.get("lat"),
                "lng": team.get("lng"),
            }
            all_rows.append(row)

    if not all_rows:
        print("No data found.")
        return

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(all_rows[0].keys()))
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"Wrote {len(all_rows)} rows to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()