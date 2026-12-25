from __future__ import annotations

import math
import random
import sqlite3
from datetime import date, datetime, timedelta, timezone
from typing import Any

from backend import db
from curriculum.registry import CurriculumRegistry

FORGE_DEFAULT_XP = 40
CLEAN_SOLVE_BONUS_XP = 15
BOSS_FIRST_CLEAR_XP = 150
BOSS_REVIEW_CLEAR_XP = 40
BOSS_QUIZ_PASS_THRESHOLD = 2
SPRINT_TOTAL_DAYS = 7
TODAY_MISSION_CAP = 25

_BASE_XP_BY_DIFFICULTY: dict[str, int] = {
    "easy": 50,
    "medium": 100,
    "hard": 175,
}

_RANK_TIERS: tuple[tuple[int, str], ...] = (
    (25, "Pattern Architect"),
    (22, "Algorithmic Tactician"),
    (19, "DP Strategist"),
    (16, "Graph Navigator"),
    (13, "Tree Surveyor"),
    (10, "Window Architect"),
    (7, "Pointer Specialist"),
    (4, "Hash Cartographer"),
    (1, "Syntax Initiate"),
)


def _resolve_today(today: str | None) -> str:
    return today if today is not None else date.today().isoformat()


def _parse_iso_date(day: str) -> date:
    return date.fromisoformat(day)


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _act_unlock_threshold(total_problems: int) -> int:
    if total_problems <= 0:
        return 0
    return max(1, math.ceil(0.6 * total_problems))


def _streak_bonus_pct(streak_days: int) -> int:
    if streak_days < 2:
        return 0
    return min(50, max(0, (streak_days - 1) * 10))


# ---------------------------------------------------------------------------
# XP Curve, Levels, Ranks & Problem XP Formula
# ---------------------------------------------------------------------------


def xp_for_level(level: int) -> int:
    """Cumulative XP required to reach `level` (Levels 1-25+)."""
    if level <= 1:
        return 0
    return int(120 * ((level - 1) ** 1.45))


def rank_for_level(level: int) -> str:
    """Return the RPG rank title for a given numeric level."""
    lvl = max(1, int(level))
    for min_level, rank in _RANK_TIERS:
        if lvl >= min_level:
            return rank
    return "Syntax Initiate"


def level_and_rank_for_xp(xp: int) -> dict[str, Any]:
    """Compute level, rank, and progress toward next level from cumulative XP."""
    safe_xp = max(0, int(xp))
    level = 1
    while safe_xp >= xp_for_level(level + 1):
        level += 1

    current_level_xp = xp_for_level(level)
    next_level_xp = xp_for_level(level + 1)
    span = max(1, next_level_xp - current_level_xp)
    progress_pct = round(min(100.0, max(0.0, ((safe_xp - current_level_xp) / span) * 100.0)), 1)

    return {
        "level": level,
        "rank": rank_for_level(level),
        "xp": safe_xp,
        "current_level_xp": current_level_xp,
        "next_level_xp": next_level_xp,
        "progress_pct": progress_pct,
    }


def calculate_problem_xp(
    difficulty: str,
    hints_revealed: int,
    solution_peeked: bool,
    attempts_before_solve: int,
    streak_days: int,
) -> tuple[int, dict[str, int]]:
    """Calculate first-solve XP and detailed breakdown for a NeetCode problem."""
    key = difficulty.strip().lower()
    if key not in _BASE_XP_BY_DIFFICULTY:
        raise ValueError(f"Unknown problem difficulty: {difficulty!r}")

    base_xp = _BASE_XP_BY_DIFFICULTY[key]
    clean_bonus = (
        CLEAN_SOLVE_BONUS_XP
        if (attempts_before_solve == 0 and hints_revealed == 0 and not solution_peeked)
        else 0
    )

    if hints_revealed <= 1:
        hint_pen = 0.0
    elif hints_revealed == 2:
        hint_pen = 0.10
    else:
        hint_pen = 0.20

    peek_pen = 0.50 if solution_peeked else 0.0
    multiplier = max(0.25, 1.0 - hint_pen - peek_pen)
    penalty_pct = round((1.0 - multiplier) * 100)

    adjusted_base = round(base_xp * multiplier)
    subtotal = adjusted_base + clean_bonus

    streak_pct = _streak_bonus_pct(streak_days)
    streak_bonus = round(subtotal * (streak_pct / 100.0))
    total_xp = subtotal + streak_bonus

    breakdown = {
        "base_xp": base_xp,
        "clean_bonus": clean_bonus,
        "penalty_pct": penalty_pct,
        "streak_bonus_pct": streak_pct,
        "streak_bonus": streak_bonus,
        "total_xp": total_xp,
    }
    return total_xp, breakdown


