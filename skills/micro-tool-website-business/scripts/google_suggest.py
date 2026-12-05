#!/usr/bin/env python3
"""Expand a seed keyword with Google Autocomplete, the way the videos do by hand.

The method from the videos:
  * "keyword + SPACE"  -> suffix modifiers (often too specific, e.g. "online ruler cm")
  * "SPACE + keyword"  -> prefix modifiers (real / free / accurate online ruler) -> good domain names
  * "<letter> keyword" -> walk a..z for more prefixes
  * "what <keyword>", "how <keyword>" -> question ideas for the FAQ

Stdlib only. Uses the public suggest endpoint (no key). Results depend on --hl/--gl (default US English).

Usage:
  python3 google_suggest.py "online ruler"
  python3 google_suggest.py "font finder" --gl br --hl pt --json
"""
import argparse
import json
import string
import sys
import time
import urllib.parse
import urllib.request

ENDPOINT = "https://suggestqueries.google.com/complete/search"


def suggest(q, hl="en", gl="us", cursor=None):
    params = {"client": "firefox", "hl": hl, "gl": gl, "q": q}
    if cursor is not None:  # cp=0 puts the cursor BEFORE the keyword (= typing a space in front)
        params["cp"] = cursor
    url = ENDPOINT + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode("utf-8", "replace"))
            return [s for s in data[1] if isinstance(s, str)]
    except Exception as e:  # network errors are reported, not fatal
        print(f"[warn] {q!r}: {e}", file=sys.stderr)
        return []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("keyword")
    ap.add_argument("--hl", default="en", help="UI language (default en)")
    ap.add_argument("--gl", default="us", help="country (default us)")
    ap.add_argument("--no-letters", action="store_true", help="skip the a..z prefix walk")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--delay", type=float, default=0.25)
    a = ap.parse_args()
    kw = a.keyword.strip()

    groups = {
        "suffix (keyword + space)": [kw + " "],
        "prefix (space + keyword)": [("PREFIX", kw)],
        "questions": [f"what {kw}", f"how {kw}", f"can {kw}", f"is {kw}", f"why {kw}"],
    }
    if not a.no_letters:
        groups["letter prefixes (a..z + keyword)"] = [("LETTER", f"{c} {kw}") for c in string.ascii_lowercase]

    out = {}
    for name, queries in groups.items():
        seen = []
        for q in queries:
            if isinstance(q, tuple):  # cursor right after the typed prefix (0 = before keyword, 1 = after letter)
                res = suggest(q[1], a.hl, a.gl, cursor=0 if q[0] == "PREFIX" else 1)
            else:
                res = suggest(q, a.hl, a.gl)
            for s in res:
                if s not in seen and s.lower() != kw.lower():
                    seen.append(s)
            time.sleep(a.delay)
        out[name] = seen

    if a.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return
    for name, items in out.items():
        print(f"\n## {name} ({len(items)})")
        for s in items:
            print("  -", s)
    print("\nNext: drop brand names / features you don't offer / too-narrow variants;"
          " paste the rest as supporting keywords; check prefixes as domains with domain_check.py")


if __name__ == "__main__":
    main()
