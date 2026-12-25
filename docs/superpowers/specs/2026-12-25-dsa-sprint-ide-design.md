# Design Specification: NeetCode 150 Local DSA Sprint IDE ("Codex Forge")

**Date:** 2026-12-25
**Workspace:** `d:\PROJECTS\DSA`
**Status:** Ready for User Approval (builder check completed)

---

## 1. Intent & Why

The user is running a 7-day hyperfixated sprint to teach themselves Data Structures & Algorithms from the ground up using Python, following the complete **NeetCode 150** curriculum in canonical order. The goal is not passive reading or copying solutions—it is **hardcoding reusable algorithmic patterns into muscle memory** while building strong Python fluency upfront.

Existing web platforms suffer from internet friction, paywalled explanations, noisy social clutter, scattered theory, and weak retention loops. This project builds a **100% local-first DSA IDE** with:
1. A fast-track **Python Forge** (Act 0) for someone who already codes in another language.
2. Pattern-first technical monographs before every NeetCode topic.
3. All **150 NeetCode problems** in exact official dependency order, backed by a real local Python 3.11 test runner.
4. A disciplined **RPG progression & Boss Recall system** calibrated to a 7-day sprint (~21–23 items/day).

---

## 2. Goals, Non-Goals, and Anti-Goals

### Goals
- **One-command local launch** (`python run.py`) serving both API and built React frontend at `http://127.0.0.1:8765`, auto-opening the browser.
- **Zero internet required** once dependencies are installed; all curriculum, fonts fallback, tests, and SQLite state live locally.
- **Fast-track Python DSA Mastery (Act 0):** 10 focused interactive lessons with runnable assertion drills covering Python idioms, stdlib DSA primitives, OOP nodes, recursion, and Big-O costs.
- **Complete Ordered NeetCode 150 (Acts 1–18):** Every category has a Pattern Briefing + all 150 problems in official NeetCode order, each with statement, examples, constraints, starter template, visible + hidden local test cases, 3 progressive hints, optimal Python solution, and complexity walkthrough.
- **Accurate, Fast Local Execution:** Subprocess CPython 3.11 runner with timeout guard, stdout capture, structured per-test pass/fail diffs, runtime (ms), memory (KB), and custom input mode.
- **Pattern Hardcoding Game Loop:** Dependency-gated campaign (with Free Roam toggle), XP/levels/ranks, streak multiplier, peek penalties, 7-day sprint daily mission tracker, and per-Act Boss Recall checks (pattern ID + cold re-solve).
- **Drafting Monograph Craft:** Low-glare warm paper light interface engineered for 8–12 hour focus days, anchored by an orthogonal schematic skill tree.

### Non-Goals
- Multi-user accounts, cloud sync, leaderboards, or OAuth.
- Multi-language execution (Python 3.11 only).
- Sandboxed multi-tenant container security (this is a single-user local dev tool; subprocess timeout + basic process isolation suffice).
- Embedded video streaming or external scraping from LeetCode/NeetCode.

### Anti-Goals (Failure Conditions)
- **Thin placeholder curriculum:** Shipping stub problems without real runnable test cases or real optimal solutions would destroy the product's purpose. All 150 problems MUST have real runnable tests, real starter code, real hints, and real solutions.
- **Cartoonish gamification / cyberpunk clutter:** No glowing neon badges, emoji icons, confetti spam, or nested card grids. Progression must feel like a precision engineering instrument.
- **Friction during high-volume practice:** Requiring extra clicks, modal popups on every submit, or losing typed code on reload.

---

## 3. Constraints

- **OS & Runtimes:** Windows, Python 3.11.9, Node v24.22.1, npm 11.19.1.
- **Offline Operation:** Self-contained curriculum and local SQLite DB (`data/progress.db`). Monaco Editor bundled locally via Vite (`monaco-editor` + `@monaco-editor/react` configured with local loader, NOT unpkg CDN, so the IDE works 100% offline!).
- **Execution Safety & Speed:** Each test run executes in a fresh Python subprocess with a 5-second wall-clock timeout (configurable per problem, up to 8s for heavy DP/Graph tests) and UTF-8 output encoding.
- **Performance:** Cold server start < 2s; problem switch < 50ms; standard test run round-trip < 300ms.

