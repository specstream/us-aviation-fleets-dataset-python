# US Aviation Fleets 2026 (FAA Registry)

The 5,000 largest aircraft fleets registered to US companies, LLCs, and non citizen corporations on the FAA Aircraft Registry (December 3, 2026), covering 56,082 validly registered aircraft including 2,260 business jets across 51 states. Each row gives the registered owner, registrant type, city and state, active aircraft counts broken down by kind (jets, business jets, large transport jets, turboprops, helicopters, piston airplanes, drones and electric aircraft, seaplanes), top manufacturers, up to five sample N numbers, newest certificate date, and direct FAA registry inquiry link.

Aviation MRO shops, parts suppliers, charter operators, insurers, aircraft lenders, and avionics vendors use this dataset to segment corporate and business jet fleets by state, fleet size, and manufacturer.

## Files

| File | Rows | Format |
|:---|:---|:---|
| `us_aviation_fleets_faa_2026.csv` | 5,000 | UTF 8 CSV with header |
| `us_aviation_fleets_faa_2026.parquet` | 5,000 | Parquet (zstd) |

## Top states by corporate fleets in this sample

| State | Fleets |
|:---|:---|
| FL | 423 |
| CA | 383 |
| TX | 379 |
| DE | 344 |
| AK | 149 |
| AZ | 138 |
| IL | 136 |
| MI | 135 |
| MT | 134 |
| OH | 130 |

## Run locally (stdlib only)

```bash
git clone https://github.com/specstream/us-aviation-fleets-dataset-python
cd us-aviation-fleets-dataset-python
python3 fleet_lookup.py --summary
python3 fleet_lookup.py --state FL --min-bizjets 2 --limit 5
```

## Quick Python lookup

```python
import pandas as pd

df = pd.read_parquet("hf://datasets/SpecStreamAI/us-aviation-fleets-faa-2026/data/us_aviation_fleets_faa_2026.parquet")
print(df[df["business_jets"] >= 3][["registered_owner", "state", "business_jets", "top_manufacturers"]].head(10))
```

## Full dataset and API access

This open sample contains the 5,000 largest corporate fleets under CC BY 4.0. The full directory of 14,876 active US company, LLC, government, and corporate fleets across 348 state, aircraft kind, and manufacturer lists is available on SpecStream with instant CSV/Excel download ($15 to $99, no account required) and live API/MCP access:

* Full directory: https://specstream.ai/data/us-aviation-fleets
* API endpoint: https://api.specstream.ai/v1/data/lists/rows
* Pricing and Pro Pass ($49/month): https://specstream.ai/pricing
* Python helper repo: https://github.com/specstream/us-aviation-fleets-dataset-python
* Kaggle mirror: https://www.kaggle.com/datasets/specstream/us-aviation-fleets-faa-2026

## Source and license

Built from the FAA Releasable Aircraft Database (Public Domain). Sample curation and documentation released under CC BY 4.0 by SpecStream (https://specstream.ai). Zero personal emails, phone numbers, or individual registrant names.
