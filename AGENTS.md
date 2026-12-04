# Agent Instructions

`_AGENTS.md` is the shared instruction file shipped to every framework; read it directly when editing its content.

## Layout

Canonical source of truth: `~/.agents/kit` (checkout or symlink).

- `_AGENTS.md`: shared agent instructions, tool guides, and skill routing.
- `skills/`: local skills and `remote-skills.txt`.
- `skills/remote/`: gitignored remote skills synced from `remote-skills.txt`.
- `config/{agy,claude,codex,pi}/`: public agent configuration.
- `.mise/tasks/sync/`: configuration and skill sync tasks.

## Commands

- `mise run format`: format TS/JSON/YAML/TOML/Markdown/HTML (`dprint`) and Python (`ruff`).
- `mise run sync`: run `format`, `sync:config`, `sync:agents`, and `sync:skills`.
- `mise run sync:agents`: link `~/.agents/kit` and framework `AGENTS.md`/`CLAUDE.md`.
- `mise run sync:skills`: sync `skills/remote/` and `skills/design-engineer/upstream/`, symlink repo skills into `~/.agents/skills/`, and link `~/.gemini/antigravity-cli/skills`.
- `mise run sync:config -- --check`: check configuration and statusline installation without writing files.

Keep tokens, login state, transcripts, and machine-specific provider settings out of `config/`. Config sync merges repo keys into target JSON/TOML files while preserving target-only keys. Because `mise run sync` runs `format` first, commit any formatting diffs separately.

## Code style

- **Python**: 3.12+, ruff (88-char lines, double quotes), `snake_case`, type hints required.
- **TypeScript**: strict mode, `camelCase` functions, `PascalCase` types, Zod for validation.
