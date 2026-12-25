from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend import db
from backend.routes import acts, boss, campaign, forge, problems
from curriculum.registry import get_curriculum

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_DEFAULT_FRONTEND_DIST = _PROJECT_ROOT / "frontend" / "dist"


def create_app(
    db_path: Path | None = None,
    frontend_dist: Path | None = None,
) -> FastAPI:
    """Create and configure the Codex Forge FastAPI application."""
    resolved_db = Path(db_path) if db_path is not None else (_PROJECT_ROOT / db.DEFAULT_DB_PATH)
    resolved_dist = Path(frontend_dist) if frontend_dist is not None else _DEFAULT_FRONTEND_DIST

    db.init_db(resolved_db)
    registry = get_curriculum()

    app = FastAPI(title="Codex Forge DSA IDE", version="1.0.0")
    app.state.db_path = resolved_db
    app.state.registry = registry

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/api/health", tags=["health"])
    def health() -> dict[str, Any]:
        return {
            "status": "ok",
            "problems_count": len(registry.problems),
            "forge_count": len(registry.forge_lessons),
        }

    app.include_router(campaign.router)
    app.include_router(forge.router)
    app.include_router(acts.router)
    app.include_router(problems.router)
    app.include_router(boss.router)

    index_file = resolved_dist / "index.html"
    if resolved_dist.is_dir() and index_file.is_file():
        assets_dir = resolved_dist / "assets"
        if assets_dir.is_dir():
            app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")

        dist_root = resolved_dist.resolve()

        @app.get("/{full_path:path}", include_in_schema=False)
        def serve_spa(full_path: str) -> FileResponse:
            if full_path == "api" or full_path.startswith("api/"):
                raise HTTPException(status_code=404, detail="API endpoint not found.")
            if full_path:
                candidate = (dist_root / full_path).resolve()
                if candidate.is_relative_to(dist_root) and candidate.is_file():
                    return FileResponse(candidate)
            return FileResponse(index_file)
    else:

        @app.get("/", include_in_schema=False)
        def api_only_root() -> dict[str, str]:
            return {
                "status": "ok",
                "message": "Codex Forge API is running. Build frontend/dist to serve the UI.",
            }

    return app


app = create_app()
