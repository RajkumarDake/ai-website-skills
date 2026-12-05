---
name: premium-business-website
description: Use when building a professional website for a hotel, restaurant, cafe or similar local business (resort, homestay, bakery, bar, banquet hall) for a paying client. Covers client discovery, pricing and proposal, content collection, an Apple-style design system adapted to the brand, Astro + Tailwind build with an AI coding agent, rooms/menu/gallery pages, booking and reservation enquiries (WhatsApp, call, form, booking engine), local SEO with Google Business Profile and schema.org Hotel/Restaurant/LocalBusiness JSON-LD, image performance, free Cloudflare hosting, domain and email, Search Console and GA4, then handover and maintenance.
license: MIT
metadata:
  version: 1.0.0
  source: "Build/deploy workflow adapted from the micro-tool-website-business skill (Compile Future videos); design system = Apple DESIGN.md from getdesign.md / VoltAgent awesome-design-md (MIT); client-business parts added."
  works_with: "Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Antigravity, Hermes, any agent that reads SKILL.md"
---

# Premium business website (hotels, restaurants, cafes, resorts)

The job: a real local business pays you for a website that makes the phone ring, fills WhatsApp with booking enquiries, and shows up when people search "hotel near <place>" or "best cafe in <area>". The site must look premium (Apple-style: big photography, calm type, lots of air, one accent colour), load fast on a cheap phone over 4G, and be easy for the owner to keep up to date. You build it with an AI coding agent in Astro + Tailwind, host it free on Cloudflare, and hand it over cleanly.

This is a service business, not a traffic gamble. Success = the client signs, pays the deposit, gets a live site on schedule, sees enquiries, and pays for maintenance.

## Ground rules
1. **Discovery before code.** No build starts without a filled `CLIENT_BRIEF.md`, a signed (or written "OK") proposal and the deposit. Scope creep is the main way these projects lose money.
2. **The client owns everything:** domain, Cloudflare account, Google Business Profile, GA4, Search Console, WhatsApp number. You get member/manager access. Never register the client's domain in your own name.
3. **Real content only.** Real photos, real prices, real menu, real reviews (with permission). Never invent reviews, ratings, awards or star categories. Never put fake `aggregateRating` in schema.
4. **Conversion first:** every page has a visible way to act: WhatsApp, Call, Book/Reserve, Directions. On mobile a sticky action bar is mandatory.
5. **Apple design system, adapted to the brand.** Follow `design/apple/DESIGN.md` plus `references/apple-design.md`. Swap Action Blue for ONE accent taken from the client's logo (contrast-checked). No purple/violet accents, no decorative gradients, no stock-photo slop.
6. **Static first.** Astro MPA, zero JS by default, Cloudflare Pages/Workers static assets. Add a server route only for the enquiry form. Don't build your own payment or room-inventory system; link or embed the client's booking engine / payment links.
7. **Performance budget:** hero image <= 250 KB, any other image <= 150 KB, LCP < 2.5 s on mobile, all images WebP/AVIF with width/height set.
8. **Git before every agent prompt; new agent session per task.** Undo bad AI edits with git, not more tokens.
9. **Agents never type passwords, OTPs, card numbers or verification codes.** The client (or you, as the human) does logins, payments, GBP video verification and DNS verification clicks.

## End-to-end workflow (agent-executable)

