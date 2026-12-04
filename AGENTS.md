# Agent Instructions

`_AGENTS.md` is the shared instruction file shipped to every framework; read it directly when editing its content.

## Layout

Canonical source of truth: `~/.agents/kit` (checkout or symlink).

- `rules/`: task-specific rules indexed by `_AGENTS.md`.
- `skills/`: local skills and `remote-skills.txt`.
- `skills/remote/`: gitignored remote skills synced from `remote-skills.txt`.
- `config/{claude,codex,pi}/`: public agent configuration.
- `.mise/tasks/sync/`: configuration (with backups/baseline) and remote-skill sync tasks.

## Commands

- `mise run format`: format TS/JSON/YAML/TOML/Markdown/HTML (`dprint`) and Python (`ruff`).
- `mise run sync`: run `format`, `sync:config`, `sync:agents`, and `sync:skills`.
- `mise run sync:agents`: link `~/.agents/kit`, `~/.agents/rules`, and framework `AGENTS.md`/`CLAUDE.md`.
- `mise run sync:skills`: sync remote skills into `skills/remote/` and `skills/design-engineer/upstream/` without touching `~/.agents/skills/`.
- `mise run sync:config -- --check`: dry-run configuration sync.
- `"$(mise which python3)" -m unittest discover -s tests -v`: run config and skill sync tests.

Keep tokens, login state, transcripts, and machine-specific provider settings out of `config/`. Config sync writes copies, backs up changes, preserves target-only keys, and refuses local edits to repo keys until reviewed or overridden with `--replace`. Because `mise run sync` runs `format` first, commit any formatting diffs separately.

## Code style

- **Python**: 3.12+, ruff (88-char lines, double quotes), `snake_case`, type hints required.
- **TypeScript**: strict mode, `camelCase` functions, `PascalCase` types, Zod for validation.
