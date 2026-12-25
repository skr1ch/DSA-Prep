from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from backend import db
from backend.main import create_app
from curriculum.registry import get_curriculum


@pytest.fixture()
def api_db_path(tmp_path: Path) -> Path:
    return tmp_path / "api.db"


@pytest.fixture()
def client(api_db_path: Path) -> TestClient:
    app = create_app(db_path=api_db_path)
    return TestClient(app)


def test_health_endpoint(client: TestClient) -> None:
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data == {"status": "ok", "problems_count": 150, "forge_count": 15}


def test_campaign_and_sprint_initial_state(client: TestClient) -> None:
    camp = client.get("/api/campaign")
    assert camp.status_code == 200
    data = camp.json()

    assert data["profile"]["xp"] == 0
    assert data["profile"]["level"] == 1
    assert data["profile"]["free_roam"] is False
    assert data["forge"]["unlocked"] is True
    assert data["forge"]["total_count"] == 15
    assert data["forge"]["completed_count"] == 0

    assert len(data["acts"]) == 18
    act1 = data["acts"][0]
    assert act1["slug"] == "arrays-hashing"
    assert act1["unlocked"] is False
    assert act1["boss_unlocked"] is False

    assert data["sprint"]["total_units"] == 165
    assert data["sprint"]["completed_units"] == 0

    sprint = client.get("/api/sprint")
    assert sprint.status_code == 200
    sdata = sprint.json()
    assert set(sdata.keys()) == {"sprint", "due_boss_recalls", "profile"}
    assert sdata["sprint"]["total_units"] == 165
    assert sdata["due_boss_recalls"] == []
    assert sdata["profile"]["xp"] == 0


def test_forge_list_detail_draft_and_idempotent_run(client: TestClient) -> None:
    registry = get_curriculum()
    first_lesson = registry.forge_lessons[0]
    slug = first_lesson["slug"]

    list_resp = client.get("/api/forge")
    assert list_resp.status_code == 200
    lessons = list_resp.json()
    assert len(lessons) == 15
    assert lessons[0]["slug"] == slug
    assert lessons[0]["completed"] is False

    assert client.get("/api/forge/does-not-exist").status_code == 404

    detail_resp = client.get(f"/api/forge/{slug}")
    assert detail_resp.status_code == 200
    detail = detail_resp.json()
    assert detail["slug"] == slug
    assert detail["prev_slug"] is None
    assert detail["next_slug"] == registry.forge_lessons[1]["slug"]
    assert detail["completed"] is False
    assert detail["xp_earned"] == 0
    assert detail["code_draft"] is None

    draft_resp = client.post(f"/api/forge/{slug}/draft", json={"code": "# draft code"})
    assert draft_resp.status_code == 200
    assert client.get(f"/api/forge/{slug}").json()["code_draft"] == "# draft code"

    # Failing run saves draft and awards no reward
    fail_resp = client.post(f"/api/forge/{slug}/run", json={"code": first_lesson["starter_code"]})
    assert fail_resp.status_code == 200
    fail_data = fail_resp.json()
    assert fail_data["status"] != "accepted"
    assert fail_data["reward"] is None
    assert client.get(f"/api/forge/{slug}").json()["code_draft"] == first_lesson["starter_code"]

    # Passing run awards Forge XP
    pass_resp = client.post(f"/api/forge/{slug}/run", json={"code": first_lesson["solution_code"]})
    assert pass_resp.status_code == 200
    pass_data = pass_resp.json()
    assert pass_data["status"] == "accepted"
    assert pass_data["passed_count"] == pass_data["total_count"]
    assert pass_data["reward"]["xp_gained"] == 40

    # Repeat passing run is strictly idempotent (0 XP)
    repeat_resp = client.post(f"/api/forge/{slug}/run", json={"code": first_lesson["solution_code"]})
    assert repeat_resp.status_code == 200
    repeat_data = repeat_resp.json()
    assert repeat_data["status"] == "accepted"
    assert repeat_data["reward"]["xp_gained"] == 0

    camp = client.get("/api/campaign").json()
    assert camp["profile"]["xp"] == 40
    assert camp["forge"]["completed_count"] == 1


