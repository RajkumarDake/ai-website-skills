# Applying the Apple design system to a client business site

`design/apple/DESIGN.md` describes apple.com: photography-first, museum-quiet chrome, SF Pro type with tight headlines, 17px body, one interactive colour, pill CTAs, alternating light/parchment/dark full-bleed tiles, almost no shadows. That grammar suits hotels, resorts, restaurants and cafes very well, because their product is also visual (rooms, views, plates, interiors). The agent reads the DESIGN.md for tokens and this file for how to translate it.

Scaffold copies DESIGN.md to the project root and writes `src/styles/global.css` with the tokens as Tailwind v4 `@theme` variables. In prompts, always reference `@DESIGN.md` and this file's rules.

## 1. What to keep exactly
| Area | Rule (from DESIGN.md) | On a hotel/restaurant site |
|---|---|---|
| Canvas | White `#ffffff`, Parchment `#f5f5f7`, near-black tiles `#272729` / `#2a2a2c`, ink `#1d1d1f` | Home sections alternate white → parchment → dark tile. The colour change is the divider; no borders between sections. |
| Type scale | Hero 56/600/1.07, display 40/600, section 34/600, lead 28/400, tagline 21/600, body 17/400/1.47, caption 14, fine print 12 | Hero = property/restaurant name or a promise ("Lake-view rooms in Udaipur"). Body stays 17px. Weight ladder 300/400/600/700, never 500. |
| Tracking | Negative letter-spacing on 17px+ (about -0.28 to -0.374px; -0.01em with Inter) | Headlines only. Never on 12px and below. |
| Shapes | Full-bleed tiles 0 radius; cards 18px; inline images 8px; CTAs and chips full pill | Room cards and menu cards = 18px card with 8px image radius. Book/Reserve/WhatsApp = pills. |
| Shadow | Exactly one shadow `rgba(0,0,0,.22) 3px 5px 30px`, only on an object photo resting on a surface | Use it for a cut-out dish or product shot at most. Never on cards, buttons, text. |
| Depth | Backdrop blur on sticky bars (parchment 80% + `saturate(180%) blur(20px)`) | Use for the sticky top nav and the mobile bottom action bar. |
| Motion | Press = `transform: scale(0.95)`; no decorative animation | See section 5. |
| Grid | 980px for reading, up to 1440px for grids, full-bleed for heroes | Policy and About text 980px max; Rooms/Menu/Gallery grids up to 1440px. |
| Imagery | Full-bleed rectangular hero (21:9 desktop, taller crop on mobile), responsive srcset, lazy below the fold, hero eager | The hero photo is the most important design decision of the whole project. |
| Footer | Parchment, dense link columns, 12px legal row | Footer holds NAP, hours, map link, socials, policy links, GSTIN if the client wants it. |

## 2. What to translate (Apple → hospitality)
- **Global nav:** Apple uses a 44px black bar. For a hotel, use the frosted parchment bar (white/parchment at 80% + blur) with the logo left, 4–6 links, and one pill CTA right ("Book now" / "Reserve a table"). A black bar is fine for a night-time bar or fine-dining brand.
- **Product tile → experience tile:** Apple's tile stack (name → one-line tagline → two CTAs → product render) becomes: room/experience name → one-line promise → "View room" / "Book" → photo. For restaurants: signature dish → one line → "See menu" / "Reserve".
- **Store utility card → room card / menu card:** 18px radius, 1px hairline `#e0e0e0`, 24px padding, 1:1 or 4:3 photo, name 17/600, price 17/400, text link. Menus with many items use a clean list (name ··· price, one-line description, veg/non-veg/allergen markers) instead of cards.
- **Configurator chip → filters/selectors:** pill chips for room type, guests, menu category (Starters / Mains / Desserts / Drinks), veg-only toggle.
- **Floating sticky bar → mobile action bar:** fixed bottom bar on phones with 2–3 equal buttons: WhatsApp, Call, Book/Reserve (44px+ targets, safe-area padding). On a room detail page it can show "From ₹4,500 / night" + Book.
- **Environment quote card → story/review tile:** dark photographic tile with one short guest quote (real, attributed) or the founder's line.
- **Forms:** DESIGN.md has no form states (Known Gaps). Use: 44px inputs, 1px `rgba(0,0,0,.08)` border, 11–12px radius (or pill for single-line search), 17px text, visible label above the field, focus ring 2px in the accent, error text in a dark red (`#b3261e`-ish) with an icon and message, never colour alone.

