# Field Documentation

| Column | Description |
|--------|-------------|
| `event_category` | Event category: `cv`, `ev`, `dc` |
| `event_id` | FS-World internal event ID |
| `event_short` | Short event code (e.g. "FSAE MI"), null if unknown |
| `event_name` | Full event name |
| `event_date` | Event date (ISO `YYYY-MM-DD`), approximate for `previous_chain` rows |
| `event_country` | Host country |
| `metadata_source` | `DATE_EVENTS` (exact) or `previous_chain` (approximate) |
| `university_id` | FS-World internal university ID |
| `university_name` | University name |
| `country_iso2` | Country ISO 3166-1 alpha-2 code |
| `country_name` | Country name |
| `team_class` | FS-World team class code |
| `wrl_class` | FS-World world ranking class code |
| `rank` | Overall rank at the event |
| `prev_rank` | Rank at the previous event |
| `total` | Total score |
| `penalty` | Point penalty (negative) |
| `bp` / `bp_rank` | Business Plan score / rank |
| `cost` / `cost_rank` | Cost score / rank |
| `ed` / `ed_rank` | Engineering Design score / rank |
| `sp` / `sp_rank` | Skidpad score / rank |
| `acc` / `acc_rank` | Acceleration score / rank |
| `autox` / `autox_rank` | Autocross score / rank |
| `endu` / `endu_rank` | Endurance score / rank |
| `eff` / `eff_rank` | Efficiency score / rank |
| `dv_sp` / `dv_sp_rank` | Driverless Skidpad score / rank |
| `dv_acc` / `dv_acc_rank` | Driverless Acceleration score / rank |
| `lat` / `lng` | University coordinates |

## Data Quality

### Approximate event metadata

80 archived events are not in the FS-World `DATE_EVENTS` registry.
Filter them out with:

```python
df = df[df["metadata_source"] == "DATE_EVENTS"]
```

### Reconstructed scores (old events)

Events from the early 1990s have per-discipline scores reconstructed
proportionally from `total`. For those events,
`bp_rank == cost_rank == ed_rank == rank`. Filter them out with:

```python
old = (df["bp_rank"] == df["rank"]) & (df["cost_rank"] == df["rank"]) & (df["ed_rank"] == df["rank"])
df = df[~old]
```