---

## 4. Approaches Considered

1. **Approach A (Selected): Local Full-Stack IDE (`FastAPI` + `SQLite` + `React/TypeScript/Vite/Monaco` + `run.py`)**
   - *Pros:* Real local Python 3.11 subprocess execution with exact CPython timing/recursion/stdlib; rock-solid SQLite persistence; Monaco Editor with custom Drafting Monograph light theme; clean modular curriculum registry; single-command launch.
   - *Cons:* Two build ecosystems (Python + Node) during setup; resolved by `run.py` building `frontend/dist` once and serving statically.
2. **Approach B (Rejected): Browser-only WASM (`Pyodide` + `LocalStorage`)**
   - *Tradeoff:* Slow cold start, CDN dependency risk, subtle WASM vs CPython differences, fragile browser storage.
3. **Approach C (Rejected): Zero-Build `FastAPI` + `Jinja/HTMX` + `CodeMirror`**
   - *Tradeoff:* Weaker IDE ergonomics, harder split-pane state/Monaco integration, clunkier interactive SVG schematic tree.

---

## 5. System Architecture

```
d:\PROJECTS\DSA\
├── run.py                          # Single-command launcher (checks build, starts Uvicorn, opens browser)
├── requirements.txt                # fastapi, uvicorn, pydantic
├── data/
│   └── progress.db                 # SQLite database (auto-created on startup)
├── backend/
│   ├── main.py                     # FastAPI app, API routers, static frontend mount
│   ├── db.py                       # SQLite connection, schema init, query helpers
│   ├── models.py                   # Pydantic request/response schemas
│   ├── runner.py                   # Subprocess Python 3.11 test & drill executor
│   ├── harness_runtime.py          # Injected Python runtime helpers (ListNode, TreeNode, Node, comparators)
│   ├── gamification.py             # XP, levels, ranks, streak, unlock DAG, Boss Recall, 7-day sprint logic
│   └── routes/
│       ├── campaign.py             # GET /api/campaign, /api/sprint, POST /api/settings, /api/settings/reset-sprint, /api/settings/reset-all
│       ├── forge.py                # GET /api/forge, /api/forge/{slug}, POST /api/forge/{slug}/run
│       ├── acts.py                 # GET /api/acts/{slug} (briefing + problems + boss status)
│       ├── problems.py             # GET /api/problems/{slug}, POST /run, /submit, /hint, /solution, /draft, /notes
│       └── boss.py                 # POST /api/boss/{act_slug}/start, /submit-quiz, /submit-code
├── curriculum/
│   ├── registry.py                 # Loads & validates Act 0 + Acts 1-18 + 150 problems at startup
│   ├── forge_lessons.py            # Act 0: 10 Python Forge fast-track lessons + runnable drills
│   ├── acts_meta.py                # Acts 1-18 metadata, DAG prerequisites, Pattern Briefings, Boss Quiz bank
│   └── problems/                   # 18 modular Python/JSON problem banks (one file per NeetCode category)
│       ├── act01_arrays_hashing.py
│       ├── act02_two_pointers.py
│       ├── ...
│       └── act18_bit_manipulation.py
└── frontend/
    ├── package.json
    ├── vite.config.ts
    └── src/
        ├── main.tsx
        ├── App.tsx
        ├── styles/tokens.css       # Drafting Monograph design tokens & typography
        ├── api/client.ts           # Typed API client
        ├── components/
        │   ├── TelemetryBar.tsx    # Persistent 52px header (Rank, XP, Day X/7 quota, Streak, Free Roam, Ctrl+K)
        │   ├── SchematicTree.tsx   # Signature Move: Orthogonal SVG prerequisite DAG of Act 0 -> Acts 1-18
        │   ├── SprintRail.tsx      # Docked right panel: Today's Sprint queue + Due Boss Recalls
        │   ├── CodeWorkspace.tsx   # Monaco Editor (local bundle, Drafting Monograph theme) + Console
        │   ├── PatternBriefing.tsx # Clean monograph view (mental model, triggers, template, complexity, traps)
        │   └── QuickJumpModal.tsx  # Ctrl+K fuzzy jump across lessons, acts, and 150 problems
        └── pages/
            ├── CampaignPage.tsx
            ├── ForgeLessonPage.tsx
            ├── ActHubPage.tsx
            ├── ProblemIdePage.tsx
            └── BossArenaPage.tsx
```