# ---------------------------------------------------------------------------
# Streak & Sprint Start Tracking
# ---------------------------------------------------------------------------


def update_streak_and_sprint_start(
    conn: sqlite3.Connection, today: str | None = None
) -> dict[str, Any]:
    """Update sprint_start_date (if unset), last_active_date, and consecutive streak_days."""
    today_str = _resolve_today(today)
    profile = db.get_profile(conn)

    sprint_start_date = profile["sprint_start_date"] or today_str
    last_active = profile["last_active_date"]
    streak_days = int(profile["streak_days"] or 0)
    yesterday_str = (_parse_iso_date(today_str) - timedelta(days=1)).isoformat()

    if last_active == today_str:
        if streak_days < 1:
            streak_days = 1
    elif last_active == yesterday_str:
        streak_days += 1
    else:
        streak_days = 1

    return db.update_profile(
        conn,
        sprint_start_date=sprint_start_date,
        last_active_date=today_str,
        streak_days=streak_days,
    )


# ---------------------------------------------------------------------------
# DAG Unlock & Campaign / 7-Day Sprint Evaluation
# ---------------------------------------------------------------------------


def _evaluate_act_unlocks(
    registry: CurriculumRegistry,
    forge_map: dict[str, dict[str, Any]],
    problem_map: dict[str, dict[str, Any]],
    free_roam: bool,
) -> tuple[bool, dict[str, int], dict[str, int], dict[str, bool]]:
    """Return (forge_mastered, solved_by_act, total_by_act, unlocked_by_act)."""
    forge_total = len(registry.forge_lessons)
    forge_completed = sum(
        1 for lesson in registry.forge_lessons if forge_map.get(lesson["slug"], {}).get("completed")
    )
    forge_mastered = forge_completed == forge_total

    solved_by_act: dict[str, int] = {}
    total_by_act: dict[str, int] = {}
    for act in registry.acts:
        act_slug = act["slug"]
        act_problems = registry.problems_for_act(act_slug)
        total_by_act[act_slug] = len(act_problems)
        solved_by_act[act_slug] = sum(
            1
            for prob in act_problems
            if problem_map.get(prob["slug"], {}).get("status") == "solved"
        )

    unlocked_by_act: dict[str, bool] = {}
    for act in registry.acts:
        act_slug = act["slug"]
        if free_roam:
            unlocked_by_act[act_slug] = True
            continue
        prereqs = act.get("prerequisites", [])
        if act["order"] == 1 or not prereqs:
            unlocked_by_act[act_slug] = forge_mastered
        else:
            unlocked_by_act[act_slug] = all(
                solved_by_act[prereq] >= _act_unlock_threshold(total_by_act[prereq])
                for prereq in prereqs
            )

    return forge_mastered, solved_by_act, total_by_act, unlocked_by_act


def _unlocked_act_slugs(conn: sqlite3.Connection, registry: CurriculumRegistry) -> list[str]:
    profile = db.get_profile(conn)
    forge_map = db.get_all_forge_progress(conn)
    problem_map = db.get_all_problem_progress(conn)
    _, _, _, unlocked_by_act = _evaluate_act_unlocks(
        registry, forge_map, problem_map, bool(profile["free_roam"])
    )
    return [act["slug"] for act in registry.acts if unlocked_by_act[act["slug"]]]


