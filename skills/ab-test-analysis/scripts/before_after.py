#!/usr/bin/env python3
"""Compare the weeks before a change with the weeks after it.

Standard library only. For pages with too little traffic for an A/B test. The
range is widened by how much the weeks before the change moved on their own,
because ordinary weekly swings are larger than pure chance.

The CSV has one row per week with columns period, visitors, conversions, where
period is "before" or "after".

    period,visitors,conversions
    before,560,7
    after,590,12

Example
    python before_after.py weeks.csv
"""
import argparse
import csv
import math
import sys


def main(argv=None):
    ap = argparse.ArgumentParser(description="Before and after comparison by week.")
    ap.add_argument("file")
    a = ap.parse_args(argv)
    weeks = {"before": [], "after": []}
    try:
        with open(a.file, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                weeks[r["period"].strip().lower()].append((int(r["visitors"].replace(",", "")), int(r["conversions"].replace(",", ""))))
    except (OSError, KeyError, ValueError, AttributeError) as e:
        ap.error(f"could not read the weeks: {e}")
    tot = {}
    for k, v in weeks.items():
        n, c = sum(x[0] for x in v), sum(x[1] for x in v)
        if len(v) < 2 or n <= 0 or c > n:
            ap.error(f"'{k}' needs at least two weeks with valid counts")
        tot[k] = (n, c, c / n)
        print(f"{k.title():8}{len(v)} weeks  {c:,} of {n:,} = {c / n:.2%}   weekly range "
              f"{min(x[1] / x[0] for x in v if x[0]):.2%} to {max(x[1] / x[0] for x in v if x[0]):.2%}")
    (nb, cb, pb), (na, ca, pa) = tot["before"], tot["after"]
    # Overdispersion: how much more the weeks varied, inside each period, than chance alone would give.
    chi, df = 0.0, 0
    for k, v in weeks.items():
        p = tot[k][2]
        if 0 < p < 1:
            chi += sum((c - n * p) ** 2 / (n * p * (1 - p)) for n, c in v if n)
            df += len(v) - 1
    spread = max(1.0, chi / df) if df else 1.0
    se = math.sqrt((pb * (1 - pb) / nb + pa * (1 - pa) / na) * spread)
    low, high = pa - pb - 1.96 * se, pa - pb + 1.96 * se
    print(f"Change in points   {100 * (pa - pb):+.2f} (rough 95% range {100 * low:+.2f} to {100 * high:+.2f})")
    if pb:
        print(f"Relative change    {(pa - pb) / pb:+.0%}")
    print(f"Weekly swing       {spread:.1f} times what chance alone gives")
    if min(cb, ca) < 30:
        print("CHECK  Fewer than 30 conversions in one period. Treat any reading as weak.")
    if abs(na / len(weeks['after']) / (nb / len(weeks['before'])) - 1) > 0.2:
        print("CHECK  Weekly traffic moved by more than 20 percent. The mix of visitors may have changed.")
    if low > 0 or high < 0:
        print("Reading            The change is larger than normal weekly swings. The timing fits, but anything else")
        print("                   that changed in the same weeks could also explain it.")
    else:
        print("Reading            Within normal swings. This does not show that the change helped or hurt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
