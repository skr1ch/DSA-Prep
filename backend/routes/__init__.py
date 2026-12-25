from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import Request

from backend import gamification
from curriculum.registry import CurriculumRegistry


def get_db_path(request: Request) -> Path:
    return request.app.state.db_path


def get_registry(request: Request) -> CurriculumRegistry:
    return request.app.state.registry


def format_profile(profile: dict[str, Any]) -> dict[str, Any]:
    lvl_info = gamification.level_and_rank_for_xp(int(profile["xp"]))
    return {
        "xp": lvl_info["xp"],
        "level": lvl_info["level"],
        "rank": lvl_info["rank"],
        "streak_days": int(profile["streak_days"]),
        "last_active_date": profile["last_active_date"],
        "sprint_start_date": profile["sprint_start_date"],
        "free_roam": bool(profile["free_roam"]),
        "editor_font_size": int(profile["editor_font_size"]),
        "xp_current_level": lvl_info["current_level_xp"],
        "xp_next_level": lvl_info["next_level_xp"],
        "progress_pct": lvl_info["progress_pct"],
    }