---

## 6. Curriculum Specification

### 6.1 Act 0 — Python Forge (Fast-Track for Experienced Coders)

10 sequential interactive lessons. Each lesson contains:
- Concise monograph explanation (<= 250 words) + "Coming from C++/Java/JS" mental mapping.
- Runnable syntax reference block.
- **Interactive Drill:** 3–5 concrete Python coding tasks in one starter file verified by local assertion tests (`Run Drill` -> instant per-task pass/fail).
- **XP:** +40 XP per completed lesson (400 XP total for Act 0).

Ordered Lessons:
1. **Pythonic Core & Slicing** — negative indexing, slice steps `[::-1]`, tuple unpacking, `enumerate`, `zip`, truthiness, `//` vs `/`, `float('inf')`.
2. **Comprehensions & Iteration** — list/dict/set comprehensions, generator expressions (`any`, `all`, `sum`), avoiding `[[0]*n]*m` shallow-copy trap.
3. **Strings, Chars & ASCII** — immutability, `"".join()`, `ord()`/`chr()`, `isalnum()`, frequency arrays `[0]*26`, string building in O(n).
4. **Hash Maps & Sets (`collections`)** — `dict.get()`, `setdefault()`, `defaultdict(list/int)`, `Counter`, set ops (`|`, `&`, `-`), tuple keys for hashing.
5. **Stacks & Queues (`deque`)** — `list` as O(1) stack, `collections.deque` for O(1) BFS `popleft()`, monotonic stack idiom.
6. **Heaps & Priority Queues (`heapq`)** — min-heap (`heappush`, `heappop`, `heapify`), max-heap via negation, tuple tie-breaking `(priority, tie, item)`.
7. **Sorting & Binary Search (`bisect`)** — `sort(key=lambda...)`, `sorted()`, multi-key tuple sorting, `bisect_left` / `bisect_right`.
8. **Classes, References & Nodes** — `class ListNode`, `class TreeNode`, mutable default argument trap, object identity (`is` vs `==`), `nonlocal`.
9. **Recursion, Memoization & Limits** — `sys.setrecursionlimit`, `@functools.lru_cache(None)`, DFS helper closures, backtracking push/pop pattern.
10. **Big-O & Python Stdlib Costs** — O(1) vs O(n) hidden traps (`x in list` vs `x in set`, `list.pop(0)` vs `deque.popleft()`, string `+=` in loops, `copy()`).

### 6.2 Acts 1–18 — Complete NeetCode 150 in Official Order

Prerequisite DAG & exact problem counts (150 total):

| Act | Category | Count | Prerequisites | Sprint Day |
|-----|----------|------:|---------------|------------|
| 0 | Python Forge | 10 lessons | None | Day 1 |
| 1 | Arrays & Hashing | 9 | Act 0 | Day 1 |
| 2 | Two Pointers | 5 | Act 1 | Day 1 |
| 3 | Stack | 7 | Act 1 | Day 1–2 |
| 4 | Binary Search | 7 | Act 2 | Day 2 |
| 5 | Sliding Window | 6 | Act 2 | Day 2 |
| 6 | Linked List | 11 | Act 2 | Day 2–3 |
| 7 | Trees | 15 | Act 4, Act 6 | Day 3 |
| 8 | Tries | 3 | Act 7 | Day 4 |
| 9 | Heap / Priority Queue | 7 | Act 7 | Day 4 |
| 10 | Backtracking | 9 | Act 7 | Day 4 |
| 11 | Graphs | 13 | Act 10 | Day 5 |
| 12 | Advanced Graphs | 6 | Act 9, Act 11 | Day 5 |
| 13 | 1-D Dynamic Programming | 12 | Act 10 | Day 5–6 |
| 14 | 2-D Dynamic Programming | 11 | Act 11, Act 13 | Day 6 |
| 15 | Greedy | 8 | Act 9 | Day 6 |
| 16 | Intervals | 6 | Act 9 | Day 7 |
| 17 | Math & Geometry | 8 | Act 11 | Day 7 |
| 18 | Bit Manipulation | 7 | Act 13 | Day 7 |