def compute_campaign_state(
    conn: sqlite3.Connection,
    registry: CurriculumRegistry,
    today: str | None = None,
) -> dict[str, Any]:
    """Compute complete read-only campaign, DAG unlock, Boss due, and 7-day sprint state."""
    today_str = _resolve_today(today)
    profile = db.get_profile(conn)
    forge_map = db.get_all_forge_progress(conn)
    problem_map = db.get_all_problem_progress(conn)
    boss_map = db.get_all_boss_progress(conn)
    today_activity = db.get_daily_activity(conn, today_str)

    free_roam = bool(profile["free_roam"])
    lvl_info = level_and_rank_for_xp(int(profile["xp"]))

    profile_out: dict[str, Any] = {
        "xp": lvl_info["xp"],
        "level": lvl_info["level"],
        "rank": lvl_info["rank"],
        "streak_days": int(profile["streak_days"]),
        "last_active_date": profile["last_active_date"],
        "sprint_start_date": profile["sprint_start_date"],
        "free_roam": free_roam,
        "editor_font_size": int(profile["editor_font_size"]),
        "xp_current_level": lvl_info["current_level_xp"],
        "xp_next_level": lvl_info["next_level_xp"],
        "progress_pct": lvl_info["progress_pct"],
    }

    forge_mastered, solved_by_act, total_by_act, unlocked_by_act = _evaluate_act_unlocks(
        registry, forge_map, problem_map, free_roam
    )

    # Act 0: Python Forge
    forge_items: list[dict[str, Any]] = []
    for lesson in registry.forge_lessons:
        fp = forge_map.get(lesson["slug"])
        completed = bool(fp and fp["completed"])
        forge_items.append(
            {
                "slug": lesson["slug"],
                "order": lesson["order"],
                "title": lesson["title"],
                "summary": lesson["summary"],
                "xp": int(lesson.get("xp", FORGE_DEFAULT_XP)),
                "completed": completed,
                "xp_earned": int(fp["xp_earned"]) if fp else 0,
            }
        )
    forge_completed = sum(1 for item in forge_items if item["completed"])
    forge_total = len(forge_items)
    forge_state: dict[str, Any] = {
        "slug": "python-forge",
        "order": 0,
        "title": "Python Forge",
        "unlocked": True,
        "completed_count": forge_completed,
        "total_count": forge_total,
        "mastered": forge_mastered,
        "lessons": forge_items,
    }

    # Acts 1-18
    acts_list: list[dict[str, Any]] = []
    due_boss_recalls: list[dict[str, Any]] = []
    bosses_passed = 0

    for act in registry.acts:
        act_slug = act["slug"]
        act_problems = registry.problems_for_act(act_slug)
        total_count = total_by_act[act_slug]
        solved_count = solved_by_act[act_slug]
        threshold = _act_unlock_threshold(total_count)

        bp = boss_map.get(act_slug)
        boss_passed = bool(bp and bp["passed"])
        boss_stage1_passed = bool(bp and bp["stage1_passed"])
        boss_next_review_at = bp["next_review_at"] if bp else None
        boss_review_count = int(bp["review_count"]) if bp else 0
        boss_unlocked = free_roam or (total_count > 0 and solved_count >= threshold)
        boss_due = (
            boss_passed
            and boss_next_review_at is not None
            and boss_next_review_at <= today_str
        )

        if boss_passed:
            bosses_passed += 1

        if boss_passed and total_count > 0 and solved_count == total_count:
            mastery_tier = "gold"
        elif boss_passed or (total_count > 0 and solved_count >= threshold):
            mastery_tier = "silver"
        elif solved_count > 0:
            mastery_tier = "bronze"
        else:
            mastery_tier = "none"

        pips = [
            {
                "slug": prob["slug"],
                "title": prob["title"],
                "difficulty": prob["difficulty"],
                "status": problem_map.get(prob["slug"], {}).get("status", "unstarted"),
                "clean_mastery": bool(problem_map.get(prob["slug"], {}).get("clean_mastery", 0)),
            }
            for prob in act_problems
        ]

        act_entry: dict[str, Any] = {
            "order": act["order"],
            "slug": act_slug,
            "title": act["title"],
            "short_title": act["short_title"],
            "prerequisites": list(act.get("prerequisites", [])),
            "sprint_day": act["sprint_day"],
            "unlocked": unlocked_by_act[act_slug],
            "solved_count": solved_count,
            "total_count": total_count,
            "unlock_threshold": threshold,
            "mastery_tier": mastery_tier,
            "boss_unlocked": boss_unlocked,
            "boss_passed": boss_passed,
            "boss_stage1_passed": boss_stage1_passed,
            "boss_due": boss_due,
            "boss_next_review_at": boss_next_review_at,
            "boss_review_count": boss_review_count,
            "pips": pips,
        }
        acts_list.append(act_entry)

        if boss_due:
            due_boss_recalls.append(
                {
                    "act_slug": act_slug,
                    "act_title": act["title"],
                    "order": act["order"],
                    "next_review_at": boss_next_review_at,
                    "review_count": boss_review_count,
                }
            )

    # 7-Day Rolling Sprint Telemetry
    all_units = registry.ordered_all_units()
    total_units = len(all_units)
    problems_solved_total = sum(solved_by_act.values())
    completed_units = forge_completed + problems_solved_total
    remaining_units = max(0, total_units - completed_units)

    sprint_start_date = profile["sprint_start_date"]
    if sprint_start_date is None:
        day_number = 1
    else:
        delta_days = (_parse_iso_date(today_str) - _parse_iso_date(sprint_start_date)).days
        day_number = max(1, delta_days + 1)

    is_overtime = day_number > SPRINT_TOTAL_DAYS
    days_left = 1 if is_overtime else max(1, (SPRINT_TOTAL_DAYS + 1) - day_number)

    today_completed = int(today_activity["lessons_completed"]) + int(
        today_activity["problems_solved"]
    )

    if remaining_units == 0:
        daily_quota = 0
    else:
        daily_quota = max(1, math.ceil((remaining_units + today_completed) / days_left))

    if remaining_units == 0:
        pace = "ahead"
    elif is_overtime:
        pace = "behind"
    else:
        expected_prior = math.floor(total_units * (day_number - 1) / SPRINT_TOTAL_DAYS)
        expected_today = math.ceil(total_units * day_number / SPRINT_TOTAL_DAYS)
        if today_completed > daily_quota or completed_units > expected_today:
            pace = "ahead"
        elif today_completed == daily_quota and daily_quota > 0:
            pace = "on_track"
        elif completed_units < expected_prior:
            pace = "behind"
        else:
            pace = "on_track"

    unsolved_units: list[dict[str, Any]] = []
    for unit in all_units:
        if unit["kind"] == "forge":
            if forge_map.get(unit["slug"], {}).get("completed"):
                continue
            unsolved_units.append(
                {
                    "kind": "forge",
                    "slug": unit["slug"],
                    "title": unit["title"],
                    "act_slug": "python-forge",
                    "act_title": "Python Forge",
                    "difficulty": "Forge",
                    "unlocked": True,
                }
            )
        else:
            if problem_map.get(unit["slug"], {}).get("status") == "solved":
                continue
            act_meta = registry.get_act(unit["act_slug"])
            act_title = act_meta["title"] if act_meta else unit["act_slug"]
            unsolved_units.append(
                {
                    "kind": "problem",
                    "slug": unit["slug"],
                    "title": unit["title"],
                    "act_slug": unit["act_slug"],
                    "act_title": act_title,
                    "difficulty": unit["difficulty"],
                    "unlocked": unlocked_by_act[unit["act_slug"]],
                }
            )

    next_unit = unsolved_units[0] if unsolved_units else None
    if remaining_units == 0:
        today_mission: list[dict[str, Any]] = []
    else:
        mission_limit = min(TODAY_MISSION_CAP, max(1, daily_quota - today_completed))
        today_mission = unsolved_units[:mission_limit]

    # Summary by difficulty & clean mastery
    by_difficulty: dict[str, dict[str, int]] = {
        "Easy": {"solved": 0, "total": 0},
        "Medium": {"solved": 0, "total": 0},
        "Hard": {"solved": 0, "total": 0},
    }
    clean_mastery_count = 0
    for prob in registry.problems:
        diff = prob["difficulty"]
        if diff in by_difficulty:
            by_difficulty[diff]["total"] += 1
        pp = problem_map.get(prob["slug"])
        if pp and pp["status"] == "solved":
            if diff in by_difficulty:
                by_difficulty[diff]["solved"] += 1
            if pp["clean_mastery"]:
                clean_mastery_count += 1

    summary: dict[str, Any] = {
        "total_units": total_units,
        "completed_units": completed_units,
        "forge_completed": forge_completed,
        "forge_total": forge_total,
        "problems_solved": problems_solved_total,
        "problems_total": len(registry.problems),
        "clean_mastery_count": clean_mastery_count,
        "bosses_passed": bosses_passed,
        "bosses_total": len(registry.acts),
        "by_difficulty": by_difficulty,
    }

    return {
        "profile": profile_out,
        "sprint": {
            "sprint_start_date": sprint_start_date,
            "today": today_str,
            "day_number": day_number,
            "total_days": SPRINT_TOTAL_DAYS,
            "days_left": days_left,
            "is_overtime": is_overtime,
            "total_units": total_units,
            "completed_units": completed_units,
            "remaining_units": remaining_units,
            "today_completed": today_completed,
            "daily_quota": daily_quota,
            "pace": pace,
            "today_mission": today_mission,
            "next_unit": next_unit,
        },
        "forge": forge_state,
        "acts": acts_list,
        "due_boss_recalls": due_boss_recalls,
        "summary": summary,
    }


