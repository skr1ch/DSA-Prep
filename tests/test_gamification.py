from __future__ import annotations

import math
from pathlib import Path

import pytest

from backend import db, gamification
from backend.models import ProfileOut, RewardOut
from curriculum.registry import CurriculumRegistry, get_curriculum


@pytest.fixture(scope="module")
def registry() -> CurriculumRegistry:
    return get_curriculum()


@pytest.fixture()
def conn(tmp_path: Path):
    db_path = tmp_path / "data" / "progress.db"
    db.init_db(db_path)
    with db.get_connection(db_path) as connection:
        yield connection


def _complete_all_forge(conn, registry: CurriculumRegistry, today: str = "2026-12-25") -> list[dict]:
    rewards = []
    for lesson in registry.forge_lessons:
        rewards.append(
            gamification.award_forge_completion(
                conn, registry, lesson["slug"], code="# done", today=today
            )
        )
    return rewards


def _solve_n_in_act(
    conn,
    registry: CurriculumRegistry,
    act_slug: str,
    count: int,
    *,
    today: str = "2026-12-25",
    hints_revealed: int = 0,
    solution_peeked: bool = False,
) -> list[dict]:
    problems = registry.problems_for_act(act_slug)[:count]
    rewards = []
    for prob in problems:
        if hints_revealed or solution_peeked:
            db.upsert_problem_progress(
                conn,
                prob["slug"],
                hints_revealed=hints_revealed,
                solution_peeked=int(solution_peeked),
            )
        rewards.append(
            gamification.award_problem_solve(
                conn, registry, prob["slug"], runtime_ms=10.0, code="# ok", today=today
            )
        )
    return rewards


# ---------------------------------------------------------------------------
# 1. XP Curve, Levels & Rank Tiers
# ---------------------------------------------------------------------------


def test_xp_for_level_and_rank_tiers() -> None:
    assert gamification.xp_for_level(0) == 0
    assert gamification.xp_for_level(1) == 0
    assert gamification.xp_for_level(2) == 120
    assert gamification.xp_for_level(3) == int(120 * (2**1.45))
    assert gamification.xp_for_level(25) == int(120 * (24**1.45))

    # Strictly increasing for levels >= 1
    thresholds = [gamification.xp_for_level(lvl) for lvl in range(1, 27)]
    assert all(thresholds[i] < thresholds[i + 1] for i in range(len(thresholds) - 1))

    expected_ranks = {
        1: "Syntax Initiate",
        3: "Syntax Initiate",
        4: "Hash Cartographer",
        6: "Hash Cartographer",
        7: "Pointer Specialist",
        9: "Pointer Specialist",
        10: "Window Architect",
        12: "Window Architect",
        13: "Tree Surveyor",
        15: "Tree Surveyor",
        16: "Graph Navigator",
        18: "Graph Navigator",
        19: "DP Strategist",
        21: "DP Strategist",
        22: "Algorithmic Tactician",
        24: "Algorithmic Tactician",
        25: "Pattern Architect",
        30: "Pattern Architect",
    }
    for lvl, rank in expected_ranks.items():
        assert gamification.rank_for_level(lvl) == rank


def test_level_and_rank_for_xp_boundaries() -> None:
    start = gamification.level_and_rank_for_xp(0)
    assert start == {
        "level": 1,
        "rank": "Syntax Initiate",
        "xp": 0,
        "current_level_xp": 0,
        "next_level_xp": 120,
        "progress_pct": 0.0,
    }

    # Negative XP clamps safely to 0
    neg = gamification.level_and_rank_for_xp(-50)
    assert neg["level"] == 1
    assert neg["xp"] == 0

    # Halfway to Level 2
    half = gamification.level_and_rank_for_xp(60)
    assert half["level"] == 1
    assert half["progress_pct"] == pytest.approx(50.0)

    # Exact Level 2 threshold
    lvl2 = gamification.level_and_rank_for_xp(120)
    assert lvl2["level"] == 2
    assert lvl2["current_level_xp"] == 120
    assert lvl2["next_level_xp"] == gamification.xp_for_level(3)
    assert lvl2["progress_pct"] == 0.0

    # Exact Level 25 threshold
    xp25 = gamification.xp_for_level(25)
    lvl25 = gamification.level_and_rank_for_xp(xp25)
    assert lvl25["level"] == 25
    assert lvl25["rank"] == "Pattern Architect"
    assert lvl25["current_level_xp"] == xp25
    assert lvl25["next_level_xp"] == gamification.xp_for_level(26)


# ---------------------------------------------------------------------------
# 2. Problem XP Calculation (Difficulty, Clean Bonus, Penalties, Streak)
# ---------------------------------------------------------------------------


