# Performance, images and accessibility

Hospitality sites are photo-heavy and are opened on phones over mobile data, often from a WhatsApp or Maps link. Slow = lost booking. Targets (field data, mobile): **LCP < 2.5 s, INP < 200 ms, CLS < 0.1**. Lighthouse mobile Performance >= 90, Accessibility >= 95, SEO 100.

## 1. Image pipeline
1. **Originals stay out of the repo.** Client photos go to `raw/` (git-ignored) or the client's Drive.
2. **Pre-shrink** with `scripts/optimize_images.py`:
   ```bash
   python3 scripts/optimize_images.py raw/ src/assets/photos/ --max-width 2400 --format jpg      # feed astro:assets
   python3 scripts/optimize_images.py raw/ public/img/ --widths 640,1024,1600,2400 --format webp  # ready-made srcset
   ```
   It strips EXIF/GPS metadata (privacy), fixes orientation, slugifies names, never upscales, and writes `manifest.json` with sizes and `srcset` strings. Backends: Pillow → ffmpeg → cwebp → macOS sips, whichever is available.
3. **Serve responsively.** Prefer Astro's `<Picture>` from `astro:assets` for images in `src/assets/` (`formats={['avif','webp']}`, `widths=[640,1024,1600,2400]`, `sizes` attribute). It sets width/height (no CLS).
4. **Hero:** eager + `fetchpriority="high"`, ≤ 250 KB at 1600px wide WebP/AVIF; a separate portrait crop for phones via `<picture><source media>` if the subject gets cut off.
5. **Everything else:** `loading="lazy"`, `decoding="async"`, ≤ 150 KB.
6. **Gallery:** thumbnails 640px; lightbox loads the 1600px version on open.
7. **Video hero (optional):** muted, `playsinline`, ≤ 2–3 MB MP4/WebM, poster image, no autoplay on `prefers-reduced-motion` or Save-Data. A great photo usually beats a video.
8. **Menus/PDFs:** HTML first; a PDF ≤ 1 MB as an extra.

## 2. Page weight and JS
- Astro ships zero JS by default; keep it that way. Allowed JS: nav toggle, gallery lightbox, form validation/submit, booking deep-link builder, section reveal, map facade. Vanilla, in Astro `<script>` tags.
- No jQuery, no slider libraries, no icon fonts (inline SVG icons instead), no Google Fonts CSS from the CDN (self-host with `@fontsource`), no heavy chat widgets.
- Third-party embeds (maps, Instagram feeds, review widgets, booking widgets): facade + load on interaction, or link out.
- Fonts: system stack first; at most one self-hosted variable font + one display face, `font-display: swap`, preload only the font used above the fold.

## 3. Caching (Cloudflare)
- Astro fingerprints `/_astro/*` assets: cache them for a year (`templates/_headers` sets `Cache-Control: public, max-age=31536000, immutable`).
- HTML: short cache (Cloudflare default for Pages/Workers static assets is fine).
- Enable Brotli (default), HTTP/3 (default). Don't enable Rocket Loader (breaks scripts).

## 4. Measure
- Lighthouse in Chrome DevTools (mobile, throttled) on Home, Rooms/Menu, Gallery, Contact.
- PageSpeed Insights (https://pagespeed.web.dev/) after launch for field data once traffic exists.
- `seo_audit.py` reports oversized images, missing width/height, missing lazy-loading and non-modern formats.

## 5. Accessibility pass (WCAG 2.2 AA basics)
- Contrast checks (text, accent buttons, text over photos with scrims). `scripts/brand_accent.py` for the accent.
- Keyboard: tab through nav, gallery, lightbox (Esc closes, arrows navigate, focus returns), forms, booking picker.
- Screen reader names: icon buttons have `aria-label` ("Chat on WhatsApp", "Call the hotel"); lightbox is a dialog with a title.
- Forms: labels, `autocomplete` attributes (name, tel, email), errors in text, `aria-live` status.
- Motion: `prefers-reduced-motion` respected.
- Zoom to 200% without horizontal scroll; text not in images.
- Language attributes for mixed-language content.

## 6. Pre-launch performance checklist
- [ ] Hero ≤ 250 KB, other images ≤ 150 KB, all WebP/AVIF, width/height present
- [ ] No image larger than its display size × 2
- [ ] Below-the-fold images lazy; hero eager + fetchpriority high
- [ ] Total JS on Home < 50 KB (excluding analytics)
- [ ] Map/review/booking embeds behind facades
- [ ] Lighthouse mobile: Performance ≥ 90, Accessibility ≥ 95, Best Practices ≥ 95, SEO 100
