from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import threading
import webbrowser
from pathlib import Path
from typing import Sequence

import uvicorn

from backend import db
from backend.main import create_app

PROJECT_ROOT = Path(__file__).resolve().parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"
FRONTEND_DIST = FRONTEND_DIR / "dist"


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Launch Codex Forge — Local NeetCode 150 DSA Sprint IDE."
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Bind address (default: 127.0.0.1).",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8765,
        help="Port to serve on (default: 8765).",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Do not automatically open the browser on launch.",
    )
    parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable Uvicorn auto-reload for backend development.",
    )
    parser.add_argument(
        "--db-path",
        type=Path,
        default=None,
        help="Optional custom SQLite database path (default: data/progress.db).",
    )
    return parser.parse_args(argv)


def ensure_frontend_built(
    frontend_dir: Path = FRONTEND_DIR,
    dist_dir: Path = FRONTEND_DIST,
) -> bool:
    """Ensure frontend/dist/index.html exists, building via npm if node_modules is installed."""
    if (dist_dir / "index.html").is_file():
        return True

    node_modules = frontend_dir / "node_modules"
    package_json = frontend_dir / "package.json"
    if node_modules.is_dir() and package_json.is_file():
        npm_bin = shutil.which("npm.cmd") or shutil.which("npm")
        if npm_bin is not None:
            print("[Codex Forge] Building frontend/dist with npm run build...")
            res = subprocess.run([npm_bin, "run", "build"], cwd=str(frontend_dir), check=False)
            if res.returncode == 0 and (dist_dir / "index.html").is_file():
                print("[Codex Forge] Frontend build complete.")
                return True
            print(
                "[Codex Forge] Warning: 'npm run build' failed. "
                "Continuing with API-only mode.",
                file=sys.stderr,
            )
            return False

    print(
        "[Codex Forge] Frontend build not found at frontend/dist.\n"
        "  To build the UI once: cd frontend && npm install && npm run build\n"
        "  Or run Vite dev server separately on http://127.0.0.1:5173\n"
        "  Starting backend API server anyway..."
    )
    return False


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    db_path = args.db_path if args.db_path is not None else (PROJECT_ROOT / db.DEFAULT_DB_PATH)
    db.init_db(db_path)

    ensure_frontend_built()

    url = f"http://{args.host}:{args.port}"
    print(f"[Codex Forge] Serving on {url} (DB: {db_path})")

    if not args.no_browser:
        timer = threading.Timer(1.0, webbrowser.open, args=[url])
        timer.daemon = True
        timer.start()

    if args.reload:
        uvicorn.run(
            "backend.main:app",
            host=args.host,
            port=args.port,
            reload=True,
        )
    else:
        app = create_app(db_path=db_path)
        uvicorn.run(app, host=args.host, port=args.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