def test_calculate_problem_xp_base_and_clean_bonus() -> None:
    easy_clean, bd = gamification.calculate_problem_xp("Easy", 0, False, 0, 1)
    assert easy_clean == 65
    assert bd["base_xp"] == 50
    assert bd["clean_bonus"] == 15
    assert bd["penalty_pct"] == 0
    assert bd["streak_bonus_pct"] == 0
    assert bd["total_xp"] == 65

    med_clean, _ = gamification.calculate_problem_xp("Medium", 0, False, 0, 1)
    assert med_clean == 115

    hard_clean, _ = gamification.calculate_problem_xp("Hard", 0, False, 0, 1)
    assert hard_clean == 190

    # Prior failed attempt removes clean bonus without adding penalty
    med_retry, bd_retry = gamification.calculate_problem_xp("Medium", 0, False, 1, 1)
    assert med_retry == 100
    assert bd_retry["clean_bonus"] == 0
    assert bd_retry["penalty_pct"] == 0


def test_calculate_problem_xp_hints_peek_and_floor_cap() -> None:
    # Hint Tier 1: 0% penalty, removes clean bonus
    xp_h1, bd_h1 = gamification.calculate_problem_xp("Medium", 1, False, 0, 1)
    assert xp_h1 == 100
    assert bd_h1["clean_bonus"] == 0
    assert bd_h1["penalty_pct"] == 0

    # Hint Tier 2: -10%
    xp_h2, bd_h2 = gamification.calculate_problem_xp("Medium", 2, False, 0, 1)
    assert xp_h2 == 90
    assert bd_h2["penalty_pct"] == 10

    # Hint Tier 3+: -20%
    xp_h3, bd_h3 = gamification.calculate_problem_xp("Medium", 3, False, 0, 1)
    assert xp_h3 == 80
    assert bd_h3["penalty_pct"] == 20

    # Solution peek only: -50%
    xp_peek, bd_peek = gamification.calculate_problem_xp("Medium", 0, True, 0, 1)
    assert xp_peek == 50
    assert bd_peek["penalty_pct"] == 50

    # Hint Tier 3 (-20%) + Solution peek (-50%) = -70% (multiplier 0.30 >= 0.25 floor)
    xp_both, bd_both = gamification.calculate_problem_xp("Medium", 3, True, 0, 1)
    assert xp_both == 30
    assert bd_both["penalty_pct"] == 70

    # Easy with Tier 3 + Peek -> round(50 * 0.30) = 15
    xp_easy_both, _ = gamification.calculate_problem_xp("Easy", 3, True, 0, 1)
    assert xp_easy_both == 15

    with pytest.raises(ValueError):
        gamification.calculate_problem_xp("Nightmare", 0, False, 0, 1)


def test_calculate_problem_xp_streak_multiplier() -> None:
    # Day 1: 0%, Day 2: +10%, Day 3: +20%, Day 6: +50%, Day 7+: capped at +50%
    expected = [
        (0, 0, 100),
        (1, 0, 100),
        (2, 10, 110),
        (3, 20, 120),
        (5, 40, 140),
        (6, 50, 150),
        (7, 50, 150),
        (12, 50, 150),
    ]
    for streak_days, pct, expected_xp in expected:
        xp, bd = gamification.calculate_problem_xp("Medium", 0, False, 1, streak_days)
        assert bd["streak_bonus_pct"] == pct
        assert xp == expected_xp


# ---------------------------------------------------------------------------
# 3. Streak & Sprint Start Tracking
# ---------------------------------------------------------------------------


def test_update_streak_and_sprint_start(conn) -> None:
    p1 = gamification.update_streak_and_sprint_start(conn, "2026-12-25")
    assert p1["sprint_start_date"] == "2026-12-25"
    assert p1["last_active_date"] == "2026-12-25"
    assert p1["streak_days"] == 1

    # Same day does not double-increment streak
    p2 = gamification.update_streak_and_sprint_start(conn, "2026-12-25")
    assert p2["streak_days"] == 1

    # Consecutive day increments streak and preserves sprint_start_date
    p3 = gamification.update_streak_and_sprint_start(conn, "2026-12-26")
    assert p3["sprint_start_date"] == "2026-12-25"
    assert p3["streak_days"] == 2

    # Gap resets streak to 1 while preserving sprint_start_date
    p4 = gamification.update_streak_and_sprint_start(conn, "2026-12-29")
    assert p4["sprint_start_date"] == "2026-12-25"
    assert p4["streak_days"] == 1


# ---------------------------------------------------------------------------
# 4. Strict Idempotency (Review Focus #3)
# ---------------------------------------------------------------------------