*(Exact 150 canonical NeetCode 150 problem list preserved in exact NeetCode order inside `curriculum/problems/act01..act18`.)*

### 6.3 Pattern Briefing Anatomy (Per Act)

Every Act opens with a structured Pattern Briefing containing:
1. **Core Mental Model** — concise 2–3 sentence structural intuition + ASCII/diagrammatic sketch where helpful.
2. **Trigger Signals** — concrete "When problem states X -> reach for Y" bullet table.
3. **Reusable Python Template** — copyable idiomatic Python 3.11 skeleton with inline comments marking the invariant.
4. **Complexity Cheat Sheet** — standard time/space bounds and edge cases.
5. **Classic Traps** — 3–4 bug patterns learners repeatedly hit in this category.

### 6.4 Per-Problem Schema

Each of the 150 problems defines:
- `id` (1–150), `slug`, `title`, `act_slug`, `order`, `difficulty` (`Easy` | `Medium` | `Hard`), `pattern_tags: list[str]`
- `statement`: clear Markdown problem description (authored cleanly in our own concise technical voice—no scraped HTML clutter)
- `examples`: 2–3 structured input/output/explanation blocks
- `constraints`: concise bullet list
- `starter_code`: valid Python 3.11 signature (`class Solution:` or stateful class) with `ListNode`/`TreeNode`/`Node` doc comments when used
- `runner_type`: one of:
  - `"function"` — standard `Solution().<method>(*args)`
  - `"in_place"` — mutates specified arg index in-place and validates mutated value
  - `"linked_list"` — builds `ListNode` (with optional cycle/intersection), serializes returned `ListNode` back to Python list
  - `"tree"` — builds `TreeNode` from LeetCode level-order list (supporting `None`), serializes returned `TreeNode` or compares value
  - `"graph"` — builds adjacency `Node` graph, deep-clone structural + reference-disjointness verifier
  - `"random_list"` — builds `Node(val, next, random)`, verifies deep copy + pointer topology
  - `"design_class"` — executes method call sequence `(["LRUCache", "put", "get"], [[2], [1,1], [1]])` and compares output list
  - `"custom_validator"` — problem-specific Python validator function (e.g., `Codec` round-trip serialize/deserialize, `encode_decode_strings` round-trip, `findOrder` topological validity check, `reconstructItinerary`, `wordLadder` length, etc.)
- `comparison_mode`: `"exact"` | `"unordered_list"` | `"unordered_nested"` | `"float_tol"`
- `visible_tests`: 2–3 fast tests run on **Run**
- `hidden_tests`: 5–10 edge-case tests run on **Submit** (empty/single element, duplicates, negatives, boundary sizes, cycles/skewed trees), plus optional lightweight programmatic `stress_test` generators on Big-O-sensitive problems (calibrated so optimal solutions finish in `< 150ms` while naive O(n²)/exponential brute force exceeds the 4s timeout — *Our Call*).
- `hints`: 3 progressive tiers (Tier 1: Pattern Nudge, Tier 2: Key Insight / Data Structure, Tier 3: Step-by-Step Algorithm)
- `solution`: `{ code: str, time_complexity: str, space_complexity: str, explanation: str }`

---

## 7. Python Execution Engine (`backend/runner.py`)

### Execution Flow
1. Receives `{ slug, code, mode: "run" | "submit" | "custom", custom_input?: str }`.
2. Writes a temporary Python driver file in a per-run temp directory importing `harness_runtime.py` + user code + selected test suite serialized as JSON.
3. Spawns `subprocess.run([sys.executable, "-I", driver_path], capture_output=True, text=True, timeout=timeout_s, env={..., "PYTHONIOENCODING": "utf-8"})`.
4. Driver executes each test case individually inside `try/except`:
   - Redirects `sys.stdout` per test case to capture user `print()` debugging output.
   - Measures wall time (`time.perf_counter_ns()`) and peak memory (`tracemalloc`).
   - Deep-copies inputs before execution so user mutations don't corrupt test display or subsequent checks.
   - Formats exceptions cleanly, filtering internal harness frames and reporting the user's exact line number.
