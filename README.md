# csv-datasets

CSV sample files for parser tests, ETL benchmarks, classroom exercises, and the awkward edge cases (BOMs, embedded commas, leading zeros) that real-world CSVs throw at you.

Pairs with **[csvkit.org](https://csvkit.org)** — drop any file from this repo into a tool there and it's processed in your browser tab. Nothing uploaded.

License: [CC0 1.0](LICENSE) — no rights reserved.

## Sister repos

- [jsonl-datasets](https://github.com/tinytoolkit-org/jsonl-datasets) → [jsonlkit.com](https://jsonlkit.com)
- [geojson-datasets](https://github.com/tinytoolkit-org/geojson-datasets) → [geojsonkit.org](https://geojsonkit.org)
- [toml-datasets](https://github.com/tinytoolkit-org/toml-datasets) → [tomlkit.org](https://tomlkit.org)

## What's in here

- **`classic/`** — well-known reference datasets (Iris, Titanic, Wine Quality)
- **`tabular/`** — business / time-series data (orders, IoT, taxi, OHLCV, server metrics, GitHub issues)
- **`logs/`** — HTTP access logs at row scale
- **`broken/`** — deliberately malformed files for validator testing
- **`generators/`** — Python script that reproduces every synthetic file from a fixed seed

## Catalog

Row counts include the header line. The "Open in" link goes to the most useful csvkit.org page for each file.

| File | Rows | Size | Delim | What it is | Open in |
| --- | ---: | ---: | :---: | --- | --- |
| `classic/iris.csv` | 31 | 0.8 KB | `,` | The Fisher iris subset — three species, four numeric columns | [/csv-viewer](https://csvkit.org/csv-viewer) |
| `classic/titanic-891.csv` | 892 | 55.6 KB | `,` | Synthetic Titanic-shape rows with realistic missingness on Age / Cabin / Embarked | [/csv-stats](https://csvkit.org/csv-stats) |
| `classic/wine-quality-red-1599.csv` | 1,600 | 85.5 KB | `;` | UCI red-wine-quality shape, semicolon-delimited (gaussian per feature) | [/csv-stats](https://csvkit.org/csv-stats) |
| `tabular/products-with-quoting.csv` | 15 | 1.6 KB | `,` | Every RFC 4180 corner: embedded commas, escaped quotes, multi-value tags | [/csv-validator](https://csvkit.org/csv-validator) |
| `tabular/sales-with-bom-and-mixed-types.csv` | 21 | 1.3 KB | `,` | UTF-8 BOM, leading-zero zips, ISO dates, currency strings | [/csv-validator](https://csvkit.org/csv-validator) |
| `tabular/ohlcv-aapl-daily-2520.csv` | 2,521 | 127 KB | `,` | 10 years of synthetic daily OHLCV (geometric Brownian motion, weekday-only) | [/csv-stats](https://csvkit.org/csv-stats) |
| `tabular/ecommerce-orders-10k.csv` | 10,001 | 689 KB | `,` | 10k orders, naïve flatteners will fail | [/csv-to-json](https://csvkit.org/csv-to-json) |
| `tabular/nyc-taxi-trips-10k.csv` | 10,001 | 1.1 MB | `,` | NYC bbox pickups/dropoffs; fare correlated with distance and surge | [/csv-viewer](https://csvkit.org/csv-viewer) |
| `tabular/github-issues-25k.csv` | 25,001 | 4.9 MB | `,` | 25k synthetic GitHub issues, dot-flattened | [/csv-schema](https://csvkit.org/csv-schema) |
| `tabular/server-metrics-50k.csv` | 50,001 | 3.4 MB | `,` | 50k host metrics rows (20 hosts × 5 regions, 1-second cadence) | [/csv-stats](https://csvkit.org/csv-stats) |
| `tabular/iot-sensor-100k.csv` | 100,001 | 5.2 MB | `,` | 100k IoT sensor readings (~200 devices, monotonic timestamps) | [/csv-to-sql](https://csvkit.org/csv-to-sql) |
| `logs/http-access-50k.csv` | 50,001 | 6.5 MB | `,` | 50k HTTP access events with realistic status-code mix | [/csv-to-sql](https://csvkit.org/csv-to-sql) |
| `broken/broken-csv-10.csv` | 12 | 0.5 KB | `,` | Unescaped quote, unterminated string, stray comma in email | [/csv-validator](https://csvkit.org/csv-validator) |
| `broken/broken-csv-500.csv` | 501 | 26.8 KB | `,` | 500 rows, ~20% broken in mixed ways | [/csv-validator](https://csvkit.org/csv-validator) |

## Open in csvkit.org

Drop a file onto the relevant page:

- [/csv-viewer](https://csvkit.org/csv-viewer) — sortable, filterable in-browser table
- [/csv-editor](https://csvkit.org/csv-editor) — edit cells in place
- [/csv-validator](https://csvkit.org/csv-validator) — RFC 4180 sanity check
- [/csv-stats](https://csvkit.org/csv-stats) — row count, duplicate rate, per-column distribution
- [/csv-schema](https://csvkit.org/csv-schema) — infer a column-type schema
- [/csv-to-json](https://csvkit.org/csv-to-json) — convert to JSON or NDJSON
- [/csv-to-sql](https://csvkit.org/csv-to-sql) — emit batched `INSERT` for Postgres / MySQL / SQLite / SQL Server
- [/dedupe-csv](https://csvkit.org/dedupe-csv) — drop duplicate rows by any column subset
- [/csv-fake](https://csvkit.org/csv-fake) — generate your own fake CSVs

## Generators

```bash
python3 generators/make_datasets.py
```

Fixed seed (`20260509`). Re-running produces byte-identical files. Stdlib only.

## Notable datasets

- **`ohlcv-aapl-daily-2520.csv`** — proper OHLCV shape (open / high / low / close / adj_close / volume) for testing time-series tooling.
- **`nyc-taxi-trips-10k.csv`** — distance-correlated fares and lat/lng pairs for geo-aware demos.
- **`server-metrics-50k.csv`** — second-resolution metrics with occasional spikes; good for downsampling tests.
- **`wine-quality-red-1599.csv`** — semicolon-delimited (matching the original UCI file) so it exercises delimiter auto-detection.

## What this is good for

- Testing CSV parsers and writers
- RFC 4180 corner-case demos (the `products-with-quoting` and `sales-with-bom` files exist for this)
- Schema inference benchmarks
- Time-series tutorials (OHLCV / IoT / server-metrics)
- Classroom datasets without licensing headaches
- Validator stress tests (`broken/`)

## Contributing

Issues and PRs welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: open an issue first, name files `<thing>-<row-count>.csv`, keep them under 25 MB, CC0 only.

## License

CC0 1.0 Universal — see [LICENSE](LICENSE). All synthetic, no real personal data.

---

Built alongside [csvkit.org](https://csvkit.org).
