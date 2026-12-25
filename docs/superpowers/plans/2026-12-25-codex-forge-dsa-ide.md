# Codex Forge — NeetCode 150 Local DSA Sprint IDE Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a 100% local, offline-first Python DSA Sprint IDE ("Codex Forge") combining a 10-lesson fast-track Python Forge, all 18 NeetCode pattern monographs, all 150 NeetCode problems in canonical order with real local Python 3.11 test execution, Drafting Monograph UI with an orthogonal schematic skill tree, and an RPG + Boss Recall + 7-day sprint progression engine.

**Architecture:** Local Python 3.11 FastAPI backend (`backend/`) with isolated subprocess test execution and SQLite persistence (`data/progress.db`), modular Python curriculum registry (`curriculum/`) validated end-to-end against all 150 reference solutions, and a React + TypeScript + Vite + locally bundled Monaco Editor frontend (`frontend/`) served statically by FastAPI via a single `python run.py` launcher.

**Tech Stack:** Python 3.11.9, FastAPI, Uvicorn, Pydantic v2, SQLite3, Pytest, Node v24.22.1, React 19, TypeScript, Vite, `monaco-editor` (local bundle), `lucide-react`, `@fontsource/public-sans`, `@fontsource/jetbrains-mono`.

**Spec:** [2026-12-25-dsa-sprint-ide-design.md](file:///d:/PROJECTS/DSA/docs/superpowers/specs/2026-12-25-dsa-sprint-ide-design.md) | [PRODUCT.md](file:///d:/PROJECTS/DSA/PRODUCT.md) | [ide.md](file:///d:/PROJECTS/DSA/.impeccable/surfaces/ide.md)

## Global Constraints

- Runs 100% locally and offline on Windows with Python 3.11.9 and Node 24.22.1; zero external CDN requests (Monaco workers and fonts bundled locally).
- Single launch command `python run.py` initializes SQLite, ensures `frontend/dist` exists, serves API + UI on `http://127.0.0.1:8765`, and opens the browser.
- Every Act 0 lesson (10/10) and every NeetCode problem (150/150) must have real runnable tests and a reference Python 3.11 solution verified passing by `scripts/verify_curriculum.py`.
- Drafting Monograph visual system strictly enforced (`#F6F5F0` ground, `#EAE8E0` rail, `#FCFBF8` sheet/editor, `#D6D3C9` hairline border, `#181A1F` ink, `#1D4ED8` cobalt action, `#B45309` ochre pattern/XP, `#15803D` botanical pass, `#DC2626` vermilion fail); no emoji icons, no neon dark cyberpunk clichés, no blocking submit modals.
- Standard test runs execute in isolated `subprocess.run([sys.executable, "-I", ...])` with UTF-8 encoding, wall-clock timeout (default 5s, stress 4s), `tracemalloc` peak KB, and per-test stdout capture.

## Review Focus

1. **User code mutates inputs, prints huge stdout, or infinite-loops:** Runner deep-copies inputs per case, caps stdout cleanly (16KB/case) without corrupting JSON IPC, and returns structured `status="timeout"` on subprocess timeout (pinned in Task 2).
2. **Custom Input receives malformed JSON or wrong argument arity:** Runner returns recoverable `status="input_error"` with clear message instead of HTTP 500 (pinned in Task 2 & Task 8).
3. **Repeated Submit on an already-solved problem or double-submit:** XP, streak increments, and `daily_activity` counts remain strictly idempotent on repeat Accepted submits (pinned in Task 7 & Task 8).
4. **Reloading browser mid-problem or mid-Boss Stage 2:** Code drafts restore automatically from SQLite, and Boss Stage 2 resumes `active_cold_problem_slug` without resetting `stage1_passed` (pinned in Task 7, Task 8, Task 10).
5. **Offline Monaco workers & bundled fonts:** Vite production bundle serves zero external CDN URLs (`unpkg`, `googleapis`, `jsdelivr`) and renders Monaco Python highlighting + `Public Sans` / `JetBrains Mono` offline (pinned in Task 9).

---

### Task 1: Project Bootstrap, Python Environment & SQLite Persistence

**Files:**
- Create: `.gitignore`, `requirements.txt`
- Create: `backend/__init__.py`, `backend/db.py`, `backend/models.py`
- Test: `tests/test_db.py`

**Interfaces:**
- Consumes: None (foundation task).
- Produces:
  - `backend.db.init_db(db_path: Path | None = None) -> None`
  - `backend.db.get_connection(db_path: Path | None = None) -> sqlite3.Connection`
  - `backend.db.get_profile(conn) -> dict`, `update_profile(conn, **fields) -> dict`
  - `backend.db.get_all_forge_progress(conn) -> dict[str, dict]`, `upsert_forge_progress(conn, slug: str, **fields) -> dict`
  - `backend.db.get_all_problem_progress(conn) -> dict[str, dict]`, `get_problem_progress(conn, slug: str) -> dict`, `upsert_problem_progress(conn, slug: str, **fields) -> dict`
  - `backend.db.insert_submission(conn, record: dict) -> int`, `list_submissions(conn, slug: str, limit: int = 10) -> list[dict]`
  - `backend.db.get_all_boss_progress(conn) -> dict[str, dict]`, `get_boss_progress(conn, act_slug: str) -> dict`, `upsert_boss_progress(conn, act_slug: str, **fields) -> dict`
  - `backend.db.record_daily_activity(conn, day: str, lessons: int = 0, problems: int = 0, bosses: int = 0, xp: int = 0) -> dict`, `get_daily_activity(conn, day: str) -> dict`
  - `backend.db.reset_sprint_timer(conn, today: str) -> dict`, `reset_all_progress(conn) -> dict`
  - `backend.models`: Pydantic schemas for all API requests/responses (`ProfileOut`, `RunRequest`, `RunResponse`, `TestCaseResult`, `RewardOut`, `BossStartOut`, `BossQuizSubmitIn`, `SettingsPatchIn`, etc.).

- [ ] **Step 1: Initialize git repo, `.gitignore`, `requirements.txt`, and `.venv`**

Create `.gitignore` (ignoring `.venv/`, `node_modules/`, `frontend/dist/`, `data/*.db*`, `__pycache__/`, `.pytest_cache/`) and `requirements.txt` (`fastapi>=0.115`, `uvicorn>=0.32`, `pydantic>=2.9`, `pytest>=8.3`, `httpx>=0.27`). Create virtual environment `python -m venv .venv` and install requirements inside `.venv`.

- [ ] **Step 2: Write failing DB tests in `tests/test_db.py`**

```python
def test_init_db_creates_schema_and_default_profile(tmp_path):
    db_file = tmp_path / "test.db"
    init_db(db_file)
    with get_connection(db_file) as conn:
        profile = get_profile(conn)
        assert profile["xp"] == 0
        assert profile["level"] == 1
        assert profile["free_roam"] == 0
        assert profile["editor_font_size"] == 14

def test_reset_sprint_preserves_xp_and_reset_all_wipes_tables(tmp_path):
    db_file = tmp_path / "test.db"
    init_db(db_file)
    with get_connection(db_file) as conn:
        update_profile(conn, xp=500, level=4, sprint_start_date="2026-12-20")
        upsert_problem_progress(conn, "two-sum", status="solved", clean_mastery=1, xp_earned=50)
        reset_sprint_timer(conn, "2026-12-25")
        assert get_profile(conn)["xp"] == 500
        assert get_profile(conn)["sprint_start_date"] == "2026-12-25"
        assert get_problem_progress(conn, "two-sum")["status"] == "solved"

        reset_all_progress(conn)
        assert get_profile(conn)["xp"] == 0
        assert get_problem_progress(conn, "two-sum")["status"] == "unstarted"
```

- [ ] **Step 3: Run test to verify it fails**

Run: `.venv\Scripts\pytest.exe tests/test_db.py -v`
Expected: FAIL (`ModuleNotFoundError: No module named 'backend'`).

- [ ] **Step 4: Implement `backend/db.py` and `backend/models.py`**

Create exact 6 SQLite tables per Spec §9 (`profile`, `forge_progress`, `problem_progress` with `clean_mastery`, `submissions`, `boss_progress` with `stage1_passed`, `active_cold_problem_slug`, `review_count`, `next_review_at`, and `daily_activity`), WAL journal mode, row factory returning dicts, and clean Pydantic v2 models in `backend/models.py`.

- [ ] **Step 5: Run tests to verify pass and commit**

Run: `.venv\Scripts\pytest.exe tests/test_db.py -v`
Expected: PASS.
Commit: `git add .gitignore requirements.txt backend/__init__.py backend/db.py backend/models.py tests/test_db.py && git commit -m "bootstrap project and sqlite persistence layer"`

---

### Task 2: Local Subprocess Python Runner & Test Harness

**Files:**
- Create: `backend/harness_runtime.py`, `backend/runner.py`
- Test: `tests/test_runner.py`

**Interfaces:**
- Consumes: `backend.models.RunResponse`, `backend.models.TestCaseResult`.
- Produces:
  - `backend.harness_runtime`: `ListNode`, `TreeNode`, `Node` (graph), `RandomNode`, `build_linked_list`, `serialize_linked_list`, `build_tree`, `serialize_tree`, `build_graph`, `verify_graph_clone`, `build_random_list`, `verify_random_list_clone`, `compare_outputs(actual, expected, mode)`
  - `backend.runner.run_problem(problem: dict, user_code: str, mode: Literal["run", "submit", "custom"], custom_input: str | None = None) -> dict`
  - `backend.runner.run_forge_drill(lesson: dict, user_code: str) -> dict`

- [ ] **Step 1: Write failing runner tests in `tests/test_runner.py`**

Tests pinning:
- `test_function_runner_pass_fail_and_stdout_capture`
- `test_linked_list_tree_and_design_class_runners`
- `test_input_mutation_isolation_and_stdout_truncation` (Review Focus #1: user mutating input list doesn't corrupt displayed input; 100KB print output truncates cleanly at 16KB without breaking JSON)
- `test_infinite_loop_returns_timeout_status` (Review Focus #1: `while True: pass` returns `status == "timeout"` within timeout budget)
- `test_syntax_and_runtime_error_reports_user_line`
- `test_custom_input_malformed_json_returns_input_error` (Review Focus #2: `"[invalid"` returns `status == "input_error"`)
- `test_forge_drill_runner_evaluates_tasks`

- [ ] **Step 2: Run test to verify it fails**

Run: `.venv\Scripts\pytest.exe tests/test_runner.py -v`
Expected: FAIL.

- [ ] **Step 3: Implement `backend/harness_runtime.py` and `backend/runner.py`**

Implement isolated subprocess execution (`[sys.executable, "-I", driver_path]`), deep-copy per test case, `tracemalloc` peak memory tracking, `perf_counter_ns` timing, 16KB stdout cap per case, clean traceback frame filtering, all 8 `runner_type` modes (`function`, `in_place`, `linked_list`, `tree`, `graph`, `random_list`, `design_class`, `custom_validator`), stress-test generator evaluation hook, and Forge drill assertion executor.

- [ ] **Step 4: Run tests to verify pass and commit**

Run: `.venv\Scripts\pytest.exe tests/test_runner.py -v`
Expected: PASS.
Commit: `git add backend/harness_runtime.py backend/runner.py tests/test_runner.py && git commit -m "add isolated python subprocess runner and test harness"`

---

### Task 3: Curriculum Registry, Act 0 Python Forge & Acts 1–18 Pattern Briefings + Boss Quiz Bank

**Files:**
- Create: `curriculum/__init__.py`, `curriculum/forge_lessons.py`, `curriculum/acts_meta.py`, `curriculum/registry.py`, `scripts/verify_curriculum.py`
- Test: `tests/test_forge_and_meta.py`

**Interfaces:**
- Consumes: `backend.runner.run_forge_drill`, `backend.runner.run_problem`.
- Produces:
  - `curriculum.forge_lessons.FORGE_LESSONS: list[dict]` (10 ordered fast-track Python DSA lessons)
  - `curriculum.acts_meta.ACTS_META: list[dict]` (18 Acts in official NeetCode order with `slug`, `order`, `title`, `prerequisites`, `sprint_day`, `briefing: {mental_model, triggers, template, complexity_table, traps}`, `boss_quiz: list[dict]` with 3 questions per Act = 54 total)
  - `curriculum.registry.get_curriculum() -> CurriculumRegistry` with `forge_lessons`, `acts`, `problems`, `get_forge(slug)`, `get_act(slug)`, `get_problem(slug)`, `problems_for_act(act_slug)`, `ordered_all_units()`

- [ ] **Step 1: Write failing tests in `tests/test_forge_and_meta.py`**

Verify:
- Exactly 10 Forge lessons in order, each with `monograph`, `comparison_note`, `starter_code`, `solution_code`, `tests` (>=3 tasks), and every `solution_code` passes `run_forge_drill`.
- Exactly 18 Acts in canonical order with valid acyclic `prerequisites` DAG, complete non-empty `briefing` fields, and 3 Boss quiz questions per Act (54 total) with valid `correct_index`.

- [ ] **Step 2: Run test to verify it fails**

Run: `.venv\Scripts\pytest.exe tests/test_forge_and_meta.py -v`
Expected: FAIL.

- [ ] **Step 3: Author `curriculum/forge_lessons.py`, `curriculum/acts_meta.py`, `curriculum/registry.py`, and `scripts/verify_curriculum.py`**

Author all 10 high-craft fast-track Python Forge lessons, all 18 crisp Pattern Briefings + 54 Boss Recognition quiz items, the registry loader, and `scripts/verify_curriculum.py` CLI that runs every loaded problem's reference solution against both `visible_tests` and `hidden_tests` (+ stress generators) via `runner.py`.

- [ ] **Step 4: Run tests to verify pass and commit**

Run: `.venv\Scripts\pytest.exe tests/test_forge_and_meta.py -v`
Expected: PASS.
Commit: `git add curriculum/__init__.py curriculum/forge_lessons.py curriculum/acts_meta.py curriculum/registry.py scripts/verify_curriculum.py tests/test_forge_and_meta.py && git commit -m "add python forge lessons, 18 pattern briefings, boss quiz bank, and registry"`

---

### Task 4: NeetCode 150 Curriculum — Acts 1–6 (45 Problems)

**Files:**
- Create: `curriculum/problems/__init__.py`
- Create: `curriculum/problems/act01_arrays_hashing.py` (9)
- Create: `curriculum/problems/act02_two_pointers.py` (5)
- Create: `curriculum/problems/act03_stack.py` (7)
- Create: `curriculum/problems/act04_binary_search.py` (7)
- Create: `curriculum/problems/act05_sliding_window.py` (6)
- Create: `curriculum/problems/act06_linked_list.py` (11)

**Interfaces:**
- Consumes: `curriculum.registry` schema & `backend.runner` runner types.
- Produces: `PROBLEMS: list[dict]` in each module (exact canonical NeetCode problems #1–45, complete with statements, examples, constraints, starter code, visible + hidden + stress tests, 3 hints, optimal Python solutions, complexity walkthroughs).

- [ ] **Step 1: Author Acts 1–6 problem banks (45 problems)**

Follow canonical NeetCode order:
- Act 1 (9): Contains Duplicate, Valid Anagram, Two Sum, Group Anagrams, Top K Frequent Elements, Encode and Decode Strings, Product of Array Except Self, Valid Sudoku, Longest Consecutive Sequence.
- Act 2 (5): Valid Palindrome, Two Sum II, 3Sum, Container With Most Water, Trapping Rain Water.
- Act 3 (7): Valid Parentheses, Min Stack, Evaluate Reverse Polish Notation, Generate Parentheses, Daily Temperatures, Car Fleet, Largest Rectangle in Histogram.
- Act 4 (7): Binary Search, Search a 2D Matrix, Koko Eating Bananas, Find Minimum in Rotated Sorted Array, Search in Rotated Sorted Array, Time Based Key-Value Store, Median of Two Sorted Arrays.
- Act 5 (6): Best Time to Buy and Sell Stock, Longest Substring Without Repeating Characters, Longest Repeating Character Replacement, Permutation in String, Minimum Window Substring, Sliding Window Maximum.
- Act 6 (11): Reverse Linked List, Merge Two Sorted Lists, Linked List Cycle, Reorder List, Remove Nth Node From End of List, Copy List with Random Pointer, Add Two Numbers, Find the Duplicate Number, LRU Cache, Merge K Sorted Lists, Reverse Nodes in K-Group.

- [ ] **Step 2: Verify all 45 problems against their own test suites**

Run: `.venv\Scripts\python.exe scripts/verify_curriculum.py --acts 1-6`
Expected: `45/45 problems PASSED` with 0 failures and every optimal solution completing within budget.

- [ ] **Step 3: Commit**

Commit: `git add curriculum/problems/ && git commit -m "add neetcode acts 1-6 problem banks (45 verified problems)"`

---

### Task 5: NeetCode 150 Curriculum — Acts 7–12 (53 Problems)

**Files:**
- Create: `curriculum/problems/act07_trees.py` (15)
- Create: `curriculum/problems/act08_tries.py` (3)
- Create: `curriculum/problems/act09_heap.py` (7)
- Create: `curriculum/problems/act10_backtracking.py` (9)
- Create: `curriculum/problems/act11_graphs.py` (13)
- Create: `curriculum/problems/act12_advanced_graphs.py` (6)

**Interfaces:**
- Consumes: `curriculum.registry` schema & `backend.runner` (`tree`, `graph`, `design_class`, `custom_validator`).
- Produces: `PROBLEMS: list[dict]` in each module (canonical NeetCode problems #46–98).

- [ ] **Step 1: Author Acts 7–12 problem banks (53 problems)**

Canonical NeetCode order:
- Act 7 (15): Invert Binary Tree, Maximum Depth of Binary Tree, Diameter of Binary Tree, Balanced Binary Tree, Same Tree, Subtree of Another Tree, Lowest Common Ancestor of a BST, Binary Tree Level Order Traversal, Binary Tree Right Side View, Count Good Nodes in Binary Tree, Validate Binary Search Tree, Kth Smallest Element in a BST, Construct Binary Tree from Preorder and Inorder Traversal, Binary Tree Maximum Path Sum, Serialize and Deserialize Binary Tree.
- Act 8 (3): Implement Trie (Prefix Tree), Design Add and Search Words Data Structure, Word Search II.
- Act 9 (7): Kth Largest Element in a Stream, Last Stone Weight, K Closest Points to Origin, Kth Largest Element in an Array, Task Scheduler, Design Twitter, Find Median from Data Stream.
- Act 10 (9): Subsets, Combination Sum, Combination Sum II, Permutations, Subsets II, Word Search, Palindrome Partitioning, Letter Combinations of a Phone Number, N-Queens.
- Act 11 (13): Number of Islands, Max Area of Island, Clone Graph, Walls and Gates, Rotting Oranges, Pacific Atlantic Water Flow, Surrounded Regions, Course Schedule, Course Schedule II, Graph Valid Tree, Number of Connected Components in an Undirected Graph, Redundant Connection, Word Ladder.
- Act 12 (6): Network Delay Time, Reconstruct Itinerary, Min Cost to Connect All Points, Swim in Rising Water, Alien Dictionary, Cheapest Flights Within K Stops.

- [ ] **Step 2: Verify all 53 problems against their own test suites**

Run: `.venv\Scripts\python.exe scripts/verify_curriculum.py --acts 7-12`
Expected: `53/53 problems PASSED`.

- [ ] **Step 3: Commit**

Commit: `git add curriculum/problems/ && git commit -m "add neetcode acts 7-12 problem banks (53 verified problems)"`

---

### Task 6: NeetCode 150 Curriculum — Acts 13–18 (52 Problems) & Full 150 Verification

**Files:**
- Create: `curriculum/problems/act13_dp_1d.py` (12)
- Create: `curriculum/problems/act14_dp_2d.py` (11)
- Create: `curriculum/problems/act15_greedy.py` (8)
- Create: `curriculum/problems/act16_intervals.py` (6)
- Create: `curriculum/problems/act17_math_geometry.py` (8)
- Create: `curriculum/problems/act18_bit_manipulation.py` (7)

**Interfaces:**
- Consumes: `curriculum.registry` schema & `backend.runner`.
- Produces: Complete 150-problem NeetCode registry verified 150/150 passing.

- [ ] **Step 1: Author Acts 13–18 problem banks (52 problems)**

Canonical NeetCode order:
- Act 13 (12): Climbing Stairs, Min Cost Climbing Stairs, House Robber, House Robber II, Longest Palindromic Substring, Palindromic Substrings, Decode Ways, Coin Change, Maximum Product Subarray, Word Break, Longest Increasing Subsequence, Partition Equal Subset Sum.
- Act 14 (11): Unique Paths, Longest Common Subsequence, Best Time to Buy and Sell Stock with Cooldown, Coin Change II, Target Sum, Interleaving String, Longest Increasing Path in a Matrix, Distinct Subsequences, Edit Distance, Burst Balloons, Regular Expression Matching.
- Act 15 (8): Maximum Subarray, Jump Game, Jump Game II, Gas Station, Hand of Straights, Merge Triplets to Form Target Triplet, Partition Labels, Valid Parenthesis String.
- Act 16 (6): Insert Interval, Merge Intervals, Non-overlapping Intervals, Meeting Rooms, Meeting Rooms II, Minimum Interval to Include Each Query.
- Act 17 (8): Rotate Image, Spiral Matrix, Set Matrix Zeroes, Happy Number, Plus One, Pow(x, n), Multiply Strings, Detect Squares.
- Act 18 (7): Single Number, Number of 1 Bits, Counting Bits, Reverse Bits, Missing Number, Sum of Two Integers, Reverse Integer.

- [ ] **Step 2: Run full curriculum verification (10 Forge + 150 NeetCode)**

Run: `.venv\Scripts\python.exe scripts/verify_curriculum.py --all`
Expected: `10/10 Forge lessons PASSED` and `150/150 NeetCode problems PASSED` with zero duplicate IDs/slugs.

- [ ] **Step 3: Commit**

Commit: `git add curriculum/problems/ && git commit -m "add neetcode acts 13-18 problem banks and verify all 150 problems"`

---

### Task 7: RPG Gamification, Boss Recall & 7-Day Sprint Engine

**Files:**
- Create: `backend/gamification.py`
- Test: `tests/test_gamification.py`

**Interfaces:**
- Consumes: `backend.db.*`, `curriculum.registry.get_curriculum`.
- Produces:
  - `xp_for_level(level: int) -> int`, `level_and_rank_for_xp(xp: int) -> dict`
  - `calculate_problem_xp(difficulty: str, hints_revealed: int, solution_peeked: bool, attempts_before_solve: int, streak_days: int) -> tuple[int, dict]`
  - `compute_campaign_state(conn, registry, today: str) -> dict` (unlock states per Act, mastery pips, profile level/rank, sprint telemetry, rolling today's mission queue, due Boss Recalls)
  - `award_forge_completion(conn, registry, slug: str, today: str) -> dict` (idempotent)
  - `award_problem_solve(conn, registry, slug: str, runtime_ms: float, today: str) -> dict` (idempotent on repeat solves)
  - `start_boss_session(conn, registry, act_slug: str) -> dict`, `grade_boss_quiz(conn, registry, act_slug: str, answers: list[int]) -> dict`, `complete_boss_cold_solve(conn, registry, act_slug: str, passed: bool, today: str) -> dict`

- [ ] **Step 1: Write failing gamification tests in `tests/test_gamification.py`**

Tests pinning:
- `test_xp_penalties_clean_bonus_and_streak_multiplier`
- `test_repeat_problem_solve_is_strictly_idempotent` (Review Focus #3: second Accepted submit awards 0 XP and doesn't double-count `daily_activity`)
- `test_dag_unlocks_at_60_percent_and_free_roam_override`
- `test_rolling_7day_sprint_quota_and_day8_overtime`
- `test_boss_recall_prioritizes_unclean_problems_resumes_stage2_and_schedules_reviews` (Review Focus #4: Stage 1 persists across reload; Stage 2 prioritizes `clean_mastery == 0`; Free Roam 0-solved falls back safely; due review awards `+40 XP` and bumps interval `+2d -> +4d -> +7d`)

- [ ] **Step 2: Run test to verify it fails**

Run: `.venv\Scripts\pytest.exe tests/test_gamification.py -v`
Expected: FAIL.

- [ ] **Step 3: Implement `backend/gamification.py`**

Implement all formulas, rank table, DAG evaluator, rolling sprint planner, Boss Recall state machine, and idempotent reward transactions matching Spec §8.

- [ ] **Step 4: Run tests to verify pass and commit**

Run: `.venv\Scripts\pytest.exe tests/test_gamification.py -v`
Expected: PASS.
Commit: `git add backend/gamification.py tests/test_gamification.py && git commit -m "add rpg gamification, boss recall state machine, and 7-day sprint engine"`

---

### Task 8: FastAPI REST API & Single-Command Launcher

**Files:**
- Create: `backend/routes/__init__.py`, `backend/routes/campaign.py`, `backend/routes/forge.py`, `backend/routes/acts.py`, `backend/routes/problems.py`, `backend/routes/boss.py`
- Create: `backend/main.py`, `run.py`
- Test: `tests/test_api.py`

**Interfaces:**
- Consumes: `backend.db`, `backend.models`, `backend.runner`, `backend.gamification`, `curriculum.registry`.
- Produces:
  - FastAPI app at `backend.main.app` mounting `/api/*` + SPA static fallback from `frontend/dist` when present.
  - Endpoints:
    - `GET /api/campaign`, `GET /api/sprint`, `POST /api/settings`, `POST /api/settings/reset-sprint`, `POST /api/settings/reset-all`
    - `GET /api/forge`, `GET /api/forge/{slug}`, `POST /api/forge/{slug}/draft`, `POST /api/forge/{slug}/run`
    - `GET /api/acts/{slug}`
    - `GET /api/problems/{slug}`, `POST /api/problems/{slug}/run`, `POST /api/problems/{slug}/submit`, `POST /api/problems/{slug}/hint`, `POST /api/problems/{slug}/solution`, `POST /api/problems/{slug}/draft`, `POST /api/problems/{slug}/notes`
    - `GET /api/boss/{act_slug}`, `POST /api/boss/{act_slug}/quiz`, `POST /api/boss/{act_slug}/submit-code`, `POST /api/boss/{act_slug}/retry-stage2`
  - Launcher `run.py` starting `uvicorn` on `127.0.0.1:8765` and opening browser.

- [ ] **Step 1: Write failing API integration tests in `tests/test_api.py`**

Exercise full HTTP flow with `TestClient`: campaign initial state (Act 0 unlocked, Act 1 locked), completing Forge drill, toggling Free Roam, running & submitting Two Sum (checking idempotent repeat submit — Review Focus #3), malformed custom input returning `200` with `status="input_error"` (Review Focus #2), saving/reloading code draft & notes, revealing hints & solution peek penalty, and completing Boss Recall Stage 1 + Stage 2 (including reload persistence — Review Focus #4).

- [ ] **Step 2: Run test to verify it fails**

Run: `.venv\Scripts\pytest.exe tests/test_api.py -v`
Expected: FAIL.

- [ ] **Step 3: Implement all route modules, `backend/main.py`, and `run.py`**

Wire lifespan DB init + curriculum validation, clean 404/400 error responses, SPA fallback routing for React Router client routes (`/act/*`, `/problem/*`, `/forge/*`, `/boss/*`), and `run.py`.

- [ ] **Step 4: Run full backend test suite and commit**

Run: `.venv\Scripts\pytest.exe tests/ -v`
Expected: All backend tests PASS.
Commit: `git add backend/routes/ backend/main.py run.py tests/test_api.py && git commit -m "add fastapi routes, spa static server, and single-command launcher"`

---

### Task 9: Frontend Shell, Drafting Monograph Tokens & Campaign Schematic

**Files:**
- Create: `frontend/package.json`, `frontend/tsconfig.json`, `frontend/vite.config.ts`, `frontend/index.html`
- Create: `frontend/src/main.tsx`, `frontend/src/App.tsx`, `frontend/src/styles/tokens.css`, `frontend/src/styles/global.css`
- Create: `frontend/src/api/client.ts`, `frontend/src/types/api.ts`, `frontend/src/lib/monaco.ts`
- Create: `frontend/src/components/TelemetryBar.tsx`, `frontend/src/components/SettingsPopover.tsx`, `frontend/src/components/QuickJumpModal.tsx`, `frontend/src/components/SchematicTree.tsx`, `frontend/src/components/SprintRail.tsx`
- Create: `frontend/src/pages/CampaignPage.tsx`

**Interfaces:**
- Consumes: `/api/campaign`, `/api/sprint`, `/api/settings*`.
- Produces:
  - Bundled offline Monaco setup (`src/lib/monaco.ts`) with custom `drafting-monograph` light theme and zero external CDN loader.
  - Reusable layout shell (`TelemetryBar`, `QuickJumpModal`, `SettingsPopover`), typed API client (`src/api/client.ts`), and interactive `CampaignPage` featuring the Orthogonal Schematic Skill Tree (`SchematicTree.tsx`) and `SprintRail.tsx`.

- [ ] **Step 1: Scaffold Vite React TS project and install offline packages**

Install `react`, `react-dom`, `react-router-dom`, `lucide-react`, `monaco-editor`, `@monaco-editor/react`, `@fontsource/public-sans`, `@fontsource/jetbrains-mono` + TypeScript/Vite dev dependencies. Configure `vite.config.ts` with API proxy to `127.0.0.1:8765` in dev and clean production bundle in `frontend/dist`.

- [ ] **Step 2: Implement Drafting Monograph design system & local Monaco loader**

Read `impeccable/reference/craft-floor.md` checklist; author `tokens.css` & `global.css` (custom scrollbars, selection, focus rings, tabular numerals, fixed rem scale, exact `#F6F5F0` / `#EAE8E0` / `#FCFBF8` / `#1D4ED8` / `#B45309` / `#15803D` / `#DC2626` tokens). Configure `loader.config({ monaco })` locally so Monaco never fetches from unpkg CDN (Review Focus #5).

- [ ] **Step 3: Implement `TelemetryBar`, `SettingsPopover`, `QuickJumpModal`, `SchematicTree`, `SprintRail`, and `CampaignPage`**

Build the Orthogonal Schematic Skill Tree (SVG right-angle bus connectors + crisp sheet nodes showing Act title, solved/total count, per-problem horizontal status pips, lock/active/gold-mastered states, Boss Crown) + right-docked Sprint Rail with primary cobalt `"Continue Sprint"` CTA, rolling mission list, and Due Boss Recalls.

- [ ] **Step 4: Build & verify zero TypeScript errors and zero CDN URLs**

Run: `cd frontend; npm run build` and inspect `frontend/dist` for external CDN links (`unpkg`, `googleapis`, `jsdelivr`).
Expected: Clean Vite build, 0 TS errors, 0 external CDN URLs.
Commit: `git add frontend/ && git commit -m "build drafting monograph shell, offline monaco config, and campaign schematic"`

---

### Task 10: Act Hub, Python Forge Workspace, Problem IDE, Boss Arena & Visual Finish Review

**Files:**
- Create: `frontend/src/components/PatternBriefing.tsx`, `frontend/src/components/CodeWorkspace.tsx`, `frontend/src/components/TestConsole.tsx`, `frontend/src/components/MarkdownView.tsx`
- Create: `frontend/src/pages/ActHubPage.tsx`, `frontend/src/pages/ForgeLessonPage.tsx`, `frontend/src/pages/ProblemIdePage.tsx`, `frontend/src/pages/BossArenaPage.tsx`
- Modify: `frontend/src/App.tsx`
- Create: `DESIGN.md` (recorded from the built Drafting Monograph system per `impeccable` finish flow)

**Interfaces:**
- Consumes: All remaining `/api/forge/*`, `/api/acts/*`, `/api/problems/*`, `/api/boss/*` routes and `src/lib/monaco.ts`.
- Produces: Complete end-to-end local DSA Sprint IDE ready for immediate 7-day sprint use.

- [ ] **Step 1: Build reusable `MarkdownView`, `PatternBriefing`, `TestConsole`, and `CodeWorkspace`**

Implement crisp technical monograph typography (65–72ch measure, copyable code templates), resizable split panes, Monaco editor with debounced SQLite auto-save (`600ms`), `Ctrl+Enter` Run, `Ctrl+Shift+Enter` Submit, per-test Input/Expected/Actual/Stdout diff view, Custom Input runner with `input_error` display, and inline non-blocking Accepted XP reward banner.

- [ ] **Step 2: Build `ActHubPage`, `ForgeLessonPage`, `ProblemIdePage`, and `BossArenaPage` and wire routes**

- `ForgeLessonPage`: lesson monograph + "Coming from C++/Java/JS" callout + Monaco drill + assertion checklist + Next Lesson CTA.
- `ActHubPage`: Pattern Briefing + ordered problem table (status, #, title, difficulty, pattern tag, runtime, XP) + Boss Recall launch card.
- `ProblemIdePage`: 4 left-pane tabs (`Brief` with 3-tier progressive hints, `Pattern`, `Solution` with inline XP-penalty confirmation before first solve, `Notes` auto-saved Markdown) + right-pane `CodeWorkspace` + prev/next problem navigation.
- `BossArenaPage`: Stage 1 timed 3-question Pattern Quiz -> Stage 2 15-min Cold Re-Solve (hints/solution locked, reload-resumable, retryable Stage 2) -> Gold Mastery result view.

- [ ] **Step 3: Production build, full automated verification, and live visual review**

1. Run `cd frontend; npm run build` (0 errors).
2. Run `.venv\Scripts\pytest.exe tests/ -v` and `.venv\Scripts\python.exe scripts/verify_curriculum.py --all` (all tests + 10/10 Forge + 150/150 NeetCode PASS).
3. Start `python run.py` and visually inspect all 5 routes (`/`, `/forge/pythonic-core`, `/act/arrays-hashing`, `/problem/two-sum`, `/boss/arrays-hashing`) across desktop viewports via browser inspection, verifying layout, contrast, interactive run/submit, and zero console/network errors. Fix any visual or interaction defects in one clean batch.
4. Write `DESIGN.md` documenting the shipped Drafting Monograph tokens, typography, and component grammar.

- [ ] **Step 4: Final commit**

Commit: `git add frontend/ DESIGN.md && git commit -m "complete ide workspaces, boss recall arena, visual verification, and design system doc"`
