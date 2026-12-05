# Checklists

Tick in order. Items come from the phases in SKILL.md; build/deploy/SEO items are adapted from skill #1 (micro-tool-website-business).

## A. Discovery and sale
- [ ] Discovery call done; `CLIENT_BRIEF.md` filled (goal, type, inventory, booking path, languages, look, content owner, budget, deadline, decision maker)
- [ ] Existing assets listed: domain, old site URLs, GBP owner, socials, logo files, photos, booking engine
- [ ] Package chosen; proposal sent (`templates/proposal-and-quote.md`)
- [ ] Written approval + deposit received
- [ ] Client accounts plan agreed (client owns registrar, Cloudflare, GBP, GA4, GSC)

## B. Content
- [ ] Content checklist sent with a due date (`templates/content-checklist.md`)
- [ ] NAP, hours, phone/WhatsApp, email, geo coordinates, GBP link in `src/data/business.json` (matches GBP exactly)
- [ ] Logo (SVG) + brand colour; accent checked with `brand_accent.py` (no purple/violet)
- [ ] Photos received or shoot booked; optimised with `optimize_images.py`; EXIF stripped
- [ ] Rooms or menu data complete (prices confirmed by owner)
- [ ] Policies (cancellation/reservation, privacy, terms, house rules), FSSAI/GSTIN if displayed
- [ ] Testimonials with permission/source
- [ ] Booking path decided; `BOOKING_SPEC.md` filled; engine link + params tested

## C. Build
- [ ] Scaffolded (Astro, Tailwind v4, sitemap, Apple DESIGN.md, tokens, business.json, skills, Astro Docs MCP, AGENTS.md)
- [ ] Plan approved (sitemap, components, content model)
- [ ] Layout: frosted nav + CTA pill, footer with NAP/hours/policies, mobile bottom action bar
- [ ] Pages: Home, Rooms/Menu (+ detail), Gallery, About, Contact/Booking, Offers/Events (if any), Privacy, Terms, Policies, 404
- [ ] MPA; content from `src/content`/`src/data`; no hard-coded NAP
- [ ] Apple design review (`references/apple-design.md` §8) passed
- [ ] WhatsApp, call, form, booking link, directions all work (booking-and-enquiries.md §8)
- [ ] Favicon set + SVG logo; OG image 1200×630
- [ ] No `[[PLACEHOLDER` left

## D. SEO, performance, accessibility
- [ ] Unique titles/descriptions with type + locality; one h1 per page; canonical; lang; OG/Twitter tags
- [ ] Business JSON-LD (Hotel/Restaurant/…) on every page, matches visible content; no self-serving aggregateRating
- [ ] FAQPage JSON-LD for real FAQs; BreadcrumbList on detail pages (optional)
- [ ] sitemap-index.xml + robots.txt with Sitemap line (check on build + preview)
- [ ] hreflang + language switcher (if multilingual)
- [ ] Images ≤ budget, WebP/AVIF, width/height, lazy below the fold
- [ ] Lighthouse mobile: Perf ≥ 90, A11y ≥ 95, SEO 100
- [ ] `seo_audit.py http://localhost:4321 --type <type> --locality "<area>"` → 0 FAIL
- [ ] Client preview round(s) done; feedback list closed

## E. Launch
- [ ] Final/milestone payment received
- [ ] Deployed to the client's Cloudflare; `npm run deploy` script works
- [ ] Domain in the client's name; nameservers on Cloudflare; MX/TXT records preserved
- [ ] Root + www attached; one canonical host with 301
- [ ] pages.dev/workers.dev copy noindexed/disabled (verified)
- [ ] Old-site 301 redirects in `public/_redirects`
- [ ] Email routing (bookings@/hello@) tested; form emails arrive
- [ ] Turnstile hostname includes the live domain; secrets set in production
- [ ] GSC domain property verified, sitemap submitted, key pages indexing requested; Bing imported
- [ ] GA4 tag live; key events firing (whatsapp_click, call_click, form_submit, begin_booking)
- [ ] GBP website/menu/booking links updated (with UTM); Apple Business Connect (optional)
- [ ] Instagram bio, Zomato/Swiggy, OTA listings, Justdial point to the new site with identical NAP
- [ ] `seo_audit.py https://<domain> --type <type> --locality "<area>" --pages-dev <temp url>` → 0 FAIL
- [ ] Git tag `v1.0`

## F. Handover
- [ ] Handover doc sent (`templates/handover-doc.md`)
- [ ] Training call done; owner sent a real test enquiry
- [ ] WhatsApp Business greeting/away/quick replies set
- [ ] Review QR card/link delivered
- [ ] Maintenance plan agreed (or offboarding done)
- [ ] Client added to `templates/client-tracker.csv`; renewal dates in calendar
- [ ] Portfolio permission + review/referral asked

## G. Every month (maintenance)
- [ ] Content updates done; expired offers/events removed
- [ ] Dependencies updated (minor monthly, major quarterly) + full test
- [ ] Audit 0 FAIL; duplicate copy still noindex
- [ ] GSC + GA4 report sent with 3 recommendations
- [ ] GBP reminders (reviews, photos, posts, holiday hours)
- [ ] Renewals within 60 days flagged
- [ ] `MAINTENANCE_LOG.md` updated

## H. Every change (update loop)
- [ ] Commit → new agent session → prompt → `npm run dev` (mobile check) → commit + push → `npm run deploy` → check live → request indexing if important
