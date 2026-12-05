# Monetisation: costs, revenue and Google AdSense

## Costs per site
| Item | Cost |
|---|---|
| Domain (.com, 1 year) | ~₹1000 (~$10). ₹374–883 with offers or at the cheapest registrar. Renew yearly only if the site works. |
| Hosting | ₹0 on Cloudflare Pages (unlimited static) or Workers (100k requests/day free; $5/month paid if you outgrow it) |
| SSL, CDN, email routing | ₹0 (Cloudflare) |
| AI coding | ₹0–subscription (free offers rotate: Cursor free tier, Gemini CLI, OpenCode, Antigravity, Kiro… per the creator's channel) |
| APIs | avoid. If needed, use free tiers (e.g. Workers AI 10k neurons/day) |
| Backlinks | ₹0 (organic + own interlinking). Paid backlinks are a later option. |

**Pricing for users:** the tools are **free, unlimited, and need no account**. Revenue comes only from ads.

## How the money flows
Advertisers pay **Google Ads**. Publishers join **Google AdSense**, paste its code, and Google fills the ad slots and shares the revenue. AdSense for YouTube is a separate program. US visitors pay the most (highest CPM), so US-English content is preferred. Other languages and countries are easier to rank but earn less per visitor.

## When to apply
| Video | Rule |
|---|---|
| Video 1 | Apply once you have **≥10 daily users** (check GA), usually 4–5 months in. If you're lucky, as early as 10–15 days. Apply at least a month after launch. |
| Video 2 (stricter) | The site must be **at least 1–2 months old**. **Search Console → Performance** must show **2–10 organic clicks every day**. Friends' visits don't count. Applying earlier gets a guaranteed rejection (both demo sites were rejected on purpose). |

Real money needs about **100–200 visitors a day**. 10 a day is only about ₹10–12.

## Account setup (the user does this; it's personal)
- **Only one AdSense account per person, for life**, because PAN/ID is verified. Use a safe personal Gmail with **2-step verification**. It doesn't need to match the site's email.
- Later steps: payment profile, address (PIN letter) and bank details. Payout happens in the month your balance reaches **$100**; until then the balance accumulates.

## Approval checklist (video 2)
1. Policy pages exist and are linked from the home page: **Privacy Policy, Terms & Conditions, Contact** (+ About).
2. **Good, understandable UI and easy navigation.** "Navigation" errors are common. Tools and pages should be reachable from the header.
3. **Mobile-optimised.**
4. Original, useful content. The home page should have 600–1200 words about the tool, plus the FAQ.
5. **Organic traffic and site age** (see above).
6. Added: no broken links, no placeholder or lorem text, no copied text, and nothing against AdSense content policies.

## Apply
1. adsense.google.com → Sites → **New site / Add site** → domain without https → Save.
2. Verify ownership. The options are a meta tag, the code snippet, or **ads.txt**; he prefers ads.txt.
   - Video 1 also pasted the snippet into the head with "add this AdSense script to header".
   - For ads.txt: create `public/ads.txt` with the exact line AdSense shows (`google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0`).
3. Commit, `npm run deploy`, and check that `https://<domain>/ads.txt` loads.
4. Tick "I have published the ads.txt file / I've placed the code" → **Verify** → Next → **Request review**.
5. Video 1: when asked about a consent message (GDPR), create one using the first/recommended option and submit.
6. Status shows "Getting ready". A decision arrives by email, usually in days to weeks.
7. If the ads.txt status says "Not found", wait, then check the file loads. It updates automatically.

## Rejections
- **"Low value content"** is the most common. It usually means you applied too early or have little traffic, not necessarily bad content. Fix it:
  1. New agent session, prompt `templates/prompts.md` §16: "Got low value content error on AdSense. Please update my content of the home page and make it more valuable."
  2. Read the result yourself. Add real detail and examples, not padding. Change only what the error concerns.
  3. Deploy.
  4. AdSense → the site → "I confirm" → **Request review**.
- **Other errors** (navigation, policy pages, site down, …): paste the exact error into the agent, fix, deploy, re-request.
- Almost every site of his is rejected the first time. Reapply after fixing.

## After approval: Auto ads (video 2)
1. AdSense → Ads → **By site** → **Get code**. Copy the FULL snippet, top to bottom.
2. Agent prompt §17: "This is my Auto Ads AdSense code, please implement it". It goes in `<head>` on every page.
3. Commit, `npm run deploy`.
4. AdSense → Ads → the site → **Edit** → turn on **Auto ads** and **auto-optimise**, leave everything else at default → **Apply to site** → Save / Apply now. The Edit screen previews where ads will appear on your pages.
5. Don't place ad units by hand; Google's automatic placement is optimised.
6. Monitor:
   - AdSense earnings, updated daily
   - GA for all users
   - GSC and Bing for search clicks
7. Added: watch Core Web Vitals and user experience after ads go on. If Auto ads hurt usability on the tool area, use Auto ads' page exclusions or reduce ad load.
