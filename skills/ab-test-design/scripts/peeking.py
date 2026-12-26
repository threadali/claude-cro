#!/usr/bin/env python3
"""How often two identical versions produce a "winner" when a test is read several times.

Standard library only. Simulates tests in which A and B are truly the same and
somebody stops at the first reading under --alpha. Assumes equally spaced looks,
steady traffic, an equal split and counts large enough for the normal
approximation. The seed is fixed, so the same options give the same answer.

Examples
    python peeking.py --looks 14
    python peeking.py --looks 4 --alpha 0.05 --runs 40000
"""
import argparse
import math
import random
import sys
from statistics import NormalDist


def false_winner_rate(looks, alpha, runs, seed=1):
    limit = NormalDist().inv_cdf(1 - alpha / 2)
    rng = random.Random(seed)
    hits = 0
    for _ in range(runs):
        total = 0.0
        for k in range(1, looks + 1):
            total += rng.gauss(0, 1)
            if abs(total) / math.sqrt(k) > limit:
                hits += 1
                break
    return hits / runs


def main(argv=None):
    ap = argparse.ArgumentParser(description="False winner rate when a test is read repeatedly.")
    ap.add_argument("--looks", type=int, required=True)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--runs", type=int, default=20000)
    a = ap.parse_args(argv)
    if a.looks < 1 or a.runs < 1000 or not 0 < a.alpha < 1:
        ap.error("--looks must be 1 or more, --runs 1000 or more, --alpha between 0 and 1")
    r = false_winner_rate(a.looks, a.alpha, a.runs)
    margin = 1.96 * math.sqrt(r * (1 - r) / a.runs)
    print(f"Looks                      {a.looks}, stopping at the first p value under {a.alpha:g}")
    print(f"False winner or loser      {r:.1%} of tests with no real difference (simulation error {margin:.1%})")
    print(f"Meant to be                {a.alpha:.1%}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
