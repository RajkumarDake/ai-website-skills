# Domain and email (in the client's name)

Adapted from skill #1's naming/registrar/nameserver steps. Differences: the name is the **brand**, not a keyword; the client is the registrant; buy it early enough to set up email and GBP links.

## 1. Choosing the domain
1. **Brand first:** `<businessname>.com`, or the country domain when the audience is local (`.in` / `.co.in` for Indian businesses; `.co.uk`, `.com.au`, etc.). Tourist-facing hotels: prefer `.com` if available.
2. If taken, add a short, true qualifier: `<name>hotel.com`, `<name><city>.com`, `the<name>.in`, `<name>cafe.in`, `stay<name>.com`, `<name>resort.com`. Keep the locality only if the business will never open elsewhere.
3. Short, easy to spell when said aloud on a phone call, no hyphens, no numbers unless part of the brand.
4. Avoid trademark conflicts (don't use chain or OTA names) and confusingly similar competitor names.
5. Check availability: registrar search, or RDAP (`https://rdap.verisign.com/com/v1/domain/<name>.com` → 404 means free; skill #1's `domain_check.py` does this for .com).
6. Multi-branch groups: one domain with `/locations/<branch>/`, not one domain per branch.

## 2. Buying (client pays, client is registrant)
- Registrar options (skill #1's comparison, India focus): Spaceship, Namecheap, Hostinger, GoDaddy, BigRock; for `.in` also check the registrar's `.in` renewal price. Cloudflare Registrar sells many TLDs at cost (renewal = cost) once the account exists; `.in` availability there varies.
- Compare **total incl. tax** and **renewal** price, WHOIS privacy, payment method (UPI/card).
- Business domains should **auto-renew ON** with a valid card and a reminder (opposite of skill #1's test-domain advice: a lapsed client domain kills email and bookings). Multi-year (2–3 years) is fine for an established business.
- Registrant = the business/owner, with the owner's email. Turn on registrar 2FA and transfer lock.
- No add-ons (hosting, SSL, email upsells): Cloudflare covers SSL and routing.
- The client enters payment details and OTPs. You guide on screen-share.

## 3. Domain already exists (old agency/hosting)
- Find out who controls the registrar account. Ask the client to recover access (registrar support with business proof) before launch day.
- Note existing DNS records first (MX for email!, TXT for Google/Microsoft verification, any subdomains). Export a screenshot/zone file.
- If they have Google Workspace/Zoho/Microsoft 365 email on the domain, **copy the MX/SPF/DKIM/DMARC records** into Cloudflare before switching nameservers, or email will break.

## 4. Point to Cloudflare (from skill #1)
1. Client's Cloudflare → Add a domain → Free plan → review imported DNS records (keep MX/TXT for email; remove old A/CNAME for the website).
2. Copy the two Cloudflare nameservers → registrar → Custom nameservers → replace all → save → "I've updated nameservers" in Cloudflare.
3. New domains propagate in minutes; established domains can take up to 24–48 h. Plan the switch outside peak booking hours.
4. Attach root + www to the site (hosting-and-deploy.md).

## 5. Email
### Receiving (free): Cloudflare Email Routing
- Email → Email Routing → enable → Cloudflare adds MX/SPF records.
- Destination: owner's Gmail (verify). Rules: `bookings@`, `reservations@`, `events@`, `hello@` → owner (and manager). Catch-all optional (spam risk).
- Test from an external address; mark first mails "Not spam".
- Email Routing can't coexist with another mail provider's MX on the same domain; if the client uses Workspace/Zoho, skip routing.

### Sending as the domain
- Routing is receive-only. For replies "from bookings@domain": Gmail "Send mail as" with an SMTP relay (e.g. Brevo/SMTP2GO free tier) and SPF/DKIM records, or a paid mailbox (Google Workspace / Zoho Mail / Microsoft 365) if the team needs real mailboxes. Zoho Mail has a low-cost tier popular with Indian SMBs.
- Website form emails: the Worker sends via the `send_email` binding (to verified destinations) or a transactional API with the domain verified (SPF/DKIM).
- Add a DMARC record (`v=DMARC1; p=none; rua=mailto:dmarc@<domain>`) to start monitoring; tighten later.

## 6. Renewals and records
Record in the handover doc: registrar, account email, renewal date, auto-renew status, nameservers, DNS records summary. Add the renewal date to your maintenance calendar (reminder 30 days before).
