# micro-tool-website-business

An open Agent Skill (SKILL.md format) that teaches any coding agent how to run the whole "micro-tool website" business:

1. Find a small problem people Google.
2. Validate the keyword.
3. Name the `.com`.
4. Have the agent build the tool in Astro + Tailwind.
5. Do on-page SEO.
6. Host it free on Cloudflare.
7. Get it indexed on Google and Bing.
8. Grow it with careful interlinking.
9. Monetise with Google AdSense.
10. Repeat monthly.

It works with Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Antigravity and Hermes Agent, and with any agent that can read a markdown file.

## Credits / source
Everything marked as coming from the videos is distilled from two videos by **Compile Future** (YouTube [@CompileFuture](https://www.youtube.com/@CompileFuture)). Please watch them and support the creator:

1. **0 Jobs to ₹4L/Month: The AI Business That Changed My Life**: https://www.youtube.com/watch?v=tDeLeyPvZn0 (1:20:46). Demo: a static online ruler on Cloudflare Pages.
2. **0 Jobs to ₹50 LPA: The AI Business That Changed My Life**: https://www.youtube.com/watch?v=MeplZvhGkQI (3:14:40). Demo: a dynamic font finder on Cloudflare Workers.

The prompts and checklist come from the creator's companion posts linked in the video descriptions:
- https://compilefuture.com/blog/how-to-earn-using-ai/
- https://compilefuture.com/blog/making-50-lpa-from-my-own-ai-business/

This repo is an independent, unofficial summary. It isn't affiliated with or endorsed by Compile Future, Google, Cloudflare, Ahrefs or any registrar. Income figures are the creator's claims, not promises. Text marked **"Added:"** is general best practice added to fill gaps, and is not attributed to the videos.

## What's inside
```
skills/micro-tool-website-business/
├── SKILL.md                         # always-on workflow (15 phases) + ground rules
├── references/
│   ├── business-model-and-mindset.md
│   ├── niche-and-keyword-research.md
│   ├── naming-and-domain.md
│   ├── website-build.md
│   ├── seo-and-launch.md
│   ├── hosting-and-deploy.md
│   ├── traffic-and-backlinks.md
│   ├── monetization-adsense.md
│   ├── automation-and-agents.md
│   ├── checklists.md
│   └── source-map.md                # timestamps, conflicts between videos, unclear bits
├── templates/
│   ├── prompts.md                   # creation, bugfix, favicon, logo, SEO, FAQ, legal, errors, sitemap, GA, deploy, i18n, AdSense…
│   ├── website-brief.md
│   ├── idea-validation-scorecard.md
│   ├── naming-worksheet.md
│   ├── launch-posts.md
│   ├── interlink-plan.md
│   ├── portfolio-entry.md
│   ├── site-tracker.csv
│   └── _headers
└── scripts/
    ├── google_suggest.py            # autocomplete expansion: suffix, prefix (cursor-before), a–z walk, questions
    ├── domain_check.py              # keyword-first .com candidates + RDAP availability
    ├── scaffold_site.sh             # Astro + Tailwind v4 + sitemap + DESIGN.md + skills + Astro Docs MCP + _headers
    └── seo_audit.py                 # pre/post-launch SEO + AdSense-readiness audit
```
The scripts need only Python 3 (standard library) and bash/Node.

## Install

### Claude Code
```bash
# any agent, via the open skills CLI (auto-detects; installs to .claude/skills or .agents/skills)
npx skills add RajkumarDake/micro-tool-website-business

# or manually (user-level)
git clone https://github.com/RajkumarDake/micro-tool-website-business.git
mkdir -p ~/.claude/skills && cp -r micro-tool-website-business/skills/micro-tool-website-business ~/.claude/skills/
# project-level instead: copy into <project>/.claude/skills/
```
Claude Code loads the skill automatically when a task matches the description, or you can mention it by name.

### Codex (OpenAI)
```bash
npx skills add RajkumarDake/micro-tool-website-business -a codex -g     # -> ~/.agents/skills/
# or manually
mkdir -p ~/.agents/skills && cp -r micro-tool-website-business/skills/micro-tool-website-business ~/.agents/skills/
```
Older Codex builds read `~/.codex/skills/` instead. Copy the folder there if `~/.agents/skills` isn't picked up.

### Cursor
```bash
npx skills add RajkumarDake/micro-tool-website-business -a cursor        # -> <project>/.agents/skills/
```
If your Cursor version doesn't read `.agents/skills`, add a rule `.cursor/rules/micro-tool-website-business.mdc` with this text:
`When building, launching or monetising a micro-tool website, read and follow .agents/skills/micro-tool-website-business/SKILL.md and its references.`

### Gemini CLI
```bash
npx skills add RajkumarDake/micro-tool-website-business -a gemini-cli -g # -> ~/.agents/skills/
```
Alternatively, copy the folder into your project and add this line to `GEMINI.md`: `For micro-tool website work, follow skills/micro-tool-website-business/SKILL.md.`

### OpenCode / Antigravity / others
`npx skills add RajkumarDake/micro-tool-website-business -a opencode`. Otherwise, copy the folder anywhere and point your agent's rules file (AGENTS.md, etc.) at `SKILL.md`.

### Hermes Agent
```bash
git clone https://github.com/RajkumarDake/micro-tool-website-business.git
mkdir -p ~/.hermes/skills/business
cp -r micro-tool-website-business/skills/micro-tool-website-business ~/.hermes/skills/business/
```
Then use `skill_view(name="micro-tool-website-business")`, or just ask Hermes to build a micro-tool site.

## Quick start (after install)
Tell your agent:
> "Use the micro-tool-website-business skill. My field is ___. Help me find and validate a tool idea, then take it all the way to a live site."

Or run the scripts yourself:
```bash
S=skills/micro-tool-website-business/scripts
python3 $S/google_suggest.py "online ruler"                 # keyword + name modifiers
python3 $S/domain_check.py "online ruler" --extra real,accurate
bash    $S/scaffold_site.sh myfreetool.com --agent claude-code
python3 $S/seo_audit.py http://localhost:4321 --keyword "online ruler"
```

## Safety
The skill tells agents never to type passwords, OTPs or card details. The user does registrar checkout, logins, Cloudflare/Google verification clicks and AdSense identity steps. The repo contains no secrets or API keys.

## License
MIT. See LICENSE. The video content belongs to its creator; this repo only summarises and links to it.
