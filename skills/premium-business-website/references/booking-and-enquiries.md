# Booking, reservations and enquiries

The website's job is to turn a visitor into a conversation or a confirmed booking with the least friction and zero commission. Pick the path in `BOOKING_SPEC.md` (template: `templates/booking-flow-spec.md`) before building.

## 1. Choose the path
| Situation | Path | Notes |
|---|---|---|
| Small hotel/homestay without a booking engine | **Enquiry-first:** WhatsApp + Call + enquiry form (dates, guests, room type) | Owner confirms availability and sends a payment link/UPI. Most common in India; build this by default. |
| Hotel with a booking engine / channel manager (eZee, Cloudbeds, SiteMinder, STAAH, Djubo, Little Hotelier, Mews, …) | **Book now → engine** deep link (with check-in/out/guests/room code parameters if supported) or the engine's official widget | Ask the client for the engine's "website booking link" and parameter docs. Keep WhatsApp/Call as backups. Never rebuild inventory/rates. |
| Hotel wanting Google "Book on Google" / free booking links | Through the engine or channel manager's Google Hotel Center integration | That is a connectivity-partner setup, not website code. Mention it as an upsell; the website still needs direct-booking CTAs. |
| Restaurant taking reservations by phone/WhatsApp | **Reserve form** (name, phone, date, time, party size, notes) + WhatsApp + Call | Form goes to the owner's email/WhatsApp; owner confirms. |
| Restaurant on a reservation platform (OpenTable, Resy, SevenRooms, Tablecheck, District/EazyDiner in India, …) | Platform widget or deep link | Load widgets only on `/reserve/` and only after interaction if heavy. |
| Delivery/takeaway | Link to Zomato/Swiggy/own ordering, or WhatsApp order with menu | Don't build carts unless it's a paid Premium scope. |
| Events/banquets/catering | Dedicated enquiry form (event type, date, guests, budget) | Higher value leads: also email + WhatsApp notify. |
| Deposits/advance payments | Payment links (Razorpay/Stripe/PayU Payment Links or UPI QR) sent after confirmation | No card fields on the site. Gateways require policy pages (see content-collection.md). |

## 2. WhatsApp click-to-chat
- Link format: `https://wa.me/<countrycode+number, digits only>?text=<url-encoded message>` e.g. `https://wa.me/919876543210?text=Hi%2C%20I%27d%20like%20to%20book%20a%20Deluxe%20Room%20for%2012-14%20Jan%2C%202%20adults.`
- Pre-fill context per page: room name on room pages, "table for _ on _" on the reserve page, event type on events.
- Use the client's WhatsApp Business number; set up a greeting/away message and quick replies in WhatsApp Business (part of handover).
- Floating WhatsApp button: one, bottom-right on desktop; on mobile it lives in the bottom action bar (don't stack both).
- Track clicks as GA4 events (`whatsapp_click` with `page_location`, `item_name`).

## 3. Call
- `<a href="tel:+919876543210">+91 98765 43210</a>` with the display format; one primary number everywhere (same as GBP).
- Show hours near the call button ("Calls 8 AM – 11 PM"). Track `call_click`.

## 4. Enquiry / reservation form
Fields (keep it short): name, phone (with country code), email (optional for restaurants), dates or date+time, guests/party size, room type or occasion, message, consent checkbox text linking to the privacy policy. Use native inputs (`type="date"`, `type="tel"`, `inputmode="numeric"`), labels, sensible min dates (today), and client-side validation messages plus server validation.

Backends (pick one):
1. **Cloudflare Worker endpoint (default for Business/Premium):** Astro on Cloudflare Workers with the `@astrojs/cloudflare` adapter and a server route `src/pages/api/enquiry.ts` (`export const prerender = false`). It:
   - verifies a **Cloudflare Turnstile** token (free, invisible-ish CAPTCHA) server-side,
   - validates and rate-limits (per IP, e.g. 5/hour, via Workers KV or the Rate Limiting binding),
   - sends the enquiry to the owner via the **Email Routing `send_email` binding** (destination must be a verified address in Email Routing) or a transactional email API (Resend, Postmark, Brevo free tiers),
   - optionally pings a WhatsApp/Telegram notification (WhatsApp Cloud API requires Meta business verification; Telegram bot is simplest for owners who use it),
   - returns JSON; the page shows a clear success state with "We'll reply on WhatsApp within 30 minutes" (only promise what the owner commits to).
   Ask the agent to use the Astro Docs MCP for the current adapter and env-binding syntax; it changes between Astro versions.
2. **Form service (Starter, fully static site):** Web3Forms / Formspree / Getform / Basin (check current free limits). Add their spam protection or Turnstile. Fastest to set up; data passes through a third party, so mention it in the privacy policy.
3. **Google Form / Sheet:** only if the owner insists; style suffers.

Never store enquiries in the site repo. If the owner wants a log, use their email/Sheet/CRM.

## 5. Booking engine deep links
- Collect: engine name, property ID, base booking URL, supported query params (check-in, check-out, adults, children, room/rate code, promo code, language, currency).
- Build a small date/guest picker on the site that assembles the URL and opens the engine (same tab on mobile, new tab on desktop is optional).
- Test with real dates; confirm the engine shows the right property, dates and currency.
- Add UTM parameters if the engine supports them so the client sees website-driven bookings in the engine reports.
- Track `begin_booking` in GA4 when the deep link is opened.

## 6. Mobile sticky action bar (mandatory)
- Fixed bottom bar on screens < 834px: [WhatsApp] [Call] [Book/Reserve]. Parchment 80% + blur, 64px tall + `env(safe-area-inset-bottom)`, pills >= 44px.
- Add `padding-bottom` to the body so it never covers the footer or form buttons. Hide it on the form page when the keyboard is open if it overlaps.

## 7. Trust near the CTA
- Real rating with source and link ("4.6 ★ on Google, 1,240 reviews"), updated monthly in business.json. Don't scrape; copy the figure manually.
- Direct-booking benefits only if true: "Best rate when you book direct", "Free early check-in on request", "Complimentary welcome drink".
- Clear policies: cancellation summary near the Book button.

## 8. Acceptance tests (add to the audit before launch)
- [ ] WhatsApp opens the right number with the right pre-filled text on Android and iPhone
- [ ] Call link dials the right number
- [ ] Form: success, validation errors, spam blocked (Turnstile), email received within a minute, reply-to = guest email/phone
- [ ] Booking deep link lands on the right property with dates and guests
- [ ] GA4 DebugView shows whatsapp_click / call_click / form_submit / begin_booking
- [ ] Owner has done a real test enquiry end to end and knows where enquiries arrive
