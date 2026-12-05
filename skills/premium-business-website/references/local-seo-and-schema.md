# Local SEO, schema, Google Business Profile, analytics

Local businesses are found in two places: the **Google Maps / local pack** (driven mostly by the Google Business Profile, proximity, reviews) and **organic results** (driven by the website). The website supports both: it is the GBP's website link, it confirms the NAP, and it ranks pages for "<type> in <locality>" and "<cuisine> near <landmark>".

## 1. On-page SEO (prompt §13 in templates/prompts.md)
Adapted from skill #1 (main keyword + supporting keywords + OG tags + body copy), with local intent:
- **Keywords:** "<type> in <locality/city>", "<type> near <landmark>", "<cuisine> restaurant <area>", "best <type> in <city>", room/amenity terms ("pool villa", "family room"), occasion terms ("candle light dinner", "banquet hall"). Use Google autocomplete (`../micro-tool-website-business/scripts/google_suggest.py` works for this too if both skills are installed) and the Search Console queries after launch. No competitor names.
- **Titles:** `<Page topic> | <Business name>, <Locality>` ≤ 60 chars, unique per page. Home: `<Business name> – <Type> in <Locality>, <City>`.
- **Meta descriptions:** 120–160 chars, with a fact + action ("Lake-view rooms, rooftop breakfast, 5 min from City Palace. Book direct on WhatsApp.").
- **One h1 per page**, natural locality mention, headings in order.
- **Copy length:** Home 300–800 words of useful text (who, where, what, why, how to reach); room/menu pages describe properly. No keyword stuffing, no "near me" spam.
- **OG + Twitter tags** with a 1200×630 hero image per page (link previews on WhatsApp are huge for hospitality).
- **Canonical** on every page, `lang` on `<html>`, `alt` on every image.
- **Internal links:** room cards → room pages, menu → reserve, location → contact, offers → booking.

## 2. Structured data (JSON-LD)
Put one business JSON-LD block on every page (or at least Home + Contact), generated from `src/data/business.json`. Examples: `templates/schema/hotel.json`, `restaurant.json`, `cafe.json`, `localbusiness.json`.

| Business | `@type` | Key properties |
|---|---|---|
| Hotel | `Hotel` (or `Resort`, `BedAndBreakfast`, `Hostel`, `Motel`, `LodgingBusiness`) | name, url, logo, image[], description, telephone, email, address (PostalAddress: streetAddress, addressLocality, addressRegion, postalCode, addressCountry), geo (GeoCoordinates), hasMap, checkinTime, checkoutTime, amenityFeature[] (LocationFeatureSpecification), numberOfRooms, petsAllowed, priceRange, starRating (only an official classification), sameAs[] (GBP/Instagram/Facebook/TripAdvisor) |
| Restaurant | `Restaurant` (or `CafeOrCoffeeShop`, `Bakery`, `BarOrPub`, `FastFoodRestaurant`, `IceCreamShop`) | name, url, image[], telephone, address, geo, openingHoursSpecification[], servesCuisine[], priceRange, menu / hasMenu (URL), acceptsReservations (true or the reservation URL), sameAs[] |
| Other | `LocalBusiness` subtype | same core + hours |

Rules:
- Values must match visible page content and the GBP.
- **Don't add `aggregateRating`/`review` for your own business from Google reviews.** Google's review-snippet policy treats self-serving reviews of LocalBusiness/Organization as ineligible, and fabricated ratings are a spam risk. Display real reviews as normal HTML with links instead.
- Room pages: optionally `HotelRoom` with `occupancy`, `bed`, `amenityFeature`. Menu page: optionally `Menu` → `MenuSection` → `MenuItem` (`offers.price`, `suitableForDiet`).
- FAQ: `FAQPage` for real Q&As (FAQ rich results are shown for few sites now, but the content still helps users and AI answers).
- `BreadcrumbList` on detail pages.
- Validate with https://search.google.com/test/rich-results and https://validator.schema.org/. `scripts/seo_audit.py` checks presence and core properties.
- Multi-branch: one page per branch with its own `@type` block, `@id`, address and hours; Organization on the home page with `subOrganization`/`department` optional.

