# Naming and domain (business name = domain = brand)

In these videos the brand name *is* the exact-match .com, and the site name and logo follow from it ("Real Online Ruler", "Font Finder AI").

## Naming method (step by step)
1. **Take the validated main keyword**, e.g. `online ruler`.
2. **Check the bare `.com`** on instantdomainsearch.com (green = free, red = taken). It will usually be taken.
3. **Generate modifiers** (or run `python3 scripts/google_suggest.py "<kw>"`):
   - **SPACE before the keyword** in Google gives prefixes people really type: *real / free / accurate / actual / PD / 12 inch* online ruler. These make the **best names**.
   - **Keyword + SPACE** gives suffixes (*cm, inches, vertical, camera*). These are usually **too specific**: the name would make the site look like it does only one unit or format.
   - **A letter or word before the keyword** ("the", "a", then b, c … z): e.g. "a" → *accurate online ruler*.
   - Short brandable add-ons like **AI**, **free** or **real** work (fontfinderai, freefontdetector).
4. **Apply the rules:**
   - **.com only.** In his experience it is the easiest to rank and the most trusted. His early .xyz sites never ranked.
   - **The main keyword must be in the domain**, and can't be dropped.
   - **Include the second word people search** ("online") when competitors lack it. A domain with both words beats competitors that have only one.
   - **Avoid limiting words** (units, file types) unless the tool really is only that.
   - **Shorter is better.** A long name is a last-resort fallback.
   - **The higher-volume phrase beats a rarer synonym** ("font finder" over "font detector"), even when the suffix's own volume is low.
   - Added: no hyphens, no numbers (unless they are part of the keyword), easy to spell aloud.
5. **Check availability** with `python3 scripts/domain_check.py "<kw>" --extra real,accurate,...`, which uses RDAP and returns a shortlist. Confirm at the registrar.
6. **Pick one** and fill `templates/naming-worksheet.md`.
   - Ruler: realonlineruler.com, chosen because it was available, short, and contains both words.
   - Font: fontfinderai.com, chosen over freefontdetector.com and aifontdetector.com.
7. **Spend real time on this.** He calls the name a "deciding factor" for ranking quickly. Site quality decides in the end.
8. **Don't buy yet.** Name the project folder after the domain and build first. You can rename later; the AI will update the names.

## Buying (after the site works on *.pages.dev / *.workers.dev)
**Why last:** he bought domains and then never built the sites, and once an idea turned out impossible or too costly to build.

| Registrar | Pay with | WHOIS privacy | Video 2 example (fontfinderai.com, 1 yr, incl. tax) | Renewal (V2) |
|---|---|---|---|---|
| Spaceship | card (most debit cards work) | free | ₹866 (₹374 with promo at the time) | $9.98 ≈ ₹952 |
| Namecheap | credit card (debit often fails) | free | ₹1095 (first-year headline ~$1.28) | ~$14.98 ≈ ₹1400 |
| Hostinger | UPI + card | free | ₹1081 | ~₹1500 |
| GoDaddy | UPI | paid extra | ₹1029 | ~₹1500 |
| BigRock | UPI, net banking | ₹500 extra (remove it on a tight budget) | ₹749 + tax = ₹883 | ₹1000–1500 |

Video 1 also saw GoDaddy ₹129 (3-year trap; set it to 1 year), BigRock ₹883 and Hostinger ₹904 including tax, and bought at BigRock with UPI. It also mentions resellers at ₹400–600. Those resellers buy in bulk, give weaker service, and are fine when broke. Transfer the domain to a main registrar after a year if the site works.

**Checklist at checkout:**
- Check the spelling carefully; it can't be changed after paying.
- Choose **1 year**. The ₹1 offers are traps tied to a 3-year term: pick "domain only" and set 1 year.
- Remove every add-on (email, hosting, SSL, protection upsells). Cloudflare gives SSL and email routing free.
- Compare the **total including tax** and the **renewal** price, not the headline.
- Look for promo codes. Video 2 applied a Spaceship code from spaceship.com's deals page; it was transcribed as "COOM67" and may be expired. Pay the full ~₹1000 if there is no offer.
- Buy only from reputable, accredited registrars.
- After purchase, turn **auto-renew OFF** (e.g. Spaceship: Launchpad → Domain manager).
- Fill in the domain contact details (address and phone are mandatory). Privacy hides them.
- He moves domains to whichever registrar is cheapest at renewal time.
- The user pays. The agent must not enter card numbers or OTPs.

## Pointing the domain to Cloudflare
1. Cloudflare dashboard → Domains → Overview → **Add a domain / Connect a domain** → enter the domain → **Free** plan → Continue to activation.
2. If the dashboard hangs, browser extensions are the likely cause. Use a clean Chrome profile or another browser.
3. Video 1 path: delete all the imported DNS records and add a temporary `A @ 8.8.8.8`. Cloudflare replaces it when you attach the custom domain. Video 2 skipped this, then had to delete the auto-added A/CNAME records before attaching the Worker domain.
4. Copy the 2 Cloudflare nameservers. At the registrar, open **Nameservers / Custom nameservers**, paste NS1 into slot 1 and NS2 into slot 2, clear the rest, and save.
   - BigRock: Manage → Name Servers.
   - Spaceship: Nameservers & DNS → Change → Custom.
   - Any other registrar: search "<registrar> change nameservers" or ask Gemini/ChatGPT; the flow is the same (video 1).
   - After saving, cross-check that the registrar shows exactly the two Cloudflare nameservers (video 1).
5. Click "I've updated my nameservers". New domains propagate in seconds to about 10 minutes (the UI says up to 48–72 h). Changing NS on an **old** domain can really take 48 h. If the registrar warns about it, verify the registrant email.
6. Then attach the custom domain to the Pages/Worker project (see hosting-and-deploy.md).
