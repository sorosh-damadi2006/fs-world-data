# FS-World Data Analysis

Scripts and processed data from [FS-World](https://fs-world.org) for
Formula Student team analysis.

## Data Source

All data is scraped from `fs-world.org` and is subject to the
**FS-World Data License – Version 1.0**.
Commercial use is prohibited. Please respect the original source.

## Contents

- `scripts/` — extraction and processing pipeline
- `data/fs_world_all_data.csv` — consolidated dataset
- `docs/fields.md` — field-by-field documentation

## Pipeline

```bash
pip install -r requirements.txt

# 1. Discover which event IDs actually exist
python scripts/fast_scan.py

# 2. Download event data (JSON)
python scripts/download_valid.py

# 3. Add event names and dates
python scripts/enrich_events.py

# 4. Build the consolidated CSV
python scripts/build_csv.py
```

## Dataset Snapshot

- Rows: 149,774
- Events: 423 (242 CV, 159 EV, 22 DC)
- Columns: 39
- Metadata source: 383 events from `DATE_EVENTS`, 80 from `previous_chain`

## License

- Code: MIT (see `LICENSE`)
- Data: FS-World Data License v1.0 (see `DATA_LICENSE.md`)