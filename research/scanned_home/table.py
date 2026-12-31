"""Share of picks per grip and condition, with 95 % Wilson ranges: python3 table.py errors.csv [half.csv]. Standard library only."""
import csv
import math
import pathlib
import sys

HOW = {r["item"]: r["how"] for r in csv.DictReader(open(pathlib.Path(__file__).with_name("plain.csv")))}


def wilson(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / 2 / n) / d, z / d * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n)
    return mid - half, mid + half


for file in sys.argv[1:]:
    rows = list(csv.DictReader(open(file)))
    print(f"\n{file}: {len(rows)} tries with {len({r['item'] for r in rows})} things")
    for condition in sorted({r["condition"] for r in rows}, key=lambda c: (c.split()[0], float((c.split() + ["0"])[1]))):
        for how in ("jaws", "cloth", "cup"):
            R = [r for r in rows if r["condition"] == condition and HOW[r["item"]] == how]
            if not R:
                continue
            k, end, hit = (sum(r[f] not in ("0", "") for r in R) for f in ("first_try", "in_the_end", "knocked_over"))
            lo, hi = wilson(k, len(R))
            print(f"{condition:13} {how:6} first try {k:3} of {len(R):3} = {100 * k / len(R):3.0f} % ({100 * lo:.0f} to {100 * hi:.0f})"
                  f"   after retries {100 * end / len(R):3.0f} %   moved something else {100 * hit / len(R):3.0f} %")
