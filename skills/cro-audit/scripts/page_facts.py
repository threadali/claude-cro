#!/usr/bin/env python3
"""Count the conversion facts in a saved HTML page.

Standard library only. No network. It counts and points, it does not judge.

Example
    python page_facts.py page.html
    python page_facts.py page.html --goal quote --goal call --json

    --goal  a word found in the link or button that is the page's one action (repeatable)
    --json  print the facts as JSON
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
HIDE = {"script", "style", "noscript", "template", "svg"}
ZONES = {"nav", "header", "footer"}
GENERIC = {"submit", "send", "click here", "learn more", "read more", "more", "go", "ok", "continue", "next",
           "get started", "discover more", "find out more", "here"}
PRICE = re.compile(r"(?:[$\u00a3\u20ac]\s?\d[\d,.]*|\b\d[\d,.]*\s?(?:USD|GBP|EUR|PKR)\b)")
SUSPECT = {
    "placeholder": re.compile(r"lorem ipsum|\bTBD\b|\bXXX\b|\[(?:insert|your|name|company|price)[^\]]*\]|untitled", re.I),
    "superlative": re.compile(r"\b(?:best|leading|number one|no\.? ?1|#1|world[- ]class|cutting[- ]edge|unrivall?ed|fastest|cheapest)\b", re.I),
    "crowd claim": re.compile(r"\b(?:trusted by|loved by|join|over|more than)\s+[\d,.]+\s?[kKmM+]*|\bthousands of\b", re.I),
    "urgency": re.compile(r"\bonly \d+ left\b|\bhurry\b|\blimited time\b|\bends (?:in|soon|today)\b|\blast chance\b", re.I),
}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.words, self.text = [], 0, []
        self.title, self.meta, self.headings, self.actions = "", {}, [], []
        self.forms, self.images, self.labels, self.ld = [], [], set(), []
        self.fields, self.open_form = [], None
        self.cap = None          # element whose text is being collected
        self.ld_on = False
        self.videos = self.iframes = 0

    def zone(self):
        for t in reversed(self.stack):
            if t in ZONES:
                return t
        return "main"

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "script" and "ld+json" in a.get("type", ""):
            self.ld_on = True
            self.ld.append("")
        if tag not in VOID:
            self.stack.append(tag)
        if tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta[key.lower()] = a.get("content", "")
        elif tag == "img":
            self.images.append({"src": a.get("src", "")[:90], "alt": a.get("alt"),
                                "sized": bool(a.get("width") and a.get("height")), "lazy": a.get("loading") == "lazy"})
            if self.cap and a.get("alt"):
                self.cap["text"] += " " + a["alt"]
        elif tag == "video":
            self.videos += 1
        elif tag == "iframe":
            self.iframes += 1
        elif tag == "label" and a.get("for"):
            self.labels.add(a["for"])
        elif tag == "form":
            self.open_form = {"after_words": self.words, "zone": self.zone(), "fields": 0, "required": 0}
            self.forms.append(self.open_form)
        elif tag in {"input", "select", "textarea"}:
            self.field(tag, a)
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6", "a", "button", "title"}:
            if self.cap and tag not in {"title"} and self.cap["tag"] in {"a", "button"} and tag.startswith("h"):
                return
            self.cap = {"tag": tag, "text": "", "href": a.get("href"), "aria": a.get("aria-label", ""),
                        "zone": self.zone(), "after_words": self.words}

    def field(self, tag, a):
        kind = a.get("type", "text").lower() if tag == "input" else tag
        if kind == "hidden":
            return
        if kind in {"submit", "button", "image"}:
            self.actions.append({"text": a.get("value") or a.get("alt") or "Submit", "href": None, "tag": "input",
                                 "zone": self.zone(), "after_words": self.words})
            return
        wrapped = "label" in self.stack
        self.fields.append({"name": a.get("name") or a.get("id") or "?", "type": kind, "id": a.get("id", ""),
                            "wrapped": wrapped, "aria": bool(a.get("aria-label") or a.get("aria-labelledby")),
                            "required": "required" in a, "autocomplete": a.get("autocomplete", ""),
                            "checked": "checked" in a, "in_form": self.open_form is not None})
        if self.open_form is not None:
            self.open_form["fields"] += 1
            self.open_form["required"] += "required" in a

    def handle_endtag(self, tag):
        if tag == "script":
            self.ld_on = False
        if self.cap and self.cap["tag"] == tag:
            text = " ".join(self.cap["text"].split())
            if tag == "title":
                self.title = self.title or text
            elif tag[0] == "h":
                self.headings.append((tag, text))
            else:
                self.actions.append({"text": text or self.cap["aria"], "href": self.cap["href"], "tag": tag,
                                     "zone": self.cap["zone"], "after_words": self.cap["after_words"]})
            self.cap = None
        if tag == "form":
            self.open_form = None
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self.ld_on:
            self.ld[-1] += data
        if HIDE & set(self.stack):
            return
        if self.cap:
            self.cap["text"] += data
        if "title" in self.stack:
            return
        if data.strip():
            self.words += len(data.split())
            self.text.append(" ".join(data.split()))


def ld_types(blocks):
    found, broken = [], 0

    def walk(x):
        if isinstance(x, dict):
            t = x.get("@type")
            found.extend(t if isinstance(t, list) else [t] if t else [])
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    for b in blocks:
        try:
            walk(json.loads(b))
        except ValueError:
            broken += 1
    return sorted(set(map(str, found))), broken


def facts(html, goals=()):
    p = Page()
    p.feed(html)
    p.close()
    body = " ".join(p.text)
    goals = [g.lower() for g in goals]

    def is_goal(a):
        hay = (a["text"] + " " + (a["href"] or "")).lower()
        return any(g in hay for g in goals)
    acts = p.actions
    goal = [a for a in acts if is_goal(a)] if goals else []
    dead = [a for a in acts if a["tag"] == "a" and (a["href"] is None or a["href"].strip() in {"", "#"}
            or a["href"].strip().lower().startswith("javascript:"))]
    types, broken = ld_types(p.ld)
    price = PRICE.search(body)
    suspects = []
    for label, rx in SUSPECT.items():
        for m in list(rx.finditer(body))[:6]:
            suspects.append({"kind": label, "text": body[max(0, m.start() - 40):m.end() + 40].strip()})
    unl = [f["name"] for f in p.fields if not (f["wrapped"] or f["aria"] or f["id"] in p.labels)]
    return {
        "title": p.title, "meta_description": p.meta.get("description", ""),
        "viewport": p.meta.get("viewport", ""), "robots": p.meta.get("robots", ""),
        "h1": [t for h, t in p.headings if h == "h1"], "headings": [f"{h} {t}" for h, t in p.headings],
        "words": p.words, "links_and_buttons": len(acts),
        "by_zone": {z: sum(a["zone"] == z for a in acts) for z in ("header", "nav", "main", "footer")},
        "goal_actions": [{"text": a["text"], "after_words": a["after_words"], "zone": a["zone"]} for a in goal],
        "other_exits": len(acts) - len(goal) if goals else None,
        "generic_labels": [a["text"] for a in acts if a["text"].strip().lower() in GENERIC],
        "unnamed_actions": sum(not a["text"].strip() for a in acts),
        "dead_links": [a["text"] or "(no text)" for a in dead],
        "tel_links": sum((a["href"] or "").lower().startswith("tel:") for a in acts),
        "forms": p.forms, "fields_without_label": unl,
        "ticked_in_advance": [f["name"] for f in p.fields if f["type"] == "checkbox" and f["checked"]],
        "images": len(p.images), "images_without_alt": sum(i["alt"] is None for i in p.images),
        "images_without_size": sum(not i["sized"] for i in p.images),
        "videos": p.videos, "iframes": p.iframes, "schema_types": types, "schema_broken": broken,
        "first_price_after_words": len(body[:price.start()].split()) if price else None,
        "suspect_text": suspects,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="Count the conversion facts in a saved HTML page.")
    ap.add_argument("file")
    ap.add_argument("--goal", action="append", default=[])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        with open(a.file, encoding="utf-8", errors="replace") as fh:
            f = facts(fh.read(), a.goal)
    except OSError as e:
        ap.error(str(e))
    if a.json:
        print(json.dumps(f, indent=2, ensure_ascii=False))
        return 0
    for k, v in f.items():
        if isinstance(v, list):
            print(f"{k:24} {len(v)}")
            for item in v[:25]:
                print("    " + (json.dumps(item, ensure_ascii=False) if isinstance(item, dict) else str(item)))
        else:
            print(f"{k:24} {'none' if v in (None, '') else v}")
    if f["words"] < 150:
        print("\nWARNING  Under 150 words found. The page is probably built by JavaScript. Save the rendered")
        print("         page from the browser (Save as, complete page) and run again before using these counts.")
    print("\nThese are counts and pointers. Read the text around each one before reporting it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
