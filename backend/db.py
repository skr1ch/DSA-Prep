from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

DEFAULT_DB_PATH = Path("data/progress.db")

_SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS profile (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    xp INTEGER NOT NULL DEFAULT 0,
    level INTEGER NOT NULL DEFAULT 1,
    streak_days INTEGER NOT NULL DEFAULT 0,
    last_active_date TEXT,
    sprint_start_date TEXT,
    free_roam INTEGER NOT NULL DEFAULT 0,
    editor_font_size INTEGER NOT NULL DEFAULT 14
);

CREATE TABLE IF NOT EXISTS forge_progress (
    slug TEXT PRIMARY KEY,
    completed INTEGER NOT NULL DEFAULT 0,
    xp_earned INTEGER NOT NULL DEFAULT 0,
    code_draft TEXT,
    completed_at TEXT
);

CREATE TABLE IF NOT EXISTS problem_progress (
    slug TEXT PRIMARY KEY,
    status TEXT NOT NULL DEFAULT 'unstarted',
    attempts INTEGER NOT NULL DEFAULT 0,
    hints_revealed INTEGER NOT NULL DEFAULT 0,
    solution_peeked INTEGER NOT NULL DEFAULT 0,
    clean_mastery INTEGER NOT NULL DEFAULT 0,
    xp_earned INTEGER NOT NULL DEFAULT 0,
    best_runtime_ms REAL,
    code_draft TEXT,
    notes_md TEXT DEFAULT '',
    solved_at TEXT
);

CREATE TABLE IF NOT EXISTS submissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    problem_slug TEXT NOT NULL,
    status TEXT NOT NULL,
    passed_count INTEGER NOT NULL,
    total_count INTEGER NOT NULL,
    runtime_ms REAL NOT NULL,
    peak_memory_kb REAL NOT NULL,
    code TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_submissions_slug_id
    ON submissions (problem_slug, id DESC);

CREATE TABLE IF NOT EXISTS boss_progress (
    act_slug TEXT PRIMARY KEY,
    passed INTEGER NOT NULL DEFAULT 0,
    stage1_passed INTEGER NOT NULL DEFAULT 0,
    best_quiz_score INTEGER NOT NULL DEFAULT 0,
    active_cold_problem_slug TEXT,
    attempts INTEGER NOT NULL DEFAULT 0,
    review_count INTEGER NOT NULL DEFAULT 0,
    passed_at TEXT,
    next_review_at TEXT
);

CREATE TABLE IF NOT EXISTS daily_activity (
    date TEXT PRIMARY KEY,
    lessons_completed INTEGER NOT NULL DEFAULT 0,
    problems_solved INTEGER NOT NULL DEFAULT 0,
    bosses_cleared INTEGER NOT NULL DEFAULT 0,
    xp_earned INTEGER NOT NULL DEFAULT 0
);

