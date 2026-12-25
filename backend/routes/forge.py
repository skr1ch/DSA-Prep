from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, HTTPException

from backend import db, gamification, runner
from backend.models import DraftIn, ForgeRunIn
from backend.routes import get_db_path, get_registry
from curriculum.registry import CurriculumRegistry

router = APIRouter(prefix="/api/forge", tags=["forge"])


def _require_lesson(registry: CurriculumRegistry, slug: str) -> dict[str, Any]:
    lesson = registry.get_forge(slug)
    if lesson is None:
        raise HTTPException(status_code=404, detail=f"Forge lesson '{slug}' not found.")
    return lesson


@router.get("")
def list_forge_lessons(
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> list[dict[str, Any]]:
    with db.get_connection(db_path) as conn:
        progress_map = db.get_all_forge_progress(conn)

    items: list[dict[str, Any]] = []
    for lesson in registry.forge_lessons:
        fp = progress_map.get(lesson["slug"])
        items.append(
            {
                "order": lesson["order"],
                "slug": lesson["slug"],
                "title": lesson["title"],
                "summary": lesson["summary"],
                "xp": int(lesson.get("xp", gamification.FORGE_DEFAULT_XP)),
                "completed": bool(fp and fp["completed"]),
                "xp_earned": int(fp["xp_earned"]) if fp else 0,
                "completed_at": fp["completed_at"] if fp else None,
                "has_draft": bool(fp and fp["code_draft"] is not None),
            }
        )
    return items


@router.get("/{slug}")
def get_forge_lesson(
    slug: str,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    lesson = _require_lesson(registry, slug)
    with db.get_connection(db_path) as conn:
        fp = db.get_forge_progress(conn, slug)

    return {
        "order": lesson["order"],
        "slug": lesson["slug"],
        "title": lesson["title"],
        "summary": lesson["summary"],
        "monograph": lesson["monograph"],
        "comparison_note": lesson["comparison_note"],
        "syntax_reference": lesson["syntax_reference"],
        "xp": int(lesson.get("xp", gamification.FORGE_DEFAULT_XP)),
        "starter_code": lesson["starter_code"],
        "solution_code": lesson["solution_code"],
        "tests": [
            {"name": t["name"], "description": t.get("description", "")}
            for t in lesson.get("tests", [])
        ],
        "code_draft": fp["code_draft"],
        "completed": bool(fp["completed"]),
        "xp_earned": int(fp["xp_earned"]),
        "completed_at": fp["completed_at"],
        "prev_slug": registry.prev_forge_slug(slug),
        "next_slug": registry.next_forge_slug(slug),
    }


@router.post("/{slug}/draft")
def save_forge_draft(
    slug: str,
    payload: DraftIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    _require_lesson(registry, slug)
    with db.get_connection(db_path) as conn:
        fp = db.upsert_forge_progress(conn, slug, code_draft=payload.code)
    return {"slug": slug, "saved": True, "code_draft": fp["code_draft"]}


@router.post("/{slug}/run")
def run_forge_lesson(
    slug: str,
    payload: ForgeRunIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    lesson = _require_lesson(registry, slug)
    result = runner.run_forge_drill(lesson, payload.code)

    with db.get_connection(db_path) as conn:
        if result["status"] == "accepted":
            reward = gamification.award_forge_completion(conn, registry, slug, payload.code)
            result["reward"] = reward
        else:
            db.upsert_forge_progress(conn, slug, code_draft=payload.code)
            result["reward"] = None

    return result
