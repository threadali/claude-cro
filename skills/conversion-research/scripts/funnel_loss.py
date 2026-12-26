#!/usr/bin/env python3
"""Work out where a funnel loses people, and which group loses more.

Standard library only. The input is a CSV with one row per step, in order.
The first column is the step name. Every other column is a count of people,
either one total or one column per group (phone, desktop, a source).

    step,phone,desktop
    Sales page,12000,6000
    Enrol clicked,1300,800
    Payment page,820,480
    Paid,90,220

Example
    python funnel_loss.py funnel.csv
    python funnel_loss.py --steps "Sales page=18000,Enrol=2100,Payment page=1300,Paid=310"
"""
import argparse
import csv
import math
import sys
from statistics import NormalDist


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        rows = [r for r in csv.reader(fh) if any(c.strip() for c in r)]
    head = [c.strip() for c in rows[0]]
    names = [r[0].strip() for r in rows[1:]]
    cols = {head[i]: [int(float(r[i].replace(",", "").replace(" ", ""))) for r in rows[1:]] for i in range(1, len(head))}
    return names, cols


def p_value(c1, n1, c2, n2):
    """Two sided z test on two proportions."""
    pooled = (c1 + c2) / (n1 + n2)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
    return 2 * (1 - NormalDist().cdf(abs(c1 / n1 - c2 / n2) / se)) if se else 1.0


def check(names, cols):
    if len(names) < 2:
        raise ValueError("at least two steps are needed")
    for g, v in cols.items():
        for i in range(1, len(v)):
            if v[i] > v[i - 1]:
                print(f"CHECK  {g}: '{names[i]}' has more people than '{names[i - 1]}'. The steps are out of order,")
                print("       people can enter midway, or one of the events is counted twice.")


def show(names, cols):
    total = [sum(v[i] for v in cols.values()) for i in range(len(names))]
    lost_all = total[0] - total[-1]
    print(f"{'Step':28}{'People':>10}{'From last':>11}{'From start':>12}{'Lost':>10}{'Share of loss':>15}")
    for i, n in enumerate(names):
        if i == 0:
            print(f"{n[:27]:28}{total[0]:>10,}")
            continue
        lost = total[i - 1] - total[i]
        r1 = total[i] / total[i - 1] if total[i - 1] else 0
        r0 = total[i] / total[0] if total[0] else 0
        sh = lost / lost_all if lost_all else 0
        print(f"{n[:27]:28}{total[i]:>10,}{r1:>11.1%}{r0:>12.1%}{lost:>10,}{sh:>15.0%}")
    if len(cols) < 2:
        print("\nskipped: group comparison (only one column of counts)")
        return
    print("\nGroups at each step (rate from the step before)")
    for i in range(1, len(names)):
        rates = {g: (v[i], v[i - 1]) for g, v in cols.items() if v[i - 1] > 0 and v[i] <= v[i - 1]}
        if len(rates) < 2:
            continue
        best = max(rates, key=lambda g: rates[g][0] / rates[g][1])
        bc, bn = rates[best]
        print(f"  {names[i]}")
        for g, (c, n) in rates.items():
            line = f"    {g[:18]:20}{c:>9,} of {n:<9,}{c / n:>7.1%}"
            if g != best:
                p = p_value(c, n, bc, bn)
                gap = round(n * bc / bn - c)
                if min(c, bc) < 30:
                    note = "fewer than 30 completions, too thin to read"
                elif p < 0.01:
                    note = f"behind {best} by {gap:,} people, unlikely to be chance (p {p:.3f})"
                else:
                    note = f"no clear gap to {best} (p {p:.3f})"
                line += "   " + note
            print(line)
    print("\nThe gap in people shows the size of the difference. It is not a forecast, because groups")
    print("differ in intent as well as in what the page does to them.")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Find where a funnel loses people.")
    ap.add_argument("file", nargs="?")
    ap.add_argument("--steps", help='"Name=count,Name=count" in order, instead of a file')
    a = ap.parse_args(argv)
    try:
        if a.steps:
            pairs = [p.rsplit("=", 1) for p in a.steps.split(",")]
            names, cols = [p[0].strip() for p in pairs], {"all": [int(p[1]) for p in pairs]}
        elif a.file:
            names, cols = read_csv(a.file)
        else:
            ap.error("give a CSV file or --steps")
        check(names, cols)
        show(names, cols)
    except (ValueError, IndexError, OSError) as e:
        ap.error(f"could not read the steps: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