# ---------------------------------------------------------------------------
# Idempotent Completion Awards (Review Focus #3)
# ---------------------------------------------------------------------------


def award_forge_completion(
    conn: sqlite3.Connection,
    registry: CurriculumRegistry,
    slug: str,
    code: str,
    today: str | None = None,
) -> dict[str, Any]:
    """Award XP for passing an Act 0 Python Forge drill (strictly idempotent on repeat)."""
    lesson = registry.get_forge(slug)
    if lesson is None:
        raise ValueError(f"Unknown forge lesson: {slug!r}")

    today_str = _resolve_today(today)
    existing = db.get_forge_progress(conn, slug)
    profile = db.get_profile(conn)

    if existing["completed"]:
        db.upsert_forge_progress(conn, slug, code_draft=code)
        lvl_info = level_and_rank_for_xp(int(profile["xp"]))
        return {
            "already_completed": True,
            "xp_gained": 0,
            "base_xp": 0,
            "clean_bonus": 0,
            "streak_bonus": 0,
            "penalty_pct": 0,
            "leveled_up": False,
            "new_level": lvl_info["level"],
            "new_rank": lvl_info["rank"],
            "unlocked_acts": [],
            "clean_mastery": False,
        }

    before_unlocked = set(_unlocked_act_slugs(conn, registry))
    profile = update_streak_and_sprint_start(conn, today_str)

    base_xp = int(lesson.get("xp", FORGE_DEFAULT_XP))
    streak_pct = _streak_bonus_pct(int(profile["streak_days"]))
    streak_bonus = round(base_xp * (streak_pct / 100.0))
    xp_gained = base_xp + streak_bonus

    old_level = level_and_rank_for_xp(int(profile["xp"]))["level"]
    new_xp = int(profile["xp"]) + xp_gained
    new_lvl_info = level_and_rank_for_xp(new_xp)

    db.update_profile(conn, xp=new_xp, level=new_lvl_info["level"])
    db.upsert_forge_progress(
        conn,
        slug,
        completed=1,
        xp_earned=xp_gained,
        code_draft=code,
        completed_at=_utc_now_iso(),
    )
    db.record_daily_activity(conn, today_str, lessons=1, xp=xp_gained)

    after_unlocked = _unlocked_act_slugs(conn, registry)
    newly_unlocked = [act_slug for act_slug in after_unlocked if act_slug not in before_unlocked]

    return {
        "already_completed": False,
        "xp_gained": xp_gained,
        "base_xp": base_xp,
        "clean_bonus": 0,
        "streak_bonus": streak_bonus,
        "penalty_pct": 0,
        "leveled_up": new_lvl_info["level"] > old_level,
        "new_level": new_lvl_info["level"],
        "new_rank": new_lvl_info["rank"],
        "unlocked_acts": newly_unlocked,
        "clean_mastery": True,
    }


