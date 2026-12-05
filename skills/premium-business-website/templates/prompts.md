# Build prompts (Claude Code / Codex / Cursor / Gemini CLI / OpenCode)

Rules for every prompt:
- New agent session per prompt (`/clear` or `/new`); commit before each one (`git add -A && git commit -m "before <task>"`).
- Replace every `<...>`. Paste real data or point to the data files; never ask the agent to invent prices, reviews or facts.
- The scaffold writes `AGENTS.md` with the project rules; agents that read it (Codex, OpenCode, Cursor, Gemini via GEMINI.md) get them automatically. For Claude Code, start prompts with "Follow AGENTS.md." or copy it to `CLAUDE.md`.

Shared context block (prepend to any prompt if the agent doesn't read AGENTS.md):
```
Project rules: Astro MPA (every page real HTML, zero JS by default), Tailwind v4 with tokens in src/styles/global.css, follow @DESIGN.md (Apple design system) with ONE brand accent (--color-primary) instead of Apple blue, no purple/violet, no gradients, no shadows on cards/buttons. Business facts come from src/data/business.json and src/content/*; never hard-code or invent NAP, prices, reviews or awards; use [[PLACEHOLDER: ...]] for missing facts. Images via astro:assets <Picture> from src/assets/photos with alt text. Mobile first; 44px touch targets; prefers-reduced-motion respected. Use the Astro Docs MCP and the tailwind-4-docs skill when unsure.
```

---

## §1 Site plan (PLAN mode)
```
I have initialized an Astro project for a client website. Use the Astro Docs MCP and the tailwind-4-docs skill. Follow @DESIGN.md (Apple design system) and @AGENTS.md. Read @CLIENT_BRIEF.md, @BOOKING_SPEC.md and src/data/business.json.

Business: <name>, a <type> in <locality, city>.
Goal: <e.g. more direct bookings via WhatsApp and the booking engine>.
Pages: <Home, Rooms, /rooms/<slug> per room, Dining, Gallery, Offers, About, Contact, Privacy, Terms, Policies, 404> (MPA, one topic per page).
Primary actions: <WhatsApp, Call, Book now → engine deep link>.
Languages: <English only | English + Hindi>.

Before writing code, give me a plan: the sitemap with URLs, the layout + shared components (frosted nav with CTA pill, footer, mobile bottom action bar, Picture wrapper, JSON-LD component, CTA buttons), the content model (Astro content collections / JSON schemas for rooms|menu, offers, testimonials, faq, gallery), how business.json feeds header/footer/JSON-LD, and the section order of each page following references from DESIGN.md (light/parchment/dark tile rhythm). Ask me about anything unclear. Do not invent content.
```

## §2 Layout, navigation, footer, mobile action bar
```
Build the shared layout:
1. BaseLayout.astro: <html lang>, meta (title/description/canonical/OG/Twitter props), favicon links slot, skip link, global.css, JSON-LD slot.
2. Header: frosted parchment bar (80% + saturate(180%) blur(20px)), logo left (inline SVG, currentColor), links <list>, primary pill "<Book now|Reserve a table>" right. Collapses to a hamburger below 834px with an accessible disclosure menu (aria-expanded, Esc closes, focus trap not needed).
3. Footer: parchment, dense link columns (Explore / Visit / Policies), NAP + hours from business.json, social links, legal row 12px with © year and <GSTIN/FSSAI if provided>.
4. Mobile bottom action bar (< 834px): WhatsApp, Call, <Book/Reserve> as equal pills, parchment 80% + blur, safe-area padding; add body padding so it never covers content. wa.me link built from business.json with a default message; pages can override the message.
5. CTA components: WhatsAppButton (prop: message), CallButton, BookButton (reads BOOKING_SPEC: engine URL builder or /reserve/).
Each CTA fires a GA4 event when gtag exists (whatsapp_click, call_click, begin_booking).
Keep it MPA, no UI framework.
```

## §3 Home page
```
Build the Home page (src/pages/index.astro) in this order, using DESIGN.md tokens and real data only:
1. Hero: full-bleed photo <src/assets/photos/hero-*.jpg> (eager, fetchpriority high, portrait crop for mobile if provided), bottom scrim, h1 "<Business>: <type> in <locality>" or the approved tagline, one-line lead, pills: <primary CTA> + WhatsApp. Trust line only if business.json has a real rating with source link.
2. Highlights (parchment): 3–4 facts from business.json (location, signature, amenity, rating).
3. <Rooms teaser: 3 room cards | Signature dishes: 3–6 dish cards> with "View all ›".
4. Experience tile (dark tile #272729): <dining/spa/rooftop/view> photo + short copy + text link in --color-primary-on-dark.
5. Gallery strip: 6–9 photos linking to /gallery/.
6. Reviews: 3 testimonials from src/data/testimonials.json with source links; "Read all reviews on Google" link (business.json.reviewUrl).
7. Location: address, hours (show "Open now"/"Closed" computed client-side from hours, with no-JS fallback table), distances, map facade (static image + "Open in Google Maps" + "Get directions" pills; iframe only after click).
8. FAQ (from src/data/faq.json) with details/summary.
9. Final CTA tile: "<Plan your stay|Book your table>" + three actions.
Home copy: 300–800 words total, natural mention of "<type> in <locality>". Subtle reveal animation (fade + 12px rise, 300ms, ease-out, once, disabled for reduced motion).
```

## §4 Rooms (hotels/resorts)
```
Create a rooms content collection (src/content/rooms/*.md with schema: name, slug, order, size, bed, maxAdults, maxChildren, view, amenities[], fromPrice (optional), showPrice (bool), photos[] (src/assets paths + alt), engineRoomCode (optional), summary) using the data I provide below / in <file>.
Build /rooms/ : intro (h1 "Rooms & suites at <Business>, <locality>"), filter chips (All / <types>) that work without JS (anchors) and enhance with JS, a grid of store-utility-style cards (18px radius, hairline, 24px padding, 4:3 photo with 8px radius): name 17/600, size · bed · guests, 4 amenity icons, "From ₹X / night" if showPrice, "View room ›" + Book pill.
Data:
<paste room data or "read data/rooms.csv">
```

## §5 Menu (restaurants/cafes)
```
Create src/data/menu.json from the menu I provide (categories → items: name, description, price, diet: veg|nonveg|egg|vegan, spice 0-3, allergens[], signature bool, new bool, availability). Build /menu/ as real HTML:
- h1 "<Cuisine> menu – <Business>, <locality>", last-updated date from the JSON.
- Sticky pill chips for categories (scroll to section; aria-current on active), "Veg only" toggle (JS enhancement; all items visible without JS).
- Each item: name ··· price (tabular-nums, right aligned), one-line description, diet marker (green square-dot veg / red triangle non-veg, with text label for screen readers), allergens as small text, "Signature"/"New" chip.
- Optional PDF download link if public/menu.pdf exists.
- CTA bar: Reserve + Order online links from business.json.
Add Menu JSON-LD (Menu → MenuSection → MenuItem with offers.price, priceCurrency <INR>, suitableForDiet where applicable).
Menu data:
<paste or point to file>
```

## §6 Detail pages (room detail / branch / event type)
```
Create dynamic detail pages /rooms/[slug]/ from the rooms collection (getStaticPaths). Each page: breadcrumb (Home › Rooms › <Room>) + BreadcrumbList JSON-LD, gallery (first photo large, others in a grid; accessible lightbox: dialog, Esc, arrows, swipe, focus return), h1 room name, key facts row, description, full amenities list in two columns, policies summary (check-in/out, cancellation from business.json/policies), price note, Book pill (engine deep link with engineRoomCode if set, else /contact/?room=<slug>), WhatsApp pill with message "Hi, I'd like to book the <room> for <dates>", other rooms (2 cards). Unique title/description per room. Optional HotelRoom JSON-LD (occupancy, bed, amenityFeature).
```

## §7 Gallery
```
Build /gallery/ from src/data/gallery.json (file, alt, category, orientation). Category chips (All, <Rooms, Property, Dining, Events, Surroundings>), responsive grid (3 cols desktop, 2 tablet, 1–2 phone) using <Picture> thumbnails (640w) and a lightbox that loads the 1600w version only on open. All images lazy except the first row. Each image has descriptive alt text. No external lightbox library.
```

## §8 About
```
Build /about/: h1 "About <Business>", story (from the copy I paste below, keep facts exactly), founders/chef section with photo, what makes us different (3 points), real awards/press with year and links (only those listed), team photo (optional), CTA tile. 980px reading width, 17px body.
Copy:
<paste approved copy>
```

## §9 Contact / Booking + enquiry form
```
Build /contact/ (and /reserve/ for restaurants if BOOKING_SPEC says so):
- NAP, click-to-call, WhatsApp, email (bookings@<domain>), hours table, map facade + Directions link, how to reach (airport/station/landmark), parking.
- Enquiry form per BOOKING_SPEC.md fields with labels, native inputs (date min=today, tel with autocomplete), consent checkbox linking /privacy/, inline validation, aria-live status, success and error states styled per DESIGN.md (pill submit in --color-primary).
- Backend: <A) Cloudflare Worker route src/pages/api/enquiry.ts with export const prerender = false using @astrojs/cloudflare: verify Turnstile token server-side (secret from env TURNSTILE_SECRET), validate input, simple per-IP rate limit, send email to <bookings@domain> via the send_email binding (or <Resend API>), return JSON> | <B) POST to <form service endpoint> with its spam protection>.
- Prefill from query params (?room=<slug>, ?date=) and set the matching WhatsApp message.
- Fire GA4 form_submit on success.
Use the Astro Docs MCP for the current Cloudflare adapter and env binding syntax. Don't commit secrets; tell me which wrangler secrets/bindings to create.
```

## §10 Offers / Events / Packages
```
Create an offers collection (title, slug, validFrom, validTo, summary, inclusions[], terms, photo, cta) and build /offers/ (only offers whose validTo >= build date; show "No current offers – ask us on WhatsApp" otherwise) and /offers/[slug]/. Same pattern for /events/ with capacity table and an event enquiry form variant (event type, date, guests, budget). Expired items are excluded from the sitemap.
```

## §11 Legal and policy pages
```
Add /privacy/, /terms/, and <hotels: /policies/ (check-in/out, cancellation & refund, ID, children, pets, smoking, extra bed)> <restaurants: /reservation-policy/ + allergen notice>. Use the texts I paste; where I give none, draft plain-language versions clearly marked [[PLACEHOLDER: owner to approve]]. Privacy must cover: enquiry form data and where it goes, WhatsApp/phone contact, analytics cookies, retention, contact person <email>, and India's DPDP Act 2023 <and GDPR if foreign guests>. Link all from the footer; link the policy summary near Book buttons. Same layout, 980px width, MPA.
```

## §12 404 page
```
Add a custom 404 page matching the design: short message, search-free links to Home, <Rooms|Menu>, Contact, plus WhatsApp and Call buttons. Make sure unknown URLs return HTTP 404 on Cloudflare.
```

## §13 On-page + local SEO + schema
```
Do the on-page and local SEO for this website.
Business: <name>, <type> in <locality, city>.
Main keyword: "<type> in <locality>"
Supporting keywords: <e.g. "lake view hotel udaipur", "rooftop restaurant near city palace", "family rooms udaipur", ...> (no competitor names)
1. Unique <title> (≤ 60 chars, pattern "<Topic> | <Business>, <Locality>") and meta description (120–160 chars, fact + action) for every page; one h1 per page; canonical; og:title/description/image/url/type + twitter:card (summary_large_image) with a 1200×630 OG image per page (fallback to the hero).
2. A reusable JSON-LD component that outputs the business block from business.json on every page: @type <Hotel|Resort|Restaurant|CafeOrCoffeeShop|...>, @id https://<domain>/#business, name, url, logo, image[], description, telephone, email, address (PostalAddress), geo, hasMap, openingHoursSpecification, priceRange, sameAs[], plus <checkinTime, checkoutTime, amenityFeature, numberOfRooms, petsAllowed> | <servesCuisine, menu, acceptsReservations>. Do NOT add aggregateRating or review markup.
3. Natural locality mentions in copy (no stuffing), descriptive alt text, internal links between related pages.
4. Use templates/schema/<type>.json from the skill as the shape reference.
```

## §14 FAQ
```
Add an SEO-friendly FAQ (src/data/faq.json) on <Home and/or /faq/> using only these real questions and the owner's answers:
<Q: ... A: ...>
Render with <details>/<summary> and output FAQPage JSON-LD that matches the visible text exactly. If an FAQ already exists, replace it.
```

## §15 Multi-language (optional)
```
Using https://docs.astro.build/en/guides/internationalization/ (check with the Astro Docs MCP), add <Hindi (hi), Telugu (te)> versions of every page under /<lang>/ with English as default at /. Translate UI strings via a dictionary file and page copy via per-language content files I will provide (use [[PLACEHOLDER: translation]] where missing; do not machine-translate legal pages). Add a language switcher (header + footer) that keeps the current page, hreflang alternates + x-default on every page, lang attribute per page, localized titles/descriptions, sitemap i18n alternates, and the matching Noto Sans subset font only on those language pages. No negative letter-spacing on Indic scripts.
```

## §16 GA4 + key events
```
Add this Google Analytics 4 tag to every page (<head>):
<paste gtag snippet>
Then wire events: whatsapp_click (page_location, item_name), call_click, form_submit (form_name), begin_booking (item_name, check_in, nights), directions_click, menu_view. Use event delegation on data-track attributes; no extra libraries. <If EU guests: add Consent Mode v2 default denied + a small consent banner styled per DESIGN.md.>
```

## §17 Bug / feedback batch
```
Fix these issues, test each on mobile (375px) and desktop, and tell me what you changed:
1. <...>
2. <...>
3. <client feedback item ...>
Don't change anything else.
```

## §18 Apple design review
```
Review every page against @DESIGN.md and these rules: one accent (--color-primary) used only for interactive elements, no purple/violet, no gradients, no shadows on cards/buttons/text, body 17px/1.47, headlines weight 600 with negative tracking, no weight 500, pills only for actions, cards 18px radius with hairline, full-bleed tiles with 0 radius alternating white/parchment/dark, 44px touch targets, visible focus rings, text over photos readable (scrim), subtle motion only (no bounce), reduced-motion respected. List violations by file, then fix them.
```

## §19 Favicon
```
I have added all the favicon files from realfavicongenerator.net into public/. Add this snippet to BaseLayout <head> and remove Astro's default favicon references:
<paste snippet>
```

## §20 Logo
```
Use this SVG as the site logo in the header and footer (inline, currentColor so it turns white on the hero/dark tiles, accessible name "<Business> home"). Don't touch the favicon.
<paste <svg>...</svg>>
```

## §21 Deploy decision + deploy
```
Is this website fully static, or does it need a server route (enquiry API)? Should I deploy to Cloudflare Pages or Workers?
```
```
I'm logged in to Cloudflare wrangler with access to the client's account (<account name>). Deploy this Astro site to Cloudflare <Pages|Workers> using the Astro Docs MCP for config. Add a "deploy" script to package.json. List the secrets/bindings I must create (<TURNSTILE_SECRET>, <send_email binding to bookings@domain>, <KV for rate limit>) and the wrangler commands; I will run the secret commands myself.
```

## §22 Duplicate copy + redirects
```
Create public/_headers so https://<project>.pages.dev/* gets "X-Robots-Tag: noindex" (two spaces before the header line) and /_astro/* gets "Cache-Control: public, max-age=31536000, immutable". Create public/_redirects with 301s from these old URLs: <list>. Deploy and verify with curl -sI that the pages.dev URL is noindex and https://<domain> is not.
```

## §23 Performance + accessibility pass
```
Run a performance and accessibility pass: every image through <Picture> with widths [640,1024,1600,2400], formats avif/webp, correct sizes, width/height; hero eager + fetchpriority=high; others lazy; heavy embeds (map/reviews/booking widget) behind click-to-load facades; total JS on Home < 50 KB; fonts self-hosted with font-display swap; contrast ≥ 4.5:1; aria-labels on icon buttons; lightbox and menu keyboard-accessible. Then run Lighthouse mobile on Home, <Rooms|Menu>, Gallery, Contact and report scores and remaining issues.
```

## §24 Content update (maintenance)
```
Update content only (no design/code changes unless needed): <e.g. new prices in src/data/menu.json from the sheet below; add offer "Monsoon Getaway" valid 1 Jul–30 Sep; replace hero photo with src/assets/photos/hero-monsoon.jpg>. Rebuild and list the pages affected so I can request indexing.
```

## §25 Search Console content refresh
```
Search Console shows these queries with impressions but few clicks: <list with page>. For each relevant query, improve the matching page (title/description, a short helpful section, or a real FAQ item synced with JSON-LD) or propose one new local guide page (e.g. "How to reach <Business> from <station>"). No thin or duplicate pages; no keyword stuffing.
```
