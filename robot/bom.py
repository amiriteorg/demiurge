"""Adds up bom.csv: python3 robot/bom.py. "read": on the shop's own page on 31 December 2026. "search": only in a search result. "guess": ours."""

import csv
from collections import defaultdict
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).resolve().parent / "bom.csv")))
for key in ("group", "basis", "kind"):
    total = defaultdict(float)
    for r in rows:
        total[r[key]] += int(r["quantity"]) * float(r["usd each"])
    print(f"by {key}: " + ", ".join(f"{k} ${v:,.0f}" for k, v in total.items()))
print(f"together ${sum(total.values()):,.2f}, before shipping, tax and customs")