def award_problem_solve(
    conn: sqlite3.Connection,
    registry: CurriculumRegistry,
    slug: str,
    runtime_ms: float,
    code: str,
    today: str | None = None,
) -> dict[str, Any]:
    """Award XP for first Accepted submit; strictly idempotent on repeat solves."""
    problem = registry.get_problem(slug)
    if problem is None:
        raise ValueError(f"Unknown problem: {slug!r}")

    today_str = _resolve_today(today)
    existing = db.get_problem_progress(conn, slug)
    profile = db.get_profile(conn)

    prev_best = existing["best_runtime_ms"]
    best_runtime = runtime_ms if (prev_best is None or runtime_ms < prev_best) else prev_best

    if existing["status"] == "solved":
        db.upsert_problem_progress(
            conn,
            slug,
            attempts=int(existing["attempts"]) + 1,
            best_runtime_ms=best_runtime,
            code_draft=code,
        )
        lvl_info = level_and_rank_for_xp(int(profile["xp"]))
        return {
            "already_solved": True,
            "xp_gained": 0,
            "base_xp": 0,
            "clean_bonus": 0,
            "streak_bonus": 0,
            "penalty_pct": 0,
            "leveled_up": False,
            "new_level": lvl_info["level"],
            "new_rank": lvl_info["rank"],
            "unlocked_acts": [],
            "clean_mastery": bool(existing["clean_mastery"]),
        }

    before_unlocked = set(_unlocked_act_slugs(conn, registry))
    profile = update_streak_and_sprint_start(conn, today_str)

    hints_revealed = int(existing["hints_revealed"])
    solution_peeked = bool(existing["solution_peeked"])
    attempts_before_solve = int(existing["attempts"])

    xp_gained, breakdown = calculate_problem_xp(
        difficulty=problem["difficulty"],
        hints_revealed=hints_revealed,
        solution_peeked=solution_peeked,
        attempts_before_solve=attempts_before_solve,
        streak_days=int(profile["streak_days"]),
    )
    clean_mastery = hints_revealed == 0 and not solution_peeked

    old_level = level_and_rank_for_xp(int(profile["xp"]))["level"]
    new_xp = int(profile["xp"]) + xp_gained
    new_lvl_info = level_and_rank_for_xp(new_xp)

    db.update_profile(conn, xp=new_xp, level=new_lvl_info["level"])
    db.upsert_problem_progress(
        conn,
        slug,
        status="solved",
        attempts=attempts_before_solve + 1,
        clean_mastery=int(clean_mastery),
        xp_earned=xp_gained,
        best_runtime_ms=best_runtime,
        code_draft=code,
        solved_at=_utc_now_iso(),
    )
    db.record_daily_activity(conn, today_str, problems=1, xp=xp_gained)

    after_unlocked = _unlocked_act_slugs(conn, registry)
    newly_unlocked = [act_slug for act_slug in after_unlocked if act_slug not in before_unlocked]

    return {
        "already_solved": False,
        "xp_gained": xp_gained,
        "base_xp": breakdown["base_xp"],
        "clean_bonus": breakdown["clean_bonus"],
        "streak_bonus": breakdown["streak_bonus"],
        "penalty_pct": breakdown["penalty_pct"],
        "leveled_up": new_lvl_info["level"] > old_level,
        "new_level": new_lvl_info["level"],
        "new_rank": new_lvl_info["rank"],
        "unlocked_acts": newly_unlocked,
        "clean_mastery": clean_mastery,
    }


