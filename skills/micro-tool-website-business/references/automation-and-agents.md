# Driving coding agents, and automating the pipeline

## What the videos teach about AI agents
- **The agent doesn't matter much:** Claude Code, Codex, Antigravity, OpenCode, Kilo Code, Cursor, Cline, Continue, Copilot and Gemini CLI "perform almost the same". The same prompts work in all of them.
- **Prepare the environment before the first prompt.** Without context an agent "builds anything". To get premium, consistent output every time, install:
  - **Skills:** packaged instructions that teach an agent a task, e.g. tailwind-4-docs, and optionally web-design-guidelines.
    - Install them with `npx skills add <repo> --skill <name>`.
    - Choose your agent (Space key in the interactive picker). Gemini CLI, Antigravity and OpenCode read `.agents/skills` by default.
    - Use **Project** scope (different skills per project) and **symlink** (saves space).
  - **DESIGN.md:** a design-system file the agent follows (`npx getdesign@latest add vercel`). Reference it as `@DESIGN.md` in the prompt.
  - **MCP servers:** live tool or doc access. The Astro Docs MCP (`https://mcp.docs.astro.build/mcp`) gives the agent current Astro docs. If an agent has no one-line install, paste the MCP's doc text into the agent and ask it to add it.
- **Plan mode first** for the big build (Claude Code: Shift+Tab). The agent:
  - researches the competitor URL
  - proposes features and pages
  - asks questions (API, hosting, limits)
  - then builds, runs, and self-tests (a browser automation tool, mobile and light/dark), fixing what it finds
- **One task per session:** `/clear` or `/new`. Long sessions burn tokens and limits. Exception: a small follow-up that needs the context you just built.
- **Batch bug reports.** Write all the issues you found into one prompt.
- **Git is your undo button:** commit before each prompt, discard bad results for free.
- **Ask the agent to decide technical forks:** "Pages or Workers, and why?", "is there a free API?", "use Astro Docs MCP to check how to add X".
- **Verify yourself:** run `npm run dev` and click around; open robots/sitemap; use View Source to confirm tags; use DevTools mobile view.

## How an agent should run this skill end to end (Added)
1. **Intake:** ask the user only for:
   - their field and interests
   - budget and payment method
   - target country and language
   - which agent/IDE they use
   - whether they already have Cloudflare, Google and GitHub accounts
2. **Ideas:** brainstorm 10 problems from their field plus Reddit/Quora mining. Run `google_suggest.py` on each candidate keyword. The user provides Ahrefs volume (it's a web UI; the agent may open it in a browser if it has one). Fill the scorecard and rank the ideas.
3. **Name:** run `domain_check.py` and propose the top 3 names with reasoning. The user picks one.
4. **Build:**
   - Run `scaffold_site.sh` and fill `WEBSITE_BRIEF.md`.
   - Run prompts §1–§10 in order, each in a fresh session, committing between them.
   - Run `npm run build && npm run preview`, then `seo_audit.py` until it reports 0 FAIL.
5. **Deploy:**
   - The user runs `npx wrangler login`. The agent deploys and returns the temporary URL for the user to test.
   - The user buys the domain and changes nameservers. The agent gives exact click paths.
   - Attach the domain, kill the duplicate, set up email routing, then GSC/Bing/GA (the user clicks Verify).
6. **After launch:** create a calendar of reminders:
   - day 30, 45 and 60: interlink drips
   - weekly: GSC check
   - day 30–60: check AdSense readiness
   - month 11: decide on renewal
7. **Log:** append a row to `site-tracker.csv`.

Never type the user's passwords, OTPs or card numbers. Stop at those steps and hand over.

## Automation ideas (Added; not in the videos)
- **Idea inbox:** a notes file or sheet the user appends problems to. A weekly agent run expands each one with `google_suggest.py` and drafts a scorecard.
- **Monthly ops check** (cron or a scheduled agent):
  - run `seo_audit.py` against every live domain
  - `curl -sI` each `*.pages.dev` to confirm noindex
  - check domain expiry dates (`domain_check.py --names` shows registered; use RDAP `events` for expiry)
  - pull GSC clicks (Search Console API) into `site-tracker.csv`
- **Deploy on push** (optional): connect the GitHub repo in Cloudflare (Workers Builds / Pages Git integration) so pushing to main deploys. The videos use the manual `npm run deploy` flow instead.
- **Content refresh:** when GSC shows impressions on queries the page doesn't answer, have the agent add an FAQ entry or variant page, deploy, then request indexing.