def test_settings_reset_sprint_and_reset_all(client: TestClient) -> None:
    registry = get_curriculum()
    first_lesson = registry.forge_lessons[0]

    # Update settings
    s_resp = client.post("/api/settings", json={"free_roam": True, "editor_font_size": 16})
    assert s_resp.status_code == 200
    profile = s_resp.json()
    assert profile["free_roam"] is True
    assert profile["editor_font_size"] == 16

    # Invalid font size rejected by validation
    bad_font = client.post("/api/settings", json={"editor_font_size": 24})
    assert bad_font.status_code == 422

    # Free roam unlocks all acts
    camp = client.get("/api/campaign").json()
    assert all(act["unlocked"] for act in camp["acts"])

    # Earn XP first
    client.post(
        f"/api/forge/{first_lesson['slug']}/run",
        json={"code": first_lesson["solution_code"]},
    )
    assert client.get("/api/campaign").json()["profile"]["xp"] == 40

    # Reset sprint timer preserves XP and sets sprint_start_date to today
    rs_resp = client.post("/api/settings/reset-sprint")
    assert rs_resp.status_code == 200
    rs_data = rs_resp.json()
    assert rs_data["profile"]["xp"] == 40
    assert rs_data["profile"]["sprint_start_date"] == date.today().isoformat()

    # Reset all rejects wrong confirmation string with 400
    bad_reset = client.post("/api/settings/reset-all", json={"confirm": "reset"})
    assert bad_reset.status_code == 400
    assert client.get("/api/campaign").json()["profile"]["xp"] == 40

    # Reset all with exact "RESET" wipes progress
    ok_reset = client.post("/api/settings/reset-all", json={"confirm": "RESET"})
    assert ok_reset.status_code == 200
    fresh = ok_reset.json()
    assert fresh["profile"]["xp"] == 0
    assert fresh["profile"]["free_roam"] is False
    assert fresh["forge"]["completed_count"] == 0
    assert fresh["acts"][0]["unlocked"] is False


def test_act_detail_and_unknown_404(client: TestClient) -> None:
    assert client.get("/api/acts/unknown-act").status_code == 404

    resp = client.get("/api/acts/arrays-hashing")
    assert resp.status_code == 200
    data = resp.json()
    assert data["slug"] == "arrays-hashing"
    assert data["order"] == 1
    assert "mental_model" in data["briefing"]
    assert "triggers" in data["briefing"]
    assert "template" in data["briefing"]
    assert data["unlocked"] is False
    assert data["total_count"] == 9
    assert len(data["problems"]) == 9
    assert data["problems"][0]["slug"] == "contains-duplicate"
    assert data["problems"][0]["status"] == "unstarted"
    assert data["problems"][0]["clean_mastery"] is False
    assert data["problems"][0]["attempts"] == 0
    assert data["boss"]["unlocked"] is False
    assert data["boss"]["passed"] is False


def test_problem_detail_hints_solution_gating_and_reload_persistence(client: TestClient) -> None:
    assert client.get("/api/problems/nonexistent-problem").status_code == 404

    resp = client.get("/api/problems/contains-duplicate")
    assert resp.status_code == 200
    data = resp.json()
    assert data["slug"] == "contains-duplicate"
    assert data["solution"] is None
    assert data["solution_peeked"] is False
    assert data["hints_revealed"] == 0
    assert data["hints"] == []
    assert data["prev_slug"] is None
    assert data["next_slug"] == "valid-anagram"
    assert "briefing" in data["act"]
    assert "hidden_tests" not in data

    # Review Focus #4: draft & notes persist across reloads
    draft_code = "class Solution:\n    def containsDuplicate(self, nums):\n        return len(set(nums)) < len(nums)\n"
    notes_md = "Use a hash set for O(1) lookup."
    assert client.post("/api/problems/contains-duplicate/draft", json={"code": draft_code}).status_code == 200
    assert client.post("/api/problems/contains-duplicate/notes", json={"notes_md": notes_md}).status_code == 200

    reloaded = client.get("/api/problems/contains-duplicate").json()
    assert reloaded["code_draft"] == draft_code
    assert reloaded["notes_md"] == notes_md

    # Progressive hints 1 -> 2 -> 3 -> clamp at 3
    h1 = client.post("/api/problems/contains-duplicate/hint").json()
    assert h1["hints_revealed"] == 1
    assert len(h1["hints"]) == 1
    assert h1["penalty_pct"] == 0

    h2 = client.post("/api/problems/contains-duplicate/hint").json()
    assert h2["hints_revealed"] == 2
    assert len(h2["hints"]) == 2
    assert h2["penalty_pct"] == 10

    h3 = client.post("/api/problems/contains-duplicate/hint").json()
    assert h3["hints_revealed"] == 3
    assert len(h3["hints"]) == 3
    assert h3["penalty_pct"] == 20

    h4 = client.post("/api/problems/contains-duplicate/hint").json()
    assert h4["hints_revealed"] == 3
    assert len(h4["hints"]) == 3

    # Peek solution before solve unlocks solution and applies penalty
    sol = client.post("/api/problems/contains-duplicate/solution").json()
    assert sol["solution_peeked"] is True
    assert sol["penalty_applied"] is True
    assert "code" in sol["solution"]

    after_peek = client.get("/api/problems/contains-duplicate").json()
    assert after_peek["solution_peeked"] is True
    assert after_peek["solution"] is not None
    assert "code" in after_peek["solution"]