def test_forge_completion_strict_idempotency(conn, registry: CurriculumRegistry) -> None:
    slug = registry.forge_lessons[0]["slug"]

    first = gamification.award_forge_completion(
        conn, registry, slug, code="x = 1", today="2026-12-25"
    )
    assert first["already_completed"] is False
    assert first["xp_gained"] == 40
    assert first["base_xp"] == 40
    assert RewardOut(**first).xp_gained == 40

    assert db.get_profile(conn)["xp"] == 40
    assert db.get_profile(conn)["streak_days"] == 1
    assert db.get_daily_activity(conn, "2026-12-25")["lessons_completed"] == 1
    assert db.get_daily_activity(conn, "2026-12-25")["xp_earned"] == 40

    # Repeat completion on same day -> 0 XP, no double daily_activity, draft updated
    repeat_same_day = gamification.award_forge_completion(
        conn, registry, slug, code="x = 2", today="2026-12-25"
    )
    assert repeat_same_day["already_completed"] is True
    assert repeat_same_day["xp_gained"] == 0
    assert repeat_same_day["leveled_up"] is False
    assert db.get_profile(conn)["xp"] == 40
    assert db.get_daily_activity(conn, "2026-12-25")["lessons_completed"] == 1
    assert db.get_forge_progress(conn, slug)["code_draft"] == "x = 2"

    # Repeat completion on next day -> MUST NOT increment streak or daily_activity
    repeat_next_day = gamification.award_forge_completion(
        conn, registry, slug, code="x = 3", today="2026-12-26"
    )
    assert repeat_next_day["already_completed"] is True
    assert repeat_next_day["xp_gained"] == 0
    assert db.get_profile(conn)["streak_days"] == 1
    assert db.get_daily_activity(conn, "2026-12-26")["lessons_completed"] == 0


def test_problem_solve_strict_idempotency_and_best_runtime(
    conn, registry: CurriculumRegistry
) -> None:
    slug = "contains-duplicate"  # Easy

    # Simulate 1 failed attempt prior to first solve (removes clean bonus, keeps clean_mastery=1)
    db.upsert_problem_progress(conn, slug, status="attempted", attempts=1)

    first = gamification.award_problem_solve(
        conn, registry, slug, runtime_ms=25.5, code="v1", today="2026-12-25"
    )
    assert first["already_solved"] is False
    assert first["xp_gained"] == 50
    assert first["clean_bonus"] == 0
    assert first["clean_mastery"] is True
    assert RewardOut(**first).xp_gained == 50

    pp = db.get_problem_progress(conn, slug)
    assert pp["status"] == "solved"
    assert pp["clean_mastery"] == 1
    assert pp["best_runtime_ms"] == pytest.approx(25.5)
    assert db.get_daily_activity(conn, "2026-12-25")["problems_solved"] == 1
    assert db.get_profile(conn)["xp"] == 50

    # Repeat Accepted with faster runtime on a LATER day:
    # 0 XP, no daily_activity or streak bump, best_runtime_ms improves!
    faster = gamification.award_problem_solve(
        conn, registry, slug, runtime_ms=12.2, code="v2", today="2026-12-26"
    )
    assert faster["already_solved"] is True
    assert faster["xp_gained"] == 0
    assert faster["leveled_up"] is False
    assert faster["unlocked_acts"] == []
    assert db.get_profile(conn)["xp"] == 50
    assert db.get_profile(conn)["streak_days"] == 1
    assert db.get_daily_activity(conn, "2026-12-25")["problems_solved"] == 1
    assert db.get_daily_activity(conn, "2026-12-26")["problems_solved"] == 0
    assert db.get_problem_progress(conn, slug)["best_runtime_ms"] == pytest.approx(12.2)
    assert db.get_problem_progress(conn, slug)["code_draft"] == "v2"

    # Repeat Accepted with slower runtime keeps faster best_runtime_ms
    slower = gamification.award_problem_solve(
        conn, registry, slug, runtime_ms=40.0, code="v3", today="2026-12-26"
    )
    assert slower["already_solved"] is True
    assert slower["xp_gained"] == 0
    assert db.get_problem_progress(conn, slug)["best_runtime_ms"] == pytest.approx(12.2)
    assert db.get_problem_progress(conn, slug)["code_draft"] == "v3"


def test_problem_solve_sets_clean_mastery_zero_when_hinted_or_peeked(
    conn, registry: CurriculumRegistry
) -> None:
    db.upsert_problem_progress(conn, "valid-anagram", hints_revealed=2)
    res_hint = gamification.award_problem_solve(
        conn, registry, "valid-anagram", runtime_ms=5.0, code="pass", today="2026-12-25"
    )
    assert res_hint["clean_mastery"] is False
    assert res_hint["xp_gained"] == 45  # Easy 50 * 0.90
    assert db.get_problem_progress(conn, "valid-anagram")["clean_mastery"] == 0

    db.upsert_problem_progress(conn, "two-sum", solution_peeked=1)
    res_peek = gamification.award_problem_solve(
        conn, registry, "two-sum", runtime_ms=5.0, code="pass", today="2026-12-25"
    )
    assert res_peek["clean_mastery"] is False
    assert res_peek["xp_gained"] == 25  # Easy 50 * 0.50
    assert db.get_problem_progress(conn, "two-sum")["clean_mastery"] == 0


