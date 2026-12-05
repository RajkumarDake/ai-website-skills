# Hosting and deploy (Cloudflare, free)

## Why Cloudflare (not cheap hosting, Netlify or Vercel)
- **Shared hosting** costs ₹60–4000 a month, and the cheap plans go down under traffic. Google noticing downtime hurts rankings.
- **Netlify and Vercel free tiers** give about 100 GB a month of bandwidth (he estimates ~50k page views), and Vercel's free tier is for personal, non-commercial use. Over the limit the site goes offline and rankings drop.
- **Cloudflare Pages** hosts static sites with effectively unlimited free traffic. **Cloudflare Workers** run backend logic, free up to about 100k requests a day (video 2 also says "100k–300k"); the paid plan is about $5 a month. If you hit that, you're viral and earning. Video 2 adds that Workers have no bandwidth cap, only the request limit.
- Cloudflare is a **CDN**: it serves pages from the nearest edge, so the site is fast, and speed helps ranking. SSL/HTTPS is free.

## Pages or Workers?
Ask the agent: **"Is this website static or not? And should I deploy it in Cloudflare Pages or Workers?"**
- **Static** (HTML/CSS/JS, no server routes or APIs; about 99% of micro-tools, e.g. the ruler) → **Pages**.
- **Dynamic** (uploads, own API, server rendering, AI calls; e.g. the font finder) → **Workers**.
- Added: Cloudflare is steering new projects toward Workers with static assets. If the dashboard or Astro docs push Workers even for static sites, that is fine; just apply the Workers duplicate-content step.

## Deploy steps
1. The user signs up or logs in at dash.cloudflare.com in the browser.
2. In the project terminal run `npx wrangler login`, authorize in the browser, and answer Y if asked. If the wrangler command is broken, run `npm install wrangler@latest --save-dev`.
3. Paste the deploy prompt (`templates/prompts.md` §11a Pages / §12 Workers): "I have already logged in to cloudflare wrangler, now deploy this astrojs website to cloudflare pages|workers and take info from astro docs mcp if needed. Also add deploy script to package.json". The agent:
   - adds the adapter or config if needed
   - deploys
   - returns a `*.pages.dev` / `*.workers.dev` URL
   - adds `"deploy"` to package.json
   If the agent asks for permission to inspect your Cloudflare account (or asks you to log in), allow it. That's the wrangler session you just created (both videos).
4. Test the temporary URL on desktop and phone. Wait a minute if it 404s at first.
5. Commit.

## Attach the custom domain (after buying it and moving its nameservers to Cloudflare)
**Pages:**
1. Workers & Pages → project → **Custom domains** → Set up a custom domain → `<domain>` → Continue → Activate.
2. Repeat for `www.<domain>`.

**Workers:**
1. Compute → Workers & Pages → project → **Domains** (or Settings → Domains & Routes) → Add domain → `<domain>`.
2. If it complains that DNS records exist, go to DNS → Records, delete the existing A/CNAME records (e.g. the temporary `A @ 8.8.8.8`), then retry.
3. Repeat for `www.<domain>`.

Both videos add **www** as well as the root. Video 1: "search engines prioritise this; otherwise www won't work". Video 2: "optional, but I always do both". Added: if you prefer one canonical host, also add a Cloudflare redirect rule from www to the root (or the reverse).

Activation takes seconds to about 10 minutes. Then open both `https://<domain>` and `https://www.<domain>`.

## Kill the duplicate copy (critical; he lost a site to this)
**Workers:** project → Domains → turn **off** the `workers.dev` route and the preview URLs. Do this only after the custom domain works.

**Pages:** there is no toggle. Add `public/_headers`. The host is the production `*.pages.dev` name from project → Domains, not a hashed preview URL. There are two spaces before `X-Robots-Tag`:
```
https://<project>.pages.dev/*
  X-Robots-Tag: noindex
```
Then deploy.

**Verify:**
- `curl -sI https://<project>.pages.dev | grep -i x-robots` should show noindex.
- The same command against `https://<domain>` should show nothing.
- Or run `python3 scripts/seo_audit.py https://<domain> --pages-dev https://<project>.pages.dev`.

## Update flow (every change, forever)
1. Commit, prompt the agent, test locally.
2. Stage, add a message, Commit, then "Sync changes" (push to GitHub if used).
3. Run `npm run deploy` in the project folder. Changes go live in seconds.
4. Check the live domain (View Page Source for tags).
5. In GSC, URL inspection → Request indexing for the important changed or new pages.

## Free professional email (Cloudflare Email Routing; receiving)
1. Cloudflare → Compute → **Email Service → Email Routing** → Onboard domain → select the domain → Continue → **Activate**. Cloudflare adds the MX, SPF and DKIM records automatically (video 2 also mentions DMARC).
2. **Destination addresses:** add the user's Gmail and **verify** it from the email Cloudflare sends.
3. **Routing rules:** create a custom address such as `hello@<domain>` (or admin, info, contact) with the action "Send to an email" → the verified Gmail → Save. Add more addresses the same way.
4. Test from any email tester. The first mail may land in Spam; mark it Not spam.
5. Put `hello@<domain>` on the Contact page.

Paid business email (~₹290–500 a month) isn't worth it for unproven sites. Use the money for another domain. Added: routing is receive-only. Replies come from Gmail unless you set up Gmail "Send mail as" through an SMTP relay.

## Troubleshooting seen in the videos
- **Cloudflare dashboard buttons do nothing:** a browser extension conflict. Use a clean profile or a different browser.
- **Wrangler not found or old:** run `npm install wrangler@latest --save-dev`.
- **Sitemap 404 on localhost:** you're on `npm run dev`. Use build + preview.
- **Search Console "couldn't fetch" sitemap:** it resolves itself; resubmit later.
