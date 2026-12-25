# Codex Forge — Local Python DSA Sprint IDE

A 100% local, offline-first Data Structures & Algorithms practice IDE built for an intensive **7-day sprint** through Python fundamentals and the complete **NeetCode 150** in canonical pattern order.

## What's Inside

- **Act 0 — Python Forge (15 Interactive Lessons & Runnable Drills)**
  - **Lessons 1–5 (Beginner Python):** Variables & types, `if`/`elif`/`else` control flow, `for`/`while`/`range` loops, functions & return values, core containers (`list`, `tuple`, `dict`, `set`).
  - **Lessons 6–15 (Python DSA Toolkit):** Slicing & floor division, comprehensions, strings & ASCII tricks, `defaultdict`/`Counter`, `collections.deque`, `heapq`, sorting & `bisect`, classes & node references, recursion & `@lru_cache`, and Big-O stdlib costs.
- **Acts 1–18 — Complete NeetCode 150 (150 Verified Problems)**
  - Ordered along the official prerequisite DAG from **Arrays & Hashing** through **Bit Manipulation**.
  - Every Act opens with a **Pattern Briefing** (mental model, trigger signals, reusable Python template, complexity cheat sheet, and classic traps).
  - Every problem includes a clear statement, examples, constraints, starter template, visible + hidden edge-case tests, programmatic Big-O stress tests on scaling-sensitive problems, 3 progressive hints, and an optimal Python 3.11 solution with complexity walkthrough.
- **Real Local Python Execution**
  - Executes code against your local Python 3.11 in isolated `python -I` subprocesses with wall-clock timeouts, `tracemalloc` peak memory stats, per-test stdout capture, deep-copied input isolation, and custom JSON input testing.
  - Supports standard functions, in-place mutations, linked lists (including cycles), binary trees, graph deep-clones, random-pointer lists, stateful design classes (`LRUCache`, `MinStack`, `Trie`, `Twitter`, `MedianFinder`, etc.), and custom round-trip/topological validators.
- **RPG Progression, Boss Recall & 7-Day Sprint Engine**
  - Dependency-gated campaign (`>= 60%` prerequisite mastery to unlock downstream Acts) plus a **Free Roam** toggle in the header.
  - XP scaled by difficulty (`Easy` 50 / `Medium` 100 / `Hard` 175 / `Forge` 40 / `Boss` 150), clean-solve bonus, streak multiplier (up to +50%), progressive hint & solution-peek XP tradeoffs, and 25 levels across 9 ranks.
  - **Boss Recall Arena:** Timed 2-stage mastery check per Act (Stage 1: 3-question Pattern Recognition quiz; Stage 2: 15-minute unassisted Cold Re-Solve prioritizing previously hinted/peeked problems) with spaced-repetition scheduling (`+2d -> +4d -> +7d`).
  - **7-Day Rolling Sprint Tracker:** Dynamically rebalances your daily mission quota (`ceil(remaining / days_left)`) and highlights your next unsolved item.
- **Native Dark Drafting Studio UI**
  - Low-glare obsidian/graphite workspace (`#0F1115` / `#15181E` / `#191D24`), interactive **Orthogonal Schematic Skill Tree**, locally bundled **Monaco Editor** (`drafting-monograph` dark theme), self-hosted `Public Sans` and `JetBrains Mono` fonts, zero external CDN requests, and local SQLite persistence (`data/progress.db`).

## Curriculum Map

| Act | Topic | Units | Prerequisites |
|----:|-------|------:|---------------|
| 0 | Python Forge | 15 lessons | None |
| 1 | Arrays & Hashing | 9 | Act 0 |
| 2 | Two Pointers | 5 | Act 1 |
| 3 | Stack | 7 | Act 1 |
| 4 | Binary Search | 7 | Act 2 |
| 5 | Sliding Window | 6 | Act 2 |
| 6 | Linked List | 11 | Act 2 |
| 7 | Trees | 15 | Act 4, Act 6 |
| 8 | Tries | 3 | Act 7 |
| 9 | Heap / Priority Queue | 7 | Act 7 |
| 10 | Backtracking | 9 | Act 7 |
| 11 | Graphs | 13 | Act 10 |
| 12 | Advanced Graphs | 6 | Act 9, Act 11 |
| 13 | 1-D Dynamic Programming | 12 | Act 10 |
| 14 | 2-D Dynamic Programming | 11 | Act 11, Act 13 |
| 15 | Greedy | 8 | Act 9 |
| 16 | Intervals | 6 | Act 9 |
| 17 | Math & Geometry | 8 | Act 11 |
| 18 | Bit Manipulation | 7 | Act 13 |

## Prerequisites

- **Python 3.11+**
- **Node.js 20+** and **npm** (only needed once to build the offline frontend bundle)

## Quick Start

### 1. Set up Python environment

```powershell
python -m venv .venv
.venv\Scripts\pip.exe install -r requirements.txt
```

### 2. Build the offline frontend bundle (one-time)

```powershell
npm install --prefix frontend
npm --prefix frontend run build
```

### 3. Launch Codex Forge

```powershell
.venv\Scripts\python.exe run.py
```

The launcher initializes `data/progress.db`, starts the local server on `http://127.0.0.1:8765`, and opens your browser automatically.

Optional flags:

```powershell
.venv\Scripts\python.exe run.py --port 8765 --no-browser
```

## Keyboard Shortcuts

- `Ctrl+K` — Open Quick Jump across all lessons, Acts, and 150 problems
- `Ctrl+Enter` — Run visible tests / Python Forge drill
- `Ctrl+Shift+Enter` — Submit full test suite / Boss Stage 2 Cold Re-Solve

## Verification & Testing

Run the full backend & API test suite (`85` tests):

```powershell
.venv\Scripts\pytest.exe tests/ -v
```

Verify all 15 Act 0 Forge lessons and all 150 NeetCode problems against their own test suites (`165/165`):

```powershell
.venv\Scripts\python.exe scripts/verify_curriculum.py --all
```

## Project Structure

```text
.
├── run.py                       # Single-command launcher (FastAPI + built SPA)
├── backend/
│   ├── db.py                    # SQLite WAL schema & persistence helpers
│   ├── models.py                # Pydantic request/response schemas
│   ├── runner.py                # Isolated Python 3.11 subprocess test runner
│   ├── harness_runtime.py       # TreeNode, ListNode, Graph/Random builders & comparators
│   ├── gamification.py          # XP, ranks, DAG unlocks, 7-day sprint, Boss Recall
│   ├── main.py                  # FastAPI app & static frontend serving
│   └── routes/                  # REST routes (campaign, forge, acts, problems, boss)
├── curriculum/
│   ├── forge_lessons.py         # Act 0: 15 Python Forge lessons & drills
│   ├── acts_meta.py             # Acts 1–18 metadata, Pattern Briefings & 54 Boss quiz items
│   ├── registry.py              # Curriculum loader & validator
│   └── problems/act01..act18.py # Complete NeetCode 150 problem banks
├── frontend/                    # React + TypeScript + Vite + offline Monaco Editor
├── scripts/verify_curriculum.py # End-to-end 165-item curriculum verifier
├── tests/                       # Pytest unit & integration suites
├── PRODUCT.md                   # Product scope & principles
└── DESIGN.md                    # Native Dark Drafting Monograph design system
```
