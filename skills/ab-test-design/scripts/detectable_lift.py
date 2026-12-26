#!/usr/bin/env python3
"""The smallest lift a test can detect in a fixed number of weeks, and sample sizes for money metrics.

Standard library only. Two sided test, equal split.

Examples
    python detectable_lift.py --baseline 0.04 --daily-visitors 600
    python detectable_lift.py --mean 2.41 --sd 18.5 --daily-visitors 1500 --mde 0.10

    --baseline        current conversion rate as a fraction
    --mean, --sd      average and standard deviation per visitor of a money metric,
                      counting visitors who spent nothing as zero
    --mde             relative lift to size for (money metric only)
    --daily-visitors  visitors a day entering the test, all versions together
    --weeks           longest run time to show (default 8)
"""
import argparse
import math
import sys
from statistics import NormalDist


def n_rate(p1, lift, z_a, z_b):
    p2 = p1 * (1 + lift)
    bar = (p1 + p2) / 2
    top = z_a * math.sqrt(2 * bar * (1 - bar)) + z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return top ** 2 / (p2 - p1) ** 2


def lift_for(p1, n, z_a, z_b):
    """Smallest relative lift that needs no more than n visitors in each version."""
    low, high = 1e-6, min(20.0, (1 / p1 - 1) * 0.999)
    if n_rate(p1, high, z_a, z_b) > n:
        return None
    for _ in range(80):
        mid = (low + high) / 2
        if n_rate(p1, mid, z_a, z_b) > n:
            low = mid
        else:
            high = mid
    return high


def main(argv=None):
    ap = argparse.ArgumentParser(description="Smallest detectable lift for a fixed run time.")
    ap.add_argument("--baseline", type=float)
    ap.add_argument("--mean", type=float)
    ap.add_argument("--sd", type=float)
    ap.add_argument("--mde", type=float)
    ap.add_argument("--daily-visitors", type=float, required=True)
    ap.add_argument("--variants", type=int, default=2)
    ap.add_argument("--weeks", type=int, default=8)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--power", type=float, default=0.80)
    a = ap.parse_args(argv)
    if a.variants < 2 or a.daily_visitors <= 0:
        ap.error("--variants must be 2 or more and --daily-visitors above zero")
    z_a = NormalDist().inv_cdf(1 - a.alpha / (a.variants - 1) / 2)
    z_b = NormalDist().inv_cdf(a.power)
    money = a.mean is not None and a.sd is not None
    if not money and not (a.baseline and 0 < a.baseline < 1):
        ap.error("give --baseline between 0 and 1, or --mean and --sd")
    if money and (a.mean <= 0 or a.sd <= 0):
        ap.error("--mean and --sd must be above zero")
    print(f"{'Weeks':>5}{'Per version':>14}   Smallest relative lift it can detect")
    for w in range(1, a.weeks + 1):
        n = a.daily_visitors * 7 * w / a.variants
        lift = (z_a + z_b) * a.sd * math.sqrt(2 / n) / a.mean if money else lift_for(a.baseline, n, z_a, z_b)
        note = "   (under two weeks, do not plan on it)" if w == 1 else ""
        print(f"{w:>5}{int(n):>14,}   {'out of reach' if lift is None else format(lift, '+.0%')}{note}")
    if money and a.mde:
        n = math.ceil(2 * ((z_a + z_b) * a.sd / (a.mean * a.mde)) ** 2)
        days = math.ceil(n * a.variants / a.daily_visitors)
        print(f"\nTo detect {a.mde:+.0%} on the money metric: {n:,} visitors per version, {days:,} days of traffic")
    return 0


if __name__ == "__main__":
    sys.exit(main())
