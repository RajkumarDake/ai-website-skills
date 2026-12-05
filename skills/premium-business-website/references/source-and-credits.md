# Source and credits

## What was reused from skill #1 (micro-tool-website-business)
Skill #1 is distilled from two Compile Future videos (YouTube @CompileFuture: "0 Jobs to ₹4L/Month" tDeLeyPvZn0 and "0 Jobs to ₹50 LPA" MeplZvhGkQI) and the prompts/checklist on compilefuture.com. This skill reuses and adapts these parts of it:

| Skill #1 part | Here | Change |
|---|---|---|
| Astro MPA + Tailwind v4 + sitemap, tailwind-4-docs skill, Astro Docs MCP | references/website-build.md, scripts/scaffold_site.sh | Apple DESIGN.md instead of Vercel; brand tokens; business.json; client docs; AGENTS.md |
| Plan-mode creation prompt, bug batch, favicon/logo prompts, SEO/FAQ/legal/404/sitemap/GA/deploy/i18n prompts | templates/prompts.md | Rewritten per page for hotels/restaurants; local SEO + schema; booking/enquiry |
| Git before every prompt, `/clear` per task, dev vs build | references/website-build.md | Same rules, plus release tags and client repos |
| Cloudflare Pages vs Workers, wrangler, custom domain, duplicate-content fix, email routing, update flow | references/hosting-and-deploy.md, references/domain-and-email.md | Client-owned accounts, members, secrets, redirects from old sites, sending email |
| Registrar comparison, nameservers | references/domain-and-email.md | Brand names, .in/.co.in, client as registrant, auto-renew ON |
| On-page SEO, OG tags, FAQ JSON-LD, sitemap/robots, GSC, Bing, GA4 | references/local-seo-and-schema.md | Local intent, LocalBusiness schema, GBP, maps, reviews, key events |
| seo_audit.py | scripts/seo_audit.py | Local business checks instead of AdSense checks |
| Checklists | references/checklists.md | Discovery → handover → maintenance |

Dropped from skill #1: AdSense, micro-tool idea finding, keyword-volume validation, exact-match keyword domains, interlink drip, "one site a month" business model, domain auto-renew OFF advice.

## What is new in this skill (Added)
Client discovery, packages and pricing, proposal/quote, content collection, photo shot lists, booking/reservation flows (WhatsApp, call, form + Turnstile + Workers email, booking-engine deep links, reservation platforms, payment links), page sets per business type, Google Business Profile, schema.org Hotel/Restaurant/LocalBusiness JSON-LD, maps facade, review handling, multilingual for Indian/tourist audiences, image pipeline and performance budget, accessibility, handover, maintenance plans, offboarding, and the scripts `optimize_images.py` and `brand_accent.py`. These are general best practice, not claims from the Compile Future videos. Prices are indicative and should be adjusted to the market.

## Design system
`design/apple/DESIGN.md`: "DESIGN.md inspired by apple" from getdesign.md (`npx getdesign@latest add apple`), part of VoltAgent's awesome-design-md collection, MIT License (see `design/apple/LICENSE` and `design/apple/SOURCE.md`). Not affiliated with or endorsed by Apple Inc. Apple, SF Pro and apple.com are trademarks of Apple Inc.

## Facts to re-check over time
Free-tier limits (Cloudflare Workers, form services, email APIs), Astro adapter/env syntax, Google rich-result eligibility, GBP features, registrar prices. Use official docs (and the Astro Docs MCP) at build time.