| # | Phase | Do | Reference / tool |
|---|---|---|---|
| 1 | Discovery | Run the questionnaire with the owner (call or visit). Capture goals, business type, rooms/menu, booking method, languages, competitors they admire, budget, deadline, who updates content. | `templates/client-brief-questionnaire.md`, references/client-discovery-and-pricing.md |
| 2 | Quote | Pick a package (Starter / Business / Premium), list scope, timeline, what the client supplies, payment schedule (50/40/10 or 50/50), maintenance plan. Send the proposal; get written OK + deposit. | `templates/proposal-and-quote.md` |
| 3 | Content | Send the content checklist. Collect logo (SVG ideally), photos (or book a shoot), room/menu data, prices, policies, NAP (name, address, phone), hours, GBP link, social links, testimonials with permission. Track what is missing. | `templates/content-checklist.md`, references/content-collection.md |
| 4 | Booking spec | Decide the booking/reservation path: WhatsApp + call + enquiry form (default), or deep link/embed to the hotel's booking engine / restaurant reservation platform. Fill the spec. | `templates/booking-flow-spec.md`, references/booking-and-enquiries.md |
| 5 | Setup | Install Git, Node LTS, editor, an AI agent. Scaffold: Astro + Tailwind v4 + sitemap + Apple DESIGN.md + brand tokens + `business.json` (single source of NAP) + tailwind-4-docs skill + Astro Docs MCP. | `scripts/scaffold_site.sh <domain> --type hotel --accent '#hex'`, references/website-build.md |
| 6 | Images | Optimise the client's raw photos (camera/phone files are 3–15 MB) into web sizes before they enter the repo. | `scripts/optimize_images.py raw/ src/assets/photos/`, references/performance-and-images.md |
| 7 | Design | Derive the accent from the logo, check contrast, apply the Apple tokens. Hero = one great photo, full-bleed. Light/parchment/dark tile rhythm. | references/apple-design.md, `scripts/brand_accent.py` |
| 8 | Build | Plan mode, then page prompts one by one: Home, Rooms or Menu (+ detail pages), Gallery, About, Contact/Booking, Offers/Events, legal pages, 404. MPA, content in `src/content`/`src/data` so updates are edits to JSON/Markdown. | `templates/prompts.md`, references/pages-by-business-type.md |
| 9 | Conversion | Sticky mobile action bar (WhatsApp / Call / Book), click-to-call `tel:`, `wa.me` with a pre-filled message, enquiry form (Worker + Turnstile, or a form service), map + Directions, review CTA. | references/booking-and-enquiries.md |
| 10 | Local SEO | Unique title/description per page with "<type> in <locality>", schema.org JSON-LD (Hotel/Resort/Restaurant/CafeOrCoffeeShop + PostalAddress, geo, hours, priceRange, menu/checkin), FAQPage, OG tags, sitemap, robots, hreflang if multilingual. | references/local-seo-and-schema.md, `templates/schema/*.json` |
| 11 | Polish | Mobile pass (DevTools devices), accessibility pass (contrast, alt, focus, 44px targets, reduced motion), performance pass, optional dark mode, favicon + SVG logo. | references/performance-and-images.md, references/apple-design.md |
| 12 | Audit | `npm run build && npm run preview`, then `python3 scripts/seo_audit.py http://localhost:4321 --type hotel --locality "<area>"` until 0 FAIL. Show the client the preview URL; collect one consolidated feedback list. | `scripts/seo_audit.py`, references/checklists.md |
| 13 | Deploy | Client creates/logs into Cloudflare and invites you (or runs `npx wrangler login` with you). Deploy (Pages if fully static, Workers if the form endpoint lives in the site). Test the temporary URL. | references/hosting-and-deploy.md |
| 14 | Domain + email | Client buys/owns the domain (brand name, .com or .in/.co.in, see domain reference). Nameservers to Cloudflare, attach root + www, noindex the pages.dev/workers.dev copy, Email Routing (bookings@ / hello@ → owner's Gmail). | references/domain-and-email.md, references/hosting-and-deploy.md |
| 15 | Google | Google Business Profile: website link, booking/menu links, categories, hours, photos, review link. Search Console (domain property, sitemap, request indexing), Bing import, GA4 + conversion events (whatsapp_click, call_click, form_submit). | references/local-seo-and-schema.md |
| 16 | Handover | Fill the handover doc: accesses, how to edit menu/rooms/prices, how to deploy, backups, support terms. 30-minute training call. Collect the final payment. | `templates/handover-doc.md`, references/handover-and-maintenance.md |
| 17 | Maintain | Monthly: content updates, seasonal offers, GSC/GA report, uptime + audit, review replies reminder, renewals. Log every client in the tracker. | references/handover-and-maintenance.md, `templates/client-tracker.csv` |

Update loop for every later change: commit, prompt the agent, `npm run dev`, check mobile, commit, `npm run deploy`, check the live site, request indexing in GSC if a page is new or changed a lot.

## Files
- `design/apple/DESIGN.md` (+ `LICENSE`, `SOURCE.md`): the Apple design system, vendored from getdesign.md / VoltAgent awesome-design-md (MIT)
- `references/apple-design.md`: how to apply the Apple system to a hotel/restaurant and adapt it to the brand
- `references/client-discovery-and-pricing.md`: discovery call, packages, pricing, proposal, payment terms, scope control
- `references/content-collection.md`: what to collect, photo shot list, writing copy with the owner, menus and room data
- `references/website-build.md`: stack, setup, scaffold, agent workflow, git, favicon/logo, editing model
- `references/pages-by-business-type.md`: page sets and section order for hotels, resorts, restaurants, cafes
- `references/booking-and-enquiries.md`: WhatsApp, call, enquiry form (Workers + Turnstile), booking engines, reservations, payments
- `references/local-seo-and-schema.md`: on-page + local SEO, Google Business Profile, JSON-LD, reviews, maps, GSC, Bing, GA4, multilingual
- `references/performance-and-images.md`: image pipeline, Core Web Vitals, accessibility
- `references/hosting-and-deploy.md`: Cloudflare Pages vs Workers, deploy, custom domain, duplicate copy, forms backend, account ownership
- `references/domain-and-email.md`: choosing and buying the domain in the client's name, registrars, nameservers, email routing and sending
- `references/handover-and-maintenance.md`: handover, training, maintenance plans, renewals, offboarding
- `references/checklists.md`: per-phase checklists from discovery to monthly maintenance
- `references/source-and-credits.md`: what was reused from skill #1, what is new, credits
- `templates/`: client brief questionnaire, content checklist, booking-flow spec, proposal + quote, handover doc, build prompts, schema JSON-LD examples, `business.json`, `_headers`, client tracker
- `scripts/`: `scaffold_site.sh`, `seo_audit.py`, `optimize_images.py`, `brand_accent.py` (Python 3 stdlib + bash; the image script uses Pillow, ffmpeg, cwebp or macOS sips, whichever exists)
