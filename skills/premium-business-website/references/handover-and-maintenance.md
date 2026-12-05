# Handover and maintenance

## 1. Before handover
- Final payment received (or the agreed milestone).
- `seo_audit.py` 0 FAIL on the live domain; Lighthouse targets met; owner did a real test enquiry.
- Every account is in the client's name with you as member/manager: registrar, Cloudflare, GBP, GA4, Search Console, Bing, Turnstile, form service, GitHub repo (or a zip of the code), WhatsApp Business.
- Credentials: the client keeps them in their own password manager. You never send passwords over WhatsApp/email and don't store them.

## 2. Handover document (templates/handover-doc.md)
Fill and send as PDF/Google Doc:
1. Live URLs (site, admin/CMS if any, preview).
2. Accounts table (service, owner email, your access level, 2FA status).
3. Domain: registrar, renewal date, auto-renew, DNS overview, email routing addresses.
4. How enquiries arrive (email address, WhatsApp number, form service) and who answers them.
5. How to request changes (WhatsApp/email to you, turnaround time) or self-edit steps if a CMS was added.
6. What's included in maintenance and what's billed extra.
7. Analytics: how to read the monthly report; key events tracked.
8. Google Business Profile tips: reply to reviews, add photos monthly, posts for offers/events, keep hours updated (holidays!).
9. Backup and code: repo location, last release tag, how to redeploy.
10. Warranty: bug-fix window (e.g. 30 days after launch) for issues in delivered scope.

## 3. Training call (30 minutes)
- Show the site on their phone; test WhatsApp/call/booking/form together.
- Show where enquiries land; set WhatsApp Business greeting/away messages and quick replies.
- Show GBP: reviews reply, photo upload, posts, special hours.
- Show GA4 key events or the monthly report you'll send.
- Agree the change-request process.

## 4. Maintenance plans (Added: indicative)
| Plan | Price (India, indicative) | Includes |
|---|---|---|
| Basic | ₹1,000–1,500/month | Hosting/uptime watch, domain renewal reminders, dependency/security updates quarterly, 2 small content edits/month (prices, hours, photos), monthly audit |
| Growth | ₹2,500–5,000/month | Basic + up to 8 edits, seasonal offers/events pages, monthly GSC/GA4 report with 3 recommendations, GBP post drafts, 1 new local-SEO page/guide per month |
| Pay-as-you-go | per change | Quote per request; no response-time guarantee |

Yearly prepaid = 2 months free is a common offer.

## 5. Monthly maintenance routine (agent-assisted)
1. `git pull`, `npm outdated` → update minor versions, `npm run build`, test, deploy (quarterly for majors, with a full test).
2. `python3 scripts/seo_audit.py https://<domain> --type <type> --locality "<area>"` → 0 FAIL.
3. Check the pages.dev/workers.dev copy is still noindex/disabled.
4. GSC: coverage errors, top queries, clicks/impressions trend; propose content (new FAQ, guide, offer page) for queries with impressions but low clicks.
5. GA4: key events (WhatsApp/call/form/booking clicks) vs last month; top pages; send a 5-line report.
6. Content: update menu/prices/offers received; remove expired offers/events (expired offers hurt trust).
7. GBP: reminder to the owner to reply to new reviews and add photos.
8. Renewals within 60 days: domain, paid services.
9. Log changes in `MAINTENANCE_LOG.md` in the repo.

## 6. Ending the engagement (offboarding)
- Hand over the repo (transfer ownership or a zip), remove your access from all accounts (or ask the client to), confirm the domain auto-renews on their card, and send a final handover doc version. A clean exit gets referrals.

## 7. Portfolio and referrals
- Ask permission to list the site in your portfolio (screenshot + 2-line result, e.g. "WhatsApp enquiries tripled in 3 months" only if measured).
- Ask for a Google review of your own business and for referrals to neighbouring businesses.
