from __future__ import annotations

import re
import subprocess
import sys
from collections import deque
from pathlib import Path

import pytest

from backend.runner import run_forge_drill
from curriculum.acts_meta import ACTS_META
from curriculum.forge_lessons import FORGE_LESSONS
from curriculum.registry import CurriculumRegistry, get_curriculum


# Broad emoji range check (covers emoticons, symbols, pictographs, dingbats, variation selectors)
_EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U0000FE0F"
    "]"
)

EXPECTED_FORGE_LESSONS = [
    (1, "python-basics-variables", "Python Basics: Variables, Types & Operators"),
    (2, "control-flow-conditionals", "Control Flow: if, elif, else & Booleans"),
    (3, "loops-range-iteration", "Loops: for, while, range & Accumulation"),
    (4, "functions-scope-return", "Functions: def, Defaults & Return Values"),
    (5, "lists-tuples-dicts-intro", "Core Containers: Lists, Tuples, Dicts & Sets"),
    (6, "pythonic-core-slicing", "Pythonic Core & Slicing"),
    (7, "comprehensions-iteration", "Comprehensions & Iteration"),
    (8, "strings-chars-ascii", "Strings, Chars & ASCII"),
    (9, "hash-maps-sets", "Hash Maps & Sets (`collections`)"),
    (10, "stacks-queues-deque", "Stacks & Queues (`deque`)"),
    (11, "heaps-priority-queues", "Heaps & Priority Queues (`heapq`)"),
    (12, "sorting-binary-search", "Sorting & Binary Search (`bisect`)"),
    (13, "classes-references-nodes", "Classes, References & Nodes"),
    (14, "recursion-memoization", "Recursion, Memoization & Limits"),
    (15, "big-o-python-costs", "Big-O & Python Stdlib Costs"),
]

EXPECTED_ACTS = [
    (1, "arrays-hashing", "Arrays & Hashing", 9, [], 1),
    (2, "two-pointers", "Two Pointers", 5, ["arrays-hashing"], 1),
    (3, "stack", "Stack", 7, ["arrays-hashing"], 1),
    (4, "binary-search", "Binary Search", 7, ["two-pointers"], 2),
    (5, "sliding-window", "Sliding Window", 6, ["two-pointers"], 2),
    (6, "linked-list", "Linked List", 11, ["two-pointers"], 2),
    (7, "trees", "Trees", 15, ["binary-search", "linked-list"], 3),
    (8, "tries", "Tries", 3, ["trees"], 4),
    (9, "heap-priority-queue", "Heap / Priority Queue", 7, ["trees"], 4),
    (10, "backtracking", "Backtracking", 9, ["trees"], 4),
    (11, "graphs", "Graphs", 13, ["backtracking"], 5),
    (12, "advanced-graphs", "Advanced Graphs", 6, ["heap-priority-queue", "graphs"], 5),
    (13, "1d-dp", "1-D Dynamic Programming", 12, ["backtracking"], 5),
    (14, "2d-dp", "2-D Dynamic Programming", 11, ["graphs", "1d-dp"], 6),
    (15, "greedy", "Greedy", 8, ["heap-priority-queue"], 6),
    (16, "intervals", "Intervals", 6, ["heap-priority-queue"], 7),
    (17, "math-geometry", "Math & Geometry", 8, ["graphs"], 7),
    (18, "bit-manipulation", "Bit Manipulation", 7, ["1d-dp"], 7),
]


