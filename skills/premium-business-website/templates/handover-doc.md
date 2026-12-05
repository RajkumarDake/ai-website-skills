# Website handover: <Business name>

Version <1.0> · Launch date <date> · Prepared by <you>

## 1. Live links
- Website: https://<domain>
- Preview/staging (not indexed): https://<project>.<pages|workers>.dev
- Self-edit CMS (if any): <url>
- Code repository: <GitHub URL> (owner: <client/you>) · release tag v1.0

## 2. Accounts (all owned by the business)
| Service | Login email (owner) | Developer access | 2FA on? | Notes |
|---|---|---|---|---|
| Domain registrar (<name>) | | none / delegate | | renews <date>, auto-renew ON |
| Cloudflare | | Administrator | | DNS, hosting, email routing, Turnstile |
| Google Business Profile | | Manager | | |
| Google Analytics 4 | | Editor | | property <G-XXXX> |
| Google Search Console | | Full user | | domain property |
| Bing Webmaster | | | | imported from GSC |
| Form service / email API (if any) | | | | |
| WhatsApp Business | | none | | number <...> |
Passwords stay with you (use a password manager). We never need them; use "invite member".

## 3. Domain and email
- Nameservers: Cloudflare (<ns1>, <ns2>)
- Email addresses: bookings@<domain> → <gmail>, hello@<domain> → <gmail>
- Sending email as the domain: <not set / Gmail send-as via ... / Workspace/Zoho>

## 4. Where enquiries arrive
- WhatsApp: <number> (answered by <name>, hours <...>)
- Calls: <number>
- Website form: emails to <address> from <sender>, subject "New enquiry – <type>"
- Booking engine: <provider>, bookings appear in its extranet
Please reply to enquiries within <x> minutes during business hours; speed wins bookings.

## 5. Updating the website
- Send changes to <your WhatsApp/email> with "Website change:" + details + photos. Turnaround: <x> working days (maintenance plan).
- What's easy: prices, menu items, hours, offers, photos, room details (stored as data files).
- Self-edit (if CMS): <steps>.
- Holiday/special hours: update Google Business Profile AND tell us for the website.

## 6. Google Business Profile tips
- Reply to every review (thank, address issues calmly).
- Add 3–5 new photos a month.
- Post offers/events (they expire; repost).
- Keep hours and special hours correct.
- Review link/QR for guests: <link>

## 7. Analytics (monthly report)
Tracked actions: WhatsApp clicks, calls, form submissions, booking clicks, directions. Report every <date> with visits, top pages, actions, Google search queries, and 3 recommendations.

## 8. Technical notes
- Stack: Astro + Tailwind, hosted on Cloudflare (<Pages|Workers>). Deploy: `npm run deploy`.
- Secrets (stored in Cloudflare, not in code): <TURNSTILE_SECRET, ...>
- Redirects from old site: `public/_redirects`
- Backups: code in Git; images originals in <Drive folder>.

## 9. Support and warranty
- Bug fixes for delivered scope: free until <launch + 30 days>.
- Maintenance plan: <Basic/Growth/none>, ₹<x>/month, includes <...>.
- Out-of-scope work: quoted before starting.

## 10. Maintenance log
| Date | Change | By |
|---|---|---|
| | Launch v1.0 | |
