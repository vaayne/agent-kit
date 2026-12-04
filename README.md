# Agent Kit

Public agent configuration (`config/` for Claude Code, Codex, Pi), shared instructions (`_AGENTS.md`), rules (`rules/`), skills (`skills/`), and BB extensions. `~/.agents/kit` is the canonical source of truth for rules and skills.

## Setup

Requires [mise](https://mise.jdx.dev/), Python 3.12+, your agent CLIs, plus `gh skill` and `rsync` for remote skill sync.

```bash
mkdir -p ~/.agents
git clone https://github.com/vaayne/agent-kit.git ~/.agents/kit
cd ~/.agents/kit && mise install && mise run sync
```

For a checkout at another path, run `mise run sync:agents` inside it to link `~/.agents/kit`, `~/.agents/rules`, and framework `AGENTS.md`/`CLAUDE.md` files.

Update on any machine:

```bash
cd ~/.agents/kit && git pull --ff-only && mise run sync
```

Task shortcuts: `mise run sync:skills` (remote skills only), `mise run sync:config` (config only; add `-- --check` for dry-run). Rules and linked instructions update automatically on `git pull`. Sync reads checked-out files only; it never pulls, commits, pushes, or runs on a schedule.

## Configuration sync

`mise run sync:config` deploys individual files from `config/{claude,codex,pi}/` without disturbing unrelated agents, rules, skills, credentials, or sessions. `CODEX_HOME`, `CLAUDE_CONFIG_DIR`, and `PI_CODING_AGENT_DIR` (default `~/.pi/agent`) override destinations.

- **Pi specifics**: in `settings.json`, sync manages only `defaultProjectTrust` and `packages` (replacing the package list while leaving model, extension, and version settings local). `mcp.json` and `pi-vcc-config.json` sync as full files (keep MCP credentials in env vars). Pi auth, providers, and installed package files are untouched; sync does not run `pi install`.
- **Safety & key ownership**: sync validates all files before writing, backs up changed targets to `~/.local/state/agent-kit/backups/` (`XDG_STATE_HOME`), logs to `~/.agents/sessions/agent-kit/logs/sync-config.log`, and records a baseline. On local drift or first-sync mismatch, it refuses writes until you reconcile or run `mise run sync:config -- --replace`. In JSON/TOML, repo-owned keys update or delete when removed from source; target-only keys (e.g. Codex project trust, Magpie `env`/`model_providers`) always stay local, even with `--replace`.
- **Restore & hygiene**: to restore a backup, read its target and array index in `journal.json` (`before: null` means new file) and copy that numbered file back before the next sync. Never commit secrets, login state, transcripts, or machine-specific provider credentials. Sync never deletes files removed from the repo; remove retired files from HOME manually. Close settings editors before syncing.
- **Framework notes**: Claude Code 2.1.293+ maps Haiku to Haiku 5.5; Opus defaults to high effort; `advisorModel` is Fable (requires account access, compatible gateway, and usage-credits consent via `/model fable`, then `/model opus`); native subagents (`Explore`/Haiku, `worker`/Sonnet, `reviewer`/Opus) start at medium effort. Cross-framework roles live in `_AGENTS.md`. Codex preserves imported local settings. Restart Claude Code/Codex or run `/reload` in Pi after syncing.

## Rules & Skills

`_AGENTS.md` inlines CLI guide entry points (`lark-cli`, `rex`, `ego-browser`, `cua-driver`) and indexes `rules/` (`python-script.md`, `workspaces.md`, [visual-skills.md](rules/visual-skills.md)) plus on-demand skills (`skills/<name>/SKILL.md` and `skills/remote/<name>/SKILL.md`). Do not run `rex skill setup` (it adds SessionStart hooks to Claude Code and Codex).

`mise run sync:skills` installs or updates [`skills/remote-skills.txt`](skills/remote-skills.txt) via `gh skill` (caching under `~/.cache/agent-kit/skills/` or `XDG_CACHE_HOME`), keeps pinned tags/commits pinned, clears retired downloads on registry change, and atomically publishes to gitignored `skills/remote/`. It also shallow-clones/pulls `emilkowalski/skills` into gitignored `skills/design-engineer/upstream/`. It never modifies local skill files or `~/.agents/skills/`.

**One-time migration (existing machines):** inspect `~/.agents/skills/`, remove old Agent Kit copies while keeping third-party skills (e.g. `paseo`, `ego-browser`, `cua-driver`), then reload frameworks.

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
├── _AGENTS.md         # Shared instructions for each framework
├── config/            # Public Claude Code, Codex, and Pi configuration
├── rules/             # Task rules and CLI guide entry points
├── skills/            # Local skills + remote-skills.txt
│   └── remote/        # Synced remote skills (gitignored)
└── bb-extensions/     # BB plugins
```

## License

[MIT](./LICENSE)