# ---------------------------------------------------------------------------
# Boss Recall State Machine (Review Focus #4)
# ---------------------------------------------------------------------------


def _sanitize_quiz_questions(act: dict[str, Any]) -> list[dict[str, Any]]:
    """Return Boss Stage 1 quiz questions with correct_index and explanation stripped."""
    return [
        {
            "id": q["id"],
            "scenario": q["scenario"],
            "options": list(q["options"]),
        }
        for q in act["boss_quiz"]
    ]


def _build_cold_problem_payload(problem: dict[str, Any]) -> dict[str, Any]:
    """Return Stage 2 cold re-solve payload without hints, solution, or hidden tests."""
    return {
        "id": problem["id"],
        "slug": problem["slug"],
        "title": problem["title"],
        "act_slug": problem["act_slug"],
        "difficulty": problem["difficulty"],
        "statement": problem["statement"],
        "examples": problem["examples"],
        "constraints": problem["constraints"],
        "starter_code": problem["starter_code"],
        "method_name": problem.get("method_name"),
        "runner_type": problem["runner_type"],
        "visible_tests": problem["visible_tests"],
    }


def _select_cold_problem_slug(
    conn: sqlite3.Connection,
    registry: CurriculumRegistry,
    act_slug: str,
    exclude_slug: str | None = None,
) -> str:
    """Pick a Stage 2 cold problem: clean_mastery=0 solved -> any solved -> Act fallback."""
    act_problems = registry.problems_for_act(act_slug)
    if not act_problems:
        raise ValueError(f"Act {act_slug!r} has no problems.")

    problem_map = db.get_all_problem_progress(conn)

    dirty_solved = [
        p["slug"]
        for p in act_problems
        if problem_map.get(p["slug"], {}).get("status") == "solved"
        and problem_map.get(p["slug"], {}).get("clean_mastery", 0) == 0
    ]
    all_solved = [
        p["slug"]
        for p in act_problems
        if problem_map.get(p["slug"], {}).get("status") == "solved"
    ]
    all_in_act = [p["slug"] for p in act_problems]

    for pool in (dirty_solved, all_solved, all_in_act):
        candidates = [s for s in pool if s != exclude_slug] if exclude_slug else list(pool)
        if candidates:
            return random.choice(candidates)

    return all_in_act[0]


def _is_valid_act_problem(registry: CurriculumRegistry, act_slug: str, slug: str | None) -> bool:
    if not slug:
        return False
    prob = registry.get_problem(slug)
    return prob is not None and prob["act_slug"] == act_slug


