# Checklists

Tick each box, in order. The core is the creator's own "Website Checklist" (from compilefuture.com, used in both videos), expanded with the steps shown on screen. Items marked "Added" are best practice and not from the videos.

## A. Idea go/no-go
- [ ] The problem is small, real, and searched for (yours, your field's, or a Reddit/Quora "is there a tool for…" post)
- [ ] The main keyword is what the ranking sites actually use
- [ ] Ahrefs US volume is about 100–1,000 for a beginner (up to 10k once experienced)
- [ ] Pages 1–4 show weak, off-intent results: Reddit/Quora/PDF/app/gov, or top domains without the exact keyword
- [ ] At least one competitor gets real traffic (Ahrefs traffic checker), so demand is proven
- [ ] You have listed concrete flaws you will fix, plus extra variant features
- [ ] Buildable without a paid API (ideally static)
- [ ] A short available .com contains the keyword
- [ ] Added: ad-safe topic and an evergreen need

## B. Build (creator's checklist plus on-screen steps)
- [ ] Project scaffolded: Astro, git, Tailwind v4, sitemap, DESIGN.md, tailwind-4-docs skill, Astro Docs MCP
- [ ] Website created with the prompt (competitor URL included; plan mode)
- [ ] One page per feature variant; MPA, not SPA
- [ ] All bugs fixed; clearly better than every page-1 competitor
- [ ] Dark mode with a toggle
- [ ] Mobile responsive (checked in the DevTools device toolbar)
- [ ] Logo and favicon from logofa.st, favicon set from realfavicongenerator.net, SVG logo in the header
- [ ] SEO done with the prompt: keyword, supporting keywords, OG tags, 600–1200 words of home-page copy
- [ ] FAQ section (Ahrefs Questions + People Also Ask) with JSON-LD FAQPage
- [ ] Privacy Policy, About Us, Terms & Conditions and Contact Us pages, linked from the home page header and footer
- [ ] Error pages (404, 500)
- [ ] robots.txt (with a Sitemap: line)
- [ ] sitemap.xml (check after `npm run build && npm run preview`)
- [ ] Google Analytics code
- [ ] Optional: multi-language (i18n + hreflang)
- [ ] `scripts/seo_audit.py http://localhost:4321 --keyword "<kw>"` reports 0 FAIL
- [ ] Everything committed; private GitHub backup (optional)

## C. Deploy and domain
- [ ] Cloudflare account created; `npx wrangler login` done
- [ ] Asked the agent "static? Pages or Workers?"; deployed; `npm run deploy` script added
- [ ] Tested on the temporary *.pages.dev / *.workers.dev URL (desktop + phone)
- [ ] Domain bought last: 1-year term, no add-ons, total and renewal compared, privacy considered, auto-renew OFF
- [ ] Domain added to Cloudflare (free plan); registrar nameservers switched; "protected by Cloudflare" shown
- [ ] Custom domain attached: root and www both load over HTTPS
- [ ] Duplicate copy removed: `_headers` noindex on Pages, or workers.dev disabled on Workers. Verified with curl or the audit's `--pages-dev`
- [ ] Email routing: hello@domain → verified Gmail, tested (check spam)
- [ ] The creator's checklist item "add mail routing in cloudflare for getting emails in your gmail" is done

## D. Launch day
- [ ] GSC: Domain property verified with a TXT record in Cloudflare
- [ ] GSC: sitemap-index.xml (+ sitemap-0.xml) submitted
- [ ] GSC: home URL inspected and "Request indexing" clicked
- [ ] Bing Webmaster: imported from GSC, URL submitted, sitemap submitted
- [ ] GA4: "Test installation" detects the tag → Confirm
- [ ] Shared on Reddit, Quora, socials and with friends (templates/launch-posts.md)
- [ ] `seo_audit.py https://<domain> --keyword "<kw>" --pages-dev <pages.dev url>` reports 0 FAIL
- [ ] Row added to templates/site-tracker.csv

## E. AdSense
- [ ] Site at least 1–2 months old
- [ ] GSC Performance shows 2–10+ ORGANIC clicks every day (video 1: ≥10 daily users in GA)
- [ ] Policy pages linked; navigation clear; mobile OK; real content
- [ ] One personal AdSense account with 2-step verification
- [ ] Site added; `public/ads.txt` deployed and loading; Verify → Request review (consent message: first option)
- [ ] If rejected: fix the specific error (low-value content → richer real content), deploy, I confirm → Request review
- [ ] After approval: Auto ads code in `<head>`, deployed, Auto ads ON + auto-optimise ON, Apply to site
- [ ] Payment profile, address/PIN and bank completed; payout at $100

## F. Every month
- [ ] Launch the next tool (1/month baseline)
- [ ] Interlink drip: no links to/from sites under 1 month old; then +1 link every ~2–4 weeks, related tools only
- [ ] GSC: new queries → add FAQ entries or variant pages, request indexing
- [ ] Don't publicise winning ideas or domains
- [ ] Month 11: renew winners (compare registrar renewal prices; transfer if cheaper), let losers lapse

## G. Every change (update loop)
- [ ] Commit before prompting → new agent session → prompt → test (`npm run dev`) → commit + sync → `npm run deploy` → check the live site → request indexing if it's an important page
