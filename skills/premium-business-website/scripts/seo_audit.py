#!/usr/bin/env python3
"""SEO / local-SEO / schema / conversion audit for a hotel, restaurant, cafe or other local-business site.

Adapted from the micro-tool-website-business seo_audit.py (AdSense checks removed; local business,
JSON-LD, NAP, booking CTA, image and placeholder checks added).
Run it against `npm run preview` (http://localhost:4321) or the live domain.

Usage:
  python3 seo_audit.py http://localhost:4321 --type hotel --locality "Fort Kochi"
  python3 seo_audit.py https://example-hotel.com --type hotel --locality "Udaipur" \
      --pages-dev https://example-hotel.pages.dev --max-pages 30
  python3 seo_audit.py https://example-cafe.in --type cafe --langs en,hi
Exit code = number of FAILs (0 = ready to launch).
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = {"User-Agent": "Mozilla/5.0 (seo-audit; premium-business-website)"}
LODGING = {"Hotel", "Resort", "LodgingBusiness", "BedAndBreakfast", "Hostel", "Motel", "Campground", "VacationRental"}
FOOD = {"Restaurant", "CafeOrCoffeeShop", "FoodEstablishment", "Bakery", "BarOrPub", "FastFoodRestaurant",
        "IceCreamShop", "Brewery", "Winery", "Distillery"}
LOCAL = LODGING | FOOD | {"LocalBusiness", "EventVenue", "TouristAttraction", "SportsActivityLocation",
                          "HealthAndBeautyBusiness", "DaySpa", "Store", "EntertainmentBusiness"}
TYPE_FAMILY = {"hotel": LODGING, "resort": LODGING, "homestay": LODGING, "restaurant": FOOD, "cafe": FOOD,
               "bakery": FOOD, "bar": FOOD, "localbusiness": LOCAL}


def fetch(url, method="GET", _hops=0):
    req = urllib.request.Request(url, headers=UA, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read() if method == "GET" else b""
            return r.status, dict(r.headers), body.decode("utf-8", "replace"), len(body)
    except urllib.error.HTTPError as e:
        loc = (e.headers or {}).get("Location")
        if e.code in (301, 302, 303, 307, 308) and loc and _hops < 5:  # old Pythons don't follow 308
            return fetch(urllib.parse.urljoin(url, loc), method, _hops + 1)
        body = e.read().decode("utf-8", "replace") if e.fp else ""
        return e.code, dict(e.headers or {}), body, len(body)
    except Exception as e:
        return 0, {}, str(e), 0


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.metas, self.links, self.anchors = "", [], [], []
        self.jsonld, self.h1, self.text, self.lang = [], 0, [], None
        self.imgs, self.iframes = [], []
        self._in, self._buf = None, ""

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
        elif tag in ("img", "source"):
            self.imgs.append((tag, a))
        elif tag == "iframe":
            self.iframes.append(a)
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

    def handle_data(self, data):
        if self._in in ("title", "jsonld"):
            self._buf += data
        elif self._in is None:
            self.text.append(data)

    def meta(self, key):
        for m in self.metas:
            if m.get("name", "").lower() == key or m.get("property", "").lower() == key:
                return m.get("content")
        return None


def flatten_ld(blocks, problems):
    out = []

    def walk(d):
        if isinstance(d, list):
            for x in d:
                walk(x)
        elif isinstance(d, dict):
            out.append(d)
            for g in d.get("@graph", []) or []:
                walk(g)
    for b in blocks:
        try:
            walk(json.loads(b))
        except Exception:
            problems.append(b[:60])
    return out


def types_of(d):
    t = d.get("@type")
    return set(t if isinstance(t, list) else [t]) if t else set()


def digits(s):
    return re.sub(r"\D", "", s or "")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base", help="site root, e.g. http://localhost:4321 or https://domain.com")
    ap.add_argument("--type", default="localbusiness", choices=sorted(TYPE_FAMILY), help="business type")
    ap.add_argument("--locality", default="", help="area/city that should appear in the home title/h1/body")
    ap.add_argument("--min-words", type=int, default=300, help="minimum words of home-page text (default 300)")
    ap.add_argument("--max-pages", type=int, default=25, help="internal pages to crawl from the home page")
    ap.add_argument("--max-img-kb", type=int, default=250, help="FAIL above this many KB for any image")
    ap.add_argument("--langs", default="", help="comma list if multilingual, e.g. en,hi (checks hreflang)")
    ap.add_argument("--pages-dev", help="the *.pages.dev / *.workers.dev URL that must NOT be indexable")
    a = ap.parse_args()
    base = a.base.rstrip("/")
    host = urllib.parse.urlparse(base).netloc
    res = []

    def add(level, name, detail=""):
        res.append((level, name, detail))

    st, hdr, html, _ = fetch(base + "/")
    if st != 200:
        print(f"FAIL home page HTTP {st}: {html[:200]}")
        sys.exit(1)
    home = Page()
    home.feed(html)
    body = " ".join(home.text)
    words = len(re.findall(r"[^\W\d_]{2,}", body))
    loc = a.locality.lower()

    # --- home page basics
    add("PASS" if home.title else "FAIL", "home <title>", home.title[:80])
    add("PASS" if len(home.title) <= 65 else "WARN", "home title <= 65 chars", str(len(home.title)))
    if loc:
        add("PASS" if loc in home.title.lower() else "WARN", "home title mentions locality")
        add("PASS" if loc in body.lower() else "FAIL", "home text mentions locality")
    desc = home.meta("description") or ""
    add("PASS" if 70 <= len(desc) <= 160 else ("WARN" if desc else "FAIL"), "meta description 70-160 chars", f"{len(desc)} chars")
    for og in ("og:title", "og:description", "og:image", "og:url", "og:type"):
        add("PASS" if home.meta(og) else "FAIL", f"{og} tag")
    add("PASS" if home.meta("twitter:card") else "WARN", "twitter:card")
    add("PASS" if home.meta("viewport") else "FAIL", "viewport meta (mobile)")
    add("PASS" if home.lang else "FAIL", "<html lang>", home.lang or "")
    rels = [l.get("rel", "") for l in home.links]
    add("PASS" if any("canonical" in r for r in rels) else "FAIL", "canonical link")
    add("PASS" if any("icon" in r for r in rels) else "FAIL", "favicon link")
    add("PASS" if home.h1 == 1 else "FAIL", "exactly one <h1> on home", str(home.h1))
    add("PASS" if words >= a.min_words else "WARN", f"home text >= {a.min_words} words", str(words))

    # --- JSON-LD business block
    bad = []
    lds = flatten_ld(home.jsonld, bad)
    for b in bad:
        add("FAIL", "JSON-LD parses", b)
    alltypes = set().union(*[types_of(d) for d in lds]) if lds else set()
    family = TYPE_FAMILY[a.type]
    biz = next((d for d in lds if types_of(d) & family), None) or next((d for d in lds if types_of(d) & LOCAL), None)
    add("PASS" if biz else "FAIL", f"business JSON-LD ({'/'.join(sorted(family))[:60]}...)", ",".join(sorted(map(str, alltypes))))
    if biz:
        for k in ("name", "url", "telephone", "address", "image"):
            add("PASS" if biz.get(k) else "FAIL", f"JSON-LD {k}")
        adr = biz.get("address") or {}
        if isinstance(adr, dict):
            for k in ("streetAddress", "addressLocality", "postalCode", "addressCountry"):
                add("PASS" if adr.get(k) else "WARN", f"JSON-LD address.{k}")
        add("PASS" if biz.get("geo") else "WARN", "JSON-LD geo (lat/lng)")
        add("PASS" if biz.get("priceRange") else "WARN", "JSON-LD priceRange")
        add("PASS" if biz.get("sameAs") else "WARN", "JSON-LD sameAs (GBP/Instagram/…)")
        if types_of(biz) & FOOD:
            add("PASS" if biz.get("openingHoursSpecification") or biz.get("openingHours") else "FAIL", "JSON-LD opening hours")
            add("PASS" if biz.get("servesCuisine") else "WARN", "JSON-LD servesCuisine")
            add("PASS" if biz.get("menu") or biz.get("hasMenu") else "WARN", "JSON-LD menu/hasMenu")
            add("PASS" if "acceptsReservations" in biz else "WARN", "JSON-LD acceptsReservations")
        if types_of(biz) & LODGING:
            add("PASS" if biz.get("checkinTime") and biz.get("checkoutTime") else "WARN", "JSON-LD checkinTime/checkoutTime")
            add("PASS" if biz.get("amenityFeature") else "WARN", "JSON-LD amenityFeature")
        if biz.get("aggregateRating") or biz.get("review"):
            add("WARN", "self-serving aggregateRating/review in JSON-LD (not eligible; remove unless policy-compliant)")
        tel = digits(biz.get("telephone"))
        page_tels = [digits(h[4:]) for h in home.anchors if h.lower().startswith("tel:")]
        if tel:
            add("PASS" if any(t.endswith(tel[-10:]) for t in page_tels) else "FAIL",
                "NAP: JSON-LD telephone matches a tel: link", f"schema {tel[-10:]} vs links {[t[-10:] for t in page_tels][:3]}")
        if isinstance(adr, dict) and adr.get("postalCode"):
            add("PASS" if adr["postalCode"] in body else "WARN", "NAP: postal code visible on home page")
    add("PASS" if "FAQPage" in alltypes else "WARN", "FAQPage JSON-LD (real FAQs)")

    # --- conversion
    hrefs = [h.lower() for h in home.anchors]
    add("PASS" if any(h.startswith("tel:") for h in hrefs) else "FAIL", "click-to-call tel: link")
    add("PASS" if any("wa.me/" in h or "api.whatsapp.com" in h or "whatsapp.com/send" in h for h in hrefs) else "WARN", "WhatsApp click-to-chat link")
    book_words = ("book", "reserv", "enquir", "inquir", "contact")
    add("PASS" if any(any(w in h for w in book_words) for h in hrefs) else "FAIL", "booking/reservation/contact link on home")
    add("PASS" if any(("google." in h and "/maps" in h) or "maps.app.goo.gl" in h or "goo.gl/maps" in h or "maps.apple" in h for h in hrefs)
        or any("google.com/maps" in (f.get("src") or "") for f in home.iframes) else "WARN", "map / directions link")
    heavy = [f.get("src", "")[:60] for f in home.iframes if f.get("loading") != "lazy"]
    add("PASS" if not heavy else "WARN", "iframes lazy or behind a facade", "; ".join(heavy))

    # --- legal pages linked from home
    for page in ("privacy", "terms", "contact"):
        m = next((h for h in home.anchors if page in h.lower()), None)
        add("PASS" if m else "FAIL", f"home links to {page} page")
        if m:
            s, _, _, _ = fetch(urllib.parse.urljoin(base + "/", m))
            add("PASS" if s == 200 else "FAIL", f"{page} page loads", f"{m} -> {s}")

    # --- crawl internal pages
    seen, queue, pages = set(), ["/"], {}
    for h in home.anchors:
        u = urllib.parse.urljoin(base + "/", h.split("#")[0])
        p = urllib.parse.urlparse(u)
        if p.netloc == host and p.path not in queue and not re.search(r"\.(pdf|jpg|jpeg|png|webp|avif|svg|xml|txt)$", p.path, re.I):
            queue.append(p.path or "/")
    placeholders, img_checked = [], 0
    for path in queue[: a.max_pages + 1]:
        if path in seen:
            continue
        seen.add(path)
        s, _, h, _ = fetch(base + path) if path != "/" else (200, {}, html, 0)
        if s != 200:
            add("FAIL", "internal link loads", f"{path} -> {s}")
            continue
        pg = Page()
        pg.feed(h)
        pages[path] = pg
        if "[[PLACEHOLDER" in h:
            placeholders.append(path)
        # images on this page
        for tag, im in pg.imgs:
            if tag != "img":
                continue
            src = im.get("src") or ""
            if im.get("alt") is None:  # alt="" is valid for decorative images
                add("FAIL", "img has alt", f"{path}: {src[:60]}")
            if not (im.get("width") and im.get("height")):
                add("WARN", "img has width/height (CLS)", f"{path}: {src[:60]}")
            if src and not src.startswith("data:") and img_checked < 40:
                img_checked += 1
                iu = urllib.parse.urljoin(base + path, src)
                s2, h2, _, n = fetch(iu)
                size = int({k.lower(): v for k, v in h2.items()}.get("content-length") or n or 0)
                if size > a.max_img_kb * 1024:
                    add("FAIL", f"image <= {a.max_img_kb} KB", f"{src[:60]} {size // 1024} KB")
                if re.search(r"\.(jpe?g|png)(\?|$)", src, re.I) and not any(t == "source" for t, _ in pg.imgs):
                    add("WARN", "modern image format (webp/avif or <picture>)", f"{path}: {src[:60]}")
    titles = {}
    for path, pg in pages.items():
        if not pg.title:
            add("FAIL", "page has <title>", path)
        titles.setdefault(pg.title, []).append(path)
        if not pg.meta("description"):
            add("FAIL", "page has meta description", path)
        if pg.h1 != 1:
            add("WARN", "page has exactly one <h1>", f"{path} ({pg.h1})")
        if not any("canonical" in l.get("rel", "") for l in pg.links):
            add("WARN", "page has canonical", path)
    dup = {t: p for t, p in titles.items() if t and len(p) > 1}
    add("PASS" if not dup else "FAIL", "unique titles across pages", "; ".join(f"{t[:40]}: {p}" for t, p in dup.items())[:200])
    add("PASS" if not placeholders else "FAIL", "no [[PLACEHOLDER left in pages", ", ".join(placeholders))
    add("INFO", "pages crawled", str(len(pages)))

    # --- hreflang
    if a.langs:
        want = {l.strip() for l in a.langs.split(",") if l.strip()}
        alts = {l.get("hreflang") for l in home.links if "alternate" in l.get("rel", "") and l.get("hreflang")}
        add("PASS" if want <= alts else "FAIL", "hreflang alternates on home", f"have {sorted(x for x in alts if x)} want {sorted(want)}")
        add("PASS" if "x-default" in alts else "WARN", "hreflang x-default")

    # --- robots, sitemap, 404, duplicate copy
    s, _, robots, _ = fetch(base + "/robots.txt")
    add("PASS" if s == 200 else "FAIL", "robots.txt", f"HTTP {s}")
    if s == 200 and re.search(r"(?im)^disallow:\s*/\s*$", robots):
        add("FAIL", "robots.txt does not block the whole site")
    sm = re.findall(r"(?im)^sitemap:\s*(\S+)", robots) if s == 200 else []
    add("PASS" if sm else "FAIL", "robots.txt has Sitemap: line", " ".join(sm))
    for u in sm[:2]:
        local = base + urllib.parse.urlparse(u).path  # on localhost the sitemap points at the real domain
        s2, _, body2, _ = fetch(local)
        add("PASS" if s2 == 200 and "<loc>" in body2 else "FAIL", "sitemap reachable & has <loc>", f"{local} -> {s2}")
    s, _, _, _ = fetch(base + "/this-page-should-not-exist-9f3k")
    add("PASS" if s == 404 else "FAIL", "unknown URL returns 404", f"HTTP {s}")
    xr = {k.lower(): v for k, v in hdr.items()}.get("x-robots-tag", "")
    robots_meta = (home.meta("robots") or "").lower()
    add("FAIL" if "noindex" in xr.lower() or "noindex" in robots_meta else "PASS", "main site NOT noindex", xr or robots_meta)
    add("PASS" if re.search(r"googletagmanager\.com/gtag|G-[A-Z0-9]{6,}|cloudflareinsights|plausible|umami", html) else "WARN", "analytics tag")
    if a.pages_dev:
        s, h2, _, _ = fetch(a.pages_dev.rstrip("/") + "/")
        x = {k.lower(): v for k, v in h2.items()}.get("x-robots-tag", "")
        ok = s in (0, 403, 404) or "noindex" in x.lower() or s >= 500
        add("PASS" if ok else "FAIL", "pages.dev/workers.dev copy not indexable", f"HTTP {s} x-robots-tag={x!r}")

    fails = 0
    for lvl, name, det in res:
        fails += lvl == "FAIL"
        print(f"{lvl:5} {name}" + (f"  [{det}]" if det else ""))
    print(f"\n{fails} FAIL, {sum(r[0] == 'WARN' for r in res)} WARN")
    sys.exit(min(fails, 100))


if __name__ == "__main__":
    main()
