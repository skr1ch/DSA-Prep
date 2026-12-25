from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException

from backend import db, gamification, runner
from backend.models import DraftIn, NotesIn, RunRequest
from backend.routes import get_db_path, get_registry
from curriculum.registry import CurriculumRegistry

router = APIRouter(prefix="/api/problems", tags=["problems"])


class ProblemRunIn(RunRequest):
    mode: Literal["run", "custom"] = "run"


def _require_problem(registry: CurriculumRegistry, slug: str) -> dict[str, Any]:
    prob = registry.get_problem(slug)
    if prob is None:
        raise HTTPException(status_code=404, detail=f"Problem '{slug}' not found.")
    return prob


@router.get("/{slug}")
def get_problem_detail(
    slug: str,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    prob = _require_problem(registry, slug)
    act = registry.get_act(prob["act_slug"])
    assert act is not None

    with db.get_connection(db_path) as conn:
        pp = db.get_problem_progress(conn, slug)
        recent_submissions = db.list_submissions(conn, slug, limit=10)

    hints_revealed = int(pp["hints_revealed"])
    solution_peeked = bool(pp["solution_peeked"])
    is_solved = pp["status"] == "solved"
    solution = prob["solution"] if (is_solved or solution_peeked) else None

    return {
        "id": prob["id"],
        "slug": prob["slug"],
        "title": prob["title"],
        "act_slug": prob["act_slug"],
        "order": prob["order"],
        "difficulty": prob["difficulty"],
        "pattern_tags": prob["pattern_tags"],
        "statement": prob["statement"],
        "examples": prob["examples"],
        "constraints": prob["constraints"],
        "starter_code": prob["starter_code"],
        "method_name": prob.get("method_name"),
        "runner_type": prob["runner_type"],
        "visible_tests": prob["visible_tests"],
        "act": {
            "order": act["order"],
            "slug": act["slug"],
            "title": act["title"],
            "short_title": act["short_title"],
            "briefing": act["briefing"],
        },
        "prev_slug": registry.prev_problem_slug(slug),
        "next_slug": registry.next_problem_slug(slug),
        "code_draft": pp["code_draft"],
        "notes_md": pp["notes_md"] or "",
        "status": pp["status"],
        "attempts": int(pp["attempts"]),
        "hints_revealed": hints_revealed,
        "total_hints": len(prob["hints"]),
        "hints": prob["hints"][:hints_revealed],
        "solution_peeked": solution_peeked,
        "clean_mastery": bool(pp["clean_mastery"]),
        "xp_earned": int(pp["xp_earned"]),
        "best_runtime_ms": pp["best_runtime_ms"],
        "solved_at": pp["solved_at"],
        "solution": solution,
        "recent_submissions": recent_submissions,
    }


@router.post("/{slug}/run")
def run_problem_code(
    slug: str,
    payload: ProblemRunIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    prob = _require_problem(registry, slug)
    result = runner.run_problem(
        prob,
        payload.code,
        mode=payload.mode,
        custom_input=payload.custom_input,
    )
    with db.get_connection(db_path) as conn:
        db.upsert_problem_progress(conn, slug, code_draft=payload.code)
    result["reward"] = None
    return result


@router.post("/{slug}/submit")
def submit_problem_code(
    slug: str,
    payload: DraftIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    prob = _require_problem(registry, slug)
    result = runner.run_problem(prob, payload.code, mode="submit")

    with db.get_connection(db_path) as conn:
        db.insert_submission(
            conn,
            {
                "problem_slug": slug,
                "status": result["status"],
                "passed_count": result["passed_count"],
                "total_count": result["total_count"],
                "runtime_ms": result["total_runtime_ms"],
                "peak_memory_kb": result["peak_memory_kb"],
                "code": payload.code,
            },
        )
        if result["status"] == "accepted":
            reward = gamification.award_problem_solve(
                conn,
                registry,
                slug,
                result["total_runtime_ms"],
                payload.code,
            )
            result["reward"] = reward
        else:
            existing = db.get_problem_progress(conn, slug)
            if existing["status"] != "solved":
                db.upsert_problem_progress(
                    conn,
                    slug,
                    status="attempted",
                    attempts=int(existing["attempts"]) + 1,
                    code_draft=payload.code,
                )
            else:
                db.upsert_problem_progress(conn, slug, code_draft=payload.code)
            result["reward"] = None

    return result


@router.post("/{slug}/hint")
def reveal_problem_hint(
    slug: str,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    prob = _require_problem(registry, slug)
    max_hints = len(prob["hints"])

    with db.get_connection(db_path) as conn:
        pp = db.get_problem_progress(conn, slug)
        new_revealed = min(max_hints, int(pp["hints_revealed"]) + 1)
        if new_revealed != int(pp["hints_revealed"]):
            pp = db.upsert_problem_progress(conn, slug, hints_revealed=new_revealed)

    _, breakdown = gamification.calculate_problem_xp(
        difficulty=prob["difficulty"],
        hints_revealed=new_revealed,
        solution_peeked=bool(pp["solution_peeked"]),
        attempts_before_solve=0,
        streak_days=1,
    )

    return {
        "slug": slug,
        "hints_revealed": new_revealed,
        "total_hints": max_hints,
        "hints": prob["hints"][:new_revealed],
        "penalty_pct": breakdown["penalty_pct"],
    }


@router.post("/{slug}/solution")
def reveal_problem_solution(
    slug: str,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    prob = _require_problem(registry, slug)

    with db.get_connection(db_path) as conn:
        pp = db.get_problem_progress(conn, slug)
        if pp["status"] == "solved":
            penalty_applied = False
            solution_peeked = bool(pp["solution_peeked"])
        else:
            db.upsert_problem_progress(conn, slug, solution_peeked=1)
            penalty_applied = True
            solution_peeked = True

    return {
        "slug": slug,
        "solution": prob["solution"],
        "solution_peeked": solution_peeked,
        "penalty_applied": penalty_applied,
    }


@router.post("/{slug}/draft")
def save_problem_draft(
    slug: str,
    payload: DraftIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    _require_problem(registry, slug)
    with db.get_connection(db_path) as conn:
        pp = db.upsert_problem_progress(conn, slug, code_draft=payload.code)
    return {"slug": slug, "saved": True, "code_draft": pp["code_draft"]}


@router.post("/{slug}/notes")
def save_problem_notes(
    slug: str,
    payload: NotesIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    _require_problem(registry, slug)
    with db.get_connection(db_path) as conn:
        pp = db.upsert_problem_progress(conn, slug, notes_md=payload.notes_md)
    return {"slug": slug, "saved": True, "notes_md": pp["notes_md"]}
