# Codex Forge — Drafting Monograph (Native Dark) Design System

Codex Forge uses a **Native Dark Drafting Studio** visual language: low-glare matte obsidian and graphite surfaces, crisp alabaster ink, and hairline structural rules engineered for sustained 8–12 hour coding sprints with zero neon glow, zero visual noise, and zero external runtime network requests.

---

## 1. Visual Philosophy

- **Physical Scene:** Long late-night and all-day coding sprints (7-day NeetCode 150 + Python Forge campaign). Matte graphite sheets (`#0F1115` / `#15181E` / `#191D24`) eliminate glare without harsh `#000000` contrast fatigue.
- **Hierarchy by Surface & Rule:** Content separates cleanly across three matte dark elevations (`--cf-ground`, `--cf-rail`, `--cf-sheet`) and `1px` borders (`--cf-border`) instead of glowing borders, gradients, or glassmorphism.
- **Telemetry Without Noise:** Gamification (XP, levels, daily quota pace, streaks, spaced-repetition recalls) behaves like precision drafting instrumentation—tabular monospace numerals, inline non-blocking banners, and zero confetti or blocking victory modals.

---

## 2. Color Tokens (`frontend/src/styles/tokens.css`)

`color-scheme: dark` is declared at `:root`.

### Core Surfaces & Structural Rules
| Token | Hex | Role |
|---|---|---|
| `--cf-ground` | `#0F1115` | Primary drafting ground, schematic dot-grid canvas, recessed panels |
| `--cf-rail` | `#15181E` | Persistent 52px telemetry header, docked Sprint Rail, workspace toolbars, editor gutter |
| `--cf-sheet` | `#191D24` | Reading monographs, Monaco editor canvas, Act Hub sheets, dialogs |
| `--cf-sheet-hover` | `#212630` | Interactive surface hover & editor active line |
| `--cf-sheet-recessed` | `#12151B` | Locked Act nodes and recessed regions |
| `--cf-border` | `#2A303C` | Primary 1px hairline rules and node outlines |
| `--cf-border-strong` | `#3B4354` | Hover borders, inputs, locked dashed borders |
| `--cf-border-subtle` | `#202530` | Internal table row dividers and section rules |

### Ink Scale
| Token | Hex | Role |
|---|---|---|
| `--cf-ink` | `#EEF0F5` | Primary body copy, headings, editor foreground |
| `--cf-ink-secondary` | `#B4BCC9` | Labels, breadcrumbs, secondary table text |
| `--cf-ink-muted` | `#919AA9` | Placeholders, footnotes, subtle counters |
| `--cf-ink-subtle` | `#788296` | Inactive icons, line numbers, separators |

### Semantic Accents
| Family | Primary | Hover | Tint Surface | Tint Ink | Border | Usage |
|---|---|---|---|---|---|---|
| **Cobalt** | `#2563EB` | `#3B82F6` | `#172542` (`#141E33` wash) | `#93C5FD` | `#2B4C8C` | Primary actions, active focus, active route, links, on-track pace |
| **Ochre / Brass** | `#D98A1A` | `#E5A032` | `#2B2112` (`#221B11` wash) | `#FCD34D` | `#6E4D19` | XP & streaks, Gold Mastery, Medium difficulty, Boss Recall due, hints/traps |
| **Emerald** | `#16A34A` | `#15803D` | `#10261A` | `#86EFAC` | `#1F5C38` | Accepted tests, solved pips, Easy difficulty, ahead pace, Clean Mastery |
| **Vermilion** | `#DC2626` | `#EF4444` | `#2C1417` | `#FCA5A5` | `#7F1D1D` | Failing tests, runtime/syntax errors, Hard difficulty, overtime, reset danger |

---

## 3. Typography & Self-Hosted Fonts

All fonts are bundled locally inside `frontend/dist` via `@fontsource` (zero Google Fonts or external CDN requests):

- **UI & Monograph Sans:** `Public Sans` (weights `400`, `500`, `600`, `700`) via `@fontsource/public-sans`.
- **Code, Big-O & Telemetry Mono:** `JetBrains Mono` (weights `400`, `500`, `600`) via `@fontsource/jetbrains-mono` with `font-variant-numeric: tabular-nums` (`.tabular-nums`, `.mono`) across all timers, XP counters, runtimes, ratios, and tables.

### Type Scale
| Token | Size | Usage |
|---|---|---|
| `--cf-text-xs` | `0.75rem` (12px) | Telemetry pills, table headers, badges, keyboard hints |
| `--cf-text-sm` | `0.8125rem` (13px) | Buttons, compact callouts, dense problem table cells |
| `--cf-text-base` | `0.875rem` (14px) | Body prose, problem statements, monographs |
| `--cf-text-md` | `0.9375rem` (15px) | Section headings, popover headers, rail headings |
| `--cf-text-lg` | `1.0625rem` (17px) | Schematic header, secondary page titles |
| `--cf-text-xl` | `1.25rem` (20px) | Workspace problem & Forge lesson titles |
| `--cf-text-2xl` | `1.5rem` (24px) | Act Hub & Boss Clear primary titles |