def _walk_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _walk_strings(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            yield from _walk_strings(v)


# ---------------------------------------------------------------------------
# Act 0: Python Forge tests
# ---------------------------------------------------------------------------


def test_forge_lessons_structure_and_order():
    assert len(FORGE_LESSONS) == 15
    required_keys = {
        "order",
        "slug",
        "title",
        "summary",
        "monograph",
        "comparison_note",
        "syntax_reference",
        "xp",
        "starter_code",
        "solution_code",
        "tests",
    }

    for lesson, (exp_order, exp_slug, exp_title) in zip(FORGE_LESSONS, EXPECTED_FORGE_LESSONS):
        assert set(lesson.keys()) == required_keys
        assert lesson["order"] == exp_order
        assert lesson["slug"] == exp_slug
        assert lesson["title"] == exp_title
        assert lesson["xp"] == 40
        assert lesson["summary"].strip()
        assert lesson["monograph"].strip()
        word_count = len(lesson["monograph"].split())
        assert word_count <= 250, f"{exp_slug} monograph exceeds 250 words ({word_count})"
        assert lesson["comparison_note"].strip()
        assert lesson["syntax_reference"].strip()
        assert lesson["starter_code"].strip()
        assert lesson["solution_code"].strip()

        # Verify code snippets compile cleanly as Python 3.11
        compile(lesson["syntax_reference"], f"<{exp_slug}:syntax>", "exec")
        compile(lesson["starter_code"], f"<{exp_slug}:starter>", "exec")
        compile(lesson["solution_code"], f"<{exp_slug}:solution>", "exec")

        tests = lesson["tests"]
        assert 3 <= len(tests) <= 5, f"{exp_slug} should have 3..5 tests, got {len(tests)}"
        for tc in tests:
            assert set(tc.keys()) == {"name", "description", "code"}
            assert tc["name"].strip()
            assert tc["description"].strip()
            assert tc["code"].strip()
            compile(tc["code"], f"<{exp_slug}:test:{tc['name']}>", "exec")


@pytest.mark.parametrize("lesson", FORGE_LESSONS, ids=lambda l: l["slug"])
def test_forge_lesson_solution_passes_and_starter_fails(lesson):
    sol_res = run_forge_drill(lesson, lesson["solution_code"])
    assert sol_res["status"] == "accepted", (
        f"Forge lesson {lesson['slug']} solution failed: {sol_res}"
    )
    assert sol_res["passed_count"] == len(lesson["tests"])
    assert sol_res["total_count"] == len(lesson["tests"])

    starter_res = run_forge_drill(lesson, lesson["starter_code"])
    assert starter_res["status"] != "accepted", (
        f"Forge lesson {lesson['slug']} starter_code unexpectedly passed all tests"
    )


def test_forge_lessons_contain_no_emoji():
    for lesson in FORGE_LESSONS:
        for text in _walk_strings(lesson):
            assert not _EMOJI_RE.search(text), f"Emoji found in forge lesson {lesson['slug']}: {text!r}"


# ---------------------------------------------------------------------------
# Acts 1-18 Metadata, DAG, Pattern Briefings, and Boss Quiz Bank tests
# ---------------------------------------------------------------------------


def test_acts_meta_exact_order_counts_and_dag():
    assert len(ACTS_META) == 18
    assert sum(act["expected_count"] for act in ACTS_META) == 150

    required_keys = {
        "order",
        "slug",
        "title",
        "short_title",
        "expected_count",
        "prerequisites",
        "sprint_day",
        "briefing",
        "boss_quiz",
    }

    for act, (exp_order, exp_slug, exp_title, exp_count, exp_prereqs, exp_day) in zip(
        ACTS_META, EXPECTED_ACTS
    ):
        assert set(act.keys()) == required_keys
        assert act["order"] == exp_order
        assert act["slug"] == exp_slug
        assert act["title"] == exp_title
        assert act["short_title"].strip()
        assert act["expected_count"] == exp_count
        assert act["prerequisites"] == exp_prereqs
        assert act["sprint_day"] == exp_day

    # Verify prerequisite DAG is valid and acyclic via Kahn's topological sort
    slugs = {act["slug"] for act in ACTS_META}
    in_degree = {act["slug"]: 0 for act in ACTS_META}
    adj = {act["slug"]: [] for act in ACTS_META}
    for act in ACTS_META:
        for prereq in act["prerequisites"]:
            assert prereq in slugs, f"Unknown prerequisite {prereq} in {act['slug']}"
            assert prereq != act["slug"], f"Self-prerequisite in {act['slug']}"
            adj[prereq].append(act["slug"])
            in_degree[act["slug"]] += 1

    queue = deque([s for s, deg in in_degree.items() if deg == 0])
    visited = []
    while queue:
        node = queue.popleft()
        visited.append(node)
        for nxt in adj[node]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)

    assert len(visited) == 18, "Prerequisite DAG contains a cycle"


