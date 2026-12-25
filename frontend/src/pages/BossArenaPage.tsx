import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import {
  AlertCircle,
  ArrowLeft,
  ArrowRight,
  Award,
  CheckCircle2,
  Clock,
  Crown,
  Lock,
  RefreshCw,
  RotateCcw,
  Shuffle,
  Sparkles,
  Unlock,
  XCircle,
} from "lucide-react";
import { api, ApiError } from "../api/client";
import { useCampaign } from "../context/CampaignContext";
import type {
  BossColdProblem,
  BossColdResult,
  BossQuizGradeResponse,
  BossSession,
  RunResponse,
} from "../types/api";
import { CodeWorkspace } from "../components/CodeWorkspace";
import { MarkdownView } from "../components/MarkdownView";
import { SplitPane } from "../components/SplitPane";

const STAGE1_DURATION_SEC = 90;
const STAGE2_DURATION_SEC = 15 * 60;

function formatTimer(seconds: number): string {
  const clamped = Math.max(0, Math.floor(seconds));
  const mins = Math.floor(clamped / 60);
  const secs = clamped % 60;
  return `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
}

function bossDraftKey(actSlug: string, problemSlug: string): string {
  return `cf-boss-draft:${actSlug}:${problemSlug}`;
}

export function BossArenaPage() {
  const { actSlug = "" } = useParams<{ actSlug: string }>();
  const navigate = useNavigate();
  const { campaign, refreshCampaign } = useCampaign();

  const [session, setSession] = useState<BossSession | null>(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [lockedMessage, setLockedMessage] = useState<string | null>(null);

  // Stage 1 quiz state
  const [answers, setAnswers] = useState<Record<number, number>>({});
  const [quizSubmitting, setQuizSubmitting] = useState(false);
  const [quizGrade, setQuizGrade] = useState<BossQuizGradeResponse | null>(null);
  const [quizError, setQuizError] = useState<string | null>(null);

  // Stage 2 cold re-solve state
  const [coldProblem, setColdProblem] = useState<BossColdProblem | null>(null);
  const [code, setCode] = useState("");
  const [running, setRunning] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [swappingProblem, setSwappingProblem] = useState(false);
  const [lastAction, setLastAction] = useState<"run" | "submit" | null>(null);
  const [runResult, setRunResult] = useState<RunResponse | null>(null);
  const [runError, setRunError] = useState<string | null>(null);

  // Boss clear summary
  const [clearResult, setClearResult] = useState<BossColdResult | null>(null);

  // Countdown timer
  const [stageView, setStageView] = useState<1 | 2>(1);
  const [secondsLeft, setSecondsLeft] = useState<number>(STAGE1_DURATION_SEC);
  const stageStartEpochRef = useRef<number>(Date.now());

  const freeRoam = campaign?.profile.free_roam ?? false;

  const initColdProblemCode = useCallback(
    (targetActSlug: string, prob: BossColdProblem) => {
      let initial = prob.starter_code;
      try {
        const stored = window.sessionStorage.getItem(
          bossDraftKey(targetActSlug, prob.slug)
        );
        if (stored !== null) {
          initial = stored;
        }
      } catch {
        // Ignore sessionStorage errors.
      }
      setColdProblem(prob);
      setCode(initial);
      setRunResult(null);
      setRunError(null);
      setLastAction(null);
    },
    []
  );

  const loadSession = useCallback(
    async (targetActSlug: string) => {
      setLoading(true);
      setLoadError(null);
      setLockedMessage(null);
      setQuizGrade(null);
      setQuizError(null);
      setAnswers({});
      setClearResult(null);

      try {
        const data = await api.getBossSession(targetActSlug);
        setSession(data);
        if (data.stage === 2 && data.cold_problem) {
          setStageView(2);
          initColdProblemCode(targetActSlug, data.cold_problem);
          setSecondsLeft(STAGE2_DURATION_SEC);
          stageStartEpochRef.current = Date.now();
        } else {
          setStageView(1);
          setColdProblem(null);
          setSecondsLeft(STAGE1_DURATION_SEC);
          stageStartEpochRef.current = Date.now();
        }
      } catch (err) {
        if (err instanceof ApiError && err.status === 403) {
          setLockedMessage(err.detail);
        } else {
          setLoadError(
            err instanceof ApiError
              ? err.detail
              : "Unable to initialize Boss Recall Arena."
          );
        }
        setSession(null);
      } finally {
        setLoading(false);
      }
    },
    [initColdProblemCode]
  );

  useEffect(() => {
    if (!actSlug) return;
    void loadSession(actSlug);
  }, [actSlug, freeRoam, loadSession]);

  // Countdown tick (pauses on quiz review or clear view)
  const timerPaused =
    loading ||
    Boolean(loadError) ||
    Boolean(lockedMessage) ||
    Boolean(clearResult) ||
    (stageView === 1 && quizGrade !== null);

  useEffect(() => {
    if (timerPaused) return;
    const id = window.setInterval(() => {
      setSecondsLeft((prev) => (prev > 0 ? prev - 1 : 0));
    }, 1000);
    return () => window.clearInterval(id);
  }, [timerPaused]);

  const handleCodeChange = useCallback(
    (nextCode: string) => {
      setCode(nextCode);
      if (actSlug && coldProblem) {
        try {
          window.sessionStorage.setItem(
            bossDraftKey(actSlug, coldProblem.slug),
            nextCode
          );
        } catch {
          // Ignore sessionStorage write errors.
        }
      }
    },
    [actSlug, coldProblem]
  );

  const handleSubmitQuiz = async () => {
    if (!session || quizSubmitting) return;
    const questionCount = session.quiz_questions.length;
    const orderedAnswers: number[] = [];
    for (let i = 0; i < questionCount; i += 1) {
      if (answers[i] === undefined) return;
      orderedAnswers.push(answers[i]);
    }

    const elapsed = Math.round((Date.now() - stageStartEpochRef.current) / 1000);
    setQuizSubmitting(true);
    setQuizError(null);
    try {
      const grade = await api.submitBossQuiz(actSlug, orderedAnswers, elapsed);
      setQuizGrade(grade);
      if (grade.passed && grade.cold_problem) {
        setSession((prev) =>
          prev
            ? {
                ...prev,
                stage: 2,
                stage1_passed: true,
                best_quiz_score: grade.best_quiz_score,
                active_cold_problem_slug: grade.active_cold_problem_slug,
                cold_problem: grade.cold_problem,
              }
            : prev
        );
      }
    } catch (err) {
      setQuizError(
        err instanceof ApiError ? err.detail : "Unable to grade Pattern Quiz."
      );
    } finally {
      setQuizSubmitting(false);
    }
  };

  const handleProceedToStage2 = () => {
    const prob = quizGrade?.cold_problem ?? session?.cold_problem;
    if (!prob) return;
    initColdProblemCode(actSlug, prob);
    setStageView(2);
    setSecondsLeft(STAGE2_DURATION_SEC);
    stageStartEpochRef.current = Date.now();
  };

  const handleRetryQuiz = () => {
    setAnswers({});
    setQuizGrade(null);
    setQuizError(null);
    setSecondsLeft(STAGE1_DURATION_SEC);
    stageStartEpochRef.current = Date.now();
  };

  const handleRunVisible = useCallback(async () => {
    if (!coldProblem || running || submitting) return;
    setRunning(true);
    setRunError(null);
    setLastAction("run");
    try {
      const res = await api.runProblemCode(coldProblem.slug, code, "run");
      setRunResult(res);
    } catch (err) {
      setRunError(
        err instanceof ApiError ? err.detail : "Unable to run visible tests."
      );
    } finally {
      setRunning(false);
    }
  }, [coldProblem, running, submitting, code]);

  const handleSubmitColdSolve = useCallback(async () => {
    if (!coldProblem || running || submitting) return;
    const elapsed = Math.round((Date.now() - stageStartEpochRef.current) / 1000);
    setSubmitting(true);
    setRunError(null);
    setLastAction("submit");
    try {
      const res = await api.submitBossCode(actSlug, code, elapsed);
      setRunResult(res);
      if (res.boss_result.passed) {
        try {
          window.sessionStorage.removeItem(bossDraftKey(actSlug, coldProblem.slug));
        } catch {
          // Ignore storage errors.
        }
        setClearResult(res.boss_result);
        void refreshCampaign();
      }
    } catch (err) {
      setRunError(
        err instanceof ApiError ? err.detail : "Unable to evaluate cold re-solve."
      );
    } finally {
      setSubmitting(false);
    }
  }, [coldProblem, running, submitting, actSlug, code, refreshCampaign]);

  const handleTryDifferentProblem = async () => {
    if (swappingProblem || running || submitting) return;
    setSwappingProblem(true);
    setRunError(null);
    try {
      const resp = await api.retryBossStage2(actSlug);
      if (coldProblem) {
        try {
          window.sessionStorage.removeItem(bossDraftKey(actSlug, coldProblem.slug));
        } catch {
          // Ignore storage errors.
        }
      }
      initColdProblemCode(actSlug, resp.cold_problem);
      setSession((prev) =>
        prev
          ? {
              ...prev,
              active_cold_problem_slug: resp.active_cold_problem_slug,
              cold_problem: resp.cold_problem,
            }
          : prev
      );
      setSecondsLeft(STAGE2_DURATION_SEC);
      stageStartEpochRef.current = Date.now();
    } catch (err) {
      setRunError(
        err instanceof ApiError
          ? err.detail
          : "Unable to select a different cold re-solve problem."
      );
    } finally {
      setSwappingProblem(false);
    }
  };

  const actTitlesBySlug = useMemo(() => {
    const map: Record<string, string> = {};
    for (const act of campaign?.acts ?? []) {
      map[act.slug] = `Act ${act.order}: ${act.title}`;
    }
    return map;
  }, [campaign?.acts]);

  const timerTone =
    secondsLeft === 0
      ? "expired"
      : stageView === 1
      ? secondsLeft <= 20
        ? "warn"
        : "normal"
      : secondsLeft <= 180
      ? "warn"
      : "normal";

  if (loading) {
    return (
      <div className="cf-hub-scroll" aria-busy="true">
        <div className="cf-hub-container">
          <div className="cf-skeleton" style={{ width: "100%", height: 52, marginBottom: 20 }} />
          <div className="cf-skeleton" style={{ width: "100%", height: 220, marginBottom: 14 }} />
          <div className="cf-skeleton" style={{ width: "100%", height: 220 }} />
        </div>
      </div>
    );
  }

  if (lockedMessage) {
    return (
      <div className="cf-hub-scroll">
        <div className="cf-boss-locked-card" role="status">
          <div className="cf-callout-head">
            <Lock size={16} strokeWidth={1.75} aria-hidden="true" />
            <span>Boss Recall Locked</span>
          </div>
          <p>{lockedMessage}</p>
          <div style={{ display: "flex", gap: 10 }}>
            <Link to={`/act/${actSlug}`} className="cf-btn cf-btn-primary">
              <ArrowLeft size={14} strokeWidth={1.75} aria-hidden="true" />
              <span>Return to Act Hub</span>
            </Link>
            <Link to="/" className="cf-btn cf-btn-secondary">
              <span>Campaign Schematic</span>
            </Link>
          </div>
        </div>
      </div>
    );
  }

  if (loadError || !session) {
    return (
      <div className="cf-hub-scroll">
        <div className="cf-error-state" role="alert">
          <h2>Boss Arena unavailable</h2>
          <p>{loadError ?? "Could not load Boss Recall session."}</p>
          <div style={{ display: "flex", gap: 8 }}>
            <button
              type="button"
              className="cf-btn cf-btn-primary"
              onClick={() => void loadSession(actSlug)}
            >
              <RefreshCw size={14} strokeWidth={1.75} aria-hidden="true" />
              <span>Retry</span>
            </button>
            <Link to="/" className="cf-btn cf-btn-secondary">
              <span>Campaign</span>
            </Link>
          </div>
        </div>
      </div>
    );
  }

  const allAnswered =
    session.quiz_questions.length > 0 &&
    session.quiz_questions.every((_, idx) => answers[idx] !== undefined);

  return (
    <div className="cf-boss-shell">
      <header className="cf-boss-bar">
        <div className="cf-boss-bar-left">
          <Link to={`/act/${actSlug}`} className="cf-strip-back">
            <ArrowLeft size={14} strokeWidth={1.75} aria-hidden="true" />
            <span>Act Hub</span>
          </Link>
          <div className="cf-strip-divider" aria-hidden="true" />
          <div className="cf-boss-bar-title">
            <Crown size={15} strokeWidth={1.75} className="cf-boss-crown" aria-hidden="true" />
            <span>{session.act_title} — Boss Recall</span>
          </div>
        </div>

        <ol className="cf-boss-stepper" aria-label="Boss Recall stages">
          <li
            className="cf-step-item"
            data-state={
              clearResult || stageView === 2
                ? "done"
                : "active"
            }
          >
            <span className="cf-step-num mono">1</span>
            <span>Pattern Quiz</span>
          </li>
          <li
            className="cf-step-item"
            data-state={
              clearResult
                ? "done"
                : stageView === 2
                ? "active"
                : "upcoming"
            }
          >
            <span className="cf-step-num mono">2</span>
            <span>Cold Re-Solve</span>
          </li>
          <li
            className="cf-step-item"
            data-state={clearResult ? "done" : "upcoming"}
          >
            <span className="cf-step-num mono">3</span>
            <span>Gold Mastery</span>
          </li>
        </ol>

        <div className="cf-boss-bar-right">
          {!clearResult && (
            <div
              className="cf-boss-timer mono"
              data-tone={timerTone}
              title={
                stageView === 1
                  ? "90-second target for Pattern Recognition Quiz"
                  : "15-minute target for Cold Re-Solve"
              }
            >
              <Clock size={14} strokeWidth={1.75} aria-hidden="true" />
              <span>{formatTimer(secondsLeft)}</span>
            </div>
          )}
        </div>
      </header>

      {clearResult ? (
        <div className="cf-hub-scroll">
          <section className="cf-boss-clear-sheet" role="status" aria-live="polite">
            <div className="cf-boss-clear-seal">
              <Crown size={24} strokeWidth={1.75} aria-hidden="true" />
            </div>
            <h1 className="cf-boss-clear-title">
              {clearResult.reward_type === "first_clear"
                ? "Gold Mastery Achieved"
                : clearResult.reward_type === "due_review"
                ? "Spaced-Repetition Review Cleared"
                : "Boss Recall Practice Cleared"}
            </h1>
            <p className="cf-boss-clear-sub">
              {session.act_title} verified under cold-recall conditions.
            </p>

            <div className="cf-boss-clear-metrics">
              <div className="cf-clear-metric">
                <span className="cf-clear-metric-label">XP Awarded</span>
                <span className="cf-clear-metric-val mono">
                  +{clearResult.xp_gained} XP
                </span>
              </div>
              <div className="cf-clear-metric">
                <span className="cf-clear-metric-label">Next Review</span>
                <span className="cf-clear-metric-val mono">
                  {clearResult.boss_progress.next_review_at ?? "Scheduled"}
                </span>
              </div>
              <div className="cf-clear-metric">
                <span className="cf-clear-metric-label">Review Count</span>
                <span className="cf-clear-metric-val mono">
                  {clearResult.boss_progress.review_count}
                </span>
              </div>
            </div>

            <div className="cf-boss-clear-chips">
              {clearResult.clean_mastery && (
                <span className="cf-clean-chip">
                  <Award size={13} strokeWidth={1.75} aria-hidden="true" />
                  <span>Clean Mastery Restored on Cold Problem</span>
                </span>
              )}
              {clearResult.leveled_up && (
                <span className="cf-unlock-chip cf-unlock-level">
                  <Sparkles size={13} strokeWidth={1.75} aria-hidden="true" />
                  <span>
                    Level {clearResult.new_level} · {clearResult.new_rank}
                  </span>
                </span>
              )}
              {clearResult.unlocked_acts.map((unlockedSlug) => (
                <span key={unlockedSlug} className="cf-unlock-chip">
                  <Unlock size={13} strokeWidth={1.75} aria-hidden="true" />
                  <span>
                    Unlocked: {actTitlesBySlug[unlockedSlug] ?? unlockedSlug}
                  </span>
                </span>
              ))}
            </div>

            <div className="cf-boss-clear-actions">
              <button
                type="button"
                className="cf-btn cf-btn-primary"
                onClick={() => navigate("/")}
              >
                <span>Return to Campaign</span>
                <ArrowRight size={14} strokeWidth={1.75} aria-hidden="true" />
              </button>
              <button
                type="button"
                className="cf-btn cf-btn-secondary"
                onClick={() => navigate(`/act/${actSlug}`)}
              >
                <span>Back to Act Hub</span>
              </button>
            </div>
          </section>
        </div>
      ) : stageView === 1 ? (
        <div className="cf-hub-scroll">
          <div className="cf-quiz-container">
            <div className="cf-quiz-intro">
              <h1 className="cf-page-title">Stage 1: Pattern Recognition Quiz</h1>
              <p className="cf-page-lead">
                Identify the right technique across three scenarios. Score at
                least 2/3 within the 90-second target to unlock the Stage 2 Cold
                Re-Solve.
              </p>
              {secondsLeft === 0 && !quizGrade && (
                <div className="cf-alert-box cf-alert-warn" role="status">
                  <Clock size={15} strokeWidth={1.75} aria-hidden="true" />
                  <span>
                    90-second target elapsed. Submit your answers to review
                    explanations or retry for a timed run.
                  </span>
                </div>
              )}
            </div>

            {quizError && (
              <div className="cf-alert-box cf-alert-error" role="alert">
                <AlertCircle size={15} strokeWidth={1.75} aria-hidden="true" />
                <span>{quizError}</span>
              </div>
            )}

            {quizGrade && (
              <div
                className="cf-quiz-verdict"
                data-passed={quizGrade.passed ? "true" : "false"}
                role="status"
                aria-live="polite"
              >
                <div className="cf-quiz-verdict-main">
                  {quizGrade.passed ? (
                    <CheckCircle2 size={18} strokeWidth={1.75} aria-hidden="true" />
                  ) : (
                    <XCircle size={18} strokeWidth={1.75} aria-hidden="true" />
                  )}
                  <div>
                    <strong>
                      {quizGrade.passed
                        ? `Stage 1 Passed (${quizGrade.score}/${quizGrade.total})`
                        : `Score ${quizGrade.score}/${quizGrade.total} — Need ${quizGrade.pass_threshold}/${quizGrade.total} to advance`}
                    </strong>
                    <p>
                      {quizGrade.passed
                        ? "Review the explanations below, then start your unassisted Cold Re-Solve."
                        : "Inspect the explanations below and retry immediately."}
                    </p>
                  </div>
                </div>
                {quizGrade.passed ? (
                  <button
                    type="button"
                    className="cf-btn cf-btn-primary"
                    onClick={handleProceedToStage2}
                  >
                    <span>Proceed to Stage 2</span>
                    <ArrowRight size={14} strokeWidth={1.75} aria-hidden="true" />
                  </button>
                ) : (
                  <button
                    type="button"
                    className="cf-btn cf-btn-secondary"
                    onClick={handleRetryQuiz}
                  >
                    <RotateCcw size={14} strokeWidth={1.75} aria-hidden="true" />
                    <span>Retry Pattern Quiz</span>
                  </button>
                )}
              </div>
            )}

            <div className="cf-quiz-cards">
              {session.quiz_questions.map((question, qIdx) => {
                const itemResult = quizGrade?.results[qIdx];
                return (
                  <article key={question.id} className="cf-quiz-card">
                    <div className="cf-quiz-q-head">
                      <span className="cf-badge mono">
                        Question {qIdx + 1} of {session.quiz_questions.length}
                      </span>
                      {itemResult && (
                        <span
                          className="cf-badge"
                          data-tone={itemResult.correct ? "easy" : "hard"}
                        >
                          {itemResult.correct ? "Correct" : "Incorrect"}
                        </span>
                      )}
                    </div>

                    <p className="cf-quiz-scenario">{question.scenario}</p>

                    <div className="cf-quiz-options" role="radiogroup" aria-label={`Question ${qIdx + 1} options`}>
                      {question.options.map((opt, optIdx) => {
                        const selected = answers[qIdx] === optIdx;
                        let optionState: "idle" | "selected" | "correct" | "wrong" =
                          selected ? "selected" : "idle";
                        if (itemResult) {
                          if (optIdx === itemResult.correct_index) {
                            optionState = "correct";
                          } else if (optIdx === itemResult.selected_index && !itemResult.correct) {
                            optionState = "wrong";
                          } else {
                            optionState = "idle";
                          }
                        }
                        return (
                          <label
                            key={optIdx}
                            className="cf-quiz-option"
                            data-state={optionState}
                          >
                            <input
                              type="radio"
                              name={`boss-q-${question.id}`}
                              checked={selected}
                              disabled={quizGrade !== null || quizSubmitting}
                              onChange={() =>
                                setAnswers((prev) => ({ ...prev, [qIdx]: optIdx }))
                              }
                            />
                            <span>{opt}</span>
                          </label>
                        );
                      })}
                    </div>

                    {itemResult && (
                      <div className="cf-quiz-explanation">
                        <strong>Explanation:</strong> {itemResult.explanation}
                      </div>
                    )}
                  </article>
                );
              })}
            </div>

            {!quizGrade && (
              <div className="cf-quiz-submit-row">
                <span className="cf-cell-muted">
                  Answered {Object.keys(answers).length}/{session.quiz_questions.length}
                </span>
                <button
                  type="button"
                  className="cf-btn cf-btn-primary"
                  disabled={!allAnswered || quizSubmitting}
                  onClick={() => void handleSubmitQuiz()}
                >
                  <span>{quizSubmitting ? "Grading..." : "Submit Quiz"}</span>
                  <ArrowRight size={14} strokeWidth={1.75} aria-hidden="true" />
                </button>
              </div>
            )}
          </div>
        </div>
      ) : coldProblem ? (
        <div className="cf-boss-stage2">
          <SplitPane
            initialLeftPct={44}
            storageKey="cf-split-boss"
            left={
              <div className="cf-reading-pane">
                <div className="cf-boss-lock-notice" role="note">
                  <Lock size={14} strokeWidth={1.75} aria-hidden="true" />
                  <span>
                    Cold Re-Solve Mode: Hints, Pattern Briefing, and Reference
                    Solution are locked until you clear this challenge.
                  </span>
                </div>

                {secondsLeft === 0 && (
                  <div className="cf-alert-box cf-alert-warn" style={{ marginTop: 12 }}>
                    <Clock size={14} strokeWidth={1.75} aria-hidden="true" />
                    <span>
                      15-minute target elapsed. You can still submit your
                      solution or swap to a different problem.
                    </span>
                  </div>
                )}

                <header className="cf-problem-head" style={{ marginTop: 14 }}>
                  <div className="cf-lesson-meta-row">
                    <span
                      className="cf-badge"
                      data-tone={coldProblem.difficulty.toLowerCase()}
                    >
                      {coldProblem.difficulty}
                    </span>
                    <span className="cf-badge mono">Cold Re-Solve</span>
                  </div>
                  <h1 className="cf-page-title">{coldProblem.title}</h1>
                </header>

                <section className="cf-doc-section">
                  <MarkdownView content={coldProblem.statement} />
                </section>

                {coldProblem.examples.length > 0 && (
                  <section className="cf-doc-section">
                    <h2 className="cf-section-heading">Examples</h2>
                    <div className="cf-examples-stack">
                      {coldProblem.examples.map((ex, idx) => (
                        <div key={idx} className="cf-example-box">
                          <div className="cf-example-title mono">
                            Example {idx + 1}
                          </div>
                          <dl className="cf-example-dl">
                            <div className="cf-example-row">
                              <dt>Input</dt>
                              <dd className="mono">{ex.input}</dd>
                            </div>
                            <div className="cf-example-row">
                              <dt>Output</dt>
                              <dd className="mono">{ex.output}</dd>
                            </div>
                            {ex.explanation && (
                              <div className="cf-example-row">
                                <dt>Note</dt>
                                <dd>{ex.explanation}</dd>
                              </div>
                            )}
                          </dl>
                        </div>
                      ))}
                    </div>
                  </section>
                )}

                {coldProblem.constraints.length > 0 && (
                  <section className="cf-doc-section">
                    <h2 className="cf-section-heading">Constraints</h2>
                    <ul className="cf-constraints-list">
                      {coldProblem.constraints.map((c, idx) => (
                        <li key={idx} className="mono">
                          {c}
                        </li>
                      ))}
                    </ul>
                  </section>
                )}
              </div>
            }
            right={
              <CodeWorkspace
                mode="boss"
                code={code}
                onChange={handleCodeChange}
                onRun={() => void handleRunVisible()}
                onSubmit={() => void handleSubmitColdSolve()}
                runLabel="Run Tests"
                submitLabel="Submit Cold Re-Solve"
                running={running}
                submitting={submitting}
                onResetStarter={() => {
                  handleCodeChange(coldProblem.starter_code);
                  setRunResult(null);
                  setRunError(null);
                }}
                extraToolbarRight={
                  <button
                    type="button"
                    className="cf-btn cf-btn-secondary cf-btn-sm"
                    disabled={swappingProblem || running || submitting}
                    onClick={() => void handleTryDifferentProblem()}
                    title="Pick a different problem from this Act without resetting Stage 1"
                  >
                    <Shuffle size={13} strokeWidth={1.75} aria-hidden="true" />
                    <span>
                      {swappingProblem ? "Switching..." : "Try Different Problem"}
                    </span>
                  </button>
                }
                consoleProps={{
                  runResult,
                  error: runError,
                  lastAction,
                  customInputSupported: false,
                  actTitlesBySlug,
                }}
              />
            }
          />
        </div>
      ) : null}
    </div>
  );
}