5. Returns structured JSON:
   - `status`: `"accepted"` | `"wrong_answer"` | `"runtime_error"` | `"timeout"` | `"syntax_error"`
   - `passed_count`, `total_count`, `total_runtime_ms`, `peak_memory_kb`
   - `results[]`: `{ index, name, passed, input_display, expected_display, actual_display, stdout, error, runtime_ms }`
   - On `"submit"` + `"accepted"`: invokes `gamification.py` to award XP, update streaks/sprint quota, check Act unlocks, and return a `reward` payload (`xp_gained`, `leveled_up`, `new_level`, `new_rank`, `unlocked_acts[]`).

### Custom Input Mode
User can paste raw JSON argument list (matching the visible test input shape) and click **Run Custom**; runner executes user code on that input and displays return value + `stdout` + runtime + any traceback.

---

## 8. RPG Gamification, Boss Recall & 7-Day Sprint Engine

### 8.1 Unlock DAG & Free Roam
- **Strict Mode (Default):**
  - Act 0 (Python Forge) starts unlocked.
  - Completing all 10 Act 0 lessons unlocks Act 1 (Arrays & Hashing).
  - Acts 2–18 unlock once every prerequisite Act in the DAG has **>= 60% of its problems solved** (rounded up, minimum 1).
  - An Act's **Boss Recall** unlocks once **>= 60% of that Act's problems are solved**.
- **Free Roam Toggle:** Single switch in the Telemetry Bar unlocks all Acts and lessons for direct navigation immediately. XP, mastery, Boss Recall, and 7-day tracking stay fully active.

### 8.2 XP, Penalties, Streaks & Ranks
- **Base XP:**
  - Python Forge Lesson: `40 XP`
  - Easy Problem: `50 XP`
  - Medium Problem: `100 XP`
  - Hard Problem: `175 XP`
  - Boss Recall Clear: `150 XP`
- **Bonuses:**
  - First-Submit Clean Solve (0 failed submits, 0 hints, no solution peek): `+15 XP`
  - Daily Sprint Streak Multiplier: `+10%` per consecutive active day (capped at `+50%` on Day 6–7).
- **Penalties (applied on first solve of a problem):**
  - Hint Tier 1: `0%` penalty
  - Hint Tier 2: `-10%`
  - Hint Tier 3: `-20%`
  - Viewing Solution before first solve: `-50%` (requires explicit inline confirmation showing exact XP tradeoff).
  - Re-solving cleanly during Boss Recall restores a "Clean Mastery" flag.
- **Level Curve (Levels 1–25):** `xp_for_level(L) = int(120 * (L - 1) ** 1.45)`. Completing Act 0 + 150 problems + 18 Bosses yields ~18,000–21,000 XP -> Level 25 (`Pattern Architect`).
- **Ranks:**
  - Lvl 1–3: `Syntax Initiate`
  - Lvl 4–6: `Hash Cartographer`
  - Lvl 7–9: `Pointer Specialist`
  - Lvl 10–12: `Window Architect`
  - Lvl 13–15: `Tree Surveyor`
  - Lvl 16–18: `Graph Navigator`
  - Lvl 19–21: `DP Strategist`
  - Lvl 22–24: `Algorithmic Tactician`
  - Lvl 25+: `Pattern Architect`

### 8.3 Boss Recall System (Pattern Hardcoding) *(Session & Spaced-Repetition Rules: Our Call)*
Each of the 18 Acts has a dedicated Boss Recall encounter:
- **Stage 1 — Pattern Recognition (3 Questions, 90s timer):** 3 handcrafted scenario questions per Act (54 total across Acts 1–18, randomized option order). User identifies the winning pattern + optimal time complexity. Must score >= 2/3.
- **Stage 2 — Cold Re-Solve (15 min timer):** Picks one problem from that Act—prioritizing solved problems with `clean_mastery = 0` (previously hinted or peeked), else a random solved problem, else (in Free Roam with 0 solved) a random Act problem—loads a blank starter template with hints & solution locked, and requires passing the full Submit suite.
- **Retry & Timer Semantics:** Timers run client-side with attempt timestamps logged in SQLite; reloading resumes the active cold problem without resetting passed Stage 1. Failing Stage 2 lets the user retry Stage 2 directly (new problem if available) without repeating Stage 1.
- **Spaced-Repetition & Rewards:** First clear awards **Act Gold Mastery**, `+150 XP`, sets `clean_mastery = 1` on the re-solved problem, and schedules `boss_progress.next_review_at = +2 days`. Due Act Boss Recalls appear in the Sprint Rail; clearing a due review awards `+40 XP` (once per due cycle) and extends the interval (`+4 days`, then `+7 days`).

