# Visuals, UI & Diagrams

Pick the track by output type and read the matching skill before starting.

## Design & UI

- `design-engineer` (`~/.agents/kit/skills/design-engineer/SKILL.md`): production UI code, interactions, animations, gestures, mobile-native web, CLS, and Swift.
- `claude-design` (`~/.agents/kit/skills/claude-design/SKILL.md`): editable multi-artboard canvas (`project/canvas.json`, `.dc.html`, local editor).
- `bento-slides` (`~/.agents/kit/skills/remote/bento-slides/SKILL.md`): interactive single-file `.bento.html` slide deck.

## Architecture & Diagrams

- `archify` (`~/.agents/kit/skills/remote/archify/SKILL.md`): architecture explanation, existing codebase exploration, dynamic call chains, built-in architecture checks, interactive browser HTML.
- `diagram-design` (`~/.agents/kit/skills/remote/diagram-design/SKILL.md`): polished standalone diagrams (54 types; HTML, SVG, or PNG).
- `documd-visuals` (`~/.agents/kit/skills/remote/documd-visuals/SKILL.md`): Git-tracked text-driven visuals in Markdown docs across multiple renderers.

| Criterion                     | Archify                    | Diagram Design                  | Documd Visuals                |
| ----------------------------- | -------------------------- | ------------------------------- | ----------------------------- |
| Core focus                    | System explanation         | Standalone diagram design       | Visual technical Markdown     |
| New architecture design       | Explore components & flows | Draw proposed structure         | Document design & context     |
| Pre-dev proposal discussion   | Interactive walkthrough    | Visual option comparison        | Written proposal in Git       |
| Existing codebase exploration | Primary use                | Draw selected findings          | Record selected findings      |
| Architecture diagnosis        | Built-in checks            | Show found issues               | Document findings & decisions |
| Interactive exploration       | Browse system views        | Depends on HTML output          | Depends on renderer           |
| Dynamic call chains           | Interactive walkthrough    | Draw selected sequence          | Embed selected sequence       |
| Visual quality                | High (clear system views)  | Highest visual detail control   | High (matches document)       |
| Diagram variety               | 10 core types              | 54 types                        | Multiple renderers            |
| Primary output                | Interactive HTML           | HTML, SVG, or PNG               | Markdown                      |
| Git versioning                | Structured source / HTML   | Text HTML/SVG; binary PNG       | Native Markdown diffs         |
| Long-form docs                | Companion link             | Embed individual diagrams       | Primary use                   |
| Single-page explainer         | Interactive system guide   | Standalone visual               | Short Markdown doc            |
| Reading environment           | Web browser                | Browser, image viewer, or embed | Compatible Markdown renderer  |

### Tie-breakers

1. Existing codebase exploration or interactive call-chain walkthrough: `archify`.
2. Visual inside a Git-tracked Markdown document: `documd-visuals`.
3. Standalone diagram needing maximum visual polish or a specialized type: `diagram-design`.
