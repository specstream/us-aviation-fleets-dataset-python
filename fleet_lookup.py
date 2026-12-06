#!/usr/bin/env python3
"""Filter the 5,000 row US corporate aviation fleets dataset (stdlib only)."""
import argparse
import csv
from collections import Counter
from pathlib import Path

DATA = Path(__file__).parent / "data" / "us_aviation_fleets_faa_2026.csv"


def main() -> None:
    p = argparse.ArgumentParser(description="Query US FAA aviation fleets")
    p.add_argument("--state", help="Two letter state code, e.g. TX")
    p.add_argument("--make", help="Manufacturer substring, e.g. Gulfstream")
    p.add_argument("--min-bizjets", type=int, default=0)
    p.add_argument("--limit", type=int, default=15)
    p.add_argument("--summary", action="store_true")
    args = p.parse_args()

    with open(DATA, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    if args.summary:
        for st, cnt in Counter(r["state"] for r in rows).most_common(20):
            print(f"{st}\t{cnt}")
        return

    out = []
    for r in rows:
        if args.state and r["state"].upper() != args.state.upper():
            continue
        if args.make and args.make.lower() not in r["top_manufacturers"].lower():
            continue
        if int(r["business_jets"] or 0) < args.min_bizjets:
            continue
        out.append(r)

    for r in out[: args.limit]:
        print(f"{r['state']} | {r['registered_owner']} | aircraft={r['active_aircraft']} | bizjets={r['business_jets']} | {r['top_manufacturers']}")
    print(f"Matched {len(out)} of {len(rows)} fleets")


if __name__ == "__main__":
    main()