def start_boss_session(
    conn: sqlite3.Connection,
    registry: CurriculumRegistry,
    act_slug: str,
    today: str | None = None,
) -> dict[str, Any]:
    """Load or resume a Boss Recall session (reload-safe across Stage 1 -> Stage 2)."""
    act = registry.get_act(act_slug)
    if act is None:
        raise ValueError(f"Unknown act: {act_slug!r}")

    today_str = _resolve_today(today)
    profile = db.get_profile(conn)
    problem_map = db.get_all_problem_progress(conn)
    act_problems = registry.problems_for_act(act_slug)
    solved_count = sum(
        1 for p in act_problems if problem_map.get(p["slug"], {}).get("status") == "solved"
    )
    threshold = _act_unlock_threshold(len(act_problems))
    boss_unlocked = bool(profile["free_roam"]) or (
        len(act_problems) > 0 and solved_count >= threshold
    )

    bp = db.get_boss_progress(conn, act_slug)
    stage1_passed = bool(bp["stage1_passed"])
    active_slug: str | None = bp["active_cold_problem_slug"]
    cold_problem: dict[str, Any] | None = None

    if stage1_passed:
        if not _is_valid_act_problem(registry, act_slug, active_slug):
            active_slug = _select_cold_problem_slug(conn, registry, act_slug)
            bp = db.upsert_boss_progress(
                conn, act_slug, active_cold_problem_slug=active_slug
            )
        prob = registry.get_problem(active_slug)
        assert prob is not None
        cold_problem = _build_cold_problem_payload(prob)
    else:
        active_slug = None

    boss_due = (
        bool(bp["passed"])
        and bp["next_review_at"] is not None
        and bp["next_review_at"] <= today_str
    )

    return {
        "act_slug": act_slug,
        "act_title": act["title"],
        "stage": 2 if stage1_passed else 1,
        "stage1_passed": stage1_passed,
        "passed": bool(bp["passed"]),
        "boss_unlocked": boss_unlocked,
        "boss_due": boss_due,
        "best_quiz_score": int(bp["best_quiz_score"]),
        "attempts": int(bp["attempts"]),
        "review_count": int(bp["review_count"]),
        "passed_at": bp["passed_at"],
        "next_review_at": bp["next_review_at"],
        "quiz_questions": _sanitize_quiz_questions(act),
        "active_cold_problem_slug": active_slug,
        "cold_problem": cold_problem,
    }


def grade_boss_quiz(
    conn: sqlite3.Connection,
    registry: CurriculumRegistry,
    act_slug: str,
    answers: list[int],
) -> dict[str, Any]:
    """Grade Boss Stage 1 quiz (>= 2/3 passes) and persist Stage 2 cold problem on pass."""
    act = registry.get_act(act_slug)
    if act is None:
        raise ValueError(f"Unknown act: {act_slug!r}")

    quiz = act["boss_quiz"]
    if len(answers) != len(quiz):
        raise ValueError(f"Expected {len(quiz)} quiz answers, got {len(answers)}.")

    results: list[dict[str, Any]] = []
    score = 0
    for q, ans in zip(quiz, answers):
        is_correct = int(ans) == int(q["correct_index"])
        if is_correct:
            score += 1
        results.append(
            {
                "id": q["id"],
                "selected_index": int(ans),
                "correct_index": int(q["correct_index"]),
                "correct": is_correct,
                "explanation": q["explanation"],
            }
        )

    passed_quiz = score >= BOSS_QUIZ_PASS_THRESHOLD
    bp = db.get_boss_progress(conn, act_slug)
    best_score = max(int(bp["best_quiz_score"]), score)

    active_slug: str | None = bp["active_cold_problem_slug"]
    cold_problem: dict[str, Any] | None = None

    if passed_quiz:
        if not _is_valid_act_problem(registry, act_slug, active_slug):
            active_slug = _select_cold_problem_slug(conn, registry, act_slug)
        bp = db.upsert_boss_progress(
            conn,
            act_slug,
            stage1_passed=1,
            best_quiz_score=best_score,
            active_cold_problem_slug=active_slug,
        )
        prob = registry.get_problem(active_slug)
        assert prob is not None
        cold_problem = _build_cold_problem_payload(prob)
    else:
        bp = db.upsert_boss_progress(conn, act_slug, best_quiz_score=best_score)
        if bp["stage1_passed"] and _is_valid_act_problem(registry, act_slug, active_slug):
            prob = registry.get_problem(active_slug)
            assert prob is not None
            cold_problem = _build_cold_problem_payload(prob)
        else:
            active_slug = None

    return {
        "act_slug": act_slug,
        "score": score,
        "total": len(quiz),
        "pass_threshold": BOSS_QUIZ_PASS_THRESHOLD,
        "passed": passed_quiz,
        "stage1_passed": bool(bp["stage1_passed"]),
        "best_quiz_score": int(bp["best_quiz_score"]),
        "results": results,
        "active_cold_problem_slug": active_slug,
        "cold_problem": cold_problem,
    }


def retry_boss_stage2(
    conn: sqlite3.Connection,
    registry: CurriculumRegistry,
    act_slug: str,
) -> dict[str, Any]:
    """Pick a fresh Stage 2 cold problem without resetting Stage 1 pass state."""
    act = registry.get_act(act_slug)
    if act is None:
        raise ValueError(f"Unknown act: {act_slug!r}")

    bp = db.get_boss_progress(conn, act_slug)
    if not bp["stage1_passed"]:
        raise ValueError("Stage 1 must be passed before retrying Stage 2.")

    current_slug = bp["active_cold_problem_slug"]
    new_slug = _select_cold_problem_slug(
        conn, registry, act_slug, exclude_slug=current_slug
    )
    db.upsert_boss_progress(conn, act_slug, active_cold_problem_slug=new_slug)

    prob = registry.get_problem(new_slug)
    assert prob is not None
    return {
        "act_slug": act_slug,
        "stage1_passed": True,
        "active_cold_problem_slug": new_slug,
        "cold_problem": _build_cold_problem_payload(prob),
    }


