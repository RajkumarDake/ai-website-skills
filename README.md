# ai-website-skills

Open Agent Skills (SKILL.md format) that teach any AI coding agent to build, launch and run real websites end to end. Works with Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Antigravity and Hermes Agent, and with any agent that can read a markdown file.

| Skill | Use it when | Stack / design |
|---|---|---|
| [`micro-tool-website-business`](skills/micro-tool-website-business/SKILL.md) | You want passive income (or a live-project portfolio) from small single-purpose "micro-tool" websites: find a problem, validate the keyword, name the `.com`, build, rank with SEO, monetise with AdSense, repeat monthly. | Astro + Tailwind v4, Vercel DESIGN.md, Cloudflare |
| [`premium-business-website`](skills/premium-business-website/SKILL.md) | You build professional websites for paying local-business clients: hotels, room booking, resorts, restaurants, cafes. Discovery, proposal and pricing, content collection, rooms/menu/gallery, booking and reservation enquiries (WhatsApp, call, form, booking engine), Google Business Profile, local SEO + schema.org JSON-LD, performance, handover and maintenance. | Astro + Tailwind v4, **Apple DESIGN.md** adapted to the client's brand colour, Cloudflare |

> This repo was renamed from `micro-tool-website-business` to `ai-website-skills` (Dec 2026). Old GitHub URLs redirect here.

## Install

### Any agent, via the open skills CLI
```bash
npx skills add RajkumarDake/ai-website-skills                                        # pick one or both skills
npx skills add RajkumarDake/ai-website-skills --skill premium-business-website      # just skill #2
npx skills add RajkumarDake/ai-website-skills --skill micro-tool-website-business   # just skill #1
npx skills add RajkumarDake/ai-website-skills --list                                # list the skills in this repo
```
The CLI detects your agent and installs into `.claude/skills` (Claude Code) or `.agents/skills` (Codex, Cursor, Gemini CLI, OpenCode). Add `-a <agent>` to choose and `-g` for a user-level install.

### Claude Code (manual)
```bash
git clone https://github.com/RajkumarDake/ai-website-skills.git
mkdir -p ~/.claude/skills
cp -r ai-website-skills/skills/micro-tool-website-business ~/.claude/skills/
cp -r ai-website-skills/skills/premium-business-website   ~/.claude/skills/
# project-level instead: copy into <project>/.claude/skills/
```
Claude Code loads a skill automatically when a task matches its description, or you can mention it by name.

### Codex (OpenAI)
```bash
npx skills add RajkumarDake/ai-website-skills -a codex -g          # -> ~/.agents/skills/
# or manually
mkdir -p ~/.agents/skills && cp -r ai-website-skills/skills/* ~/.agents/skills/
```
Older Codex builds read `~/.codex/skills/` instead. Copy the folders there if `~/.agents/skills` isn't picked up.

### Cursor
```bash
npx skills add RajkumarDake/ai-website-skills -a cursor             # -> <project>/.agents/skills/
```
If your Cursor version doesn't read `.agents/skills`, add a rule `.cursor/rules/website-skills.mdc`:
`For micro-tool websites follow .agents/skills/micro-tool-website-business/SKILL.md; for hotel/restaurant/cafe client websites follow .agents/skills/premium-business-website/SKILL.md.`

### Gemini CLI
```bash
npx skills add RajkumarDake/ai-website-skills -a gemini-cli -g      # -> ~/.agents/skills/
```
Or copy the folders into your project and point `GEMINI.md` at the right `SKILL.md`.

### OpenCode / Antigravity / others
`npx skills add RajkumarDake/ai-website-skills -a opencode`. Otherwise copy the folders anywhere and point your agent's rules file (AGENTS.md, etc.) at each `SKILL.md`.

### Hermes Agent
```bash
git clone https://github.com/RajkumarDake/ai-website-skills.git
mkdir -p ~/.hermes/skills/business
cp -r ai-website-skills/skills/micro-tool-website-business ~/.hermes/skills/business/
cp -r ai-website-skills/skills/premium-business-website   ~/.hermes/skills/business/
```
Then `skill_view(name="premium-business-website")` (or `micro-tool-website-business`), or just describe the task.

## Quick start

Skill #1, micro-tools:
> "Use the micro-tool-website-business skill. My field is ___. Help me find and validate a tool idea, then take it all the way to a live site."
```bash
S=skills/micro-tool-website-business/scripts
python3 $S/google_suggest.py "online ruler"
python3 $S/domain_check.py "online ruler" --extra real,accurate
bash    $S/scaffold_site.sh myfreetool.com --agent claude-code
python3 $S/seo_audit.py http://localhost:4321 --keyword "online ruler"
```

Skill #2, client business websites:
> "Use the premium-business-website skill. Client: a 20-room boutique hotel in Udaipur with an eZee booking engine. Run discovery, write the proposal, then build and launch the site."
```bash
S=skills/premium-business-website/scripts
python3 $S/brand_accent.py '#c8a24a'                                     # logo colour -> contrast-safe accent tokens
bash    $S/scaffold_site.sh lakeviewudaipur.com --type hotel --accent '#0f6e6e' --name "Lake View Udaipur"
python3 $S/optimize_images.py raw/ src/assets/photos/ --max-width 2400 --format jpg
python3 $S/seo_audit.py http://localhost:4321 --type hotel --locality "Udaipur"
```

