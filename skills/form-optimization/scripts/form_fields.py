#!/usr/bin/env python3
"""List every field in the forms of a saved HTML page, with its technical faults.

Standard library only. No network. Works for lead, sign up and checkout forms.

Example
    python form_fields.py saved-page.html
"""
import argparse
import re
import sys
from html.parser import HTMLParser

# what the field seems to be -> (pattern, good input types, good autocomplete values, good inputmode)
KINDS = [
    ("confirm field", r"confirm|repeat|retype|verify.?(?:email|pass)", None, None, None),
    ("one time code", r"\botp\b|one.?time|verification.?code|security.?code.?sent", {"text", "tel"}, {"one-time-code"}, {"numeric"}),
    ("card number", r"card.?n(?:um|o)|cc.?num", {"text", "tel"}, {"cc-number"}, {"numeric"}),
    ("card expiry", r"expir|cc.?exp", {"text", "tel"}, {"cc-exp", "cc-exp-month", "cc-exp-year"}, {"numeric"}),
    ("card code", r"\bcv[cv]\b|cvv|cvc|security.?code", {"text", "tel", "password"}, {"cc-csc"}, {"numeric"}),
    ("email", r"e.?mail", {"email"}, {"email", "username"}, None),
    ("phone", r"phone|mobile|\btel\b", {"tel"}, {"tel", "tel-national"}, None),
    ("password", r"passw|pwd", {"password"}, {"new-password", "current-password"}, None),
    ("first name", r"first.?name|given.?name|\bfname\b", {"text"}, {"given-name"}, None),
    ("last name", r"last.?name|surname|family.?name|\blname\b", {"text"}, {"family-name"}, None),
    ("company", r"company.?name|^company$|organi[sz]ation|business.?name", {"text"}, {"organization"}, None),
    ("job title", r"job.?title|\brole\b|position", {"text"}, {"organization-title"}, None),
    ("postcode", r"post.?code|postal|\bzip", {"text"}, {"postal-code"}, None),
    ("address", r"address|street", {"text"}, {"street-address", "address-line1", "address-line2"}, None),
    ("city", r"\bcity\b|\btown\b", {"text"}, {"address-level2"}, None),
    ("country", r"country", {"text"}, {"country", "country-name"}, None),
    ("name", r"\bname\b|full.?name", {"text"}, {"name"}, None),
]
VAGUE = {"submit", "send", "go", "ok", "continue", "next"}


