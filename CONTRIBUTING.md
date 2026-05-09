# Contributing to csv-datasets

Thanks for considering a contribution. This repo collects realistic, well-licensed CSV sample data for parser tests, demos, ETL benchmarks, and classroom use.

## Before you open a PR

1. **Open an issue first** if you're proposing a non-trivial new dataset, so we can agree on shape, delimiter, and licensing.
2. **Run the existing generators** (`python3 generators/make_datasets.py`) and confirm they still produce identical output.

## File conventions

- **Naming:** kebab-case with the row count in the filename, e.g. `nyc-taxi-trips-10k.csv`, `wine-quality-red-1599.csv`. Use `*-broken.csv` for intentionally malformed examples.
- **Format:** RFC 4180 by default. UTF-8 (no BOM unless the file is *demonstrating* a BOM). Quote fields only when needed. CRLF or LF — both are fine, just be consistent within a file.
- **Folders:**
  - `classic/` — well-known reference datasets (iris, titanic, wine quality)
  - `tabular/` — flat business / time-series data (orders, IoT, taxi, OHLCV, server metrics)
  - `logs/` — access logs and similar event records
  - `broken/` — deliberately malformed for validator testing
  - `generators/` — reproducible Python scripts (fixed seed)
- **Size policy:** soft cap 25 MB per file. Larger? Commit the generator only.
- **Licensing:** CC0 1.0 (or upstream license clearly noted in `CATALOG.md`). Synthetic data only — no real PII.

## Required CATALOG.md entry

```
### <filename>
- **Category:** classic | tabular | logs | broken
- **Rows:** <int> (excl. header)
- **Size:** <KB|MB>
- **Delimiter:** , | ; | \t | other
- **Header columns:** col1, col2, …
- **RFC 4180 quirks:** none | embedded-commas | quoted-quotes | BOM | mixed-types | …
- **Generation:** real | synthetic-seed-<N>
- **Suggested tool:** https://csvkit.org/<route>
- **License:** CC0-1.0 (or upstream cite)
```

## PR checklist

- [ ] New file follows naming convention
- [ ] Header row present (or absence justified for broken/)
- [ ] Validates with a reference parser (e.g. Python `csv` stdlib)
- [ ] CATALOG.md updated
- [ ] README.md catalog table updated
- [ ] License is CC0 (or upstream cited)
- [ ] No PII / no secrets

## Out of scope

- Files larger than 25 MB committed directly (use generators)
- Anything containing real customer or personal data
