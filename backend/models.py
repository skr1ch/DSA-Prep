from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

RunStatus = Literal[
    "accepted",
    "wrong_answer",
    "runtime_error",
    "timeout",
    "syntax_error",
    "input_error",
]


class TestCaseResult(BaseModel):
    __test__ = False

    index: int
    name: str
    passed: bool
    input_display: str = ""
    expected_display: str = ""
    actual_display: str = ""
    stdout: str = ""
    error: str | None = None
    runtime_ms: float = 0.0


class RewardOut(BaseModel):
    xp_gained: int = 0
    base_xp: int = 0
    clean_bonus: int = 0
    streak_bonus: int = 0
    penalty_pct: int = 0
    leveled_up: bool = False
    new_level: int = 1
    new_rank: str = "Syntax Initiate"
    unlocked_acts: list[str] = Field(default_factory=list)
    clean_mastery: bool = False


class RunRequest(BaseModel):
    code: str
    custom_input: str | None = None


class RunResponse(BaseModel):
    status: RunStatus
    passed_count: int
    total_count: int
    total_runtime_ms: float
    peak_memory_kb: float
    results: list[TestCaseResult] = Field(default_factory=list)
    error: str | None = None
    reward: RewardOut | None = None


class DraftIn(BaseModel):
    code: str


class NotesIn(BaseModel):
    notes_md: str


class ForgeRunIn(BaseModel):
    code: str


class SettingsPatchIn(BaseModel):
    free_roam: bool | None = None
    editor_font_size: int | None = Field(default=None, ge=13, le=18)


class ResetAllIn(BaseModel):
    confirm: str = Field(min_length=1)


class BossQuizSubmitIn(BaseModel):
    answers: list[int]
    elapsed_seconds: float | None = None


class BossCodeSubmitIn(BaseModel):
    code: str
    elapsed_seconds: float | None = None


class ProfileOut(BaseModel):
    xp: int
    level: int
    rank: str = "Syntax Initiate"
    streak_days: int
    last_active_date: str | None = None
    sprint_start_date: str | None = None
    free_roam: bool
    editor_font_size: int
    xp_current_level: int = 0
    xp_next_level: int = 120