def test_acts_briefings_and_boss_quizzes_complete():
    seen_quiz_ids: set[str] = set()
    total_questions = 0

    for act in ACTS_META:
        slug = act["slug"]
        briefing = act["briefing"]
        assert set(briefing.keys()) == {
            "mental_model",
            "triggers",
            "template",
            "complexity_table",
            "traps",
        }
        assert briefing["mental_model"].strip()
        assert len(briefing["triggers"]) >= 3
        for trig in briefing["triggers"]:
            assert set(trig.keys()) == {"signal", "reach_for"}
            assert trig["signal"].strip()
            assert trig["reach_for"].strip()

        assert briefing["template"].strip()
        compile(briefing["template"], f"<{slug}:template>", "exec")

        assert len(briefing["complexity_table"]) >= 2
        for row in briefing["complexity_table"]:
            assert set(row.keys()) == {"operation", "time", "space", "note"}
            assert row["operation"].strip()
            assert row["time"].strip()
            assert row["space"].strip()
            assert row["note"].strip()

        assert len(briefing["traps"]) >= 3
        for trap in briefing["traps"]:
            assert isinstance(trap, str) and trap.strip()

        quiz = act["boss_quiz"]
        assert len(quiz) == 3, f"Act {slug} must have exactly 3 boss quiz questions"
        total_questions += len(quiz)
        for q in quiz:
            assert set(q.keys()) == {"id", "scenario", "options", "correct_index", "explanation"}
            assert q["id"].strip()
            assert q["id"] not in seen_quiz_ids, f"Duplicate quiz id: {q['id']}"
            seen_quiz_ids.add(q["id"])
            assert q["scenario"].strip()
            assert len(q["options"]) == 4
            assert all(isinstance(o, str) and o.strip() for o in q["options"])
            assert len(set(q["options"])) == 4, f"Duplicate options in {q['id']}"
            assert isinstance(q["correct_index"], int) and 0 <= q["correct_index"] <= 3
            assert q["explanation"].strip()

    assert total_questions == 54


def test_acts_meta_contains_no_emoji():
    for act in ACTS_META:
        for text in _walk_strings(act):
            assert not _EMOJI_RE.search(text), f"Emoji found in act {act['slug']}: {text!r}"


# ---------------------------------------------------------------------------
# CurriculumRegistry tests
# ---------------------------------------------------------------------------


def test_get_curriculum_methods_and_navigation():
    reg = get_curriculum(force_reload=True)
    assert isinstance(reg, CurriculumRegistry)
    assert len(reg.forge_lessons) == 15
    assert len(reg.acts) == 18

    # Forge lookup & navigation
    first_forge = reg.get_forge("python-basics-variables")
    assert first_forge is not None and first_forge["order"] == 1
    assert reg.get_forge("nonexistent") is None
    assert reg.prev_forge_slug("python-basics-variables") is None
    assert reg.next_forge_slug("python-basics-variables") == "control-flow-conditionals"
    assert reg.prev_forge_slug("big-o-python-costs") == "recursion-memoization"
    assert reg.next_forge_slug("big-o-python-costs") is None
    assert reg.next_forge_slug("nonexistent") is None
    assert reg.prev_forge_slug("nonexistent") is None

    # Act lookup
    act1 = reg.get_act("arrays-hashing")
    assert act1 is not None and act1["order"] == 1
    assert reg.get_act("nonexistent") is None

    # ordered_all_units starts with all 15 forge lessons tagged kind="forge"
    units = reg.ordered_all_units()
    assert len(units) == 15 + len(reg.problems)
    assert all(u["kind"] == "forge" for u in units[:15])
    assert [u["slug"] for u in units[:15]] == [l["slug"] for l in reg.forge_lessons]
    assert all(u["kind"] == "problem" for u in units[15:])