# ---------------------------------------------------------------------------
# 5. DAG Unlocks & Free Roam
# ---------------------------------------------------------------------------


def test_dag_unlocks_strict_and_free_roam(conn, registry: CurriculumRegistry) -> None:
    # Fresh strict state: only Forge unlocked, all Acts 1-18 locked
    state0 = gamification.compute_campaign_state(conn, registry, today="2026-12-25")
    ProfileOut(**state0["profile"])
    assert state0["forge"]["unlocked"] is True
    assert state0["forge"]["mastered"] is False
    acts_by_slug = {a["slug"]: a for a in state0["acts"]}
    assert all(not a["unlocked"] for a in state0["acts"])
    assert all(not a["boss_unlocked"] for a in state0["acts"])

    # 14/15 Forge lessons -> Act 1 still locked
    for lesson in registry.forge_lessons[:-1]:
        r = gamification.award_forge_completion(
            conn, registry, lesson["slug"], code="pass", today="2026-12-25"
        )
        assert r["unlocked_acts"] == []
    state_14 = gamification.compute_campaign_state(conn, registry, today="2026-12-25")
    assert state_14["forge"]["mastered"] is False
    assert {a["slug"]: a for a in state_14["acts"]}["arrays-hashing"]["unlocked"] is False

    # 15/15 Forge lessons -> Act 1 unlocks!
    r15 = gamification.award_forge_completion(
        conn, registry, registry.forge_lessons[-1]["slug"], code="pass", today="2026-12-25"
    )
    assert r15["unlocked_acts"] == ["arrays-hashing"]
    state_10 = gamification.compute_campaign_state(conn, registry, today="2026-12-25")
    acts_10 = {a["slug"]: a for a in state_10["acts"]}
    assert state_10["forge"]["mastered"] is True
    assert acts_10["arrays-hashing"]["unlocked"] is True
    assert acts_10["two-pointers"]["unlocked"] is False
    assert acts_10["stack"]["unlocked"] is False

    # Act 1 has 9 problems -> ceil(0.6 * 9) = 6 needed to unlock Acts 2 & 3 and Act 1 Boss
    _solve_n_in_act(conn, registry, "arrays-hashing", 5, today="2026-12-25")
    state_a1_5 = gamification.compute_campaign_state(conn, registry, today="2026-12-25")
    acts_a1_5 = {a["slug"]: a for a in state_a1_5["acts"]}
    assert acts_a1_5["arrays-hashing"]["mastery_tier"] == "bronze"
    assert acts_a1_5["arrays-hashing"]["boss_unlocked"] is False
    assert acts_a1_5["two-pointers"]["unlocked"] is False
    assert acts_a1_5["stack"]["unlocked"] is False

    # 6th problem unlocks two-pointers and stack + Act 1 boss
    sixth_slug = registry.problems_for_act("arrays-hashing")[5]["slug"]
    r_sixth = gamification.award_problem_solve(
        conn, registry, sixth_slug, runtime_ms=8.0, code="pass", today="2026-12-25"
    )
    assert r_sixth["unlocked_acts"] == ["two-pointers", "stack"]
    state_a1_6 = gamification.compute_campaign_state(conn, registry, today="2026-12-25")
    acts_a1_6 = {a["slug"]: a for a in state_a1_6["acts"]}
    assert acts_a1_6["arrays-hashing"]["mastery_tier"] == "silver"
    assert acts_a1_6["arrays-hashing"]["boss_unlocked"] is True
    assert acts_a1_6["two-pointers"]["unlocked"] is True
    assert acts_a1_6["stack"]["unlocked"] is True
    assert len(acts_a1_6["arrays-hashing"]["pips"]) == 9
    assert acts_a1_6["arrays-hashing"]["pips"][0]["status"] == "solved"
    assert acts_a1_6["arrays-hashing"]["pips"][8]["status"] == "unstarted"

    # Multi-prerequisite check: Act 7 (trees) requires binary-search (7 -> 5) AND linked-list (11 -> 7)
    _solve_n_in_act(conn, registry, "binary-search", 5, today="2026-12-25")
    state_bs_only = gamification.compute_campaign_state(conn, registry, today="2026-12-25")
    assert {a["slug"]: a for a in state_bs_only["acts"]}["trees"]["unlocked"] is False

    _solve_n_in_act(conn, registry, "linked-list", 7, today="2026-12-25")
    state_both = gamification.compute_campaign_state(conn, registry, today="2026-12-25")
    assert {a["slug"]: a for a in state_both["acts"]}["trees"]["unlocked"] is True

    # Free Roam unlocks all Acts and Bosses immediately
    db.update_profile(conn, free_roam=1)
    state_fr = gamification.compute_campaign_state(conn, registry, today="2026-12-25")
    assert state_fr["profile"]["free_roam"] is True
    assert all(a["unlocked"] for a in state_fr["acts"])
    assert all(a["boss_unlocked"] for a in state_fr["acts"])