def test_problem_run_visible_and_custom_input_error_handling(client: TestClient) -> None:
    registry = get_curriculum()
    prob = registry.get_problem("contains-duplicate")
    assert prob is not None
    sol_code = prob["solution"]["code"]

    # Visible tests run
    run_resp = client.post(
        "/api/problems/contains-duplicate/run",
        json={"code": sol_code, "mode": "run"},
    )
    assert run_resp.status_code == 200
    run_data = run_resp.json()
    assert run_data["status"] == "accepted"
    assert run_data["passed_count"] == len(prob["visible_tests"])
    assert run_data["reward"] is None
    assert client.get("/api/problems/contains-duplicate").json()["code_draft"] == sol_code

    # Custom input valid JSON
    custom_ok = client.post(
        "/api/problems/contains-duplicate/run",
        json={"code": sol_code, "mode": "custom", "custom_input": "[[1, 2, 3, 1]]"},
    )
    assert custom_ok.status_code == 200
    custom_ok_data = custom_ok.json()
    assert custom_ok_data["status"] == "accepted"
    assert custom_ok_data["results"][0]["actual_display"] == "true"

    # Review Focus #2: Malformed JSON returns HTTP 200 with status="input_error"
    custom_bad_json = client.post(
        "/api/problems/contains-duplicate/run",
        json={"code": sol_code, "mode": "custom", "custom_input": "{not valid json"},
    )
    assert custom_bad_json.status_code == 200
    bad_json_data = custom_bad_json.json()
    assert bad_json_data["status"] == "input_error"
    assert bad_json_data["error"]

    # Review Focus #2: Wrong arity returns HTTP 200 with status="input_error"
    custom_bad_arity = client.post(
        "/api/problems/contains-duplicate/run",
        json={"code": sol_code, "mode": "custom", "custom_input": "[[1, 2], 999]"},
    )
    assert custom_bad_arity.status_code == 200
    bad_arity_data = custom_bad_arity.json()
    assert bad_arity_data["status"] == "input_error"
    assert bad_arity_data["error"]


def test_problem_submit_xp_and_idempotent_repeat(
    client: TestClient, api_db_path: Path
) -> None:
    registry = get_curriculum()
    prob = registry.get_problem("contains-duplicate")
    assert prob is not None
    sol_code = prob["solution"]["code"]

    # First failed submit increments attempts and sets status="attempted"
    bad_code = "class Solution:\n    def containsDuplicate(self, nums):\n        return False\n"
    fail_sub = client.post("/api/problems/contains-duplicate/submit", json={"code": bad_code})
    assert fail_sub.status_code == 200
    fail_data = fail_sub.json()
    assert fail_data["status"] == "wrong_answer"
    assert fail_data["reward"] is None

    after_fail = client.get("/api/problems/contains-duplicate").json()
    assert after_fail["status"] == "attempted"
    assert after_fail["attempts"] == 1
    assert len(after_fail["recent_submissions"]) == 1
    assert after_fail["solution"] is None

    # Clean solve on valid-anagram (0 failed attempts -> 50 Easy + 15 Clean = 65 XP)
    anagram = registry.get_problem("valid-anagram")
    assert anagram is not None
    first_pass = client.post(
        "/api/problems/valid-anagram/submit",
        json={"code": anagram["solution"]["code"]},
    )
    assert first_pass.status_code == 200
    fp_data = first_pass.json()
    assert fp_data["status"] == "accepted"
    assert fp_data["reward"]["xp_gained"] == 65
    assert fp_data["reward"]["clean_bonus"] == 15
    assert fp_data["reward"]["clean_mastery"] is True

    # Solution is now visible after solving, and POST /solution applies no penalty
    solved_detail = client.get("/api/problems/valid-anagram").json()
    assert solved_detail["status"] == "solved"
    assert solved_detail["solution"] is not None
    sol_after = client.post("/api/problems/valid-anagram/solution").json()
    assert sol_after["penalty_applied"] is False

    # Review Focus #3: Repeat submit on already-solved problem gives 0 XP and no daily_activity inflation
    repeat_pass = client.post(
        "/api/problems/valid-anagram/submit",
        json={"code": anagram["solution"]["code"]},
    )
    assert repeat_pass.status_code == 200
    rp_data = repeat_pass.json()
    assert rp_data["status"] == "accepted"
    assert rp_data["reward"]["xp_gained"] == 0

    camp = client.get("/api/campaign").json()
    assert camp["profile"]["xp"] == 65

    with db.get_connection(api_db_path) as conn:
        today_act = db.get_daily_activity(conn, date.today().isoformat())
        assert today_act["problems_solved"] == 1
        assert today_act["xp_earned"] == 65