INSERT OR IGNORE INTO profile (id) VALUES (1);
"""

_PROFILE_FIELDS = frozenset(
    {
        "xp",
        "level",
        "streak_days",
        "last_active_date",
        "sprint_start_date",
        "free_roam",
        "editor_font_size",
    }
)

_FORGE_FIELDS = frozenset(
    {
        "completed",
        "xp_earned",
        "code_draft",
        "completed_at",
    }
)

_PROBLEM_FIELDS = frozenset(
    {
        "status",
        "attempts",
        "hints_revealed",
        "solution_peeked",
        "clean_mastery",
        "xp_earned",
        "best_runtime_ms",
        "code_draft",
        "notes_md",
        "solved_at",
    }
)

_BOSS_FIELDS = frozenset(
    {
        "passed",
        "stage1_passed",
        "best_quiz_score",
        "active_cold_problem_slug",
        "attempts",
        "review_count",
        "passed_at",
        "next_review_at",
    }
)


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _validate_fields(fields: dict[str, Any], allowed: frozenset[str], entity: str) -> None:
    invalid = set(fields.keys()) - allowed
    if invalid:
        raise ValueError(f"Unknown {entity} field(s): {sorted(invalid)}")


def _normalize_bools(fields: dict[str, Any], bool_cols: frozenset[str]) -> dict[str, Any]:
    normalized = dict(fields)
    for col in bool_cols:
        if col in normalized and isinstance(normalized[col], bool):
            normalized[col] = int(normalized[col])
    return normalized


def init_db(db_path: Path | None = None) -> None:
    """Initialize SQLite schema and default profile row idempotently."""
    path = Path(db_path) if db_path is not None else DEFAULT_DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.executescript(_SCHEMA_SQL)
        conn.commit()
    finally:
        conn.close()


@contextmanager
def get_connection(db_path: Path | None = None) -> Iterator[sqlite3.Connection]:
    """Open a SQLite connection with sqlite3.Row factory, auto-commit, and close."""
    path = Path(db_path) if db_path is not None else DEFAULT_DB_PATH
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def get_profile(conn: sqlite3.Connection) -> dict[str, Any]:
    row = conn.execute("SELECT * FROM profile WHERE id = 1").fetchone()
    if row is None:
        conn.execute("INSERT OR IGNORE INTO profile (id) VALUES (1)")
        row = conn.execute("SELECT * FROM profile WHERE id = 1").fetchone()
    return dict(row)


def update_profile(conn: sqlite3.Connection, **fields: Any) -> dict[str, Any]:
    _validate_fields(fields, _PROFILE_FIELDS, "profile")
    if not fields:
        return get_profile(conn)
    clean = _normalize_bools(fields, frozenset({"free_roam"}))
    assignments = ", ".join(f"{col} = ?" for col in clean)
    values = list(clean.values())
    conn.execute(f"UPDATE profile SET {assignments} WHERE id = 1", values)
    return get_profile(conn)


def get_all_forge_progress(conn: sqlite3.Connection) -> dict[str, dict[str, Any]]:
    rows = conn.execute("SELECT * FROM forge_progress").fetchall()
    return {row["slug"]: dict(row) for row in rows}


def get_forge_progress(conn: sqlite3.Connection, slug: str) -> dict[str, Any]:
    row = conn.execute("SELECT * FROM forge_progress WHERE slug = ?", (slug,)).fetchone()
    if row is None:
        return {
            "slug": slug,
            "completed": 0,
            "xp_earned": 0,
            "code_draft": None,
            "completed_at": None,
        }
    return dict(row)


def upsert_forge_progress(conn: sqlite3.Connection, slug: str, **fields: Any) -> dict[str, Any]:
    _validate_fields(fields, _FORGE_FIELDS, "forge_progress")
    clean = _normalize_bools(fields, frozenset({"completed"}))
    if not clean:
        conn.execute("INSERT OR IGNORE INTO forge_progress (slug) VALUES (?)", (slug,))
        return get_forge_progress(conn, slug)
    cols = ["slug", *clean.keys()]
    placeholders = ", ".join("?" for _ in cols)
    updates = ", ".join(f"{col} = excluded.{col}" for col in clean)
    conn.execute(
        f"INSERT INTO forge_progress ({', '.join(cols)}) VALUES ({placeholders}) "
        f"ON CONFLICT(slug) DO UPDATE SET {updates}",
        [slug, *clean.values()],
    )
    return get_forge_progress(conn, slug)


def get_all_problem_progress(conn: sqlite3.Connection) -> dict[str, dict[str, Any]]:
    rows = conn.execute("SELECT * FROM problem_progress").fetchall()
    return {row["slug"]: dict(row) for row in rows}


def get_problem_progress(conn: sqlite3.Connection, slug: str) -> dict[str, Any]:
    row = conn.execute("SELECT * FROM problem_progress WHERE slug = ?", (slug,)).fetchone()
    if row is None:
        return {
            "slug": slug,
            "status": "unstarted",
            "attempts": 0,
            "hints_revealed": 0,
            "solution_peeked": 0,
            "clean_mastery": 0,
            "xp_earned": 0,
            "best_runtime_ms": None,
            "code_draft": None,
            "notes_md": "",
            "solved_at": None,
        }
    return dict(row)


def upsert_problem_progress(conn: sqlite3.Connection, slug: str, **fields: Any) -> dict[str, Any]:
    _validate_fields(fields, _PROBLEM_FIELDS, "problem_progress")
    clean = _normalize_bools(fields, frozenset({"solution_peeked", "clean_mastery"}))
    if not clean:
        conn.execute("INSERT OR IGNORE INTO problem_progress (slug) VALUES (?)", (slug,))
        return get_problem_progress(conn, slug)
    cols = ["slug", *clean.keys()]
    placeholders = ", ".join("?" for _ in cols)
    updates = ", ".join(f"{col} = excluded.{col}" for col in clean)
    conn.execute(
        f"INSERT INTO problem_progress ({', '.join(cols)}) VALUES ({placeholders}) "
        f"ON CONFLICT(slug) DO UPDATE SET {updates}",
        [slug, *clean.values()],
    )
    return get_problem_progress(conn, slug)


def insert_submission(conn: sqlite3.Connection, record: dict[str, Any]) -> int:
    created_at = record.get("created_at") or _utc_now_iso()
    cur = conn.execute(
        """
        INSERT INTO submissions (
            problem_slug, status, passed_count, total_count,
            runtime_ms, peak_memory_kb, code, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            record["problem_slug"],
            record["status"],
            int(record["passed_count"]),
            int(record["total_count"]),
            float(record["runtime_ms"]),
            float(record["peak_memory_kb"]),
            str(record["code"]),
            created_at,
        ),
    )
    return int(cur.lastrowid)


