"""Adds up bom.csv: python3 surveyor/bom.py"""
import csv
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).with_name("bom.csv"), encoding="utf-8")))
total = {}
for r in rows:
    total[r["basis"]] = total.get(r["basis"], 0) + int(r["quantity"]) * int(r["kr each"])
print(total, "sum", sum(total.values()), "kr.")
