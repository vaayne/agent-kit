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

Router and cheatsheet for Emil Kowalski's upstream skills (`emilkowalski/skills`).

## Fetch protocol

1. **Small fixes**: apply the Quick Reference directly without fetching.
2. **Substantive work**: pick one sub-skill (or one workflow step) below and fetch its upstream `SKILL.md` first:

   ```sh
   curl -fsSL "https://raw.githubusercontent.com/emilkowalski/skills/main/skills/<id>/SKILL.md"
   # Fallback:
   gh api "repos/emilkowalski/skills/contents/skills/<id>/SKILL.md" --jq '.content' | base64 -d
   ```

   Fetch listed **Companions** (replace `SKILL.md` with the companion path) only when the sub-skill references them. If nothing listed fits or upstream may have new skills, check `ask-emil/SKILL.md` or run `gh api repos/emilkowalski/skills/contents/skills --jq '.[].name'`.
3. **Source & offline rules**: never fetch `aiforui.dev` pages (overview pages, not instructions); ignore upstream install commands. If offline, state that the sub-skill could not be fetched and apply Quick Reference as baseline.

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

## Sub-skill routing

Upkeep tie-breaker: **bad motion** -> `improve-animations`, **missing motion** -> `find-animation-opportunities`, **too much motion** -> `remove-animations`.

| Stage   | Skill id                       | Use when (incl. symptom cues)                                                                 | Companions                         |
| ------- | ------------------------------ | --------------------------------------------------------------------------------------------- | ---------------------------------- |
| Explore | `prototype`                    | "Give me a few options": build distinct UI variants behind a live picker                      | `PICKER.md`                        |
| Explore | `pick-ui-library`              | Choose a frontend library (primitives, toasts, drawers, DnD, charts, state, styling)          | -                                  |
| Explore | `animation-vocabulary`         | "What's that bouncy thing called?": map a vague motion description to its exact term          | -                                  |
| Explore | `ask-emil`                     | Unsure which upstream skill fits, or checking for newly added upstream skills                 | -                                  |
| Build   | `emil-design-eng`              | Core UI polish & component interaction craft; default when no narrower skill fits             | -                                  |
| Build   | `animate`                      | Build one web animation from scratch (whether, tool, properties, curve, duration, exit)       | `RECIPES.md`                       |
| Build   | `choreograph`                  | "One after another" / "feels mechanical": staggers, hero entrances, view swaps, layout exits  | `RECIPES.md`                       |
| Build   | `gestures`                     | "Doesn't follow my finger" / "jumps on release": 1:1 drag, swipe, fling, sheets, snap points  | -                                  |
| Build   | `apple-design`                 | Apple physical motion: springs, momentum, translucent materials, typography, reduced motion   | -                                  |
| Build   | `mobile-native`                | "Works in Chrome, feels wrong on phone": sticky hover, `100vh`, input zoom, safe areas, taps  | -                                  |
| Build   | `animate-expo`                 | Animations, gestures, sheets, screen transitions, and haptics in React Native / Expo          | `RECIPES.md`                       |
| Build   | `ask-sonner`                   | Setup, recipes, styling, theming, and troubleshooting for Sonner toasts                       | `API.md`                           |
| Build   | `write-swift`                  | Modern Swift, Swift 6 concurrency, value types, API design, ARC, Swift Testing, macros        | -                                  |
| Verify  | `break-ui`                     | "Try the worst case": stress-test UI behind a "Demo data / Worst case" toggle                 | `CATALOG.md`                       |
| Verify  | `fix-layout-shift`             | "Page jumps while loading" / "button moved as I clicked": load-time CLS and interaction jumps | `CATALOG.md`, `scripts/shifts.cjs` |
| Verify  | `animation-performance`        | "It stutters" / "janky": frame budget, main-thread work, GPU layers, `will-change`            | -                                  |
| Verify  | `review-animations`            | "Does this animation feel right?": strict motion diff review; default to flagging             | `STANDARDS.md`                     |
| Upkeep  | `improve-animations`           | Read-only codebase motion audit producing prioritized, executable fix plans                   | `AUDIT.md`, `PLAN-TEMPLATE.md`     |
| Upkeep  | `find-animation-opportunities` | Read-only scan for missing motion with exact values, rejecting bad candidates                 | -                                  |
| Upkeep  | `remove-animations`            | Subtract unnecessary motion (keyboard actions, high-frequency surfaces, decorative noise)     | -                                  |
| Upkeep  | `learn-taste`                  | "Stop making that mistake": turn session design corrections into durable rules or lints       | -                                  |

## Workflows

Fetch each sub-skill only when reaching its step:

- **Build new UI**: `prototype` -> `animate` -> `break-ui` -> `review-animations` -> `learn-taste` (skip `prototype` if settled).
- **Fix existing app**: `remove-animations` -> `improve-animations` -> `find-animation-opportunities` -> `animate` -> `animation-performance`.
- **Build for mobile web**: `pick-ui-library` -> `gestures` -> `mobile-native` -> `animation-performance`.
- **Polish before shipping**: `break-ui` -> `fix-layout-shift` -> `mobile-native` -> `review-animations` -> `emil-design-eng`.
