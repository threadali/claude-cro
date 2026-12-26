#!/usr/bin/env python3
"""Compare a money metric per visitor between two versions, such as revenue per visitor.

Standard library only. Welch test with a normal approximation, which needs
thousands of visitors in each version because most of them spend nothing.

From summaries (standard deviation must include the visitors who spent nothing)
    python money_test.py --n-a 10480 --mean-a 2.41 --sd-a 15.2 --n-b 10391 --mean-b 2.38 --sd-b 14.1

From order files (one order value per line) plus the visitor counts
    python money_test.py --n-a 10480 --orders-a a.txt --n-b 10391 --orders-b b.txt
"""
import argparse
import math
import sys
from statistics import NormalDist


def from_orders(path, n):
    with open(path, encoding="utf-8-sig") as fh:
        v = [float(x.strip().replace(",", "")) for x in fh if x.strip()]
    if len(v) > n:
        raise ValueError("more orders than visitors")
    mean = sum(v) / n
    var = (sum((x - mean) ** 2 for x in v) + (n - len(v)) * mean ** 2) / (n - 1)
    top = max(v) / sum(v) if v and sum(v) else 0
    return mean, math.sqrt(var), len(v), top


def main(argv=None):
    ap = argparse.ArgumentParser(description="Compare revenue per visitor between two versions.")
    for s in "ab":
        ap.add_argument(f"--n-{s}", type=int, required=True)
        ap.add_argument(f"--mean-{s}", type=float)
        ap.add_argument(f"--sd-{s}", type=float)
        ap.add_argument(f"--orders-{s}")
    a = vars(ap.parse_args(argv))
    res = {}
    for s in "ab":
        n = a[f"n_{s}"]
        if n < 2:
            ap.error("each version needs visitors")
        try:
            if a[f"orders_{s}"]:
                m, sd, k, top = from_orders(a[f"orders_{s}"], n)
                print(f"Version {s.upper()}   {k:,} orders from {n:,} visitors, {m:.3f} per visitor, sd {sd:.2f}, average order {m * n / k if k else 0:.2f}")
                if top > 0.05:
                    print(f"CHECK       The largest order is {top:.0%} of version {s.upper()}'s revenue. Read the result with and without it.")
            elif a[f"mean_{s}"] is not None and a[f"sd_{s}"] is not None:
                m, sd = a[f"mean_{s}"], a[f"sd_{s}"]
                print(f"Version {s.upper()}   {m:.3f} per visitor from {n:,} visitors, sd {sd:.2f}")
            else:
                ap.error(f"version {s.upper()} needs --orders-{s}, or both --mean-{s} and --sd-{s}")
        except (OSError, ValueError) as e:
            ap.error(str(e))
        res[s] = (n, m, sd)
    (na, ma, sa), (nb, mb, sb) = res["a"], res["b"]
    se = math.sqrt(sa ** 2 / na + sb ** 2 / nb)
    if not se:
        ap.error("the standard deviations cannot both be zero")
    d = mb - ma
    p = 2 * (1 - NormalDist().cdf(abs(d) / se))
    print(f"Difference  {d:+.3f} per visitor (95% interval {d - 1.96 * se:+.3f} to {d + 1.96 * se:+.3f})")
    if ma:
        print(f"Relative    {d / ma:+.1%} (interval {(d - 1.96 * se) / ma:+.1%} to {(d + 1.96 * se) / ma:+.1%})")
    print(f"p value     {p:.4f}")
    if p >= 0.05:
        print("Reading     No detectable difference. If the interval still includes a loss that would matter,")
        print("            say that the money effect is unknown, not that it is unchanged.")
    else:
        print(f"Reading     Version {'B' if d > 0 else 'A'} earns more per visitor, provided the validity checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