## 3. Google Business Profile (GBP)
Owner-run (verification needs the owner: video, postcard, phone or email). You guide; the owner clicks.
1. Claim/verify at business.google.com. If someone else (an old agency) owns it, request ownership through the profile.
2. **Primary category** exact ("Hotel", "Resort hotel", "South Indian restaurant", "Cafe"); add secondary categories that are true.
3. NAP identical to the website. Hours + special hours (holidays). Service area off for walk-in businesses.
4. **Website link** = the new domain (add UTM: `?utm_source=google&utm_medium=organic&utm_campaign=gbp`). **Menu link**, **Reservations/Book link**, **Order link** fields where available.
5. Attributes (Wi-Fi, outdoor seating, wheelchair accessible, women-led, pure veg, etc.), description (750 chars, no links/promos), opening date.
6. Photos: logo, cover, 10+ real photos, add new ones monthly.
7. **Reviews:** get the review link (GBP → "Ask for reviews", or `https://search.google.com/local/writereview?placeid=<PLACE_ID>`; find the Place ID with Google's Place ID Finder). Print a QR card for tables/reception. Reply to every review (owner). Never buy or incentivise reviews.
8. Posts: offers/events monthly (maintenance plan reminder).
9. Hotels: room rates on Maps come from OTAs or a connectivity partner (Hotel Center); the GBP "website" link is still the direct-booking path.
10. Consistency: same NAP on Instagram, Facebook, TripAdvisor, Zomato/Swiggy, Justdial, Booking.com/MakeMyTrip listings. Fix old addresses/phones.

## 4. Maps on the site
- Google Maps embed (Share → Embed a map → iframe, no API key) is heavy (~500 KB+ JS). Use a **facade**: a static image (screenshot of the map area or a static map with attribution) + "View on Google Maps" / "Get directions" buttons; load the iframe only on click. Or link only.
- Directions link: `https://www.google.com/maps/dir/?api=1&destination=<url-encoded name + address>` or the GBP share link.
- Add `hasMap` (GBP share URL) to JSON-LD.

## 5. Reviews on the site
- 3–6 short real quotes with name/initial, source (Google, TripAdvisor, Booking.com), month/year, and a link to the source. Get permission for longer quotes or named testimonials.
- Avoid heavy third-party review widgets (they slow the page and often inject tracking). If the client insists, lazy-load below the fold.

## 6. sitemap.xml and robots.txt (from skill #1)
- `@astrojs/sitemap` (scaffold adds it; needs `site` in `astro.config.mjs`). Output exists only after `npm run build` → check with `npm run preview`.
- `public/robots.txt`: allow all, disallow `/api/`, add `Sitemap: https://<domain>/sitemap-index.xml`.

## 7. Search Console, Bing, GA4 (from skill #1, adapted)
- **Search Console:** Domain property → TXT record in Cloudflare DNS → Verify (owner's Google account; add yourself as Full user) → submit sitemap → URL inspection → Request indexing for Home, Rooms/Menu, Contact.
- **Bing Webmaster Tools:** import from GSC, submit sitemap. Bing also feeds some AI assistants and Apple Maps-adjacent results; register on **Apple Business Connect** too (Apple Maps listing; owner verifies).
- **GA4:** property in the client's account (you as Editor). Add the gtag (or a privacy-friendly alternative like Cloudflare Web Analytics if the client wants no cookies). Track events: `whatsapp_click`, `call_click`, `form_submit`, `begin_booking`, `directions_click`, `menu_view`. Mark `form_submit`, `whatsapp_click`, `call_click`, `begin_booking` as **key events**.
- Cookie consent: needed for EU/UK visitors when using GA cookies; use Consent Mode v2 with a small banner if the business targets foreign tourists.

## 8. Multilingual (optional add-on)
- When: tourist hotels (English + guest languages), Indian regional audiences (English + Hindi/Telugu/Tamil/Kannada/Malayalam/Marathi/Bengali), cafes in multilingual cities.
- How: Astro i18n routing (`/`, `/hi/`, `/te/`, …), same page structure, translated `business.json` text fields, language switcher in header and footer, `hreflang` alternates on every page (+ `x-default`), `lang` attribute per page, localized titles/descriptions, sitemap with alternates. Prompt §15.
- Translations reviewed by a native speaker. Keep prices/phone/address formats consistent.

## 9. Launch-day SEO sequence
1. Domain live, pages.dev/workers.dev copy noindexed (hosting-and-deploy.md).
2. `seo_audit.py https://<domain> --type <type> --locality "<area>" --pages-dev <temp url>` → 0 FAIL.
3. GSC verify + sitemap + request indexing; Bing import.
4. GBP website/menu/booking links updated to the new domain; old links on Instagram bio, Zomato, OTAs updated.
5. Old site (if any): 301 redirects for old URLs; keep the old domain renewed and redirecting.
6. GA4 realtime shows visits; DebugView shows events.
