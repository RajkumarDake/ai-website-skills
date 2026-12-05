---
name: micro-tool-website-business
description: Use when someone wants to earn passive income (or build a live-project portfolio) by shipping small single-purpose "micro-tool" websites with an AI coding agent. Covers finding a problem, keyword research, naming the .com, building with Astro + Tailwind, on-page SEO, free Cloudflare hosting, Search Console and Bing, backlinks, and Google AdSense. Distilled from Compile Future's "0 Jobs to ₹4L/Month" and "0 Jobs to ₹50 LPA" videos.
license: MIT
metadata:
  version: 1.0.0
  source: "Compile Future (YouTube) tDeLeyPvZn0 + MeplZvhGkQI, plus the prompts/checklist from compilefuture.com"
  works_with: "Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Antigravity, Hermes, any agent that reads SKILL.md"
---

# Micro-tool website business (AI-built, SEO-ranked, AdSense-monetised)

The model: find a SMALL problem that people Google, then build a free single-purpose web tool that solves it better than the current results. Rank it with on-page SEO, host it free on Cloudflare (the only cost is about ₹1000 a year for the .com), and earn from Google AdSense. Ship one tool a month. Twelve live tools a year is a win-win: if 1-2 of them rank you have passive income, and if none do you still have 12 live projects with real users to show in interviews.

Video 2 reports these results for the ruler demo site: rank #2 for "online ruler" about 2 months after launch, ~400k impressions, ~21k organic clicks, and ~800 users a day. The creator says he earns about ₹4 lakh a month from his portfolio. His first ~7 sites failed and the 8th or 9th worked. Expect 1–2 years, not weeks.

## Ground rules (from the videos; don't break them without a reason)
1. Pick small problems with low competition. Avoid big problems where funded companies compete.
2. Prefer tools that need no paid API, and keep the site static if you can (Cloudflare Pages, unlimited free traffic). Use Workers only when you need a backend.
3. Use Astro as a multi-page app (MPA) with zero JS by default. Never build these as a React/Next SPA.
4. Use a .com only, with the main keyword in the domain. Free subdomains (pages.dev, vercel.app, …) and cheap TLDs (.xyz) don't rank.
5. Buy the domain LAST, after the site is built and tested on the temporary URL. Buy a 1-year term with auto-renew OFF.
6. Commit to git before every agent prompt. Undo bad AI edits with git, not with more tokens. Start a new agent session (`/clear` or `/new`) for each new task.
7. Keep only one indexable copy. noindex the `*.pages.dev` copy, or turn off `workers.dev`.
8. Apply to AdSense only when the site is at least 1–2 months old and gets organic clicks every day. Never place ads manually; use Auto ads.
9. Don't share your winning ideas or domains publicly. Copycats follow: the ruler demo got 100+ clones.

## End-to-end workflow (agent-executable)
Ask the user only for personal inputs: their field and interests (the source of ideas), budget, payment method (card or UPI), and accounts they must create or log into themselves (Cloudflare, registrar, Google, GitHub). Never handle their passwords, OTPs or card numbers. Pause and let them do those steps.

