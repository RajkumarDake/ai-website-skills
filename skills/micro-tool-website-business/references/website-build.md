# Website build with an AI coding agent (Step 3)

## Stack and why (from the videos)
| Choice | Reason given |
|---|---|
| **Astro** (AstroJS) | A multi-page app (every page is a full HTML load) that is server-first, sends zero JS by default and is fast on low-end phones. It is content/SEO-oriented, and Cloudflare acquired Astro, so it is first-class on Cloudflare. He tested React and Next.js and they didn't rank as well. A React SPA gives Google an empty `<div id="root">`. Next.js SSR + hydration is still JS-heavy. Use Next.js (on Vercel) only for client-heavy dashboards. |
| **Tailwind CSS v4** | The industry standard. Agents know v3 well and v4 poorly (it has breaking changes), so install the **tailwind-4-docs** skill. |
| **Vercel DESIGN.md** (getdesign.md) | Stops "AI slop" (random gradients and generic looks that users bounce from and Google doesn't favour). Gives a clean, minimal, premium look. Alternatives on getdesign.md (hamburger menu → free): Apple, Airbnb, BMW, Dell, Claude, Binance, Figma, Framer… |
| **Web Design Guidelines** skill (Vercel) | Used in video 1. Dropped in video 2 because DESIGN.md already covers it. Optional. |
| **Astro Docs MCP** | Agents are trained on old Astro versions; the MCP gives them the live docs. |
| **Git** | Lets you roll back bad AI edits for free instead of spending tokens to undo them. |
| **Any agent** | Claude Code (paid), Codex, Google Antigravity, OpenCode (free/open-source), Kilo Code, Cursor, Cline, Continue, Copilot, Gemini CLI. "All perform almost the same." Free offers change; his channel keeps a "code with AI for free" playlist. |

## 0. Install once
Git (Windows: Git for Windows; Mac: `brew install git`), Node.js LTS, VS Code (or Antigravity or Zed), and an AI agent. Video 2 also installs the **Astro** editor extension. The Source Control tab is Git; if a project has no repo yet, Source Control shows an **Initialize** button. A terminal with tabs (he uses tmux) is optional.

**Manual setup, as shown in the videos** (the scaffold below automates it):
1. Create a folder named after the domain (e.g. `fontfinderai.com`). You can rename later and ask the AI to update the name.
2. In a terminal type `cd ` and drag the folder in (Windows: same in PowerShell), Enter.
3. Paste the install command from the Astro docs (`npm create astro@latest`), answer `.` for the current directory, Enter through the template (basics), and answer **Yes** to "Initialize git".
4. Open the folder in the editor: `code .` (VS Code), `antigravity .` (Antigravity), or drag the folder onto the editor icon. In VS Code, use the + in the terminal panel for a second terminal.

## 1. Scaffold (one command, done by this skill)
```bash
bash scripts/scaffold_site.sh <domain.com> --agent claude-code   # or codex|cursor|gemini-cli|opencode|'*'
cd <domain.com>
```
The script does the same things the videos do by hand:

| Manual step in the videos | Command |
|---|---|
| Astro, basic template, git | `npm create astro@latest -- . --template basics --install --git --yes` |
| Tailwind v4 + sitemap | `npx astro add tailwind --yes`, `npx astro add sitemap --yes`, and `site: 'https://<domain>'` in `astro.config.mjs` |
| Vercel DESIGN.md | `npx getdesign@latest add vercel` |
| Tailwind skill | `npx skills add Lombiq/Tailwind-Agent-Skills --skill tailwind-4-docs -a <agent> -y` (videos: pick the agent with Space, choose Project scope, Symlink) |
| Optional web design skill | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines` |
| Astro Docs MCP | Claude Code: `claude mcp add --transport http astro-docs https://mcp.docs.astro.build/mcp`. The script also writes `.mcp.json`, `.cursor/mcp.json`, `.gemini/settings.json` and `opencode.json`, and prints the Codex TOML. In video 2's tip, if an agent has no command, paste the MCP doc text into the agent and ask it to add it. |
| Other | `public/_headers` (pages.dev noindex), `WEBSITE_BRIEF.md`, first commit |

## 2. Build prompt (PLAN mode first)
1. Fill `WEBSITE_BRIEF.md`: name, domain, description, every feature, competitor URLs and flaws, variant pages, static or dynamic.
2. Open the agent in the folder (`claude`, `codex`, `gemini`, `opencode`). Switch to **plan mode**; in Claude Code that is Shift+Tab. If your agent has no plan mode, send the prompt directly. He keeps his prompts in a notes app (Notion) and copies them from there. In Claude Code, Shift+Enter adds a new line, so you can paste a snippet and then type the instruction under it.
3. Paste **templates/prompts.md §1**.
   - **Keep the first line exactly as it is.**
   - Change the Name, Domain, Website Description and competitor URL.
   - Keep: "Give me ideas how to make it better. Go on to this website and check what exactly we need to make. Do not copy design or UI from that website."
4. Answer the agent's plan questions in this order of preference:
   - free > paid, unlimited, no accounts or login
   - for a paid AI step, ask "is there any free API / totally free option?" (video 2 used Cloudflare Workers AI's free tier of 10,000 neurons a day, with no card, plus Google Fonts data)
   - abuse control: an IP rate limit (chosen in the video) or an invisible guard
   - hosting: Pages if static, Workers if it needs a backend (uploads, APIs)
5. Ask for **separate pages for each feature variant**, e.g. /font-finder-by-image, /from-url, /from-pdf.
6. Approve the plan. The agent writes code, fixes its own errors, and tests in a browser (video 1: probably Playwright; video 2: mobile plus light/dark).
7. What one plan-mode build produced in video 2 (font finder): light + dark mode, a separate page per font, a Tools page listing the variant tools, a blog section, matching against ~1,900 fonts, a free-fonts-only filter, and a download button that goes to Google Fonts.

## 3. Review and iterate (until it beats every competitor)
- Run `npm run dev` and open http://localhost:4321 (or the URL the agent prints).
- Click every feature. Compare side by side with the competitors you noted. Write the bugs as a list and send them in **one** prompt (§2). Video 1's list:
  - unit buttons not clickable
  - rulers must sit on the edges
  - add a manual device selector
  - fix the hidden bottom ruler
- Always add:
  - **Dark mode with a toggle** (a "must-have"; video 1 added keyboard shortcut D)
  - **Mobile responsive.** In DevTools, use the device toolbar (e.g. iPhone 14 Pro Max) and refresh. If anything goes off-screen, prompt "the website is not mobile responsive". Most users are on mobile, and Google and AdSense check this.
  - Keyboard shortcuts and small delights where they fit (video 1: G guide, C, F fullscreen, D dark mode, 1/2/3 to switch units, pointer/marker guides, Esc clears them)
- **Multi-language** (optional, for ranking in other countries): §13 (i18n + hreflang) or §14 (convert to a single other-language site on its own domain).
- Must stay an **MPA**. Repeat "This website should be MPA (multi-page application) for best SEO" in prompts that create pages.

## 4. Favicon + logo
Without its own favicon the site doesn't look branded (video 1). Even if the agent generated a favicon during the build, replace it with your own (video 2).

1. **logofa.st**:
   - pick an icon that matches the tool (a ruler for a ruler site) and choose preset 1 / "Simple"
   - adjust the icon size and border width; background radius about 60 (rounded), padding 0, shadow none
   - colours to match the theme (black/white with the Vercel design)
   - download the PNG, and also the SVG
2. **realfavicongenerator.net**: upload the PNG, set the app name and a SHORT name, Next, then Download (zip), and copy the HTML snippet.
3. Unzip into `public/`. Delete Astro's default `favicon.ico` / `favicon.svg` if they would conflict.
4. New session, prompt §3: "I have added all the favicon images in the public directory, please add this code for favicon support" plus the snippet.
5. **Logo:** open the SVG in the browser, Inspect, right-click the `<svg>` element, Copy element. Then prompt §4 ("use this SVG icon as the logo of the website; the favicon is already done, do not touch it"). Use an SVG, not a PNG, so it can turn white in dark mode.

## 5. Git habits (both videos)
- **Commit before every prompt.** In Source Control: `+` to stage, a message that names the change ("added FAQ"), Commit. Graph view shows the history.
- To throw away a bad AI change:
  - Source Control → Discard all changes (the arrow by "Changes") reverts everything to the last commit.
  - The per-file arrow reverts one file.
  This costs no tokens.
- Already committed something bad? Use the graph view to inspect any commit and go back to an older one (video 1). Added: the CLI equivalent is `git revert <sha>` or `git reset --hard <sha>`.
- CLI equivalents: `git add -A && git commit -m "msg"`, `git restore .`, `git log --oneline`.
- **GitHub backup (optional, video 2):**
  1. Install the GitHub CLI:
     - Mac: `brew install gh`
     - Windows: `winget install GitHub.cli` (or the MSI)
     - Linux: `sudo apt install gh`
  2. Run `gh auth login`: github.com → HTTPS → Y → login with a web browser → paste the code → Authorize.
  3. Create a **private** repo, e.g. `gh repo create <name> --private --source . --push` (the video uses the website, then `git branch -M main`, `git remote add origin <url>`, `git push -u origin main`).
  4. Afterwards, "Commit" plus "Sync changes" (= `git push`).

## 6. Build vs dev
- `npm run dev` runs the dev server with instant reload. It does **not** generate build-only files such as `sitemap-index.xml`.
- `npm run build && npm run preview` serves the production build. Check robots.txt and the sitemap there, and run `scripts/seo_audit.py`.
- Return to `npm run dev` for more edits.

## 7. Session and token hygiene
- `/clear` (Claude Code) or `/new` (OpenCode and others) starts a new session for each new task. Long sessions burn tokens and limits faster.
- Exception: a small follow-up to the task you just did. Stay in that session, because it still has the context.
- Before prompting, check whether the agent already did the thing (e.g. open `localhost:4321/robots.txt`).
- If a prompt goes wrong, discard it with git and re-prompt more precisely.