def list_submissions(
    conn: sqlite3.Connection, slug: str, limit: int = 10
) -> list[dict[str, Any]]:
    rows = conn.execute(
        "SELECT * FROM submissions WHERE problem_slug = ? ORDER BY id DESC LIMIT ?",
        (slug, limit),
    ).fetchall()
    return [dict(row) for row in rows]


def get_all_boss_progress(conn: sqlite3.Connection) -> dict[str, dict[str, Any]]:
    rows = conn.execute("SELECT * FROM boss_progress").fetchall()
    return {row["act_slug"]: dict(row) for row in rows}


def get_boss_progress(conn: sqlite3.Connection, act_slug: str) -> dict[str, Any]:
    row = conn.execute("SELECT * FROM boss_progress WHERE act_slug = ?", (act_slug,)).fetchone()
    if row is None:
        return {
            "act_slug": act_slug,
            "passed": 0,
            "stage1_passed": 0,
            "best_quiz_score": 0,
            "active_cold_problem_slug": None,
            "attempts": 0,
            "review_count": 0,
            "passed_at": None,
            "next_review_at": None,
        }
    return dict(row)


def upsert_boss_progress(
    conn: sqlite3.Connection, act_slug: str, **fields: Any
) -> dict[str, Any]:
    _validate_fields(fields, _BOSS_FIELDS, "boss_progress")
    clean = _normalize_bools(fields, frozenset({"passed", "stage1_passed"}))
    if not clean:
        conn.execute("INSERT OR IGNORE INTO boss_progress (act_slug) VALUES (?)", (act_slug,))
        return get_boss_progress(conn, act_slug)
    cols = ["act_slug", *clean.keys()]
    placeholders = ", ".join("?" for _ in cols)
    updates = ", ".join(f"{col} = excluded.{col}" for col in clean)
    conn.execute(
        f"INSERT INTO boss_progress ({', '.join(cols)}) VALUES ({placeholders}) "
        f"ON CONFLICT(act_slug) DO UPDATE SET {updates}",
        [act_slug, *clean.values()],
    )
    return get_boss_progress(conn, act_slug)


def record_daily_activity(
    conn: sqlite3.Connection,
    day: str,
    lessons: int = 0,
    problems: int = 0,
    bosses: int = 0,
    xp: int = 0,
) -> dict[str, Any]:
    conn.execute(
        """
        INSERT INTO daily_activity (
            date, lessons_completed, problems_solved, bosses_cleared, xp_earned
        ) VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(date) DO UPDATE SET
            lessons_completed = lessons_completed + excluded.lessons_completed,
            problems_solved = problems_solved + excluded.problems_solved,
            bosses_cleared = bosses_cleared + excluded.bosses_cleared,
            xp_earned = xp_earned + excluded.xp_earned
        """,
        (day, lessons, problems, bosses, xp),
    )
    return get_daily_activity(conn, day)


def get_daily_activity(conn: sqlite3.Connection, day: str) -> dict[str, Any]:
    row = conn.execute("SELECT * FROM daily_activity WHERE date = ?", (day,)).fetchone()
    if row is None:
        return {
            "date": day,
            "lessons_completed": 0,
            "problems_solved": 0,
            "bosses_cleared": 0,
            "xp_earned": 0,
        }
    return dict(row)


def get_all_daily_activity(conn: sqlite3.Connection) -> list[dict[str, Any]]:
    rows = conn.execute("SELECT * FROM daily_activity ORDER BY date ASC").fetchall()
    return [dict(row) for row in rows]


def reset_sprint_timer(conn: sqlite3.Connection, today: str) -> dict[str, Any]:
    """Reset sprint_start_date to today while preserving XP and all progress."""
    return update_profile(conn, sprint_start_date=today)


def reset_all_progress(conn: sqlite3.Connection) -> dict[str, Any]:
    """Wipe all progress tables and restore profile to defaults."""
    conn.execute("DELETE FROM forge_progress")
    conn.execute("DELETE FROM problem_progress")
    conn.execute("DELETE FROM submissions")
    conn.execute("DELETE FROM boss_progress")
    conn.execute("DELETE FROM daily_activity")
    conn.execute("DELETE FROM profile")
    conn.execute("INSERT INTO profile (id) VALUES (1)")
    return get_profile(conn)