def test_boss_recall_locking_stage1_resume_guard_and_stage2_clear(client: TestClient) -> None:
    registry = get_curriculum()
    act = registry.get_act("arrays-hashing")
    assert act is not None

    # Unknown act -> 404
    assert client.get("/api/boss/nonexistent").status_code == 404

    # Locked when not unlocked and Free Roam is off -> 403
    assert client.get("/api/boss/arrays-hashing").status_code == 403
    assert client.post("/api/boss/arrays-hashing/quiz", json={"answers": [0, 0, 0]}).status_code == 403
    assert client.post("/api/boss/arrays-hashing/submit-code", json={"code": "pass"}).status_code == 403
    assert client.post("/api/boss/arrays-hashing/retry-stage2").status_code == 403

    # Enable Free Roam to access Boss Recall directly
    client.post("/api/settings", json={"free_roam": True})

    session = client.get("/api/boss/arrays-hashing")
    assert session.status_code == 200
    sdata = session.json()
    assert sdata["stage"] == 1
    assert sdata["stage1_passed"] is False
    assert len(sdata["quiz_questions"]) == 3
    assert "correct_index" not in sdata["quiz_questions"][0]
    assert sdata["cold_problem"] is None

    # Guard: cannot submit Stage 2 code or retry Stage 2 before passing Stage 1
    pre_code = client.post("/api/boss/arrays-hashing/submit-code", json={"code": "pass"})
    assert pre_code.status_code == 400

    pre_retry = client.post("/api/boss/arrays-hashing/retry-stage2")
    assert pre_retry.status_code == 400

    # Wrong quiz answer count -> 400
    bad_len = client.post("/api/boss/arrays-hashing/quiz", json={"answers": [0]})
    assert bad_len.status_code == 400

    # Failing quiz (< 2/3)
    wrong_answers = [(q["correct_index"] + 1) % len(q["options"]) for q in act["boss_quiz"]]
    fail_quiz = client.post("/api/boss/arrays-hashing/quiz", json={"answers": wrong_answers})
    assert fail_quiz.status_code == 200
    assert fail_quiz.json()["passed"] is False
    assert fail_quiz.json()["stage1_passed"] is False

    # Passing quiz (3/3)
    correct_answers = [q["correct_index"] for q in act["boss_quiz"]]
    pass_quiz = client.post("/api/boss/arrays-hashing/quiz", json={"answers": correct_answers})
    assert pass_quiz.status_code == 200
    pq_data = pass_quiz.json()
    assert pq_data["passed"] is True
    assert pq_data["stage1_passed"] is True
    cold_slug = pq_data["active_cold_problem_slug"]
    assert cold_slug is not None
    assert pq_data["cold_problem"]["slug"] == cold_slug
    assert "solution" not in pq_data["cold_problem"]
    assert "hints" not in pq_data["cold_problem"]

    # Review Focus #4: Reloading GET /api/boss/{act_slug} resumes Stage 2 & same cold problem
    resumed = client.get("/api/boss/arrays-hashing").json()
    assert resumed["stage"] == 2
    assert resumed["stage1_passed"] is True
    assert resumed["active_cold_problem_slug"] == cold_slug

    # Retry Stage 2 switches to a fresh problem while preserving Stage 1 pass
    retried = client.post("/api/boss/arrays-hashing/retry-stage2")
    assert retried.status_code == 200
    new_cold_slug = retried.json()["active_cold_problem_slug"]
    assert new_cold_slug != cold_slug

    # Failed Stage 2 code keeps Stage 1 passed and awards 0 XP
    cold_prob = registry.get_problem(new_cold_slug)
    assert cold_prob is not None
    fail_stage2 = client.post(
        "/api/boss/arrays-hashing/submit-code",
        json={"code": cold_prob["starter_code"]},
    )
    assert fail_stage2.status_code == 200
    fs2 = fail_stage2.json()
    assert fs2["status"] != "accepted"
    assert fs2["boss_result"]["passed"] is False
    assert fs2["reward"] is None
    assert client.get("/api/boss/arrays-hashing").json()["stage1_passed"] is True

    # Passing Stage 2 cold solve awards 150 Boss XP and clears Boss
    pass_stage2 = client.post(
        "/api/boss/arrays-hashing/submit-code",
        json={"code": cold_prob["solution"]["code"]},
    )
    assert pass_stage2.status_code == 200
    ps2 = pass_stage2.json()
    assert ps2["status"] == "accepted"
    assert ps2["boss_result"]["passed"] is True
    assert ps2["boss_result"]["reward_type"] == "first_clear"
    assert ps2["reward"]["xp_gained"] == 150

    camp = client.get("/api/campaign").json()
    assert camp["profile"]["xp"] == 150
    assert camp["acts"][0]["boss_passed"] is True