# ---------------------------------------------------------------------------
# 6. Rolling 7-Day Sprint Quota, Pace, Overtime & Next Unit CTA
# ---------------------------------------------------------------------------


def test_rolling_7_day_sprint_quota_pace_and_overtime(
    conn, registry: CurriculumRegistry
) -> None:
    # Day 1 fresh: 165 total (15 Forge + 150 NeetCode), 0 completed, days_left=7 -> quota = ceil(165/7) = 24
    s1 = gamification.compute_campaign_state(conn, registry, today="2026-12-25")["sprint"]
    assert s1["total_units"] == 165
    assert s1["completed_units"] == 0
    assert s1["remaining_units"] == 165
    assert s1["day_number"] == 1
    assert s1["days_left"] == 7
    assert s1["is_overtime"] is False
    assert s1["daily_quota"] == 24
    assert s1["pace"] == "on_track"
    assert s1["next_unit"]["kind"] == "forge"
    assert s1["next_unit"]["slug"] == registry.forge_lessons[0]["slug"]
    assert len(s1["today_mission"]) == 24

    # Complete all 15 Forge lessons on Day 1 -> quota stays 24 (ceil((150+15)/7)), next_unit is Act 1 #1
    _complete_all_forge(conn, registry, today="2026-12-25")
    s1_mid = gamification.compute_campaign_state(conn, registry, today="2026-12-25")["sprint"]
    assert s1_mid["completed_units"] == 15
    assert s1_mid["remaining_units"] == 150
    assert s1_mid["today_completed"] == 15
    assert s1_mid["daily_quota"] == 24
    assert len(s1_mid["today_mission"]) == 9
    assert s1_mid["next_unit"]["kind"] == "problem"
    assert s1_mid["next_unit"]["slug"] == registry.problems_for_act("arrays-hashing")[0]["slug"]

    # Complete 14 more problems on Day 1 (total 29 > quota 24) -> pace = "ahead"
    _solve_n_in_act(conn, registry, "arrays-hashing", 9, today="2026-12-25")
    _solve_n_in_act(conn, registry, "two-pointers", 5, today="2026-12-25")
    s1_ahead = gamification.compute_campaign_state(conn, registry, today="2026-12-25")["sprint"]
    assert s1_ahead["today_completed"] == 29
    assert s1_ahead["daily_quota"] == 24
    assert s1_ahead["pace"] == "ahead"

    # Jump to Day 4 (2026-12-28) with still only 29 completed -> behind schedule
    # remaining=136, today_completed=0, days_left=4 -> daily_quota = ceil(136/4) = 34
    s4 = gamification.compute_campaign_state(conn, registry, today="2026-12-28")["sprint"]
    assert s4["day_number"] == 4
    assert s4["days_left"] == 4
    assert s4["is_overtime"] is False
    assert s4["daily_quota"] == math.ceil(136 / 4)
    assert s4["pace"] == "behind"
    assert len(s4["today_mission"]) == 25  # capped at 25

    # Day 8 (2026-01-01): overtime!
    s8 = gamification.compute_campaign_state(conn, registry, today="2027-01-01")["sprint"]
    assert s8["day_number"] == 8
    assert s8["is_overtime"] is True
    assert s8["days_left"] == 1
    assert s8["daily_quota"] == 136
    assert s8["pace"] == "behind"
    assert len(s8["today_mission"]) == 25


def test_sprint_all_units_completed(conn, registry: CurriculumRegistry) -> None:
    _complete_all_forge(conn, registry, today="2026-12-25")
    for prob in registry.problems:
        db.upsert_problem_progress(conn, prob["slug"], status="solved", clean_mastery=1)
    sprint = gamification.compute_campaign_state(conn, registry, today="2026-12-25")["sprint"]
    assert sprint["remaining_units"] == 0
    assert sprint["daily_quota"] == 0
    assert sprint["next_unit"] is None
    assert sprint["today_mission"] == []
    assert sprint["pace"] == "ahead"


# ---------------------------------------------------------------------------
# 7. Boss Recall Full Lifecycle & Reload Resilience (Review Focus #4)
# ---------------------------------------------------------------------------


