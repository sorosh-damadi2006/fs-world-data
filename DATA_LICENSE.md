# FS-World Data License – Version 1.0

Original source: https://fs-world.org

## Summary

- Non-commercial use: allowed
- Commercial use: prohibited
- Attribution: required
- Competing with the original service: prohibited

This project is built solely for academic analysis by Formula Student
teams. Any use of the data must credit **FS-World.org** and reference the
**FS-World Data License – Version 1.0**.

## Data Quality Note

- 383 of 423 events carry exact names and dates from the FS-World
  `DATE_EVENTS` registry.
- 80 archived events are not in `DATE_EVENTS`. Their `event_name` and
  `event_date` are inferred from the `previous` chain and marked
  `metadata_source = "previous_chain"`. Treat those as approximate.
- Very old events (early 1990s) have reconstructed (proportional) scores.
  See `docs/fields.md` for filtering guidance.