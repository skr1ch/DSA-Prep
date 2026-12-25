export type RunStatus =
  | "accepted"
  | "wrong_answer"
  | "runtime_error"
  | "timeout"
  | "syntax_error"
  | "input_error";

export type ProblemDifficulty = "Easy" | "Medium" | "Hard";
export type ProblemStatus = "unstarted" | "attempted" | "solved";
export type MasteryTier = "none" | "bronze" | "silver" | "gold";
export type SprintPace = "ahead" | "on_track" | "behind";

export interface HealthResponse {
  status: string;
  problems_count: number;
  forge_count: number;
}

export interface Profile {
  xp: number;
  level: number;
  rank: string;
  streak_days: number;
  last_active_date: string | null;
  sprint_start_date: string | null;
  free_roam: boolean;
  editor_font_size: number;
  xp_current_level: number;
  xp_next_level: number;
  progress_pct: number;
}

export interface SettingsPatchIn {
  free_roam?: boolean;
  editor_font_size?: number;
}

export interface SprintUnit {
  kind: "forge" | "problem";
  slug: string;
  title: string;
  act_slug: string;
  act_title: string;
  difficulty: string;
  unlocked: boolean;
}

export interface SprintState {
  sprint_start_date: string | null;
  today: string;
  day_number: number;
  total_days: number;
  days_left: number;
  is_overtime: boolean;
  total_units: number;
  completed_units: number;
  remaining_units: number;
  today_completed: number;
  daily_quota: number;
  pace: SprintPace;
  today_mission: SprintUnit[];
  next_unit: SprintUnit | null;
}

export interface ForgeLessonSummary {
  slug: string;
  order: number;
  title: string;
  summary: string;
  xp: number;
  completed: boolean;
  xp_earned: number;
  completed_at?: string | null;
  has_draft?: boolean;
}

export interface ForgeState {
  slug: "python-forge";
  order: 0;
  title: string;
  unlocked: boolean;
  completed_count: number;
  total_count: number;
  mastered: boolean;
  lessons: ForgeLessonSummary[];
}

export interface ProblemPip {
  slug: string;
  title: string;
  difficulty: ProblemDifficulty;
  status: ProblemStatus;
  clean_mastery: boolean;
}

export interface ActSummary {
  order: number;
  slug: string;
  title: string;
  short_title: string;
  prerequisites: string[];
  sprint_day: number;
  unlocked: boolean;
  solved_count: number;
  total_count: number;
  unlock_threshold: number;
  mastery_tier: MasteryTier;
  boss_unlocked: boolean;
  boss_passed: boolean;
  boss_stage1_passed: boolean;
  boss_due: boolean;
  boss_next_review_at: string | null;
  boss_review_count: number;
  pips: ProblemPip[];
}

export interface DueBossRecall {
  act_slug: string;
  act_title: string;
  order: number;
  next_review_at: string | null;
  review_count: number;
}

export interface DifficultyCount {
  solved: number;
  total: number;
}

export interface CampaignSummary {
  total_units: number;
  completed_units: number;
  forge_completed: number;
  forge_total: number;
  problems_solved: number;
  problems_total: number;
  clean_mastery_count: number;
  bosses_passed: number;
  bosses_total: number;
  by_difficulty: Record<ProblemDifficulty, DifficultyCount>;
}

export interface CampaignState {
  profile: Profile;
  sprint: SprintState;
  forge: ForgeState;
  acts: ActSummary[];
  due_boss_recalls: DueBossRecall[];
  summary: CampaignSummary;
}

export interface SprintResponse {
  sprint: SprintState;
  due_boss_recalls: DueBossRecall[];
  profile: Profile;
}

/* Forge endpoints */

export interface ForgeTestSummary {
  name: string;
  description: string;
}

export interface ForgeLessonDetail {
  order: number;
  slug: string;
  title: string;
  summary: string;
  monograph: string;
  comparison_note: string;
  syntax_reference: string;
  xp: number;
  starter_code: string;
  solution_code: string;
  tests: ForgeTestSummary[];
  code_draft: string | null;
  completed: boolean;
  xp_earned: number;
  completed_at: string | null;
  prev_slug: string | null;
  next_slug: string | null;
}

export interface DraftSaveResponse {
  slug: string;
  saved: boolean;
  code_draft: string | null;
}

export interface NotesSaveResponse {
  slug: string;
  saved: boolean;
  notes_md: string;
}

/* Acts endpoints */

export interface ActBriefingTrigger {
  signal: string;
  reach_for: string;
}

export interface ActBriefingComplexityRow {
  operation: string;
  time: string;
  space: string;
  note: string;
}

export interface ActBriefing {
  mental_model: string;
  triggers: ActBriefingTrigger[];
  template: string;
  complexity_table: ActBriefingComplexityRow[];
  traps: string[];
}

export interface ActProblemRow {
  id: number;
  slug: string;
  title: string;
  order: number;
  difficulty: ProblemDifficulty;
  pattern_tags: string[];
  status: ProblemStatus;
  clean_mastery: boolean;
  best_runtime_ms: number | null;
  xp_earned: number;
  attempts: number;
  hints_revealed: number;
  solution_peeked: boolean;
}

export interface ActBossSummary {
  unlocked: boolean;
  passed: boolean;
  stage1_passed: boolean;
  due: boolean;
  best_quiz_score: number;
  attempts: number;
  review_count: number;
  passed_at: string | null;
  next_review_at: string | null;
  active_cold_problem_slug: string | null;
}

