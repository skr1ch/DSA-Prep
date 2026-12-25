from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest
from pydantic import ValidationError

from backend import db
from backend.models import (
    BossCodeSubmitIn,
    BossQuizSubmitIn,
    DraftIn,
    ForgeRunIn,
    NotesIn,
    ProfileOut,
    ResetAllIn,
    RewardOut,
    RunRequest,
    RunResponse,
    RunStatus,
    SettingsPatchIn,
    TestCaseResult,
)


@pytest.fixture()
def temp_db(tmp_path: Path) -> Path:
    db_path = tmp_path / "data" / "progress.db"
    db.init_db(db_path)
    return db_path


def test_default_db_path() -> None:
    assert db.DEFAULT_DB_PATH == Path("data/progress.db")


def test_init_db_idempotent_wal_and_default_profile(temp_db: Path) -> None:
    # Calling init_db a second time must be idempotent and preserve existing state.
    with db.get_connection(temp_db) as conn:
        mode = conn.execute("PRAGMA journal_mode;").fetchone()[0]
        assert str(mode).lower() == "wal"

        profile = db.get_profile(conn)
        assert profile["id"] == 1
        assert profile["xp"] == 0
        assert profile["level"] == 1
        assert profile["streak_days"] == 0
        assert profile["last_active_date"] is None
        assert profile["sprint_start_date"] is None
        assert profile["free_roam"] == 0
        assert profile["editor_font_size"] == 14

        db.update_profile(conn, xp=250, level=3)

    db.init_db(temp_db)

    with db.get_connection(temp_db) as conn:
        profile = db.get_profile(conn)
        assert profile["xp"] == 250
        assert profile["level"] == 3


def test_update_profile_and_validation(temp_db: Path) -> None:
    with db.get_connection(temp_db) as conn:
        updated = db.update_profile(
            conn,
            xp=400,
            level=4,
            streak_days=3,
            last_active_date="2026-12-25",
            sprint_start_date="2026-12-23",
            free_roam=1,
            editor_font_size=16,
        )
        assert updated["xp"] == 400
        assert updated["level"] == 4
        assert updated["streak_days"] == 3
        assert updated["last_active_date"] == "2026-12-25"
        assert updated["sprint_start_date"] == "2026-12-23"
        assert updated["free_roam"] == 1
        assert updated["editor_font_size"] == 16

        with pytest.raises(ValueError):
            db.update_profile(conn, unknown_col=123)

        with pytest.raises(ValueError):
            db.update_profile(conn, id=2)


def test_forge_progress_default_and_upsert(temp_db: Path) -> None:
    with db.get_connection(temp_db) as conn:
        unseen = db.get_forge_progress(conn, "lesson-01")
        assert unseen == {
            "slug": "lesson-01",
            "completed": 0,
            "xp_earned": 0,
            "code_draft": None,
            "completed_at": None,
        }
        assert db.get_all_forge_progress(conn) == {}

        saved = db.upsert_forge_progress(
            conn,
            "lesson-01",
            code_draft="x = [1, 2, 3][::-1]",
        )
        assert saved["completed"] == 0
        assert saved["code_draft"] == "x = [1, 2, 3][::-1]"

        completed = db.upsert_forge_progress(
            conn,
            "lesson-01",
            completed=1,
            xp_earned=40,
            completed_at="2026-12-25T10:00:00Z",
        )
        assert completed["completed"] == 1
        assert completed["xp_earned"] == 40
        # Existing code_draft preserved on partial upsert
        assert completed["code_draft"] == "x = [1, 2, 3][::-1]"
        assert completed["completed_at"] == "2026-12-25T10:00:00Z"

        all_forge = db.get_all_forge_progress(conn)
        assert "lesson-01" in all_forge
        assert all_forge["lesson-01"]["xp_earned"] == 40

        with pytest.raises(ValueError):
            db.upsert_forge_progress(conn, "lesson-01", invalid_field=1)