def complete_boss_cold_solve(
    conn: sqlite3.Connection,
    registry: CurriculumRegistry,
    act_slug: str,
    passed: bool,
    today: str | None = None,
) -> dict[str, Any]:
    """Record Stage 2 attempt, award spaced-repetition XP on clear, and update clean_mastery."""
    act = registry.get_act(act_slug)
    if act is None:
        raise ValueError(f"Unknown act: {act_slug!r}")

    today_str = _resolve_today(today)
    today_date = _parse_iso_date(today_str)
    bp = db.get_boss_progress(conn, act_slug)
    profile = db.get_profile(conn)
    new_attempts = int(bp["attempts"]) + 1

    if not passed:
        bp = db.upsert_boss_progress(conn, act_slug, attempts=new_attempts)
        lvl_info = level_and_rank_for_xp(int(profile["xp"]))
        return {
            "passed": False,
            "reward_type": "none",
            "xp_gained": 0,
            "base_xp": 0,
            "clean_bonus": 0,
            "streak_bonus": 0,
            "penalty_pct": 0,
            "leveled_up": False,
            "new_level": lvl_info["level"],
            "new_rank": lvl_info["rank"],
            "unlocked_acts": [],
            "clean_mastery": False,
            "boss_progress": bp,
        }

    # Restore clean_mastery on the cold-solved problem if it was already solved
    active_slug = bp["active_cold_problem_slug"]
    restored_clean_mastery = False
    if active_slug:
        pp = db.get_problem_progress(conn, active_slug)
        if pp["status"] == "solved":
            db.upsert_problem_progress(conn, active_slug, clean_mastery=1)
            restored_clean_mastery = True

    is_first_clear = not bool(bp["passed"])
    is_due_review = (
        bool(bp["passed"])
        and bp["next_review_at"] is not None
        and bp["next_review_at"] <= today_str
    )

    if is_first_clear:
        reward_type = "first_clear"
        xp_gained = BOSS_FIRST_CLEAR_XP
        new_review_count = 0
        next_review_at = (today_date + timedelta(days=2)).isoformat()
        passed_at = _utc_now_iso()
        profile = update_streak_and_sprint_start(conn, today_str)
        db.record_daily_activity(conn, today_str, bosses=1, xp=xp_gained)
    elif is_due_review:
        reward_type = "due_review"
        xp_gained = BOSS_REVIEW_CLEAR_XP
        new_review_count = int(bp["review_count"]) + 1
        interval_days = 4 if new_review_count == 1 else 7
        next_review_at = (today_date + timedelta(days=interval_days)).isoformat()
        passed_at = bp["passed_at"] or _utc_now_iso()
        profile = update_streak_and_sprint_start(conn, today_str)
        db.record_daily_activity(conn, today_str, bosses=1, xp=xp_gained)
    else:
        reward_type = "early_repeat"
        xp_gained = 0
        new_review_count = int(bp["review_count"])
        next_review_at = bp["next_review_at"]
        passed_at = bp["passed_at"]

    old_level = level_and_rank_for_xp(int(profile["xp"]))["level"]
    new_xp = int(profile["xp"]) + xp_gained
    new_lvl_info = level_and_rank_for_xp(new_xp)

    if xp_gained > 0:
        db.update_profile(conn, xp=new_xp, level=new_lvl_info["level"])

    bp = db.upsert_boss_progress(
        conn,
        act_slug,
        passed=1,
        stage1_passed=0,
        active_cold_problem_slug=None,
        attempts=new_attempts,
        review_count=new_review_count,
        passed_at=passed_at,
        next_review_at=next_review_at,
    )

    return {
        "passed": True,
        "reward_type": reward_type,
        "xp_gained": xp_gained,
        "base_xp": xp_gained,
        "clean_bonus": 0,
        "streak_bonus": 0,
        "penalty_pct": 0,
        "leveled_up": new_lvl_info["level"] > old_level,
        "new_level": new_lvl_info["level"],
        "new_rank": new_lvl_info["rank"],
        "unlocked_acts": [],
        "clean_mastery": restored_clean_mastery,
        "boss_progress": bp,
    }
