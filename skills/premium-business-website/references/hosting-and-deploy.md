# Hosting and deploy (Cloudflare, free)

Adapted from skill #1's Cloudflare workflow. The big change for client work: **the Cloudflare account belongs to the client** and you are a member.

## Why Cloudflare
- Static assets with effectively unlimited free bandwidth, global CDN, free SSL, DDoS protection. A brochure + booking site costs ₹0/month to host.
- Workers (free tier ~100k requests/day) for the enquiry endpoint; Turnstile (free) against spam; Email Routing (free) for bookings@/hello@ addresses; Web Analytics (free, cookie-less) as an option.
- Shared hosting goes slow or down under load and needs updates; Netlify/Vercel free tiers have bandwidth caps and Vercel's hobby tier is non-commercial. A client site is commercial.

## Account ownership
1. The client signs up at dash.cloudflare.com with a business email they control (enable 2FA themselves).
2. They invite you: Manage Account → Members → Invite (role: Administrator, or a scoped role for Workers/Pages + DNS). You accept with your own Cloudflare login.
3. You deploy from your machine with `npx wrangler login` (your login, now with access to the client's account). Pick the client's account when wrangler asks, or set `account_id` in the wrangler config.
4. If the client won't create an account, create it **with their email** during a screen-share; they set the password and 2FA. Never keep client credentials in your notes.

## Pages or Workers?
Ask the agent: "Is this website static or does it need a server route? Should I deploy it to Cloudflare Pages or Workers?"
- **Fully static** (WhatsApp/call CTAs, form handled by a form service, booking engine link-out): Pages, or Workers static assets.
- **Needs the enquiry endpoint / Turnstile verification / email sending**: Workers with the `@astrojs/cloudflare` adapter (static pages prerendered, only `/api/*` runs on the server).
- Cloudflare is steering new projects to Workers with static assets; either works. Use the Astro Docs MCP for the current adapter config.

## Deploy steps
1. `npx wrangler login` (browser authorize). If wrangler is broken: `npm install wrangler@latest --save-dev`.
2. Prompt (`templates/prompts.md` §21): "I'm logged in to Cloudflare wrangler with access to the client's account. Deploy this Astro site to Cloudflare <Pages|Workers> using the Astro Docs MCP for config. Add a `deploy` script to package.json. Bindings: <Turnstile secret, send_email, KV for rate limit> as secrets/bindings, never committed."
3. Secrets: `npx wrangler secret put TURNSTILE_SECRET` (you paste the value from the Turnstile dashboard yourself; the agent must not see/print it). Public site keys can live in code.
4. Test the temporary `*.pages.dev` / `*.workers.dev` URL on desktop + phone. Send it to the client as the preview (it's noindexed by `_headers` / disabled later).
5. Commit.

## Custom domain (after the domain is in the client's Cloudflare account)
- Pages: project → Custom domains → add `<domain>` and `www.<domain>`.
- Workers: project → Settings → Domains & Routes → Add custom domain → `<domain>` and `www.<domain>`. Delete conflicting A/CNAME records first if Cloudflare complains.
- Pick one canonical host (usually the root). Add a Redirect Rule `www → root` (301) so there is one indexable version; the canonical tags point to it.
- HTTPS works in minutes. Check both hosts.

## Kill the duplicate copy (from skill #1; critical)
- Workers: turn **off** the `workers.dev` route and preview URLs after the custom domain works.
- Pages: `public/_headers` with
  ```
  https://<project>.pages.dev/*
    X-Robots-Tag: noindex
  ```
  (exactly two spaces before X-Robots-Tag). Verify: `curl -sI https://<project>.pages.dev | grep -i x-robots`.
- Or `python3 scripts/seo_audit.py https://<domain> --pages-dev https://<project>.pages.dev`.

## Redirects from an old site
`public/_redirects` (Pages and Workers static assets support it):
```
/old-rooms.html   /rooms/        301
/menu.pdf         /menu/         301
/index.php        /              301
```
Collect old URLs from the old sitemap, GSC "Pages" report, or a quick crawl before switching DNS.

## Update flow (maintenance)
1. Commit → prompt/edit → `npm run dev` → check mobile.
2. Commit + push (private repo).
3. `npm run deploy`. Live in seconds.
4. Check the live page; request indexing in GSC for important new/changed pages.
5. Log the change in the maintenance log (handover doc).

Optional: connect the GitHub repo to Cloudflare (Workers Builds / Pages Git integration) so pushing to `main` deploys. Useful if a client's in-house person edits content via a git-based CMS.

## Troubleshooting
- Dashboard buttons do nothing: browser extension conflict; use a clean profile.
- `wrangler` deploys to the wrong account: set `account_id` in the wrangler config or choose the account when prompted.
- Form works locally but not live: missing secret/binding in production (`wrangler secret list`), or Turnstile hostname not added for the real domain.
- Sitemap 404 locally: you're on `npm run dev`; use build + preview.
