#!/usr/bin/env python3
"""Show which words, numbers and prices from an ad are missing from the landing page.

Standard library only. It compares words, not meaning, so read the result as a list of places to look.

Example
    python message_match.py --source ad.txt --page saved-page.html
    python message_match.py --source-text "Same day boiler repair from 79" --page saved-page.html --top-words 120
"""
import argparse
import re
import sys
from html.parser import HTMLParser

STOP = set("a an and are as at be but by for from get has have how i if in into is it its just me my no not of on or our "
           "out so than that the their them then this to up us was we what when who will with you your now".split())
HIDE = {"script", "style", "noscript", "template", "svg"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hide, self.title, self.h1, self.body, self.where, self.nav = 0, "", "", [], None, 0

    def handle_starttag(self, tag, attrs):
        if tag in HIDE:
            self.hide += 1
        elif tag in {"nav", "footer"}:
            self.nav += 1
        elif tag in {"title", "h1"}:
            self.where = tag

    def handle_endtag(self, tag):
        if tag in HIDE:
            self.hide = max(0, self.hide - 1)
        elif tag in {"nav", "footer"}:
            self.nav = max(0, self.nav - 1)
        elif tag == self.where:
            self.where = None

    def handle_data(self, d):
        if self.hide:
            return
        if self.where == "title":
            self.title += d
            return
        if self.where == "h1":
            self.h1 += d + " "
        if not self.nav:
            self.body += d.split()


def stem(w):
    for end in ("ing", "ies", "es", "ed", "s"):
        if w.endswith(end) and len(w) - len(end) >= 4:
            return w[:-len(end)] + ("y" if end == "ies" else "")
    return w[:-1] if len(w) > 4 and w.endswith("e") else w


def words(t):
    return [w for w in re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)?", t.lower()) if w not in STOP and len(w) > 1]


def numbers(t):
    return list(dict.fromkeys(re.sub(r"[.,]$", "", n) for n in re.findall(r"\d[\d.,]*", t)))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Compare the words of an ad with the landing page.")
    ap.add_argument("--source", help="text file with the ad, keyword or email")
    ap.add_argument("--source-text")
    ap.add_argument("--page", required=True)
    ap.add_argument("--top-words", type=int, default=100, help="words of the page that count as the first screen")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        src = a.source_text or open(a.source, encoding="utf-8").read()
        p = Text()
        p.feed(open(a.page, encoding="utf-8", errors="replace").read())
    except (OSError, TypeError) as e:
        ap.error(f"give --source or --source-text, and a page that can be read ({e})")
    top, full = " ".join(p.body[:a.top_words]), " ".join(p.body)
    zones = {"title": p.title, "headline": p.h1, "first screen": top, "page": full}
    sets = {k: {stem(w) for w in words(v)} for k, v in zones.items()}
    nums = {k: set(numbers(v)) for k, v in zones.items()}
    print(f"Headline on the page   {' '.join(p.h1.split()) or 'none found'}")
    seen, hits = [], 0
    print(f"\n{'From the source':22}{'title':>8}{'headline':>10}{'first screen':>14}{'page':>7}")
    for w in dict.fromkeys(words(src)):
        s = stem(w)
        if s in seen:
            continue
        seen.append(s)
        row = [s in sets[k] for k in zones]
        hits += row[2]
        print(f"{w[:21]:22}" + "".join(f"{'yes' if r else '-':>{n}}" for r, n in zip(row, (8, 10, 14, 7))))
    for n in numbers(src):
        row = [n in nums[k] for k in zones]
        flag = "" if row[3] else "   NOT ON THE PAGE, check the offer and terms"
        print(f"{'number ' + n:22}" + "".join(f"{'yes' if r else '-':>{x}}" for r, x in zip(row, (8, 10, 14, 7))) + flag)
    if seen:
        print(f"\n{hits} of {len(seen)} source words appear on the first screen (about the first {a.top_words} words).")
    print("A synonym counts as missing here. Judge the promise by reading both, not by this count.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
