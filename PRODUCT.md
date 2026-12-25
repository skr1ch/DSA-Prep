# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Local full-stack web IDE: React + TypeScript + Vite + Monaco Editor frontend, Python 3.11 FastAPI backend with isolated local subprocess Python runner, SQLite local persistence, launched via a single local Python command.

## Users

A single software developer who already codes in another programming language, running an intensive 7-day hyperfixated sprint to learn Python DSA idioms and master the entire NeetCode 150 curriculum from scratch.

## Product Purpose

Teach Data Structures & Algorithms systematically in Python and hardcode canonical problem-solving patterns into muscle memory over a 7-day sprint. Success means completing Python DSA foundations, solving all 150 NeetCode problems in dependency order with real local test verification, and retaining patterns through active recall and RPG progression.

## Positioning

A 100% local, offline-first, DSA-pedagogy IDE combining fast-track Python-for-DSA training, pattern-first technical monographs before every topic, the complete ordered NeetCode 150 with real local CPython test harnesses, and a restrained RPG progression and Boss Recall engine built specifically for a 7-day sprint.

## Operating Context

Extended daily deep-focus sessions (6–12 hours/day across 7 consecutive days) on a Windows desktop workstation running Python 3.11.9 and Node 24.22.1. Zero internet dependency during practice; all code execution, hints, solutions, theory, and progress persist locally.

## Capabilities and Constraints

- **Act 0 (Python Forge):** 10 fast-track interactive lessons and runnable drills tailored for someone who already knows another language (Python syntax/slicing, comprehensions, strings, dicts/sets/`Counter`/`defaultdict`, `deque`, `heapq`, sorting/`bisect`, OOP/node classes, recursion/memoization, Big-O costs).
- **Acts 1–18 (NeetCode 150):** All 18 official categories and all 150 problems in canonical order, each category opening with a concise Pattern Briefing (mental model, trigger signals, reusable Python template, complexity table, traps).
- **Real Local Execution:** Runs user Python code via local Python 3.11 subprocess with timeout guard, stdout capture, per-test pass/fail diffs, runtime (ms), memory usage (KB), and custom input testing. Supports standard functions, in-place mutations, linked lists, trees, graphs, unordered outputs, and stateful class-design problems.
- **Strict RPG Campaign + Free Roam Toggle:** Act 0 gates Act 1; NeetCode acts unlock along the dependency DAG (>= 60% completion of prerequisites) and culminate in a Boss Recall Check (pattern recognition + cold re-solve). A Free Roam toggle lets the user jump anywhere without disabling XP.
- **Gamification & 7-Day Sprint:** XP scaled by difficulty, streak multiplier, solution-peek XP penalty, 25 levels with ranks, per-category mastery, and a 7-day daily mission quota tracker.
- **Local-only:** No cloud auth, no external API dependencies, no telemetry. Single-command local startup.

## Brand Commitments

- **Visual Direction (Confirmed):** Drafting Monograph — low-glare warm paper light surfaces, deep carbon ink, drafting cobalt primary actions, ochre pattern highlights, botanical green pass states, vermilion error states, and an orthogonal schematic prerequisite skill tree as the signature visual element.

## Evidence on Hand

- Empty workspace at `d:\PROJECTS\DSA`.
- Verified local runtimes: Python 3.11.9, Node v24.22.1, npm 11.19.1, Git 2.56.1.
- All curriculum content (Act 0 lessons, 18 Pattern Briefings, 150 NeetCode problem specs, test harnesses, hints, and optimal Python solutions) will be authored directly into the local repository.

## Product Principles

1. **Pattern recognition over memorization:** Every topic leads with triggers, mental models, and reusable templates before throwing problems at the learner.
2. **Zero friction at high volume:** Clearing 150 problems in 7 days demands instant test execution, keyboard shortcuts, clear diffs, and zero modal bloat.
3. **Honest mastery:** Progressive hints, solution-peek penalties, and cold Boss Recall checks ensure the learner actually owns each pattern.
4. **Restrained, tactile progression:** RPG leveling and schematic completion cues motivate deep work without cartoonish clutter or visual noise.
5. **Offline permanence:** Everything runs on local Python and saves cleanly to local SQLite.

## Accessibility & Inclusion

- High-contrast low-glare daylight readability (WCAG AA >= 4.5:1 body text) built for multi-hour coding sessions.
- Full keyboard navigation (`Ctrl+Enter` Run, `Ctrl+Shift+Enter` Submit, `Ctrl+K` quick jump, visible focus rings).
- Monospace tabular numerals for runtimes, XP, quotas, and complexity metrics.