def test_boss_stage1_grading_strips_answers_and_persists_reload(
    conn, registry: CurriculumRegistry
) -> None:
    act_slug = "arrays-hashing"
    act = registry.get_act(act_slug)
    assert act is not None
    correct_answers = [q["correct_index"] for q in act["boss_quiz"]]

    # Solve 6 problems in Act 1: 5 clean, 1 hinted (clean_mastery=0)
    probs = registry.problems_for_act(act_slug)
    for p in probs[:5]:
        gamification.award_problem_solve(
            conn, registry, p["slug"], runtime_ms=5.0, code="pass", today="2026-12-25"
        )
    dirty_slug = probs[5]["slug"]
    db.upsert_problem_progress(conn, dirty_slug, hints_revealed=2)
    gamification.award_problem_solve(
        conn, registry, dirty_slug, runtime_ms=5.0, code="pass", today="2026-12-25"
    )
    assert db.get_problem_progress(conn, dirty_slug)["clean_mastery"] == 0

    # Start session: Stage 1 active, correct_index & explanation stripped
    session = gamification.start_boss_session(conn, registry, act_slug, today="2026-12-25")
    assert session["stage"] == 1
    assert session["stage1_passed"] is False
    assert session["cold_problem"] is None
    assert len(session["quiz_questions"]) == 3
    for q in session["quiz_questions"]:
        assert "correct_index" not in q
        assert "explanation" not in q
        assert len(q["options"]) >= 2

    # Wrong answer count raises ValueError
    with pytest.raises(ValueError):
        gamification.grade_boss_quiz(conn, registry, act_slug, [0, 1])

    # Retry Stage 2 before passing Stage 1 raises ValueError
    with pytest.raises(ValueError):
        gamification.retry_boss_stage2(conn, registry, act_slug)

    # Fail Stage 1 with 1/3
    wrong_1 = [
        correct_answers[0],
        (correct_answers[1] + 1) % 4,
        (correct_answers[2] + 1) % 4,
    ]
    fail_res = gamification.grade_boss_quiz(conn, registry, act_slug, wrong_1)
    assert fail_res["score"] == 1
    assert fail_res["passed"] is False
    assert fail_res["stage1_passed"] is False
    assert fail_res["cold_problem"] is None
    assert len(fail_res["results"]) == 3
    assert all("explanation" in r for r in fail_res["results"])

    # Pass Stage 1 with 2/3 -> picks clean_mastery=0 problem (dirty_slug)!
    pass_2 = [
        correct_answers[0],
        correct_answers[1],
        (correct_answers[2] + 1) % 4,
    ]
    pass_res = gamification.grade_boss_quiz(conn, registry, act_slug, pass_2)
    assert pass_res["score"] == 2
    assert pass_res["passed"] is True
    assert pass_res["stage1_passed"] is True
    assert pass_res["best_quiz_score"] == 2
    assert pass_res["active_cold_problem_slug"] == dirty_slug
    assert pass_res["cold_problem"] is not None
    assert pass_res["cold_problem"]["slug"] == dirty_slug
    assert "hints" not in pass_res["cold_problem"]
    assert "solution" not in pass_res["cold_problem"]
    assert "hidden_tests" not in pass_res["cold_problem"]

    # Reload resilience (Review Focus #4): start_boss_session resumes Stage 2 with exact problem!
    reloaded = gamification.start_boss_session(conn, registry, act_slug, today="2026-12-25")
    assert reloaded["stage"] == 2
    assert reloaded["stage1_passed"] is True
    assert reloaded["active_cold_problem_slug"] == dirty_slug
    assert reloaded["cold_problem"]["slug"] == dirty_slug

    # Failed Stage 2 attempt increments attempts, awards 0 XP, keeps Stage 1 passed & active problem
    failed_s2 = gamification.complete_boss_cold_solve(
        conn, registry, act_slug, passed=False, today="2026-12-25"
    )
    assert failed_s2["passed"] is False
    assert failed_s2["xp_gained"] == 0
    assert failed_s2["boss_progress"]["attempts"] == 1
    assert failed_s2["boss_progress"]["stage1_passed"] == 1
    assert failed_s2["boss_progress"]["active_cold_problem_slug"] == dirty_slug

    # Retry Stage 2 picks a DIFFERENT solved problem without resetting Stage 1
    retried = gamification.retry_boss_stage2(conn, registry, act_slug)
    assert retried["stage1_passed"] is True
    assert retried["active_cold_problem_slug"] != dirty_slug
    assert retried["active_cold_problem_slug"] in {p["slug"] for p in probs[:5]}
    assert db.get_boss_progress(conn, act_slug)["stage1_passed"] == 1
    assert (
        db.get_boss_progress(conn, act_slug)["active_cold_problem_slug"]
        == retried["active_cold_problem_slug"]
    )


