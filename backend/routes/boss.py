from __future__ import annotations

import math
import sqlite3
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, HTTPException

from backend import db, gamification, runner
from backend.models import BossCodeSubmitIn, BossQuizSubmitIn
from backend.routes import get_db_path, get_registry
from curriculum.registry import CurriculumRegistry

router = APIRouter(prefix="/api/boss", tags=["boss"])


def _require_unlocked_act(
    conn: sqlite3.Connection, registry: CurriculumRegistry, act_slug: str
) -> dict[str, Any]:
    act = registry.get_act(act_slug)
    if act is None:
        raise HTTPException(status_code=404, detail=f"Act '{act_slug}' not found.")

    profile = db.get_profile(conn)
    if profile["free_roam"]:
        return act

    act_problems = registry.problems_for_act(act_slug)
    total = len(act_problems)
    threshold = max(1, math.ceil(0.6 * total)) if total > 0 else 0
    problem_map = db.get_all_problem_progress(conn)
    solved_count = sum(
        1 for p in act_problems if problem_map.get(p["slug"], {}).get("status") == "solved"
    )
    if not (total > 0 and solved_count >= threshold):
        raise HTTPException(
            status_code=403,
            detail=(
                f"Boss Recall for '{act['title']}' is locked. "
                f"Solve at least {threshold}/{total} problems or enable Free Roam."
            ),
        )
    return act


@router.get("/{act_slug}")
def get_boss_session(
    act_slug: str,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    with db.get_connection(db_path) as conn:
        _require_unlocked_act(conn, registry, act_slug)
        return gamification.start_boss_session(conn, registry, act_slug)


@router.post("/{act_slug}/quiz")
def submit_boss_quiz(
    act_slug: str,
    payload: BossQuizSubmitIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    with db.get_connection(db_path) as conn:
        _require_unlocked_act(conn, registry, act_slug)
        try:
            return gamification.grade_boss_quiz(conn, registry, act_slug, payload.answers)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/{act_slug}/retry-stage2")
def retry_boss_stage2(
    act_slug: str,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    with db.get_connection(db_path) as conn:
        _require_unlocked_act(conn, registry, act_slug)
        try:
            return gamification.retry_boss_stage2(conn, registry, act_slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/{act_slug}/run-code")
def run_boss_code(
    act_slug: str,
    payload: BossCodeSubmitIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    with db.get_connection(db_path) as conn:
        _require_unlocked_act(conn, registry, act_slug)
        bp = db.get_boss_progress(conn, act_slug)
        active_slug = bp["active_cold_problem_slug"]
        if bp["stage1_passed"] != 1 or not active_slug:
            raise HTTPException(
                status_code=400,
                detail="Stage 1 quiz must be passed before running Stage 2 cold re-solve tests.",
            )
        cold_problem = registry.get_problem(active_slug)
        if cold_problem is None or cold_problem["act_slug"] != act_slug:
            raise HTTPException(
                status_code=400,
                detail="Active Stage 2 cold problem is invalid for this Act.",
            )

    result = runner.run_problem(cold_problem, payload.code, mode="run")
    result["reward"] = None
    return result


@router.post("/{act_slug}/submit-code")
def submit_boss_code(
    act_slug: str,
    payload: BossCodeSubmitIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    with db.get_connection(db_path) as conn:
        _require_unlocked_act(conn, registry, act_slug)
        bp = db.get_boss_progress(conn, act_slug)
        active_slug = bp["active_cold_problem_slug"]
        if bp["stage1_passed"] != 1 or not active_slug:
            raise HTTPException(
                status_code=400,
                detail="Stage 1 quiz must be passed before submitting Stage 2 cold re-solve code.",
            )
        cold_problem = registry.get_problem(active_slug)
        if cold_problem is None or cold_problem["act_slug"] != act_slug:
            raise HTTPException(
                status_code=400,
                detail="Active Stage 2 cold problem is invalid for this Act.",
            )

    run_result = runner.run_problem(cold_problem, payload.code, mode="submit")

    with db.get_connection(db_path) as conn:
        boss_result = gamification.complete_boss_cold_solve(
            conn,
            registry,
            act_slug,
            passed=(run_result["status"] == "accepted"),
        )

    reward: dict[str, Any] | None = None
    if boss_result["passed"]:
        reward = {
            "xp_gained": boss_result["xp_gained"],
            "base_xp": boss_result["base_xp"],
            "clean_bonus": boss_result["clean_bonus"],
            "streak_bonus": boss_result["streak_bonus"],
            "penalty_pct": boss_result["penalty_pct"],
            "leveled_up": boss_result["leveled_up"],
            "new_level": boss_result["new_level"],
            "new_rank": boss_result["new_rank"],
            "unlocked_acts": boss_result["unlocked_acts"],
            "clean_mastery": boss_result["clean_mastery"],
        }

    return {
        **run_result,
        "reward": reward,
        "boss_result": boss_result,
    }
