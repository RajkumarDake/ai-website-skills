#!/usr/bin/env python3
"""Pre-launch / post-launch SEO + AdSense-readiness audit for a micro-tool site.

Encodes the checklist from the videos (plus clearly-marked "Added" checks).
Works against `npm run preview` (http://localhost:4321) or the live domain.

Usage:
  python3 seo_audit.py http://localhost:4321 --keyword "online ruler"
  python3 seo_audit.py https://realonlineruler.com --keyword "online ruler" --pages-dev https://real-online-ruler.pages.dev
Exit code = number of FAILs (0 = ready).
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = {"User-Agent": "Mozilla/5.0 (seo-audit; micro-tool-website-business)"}


def fetch(url, method="GET", _hops=0):
    req = urllib.request.Request(url, headers=UA, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, dict(r.headers), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        loc = (e.headers or {}).get("Location")
        if e.code in (301, 302, 303, 307, 308) and loc and _hops < 5:  # old Pythons don't follow 308
            return fetch(urllib.parse.urljoin(url, loc), method, _hops + 1)
        body = e.read().decode("utf-8", "replace") if e.fp else ""
        return e.code, dict(e.headers or {}), body
    except Exception as e:
        return 0, {}, str(e)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.metas, self.links, self.anchors = "", [], [], []
        self.jsonld, self.h1, self.text, self.lang = [], 0, [], None
        self.imgs_no_alt = 0
        self._in = None
        self._buf = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in, self._buf = "title", ""
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag == "a" and a.get("href"):
            self.anchors.append(a["href"])
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img" and not a.get("alt"):
            self.imgs_no_alt += 1
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in, self._buf = "jsonld", ""
        elif tag in ("script", "style"):
            self._in = "skip"

    def handle_endtag(self, tag):
        if self._in == "title" and tag == "title":
            self.title = self._buf.strip()
            self._in = None
        elif self._in == "jsonld" and tag == "script":
            self.jsonld.append(self._buf)
            self._in = None
        elif self._in == "skip" and tag in ("script", "style"):
            self._in = None

    def handle_data(self, d):
        if self._in in ("title", "jsonld"):
            self._buf += d
        elif self._in is None:
            self.text.append(d)

    def meta(self, key):
        for m in self.metas:
            if m.get("name", "").lower() == key or m.get("property", "").lower() == key:
                return m.get("content")
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base")
    ap.add_argument("--keyword", default="")
    ap.add_argument("--min-words", type=int, default=600, help="video 1: 600; video 2 prompt: 800-1200")
    ap.add_argument("--pages-dev", help="the *.pages.dev / *.workers.dev URL that must NOT be indexable")
    a = ap.parse_args()
    base = a.base.rstrip("/")
    res = []

    def add(level, name, detail=""):
        res.append((level, name, detail))

    st, hdr, html = fetch(base + "/")
    if st != 200:
        print(f"FAIL home page HTTP {st}: {html[:200]}")
        sys.exit(1)
    p = Page()
    p.feed(html)
    kw = a.keyword.lower()
    words = len(re.findall(r"[A-Za-z\u00C0-\u024F]{2,}", " ".join(p.text)))

    add("PASS" if p.title else "FAIL", "<title> present", p.title[:80])
    if kw:
        add("PASS" if kw in p.title.lower() else "FAIL", "title contains main keyword")
    desc = p.meta("description") or ""
    add("PASS" if 50 <= len(desc) <= 160 else ("WARN" if desc else "FAIL"), "meta description 50-160 chars", f"{len(desc)} chars")
    if kw and desc:
        add("PASS" if kw in desc.lower() else "WARN", "description contains keyword")
    for og in ("og:title", "og:description", "og:image", "og:url", "og:type"):
        add("PASS" if p.meta(og) else "FAIL", f"{og} tag")
    add("PASS" if p.meta("twitter:card") else "WARN", "twitter:card (Added)")
    add("PASS" if p.meta("viewport") else "FAIL", "viewport meta (mobile)")
    add("PASS" if p.lang else "WARN", "<html lang> (Added)", p.lang or "")
    rels = [l.get("rel", "") for l in p.links]
    add("PASS" if any("canonical" in r for r in rels) else "WARN", "canonical link (Added)")
    add("PASS" if any("icon" in r for r in rels) else "FAIL", "favicon link")
    add("PASS" if p.h1 == 1 else "WARN", "exactly one <h1> (Added)", str(p.h1))
    add("PASS" if words >= a.min_words else "FAIL", f"home page text >= {a.min_words} words", str(words))
    if kw:
        add("PASS" if kw in " ".join(p.text).lower() else "FAIL", "keyword appears in body text")
    add("PASS" if p.imgs_no_alt == 0 else "WARN", "all <img> have alt", f"{p.imgs_no_alt} missing")

    types = []
    for block in p.jsonld:
        try:
            data = json.loads(block)
            for d in data if isinstance(data, list) else [data]:
                types.append(d.get("@type"))
                for g in d.get("@graph", []) if isinstance(d, dict) else []:
                    types.append(g.get("@type"))
        except Exception:
            add("FAIL", "JSON-LD parses", block[:60])
    add("PASS" if "FAQPage" in types else "FAIL", "FAQPage JSON-LD", ",".join(map(str, types)))

    hrefs = " ".join(h.lower() for h in p.anchors)
    for page in ("privacy", "terms", "about", "contact"):
        add("PASS" if page in hrefs else "FAIL", f"home links to {page} page (AdSense)")
        m = next((h for h in p.anchors if page in h.lower()), None)
        if m:
            s, _, _ = fetch(urllib.parse.urljoin(base + "/", m))
            add("PASS" if s == 200 else "FAIL", f"{page} page loads", f"{m} -> {s}")

    s, _, robots = fetch(base + "/robots.txt")
    add("PASS" if s == 200 else "FAIL", "robots.txt", f"HTTP {s}")
    sm = re.findall(r"(?im)^sitemap:\s*(\S+)", robots) if s == 200 else []
    add("PASS" if sm else "FAIL", "robots.txt has Sitemap: line", " ".join(sm))
    for u in sm[:2]:
        u2 = u if u.startswith("http") else base + u
        # on localhost the sitemap points at the real domain; test the local path too
        local = base + urllib.parse.urlparse(u2).path
        s2, _, body = fetch(local)
        add("PASS" if s2 == 200 and "<loc>" in body else "FAIL", "sitemap reachable & has <loc>", f"{local} -> {s2}")

    s, _, _ = fetch(base + "/this-page-should-not-exist-9f3k")
    add("PASS" if s == 404 else "FAIL", "unknown URL returns 404 (custom error page)", f"HTTP {s}")
    xr = {k.lower(): v for k, v in hdr.items()}.get("x-robots-tag", "")
    add("FAIL" if "noindex" in xr.lower() else "PASS", "main site NOT noindex", xr)
    s, _, ads = fetch(base + "/ads.txt")
    add("PASS" if s == 200 and "pub-" in ads else "INFO", "ads.txt (only needed when applying to AdSense)", f"HTTP {s}")
    add("PASS" if re.search(r"googletagmanager\.com/gtag|G-[A-Z0-9]{6,}", html) else "WARN", "Google Analytics tag")
    add("INFO" if "adsbygoogle" not in html else "PASS", "AdSense script in page (after approval)")

    if a.pages_dev:
        s, h2, _ = fetch(a.pages_dev.rstrip("/") + "/")
        x = {k.lower(): v for k, v in h2.items()}.get("x-robots-tag", "")
        ok = s in (0, 404, 403) or "noindex" in x.lower() or s >= 500
        add("PASS" if ok else "FAIL", "pages.dev/workers.dev copy not indexable", f"HTTP {s} x-robots-tag={x!r}")

    fails = 0
    for lvl, name, det in res:
        fails += lvl == "FAIL"
        print(f"{lvl:5} {name}" + (f"  [{det}]" if det else ""))
    print(f"\n{fails} FAIL, {sum(r[0]=='WARN' for r in res)} WARN")
    sys.exit(min(fails, 100))


if __name__ == "__main__":
    main()
