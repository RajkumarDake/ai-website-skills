# On-page SEO, trust pages, and launch to search engines

## 1. On-page SEO (prompt: templates/prompts.md §5)
- **Inputs:**
  - The **main keyword**.
  - **Supporting keywords** from Ahrefs related terms and Google autocomplete, comma-separated or one per line.
  - **Exclude:** irrelevant or invalid terms ("vco online ruler", "ring sizer" for a ruler that doesn't size rings), **competitor brand names** (WhatTheFont, Canva, Adobe, "what the font"), and features you don't have ("extension"). Bad keywords can hurt ranking.
- **Ask for:**
  - proper **OG meta tags**: og:title, og:description, og:image, og:url, og:type. They create the link preview and matter for SEO.
  - a title and description built around the keyword
  - a block of **600 words (video 1) / 800–1200 words (video 2 prompt)** about the tool on the home page. Pure tool pages with no text rarely rank.
- **The agent typically also adds:**
  - JSON-LD (WebApplication etc.)
  - headings and alt text
  - Blog-listed extras: `<title>` with the keyword, meta description under 160 chars, descriptive alt text, clean URLs like `/online-ruler`
- **Speed is a ranking factor.** Cloudflare's CDN edge serves from the nearest country; static Astro means no JS bloat.
- Added: one `<h1>`, a canonical URL, `lang` on `<html>`, a twitter:card, and an OG image of 1200×630. Internal links go between the variant pages.

## 2. FAQ section (prompt §6)
- **Questions:** Ahrefs "Questions" tab plus Google "People Also Ask". Expand questions to load more; if PAA is missing, search "what <keyword>". Dedupe and keep only relevant ones, one per line.
- **Format:** an SEO-friendly visible FAQ **plus JSON-LD `FAQPage`** structured data (the prompt includes the schema example).
- Competitors often have no FAQ, which is an easy edge. If the SEO prompt already added a generic FAQ, replace it with this one.

## 3. Trust and AdSense-required pages (prompt §7)
- **Privacy Policy, Terms & Conditions, About Us, Contact Us.** Without them, AdSense will not approve the site.
- They must be **clearly visible from the home page:**
  - Video 1 added links in the hero/header as well as the footer, and fixed a footer that didn't render on the home page.
  - Repeat the MPA line in the prompt.
- **Contact:** use the professional address from Cloudflare Email Routing (hello@domain). It looks more professional than a Gmail address.

## 4. Error pages (prompt §8)
- A custom **404** (wrong URL) and **500** (server error, relevant for dynamic/Workers sites) instead of Astro's default page.
- Test by opening a random URL.

## 5. sitemap.xml and robots.txt (prompt §9)
- **sitemap:**
  - Uses `@astrojs/sitemap` (the scaffold adds it; it needs `site` in the config). It outputs `sitemap-index.xml` plus `sitemap-0.xml`.
  - It exists only after `npm run build`; view it with `npm run preview`.
  - Prompt wording from video 2: "create sitemap.xml for this website, use the Astro Docs MCP to check how to add it".
- **Why both:** Googlebot reads `/robots.txt` first, follows its `Sitemap:` line, and gets every URL in one place. Without a sitemap it has to discover pages link by link and sometimes misses them (both videos).
- **Small vs large sites:** a small site may produce a single sitemap file. A large or dynamic site gets `sitemap-index.xml` plus `sitemap-0.xml`, … because one sitemap file can only hold a limited number of URLs. Submit whatever your robots.txt points to (video 2).
- **robots.txt:**
  - Lives in `public/robots.txt`. It allows crawling, disallows private areas (e.g. admin) and includes a `Sitemap: https://<domain>/sitemap-index.xml` line.
  - Create the sitemap first, then robots with its link.
  - Cloudflare may append its own AI-bot rules later; that's fine.

## 6. Google Analytics 4 (prompt §10)
**Create the property** at analytics.google.com:
1. Admin → Create → **Property**.
2. Name, time zone/country, currency.
3. Industry: Computers & Electronics. Size: Small. Objective: traffic & user engagement.
4. Web stream: https + the domain without https in the field, plus a stream name.
5. Create & continue → Install manually → copy the gtag snippet.

Video 1 path for a first-time user: analytics.google.com → **Start measuring** → account name → property name + time zone → industry (Computer), size Small, objectives → Create → accept the terms → Web stream.

**Add it to the site:**
1. New session, then "add this Google Analytics code in this website" plus the snippet.
2. Commit, then `npm run deploy`.
3. View Page Source on the live domain and search for the G- id.
4. GA: Test installation → "Google tag detected" → Confirm → Next → Continue to Home. "Data collection pending" right after setup is normal.
5. Some of the first "users" you see are bots (video 1). With several sites, switch between them with **All accounts** (video 2).

**Reports:**
- Realtime (active users in the last 30 minutes), daily active users
- countries, pages
- acquisition channels: Organic search; "Video" means YouTube referrals

## 7. Google Search Console (after the domain is live)
1. search.google.com/search-console → Start now → **Domain** property. Enter the bare domain, no https.
2. Verification: choose "Any DNS provider" and copy the TXT value. In Cloudflare: Domains → your domain → DNS → Records → Add record:
   - Type: TXT, Name: `@`, Content: the `google-site-verification=…` value
   - Save, wait about 5–10 s, then Verify. Don't touch the MX/SPF (email) or Worker records.
3. **Sitemaps:**
   - Submit the sitemap URL found in `https://<domain>/robots.txt`. Open it first to check it loads.
   - Submit both `sitemap-index.xml` and `sitemap-0.xml`.
   - "Couldn't fetch" usually fixes itself; refresh later.
4. **URL inspection:**
   - Enter `https://<domain>` and Request indexing. Do it once; indexing takes 3–4 days to a month.
   - Re-request for a changed or new important page.
   - Many pages are handled by the sitemap.
5. **Data:**
   - Performance data appears after about 2 days. Track queries, clicks, impressions and average position over 28 days, per country.
   - The favicon appears in results on its own after about 7–14 days. Don't fiddle; he broke things trying.
   - Check **Messages** (the notifications bell) and the indexing reports. GSC is where Google tells you about errors that stop a page from being indexed (video 2).

## 8. Bing Webmaster Tools
1. bing.com/webmasters → Get started → sign in with Google → Add site → **Import from Google Search Console**.
2. Then URL inspection / URL submission with the https URL → Request indexing / Submit.
3. Submit the sitemap index plus `sitemap-0.xml`.
4. Bing's tool is flaky; Google matters most. (Blog note: Bing powers DuckDuckGo, Yahoo and some AI search.)

## 9. Multi-language (optional, from the creator's published prompts)
- **Multi-language on one domain:** use the Astro i18n recipe (docs.astro.build/en/recipes/i18n/) for es, ja, fr, de, pt, ko, it, with hreflang on every language page. Prompt §13.
- **Single-language clone for another market:** a separate domain with the local keyword (e.g. reguatamanhoreal.com for Brazil/Portuguese). The whole site is rewritten in that language, with no /lang pages and Portuguese hreflang. Prompt §14.

## 10. Launch-day sequence
1. Deploy and attach the domain.
2. Fix the duplicate content (see hosting-and-deploy.md).
3. Set up GSC (verify, sitemap, request indexing) and Bing (import, submit).
4. Test GA.
5. Promote the site (see traffic-and-backlinks.md).
6. Re-run `scripts/seo_audit.py https://<domain> --keyword "<kw>" --pages-dev https://<project>.pages.dev`.
