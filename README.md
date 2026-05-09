# CSV Datasets

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0--1.0-lightgrey.svg)](https://creativecommons.org/publicdomain/zero/1.0/) [![Try it in csvkit.org →](https://img.shields.io/badge/Try%20it%20in-csvkit.org%20%E2%86%92-blue)](https://csvkit.org) [![Spec: RFC 4180](https://img.shields.io/badge/Spec-RFC%204180-green)](https://datatracker.ietf.org/doc/html/rfc4180)

A collection of high-quality, real-world, and synthetic CSV datasets for testing parsers, validators, and data pipelines.

## Why this exists

CSV is deceptively simple. While RFC 4180 defines the standard, real-world implementations vary wildly. Developers often encounter Byte Order Marks (BOMs), inconsistent quoting, mixed data types within columns, and non-standard delimiters that break fragile parsers. This repository provides a spectrum of files—from perfectly clean classic datasets to intentionally malformed files—to ensure your CSV logic is robust.

Every file in this repository is paired with the tools at [csvkit.org](https://csvkit.org). This allows developers to verify their own parser's output against a known-good browser-based implementation. Because csvkit.org processes all data locally in the browser, you can drag and drop these samples to inspect schemas, generate SQL, or validate integrity without your data ever leaving your machine.

## Folder structure

* `classic/`: Standard datasets frequently used in machine learning and statistics.
* `tabular/`: Structured data mimicking business exports, ecommerce, and financial records.
* `logs/`: High-volume event data such as HTTP access logs.
* `broken/`: Intentionally malformed files to test error handling and validation logic.
* `generators/`: Scripts used to reproduce synthetic datasets from fixed seeds.

## Catalog

| File | Rows | Size | What it is | Delimiter | Suggested tool |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `classic/iris.csv` | 31 | 818 B | Fisher's Iris dataset (subset) | `,` | [`/csv-viewer`](https://csvkit.org/csv-viewer) |
| `classic/titanic-891.csv` | 892 | 55.6 KB | Passenger manifest for the RMS Titanic | `,` | [`/csv-stats`](https://csvkit.org/csv-stats) |
| `classic/wine-quality-red-1599.csv` | 1,600 | 85.5 KB | Physiochemical properties of red wine | `;` | [`/csv-to-json`](https://csvkit.org/csv-to-json) |
| `tabular/products-with-quoting.csv` | 15 | 1.5 KB | Catalog items with complex quoted descriptions | `,` | [`/csv-editor`](https://csvkit.org/csv-editor) |
| `tabular/sales-with-bom-and-mixed-types.csv` | 21 | 1.2 KB | Sales data featuring a UTF-8 BOM and numeric strings | `,` | [`/csv-validator`](https://csvkit.org/csv-validator) |
| `tabular/ohlcv-aapl-daily-2520.csv` | 2,521 | 127.1 KB | Daily Apple Inc. (AAPL) stock price history | `,` | [`/csv-stats`](https://csvkit.org/csv-stats) |
| `tabular/ecommerce-orders-10k.csv` | 10,001 | 689.2 KB | Synthetic retail order history | `,` | [`/csv-schema`](https://csvkit.org/csv-schema) |
| `tabular/nyc-taxi-trips-10k.csv` | 10,001 | 1.1 MB | Sample of New York City taxi trip records | `,` | [`/csv-to-sql`](https://csvkit.org/csv-to-sql) |
| `tabular/github-issues-25k.csv` | 25,001 | 4.9 MB | Flattened issue tracking data | `,` | [`/csv-to-sql`](https://csvkit.org/csv-to-sql) |
| `tabular/server-metrics-50k.csv` | 50,001 | 3.3 MB | Time-series CPU and RAM utilization logs | `,` | [`/csv-stats`](https://csvkit.org/csv-stats) |
| `tabular/iot-sensor-100k.csv` | 100,001 | 5.1 MB | High-frequency telemetry from environmental sensors | `,` | [`/csv-to-sql`](https://csvkit.org/csv-to-sql) |
| `logs/http-access-50k.csv` | 50,001 | 6.5 MB | Structured web server access logs | `,` | [`/csv-stats`](https://csvkit.org/csv-stats) |
| `broken/broken-csv-10.csv` | 12 | 548 B | CSV with uneven column counts and unclosed quotes | `,` | [`/csv-validator`](https://csvkit.org/csv-validator) |
| `broken/broken-csv-500.csv` | 501 | 26.7 KB | Larger file containing various structural syntax errors | `,` | [`/csv-validator`](https://csvkit.org/csv-validator) |

## Open in csvkit.org

You can use these datasets immediately by dragging them into the interface at [csvkit.org](https://csvkit.org). The site provides specific routes for different operations:

* `/csv-viewer`: Quick inspection and grid view.
* `/csv-editor`: Inline editing and cell manipulation.
* `/csv-validator`: Structural integrity and RFC 4180 compliance checks.
* `/csv-stats`: Summary statistics, unique counts, and distribution analysis.
* `/csv-schema`: Automatic SQL table definition and JSON schema inference.
* `/csv-to-json`: Conversion to nested or flat JSON/JSONL.
* `/csv-to-sql`: Generation of `INSERT` or `UPSERT` statements for major databases.
* `/dedupe-csv`: Row de-duplication based on specific column keys.
* `/csv-fake`: Generate your own synthetic data using the same engine as these files.

## What this is good for

* **Parser tests**: Benchmarking the speed and accuracy of CSV libraries.
* **RFC 4180 corner-case demos**: Handling newlines in quoted fields and escape sequences.
* **Classroom exercises**: Clean datasets for teaching data analysis and SQL.
* **ETL benchmarks**: Testing the throughput of data ingestion pipelines.
* **Schema-inference tests**: Validating tools that automatically detect types (Int, Float, Date).
* **Validator workouts**: Stress-testing CSV linters and repair tools.
* **Time-series demos**: Real-world scenarios using `ohlcv`, `iot-sensor`, and `server-metrics`.
* **Classic ML datasets**: Out-of-the-box files for quick model prototyping.

## Notable datasets

* `ohlcv-aapl-daily-2520.csv`: Ideal for testing time-series parsing and financial charting.
* `nyc-taxi-trips-10k.csv`: Contains diverse types including timestamps, coordinates, and currencies.
* `server-metrics-50k.csv`: Perfect for testing high-volume data aggregation and statistical summaries.
* `wine-quality-red-1599.csv`: A rare semi-colon delimited file useful for testing delimiter auto-detection.
* `titanic-891.csv`: The gold standard for testing handling of missing values (NaN) and categorical data.

## Generators

The synthetic datasets in `tabular/` and `logs/` are produced using the script located at `generators/make_datasets.py`. This script uses a fixed random seed to ensure that anyone can regenerate the exact same byte-for-byte files.

To regenerate the datasets, run:
```bash
python3 generators/make_datasets.py
```

## Sister repos

* [jsonl-datasets](https://github.com/tinytoolkit-org/jsonl-datasets) · Paired with [jsonlkit.com](https://jsonlkit.com)
* [geojson-datasets](https://github.com/tinytoolkit-org/geojson-datasets) · Paired with [geojsonkit.com](https://geojsonkit.com)
* [toml-datasets](https://github.com/tinytoolkit-org/toml-datasets) · Paired with [tomlkit.com](https://tomlkit.com)

## Contributing

We welcome contributions of new datasets, especially those that highlight edge cases in CSV parsing. Please ensure that all contributed data is synthetic or public domain. Refer to `CONTRIBUTING.md` for formatting guidelines and folder placement.

## License

This repository is licensed under the CC0 1.0 Universal license. All data is either classic public domain material or synthetically generated. No personally identifiable information (PII) is included in any dataset.

---
Built alongside [csvkit.org](https://csvkit.org).