def test_problem_progress_default_and_upsert(temp_db: Path) -> None:
    with db.get_connection(temp_db) as conn:
        unseen = db.get_problem_progress(conn, "two-sum")
        assert unseen == {
            "slug": "two-sum",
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

        row1 = db.upsert_problem_progress(
            conn,
            "two-sum",
            status="attempted",
            attempts=1,
            hints_revealed=1,
            notes_md="Use complement hash map.",
        )
        assert row1["status"] == "attempted"
        assert row1["hints_revealed"] == 1
        assert row1["notes_md"] == "Use complement hash map."

        row2 = db.upsert_problem_progress(
            conn,
            "two-sum",
            status="solved",
            attempts=2,
            clean_mastery=1,
            xp_earned=50,
            best_runtime_ms=1.42,
            solved_at="2026-12-25T11:00:00Z",
        )
        assert row2["status"] == "solved"
        assert row2["clean_mastery"] == 1
        assert row2["hints_revealed"] == 1
        assert row2["notes_md"] == "Use complement hash map."
        assert row2["best_runtime_ms"] == pytest.approx(1.42)

        all_probs = db.get_all_problem_progress(conn)
        assert set(all_probs.keys()) == {"two-sum"}
        assert all_probs["two-sum"]["clean_mastery"] == 1


def test_submissions_insert_and_newest_first(temp_db: Path) -> None:
    with db.get_connection(temp_db) as conn:
        id1 = db.insert_submission(
            conn,
            {
                "problem_slug": "two-sum",
                "status": "wrong_answer",
                "passed_count": 1,
                "total_count": 3,
                "runtime_ms": 2.5,
                "peak_memory_kb": 12.0,
                "code": "class Solution: pass",
                "created_at": "2026-12-25T10:00:00Z",
            },
        )
        id2 = db.insert_submission(
            conn,
            {
                "problem_slug": "two-sum",
                "status": "accepted",
                "passed_count": 3,
                "total_count": 3,
                "runtime_ms": 1.1,
                "peak_memory_kb": 10.5,
                "code": "class Solution:\n    def twoSum(self, nums, target): ...",
                "created_at": "2026-12-25T10:01:00Z",
            },
        )
        db.insert_submission(
            conn,
            {
                "problem_slug": "contains-duplicate",
                "status": "accepted",
                "passed_count": 4,
                "total_count": 4,
                "runtime_ms": 0.9,
                "peak_memory_kb": 9.0,
                "code": "pass",
            },
        )

        assert id2 > id1
        subs = db.list_submissions(conn, "two-sum", limit=10)
        assert len(subs) == 2
        assert subs[0]["id"] == id2
        assert subs[0]["status"] == "accepted"
        assert subs[1]["id"] == id1
        assert subs[1]["status"] == "wrong_answer"

        limited = db.list_submissions(conn, "two-sum", limit=1)
        assert len(limited) == 1
        assert limited[0]["id"] == id2


def test_boss_progress_default_and_upsert(temp_db: Path) -> None:
    with db.get_connection(temp_db) as conn:
        unseen = db.get_boss_progress(conn, "arrays-hashing")
        assert unseen == {
            "act_slug": "arrays-hashing",
            "passed": 0,
            "stage1_passed": 0,
            "best_quiz_score": 0,
            "active_cold_problem_slug": None,
            "attempts": 0,
            "review_count": 0,
            "passed_at": None,
            "next_review_at": None,
        }

        stage1 = db.upsert_boss_progress(
            conn,
            "arrays-hashing",
            stage1_passed=1,
            best_quiz_score=3,
            active_cold_problem_slug="group-anagrams",
            attempts=1,
        )
        assert stage1["stage1_passed"] == 1
        assert stage1["active_cold_problem_slug"] == "group-anagrams"

        cleared = db.upsert_boss_progress(
            conn,
            "arrays-hashing",
            passed=1,
            active_cold_problem_slug=None,
            review_count=1,
            passed_at="2026-12-25T12:00:00Z",
            next_review_at="2026-12-27",
        )
        assert cleared["passed"] == 1
        assert cleared["stage1_passed"] == 1
        assert cleared["active_cold_problem_slug"] is None
        assert cleared["review_count"] == 1
        assert cleared["next_review_at"] == "2026-12-27"

        all_boss = db.get_all_boss_progress(conn)
        assert all_boss["arrays-hashing"]["review_count"] == 1


def test_daily_activity_additive_accumulation(temp_db: Path) -> None:
    with db.get_connection(temp_db) as conn:
        empty = db.get_daily_activity(conn, "2026-12-25")
        assert empty == {
            "date": "2026-12-25",
            "lessons_completed": 0,
            "problems_solved": 0,
            "bosses_cleared": 0,
            "xp_earned": 0,
        }

        first = db.record_daily_activity(
            conn, "2026-12-25", lessons=2, problems=1, bosses=0, xp=130
        )
        assert first["lessons_completed"] == 2
        assert first["problems_solved"] == 1
        assert first["xp_earned"] == 130

        second = db.record_daily_activity(
            conn, "2026-12-25", lessons=1, problems=3, bosses=1, xp=490
        )
        assert second == {
            "date": "2026-12-25",
            "lessons_completed": 3,
            "problems_solved": 4,
            "bosses_cleared": 1,
            "xp_earned": 620,
        }

        db.record_daily_activity(conn, "2026-12-26", problems=2, xp=200)
        history = db.get_all_daily_activity(conn)
        assert [row["date"] for row in history] == ["2026-12-25", "2026-12-26"]
        assert history[0]["xp_earned"] == 620
        assert history[1]["xp_earned"] == 200


def test_reset_sprint_timer_and_reset_all_progress(temp_db: Path) -> None:
    with db.get_connection(temp_db) as conn:
        db.update_profile(
            conn,
            xp=550,
            level=4,
            streak_days=2,
            sprint_start_date="2026-12-20",
            free_roam=1,
            editor_font_size=16,
        )
        db.upsert_forge_progress(conn, "lesson-01", completed=1, xp_earned=40)
        db.upsert_problem_progress(conn, "two-sum", status="solved", xp_earned=50)
        db.upsert_boss_progress(conn, "arrays-hashing", passed=1, review_count=1)
        db.insert_submission(
            conn,
            {
                "problem_slug": "two-sum",
                "status": "accepted",
                "passed_count": 3,
                "total_count": 3,
                "runtime_ms": 1.0,
                "peak_memory_kb": 10.0,
                "code": "pass",
            },
        )
        db.record_daily_activity(conn, "2026-12-25", problems=1, xp=50)

        # Reset sprint timer preserves XP and solved progress.
        after_timer = db.reset_sprint_timer(conn, "2026-12-25")
        assert after_timer["sprint_start_date"] == "2026-12-25"
        assert after_timer["xp"] == 550
        assert after_timer["level"] == 4
        assert db.get_problem_progress(conn, "two-sum")["status"] == "solved"

        # Full reset wipes all progress tables and restores default profile.
        after_wipe = db.reset_all_progress(conn)
        assert after_wipe["xp"] == 0
        assert after_wipe["level"] == 1
        assert after_wipe["streak_days"] == 0
        assert after_wipe["last_active_date"] is None
        assert after_wipe["sprint_start_date"] is None
        assert after_wipe["free_roam"] == 0
        assert after_wipe["editor_font_size"] == 14

        assert db.get_all_forge_progress(conn) == {}
        assert db.get_all_problem_progress(conn) == {}
        assert db.get_all_boss_progress(conn) == {}
        assert db.list_submissions(conn, "two-sum") == []
        assert db.get_all_daily_activity(conn) == []


def test_pydantic_models_validation() -> None:
    tc = TestCaseResult(index=0, name="example 1", passed=True, runtime_ms=0.5)
    reward = RewardOut(xp_gained=65, base_xp=50, clean_bonus=15, new_level=2)
    resp = RunResponse(
        status="input_error",
        passed_count=0,
        total_count=0,
        total_runtime_ms=0.0,
        peak_memory_kb=0.0,
        results=[tc],
        error="Invalid JSON input",
        reward=reward,
    )
    assert resp.status == "input_error"

    with pytest.raises(ValidationError):
        RunResponse(
            status="not_a_valid_status",  # type: ignore[arg-type]
            passed_count=0,
            total_count=0,
            total_runtime_ms=0.0,
            peak_memory_kb=0.0,
        )

    assert RunRequest(code="pass", custom_input="[1, 2]").custom_input == "[1, 2]"
    assert DraftIn(code="x = 1").code == "x = 1"
    assert NotesIn(notes_md="# Notes").notes_md == "# Notes"
    assert ForgeRunIn(code="print(1)").code == "print(1)"
    assert ResetAllIn(confirm="RESET").confirm == "RESET"
    assert BossQuizSubmitIn(answers=[0, 1, 2]).answers == [0, 1, 2]
    assert BossCodeSubmitIn(code="class Solution: pass").code == "class Solution: pass"

    patch = SettingsPatchIn(free_roam=True, editor_font_size=16)
    assert patch.free_roam is True
    assert patch.editor_font_size == 16

    with pytest.raises(ValidationError):
        SettingsPatchIn(editor_font_size=99)

    profile_out = ProfileOut(
        xp=100,
        level=2,
        streak_days=1,
        free_roam=False,
        editor_font_size=14,
    )
    assert profile_out.level == 2
    assert profile_out.free_roam is False