### 8.4 7-Day Sprint Tracker & Settings *(Rolling Queue & Reset Scope: Our Call)*
- Starts automatically on Day 1 when the user completes their first drill/problem (or via "Start 7-Day Sprint" button).
- **Rolling Daily Queue:** "Today's Mission Checklist" pulls the next `quota` unsolved items in canonical order (Act 0 -> Acts 1–18), with `quota = ceil(remaining_items / remaining_days)` (23/day on Day 1, dynamically rebalancing if ahead or behind so locked Acts never block the list and early finishers keep rolling).
- **Day 8+ Behavior:** If items remain past Day 7, the badge transitions cleanly to `Overtime · Day X` with remaining count and uninterrupted progress.
- **Settings Popover** (gear icon in Telemetry Bar, backed by `/api/settings`):
  - Toggle `Free Roam`
  - Adjust Monaco editor font size (`13px`–`18px`)
  - **Reset Sprint Timer Only** (resets `sprint_start_date` to today, keeps XP/solved progress)
  - **Full Progress Reset** (requires explicit confirmation input; wipes all progress tables cleanly)

---

## 9. Persistence (`data/progress.db` — SQLite)

Tables:
- `profile` (`id=1`, `xp`, `level`, `streak_days`, `last_active_date`, `sprint_start_date`, `free_roam`, `editor_font_size`)
- `forge_progress` (`slug PK`, `completed`, `xp_earned`, `code_draft`, `completed_at`)
- `problem_progress` (`slug PK`, `status` [`unstarted`|`attempted`|`solved`], `attempts`, `hints_revealed` [0..3], `solution_peeked`, `clean_mastery` [0|1], `xp_earned`, `best_runtime_ms`, `code_draft`, `notes_md`, `solved_at`)
- `submissions` (`id PK`, `problem_slug`, `status`, `passed_count`, `total_count`, `runtime_ms`, `peak_memory_kb`, `code`, `created_at`)
- `boss_progress` (`act_slug PK`, `passed`, `stage1_passed`, `best_quiz_score`, `active_cold_problem_slug`, `attempts`, `review_count`, `passed_at`, `next_review_at`)
- `daily_activity` (`date PK`, `lessons_completed`, `problems_solved`, `bosses_cleared`, `xp_earned`)

---

## 10. Visual Design & Interaction Specification (Drafting Monograph)

### Palette & Typography
- **Paper Ground:** `#F6F5F0` (low-glare warm drafting paper)
- **Structural Rail / Sidebar:** `#EAE8E0` (cool stone)
- **Elevated Sheet / Editor Surface:** `#FCFBF8`
- **Hairline Borders:** `#D6D3C9` (1px crisp rules, never heavy drop shadows)
- **Ink:** `#181A1F` (primary), `#4E535E` (secondary), `#767B86` (muted/captions)
- **Semantic Accents:**
  - Primary Action / Active Route: Drafting Cobalt `#1D4ED8` (hover `#1E40AF`, tint `#DBEAFE`)
  - Pattern Trigger / XP / Mastery: Burnt Ochre `#B45309` (tint `#FEF3C7`)
  - Test Pass / Solved: Botanical Green `#15803D` (tint `#DCFCE7`)
  - Test Fail / Error / Timeout: Vermilion `#DC2626` (tint `#FEE2E2`)
- **Typography:**
  - UI & Theory Prose: `Public Sans` (fallback: system geometric sans `-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`), fixed rem scale, 65–72ch max measure for theory/problem statements.
  - Code, Big-O, Telemetry Numerals: `JetBrains Mono` (fallback: `Cascadia Code, Consolas, monospace`) with `font-variant-numeric: tabular-nums`.
- **Monaco Editor Theme:** Custom registered `drafting-monograph` light theme using `#FCFBF8` background, `#181A1F` text, cobalt keywords, ochre strings/decorators, botanical comments, vermilion errors, subtle `#EAE8E0` active line highlight.