## What's inside
```
skills/
├── micro-tool-website-business/      # skill #1
│   ├── SKILL.md                      # 15-phase workflow + ground rules
│   ├── references/  (11 files)       # business model, research, naming, build, SEO, hosting, AdSense, checklists, source map
│   ├── templates/   (9 files)        # prompts, brief, scorecard, naming, launch posts, interlink plan, tracker, _headers
│   └── scripts/                      # google_suggest.py, domain_check.py, scaffold_site.sh, seo_audit.py
└── premium-business-website/         # skill #2
    ├── SKILL.md                      # 17-phase workflow: discovery -> quote -> content -> build -> local SEO -> launch -> handover -> maintain
    ├── design/apple/                 # Apple DESIGN.md (getdesign.md / VoltAgent awesome-design-md, MIT) + LICENSE + SOURCE.md
    ├── references/
    │   ├── apple-design.md           # how to apply the Apple system + adapt it to the brand accent
    │   ├── client-discovery-and-pricing.md
    │   ├── content-collection.md
    │   ├── website-build.md
    │   ├── pages-by-business-type.md # hotel / resort / restaurant / cafe page sets
    │   ├── booking-and-enquiries.md  # WhatsApp, call, form + Turnstile + Workers, booking engines, reservations
    │   ├── local-seo-and-schema.md   # GBP, JSON-LD Hotel/Restaurant/LocalBusiness, maps, reviews, GSC, GA4, i18n
    │   ├── performance-and-images.md
    │   ├── hosting-and-deploy.md
    │   ├── domain-and-email.md
    │   ├── handover-and-maintenance.md
    │   ├── checklists.md
    │   └── source-and-credits.md
    ├── templates/
    │   ├── client-brief-questionnaire.md, content-checklist.md, booking-flow-spec.md
    │   ├── proposal-and-quote.md, handover-doc.md, client-tracker.csv
    │   ├── prompts.md                # 25 build prompts: plan, layout, Home, Rooms, Menu, detail, Gallery, About, Contact/Booking, legal, SEO+schema, i18n, GA4, deploy...
    │   ├── business.json             # single source of truth for NAP/hours/booking
    │   ├── schema/                   # hotel, restaurant, cafe, localbusiness, faqpage JSON-LD examples
    │   └── _headers
    └── scripts/
        ├── scaffold_site.sh          # Astro + Tailwind v4 + sitemap + Apple DESIGN.md + brand tokens + business.json + AGENTS.md + MCP
        ├── seo_audit.py              # local SEO / schema / NAP / CTA / image / placeholder audit
        ├── optimize_images.py        # resize + strip EXIF + WebP/JPEG/AVIF + srcset manifest (Pillow / ffmpeg / cwebp / sips)
        └── brand_accent.py           # logo colour -> contrast-safe accent tokens (refuses purple/violet)
```
Scripts need Python 3 (standard library) and bash/Node. `optimize_images.py` uses whichever of Pillow, ffmpeg, cwebp or macOS sips is installed.

## Credits / source
**Skill #1**, and the reusable build/deploy/SEO workflow in skill #2, are distilled from two videos by **Compile Future** (YouTube [@CompileFuture](https://www.youtube.com/@CompileFuture)). Please watch them and support the creator:
1. **0 Jobs to ₹4L/Month: The AI Business That Changed My Life**: https://www.youtube.com/watch?v=tDeLeyPvZn0 (1:20:46). Demo: a static online ruler on Cloudflare Pages.
2. **0 Jobs to ₹50 LPA: The AI Business That Changed My Life**: https://www.youtube.com/watch?v=MeplZvhGkQI (3:14:40). Demo: a dynamic font finder on Cloudflare Workers.

The prompts and checklist come from the creator's companion posts linked in the video descriptions:
- https://compilefuture.com/blog/how-to-earn-using-ai/
- https://compilefuture.com/blog/making-50-lpa-from-my-own-ai-business/

**Skill #2 design system:** `design/apple/DESIGN.md` is "DESIGN.md inspired by apple" from [getdesign.md](https://getdesign.md) (`npx getdesign@latest add apple`), part of [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md), MIT License (copy in `design/apple/LICENSE`). It is a community analysis of apple.com, not an Apple document. Apple, SF Pro and apple.com are trademarks of Apple Inc.; this repo is not affiliated with Apple.

This repo is an independent, unofficial project. It isn't affiliated with or endorsed by Compile Future, Google, Cloudflare, Ahrefs, Apple, VoltAgent or any registrar or booking provider. Income figures are the creator's claims, not promises; prices in skill #2 are indicative. Text marked **"Added:"** in skill #1, and the client-business material in skill #2, is general best practice and is not attributed to the videos.

## Safety
The skills tell agents never to type passwords, OTPs, verification codes or card details. The human does registrar checkout, logins, Cloudflare/Google verification clicks, Google Business Profile verification and payment steps. Client accounts stay in the client's name. The repo contains no secrets or API keys.

## License
MIT. See LICENSE. The video content belongs to its creator; the Apple DESIGN.md keeps its own MIT license and attribution.
