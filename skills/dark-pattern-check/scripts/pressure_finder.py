#!/usr/bin/env python3
"""Point at wording and code that may pressure or mislead, in a saved HTML page.

Standard library only. No network. With --compare it also shows which pressure
lines changed between two saved copies, for example before and after a reload in
a new private window. A countdown that starts again is the usual find.

Examples
    python pressure_finder.py page.html
    python pressure_finder.py first.html --compare second.html
"""
import argparse
import html
import re
import sys

RULES = [
    ("time pressure", r"\b(?:ends? (?:in|soon|today|tonight)|hurry|last chance|limited time|expires?|act now|offer ends|(?:reserved|held) for|today only|\d{1,2}:\d{2}:\d{2}|\d{1,2}:\d{2} (?:left|remaining|min))"),
    ("stock pressure", r"\b(?:only|just) \d+ (?:\w+ ){0,2}(?:left|remaining|available)\b|\b(?:selling|going) fast\b|\balmost (?:gone|sold out)\b|\blow stock\b|\bfew left\b|\bhigh demand\b"),
    ("crowd pressure", r"\b\d+ (?:people|others|customers|shoppers|visitors) (?:are |have )?(?:viewing|looking|watching|bought|booked)|\bin \d+ (?:other )?(?:carts|baskets)\b|\bjust (?:bought|booked|purchased)\b"),
    ("shaming the no", r"\bno,? (?:thanks|thank you),? (?:i|we)\b|\bi (?:don'?t|do not|hate|prefer (?:to pay|paying)|would rather)\b[^.\n]{0,60}\b(?:sav|discount|deal|money|full price|grow|free|better|health)"),
    ("renewal or trial", r"\bfree (?:trial|month|for \d+)|\bfirst (?:month|week|order) free\b|\bauto(?:matically)?[- ]?renew|\brenews?\b|\bthen (?:[$\u00a3\u20ac]\s?)?\d[\d.,]*|\bbilled (?:annually|yearly|every)|\brecurring\b|\bsubscribe (?:and|&) save\b"),
    ("extra cost", r"\b(?:service|booking|handling|processing|convenience|admin(?:istration)?|resort|cleaning|small order) (?:fee|charge)s?\b|\bcalculated at (?:checkout|the next step)\b|\bplus (?:fees|taxes|shipping)\b|\bexcl(?:uding|\.)? (?:fees|tax|vat)\b"),
    ("cancelling", r"\bcancel\b[^.\n]{0,80}\b(?:call|phone|writing|letter|days'? notice|contact)\b|\b(?:call|phone) (?:us )?to cancel\b|\bminimum (?:term|commitment)\b|\bnon[- ]?refundable\b"),
    ("consent", r"\bby (?:continuing|using this site|browsing|signing up|clicking)\b[^.\n]{0,80}\b(?:agree|accept|consent)|\baccept all\b|\breject all\b|\bmanage (?:cookies|preferences|options)\b"),
]


def lines(raw):
    raw = re.sub(r"(?s)<!--.*?-->", " ", raw)
    vis = re.sub(r"(?is)<(script|style|noscript|template|svg)\b.*?</\1>", " ", raw)
    vis = re.sub(r"(?i)</?(?:p|div|li|h[1-6]|td|th|tr|section|br|button|a|option|label|dialog|input)\b[^>]*>", "\n", vis)
    vis = html.unescape(re.sub(r"(?s)<[^>]+>", "", vis)).replace("\u2019", "'")
    return [" ".join(x.split()) for x in vis.splitlines() if x.strip()]


def scan(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        raw = fh.read()
    found = []
    for ln in lines(raw):
        for s in re.split(r"(?<=[.!?])\s+", ln):
            for kind, rx in RULES:
                if re.search(rx, s, re.I) and (kind, s) not in found:
                    found.append((kind, s))
    code = []
    for m in re.finditer(r"(?is)<input\b[^>]*>", raw):
        tag = m.group()
        if re.search(r"type\s*=\s*[\"']?(?:checkbox)", tag, re.I) and re.search(r"\schecked\b", tag, re.I):
            n = re.search(r"(?:name|id)\s*=\s*[\"']?([^\"'\s>]+)", tag, re.I)
            code.append(("ticked in advance", n.group(1) if n else tag[:80]))
    for m in re.finditer(r"(?is)<(s|del|strike)\b[^>]*>(.*?)</\1>", raw):
        t = " ".join(re.sub(r"<[^>]+>", "", html.unescape(m.group(2))).split())
        if re.search(r"\d", t):
            code.append(("crossed out price", t[:60]))
    scripts = " ".join(re.findall(r"(?is)<script\b[^>]*>(.*?)</script>", raw))
    if re.search(r"countdown|timeLeft|timerDuration", scripts, re.I):
        code.append(("timer in the code", "check where the end time comes from, a fixed date or the moment of the visit"))
    if re.search(r"Math\.random", scripts) and re.search(r"stock|viewer|viewing|visitors|sold", scripts, re.I):
        code.append(("random number in the code", "check whether it makes a stock, viewer or sales count"))
    return found, code


def main(argv=None):
    ap = argparse.ArgumentParser(description="Point at possible pressure and misleading design.")
    ap.add_argument("file")
    ap.add_argument("--compare", help="a second saved copy of the same page")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        found, code = scan(a.file)
        other = scan(a.compare)[0] if a.compare else None
    except OSError as e:
        ap.error(str(e))
    for kind, _ in RULES:
        hits = [s for k, s in found if k == kind]
        if hits:
            print(kind)
            for s in hits[:15]:
                print(f"    {s[:200]}")
    for k, s in code:
        print(f"{k}\n    {s}")
    if not found and not code:
        print("Nothing found by wording or code. That does not clear the page. Walk the flow, including no and cancel.")
    if other is not None:
        live = {"time pressure", "stock pressure", "crowd pressure"}
        one, two = {x for x in found if x[0] in live}, {x for x in other if x[0] in live}
        print("\nCompared with the second copy")
        for tag, items in (("only in the first", one - two), ("only in the second", two - one), ("the same in both", one & two)):
            for k, s in sorted(items):
                print(f"    {tag}: [{k}] {s[:160]}")
        print("    A count that is always the same, or a clock that starts again, needs its source checked.")
    print("\nThese are pointers. True urgency is fine. Check each one against its live data before calling it false.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
