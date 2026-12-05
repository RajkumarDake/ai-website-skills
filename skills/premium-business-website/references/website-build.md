# Website build with an AI coding agent

Adapted from the micro-tool-website-business skill (Compile Future's Astro + Cloudflare workflow). Changes for client work: Apple DESIGN.md instead of Vercel, a `business.json` single source of truth, structured content for rooms/menus, and client review rounds.

## Stack and why
| Choice | Reason |
|---|---|
| **Astro** (MPA, zero JS by default) | Every page is real HTML: fast on budget phones, crawlable, great for local SEO. Content collections make rooms/menus/offers easy to edit. First-class on Cloudflare. Don't build a React/Next SPA for a brochure + booking site. |
| **Tailwind CSS v4** | Fast to style with tokens from DESIGN.md via `@theme`. Agents know v3 better, so install the **tailwind-4-docs** skill. |
| **Apple DESIGN.md** (getdesign.md, vendored in `design/apple/`) | Premium, photography-first look that fits hospitality; stops generic "AI slop" layouts. Brand accent swapped in (see apple-design.md). |
| **Astro Docs MCP** | Live Astro docs (`https://mcp.docs.astro.build/mcp`), since agents are trained on older versions. |
| **astro:assets** (`<Image>`, `<Picture>`) | Generates responsive WebP/AVIF with width/height at build time for images in `src/assets/`. |
| **Cloudflare** | Free static hosting with unlimited bandwidth, global CDN, free SSL, Email Routing, Turnstile, Workers for the enquiry endpoint. |
| **Git** | Free undo for bad AI edits and a full history for the client. |
| **Any agent** | Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Antigravity, Hermes: same prompts work. |

## 0. Install once
Git, Node.js LTS (>= 18; 20+ recommended), an editor (VS Code / Zed / Antigravity), an AI agent, Python 3 (for the audit and image scripts), optionally ffmpeg or `pip install pillow` for image optimisation.

## 1. Scaffold (one command)
```bash
bash scripts/scaffold_site.sh <clientdomain.com> --type hotel --accent '#0f6e6e' --agent claude-code
#   --type hotel|resort|restaurant|cafe|bakery|bar|homestay|localbusiness
#   --accent  brand colour from the logo (checked by brand_accent.py; purple/violet refused)
#   --agent   claude-code|codex|cursor|gemini-cli|opencode|'*'
cd <clientdomain.com>
```
What it does:
| Step | Command / file |
|---|---|
| Astro basics + git | `npm create astro@latest -- . --template basics --install --git --yes` |
| Tailwind v4 + sitemap | `npx astro add tailwind --yes`, `npx astro add sitemap --yes`, `site: 'https://<domain>'` |
| Apple DESIGN.md | copies `design/apple/DESIGN.md` (+ LICENSE) to the project root; falls back to `npx getdesign@latest add apple` |
| Brand tokens | appends an `@theme` block (Apple colours, radii, fonts, accent) and base styles to `src/styles/global.css` |
| Single source of truth | `src/data/business.json` from `templates/business.json` with `@type` set from `--type` |
| Skills / MCP | tailwind-4-docs skill; Astro Docs MCP config for Claude Code, Cursor, Gemini CLI, OpenCode (Codex TOML printed) |
| Project docs | `CLIENT_BRIEF.md`, `CONTENT_CHECKLIST.md`, `BOOKING_SPEC.md`, `AGENTS.md` (rules for any agent), `public/_headers` |
| Folders | `raw/` (git-ignored originals), `src/assets/photos/`, `src/content/` |
| Commit | first commit |

## 2. Build (plan mode first, then page by page)
1. Fill `CLIENT_BRIEF.md`, `BOOKING_SPEC.md` and `src/data/business.json` with real data (or visible placeholders).
2. Optimise photos into `src/assets/photos/` (`scripts/optimize_images.py`).
3. Open the agent in the project. Plan mode (Claude Code: Shift+Tab). Send `templates/prompts.md` §1 (site plan). Review the proposed sitemap, components and content model; correct it before approving.
4. Then one prompt per page/feature, each in a **new session**, commit between: §2 layout + nav + footer + mobile action bar, §3 Home, §4 Rooms or §5 Menu, §6 detail pages, §7 Gallery, §8 About, §9 Contact/Booking + enquiry form, §10 Offers/Events, §11 legal pages, §12 404, §13 SEO + schema, §14 FAQ, §15 i18n (optional), §16 GA4 + events.
5. Repeat in prompts that create pages: "This website must stay an MPA. Read business data from src/data/business.json; don't hard-code NAP."

## 3. Review and iterate
- `npm run dev` → http://localhost:4321. Check every page at 375px (iPhone SE/mini), 390–430px, 768px, 1024px, 1440px in DevTools.
- Test every CTA: WhatsApp opens with the pre-filled text, `tel:` dials, booking deep link carries dates/guests, form submits and the email arrives, Directions opens Maps.
- Batch issues into one prompt (§17). Fix design drift with §18 (Apple design review).
- Client preview: deploy to the temporary Cloudflare URL (still noindexed) and send it with a short "what to check" list. Collect feedback in ONE list per round; rounds are limited by the proposal.

## 4. Favicon and logo
- Ask for the logo as SVG (or AI/EPS/PDF from their designer). If only a PNG/JPG exists, trace it (or get a vector redraw as an add-on).
- Favicon set: realfavicongenerator.net from a square PNG of the logo mark → unzip into `public/` → §19 favicon prompt. Delete Astro's default favicon.
- Header logo inline as SVG (`currentColor` where possible so it can turn white on dark tiles/hero).
- No logo at all? Use a clean wordmark (business name in the display font, weight 600) rather than generating a fake logo; offer logo design as an add-on.

## 5. Git habits (from skill #1)
- **Commit before every prompt.** Discard bad AI changes with `git restore .` (or Source Control → Discard). Revert committed mistakes with `git revert <sha>`.
- Keep the code in a **private** GitHub repo; for Premium clients put it in an organisation or repo the client owns, with you as collaborator (`gh repo create <name> --private --source . --push`).
- Tag releases at launch (`git tag v1.0 && git push --tags`) so maintenance changes are traceable.

## 6. dev vs build
- `npm run dev`: live reload; no sitemap.
- `npm run build && npm run preview`: production output; run `seo_audit.py` here.

## 7. Agent hygiene
- New session (`/clear`, `/new`) per page/task; small follow-ups can stay.
- Give the agent `AGENTS.md` rules (scaffold writes it): MPA, Apple DESIGN.md, one accent, business.json, no invented content, image rules, no new JS libraries without asking.
- Verify yourself in a browser; don't trust "done".
- Never let the agent log into client accounts with typed passwords or handle OTPs; the human does those steps.

## 8. Letting the client edit (optional add-on)
- Default: client sends changes on WhatsApp/email, you edit the JSON/Markdown and deploy (part of the maintenance plan).
- Self-edit option: a git-based CMS on top of the content collections (Keystatic or Decap CMS) with GitHub login; or a Google Sheet → JSON build step for menus/prices. Only add this if the client will really use it; it adds setup and support.
