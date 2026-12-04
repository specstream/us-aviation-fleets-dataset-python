"""Look up US company aircraft fleets in the FAA registry sample: largest fleets by state, aircraft kind and
manufacturer, and a search by owner name. Python 3.9 or newer, standard library only.

    python3 fleet_lookup.py states
    python3 fleet_lookup.py top --state TX --kind helicopters --min 5
    python3 fleet_lookup.py make Gulfstream --state FL
    python3 fleet_lookup.py search "air methods"
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "us_corporate_aviation_fleets_faa_2026.csv"
KINDS = {
    "jets": "jets", "business-jets": "business_jets", "large-transport-jets": "large_transport_jets",
    "turboprops": "turboprops", "helicopters": "helicopters", "piston": "piston_airplanes",
    "drones": "drones_and_electric_aircraft", "seaplanes": "seaplanes_and_amphibians", "all": "active_aircraft",
}


def load(path: Path = DATA) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for col in KINDS.values():
            r[col] = int(r[col] or 0)
    return rows


def top(rows: list[dict], state: str = "", kind: str = "all", minimum: int = 1, limit: int = 25) -> list[dict]:
    col = KINDS[kind]
    pick = [r for r in rows if (not state or r["state"] == state.upper()) and r[col] >= minimum]
    return sorted(pick, key=lambda r: (-r[col], -r["active_aircraft"], r["registered_owner"]))[:limit]


def make(rows: list[dict], name: str, state: str = "", limit: int = 25) -> list[dict]:
    want = name.lower()
    pick = [r for r in rows if want in r["top_manufacturers"].lower() and (not state or r["state"] == state.upper())]
    return sorted(pick, key=lambda r: (-r["active_aircraft"], r["registered_owner"]))[:limit]


def search(rows: list[dict], words: str, limit: int = 25) -> list[dict]:
    want = words.lower()
    return [r for r in rows if want in r["registered_owner"].lower()][:limit]


def show(rows: list[dict], col: str = "active_aircraft") -> None:
    for r in rows:
        print(f"{r[col]:>6}  {r['registered_owner'][:44]:<44}  {r['city']}, {r['state']:<2}  {r['top_manufacturers']}")
    if not rows:
        print("no fleet matches")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("states")
    t = sub.add_parser("top")
    t.add_argument("--state", default="")
    t.add_argument("--kind", default="all", choices=sorted(KINDS))
    t.add_argument("--min", type=int, default=1)
    t.add_argument("--limit", type=int, default=25)
    m = sub.add_parser("make")
    m.add_argument("name")
    m.add_argument("--state", default="")
    s = sub.add_parser("search")
    s.add_argument("words")
    a = ap.parse_args(argv)
    rows = load()
    if a.cmd == "states":
        fleets, aircraft = Counter(), Counter()
        for r in rows:
            fleets[r["state"]] += 1
            aircraft[r["state"]] += r["active_aircraft"]
        for st, n in fleets.most_common():
            print(f"{st}  {n:>5} fleets  {aircraft[st]:>6} aircraft")
    elif a.cmd == "top":
        show(top(rows, a.state, a.kind, a.min, a.limit), KINDS[a.kind])
    elif a.cmd == "make":
        show(make(rows, a.name, a.state))
    else:
        show(search(rows, a.words))
    return 0


if __name__ == "__main__":
    sys.exit(main())
