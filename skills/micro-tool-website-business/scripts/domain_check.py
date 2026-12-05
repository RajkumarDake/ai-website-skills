#!/usr/bin/env python3
"""Generate keyword-first .com name candidates and check availability via RDAP.

Naming rules from the videos (encoded here):
  1. .com only.
  2. The main keyword MUST be in the domain.
  3. Add the words people actually type around it (online, free, real, accurate, ai ...)
     - prefixes found with "SPACE + keyword" in Google autocomplete.
  4. Avoid words that make the site look limited (cm, inches, one unit/format) and avoid long names.
  5. Shorter wins when both are available; the higher-volume phrase wins over a rare one.
  Added: no hyphens, no digits unless the keyword has them, <= ~20 chars before .com.

RDAP: HTTP 404 from the .com registry = not registered (very likely available);
200 = registered. Always re-confirm at the registrar before paying (premium/reserved names exist).

Usage:
  python3 domain_check.py "online ruler"                       # generate + check
  python3 domain_check.py "font finder" --extra ai,pro,free
  python3 domain_check.py --names realonlineruler.com fontfinderai.com
"""
import argparse
import re
import sys
import time
import urllib.error
import urllib.request

RDAP = {"com": "https://rdap.verisign.com/com/v1/domain/", "net": "https://rdap.verisign.com/net/v1/domain/"}
PREFIXES = ["online", "free", "real", "accurate", "best", "simple", "easy", "my", "the", "get", "ai", "quick", "true"]
SUFFIXES = ["online", "ai", "tool", "app", "free", "pro", "hq", "now", "io"]
LIMITING = {"cm", "mm", "inch", "inches", "px", "pdf", "jpg", "png"}


def slug(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def candidates(keyword, extra):
    kw = slug(keyword)
    words = keyword.lower().split()
    pre = PREFIXES + extra
    suf = SUFFIXES + extra
    out = [kw]
    out += [slug(p) + kw for p in pre if p not in words]
    out += [kw + slug(s) for s in suf if s not in words]
    # online/free combos the videos used (e.g. realonlineruler, freeonlineruler)
    if "online" not in words:
        out += [slug(p) + "online" + kw for p in ["real", "free", "accurate", "my"]]
    seen, res = set(), []
    for c in out:
        if c not in seen and 3 <= len(c) <= 30:
            seen.add(c)
            res.append(c + ".com")
    return res


def rdap_status(domain):
    tld = domain.rsplit(".", 1)[-1]
    base = RDAP.get(tld)
    if not base:
        return "unsupported-tld"
    req = urllib.request.Request(base + domain, headers={"User-Agent": "domain-check/1.0", "Accept": "application/rdap+json"})
    try:
        with urllib.request.urlopen(req, timeout=10):
            return "taken"
    except urllib.error.HTTPError as e:
        return "AVAILABLE" if e.code == 404 else f"http-{e.code}"
    except Exception as e:
        return f"error:{type(e).__name__}"


def score(domain, keyword):
    name = domain.rsplit(".", 1)[0]
    notes = []
    if slug(keyword) not in name:
        notes.append("missing-keyword")
    if any(w in name for w in LIMITING):
        notes.append("limiting-word")
    if len(name) > 20:
        notes.append("long")
    if "-" in name:
        notes.append("hyphen")
    return notes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("keyword", nargs="?", help="main keyword, e.g. 'online ruler'")
    ap.add_argument("--extra", default="", help="comma-separated extra modifiers (from autocomplete)")
    ap.add_argument("--names", nargs="*", help="check these exact domains instead of generating")
    ap.add_argument("--delay", type=float, default=0.3)
    a = ap.parse_args()
    if not a.keyword and not a.names:
        ap.error("give a keyword or --names")
    extra = [x.strip() for x in a.extra.split(",") if x.strip()]
    names = a.names or candidates(a.keyword, extra)
    kw = a.keyword or ""
    rows = []
    for d in names:
        st = rdap_status(d.lower())
        notes = score(d, kw) if kw else []
        rows.append((st, d, notes))
        print(f"{st:14} {d:34} {' '.join(notes)}", flush=True)
        time.sleep(a.delay)
    avail = [r for r in rows if r[0] == "AVAILABLE" and not r[2]]
    avail.sort(key=lambda r: len(r[1]))
    print("\nShortlist (available, keyword inside, no red flags, shortest first):")
    for _, d, _ in avail[:10]:
        print("  ", d)
    if not avail:
        print("   none - add modifiers from `google_suggest.py` prefix list via --extra")
    print("\nReminder: buy only AFTER the site is built and tested; 1-year term; compare total price incl. tax AND renewal.")


if __name__ == "__main__":
    sys.exit(main())
