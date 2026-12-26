#!/usr/bin/env python3
"""Score test ideas, check each against its page's traffic and lay out the quarter.

Standard library only. The CSV needs these columns. The four scores run from 1 to 5.

    idea,page,evidence,reach,impact,ease,visitors_month,baseline,lift
    Delivery cost on product page,product,5,5,4,4,40000,0.03,0.15
    Comparison table,pricing,3,3,3,3,3000,0.06,0.20

visitors_month, baseline (a fraction) and lift (relative) may be empty. The idea
is then scored but not scheduled.

Example
    python score_backlog.py ideas.csv
    python score_backlog.py ideas.csv --weeks 13 --builds-month 4
"""
import argparse
import csv
import math
import sys
from statistics import NormalDist

SCORES = ("evidence", "reach", "impact", "ease")


def per_version(p1, lift, alpha=0.05, power=0.80):
    p2 = p1 * (1 + lift)
    if not (0 < p1 < 1 and 0 < p2 < 1) or lift == 0:
        raise ValueError("baseline and lifted rate must be between 0 and 1, and lift not zero")
    za, zb = NormalDist().inv_cdf(1 - alpha / 2), NormalDist().inv_cdf(power)
    bar = (p1 + p2) / 2
    return math.ceil((za * math.sqrt(2 * bar * (1 - bar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p2 - p1) ** 2)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Score, size and schedule test ideas.")
    ap.add_argument("file")
    ap.add_argument("--weeks", type=int, default=13, help="length of the plan")
    ap.add_argument("--max-run", type=int, default=8, help="longest run time in weeks that is accepted")
    ap.add_argument("--gap", type=int, default=1, help="weeks between tests on one page")
    ap.add_argument("--builds-month", type=float, default=None, help="variants the team can build in a month")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ideas = []
    try:
        with open(a.file, encoding="utf-8-sig", newline="") as fh:
            for i, r in enumerate(csv.DictReader(fh), 2):
                d = {"idea": r["idea"].strip(), "page": r["page"].strip().lower()}
                for s in SCORES:
                    d[s] = int(r[s])
                    if not 1 <= d[s] <= 5:
                        raise ValueError(f"line {i}: {s} must be 1 to 5")
                d["total"] = sum(d[s] for s in SCORES)
                v, b, l = ((r.get(k) or "").strip().replace(",", "") for k in ("visitors_month", "baseline", "lift"))
                d["weeks"] = None
                if v and b and l and float(v) > 0:
                    d["n"] = per_version(float(b), float(l))
                    d["weeks"] = max(2, math.ceil(d["n"] * 2 / (float(v) * 12 / 52)))
                ideas.append(d)
    except (OSError, KeyError, ValueError, AttributeError) as e:
        ap.error(f"could not read the ideas: {e}")
    ideas.sort(key=lambda d: (-d["total"], -d["evidence"], -d["impact"]))
    print(f"{'#':>2}  {'Idea':36}{'Page':12}{'Ev':>3}{'Re':>3}{'Im':>3}{'Ea':>3}{'Sum':>5}{'Weeks':>7}  Note")
    free, planned, builds = {}, [], 0
    limit = a.builds_month * a.weeks * 12 / 52 if a.builds_month else None
    for i, d in enumerate(ideas, 1):
        if d["evidence"] <= 1:
            note = "research first, no evidence yet"
        elif d["weeks"] is None:
            note = "not sized (traffic, baseline or lift missing)"
        elif d["weeks"] > a.max_run:
            note = f"too little traffic for a test ({d['n']:,} per version)"
        else:
            start = free.get(d["page"], 1)
            end = start + d["weeks"] - 1
            if end > a.weeks:
                note = "fits the page, but not this period"
            elif limit is not None and builds + 1 > limit:
                note = "no build time left in this period"
            else:
                note = f"weeks {start} to {end}"
                free[d["page"]] = end + 1 + a.gap
                planned.append((start, end, d))
                builds += 1
        wk = str(d["weeks"]) if d["weeks"] else "-"
        print(f"{i:>2}  {d['idea'][:34]:36}{d['page'][:10]:12}" + "".join(f"{d[s]:>3}" for s in SCORES) + f"{d['total']:>5}{wk:>7}  {note}")
    print(f"\n{len(planned)} tests fit in {a.weeks} weeks")
    for s, e, d in sorted(planned, key=lambda x: (x[0], x[1])):
        print(f"  {'.' * (s - 1)}{'#' * (e - s + 1)}{'.' * (a.weeks - e)}  {d['page']}: {d['idea']}")
    if len({d["page"] for _, _, d in planned}) > 1:
        print("  Tests on different pages overlap here. If the same people pass both and the final metric is")
        print("  shared, run them one after the other or accept a less certain reading.")
    print("\nScores are judgements. Write the reason beside each one. Broken things are fixed now and are not in this list.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
