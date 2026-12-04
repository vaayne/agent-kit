---
name: design-engineer
description: >
  Design engineering router and quick reference backed by emilkowalski/skills.
  Use when building, polishing, debugging, or reviewing UI interactions, web or
  Expo animations, choreographed transitions, drag/swipe/sheet gestures,
  mobile-native web behavior, layout shifts (CLS), worst-case UI stress tests,
  multi-variant UI prototypes, UI library choices, Sonner toasts, Apple-style
  physical motion, or modern Swift. Also use when UI feels sluggish, janky,
  jumpy, over-animated, or static, or when naming a motion effect. Not for
  editable canvas artboards (claude-design), Markdown visuals or standalone
  diagrams (documd-visuals, diagram-design, archify), or slide decks
  (bento-slides).
---

# Design Engineer

Router and cheatsheet for Emil Kowalski's upstream skills (`emilkowalski/skills`), synced locally into `upstream/` (sibling of this file).

## How to use

1. **Small fixes**: apply the Quick Reference below directly.
2. **Substantive work**: read `upstream/skills/ask-emil/SKILL.md` to pick the matching sub-skill (or scan frontmatter in `upstream/skills/*/SKILL.md`), then read `upstream/skills/<id>/SKILL.md` and any companion files in that directory (e.g., `RECIPES.md`, `CATALOG.md`, `STANDARDS.md`, `scripts/shifts.cjs`).
3. **Execute directly**: ignore upstream install or `/slash-command` snippets and follow the engineering guidance. For whole-app upkeep, distinguish **bad motion** -> `improve-animations`, **missing motion** -> `find-animation-opportunities`, **too much motion** -> `remove-animations`.
4. **Missing `upstream/`**: run `~/.agents/kit/.mise/tasks/sync/skills` (or `git clone --depth 1 https://github.com/emilkowalski/skills.git upstream` inside this skill's directory). If offline, state the gap and apply Quick Reference as baseline.

## Quick reference

| Area | Problem                               | Fix                                                         |
| ---- | ------------------------------------- | ----------------------------------------------------------- |
| UI   | Old timestamps ("340 days ago")       | Switch to an absolute date after one week                   |
| UI   | Changing numbers jitter               | `font-variant-numeric: tabular-nums`                        |
| UI   | Large headings look loose             | Tighten tracking (around `-0.02em`)                         |
| UI   | Body lines run too wide               | Cap measure with `max-width: 65ch`                          |
| UI   | Buttons feel dead on press            | `transform: scale(0.97)` on `:active`                       |
| UI   | Avatars squish into ovals             | `flex-shrink: 0` on the avatar                              |
| UI   | Gradient fades show a hard edge       | Eased gradient with extra color stops along an ease curve   |
| UI   | Transitions feel harsh                | Subtle `filter: blur(2px)` during the transition            |
| UI   | Dropdowns feel sluggish               | `ease-out` under 300ms; avoid `ease-in` on UI entrances     |
| UI   | Popovers grow from the wrong spot     | `transform-origin` at the trigger (keep modals centered)    |
| UI   | Counts read "1 members"               | Pluralize with `Intl.PluralRules`                           |
| Perf | Animation stutters                    | Animate `transform` and `opacity`, not `width` or `top`     |
| Perf | Long lists scroll slowly              | Virtualize so only visible rows render                      |
| Perf | Animated blur drops frames            | Keep animated `blur()` under 20px                           |
| Perf | Motion `x`/`y` drops frames           | Upgrade to `motion` 14.2+ or animate a `transform` string   |
| Perf | Unintended properties animate         | List exact properties; avoid `transition: all`              |
| Perf | React re-renders every frame          | Mutate `ref.current.style`, not React state                 |
| Perf | Element shifts 1px when motion starts | Add `will-change: transform` only after observing the shift |

## Workflows

Read each sub-skill only when reaching its step:

- **Build new UI**: `prototype` -> `animate` -> `break-ui` -> `review-animations` -> `learn-taste` (skip `prototype` if settled).
- **Fix existing app**: `remove-animations` -> `improve-animations` -> `find-animation-opportunities` -> `animate` -> `animation-performance`.
- **Build for mobile web**: `pick-ui-library` -> `gestures` -> `mobile-native` -> `animation-performance`.
- **Polish before shipping**: `break-ui` -> `fix-layout-shift` -> `mobile-native` -> `review-animations` -> `emil-design-eng`.
