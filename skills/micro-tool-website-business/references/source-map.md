# Source map

## Sources
- **V1:** Compile Future, "0 Jobs to ₹4L/Month: The AI Business That Changed My Life". https://www.youtube.com/watch?v=tDeLeyPvZn0 (1:20:46, May 2026). The build demo is realonlineruler.com, a static site on Cloudflare Pages.
- **V2:** Compile Future, "0 Jobs to ₹50 LPA: The AI Business That Changed My Life". https://www.youtube.com/watch?v=MeplZvhGkQI (3:14:40, Aug 2026). The build demo is fontfinderai.com, a dynamic site on Cloudflare Workers.
- **Prompts and checklist** linked from the video descriptions: https://compilefuture.com/blog/how-to-earn-using-ai/ and https://compilefuture.com/blog/making-50-lpa-from-my-own-ai-business/

## Chapter → reference file
| V1 time | V2 time | Topic | File |
|---|---|---|---|
| 3:01–8:20 | 2:38–11:11 | strategy, win-win, cost, why Astro + Cloudflare | business-model-and-mindset.md, website-build.md, hosting-and-deploy.md |
| 9:00–12:27 | 11:11–35:25 | finding problems, Ahrefs, competitors, US targeting, font live example | niche-and-keyword-research.md |
| 13:05–19:54 | 35:25–41:27, 2:07:39 | domain name, where to buy, buy last | naming-and-domain.md |
| 23:04–29:47 | 41:27–1:06:42 | Git/Node/VS Code, Astro install, DESIGN.md, skills, MCP | website-build.md |
| 30:33–41:00 | 1:06:42–1:23:06 | build prompt, review, bugs, dark mode, mobile | website-build.md, templates/prompts.md |
| 41:41–55:11 | 1:23:06–1:42:25 | SEO, FAQ, favicon/logo, legal pages, error pages, robots/sitemap, GA | seo-and-launch.md |
| 48:28 | 1:42:25–2:01:42 | Git commits, GitHub backup, backlink trick | website-build.md, traffic-and-backlinks.md |
| 55:11–1:11:02 | 2:01:42–2:32:30 | Cloudflare deploy, domain connect, www, duplicate content, npm run deploy | hosting-and-deploy.md |
| — | 2:32:30 | free email routing | hosting-and-deploy.md |
| 1:11:02–1:15:02 | 2:39:45–2:57:43 | GSC, Bing, GA, update flow | seo-and-launch.md, hosting-and-deploy.md |
| 1:15:02 | — | promote on Reddit, Quora, socials | traffic-and-backlinks.md |
| 1:15:31–1:20:38 | 2:57:43–3:13:36 | AdSense: when, how, rejections, Auto ads | monetization-adsense.md |

## Where the videos disagree (the skill uses the later or stricter version unless noted)
- **Home-page SEO copy:** V1 says 600 words; V2's prompt says 800–1200. The skill accepts 600–1200, and `seo_audit.py` defaults to 600 (`--min-words`).
- **Web Design Guidelines skill:** used in V1, dropped in V2 because DESIGN.md is enough. Optional here (`--wdg`).
- **AdSense timing:** V1 says ≥10 daily users in GA. V2 says ≥1–2 months old plus 2–10 organic clicks a day in GSC. The skill requires both age and organic clicks.
- **Time to rank:** V1 says 4–6 months typically. V2 ranges from 1–2 days to 2 years, and the ruler ranked top-3 in about 1–1.5 months.
- **Registrar:** V1 bought at BigRock (cheapest with UPI). V2 recommends Spaceship (cheap first year and renewal, free privacy). The skill recommends comparing each time.
- **www custom domain:** V1 treats it as required. V2 calls it optional but always does it. The skill adds both.
- **Workers free limit:** V1 says 100k a day (the auto-translation garbled this as "₹100,000"). V2 says "100k–300k". The skill uses 100k requests a day.

## Unclear in the transcripts (resolved as noted)
- **V1 "Clarite" / Hinglish "क्लेराइट":** the tool Claude Code used to click-test the site. Probably Playwright; the skill says "browser automation".
- **V1 "Logofa.st":** confirmed as logofa.st by the blog link.
- **V1 "GD":** GoDaddy, from the Hinglish transcript.
- **V2 Spaceship promo code "COOM67":** auto-transcribed and possibly mangled or expired. The skill points to Spaceship's deals page instead.
- **V1 "real online ruler":** the transcript says "r online ruler"; the actual domain is realonlineruler.com.
- **The first blog post's prose has wrong install commands** ("claude mcp add web-design-guidelines", "npx shadcn@latest init"). Its own link list gives the right ones, and those were verified while building this skill: `npx getdesign@latest add vercel`, skills.sh packages `vercel-labs/agent-skills` and `Lombiq/Tailwind-Agent-Skills`, and the Astro MCP URL from the Astro docs.
- **Neither video covers** client services, cold outreach, proposals or service pricing. This business monetises through ads. Those topics are deliberately not invented here.
- **Story vs action:** biographical content (IIT/JEE, Allen drop year, loan, car, MacBook, sponsorships, subscribe requests) is summarised as story only in business-model-and-mindset.md.