def test_boss_stage2_run_code_preserves_saved_problem_draft(client: TestClient) -> None:
    registry = get_curriculum()
    act = registry.get_act("arrays-hashing")
    assert act is not None

    # Locked act -> 403
    assert (
        client.post("/api/boss/arrays-hashing/run-code", json={"code": "pass"}).status_code
        == 403
    )

    # Enable Free Roam, but before Stage 1 pass -> 400
    client.post("/api/settings", json={"free_roam": True})
    pre_run = client.post("/api/boss/arrays-hashing/run-code", json={"code": "pass"})
    assert pre_run.status_code == 400

    # Pass Stage 1 quiz to assign an active cold problem
    correct_answers = [q["correct_index"] for q in act["boss_quiz"]]
    pass_quiz = client.post("/api/boss/arrays-hashing/quiz", json={"answers": correct_answers})
    assert pass_quiz.status_code == 200
    cold_slug = pass_quiz.json()["active_cold_problem_slug"]
    assert cold_slug is not None

    cold_prob = registry.get_problem(cold_slug)
    assert cold_prob is not None

    # Save a distinct problem draft in SQLite prior to Boss Stage 2 Run Tests
    saved_draft = "# saved problem IDE draft that must not be overwritten\n"
    assert (
        client.post(f"/api/problems/{cold_slug}/draft", json={"code": saved_draft}).status_code
        == 200
    )

    # Run visible tests through Boss Stage 2 endpoint using different code
    boss_run = client.post(
        "/api/boss/arrays-hashing/run-code",
        json={"code": cold_prob["solution"]["code"]},
    )
    assert boss_run.status_code == 200
    br_data = boss_run.json()
    assert br_data["status"] == "accepted"
    assert br_data["passed_count"] == len(cold_prob["visible_tests"])
    assert br_data["reward"] is None

    # Existing problem_progress.code_draft must remain completely untouched
    detail = client.get(f"/api/problems/{cold_slug}").json()
    assert detail["code_draft"] == saved_draft
    assert detail["status"] == "unstarted"


def test_spa_static_serving_and_api_404(tmp_path: Path) -> None:
    dist_dir = tmp_path / "dist"
    assets_dir = dist_dir / "assets"
    assets_dir.mkdir(parents=True)
    (dist_dir / "index.html").write_text("<!doctype html><html><body>Codex Forge SPA</body></html>", encoding="utf-8")
    (assets_dir / "app.js").write_text("console.log('codex');", encoding="utf-8")

    app = create_app(db_path=tmp_path / "spa.db", frontend_dist=dist_dir)
    client = TestClient(app)

    root = client.get("/")
    assert root.status_code == 200
    assert "Codex Forge SPA" in root.text

    spa_route = client.get("/problem/two-sum")
    assert spa_route.status_code == 200
    assert "Codex Forge SPA" in spa_route.text

    asset = client.get("/assets/app.js")
    assert asset.status_code == 200
    assert "codex" in asset.text

    api_404 = client.get("/api/nonexistent-endpoint")
    assert api_404.status_code == 404


def test_launcher_arg_parsing() -> None:
    import run

    args = run.parse_args(["--no-browser", "--port", "9001"])
    assert args.no_browser is True
    assert args.port == 9001
    assert args.host == "127.0.0.1"