## 3. Brand adaptation (the only deliberate deviation)
Apple's rule is "one accent, Action Blue". Keep the *one accent* rule, change the *colour* to the client's brand:
1. Take the dominant non-neutral colour of the client's logo (ask for the SVG or brand guide; else sample the logo PNG).
2. Run `python3 scripts/brand_accent.py '#c8a24a'`. It prints the contrast of the colour on white and on the dark tile, gives a darker `primary` that reaches 4.5:1 with white text (for buttons/links on light surfaces) and a lighter `primary-on-dark` for dark tiles (Apple's Sky Link Blue role), and refuses purple/violet hues.
3. Put the results into `src/styles/global.css` `--color-primary`, `--color-primary-focus`, `--color-primary-on-dark` (scaffold `--accent` does this automatically).
4. If the logo is only black/white or the logo colour is purple/violet, fall back to a hospitality-safe accent and tell the client why: deep teal `#0f6e6e`, forest `#2f5d3a`, terracotta `#b4532a`, warm brass `#8a6a1f`, or Apple's `#0066cc`.
5. Everything else stays neutral (white, parchment, near-black, greys). Food and room photos supply the colour; a second accent fights them.
6. Never use gradient backgrounds, glassmorphism blobs, neon glows, or more than one accent. No purple or violet anywhere (accent, links, focus rings, illustrations).

## 4. Typography on a client site
- SF Pro is Apple's proprietary font. **Do not download or self-host SF Pro on a client website.** Use the system stack so Apple devices show SF Pro natively and others get a close match:
  `font-family: system-ui, -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;`
- For consistent Android/Windows rendering, self-host Inter (variable, `@fontsource-variable/inter`, latin subset, `font-display: swap`). Apply DESIGN.md's substitute notes: -0.01em extra tracking on display sizes, body line-height 1.44 with Inter.
- Optional brand display face: luxury hotels and fine dining sometimes need a serif for headlines (e.g. a self-hosted Fraunces, Playfair Display or Cormorant). Allowed only for h1/h2, weight 400–600, one family, preloaded; body stays system/Inter.
- Indian scripts: if the site has Hindi/Telugu/Tamil/etc. pages, add the matching Noto Sans subset (Devanagari, Telugu, …) only on those pages; keep sizes, not tracking (no negative tracking on Indic scripts).
- Prices use tabular numbers: `font-variant-numeric: tabular-nums;` in menus and rate tables.

## 5. Motion (subtle)
- Allowed: fade + 8–16px rise on section enter (IntersectionObserver, once), 200–400ms, `cubic-bezier(0.25, 0.1, 0.25, 1)` or ease-out; gentle crossfade in the hero (max one slow Ken Burns, 1.00 → 1.04 over 8–10s); press `scale(0.95)`; nav blur on scroll.
- Not allowed: bounce/spring/elastic easing, parallax that moves text, auto-playing carousels with fast intervals, scroll-jacking, flicker, cursor effects, loading spinners for static content, animated gradients.
- Respect `prefers-reduced-motion: reduce` (disable all transforms and the Ken Burns; keep instant state changes).
- Use CSS + a few lines of vanilla JS in an Astro `<script>`. No animation libraries unless the client paid for a showcase hero.

## 6. Accessibility (non-negotiable)
- Contrast: body text >= 4.5:1, large text >= 3:1, accent buttons with white text >= 4.5:1 (that is why `brand_accent.py` darkens).
- Text over photos: put a scrim (black at 30–50%) behind the text area or place text on a solid tile; check the worst part of the photo.
- Touch targets >= 44 × 44px, visible focus ring (2px accent outline, 2px offset), skip-to-content link, logical heading order, `alt` text that describes the photo ("Deluxe room with king bed and lake-view balcony"), `lang` on `<html>` and on any foreign-language snippet, form labels and error messages announced (`aria-live="polite"`).
- Menus as real text (HTML), never only as a JPG/PDF. A downloadable PDF is fine as an extra.

## 7. Section patterns (copy these into prompts)
- **Hero:** full-bleed photo (eager, `fetchpriority="high"`), dark scrim at the bottom third, h1 56/600 white, one line lead, two pills (Book/Reserve + WhatsApp), small trust line ("4.6 on Google · 1,200+ reviews" only if true and linked).
- **Highlights:** 3–4 short facts on parchment (location, signature, amenity, rating), icons as simple line SVGs in ink, not accent-coloured clip-art.
- **Rooms / Menu teaser:** 3 cards in a 3-col grid (2 on tablet, 1 on phone), then a text link "All rooms ›".
- **Experience tile (dark):** one large photo with short copy, `text-link-on-dark` in the light accent.
- **Gallery strip:** 6–9 photos in a masonry or 3-col grid, lightbox with keyboard + swipe, lazy-loaded.
- **Reviews:** 2–3 real quotes with name + source + date, link "Read all reviews on Google".
- **Location:** address, hours, map facade (static image that loads the Google map iframe on click), Directions pill, distance to landmarks (station/airport/beach).
- **Final CTA tile:** "Plan your stay" / "Book your table" with the three action buttons.
- **Footer:** parchment, dense columns, NAP, hours, socials, policies, "Website by <you>" small (only if the client agrees).

## 8. Quick review checklist for the agent
- [ ] Only one accent colour used, contrast-checked, not purple/violet
- [ ] Body 17px, headlines 600 with tight tracking, no weight 500
- [ ] Sections alternate surfaces; no borders/shadows on cards except hairline
- [ ] Pills for actions only; 18px cards; 0-radius full-bleed tiles
- [ ] Hero photo real, sharp, optimised, text readable on every crop
- [ ] Motion subtle, no bounce, reduced-motion respected
- [ ] Sticky mobile action bar present and not covering content (body padding-bottom)
- [ ] No Apple logos, product names or photos anywhere
