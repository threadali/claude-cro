#!/usr/bin/env python3
"""Find what really differs between plans, and work out the billed totals.

Standard library only. The CSV has a feature per row and a plan per column.
Two optional rows are used for the money check: "price monthly" (the monthly
price when billed monthly) and "price yearly" (the total billed once a year).

    feature,Solo,Team,Agency
    price monthly,12,29,79
    price yearly,120,290,790
    Users,1,5,20
    Invoices,yes,yes,yes

Example
    python plan_diff.py plans.csv
"""
import argparse
import csv
import re
import sys


def num(s):
    m = re.search(r"\d[\d,]*\.?\d*", s)
    return float(m.group().replace(",", "")) if m else None


def main(argv=None):
    ap = argparse.ArgumentParser(description="Show the rows that differ between plans and the billed totals.")
    ap.add_argument("file")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        with open(a.file, encoding="utf-8-sig", newline="") as fh:
            rows = [[c.strip() for c in r] for r in csv.reader(fh) if any(c.strip() for c in r)]
    except OSError as e:
        ap.error(str(e))
    plans = rows[0][1:]
    if len(plans) < 2:
        ap.error("at least two plan columns are needed")
    body = [(r[0], (r[1:] + [""] * len(plans))[:len(plans)]) for r in rows[1:]]
    price = {n.lower(): v for n, v in body if n.lower() in {"price monthly", "price yearly"}}
    feats = [(n, v) for n, v in body if n.lower() not in {"price monthly", "price yearly"}]
    same = [n for n, v in feats if len({x.lower() for x in v}) == 1]
    diff = [(n, v) for n, v in feats if len({x.lower() for x in v}) > 1]
    print(f"{len(feats)} features across {len(plans)} plans. {len(diff)} differ, {len(same)} are the same in every plan.")
    print("\nRows that differ")
    width = max([14] + [min(24, len(p) + 2) for p in plans])
    print(f"  {'':32}" + "".join(f"{p[:width - 2]:{width}}" for p in plans))
    for n, v in diff:
        print(f"  {n[:30]:32}" + "".join(f"{(x or '-')[:width - 2]:{width}}" for x in v))
    print("\nChanges from one plan to the next")
    for i in range(1, len(plans)):
        ch = [n for n, v in diff if v[i].lower() != v[i - 1].lower()]
        print(f"  {plans[i - 1]} to {plans[i]}: {len(ch)}" + (f" ({', '.join(ch[:6])}{', ...' if len(ch) > 6 else ''})" if ch else "   NOTHING CHANGES, the step up has no reason"))
    if same:
        print(f"\nSame everywhere, say once as 'All plans include'\n  {', '.join(same)}")
    if price:
        print("\nMoney")
        for i, p in enumerate(plans):
            m = num(price.get("price monthly", [""] * len(plans))[i])
            y = num(price.get("price yearly", [""] * len(plans))[i])
            if m is None and y is None:
                print(f"  {p}: no price given")
                continue
            line = f"  {p}: "
            if m is not None:
                line += f"{m:,.2f} a month, {m * 12:,.2f} over 12 months. "
            if y is not None:
                line += f"Yearly bill {y:,.2f}, which is {y / 12:,.2f} a month"
                if m:
                    save = m * 12 - y
                    line += f", {'saves' if save >= 0 else 'COSTS MORE by'} {abs(save):,.2f} ({abs(save) / (m * 12):.0%})"
            print(line)
    else:
        print("\nskipped: billed totals (no 'price monthly' or 'price yearly' row)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
