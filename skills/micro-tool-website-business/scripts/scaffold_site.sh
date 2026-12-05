#!/usr/bin/env bash
# Scaffold a micro-tool website exactly like the videos' setup, non-interactively:
#   Astro (basics template, git init) + Tailwind v4 + @astrojs/sitemap
#   + Vercel DESIGN.md (getdesign.md) + tailwind-4-docs skill (+ optional web-design-guidelines)
#   + Astro Docs MCP config for Claude Code / Cursor / Gemini CLI / OpenCode (Codex: snippet printed)
#   + public/_headers (pages.dev noindex) + WEBSITE_BRIEF.md + first commit.
#
# Usage: scaffold_site.sh <domain.com> [--agent claude-code|codex|cursor|gemini-cli|opencode|'*'] [--design vercel] [--wdg] [--dir PARENT]
# Example: bash scaffold_site.sh realonlineruler.com --agent claude-code
# Needs: node >= 18, npm, git. Network access to npm + GitHub.
set -euo pipefail

DOMAIN="${1:-}"; shift || true
AGENT="claude-code"; DESIGN="vercel"; WDG=0; PARENT="$PWD"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --agent) AGENT="$2"; shift 2;;
    --design) DESIGN="$2"; shift 2;;
    --wdg) WDG=1; shift;;
    --dir) PARENT="$2"; shift 2;;
    *) echo "unknown arg $1"; exit 2;;
  esac
done
[[ -z "$DOMAIN" ]] && { echo "usage: $0 <domain.com> [--agent ...]"; exit 2; }
[[ "$DOMAIN" =~ ^[a-z0-9-]+\.[a-z]{2,}$ ]] || { echo "domain must look like name.com (lowercase)"; exit 2; }
command -v node >/dev/null || { echo "Node.js missing (install from nodejs.org)"; exit 1; }
command -v git  >/dev/null || { echo "git missing"; exit 1; }

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PROJECT="$PARENT/$DOMAIN"
PAGES_NAME="${DOMAIN//./-}"
MCP_URL="https://mcp.docs.astro.build/mcp"

[[ -e "$PROJECT" ]] && { echo "$PROJECT already exists"; exit 1; }
mkdir -p "$PROJECT" && cd "$PROJECT"

echo "==> 1/7 Astro (basics, git)"
npm create astro@latest -- . --template basics --install --git --yes --skip-houston --no-ai >/dev/null 2>&1 \
  || npm create astro@latest -- . --template basics --install --git --yes --skip-houston

echo "==> 2/7 Tailwind v4 + sitemap integration"
npx --yes astro add tailwind --yes >/dev/null
npx --yes astro add sitemap --yes >/dev/null || true
# sitemap needs `site`; insert it once
if ! grep -q "site:" astro.config.mjs; then
  perl -0pi -e "s/defineConfig\(\{/defineConfig({\n  site: 'https:\/\/$DOMAIN',/" astro.config.mjs
fi

echo "==> 3/7 DESIGN.md ($DESIGN via getdesign.md)"
npx --yes getdesign@latest add "$DESIGN" >/dev/null || echo "   (getdesign failed - run later: npx getdesign@latest add $DESIGN)"

echo "==> 4/7 Agent skills (tailwind-4-docs$([[ $WDG == 1 ]] && echo ', web-design-guidelines'))"
npx --yes skills add Lombiq/Tailwind-Agent-Skills --skill tailwind-4-docs -a "$AGENT" -y >/dev/null 2>&1 \
  || echo "   (skills CLI failed - run later: npx skills add Lombiq/Tailwind-Agent-Skills --skill tailwind-4-docs)"
if [[ $WDG == 1 ]]; then
  npx --yes skills add vercel-labs/agent-skills --skill web-design-guidelines -a "$AGENT" -y >/dev/null 2>&1 || true
fi

echo "==> 5/7 Astro Docs MCP config"
cat > .mcp.json <<EOF
{ "mcpServers": { "astro-docs": { "type": "http", "url": "$MCP_URL" } } }
EOF
mkdir -p .cursor .gemini
cat > .cursor/mcp.json <<EOF
{ "mcpServers": { "astro-docs": { "url": "$MCP_URL" } } }
EOF
cat > .gemini/settings.json <<EOF
{ "mcpServers": { "astro-docs": { "httpUrl": "$MCP_URL" } } }
EOF
cat > opencode.json <<EOF
{ "\$schema": "https://opencode.ai/config.json", "mcp": { "astro-docs": { "type": "remote", "url": "$MCP_URL", "enabled": true } } }
EOF

echo "==> 6/7 public/_headers, brief"
mkdir -p public
cat > public/_headers <<EOF
# Cloudflare PAGES only: stop the *.pages.dev copy from being indexed (duplicate content).
# Replace the host with your real production pages.dev host (Workers & Pages -> project -> Domains).
https://$PAGES_NAME.pages.dev/*
  X-Robots-Tag: noindex
EOF
cp "$SKILL_DIR/templates/website-brief.md" WEBSITE_BRIEF.md 2>/dev/null || true

echo "==> 7/7 commit"
git add -A >/dev/null && git commit -qm "scaffold: astro + tailwind + sitemap + DESIGN.md + skills + astro-docs mcp" || true

cat <<EOF

DONE: $PROJECT
Next:
  1. Fill WEBSITE_BRIEF.md (tool, competitor URLs, features, keywords).
  2. Open your agent in this folder (claude / codex / gemini / opencode / cursor), use PLAN mode,
     paste templates/prompts.md -> "Website creation prompt".
  3. npm run dev  -> http://localhost:4321
Codex users: add to ~/.codex/config.toml
  [mcp_servers.astro-docs]
  url = "$MCP_URL"
Claude Code alt (user scope): claude mcp add --transport http astro-docs $MCP_URL
EOF