### Core Views & Flows
1. **Persistent Telemetry Header & Settings Popover (52px):**
   - Left: Brand wordmark (`CODEX FORGE`) + breadcrumb (`Campaign / Act 3: Stack / Daily Temperatures`).
   - Center-Right: Level badge + inline XP progress meter, `Day X/7` sprint quota pill (`14/23 today`), Streak counter.
   - Far-Right: `Free Roam` switch, `Ctrl+K` Quick Jump trigger, and Settings popover (editor font size, Reset Sprint Timer, Full Progress Reset).
2. **Campaign Schematic (Home `/`):**
   - **Main Area (72%):** Interactive **Orthogonal Schematic Skill Tree** (SVG connectors with right-angle elbows + HTML node sheets positioned on a clean topological grid). Each node displays Act title, solved/total count (e.g. `4/9`), tactile horizontal progress pips (one pip per problem, colored by solve state), lock/active/gold-mastered status, and Boss Crown indicator. Clicking a node navigates to the Act Hub (or Python Forge).
   - **Docked Sprint Rail (28%):** Primary cobalt CTA `"Continue Sprint -> [Next Item]"`, Today's Day X/7 Mission Checklist, Due Boss Recalls list, and compact Mastery Summary (Easy/Medium/Hard totals).
3. **Act Hub (`/act/:slug`):**
   - Two-column or tabbed layout with **Pattern Briefing** prominently readable (Mental Model, Trigger Table, Copyable Python Template, Complexity Table, Classic Traps) + **Ordered Problem List** (exact canonical order, status indicator, difficulty tag, pattern tag, best runtime, XP) + **Boss Recall Card** (unlocks at 60% solved; launches Boss Arena).
4. **Python Forge Lesson (`/forge/:slug`):**
   - Split pane: Left shows Fast-Track Lesson monograph ("Coming from C++/Java/JS", syntax cheat sheet, drill checklist); Right shows Monaco Editor + `Run Drill` (`Ctrl+Enter`) + per-assertion pass/fail checklist + Next Lesson button on pass.
5. **IDE Workspace (`/problem/:slug`):**
   - Resizable horizontal split pane (default 44% / 56%).
   - **Left Pane Tabs:** `Brief` (statement, examples, constraints, 3-tier progressive hints with XP cost disclosure), `Pattern` (in-place access to current Act's Pattern Briefing & Python template without losing editor state), `Solution` (inline XP-penalty gate before first solve; clean Python + complexity + walkthrough), `Notes` (auto-saved personal Markdown notes).
   - **Right Pane:** Toolbar (`Run` `Ctrl+Enter`, `Submit` `Ctrl+Shift+Enter`, `Reset`, prev/next problem arrows) + Monaco Editor (debounced auto-save draft to SQLite) + Resizable Bottom Console (`Test Results` with per-case tabs, Input/Expected/Actual/Stdout diff, ms/KB telemetry + `Custom Input` tab).
   - On first Accepted submit: subtle inline celebration banner in the console showing XP breakdown (`+100 Base + 15 Clean Bonus`), level-up notice if triggered, and `"Next Problem ->"` CTA (no blocking modal!).
6. **Boss Recall Arena (`/boss/:actSlug`):**
   - Stage 1 (3 timed Pattern Recognition multiple-choice cards with immediate explanation) -> Stage 2 (15-min cold Monaco re-solve of a solved Act problem, no hints/solution) -> Boss Result screen awarding Gold Mastery & XP.

---

## 11. What's Left to the Builder

- Exact SVG coordinates and responsive zoom/pan behavior for the 19-node Orthogonal Schematic Skill Tree (must remain legible without overlapping at 1280px–1920px desktop widths and collapse cleanly on narrower viewports).
- Packaging local `Public Sans` / `JetBrains Mono` `@fontsource` npm packages (or bundled woff2) + local `monaco-editor` Vite worker setup so zero external CDN requests occur at runtime.
- Authoring full test coverage and validating all 150 reference solutions against their own `visible_tests` + `hidden_tests` via an automated verification script (`scripts/verify_curriculum.py`) so every single one of the 150 problems is provably solvable and bug-free before handoff!
- Exact SQLite migration/seed bootstrap and FastAPI route error shapes.