def test_boss_cold_selection_free_roam_fallback_when_zero_solved(
    conn, registry: CurriculumRegistry
) -> None:
    act_slug = "tries"
    act = registry.get_act(act_slug)
    assert act is not None
    db.update_profile(conn, free_roam=1)

    correct = [q["correct_index"] for q in act["boss_quiz"]]
    res = gamification.grade_boss_quiz(conn, registry, act_slug, correct)
    assert res["stage1_passed"] is True
    act_slugs = {p["slug"] for p in registry.problems_for_act(act_slug)}
    assert res["active_cold_problem_slug"] in act_slugs


def test_boss_clear_spaced_repetition_and_early_repeat_idempotency(
    conn, registry: CurriculumRegistry
) -> None:
    act_slug = "tries"  # 3 problems
    act = registry.get_act(act_slug)
    assert act is not None
    correct = [q["correct_index"] for q in act["boss_quiz"]]
    probs = registry.problems_for_act(act_slug)

    # Solve all 3 problems in Tries, with #1 hinted (clean_mastery=0)
    db.upsert_problem_progress(conn, probs[0]["slug"], hints_revealed=3)
    gamification.award_problem_solve(
        conn, registry, probs[0]["slug"], runtime_ms=5.0, code="pass", today="2026-12-25"
    )
    for p in probs[1:]:
        gamification.award_problem_solve(
            conn, registry, p["slug"], runtime_ms=5.0, code="pass", today="2026-12-25"
        )
    assert db.get_problem_progress(conn, probs[0]["slug"])["clean_mastery"] == 0

    xp_before_boss = db.get_profile(conn)["xp"]

    # Pass Stage 1 -> selects probs[0] (clean_mastery=0)
    s1 = gamification.grade_boss_quiz(conn, registry, act_slug, correct)
    assert s1["active_cold_problem_slug"] == probs[0]["slug"]

    # First Boss Clear on 2026-12-25: +150 XP, clean_mastery=1 restored, next_review_at=+2d
    clear1 = gamification.complete_boss_cold_solve(
        conn, registry, act_slug, passed=True, today="2026-12-25"
    )
    assert clear1["passed"] is True
    assert clear1["xp_gained"] == 150
    assert clear1["clean_mastery"] is True
    assert RewardOut(**clear1).xp_gained == 150
    assert db.get_profile(conn)["xp"] == xp_before_boss + 150
    assert db.get_problem_progress(conn, probs[0]["slug"])["clean_mastery"] == 1
    assert db.get_daily_activity(conn, "2026-12-25")["bosses_cleared"] == 1

    bp1 = clear1["boss_progress"]
    assert bp1["passed"] == 1
    assert bp1["stage1_passed"] == 0
    assert bp1["active_cold_problem_slug"] is None
    assert bp1["review_count"] == 0
    assert bp1["next_review_at"] == "2026-12-27"

    # Act should now have Gold mastery (all 3 solved + boss passed) and NOT due yet on Dec 26
    state_dec26 = gamification.compute_campaign_state(conn, registry, today="2026-12-26")
    tries_dec26 = {a["slug"]: a for a in state_dec26["acts"]}["tries"]
    assert tries_dec26["mastery_tier"] == "gold"
    assert tries_dec26["boss_due"] is False
    assert state_dec26["due_boss_recalls"] == []

    # Early non-due repeat on Dec 26 -> 0 XP, no daily_activity bump, next_review_at unchanged
    gamification.grade_boss_quiz(conn, registry, act_slug, correct)
    early = gamification.complete_boss_cold_solve(
        conn, registry, act_slug, passed=True, today="2026-12-26"
    )
    assert early["xp_gained"] == 0
    assert early["boss_progress"]["review_count"] == 0
    assert early["boss_progress"]["next_review_at"] == "2026-12-27"
    assert db.get_profile(conn)["xp"] == xp_before_boss + 150
    assert db.get_daily_activity(conn, "2026-12-26")["bosses_cleared"] == 0

    # On Dec 27 -> Boss Recall is DUE!
    state_dec27 = gamification.compute_campaign_state(conn, registry, today="2026-12-27")
    tries_dec27 = {a["slug"]: a for a in state_dec27["acts"]}["tries"]
    assert tries_dec27["boss_due"] is True
    assert [d["act_slug"] for d in state_dec27["due_boss_recalls"]] == ["tries"]

    # Due Review #1 clear on Dec 27 -> +40 XP, review_count=1, next_review_at=+4d (Dec 31)
    gamification.grade_boss_quiz(conn, registry, act_slug, correct)
    rev1 = gamification.complete_boss_cold_solve(
        conn, registry, act_slug, passed=True, today="2026-12-27"
    )
    assert rev1["xp_gained"] == 40
    assert rev1["boss_progress"]["review_count"] == 1
    assert rev1["boss_progress"]["next_review_at"] == "2026-12-31"
    assert db.get_daily_activity(conn, "2026-12-27")["bosses_cleared"] == 1
    assert db.get_profile(conn)["xp"] == xp_before_boss + 190

    # Due Review #2 clear on Dec 31 -> +40 XP, review_count=2, next_review_at=+7d (2027-01-07)
    gamification.grade_boss_quiz(conn, registry, act_slug, correct)
    rev2 = gamification.complete_boss_cold_solve(
        conn, registry, act_slug, passed=True, today="2026-12-31"
    )
    assert rev2["xp_gained"] == 40
    assert rev2["boss_progress"]["review_count"] == 2
    assert rev2["boss_progress"]["next_review_at"] == "2027-01-07"
    assert db.get_profile(conn)["xp"] == xp_before_boss + 230

    # Due Review #3 clear on 2027-01-07 -> +40 XP, review_count=3, next_review_at=+7d (2027-01-14)
    gamification.grade_boss_quiz(conn, registry, act_slug, correct)
    rev3 = gamification.complete_boss_cold_solve(
        conn, registry, act_slug, passed=True, today="2027-01-07"
    )
    assert rev3["xp_gained"] == 40
    assert rev3["boss_progress"]["review_count"] == 3
    assert rev3["boss_progress"]["next_review_at"] == "2027-01-14"