| # | Phase | Do | Reference / tool |
|---|---|---|---|
| 1 | Idea | Collect problems from daily searches, the user's field, and `"is there a tool for" site:reddit.com` (or quora.com). | references/niche-and-keyword-research.md |
| 2 | Validate | Find the market's keyword (the word the ranking sites use). Check Ahrefs volume (100 = easy, 1k = medium, 10k = hard, US by default). Read pages 1–4 of the SERP: Reddit/Quora/PDF/Play-store/off-intent results mean a golden keyword. Note every competitor flaw. Run the Ahrefs traffic checker on the competitor. Fill `templates/idea-validation-scorecard.md`. | same + `scripts/google_suggest.py` |
| 3 | Name | Keyword-first .com. Try autocomplete prefixes and suffixes plus an a–z letter walk. Avoid limiting words. Pick the shortest available name that contains the higher-volume phrase. | references/naming-and-domain.md, `scripts/domain_check.py`, `templates/naming-worksheet.md` |
| 4 | Setup | Install Git, Node, VS Code (or another editor) and an AI agent. Scaffold Astro + Tailwind v4 + sitemap + Vercel DESIGN.md + the tailwind-4-docs skill + the Astro Docs MCP. | `scripts/scaffold_site.sh <domain>`; references/website-build.md |
| 5 | Build | Fill `WEBSITE_BRIEF.md`. In PLAN mode, send the website creation prompt (name, domain, description, competitor URL, "make it better, don't copy UI"). Answer the agent's questions (free, unlimited, no accounts, rate limits). Give one page per feature variant. | `templates/prompts.md` §1 |
| 6 | Polish | Run `npm run dev` and test every feature against the competitors. Fix bugs one at a time. Add a dark mode toggle, a mobile-responsive layout, the favicon and SVG logo (logofa.st, then realfavicongenerator.net), and multi-language support if useful. | `templates/prompts.md` §2–4, §13–14 |
| 7 | On-page SEO | SEO prompt with the main keyword, the relevant supporting keywords (no competitor brands), OG tags, and 600–1200 words of home-page copy. Then the FAQ prompt with questions from Ahrefs "Questions" and Google "People Also Ask", as JSON-LD FAQPage. | references/seo-and-launch.md |
| 8 | Trust pages | Privacy, Terms, About, Contact (linked from the home page header and footer), 404 + 500 pages, sitemap.xml, robots.txt with a Sitemap line, and the GA4 tag. | `templates/prompts.md` §7–10 |
| 9 | Audit | `npm run build && npm run preview`, then `python3 scripts/seo_audit.py http://localhost:4321 --keyword "<kw>"` until it reports 0 FAIL. | `scripts/seo_audit.py`, references/checklists.md |
| 10 | Deploy | The user logs into Cloudflare, then runs `npx wrangler login`. Ask "static or not, Pages or Workers?", then send the deploy prompt, which also adds `npm run deploy`. Test on the temporary URL. Optionally back the code up to a private GitHub repo. | references/hosting-and-deploy.md |
| 11 | Domain | Compare total 1-year price, renewal price, privacy and payment method (Spaceship / Namecheap / Hostinger / BigRock / GoDaddy). The user buys the domain. Add it to Cloudflare (free plan, then nameservers). Attach the root and www as custom domains. Kill the duplicate (`_headers` noindex on Pages, or disable workers.dev). Set up free email routing (hello@domain → Gmail). | references/naming-and-domain.md, references/hosting-and-deploy.md |
| 12 | Index | Google Search Console: domain property, TXT record in Cloudflare, submit the sitemap, request indexing. Bing Webmaster: import from GSC, submit URL and sitemap. GA4: test the installation. | references/seo-and-launch.md |
| 13 | Promote | Post on Reddit and Quora ("I made this free tool…"), tell friends, share on socials. Later, drip-interlink your own related tools (no links in month 1, then about 1 link every 2–4 weeks). | references/traffic-and-backlinks.md, `templates/launch-posts.md` |
| 14 | Monetise | When the site is 1–2 months old with organic clicks daily, apply to AdSense: add the site, publish `public/ads.txt`, request review. If rejected for low-value content, improve the content and re-request. Once approved, paste the Auto ads code, deploy, and turn Auto ads + auto-optimise on. | references/monetization-adsense.md |
| 15 | Repeat | One site a month (up to 4 a month if you can). Track everything in `templates/site-tracker.csv`. Reinvest earnings into more domains. | references/business-model-and-mindset.md |

The update loop for every later change: commit, prompt the agent, test with `npm run dev`, commit and push, run `npm run deploy`, check the live domain, then request indexing for changed URLs in GSC.

## Files
- `references/business-model-and-mindset.md`: strategy, numbers, timelines, what's a story vs. what's actionable
- `references/niche-and-keyword-research.md`: problem finding and the validation checks
- `references/naming-and-domain.md`: naming method, registrars, prices, privacy, renewal, nameservers
- `references/website-build.md`: stack rationale, setup, exact prompts, iteration, favicon and logo, git habits
- `references/seo-and-launch.md`: on-page SEO, FAQ schema, legal pages, robots and sitemap, GA4, GSC, Bing, i18n
- `references/hosting-and-deploy.md`: Cloudflare Pages vs Workers, wrangler, custom domain, duplicate content, email routing, updates
- `references/traffic-and-backlinks.md`: promotion, backlinks, interlinking drip, idea secrecy
- `references/monetization-adsense.md`: costs, revenue model, AdSense approval, rejections, Auto ads, payout
- `references/automation-and-agents.md`: driving any coding agent (plan mode, sessions, tokens, skills, MCP), plus automation ideas
- `references/checklists.md`: idea, pre-build, pre-launch, launch-day, AdSense and monthly checklists
- `references/source-map.md`: timestamps, conflicts between the two videos, unclear items
- `templates/`: prompts, website brief, idea scorecard, naming worksheet, launch posts, interlink plan, portfolio entry, site tracker, `_headers`
- `scripts/`: `google_suggest.py`, `domain_check.py`, `scaffold_site.sh`, `seo_audit.py` (Python stdlib / bash only)

Anything marked "Added:" in these files is general best practice added to fill a gap. It is not a claim from the videos.
