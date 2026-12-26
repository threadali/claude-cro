#!/usr/bin/env python3
"""List the sentences on a page that make a claim, so each can be matched with proof.

Standard library only. Reads saved HTML or plain text. It finds likely claims by
wording. It cannot tell whether they are true, and it misses claims made in pictures.

Example
    python claim_finder.py saved-page.html
"""
import argparse
import html
import re
import sys

RULES = [
    ("superlative", r"\b(?:best|leading|number one|no\.? ?1|#1|top[- ]rated|world[- ]class|award[- ]winning|fastest|cheapest|lowest|finest|most (?:trusted|popular|advanced|loved)|unrivall?ed|unbeatable|only (?:company|product|tool|brand))\b"),
    ("crowd", r"\b(?:trusted|used|loved|chosen|recommended) by\b|\bjoin\b[^.]{0,20}\d|\bthousands of\b|\bmillions of\b|\bmost teams\b"),
    ("result", r"\b\d[\d.,]*\s?(?:%|percent|x)\s*(?:\w+\s){0,2}(?:more|less|faster|higher|lower|increase|reduction|growth|off)\b|\b(?:doubles?|triples?|halves|boosts?|guarantees?d?|proven|clinically|scientifically)\b"),
    ("rating", r"\b[1-5](?:\.\d)?\s?(?:/\s?5|out of 5|stars?)\b|\b[\d,]+\s(?:reviews|ratings|testimonials)\b|\u2605"),
    ("safety", r"\b(?:secure|safe|encrypted|certified|accredited|approved|compliant|licensed|insured|GDPR|ISO \d+|SOC ?2)\b"),
    ("speed or time", r"\b(?:in|within|under)\s(?:just\s)?\d+\s?(?:seconds?|minutes?|hours?|days?)\b|\b(?:same|next)[- ]day\b|\binstant(?:ly)?\b|\b24/7\b"),
    ("history", r"\bsince (?:19|20)\d\d\b|\best(?:ablished|\.) ?(?:in )?(?:19|20)\d\d\b|\b\d+\+? years\b"),
    ("green or health", r"\b(?:eco[- ]friendly|sustainable|carbon neutral|natural|organic|non[- ]toxic|chemical[- ]free|cures?|heals?|detox)\b"),
]


def sentences(raw):
    if re.search(r"<(?:html|body|div|p|h1)\b", raw, re.I):
        raw = re.sub(r"(?is)<(script|style|noscript|template|svg)\b.*?</\1>", " ", raw)
        raw = re.sub(r"(?s)<!--.*?-->", " ", raw)
        raw = re.sub(r"(?i)</?(?:p|div|li|h[1-6]|td|th|tr|section|br|button|a|figcaption|blockquote|title|option|label)\b[^>]*>", "\n", raw)
        raw = html.unescape(re.sub(r"(?s)<[^>]+>", "", raw))
    for line in raw.splitlines():
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\d\"'])", " ".join(line.split())):
            if len(s) > 3:
                yield s


def main(argv=None):
    ap = argparse.ArgumentParser(description="List likely claims on a page.")
    ap.add_argument("file")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        with open(a.file, encoding="utf-8", errors="replace") as fh:
            raw = fh.read()
    except OSError as e:
        ap.error(str(e))
    seen = {}
    for s in sentences(raw):
        kinds = [k for k, rx in RULES if re.search(rx, s, re.I)]
        if kinds:
            seen.setdefault(s, [kinds, 0])[1] += 1
    counts = {}
    for i, (s, (kinds, n)) in enumerate(seen.items(), 1):
        for k in kinds:
            counts[k] = counts.get(k, 0) + 1
        print(f"{i:>3}. [{', '.join(kinds)}]{f' x{n}' if n > 1 else ''}  {s[:220]}")
    print(f"\n{len(seen)} sentences to match with proof. " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda x: -x[1])))
    print("Read each one in place. Add claims made in pictures, badges and video by hand.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