def test_registry_synthetic_problems_ordering_and_validation():
    sample_problems = [
        {"id": 10, "slug": "valid-palindrome", "title": "Valid Palindrome", "act_slug": "two-pointers", "order": 1},
        {"id": 2, "slug": "valid-anagram", "title": "Valid Anagram", "act_slug": "arrays-hashing", "order": 2},
        {"id": 1, "slug": "contains-duplicate", "title": "Contains Duplicate", "act_slug": "arrays-hashing", "order": 1},
    ]
    reg = CurriculumRegistry(FORGE_LESSONS, ACTS_META, sample_problems)

    assert [p["slug"] for p in reg.problems] == [
        "contains-duplicate",
        "valid-anagram",
        "valid-palindrome",
    ]
    assert [p["slug"] for p in reg.problems_for_act("arrays-hashing")] == [
        "contains-duplicate",
        "valid-anagram",
    ]
    assert [p["slug"] for p in reg.problems_for_act("two-pointers")] == ["valid-palindrome"]
    assert reg.problems_for_act("stack") == []

    assert reg.get_problem("valid-anagram")["id"] == 2
    assert reg.get_problem("missing") is None

    assert reg.prev_problem_slug("contains-duplicate") is None
    assert reg.next_problem_slug("contains-duplicate") == "valid-anagram"
    assert reg.prev_problem_slug("valid-anagram") == "contains-duplicate"
    assert reg.next_problem_slug("valid-anagram") == "valid-palindrome"
    assert reg.next_problem_slug("valid-palindrome") is None
    assert reg.next_problem_slug("missing") is None
    assert reg.prev_problem_slug("missing") is None

    units = reg.ordered_all_units()
    assert len(units) == 18
    assert [u["slug"] for u in units[15:]] == [
        "contains-duplicate",
        "valid-anagram",
        "valid-palindrome",
    ]

    # Duplicate ID rejected
    with pytest.raises(ValueError, match="Duplicate problem id"):
        CurriculumRegistry(
            FORGE_LESSONS,
            ACTS_META,
            [
                {"id": 1, "slug": "p1", "act_slug": "arrays-hashing", "order": 1},
                {"id": 1, "slug": "p2", "act_slug": "arrays-hashing", "order": 2},
            ],
        )

    # Duplicate slug rejected
    with pytest.raises(ValueError, match="Duplicate problem slug"):
        CurriculumRegistry(
            FORGE_LESSONS,
            ACTS_META,
            [
                {"id": 1, "slug": "dup", "act_slug": "arrays-hashing", "order": 1},
                {"id": 2, "slug": "dup", "act_slug": "arrays-hashing", "order": 2},
            ],
        )

    # Invalid act_slug rejected
    with pytest.raises(ValueError, match="Invalid act_slug"):
        CurriculumRegistry(
            FORGE_LESSONS,
            ACTS_META,
            [
                {"id": 1, "slug": "p1", "act_slug": "not-an-act", "order": 1},
            ],
        )


def test_verify_curriculum_cli_forge_and_all():
    repo_root = Path(__file__).resolve().parent.parent
    script = repo_root / "scripts" / "verify_curriculum.py"

    proc_forge = subprocess.run(
        [sys.executable, str(script), "--forge"],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert proc_forge.returncode == 0, f"--forge failed:\n{proc_forge.stdout}\n{proc_forge.stderr}"

    # If fewer than 150 problems exist yet, --all must exit non-zero
    reg = get_curriculum(force_reload=True)
    if len(reg.problems) < 150:
        proc_all = subprocess.run(
            [sys.executable, str(script), "--all"],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            timeout=60,
        )
        assert proc_all.returncode != 0, "--all must fail when fewer than 150 problems are loaded"
