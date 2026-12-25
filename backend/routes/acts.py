from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, HTTPException

from backend import db, gamification
from backend.routes import get_db_path, get_registry
from curriculum.registry import CurriculumRegistry

router = APIRouter(prefix="/api/acts", tags=["acts"])


@router.get("/{slug}")
def get_act_detail(
    slug: str,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    act = registry.get_act(slug)
    if act is None:
        raise HTTPException(status_code=404, detail=f"Act '{slug}' not found.")

    with db.get_connection(db_path) as conn:
        campaign = gamification.compute_campaign_state(conn, registry)
        problem_map = db.get_all_problem_progress(conn)
        bp = db.get_boss_progress(conn, slug)

    act_summary = next(item for item in campaign["acts"] if item["slug"] == slug)

    problems_out: list[dict[str, Any]] = []
    for prob in registry.problems_for_act(slug):
        pp = problem_map.get(prob["slug"])
        problems_out.append(
            {
                "id": prob["id"],
                "slug": prob["slug"],
                "title": prob["title"],
                "order": prob["order"],
                "difficulty": prob["difficulty"],
                "pattern_tags": prob["pattern_tags"],
                "status": pp["status"] if pp else "unstarted",
                "clean_mastery": bool(pp["clean_mastery"]) if pp else False,
                "best_runtime_ms": pp["best_runtime_ms"] if pp else None,
                "xp_earned": int(pp["xp_earned"]) if pp else 0,
                "attempts": int(pp["attempts"]) if pp else 0,
                "hints_revealed": int(pp["hints_revealed"]) if pp else 0,
                "solution_peeked": bool(pp["solution_peeked"]) if pp else False,
            }
        )

    return {
        "order": act["order"],
        "slug": act["slug"],
        "title": act["title"],
        "short_title": act["short_title"],
        "prerequisites": list(act.get("prerequisites", [])),
        "sprint_day": act["sprint_day"],
        "briefing": act["briefing"],
        "unlocked": act_summary["unlocked"],
        "solved_count": act_summary["solved_count"],
        "total_count": act_summary["total_count"],
        "unlock_threshold": act_summary["unlock_threshold"],
        "mastery_tier": act_summary["mastery_tier"],
        "problems": problems_out,
        "boss": {
            "unlocked": act_summary["boss_unlocked"],
            "passed": act_summary["boss_passed"],
            "stage1_passed": act_summary["boss_stage1_passed"],
            "due": act_summary["boss_due"],
            "best_quiz_score": int(bp["best_quiz_score"]),
            "attempts": int(bp["attempts"]),
            "review_count": int(bp["review_count"]),
            "passed_at": bp["passed_at"],
            "next_review_at": bp["next_review_at"],
            "active_cold_problem_slug": bp["active_cold_problem_slug"],
        },
    }