class Forms(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.forms, self.cur, self.labels = [], None, {}
        self.lab, self.btn, self.opt = None, None, None

    def form(self):
        if self.cur is None:
            self.cur = {"name": "(fields outside a form)", "fields": [], "buttons": [], "groups": set()}
            self.forms.append(self.cur)
        return self.cur

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "form":
            self.cur = {"name": a.get("id") or a.get("name") or a.get("action") or f"form {len(self.forms) + 1}",
                        "fields": [], "buttons": [], "groups": set()}
            self.forms.append(self.cur)
        elif tag == "label":
            self.lab = {"for": a.get("for"), "text": "", "fields": []}
        elif tag == "button":
            if a.get("type", "submit").lower() == "submit":
                self.btn = ""
        elif tag == "option" and self.opt is not None:
            self.opt["options"] += 1
        elif tag in {"input", "select", "textarea"}:
            t = a.get("type", "text").lower() if tag == "input" else tag
            if t in {"hidden", "reset", "button"}:
                return
            if t in {"submit", "image"}:
                self.form()["buttons"].append(a.get("value") or a.get("alt") or "Submit")
                return
            f = self.form()
            if t in {"radio", "checkbox"} and a.get("name"):
                key = (t, a["name"])
                if key in f["groups"]:
                    return
                f["groups"].add(key)
            fld = {"type": t, "name": a.get("name", ""), "id": a.get("id", ""), "ph": a.get("placeholder", ""),
                   "auto": a.get("autocomplete", "").lower().split(), "mode": a.get("inputmode", "").lower(),
                   "req": "required" in a or a.get("aria-required") == "true", "checked": "checked" in a,
                   "label": a.get("aria-label", ""), "labelled": bool(a.get("aria-labelledby")), "options": 0,
                   "max": a.get("maxlength")}
            f["fields"].append(fld)
            if tag == "select":
                self.opt = fld
            if self.lab is not None:
                self.lab["fields"].append(fld)

    def handle_endtag(self, tag):
        if tag == "form":
            self.cur = None
        elif tag == "select":
            self.opt = None
        elif tag == "label" and self.lab is not None:
            text = " ".join(self.lab["text"].split())
            for f in self.lab["fields"]:
                f["label"] = f["label"] or text
            if self.lab["for"]:
                self.labels[self.lab["for"]] = text
            self.lab = None
        elif tag == "button" and self.btn is not None:
            self.form()["buttons"].append(" ".join(self.btn.split()) or "(no text)")
            self.btn = None

    def handle_data(self, d):
        if self.btn is not None:
            self.btn += d
        elif self.lab is not None and self.opt is None:
            self.lab["text"] += d


def judge(f, labels):
    label = f["label"] or labels.get(f["id"], "") if f["id"] else f["label"]
    faults = []
    if not label and not f["labelled"]:
        faults.append("check that the group has a legend" if f["type"] == "radio" else
                      "placeholder used as the label" if f["ph"] else "no label")
    hay = re.sub(r"[_\-\[\]]", " ", " ".join([f["name"], f["id"], label, f["ph"]])).lower()
    kind = ""
    if f["type"] in {"checkbox", "radio"}:
        kind = f["type"]
        if f["checked"]:
            faults.append("already ticked" if kind == "checkbox" else "an option is preselected")
    else:
        for k, rx, types, auto, mode in KINDS:
            if re.search(rx, hay):
                kind = k
                if k == "confirm field":
                    faults.append("asks for the same thing twice")
                    break
                if f["type"] not in {"select", "textarea"} and types and f["type"] not in types:
                    faults.append(f"type is {f['type']}, expected {' or '.join(sorted(types))}")
                if f["auto"] == ["off"]:
                    faults.append("autofill is switched off")
                elif auto and not auto & set(f["auto"]):
                    faults.append(f"no autocomplete hint ({sorted(auto)[0]})")
                if mode and f["mode"] not in mode and f["type"] != "tel":
                    faults.append("no number keyboard (inputmode numeric)")
                break
        if f["type"] == "number" and kind:
            faults.append("type number drops leading zeros and can change when scrolled")
        if f["type"] == "select" and f["options"] > 15 and kind != "country":
            faults.append(f"{f['options']} options in one list")
    return label, kind, faults


def main(argv=None):
    ap = argparse.ArgumentParser(description="List form fields and their technical faults.")
    ap.add_argument("file")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = Forms()
    try:
        with open(a.file, encoding="utf-8", errors="replace") as fh:
            p.feed(fh.read())
    except OSError as e:
        ap.error(str(e))
    shown = 0
    for frm in p.forms:
        if not frm["fields"]:
            continue
        shown += 1
        req = sum(f["req"] for f in frm["fields"])
        print(f"\n{frm['name']}   {len(frm['fields'])} fields, {req} marked required in the code")
        for i, f in enumerate(frm["fields"], 1):
            label, kind, faults = judge(f, p.labels)
            name = label or f["ph"] or f["name"] or f["id"] or "?"
            print(f"  {i:>2}. {name[:42]:44}{f['type']:10}{'required' if f['req'] else '-':10}{'; '.join(faults) or 'no technical fault found'}")
        for b in frm["buttons"]:
            print(f"      button: {b}" + ("   (does not say what happens)" if b.strip().lower() in VAGUE else ""))
        if not frm["buttons"]:
            print("      no submit button found in the code")
    if not shown:
        print("No fields found. The form may sit in another frame or be drawn by JavaScript. Save the rendered")
        print("page from the browser, or open the frame's own address and save that.")
    print("\nThe script reads code only. It cannot see error wording, layout or whether a field is needed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
