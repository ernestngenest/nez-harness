# Claude Code config backup

Extracted from `~/.claude` and `~/.claude.json` on this Mac (2026-08-15).

| File/folder | Source | What it is |
|---|---|---|
| `CLAUDE.md` | `~/.claude/CLAUDE.md` | Global rules (stack conventions, SRP, PR-readiness checklist) |
| `docs/` | `~/.claude/docs/` | Stack-specific rule docs referenced by CLAUDE.md (vue, django, react, nextjs, react-native) |
| `skills/` | `~/.claude/skills/` | Custom/user-authored skills (grilling, tdd, triage, teach, etc.) |
| `commands/` | `~/.claude/commands/` | Custom slash commands |
| `hooks/` | `~/.claude/hooks/` | Shell hooks (e.g. `herdr-agent-state.sh`) |
| `settings.json` | `~/.claude/settings.json` | Hook wiring, statusline, theme, enabled plugins/marketplaces |
| `settings.local.json` | `~/.claude/settings.local.json` | Local permission allowlist |
| `mcp-servers.json` | `mcpServers` key inside `~/.claude.json` | MCP server definitions (context7, browseract) |

## ⚠️ Contains live secrets
`mcp-servers.json` and `settings.local.json` have real API keys/tokens in plain text
(Context7 API key, browser-act bearer token). Don't push this folder to a public
git remote as-is.

## pstack

Include both `extraKnownMarketplaces` and `enabledPlugins` from `settings.json` when restoring this profile. The [pstack plugin](https://github.com/michael-denyer/pstack-claude) needs Git and network access on first install. It includes a SessionStart hook that routes tasks to poteto-mode.

To add pstack to an existing Nez installation without replacing other settings, run these commands once. Skip the first command if the marketplace is already registered.

```sh
claude plugin marketplace add michael-denyer/pstack-claude
claude plugin install pstack@pstack-claude
claude plugin details pstack@pstack-claude
```

If you previously copied the bundled `~/.claude/skills/pstack/` directory, move that directory outside the skills folder after verifying the plugin. Keep any local edits in your backup. Restart Claude Code and try `/pstack:poteto-help`. Use `/pstack:tdd`, `/pstack:teach` and `/pstack:unslop` alongside the existing Nez commands.

The tested upstream revision `e7a3384` provides 69 skills, four agents and one hook. Marketplace installs follow upstream releases.

## To apply on another PC
Copy/symlink each file back to its source path under `~/.claude/` (create `docs/`,
`skills/`, `commands/`, `hooks/` subfolders as needed), and merge `mcp-servers.json`'s
`mcpServers` object into that machine's `~/.claude.json`.
