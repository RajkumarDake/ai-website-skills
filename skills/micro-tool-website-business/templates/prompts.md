# Prompt library

Run each prompt in a fresh agent session (`/clear` or `/new`). Commit before each one. Replace every `<...>`.

- §1, §5, §6, §11, §12, §13 and §14 are the creator's published prompts, lightly cleaned up. Their wording is kept because it is what worked in the videos.
- The other prompts are the instructions he spoke in the videos, or are marked Added.

---

## §1 Website creation prompt (use PLAN mode)
Keep the first line exactly as written. Drop "web-design-guidelines" if you didn't install that skill.
```
I have initialized a new astrojs project, use astro docs mcp and tailwind-4-docs & web-design-guidelines skills for creating the website. Also use @DESIGN.md file and keep the website design like vercel.

Name: <Site Name, e.g. Real Online Ruler>
Domain: <domain.com>

Website Description:
<What the tool does, every feature you want, the variants that need their own page, e.g.
"Create an online ruler website that will have ruler on the edges, user can select where to place the ruler. We want these 3 calibration methods: Method 1: Auto-Detect Device, Method 2: Screen Diagonal, Method 3: Credit Card Calibration.">
<Constraints: free, unlimited, no accounts/login. Static if possible (Cloudflare Pages); otherwise Cloudflare Workers. No paid APIs.>
This website should be MPA (multi-page application) for best SEO. Create a separate page for each tool variant: <list>.

My competitor website is <https://competitor.example> and it have some features which we need and we need to make a website better than it. Give me ideas how to make it better. go on to this website and check what exactly we need to make. Do not copy design or ui from that website.
<Optional: other competitors and the flaws you noted: ...>
```

## §2 Bug and feature batch (stay in one session if the items are related)
```
Fix these issues, test each one, and tell me what you changed:
1. <e.g. The cm / inch / px unit buttons are not clickable>
2. <e.g. Rulers must sit exactly on the screen edges>
3. <e.g. Add a manual device selector like competitor X has>
4. Add dark mode with a toggle (remember the choice).
5. The website is not mobile responsive: elements go off-screen on iPhone-size widths. Make every page mobile responsive.
```

## §3 Favicon (after unzipping the realfavicongenerator files into /public)
```
I have added all the favicon images in the public directory, please add this code for favicon support:
<paste the HTML snippet from realfavicongenerator.net>
Remove any old default favicon references.
```

## §4 Logo
```
In the website, use this SVG icon as the logo of the website (it must adapt to dark mode, e.g. use currentColor). The favicon is already done, do not touch it.
<paste the <svg>...</svg> copied from logofa.st>
```

## §5 On-page SEO
```
Do the On Page SEO of this Website for

Main Keyword: <main keyword>
Supporting Keywords: <kw1, kw2, kw3, ... only relevant ones; no competitor brands, no features we don't have>

these above keywords, also use proper og meta tags for SEO
on home page write <600 | 800 - 1200> words about the tool for SEO
```

## §6 FAQ section
```
add seo friendly FAQ section for these below questions:

<question 1>
<question 2>
<... one per line, from Ahrefs "Questions" + Google "People Also Ask">

NOTE: Use JSON-LD for FAQ SEO
example:
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [{
    "@type": "Question",
    "name": "<question>",
    "acceptedAnswer": { "@type": "Answer", "text": "<answer>" }
  }]
}
</script>
If an FAQ section already exists, replace it with this one.
```

## §7 AdSense-required pages
```
Add these pages: Privacy Policy, Terms & Conditions, About Us, Contact Us (contact email: <hello@domain.com>).
This website should be MPA multi-page application for best SEO.
Make these pages visible in the home page of the website: link them in the header/hero area and in the footer, and make sure the footer is visible on the home page.
```

## §8 Error pages
```
Add custom error pages: 404 (not found) and 500 (server error) that match the site design and link back to the home page and main tools.
```

## §9 Sitemap + robots
```
Create sitemap.xml for this website, use the Astro Docs MCP to check how to add it (site URL: https://<domain.com>).
Then add public/robots.txt that allows crawling, disallows any private/admin paths, and adds the sitemap link (Sitemap: https://<domain.com>/sitemap-index.xml).
```
Check: `npm run build && npm run preview`, then open /robots.txt and /sitemap-index.xml.

## §10 Google Analytics
```
Add this Google Analytics code to every page of this website (in <head>):
<paste the gtag snippet from GA4 -> Install manually>
```

## §11 Deploy decision (ask first)
```
Is this website static or not? And should I deploy it in Cloudflare Pages or Workers?
```

## §11a Deploy to Cloudflare Pages
```
I have already logged in to cloudflare wrangler, now deploy this astrojs website to cloudflare pages and take info from astro docs mcp if needed. Also add deploy script to package.json
```

## §12 Deploy to Cloudflare Workers
```
I have already logged in to cloudflare wrangler, now deploy this astrojs website to cloudflare workers and take info from astro docs mcp if needed. Also add deploy script to package.json
```

## §12a Pages duplicate-content fix (Pages only)
```
Create public/_headers with exactly:
https://<project>.pages.dev/*
  X-Robots-Tag: noindex
then run npm run deploy and confirm with curl -sI that the pages.dev URL returns X-Robots-Tag: noindex and https://<domain.com> does not.
```

## §13 Make the website multi-language
```
Website built using this: https://<domain.com>/

https://docs.astro.build/en/recipes/i18n/ use this to provide multi lang support to this website so that it ranks on other languages keywords.

provide support for:
Español
日本語
Français
Deutsch
Português
한국어
Italiano

note: Add hreflang markup for each language.
```

## §14 Convert to a single other-language site (new domain, new market)
```
This is my english website, convert this full website to rank on "<local main keyword>" and domain: <localdomain.com>, we want to rank in <country> and every <language>-speaking country.

Add hreflang markup of <language>.

NOTE: Do not just give a /lang pages, convert this whole website to a <language> website only. we only want <language> language no other languages.

Change the full content of this website to rank on main keyword: <local main keyword>
Supportive keywords:
<local kw 1>
<local kw 2>
...
```

## §15 AdSense verification snippet (video 1 path; ads.txt is the alternative)
```
Add this AdSense script to the <head> of every page:
<paste the AdSense code snippet>
```
ads.txt path: create `public/ads.txt` containing the exact line AdSense shows, then deploy.

## §16 AdSense "low value content" fix
```
Got low value content error on AdSense. Please update my content of the home page and make it more valuable.
Add genuinely helpful detail, real examples and how-to steps for <tool>. Do not pad the word count and do not change the tool's functionality or design.
```

## §17 AdSense Auto ads (after approval)
```
This is my Auto Ads AdSense code, please implement it on every page (in <head>):
<paste the FULL code from AdSense -> Ads -> By site -> Get code>
```

## §18 Interlink one related tool (drip, see traffic-and-backlinks.md)
```
Add ONE contextual link to https://<other-tool.com> in <section> of <page>, with natural anchor text "<phrase>". It must genuinely help users of this page. Do not add any other links.
```

## §19 Content refresh from Search Console (Added)
```
Search Console shows impressions for these queries that our site does not answer well:
<query list>
For each relevant one, either add an FAQ item (keep JSON-LD in sync) or a short section on the most relevant page. Don't create thin pages.
```