export interface ActDetail {
  order: number;
  slug: string;
  title: string;
  short_title: string;
  prerequisites: string[];
  sprint_day: number;
  briefing: ActBriefing;
  unlocked: boolean;
  solved_count: number;
  total_count: number;
  unlock_threshold: number;
  mastery_tier: MasteryTier;
  problems: ActProblemRow[];
  boss: ActBossSummary;
}

/* Problem endpoints */

export interface ProblemExample {
  input: string;
  output: string;
  explanation?: string;
}

export interface VisibleTestCase {
  name: string;
  input: unknown[];
  expected: unknown;
}

export interface ProblemSolution {
  code: string;
  time_complexity: string;
  space_complexity: string;
  explanation: string;
}

export interface SubmissionRecord {
  id: number;
  problem_slug: string;
  status: RunStatus;
  passed_count: number;
  total_count: number;
  runtime_ms: number;
  peak_memory_kb: number;
  code: string;
  created_at: string;
}

export interface ProblemDetail {
  id: number;
  slug: string;
  title: string;
  act_slug: string;
  order: number;
  difficulty: ProblemDifficulty;
  pattern_tags: string[];
  statement: string;
  examples: ProblemExample[];
  constraints: string[];
  starter_code: string;
  method_name: string | null;
  runner_type: string;
  visible_tests: VisibleTestCase[];
  act: {
    order: number;
    slug: string;
    title: string;
    short_title: string;
    briefing: ActBriefing;
  };
  prev_slug: string | null;
  next_slug: string | null;
  code_draft: string | null;
  notes_md: string;
  status: ProblemStatus;
  attempts: number;
  hints_revealed: number;
  total_hints: number;
  hints: string[];
  solution_peeked: boolean;
  clean_mastery: boolean;
  xp_earned: number;
  best_runtime_ms: number | null;
  solved_at: string | null;
  solution: ProblemSolution | null;
  recent_submissions: SubmissionRecord[];
}

export interface TestCaseResult {
  index: number;
  name: string;
  passed: boolean;
  input_display: string;
  expected_display: string;
  actual_display: string;
  stdout: string;
  error: string | null;
  runtime_ms: number;
}

export interface RewardOut {
  already_completed?: boolean;
  already_solved?: boolean;
  xp_gained: number;
  base_xp: number;
  clean_bonus: number;
  streak_bonus: number;
  penalty_pct: number;
  leveled_up: boolean;
  new_level: number;
  new_rank: string;
  unlocked_acts: string[];
  clean_mastery: boolean;
}

export interface RunResponse {
  status: RunStatus;
  passed_count: number;
  total_count: number;
  total_runtime_ms: number;
  peak_memory_kb: number;
  results: TestCaseResult[];
  error: string | null;
  reward: RewardOut | null;
}

export interface HintRevealResponse {
  slug: string;
  hints_revealed: number;
  total_hints: number;
  hints: string[];
  penalty_pct: number;
}

export interface SolutionRevealResponse {
  slug: string;
  solution: ProblemSolution;
  solution_peeked: boolean;
  penalty_applied: boolean;
}

/* Boss Recall endpoints */

export interface BossQuizQuestion {
  id: string;
  scenario: string;
  options: string[];
}

export interface BossColdProblem {
  id: number;
  slug: string;
  title: string;
  act_slug: string;
  difficulty: ProblemDifficulty;
  statement: string;
  examples: ProblemExample[];
  constraints: string[];
  starter_code: string;
  method_name: string | null;
  runner_type: string;
  visible_tests: VisibleTestCase[];
}

export interface BossSession {
  act_slug: string;
  act_title: string;
  stage: 1 | 2;
  stage1_passed: boolean;
  passed: boolean;
  boss_unlocked: boolean;
  boss_due: boolean;
  best_quiz_score: number;
  attempts: number;
  review_count: number;
  passed_at: string | null;
  next_review_at: string | null;
  quiz_questions: BossQuizQuestion[];
  active_cold_problem_slug: string | null;
  cold_problem: BossColdProblem | null;
}

export interface BossQuizItemResult {
  id: string;
  selected_index: number;
  correct_index: number;
  correct: boolean;
  explanation: string;
}

export interface BossQuizGradeResponse {
  act_slug: string;
  score: number;
  total: number;
  pass_threshold: number;
  passed: boolean;
  stage1_passed: boolean;
  best_quiz_score: number;
  results: BossQuizItemResult[];
  active_cold_problem_slug: string | null;
  cold_problem: BossColdProblem | null;
}

export interface BossRetryStage2Response {
  act_slug: string;
  stage1_passed: boolean;
  active_cold_problem_slug: string;
  cold_problem: BossColdProblem;
}

export interface BossProgressRecord {
  act_slug: string;
  passed: number;
  stage1_passed: number;
  best_quiz_score: number;
  active_cold_problem_slug: string | null;
  attempts: number;
  review_count: number;
  passed_at: string | null;
  next_review_at: string | null;
}

export interface BossColdResult {
  passed: boolean;
  reward_type: "none" | "first_clear" | "due_review" | "early_repeat";
  xp_gained: number;
  base_xp: number;
  clean_bonus: number;
  streak_bonus: number;
  penalty_pct: number;
  leveled_up: boolean;
  new_level: number;
  new_rank: string;
  unlocked_acts: string[];
  clean_mastery: boolean;
  boss_progress: BossProgressRecord;
}

export interface BossCodeSubmitResponse extends RunResponse {
  boss_result: BossColdResult;
}