- **Reading Measure:** Prose containers (`.cf-prose`) clamp to `70ch` with `1.65` line-height and `text-wrap: balance` on headings.

---

## 4. Layout Topology

1. **Persistent 52px Telemetry Bar (`TelemetryBar.tsx`):** Single-row `#15181E` rail displaying the Codex Forge wordmark, route breadcrumbs, live `Lv. N` + XP bar, `Day X/7 · today/quota` sprint pace pill, active streak counter, Free Roam toggle, Quick Jump (`Ctrl+K`), and Settings popover trigger.
2. **Campaign Map & Sprint Rail (`CampaignPage.tsx`):** `72%` pan/zoom schematic canvas (`24px` dot grid on `#0F1115`) paired with a docked `28%` (`clamp(310px, 28%, 400px)`) Sprint Rail showing today's mission, due Boss Recalls, and compact mastery bars.
3. **Resizable Split Workspaces (`ForgeLessonPage.tsx`, `ProblemIdePage.tsx`, `BossArenaPage.tsx` Stage 2):**
   - Horizontal `SplitPane` (`44%` / `56%` default, keyboard + mouse draggable between `28%` and `66%`, persisted in `localStorage`, stacks cleanly under `960px`).
   - Vertical split inside `CodeWorkspace` separating Monaco Editor and `TestConsole` (`250px` default console height, draggable from `148px` to `65%` viewport height).
4. **Act Hub (`ActHubPage.tsx`):** Centered `1120px` sheet combining the Act mastery header, clickable per-problem pip strip, Boss Recall launch panel, and instant switch between the `Problems` table and `Pattern Briefing` monograph.
5. **Boss Recall Arena (`BossArenaPage.tsx`):** Focused header bar with 3-stage stepper (`Pattern Quiz -> Cold Re-Solve -> Gold Mastery`) and live monospace countdown (`01:30` for Stage 1, `15:00` for Stage 2), transitioning cleanly into an unassisted Stage 2 IDE and a non-modal Gold Mastery summary sheet.

---

## 5. Orthogonal Schematic Skill Tree Grammar (`SchematicTree.tsx`)

- **Grid Topology:** 8 fixed columns (`Foundation` through `Capstone`), `180px × 92px` Act cards, `42px` horizontal column gutters, `22px` vertical row gaps.
- **Orthogonal Bus Routing:** All prerequisite edges use 90-degree horizontal/vertical SVG paths (`M ... H ... V ... H ...`) with deterministic gutter offsets, evenly distributed incoming ports on multi-prerequisite targets, and an overhead bus lane (`y = 38px`) for the multi-column skip edge (`Heap -> Advanced Graphs`).
- **Interactive Clarity:** Default satisfied edges render in slate (`#5A6578`), locked edges in recessed dashed graphite (`#323946`); hovering any Act highlights incoming prerequisites in luminous cobalt (`#60A5FA`), outgoing unlocks in warm brass (`#E5A032`), and dims unrelated nodes to `45%` opacity.
- **Node Encoding:** Each card encodes Act order, Sprint Day, solved/total ratio, per-problem status pips (emerald solved, brass attempted, neutral slate unstarted), dashed recessed border for locked Acts, cobalt focus ring for the next recommended unit, and brass outline + crown badge for Gold Mastery.

---

## 6. Monaco Editor Theme (`drafting-monograph`)

Configured strictly from locally bundled ESM workers (`frontend/src/lib/monaco.ts`, `base: "vs-dark"`) with live font-size sync (`13px`–`18px`) from Settings:

- **Editor Canvas:** `#191D24` background, `#15181E` gutter, `#EEF0F5` foreground, `#212630` active line highlight, `#1E3A6E` selection, `#60A5FA` caret.
- **Syntax Palette:** Cobalt bold keywords (`#60A5FA`), botanical italic comments (`#58A677`), warm amber strings (`#F5B547`), terracotta numerals (`#FB923C`), sky-cobalt types (`#93C5FD`), vermilion invalids (`#FCA5A5`).
- **Shortcuts:** `Ctrl+Enter` runs visible tests / Forge drill; `Ctrl+Shift+Enter` submits full test suite / Cold Re-Solve.

---

## 7. Craft & Interaction Rules

- **Iconography:** Strictly `lucide-react` at `strokeWidth={1.75}` — zero Unicode emoji icons.
- **No Decorative Left Bars:** Callouts, hints, blockquotes, and banners use full `1px` semantic borders and dark semantic tints — never one-sided accent stripes on rounded containers.
- **No Blocking Victory Modals:** Accepted submissions and Forge passes render a structured inline reward banner inside `TestConsole` showing XP breakdown (`base`, `clean`, `streak`, `penalty`), level-up rank, newly unlocked Acts, and a direct `"Next Problem"` / `"Next Lesson"` cobalt CTA.
- **Zero Accidental Data Loss:** Editor code and Markdown notes auto-save to SQLite (`600ms` debounce + flush on Run/Submit/navigation/unmount), Boss Stage 2 persists its active problem in SQLite and draft in `sessionStorage`, and Reset Starter Code uses an inline two-step toolbar confirmation instead of browser `confirm()`.
