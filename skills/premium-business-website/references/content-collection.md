# Content collection (the real bottleneck)

Most client sites are late because content is late. Send `templates/content-checklist.md` right after the deposit, set a date, and build with clearly marked placeholders (`[[PLACEHOLDER: room size]]`) so the client sees exactly what's missing. `seo_audit.py` fails on any `[[PLACEHOLDER` left in the build.

## 1. Single source of truth: `src/data/business.json`
The scaffold creates it from `templates/business.json`. Name, address, phone, WhatsApp, email, hours, geo, social links, booking links, price range, cuisine/amenities live here **once**. Header, footer, contact page, JSON-LD and the sticky action bar all read from it. This keeps NAP (Name, Address, Phone) identical everywhere, which matters for local SEO, and makes updates a one-line edit.

Rules:
- NAP must match the Google Business Profile character for character (same business name, same address format, same main phone).
- Phone in E.164 for links (`+919876543210`), formatted for display (`+91 98765 43210`).
- Hours in 24h per day; note seasonal hours and holidays separately.

## 2. Structured content (easy to update later)
Use Astro content collections (`src/content/`) or JSON in `src/data/`:
- **Hotels/resorts:** `rooms/*.md` (name, slug, size m²/sq ft, bed, max guests, view, amenities[], from-price, photos[], short + long description, booking deep link), `amenities.json`, `policies.md` (check-in/out, cancellation, ID, pets, smoking, children, extra bed), `offers/*.md` (title, dates, terms), `attractions.json` (name, distance, minutes by car).
- **Restaurants/cafes:** `menu.json` (categories → items: name, description, price, veg/non-veg/vegan/egg, spice level, allergens, signature/new flags, photo optional, available times), `specials/*.md`, `events/*.md`, `outlets.json` for multi-branch.
- **All:** `testimonials.json` (quote, name, source, date, link; only with permission or from public reviews quoted briefly with source), `faq.json` (question, answer), `team.json` (optional), `gallery.json` (file, alt, category, orientation).

## 3. Photos
Photos sell rooms and food. Prefer a professional shoot for Business/Premium packages.

Shot list (hotels): exterior day + dusk, entrance/lobby, every room type (wide from the corner, bed detail, bathroom, view from window/balcony), pool/spa/gym, restaurant/bar, breakfast spread, events hall, neighbourhood/landmark, staff welcoming (with consent).

Shot list (restaurants/cafes): facade with signage, interior wide (day and evening), bar/counter, 10–20 signature dishes (45° and top-down, natural light), drinks, kitchen action, chef/owner portrait, private dining, outdoor seating.

Rules:
- Landscape 3:2 or 16:9 for heroes, at least 2400px wide; portraits for mobile hero crops if possible.
- No watermarks, no OTA screenshots, no photos taken from Google Maps uploaded by guests (copyright belongs to the guest), no photos of guests without consent.
- Phone photos are OK if sharp, level and well lit; avoid heavy filters.
- Stock photos only for generic textures, never as "our room" or "our food".
- Run `scripts/optimize_images.py` on the raw folder before committing (see performance-and-images.md). Keep raw originals outside the repo (client Drive).

## 4. Writing copy with the owner
- Interview the owner for 15 minutes about the story, what guests praise (read their Google reviews for words guests actually use), and the 3 things that make the place different. Turn that into copy; send it for approval.
- Short, concrete, sensory. "Rooftop tables facing the Charminar, open till 1 AM" beats "a unique dining experience".
- Each page: one h1 with type + locality naturally ("Boutique hotel in Fort Kochi"), 150–600 words depending on the page, facts the guest needs (prices, timings, distances, policies).
- Avoid AI-sounding filler ("nestled", "tantalising", "culinary journey", "elevate your stay"). Run the copy past the owner for factual accuracy.
- Regional-language copy should be written or reviewed by a native speaker, not just machine-translated.

## 5. Legal and policy content
Collect or draft (owner approves; you are not their lawyer):
- Privacy policy (what the enquiry form collects, WhatsApp, analytics cookies, retention, contact). In India mention the Digital Personal Data Protection Act, 2023; for EU guests GDPR + a cookie consent banner if analytics/ads cookies are used.
- Terms of use.
- Hotels: booking, cancellation and refund policy; house rules; check-in ID requirements.
- Restaurants: reservation/no-show policy, allergen disclaimer, FSSAI licence number display if applicable.
- If online payment is added (e.g. Razorpay/Stripe), gateways usually require visible Contact, Terms, Privacy, Refund/Cancellation (and sometimes Shipping/Delivery) pages before activation.

## 6. Tracking what is missing
Keep the content checklist in the project root (`CONTENT_CHECKLIST.md`), tick items as they arrive, and send the client one reminder list per week. Never let the agent invent content to fill gaps; use visible placeholders.
