from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, HTTPException

from backend import db, gamification
from backend.models import ResetAllIn, SettingsPatchIn
from backend.routes import format_profile, get_db_path, get_registry
from curriculum.registry import CurriculumRegistry

router = APIRouter(prefix="/api", tags=["campaign"])


@router.get("/campaign")
def get_campaign(
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    with db.get_connection(db_path) as conn:
        return gamification.compute_campaign_state(conn, registry)


@router.get("/sprint")
def get_sprint(
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    with db.get_connection(db_path) as conn:
        state = gamification.compute_campaign_state(conn, registry)
    return {
        "sprint": state["sprint"],
        "due_boss_recalls": state["due_boss_recalls"],
        "profile": state["profile"],
    }


@router.post("/settings")
def update_settings(
    payload: SettingsPatchIn,
    db_path: Path = Depends(get_db_path),
) -> dict[str, Any]:
    updates: dict[str, Any] = {}
    if payload.free_roam is not None:
        updates["free_roam"] = payload.free_roam
    if payload.editor_font_size is not None:
        updates["editor_font_size"] = payload.editor_font_size

    with db.get_connection(db_path) as conn:
        profile = db.update_profile(conn, **updates) if updates else db.get_profile(conn)
    return format_profile(profile)


@router.post("/settings/reset-sprint")
def reset_sprint(
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    today_str = date.today().isoformat()
    with db.get_connection(db_path) as conn:
        db.reset_sprint_timer(conn, today_str)
        return gamification.compute_campaign_state(conn, registry, today=today_str)


@router.post("/settings/reset-all")
def reset_all(
    payload: ResetAllIn,
    db_path: Path = Depends(get_db_path),
    registry: CurriculumRegistry = Depends(get_registry),
) -> dict[str, Any]:
    if payload.confirm != "RESET":
        raise HTTPException(
            status_code=400,
            detail="Confirmation must be the exact string 'RESET'.",
        )
    with db.get_connection(db_path) as conn:
        db.reset_all_progress(conn)
        return gamification.compute_campaign_state(conn, registry)