def test_forge_streak_bonus_level_up_and_unknown_slug_guards(
    conn, registry: CurriculumRegistry
) -> None:
    # Day 1: 2 forge lessons = 80 XP (Level 1)
    r1 = gamification.award_forge_completion(
        conn, registry, registry.forge_lessons[0]["slug"], code="pass", today="2026-12-25"
    )
    r2 = gamification.award_forge_completion(
        conn, registry, registry.forge_lessons[1]["slug"], code="pass", today="2026-12-25"
    )
    assert r1["leveled_up"] is False
    assert r2["leveled_up"] is False
    assert db.get_profile(conn)["xp"] == 80

    # Day 2 (streak=2 -> +10%): 40 + 4 = 44 XP -> total 124 XP >= 120 -> Level 2!
    r3 = gamification.award_forge_completion(
        conn, registry, registry.forge_lessons[2]["slug"], code="pass", today="2026-12-26"
    )
    assert r3["base_xp"] == 40
    assert r3["streak_bonus"] == 4
    assert r3["xp_gained"] == 44
    assert r3["leveled_up"] is True
    assert r3["new_level"] == 2
    assert db.get_profile(conn)["level"] == 2

    with pytest.raises(ValueError):
        gamification.award_forge_completion(conn, registry, "no-such-forge", code="")
    with pytest.raises(ValueError):
        gamification.award_problem_solve(conn, registry, "no-such-problem", 1.0, code="")
    with pytest.raises(ValueError):
        gamification.start_boss_session(conn, registry, "no-such-act")
    with pytest.raises(ValueError):
        gamification.grade_boss_quiz(conn, registry, "no-such-act", [0, 0, 0])
    with pytest.raises(ValueError):
        gamification.retry_boss_stage2(conn, registry, "no-such-act")
    with pytest.raises(ValueError):
        gamification.complete_boss_cold_solve(conn, registry, "no-such-act", passed=True)


def test_boss_priority2_only_picks_solved_and_repairs_missing_active_slug(
    conn, registry: CurriculumRegistry
) -> None:
    act_slug = "tries"  # 3 problems
    probs = registry.problems_for_act(act_slug)
    solved_set = {probs[0]["slug"], probs[1]["slug"]}
    unsolved_slug = probs[2]["slug"]

    # Solve 2 of 3 cleanly (clean_mastery=1)
    for slug in solved_set:
        gamification.award_problem_solve(
            conn, registry, slug, runtime_ms=4.0, code="pass", today="2026-12-25"
        )

    # Simulate DB having stage1_passed=1 with missing active_cold_problem_slug
    db.upsert_boss_progress(conn, act_slug, stage1_passed=1, active_cold_problem_slug=None)

    session = gamification.start_boss_session(conn, registry, act_slug, today="2026-12-25")
    assert session["stage"] == 2
    picked = session["active_cold_problem_slug"]
    assert picked in solved_set
    assert picked != unsolved_slug

    # Reload returns exact same persisted slug
    reloaded = gamification.start_boss_session(conn, registry, act_slug, today="2026-12-25")
    assert reloaded["active_cold_problem_slug"] == picked

    # Retry switches to the OTHER solved problem (never the unsolved one)
    retried = gamification.retry_boss_stage2(conn, registry, act_slug)
    assert retried["active_cold_problem_slug"] in solved_set
    assert retried["active_cold_problem_slug"] != picked
    assert retried["active_cold_problem_slug"] != unsolved_slug
