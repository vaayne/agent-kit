# Agent Kit

Public agent configuration (`config/` for Antigravity CLI, Claude Code, Codex, Pi), shared instructions (`_AGENTS.md`), skills (`skills/`), and BB extensions. `~/.agents/kit` is the canonical source of truth.

## Setup

Requires [mise](https://mise.jdx.dev/), Python 3.12+, your agent CLIs, and `gh skill`.

```bash
mkdir -p ~/.agents
git clone https://github.com/vaayne/agent-kit.git ~/.agents/kit
cd ~/.agents/kit && mise install && mise run sync
```

For a checkout at another path, run `mise run sync:agents` inside it to link `~/.agents/kit` and framework `AGENTS.md`/`CLAUDE.md` files.

Update on any machine:

```bash
cd ~/.agents/kit && git pull --ff-only && mise run sync
```

Task shortcuts: `mise run sync:skills` (skills only), `mise run sync:config` (config only; add `-- --check` to dry-run).

## Configuration sync

`mise run sync:config` deploys `config/{agy,claude,codex,pi}/` to `~/.gemini/antigravity-cli`, `~/.claude`, `~/.codex`, and `~/.pi/agent` (overridable via `AGY_CONFIG_DIR`, `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `PI_CODING_AGENT_DIR`).

- For `.json` and `.toml` files, repo keys override while target-only keys (e.g. Antigravity CLI `trustedWorkspaces`, Codex project trust, Magpie `env`/`model_providers`, Pi model/extension/version settings) stay local. `.md` files copy directly.
- If missing, `sync:config` also installs the Antigravity CLI statusline (`~/.local/share/antigravity-statusline/statusline.sh`) and Claude Code `ccline` (`~/.claude/ccline/ccline`).
- Never commit secrets, login state, transcripts, or machine-specific provider credentials. Sync never deletes files removed from the repo or touches unrelated files.
- Restart Claude Code/Codex or run `/reload` in Pi after syncing.

## Instructions & Skills

`_AGENTS.md` holds all shared instructions, inline CLI guide entry points (`lark-cli`, `rex`, `ego-browser`, `cua-driver`), workspace/Python conventions, and visual/diagram skill routing. Do not run `rex skill setup` (it adds SessionStart hooks to Claude Code and Codex).

`mise run sync:skills` installs/updates [`skills/remote-skills.txt`](skills/remote-skills.txt) into gitignored `skills/remote/`, clones/pulls `emilkowalski/skills` into gitignored `skills/design-engineer/upstream/`, symlinks each local and remote skill into `~/.agents/skills/<name>`, links `~/.gemini/antigravity-cli/skills` to `~/.agents/skills`, and removes retired Agent Kit symlinks without touching third-party skills.

- **Local skills**: `scout`, `ambition`, `project-setup`, `refine-code`, `design-engineer`, `claude-design`, `tap`.
- **Remote skills**: `skill-creator`, `gh-stack`, `tailscale`, `grilling`, `use-modern-go`, `bento-slides`, `documd-visuals`, `diagram-design`, `archify`.

## BB extensions

| Extension                                    | Description                                                      |
| -------------------------------------------- | ---------------------------------------------------------------- |
| **[magpie](bb-extensions/magpie/README.md)** | Route Pi, Codex, and Claude Code through a shared Magpie gateway |
| **workspace-navigator**                      | Browse projects, worktrees, and sessions in a compact sidebar    |

```bash
npm --prefix bb-extensions/workspace-navigator install
bb plugin install ./bb-extensions/workspace-navigator --yes
```

## Layout

```
~/.agents/kit/
├── _AGENTS.md         # Shared instructions, tool guides, and skill routing
├── config/            # Public Antigravity CLI, Claude Code, Codex, and Pi configuration
├── skills/            # Local skills + remote-skills.txt
│   └── remote/        # Synced remote skills (gitignored)
└── bb-extensions/     # BB plugins
```

## License

[MIT](./LICENSE)
