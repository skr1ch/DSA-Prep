import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import {
  AlertTriangle,
  ArrowLeft,
  Award,
  BookOpen,
  Check,
  CheckCircle2,
  ChevronDown,
  ChevronUp,
  Code2,
  Copy,
  Eye,
  FileText,
  History,
  Lightbulb,
  RefreshCw,
  StickyNote,
} from "lucide-react";
import { api, ApiError } from "../api/client";
import { useCampaign } from "../context/CampaignContext";
import type { ProblemDetail, RunResponse } from "../types/api";
import { CodeWorkspace, type SaveStatus } from "../components/CodeWorkspace";
import { MarkdownView } from "../components/MarkdownView";
import { PatternBriefing } from "../components/PatternBriefing";
import { SplitPane } from "../components/SplitPane";

type LeftTab = "brief" | "pattern" | "solution" | "notes";

const HINT_TIER_LABELS = [
  "Hint 1 — Pattern Nudge",
  "Hint 2 — Data Structure & Invariant",
  "Hint 3 — Step-by-Step Walkthrough",
] as const;

function getNextHintLabel(nextIndex: number, isSolved: boolean): string {
  const num = nextIndex + 1;
  if (isSolved) {
    return `Reveal Hint ${num} (no XP penalty — already solved)`;
  }
  if (num === 1) {
    return "Reveal Hint 1 (0% XP penalty · forfeits +15 Clean Mastery bonus)";
  }
  if (num === 2) {
    return "Reveal Hint 2 (-10% XP penalty)";
  }
  return "Reveal Hint 3 (-20% XP penalty)";
}

export function ProblemIdePage() {
  const { slug = "" } = useParams<{ slug: string }>();
  const navigate = useNavigate();
  const { campaign, refreshCampaign } = useCampaign();

  const [problem, setProblem] = useState<ProblemDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);

  const [activeTab, setActiveTab] = useState<LeftTab>("brief");
  const [notesMode, setNotesMode] = useState<"edit" | "preview">("edit");
  const [showSubmissions, setShowSubmissions] = useState(false);

  const [code, setCode] = useState("");
  const [codeSaveStatus, setCodeSaveStatus] = useState<SaveStatus>("idle");
  const [notes, setNotes] = useState("");
  const [notesSaveStatus, setNotesSaveStatus] = useState<SaveStatus>("idle");

  const [customInput, setCustomInput] = useState("");
  const [running, setRunning] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [lastAction, setLastAction] = useState<"run" | "submit" | "custom" | null>(null);
  const [runResult, setRunResult] = useState<RunResponse | null>(null);
  const [runError, setRunError] = useState<string | null>(null);

  const [revealingHint, setRevealingHint] = useState(false);
  const [revealingSolution, setRevealingSolution] = useState(false);
  const [copiedSolution, setCopiedSolution] = useState(false);

  const codeTimerRef = useRef<number | null>(null);
  const dirtyCodeRef = useRef<{ slug: string; code: string } | null>(null);
  const notesTimerRef = useRef<number | null>(null);
  const dirtyNotesRef = useRef<{ slug: string; notes: string } | null>(null);

  const flushCodeDraft = useCallback(async () => {
    if (codeTimerRef.current !== null) {
      window.clearTimeout(codeTimerRef.current);
      codeTimerRef.current = null;
    }
    const pending = dirtyCodeRef.current;
    if (!pending) return;
    dirtyCodeRef.current = null;
    setCodeSaveStatus("saving");
    try {
      await api.saveProblemDraft(pending.slug, pending.code);
      setCodeSaveStatus("saved");
    } catch {
      setCodeSaveStatus("error");
    }
  }, []);

  const flushNotes = useCallback(async () => {
    if (notesTimerRef.current !== null) {
      window.clearTimeout(notesTimerRef.current);
      notesTimerRef.current = null;
    }
    const pending = dirtyNotesRef.current;
    if (!pending) return;
    dirtyNotesRef.current = null;
    setNotesSaveStatus("saving");
    try {
      await api.saveProblemNotes(pending.slug, pending.notes);
      setNotesSaveStatus("saved");
    } catch {
      setNotesSaveStatus("error");
    }
  }, []);

  const requestSeqRef = useRef(0);

  const loadProblem = useCallback(async (targetSlug: string) => {
    const reqId = ++requestSeqRef.current;
    setLoading(true);
    setLoadError(null);
    setRunResult(null);
    setRunError(null);
    setLastAction(null);
    setActiveTab("brief");
    setNotesMode("edit");
    setShowSubmissions(false);
    setCodeSaveStatus("idle");
    setNotesSaveStatus("idle");
    setCustomInput("");
    try {
      const data = await api.getProblemDetail(targetSlug);
      if (reqId !== requestSeqRef.current) return;
      setProblem(data);
      setCode(data.code_draft ?? data.starter_code);
      setNotes(data.notes_md ?? "");
    } catch (err) {
      if (reqId !== requestSeqRef.current) return;
      setLoadError(
        err instanceof ApiError ? err.detail : "Unable to load problem."
      );
      setProblem(null);
    } finally {
      if (reqId === requestSeqRef.current) {
        setLoading(false);
      }
    }
  }, []);

  useEffect(() => {
    if (!slug) return;
    void Promise.all([flushCodeDraft(), flushNotes()]).then(() =>
      loadProblem(slug)
    );
  }, [slug, flushCodeDraft, flushNotes, loadProblem]);

  // Flush unsaved edits on unmount
  useEffect(() => {
    return () => {
      if (codeTimerRef.current !== null) window.clearTimeout(codeTimerRef.current);
      if (notesTimerRef.current !== null) window.clearTimeout(notesTimerRef.current);
      const pendingCode = dirtyCodeRef.current;
      if (pendingCode) {
        dirtyCodeRef.current = null;
        void api.saveProblemDraft(pendingCode.slug, pendingCode.code);
      }
      const pendingNotes = dirtyNotesRef.current;
      if (pendingNotes) {
        dirtyNotesRef.current = null;
        void api.saveProblemNotes(pendingNotes.slug, pendingNotes.notes);
      }
    };
  }, []);

  const handleCodeChange = useCallback(
    (nextCode: string) => {
      setCode(nextCode);
      if (!slug) return;
      dirtyCodeRef.current = { slug, code: nextCode };
      setCodeSaveStatus("saving");
      if (codeTimerRef.current !== null) {
        window.clearTimeout(codeTimerRef.current);
      }
      codeTimerRef.current = window.setTimeout(() => {
        codeTimerRef.current = null;
        const pending = dirtyCodeRef.current;
        if (!pending) return;
        dirtyCodeRef.current = null;
        void api
          .saveProblemDraft(pending.slug, pending.code)
          .then(() => setCodeSaveStatus("saved"))
          .catch(() => setCodeSaveStatus("error"));
      }, 600);
    },
    [slug]
  );

  const handleNotesChange = useCallback(
    (nextNotes: string) => {
      setNotes(nextNotes);
      if (!slug) return;
      dirtyNotesRef.current = { slug, notes: nextNotes };
      setNotesSaveStatus("saving");
      if (notesTimerRef.current !== null) {
        window.clearTimeout(notesTimerRef.current);
      }
      notesTimerRef.current = window.setTimeout(() => {
        notesTimerRef.current = null;
        const pending = dirtyNotesRef.current;
        if (!pending) return;
        dirtyNotesRef.current = null;
        void api
          .saveProblemNotes(pending.slug, pending.notes)
          .then(() => setNotesSaveStatus("saved"))
          .catch(() => setNotesSaveStatus("error"));
      }, 600);
    },
    [slug]
  );

  const handleResetStarter = useCallback(() => {
    if (!problem) return;
    handleCodeChange(problem.starter_code);
    setRunResult(null);
    setRunError(null);
  }, [problem, handleCodeChange]);

  const handleRun = useCallback(async () => {
    if (!problem || running || submitting) return;
    await flushCodeDraft();
    setRunning(true);
    setRunError(null);
    setLastAction("run");
    try {
      const result = await api.runProblemCode(problem.slug, code, "run");
      setRunResult(result);
      setCodeSaveStatus("saved");
    } catch (err) {
      setRunError(
        err instanceof ApiError ? err.detail : "Unable to run visible tests."
      );
    } finally {
      setRunning(false);
    }
  }, [problem, running, submitting, flushCodeDraft, code]);

  const handleRunCustom = useCallback(async () => {
    if (!problem || running || submitting) return;
    await flushCodeDraft();
    setRunning(true);
    setRunError(null);
    setLastAction("custom");
    try {
      const result = await api.runProblemCode(
        problem.slug,
        code,
        "custom",
        customInput
      );
      setRunResult(result);
      setCodeSaveStatus("saved");
    } catch (err) {
      setRunError(
        err instanceof ApiError ? err.detail : "Unable to run custom test case."
      );
    } finally {
      setRunning(false);
    }
  }, [problem, running, submitting, flushCodeDraft, code, customInput]);

  const handleSubmit = useCallback(async () => {
    if (!problem || running || submitting) return;
    await flushCodeDraft();
    setSubmitting(true);
    setRunError(null);
    setLastAction("submit");
    try {
      const result = await api.submitProblemCode(problem.slug, code);
      setRunResult(result);
      setCodeSaveStatus("saved");
      // Refresh problem metadata (solution unlock, clean_mastery, recent_submissions)
      try {
        const refreshed = await api.getProblemDetail(problem.slug);
        setProblem(refreshed);
      } catch {
        // Keep current problem view if background refresh fails.
      }
      void refreshCampaign();
    } catch (err) {
      setRunError(
        err instanceof ApiError ? err.detail : "Unable to submit solution."
      );
    } finally {
      setSubmitting(false);
    }
  }, [problem, running, submitting, flushCodeDraft, code, refreshCampaign]);

  const handleRevealHint = async () => {
    if (!problem || revealingHint) return;
    setRevealingHint(true);
    try {
      const resp = await api.revealProblemHint(problem.slug);
      setProblem((prev) =>
        prev
          ? {
              ...prev,
              hints_revealed: resp.hints_revealed,
              hints: resp.hints,
            }
          : prev
      );
    } catch (err) {
      setRunError(
        err instanceof ApiError ? err.detail : "Unable to reveal hint."
      );
    } finally {
      setRevealingHint(false);
    }
  };

  const handleRevealSolution = async () => {
    if (!problem || revealingSolution) return;
    setRevealingSolution(true);
    try {
      const resp = await api.revealProblemSolution(problem.slug);
      setProblem((prev) =>
        prev
          ? {
              ...prev,
              solution: resp.solution,
              solution_peeked: resp.solution_peeked,
            }
          : prev
      );
    } catch (err) {
      setRunError(
        err instanceof ApiError ? err.detail : "Unable to reveal solution."
      );
    } finally {
      setRevealingSolution(false);
    }
  };

  const handleCopySolution = async () => {
    if (!problem?.solution) return;
    try {
      await navigator.clipboard.writeText(problem.solution.code);
      setCopiedSolution(true);
      window.setTimeout(() => setCopiedSolution(false), 1800);
    } catch {
      // Clipboard unavailable.
    }
  };

  const exampleCustomInput = useMemo(() => {
    if (!problem || problem.visible_tests.length === 0) return null;
    try {
      return JSON.stringify(problem.visible_tests[0].input, null, 2);
    } catch {
      return null;
    }
  }, [problem]);

  const actTitlesBySlug = useMemo(() => {
    const map: Record<string, string> = {};
    for (const act of campaign?.acts ?? []) {
      map[act.slug] = `Act ${act.order}: ${act.title}`;
    }
    return map;
  }, [campaign?.acts]);

  const handleRewardNext = useCallback(() => {
    if (!problem) return;
    if (problem.next_slug) {
      navigate(`/problem/${problem.next_slug}`);
    } else {
      navigate(`/act/${problem.act.slug}`);
    }
  }, [problem, navigate]);

  const rewardNextLabel = problem?.next_slug
    ? "Next Problem"
    : "Back to Act Hub";

  const leftPane = loading ? (
    <div className="cf-ide-left" aria-busy="true">
      <div className="cf-left-tabs">
        <div className="cf-skeleton" style={{ width: 64, height: 24 }} />
        <div className="cf-skeleton" style={{ width: 72, height: 24 }} />
        <div className="cf-skeleton" style={{ width: 72, height: 24 }} />
        <div className="cf-skeleton" style={{ width: 64, height: 24 }} />
      </div>
      <div className="cf-reading-pane">
        <div className="cf-skeleton" style={{ width: "68%", height: 28, marginBottom: 14 }} />
        <div className="cf-skeleton" style={{ width: "100%", height: 96, marginBottom: 18 }} />
        <div className="cf-skeleton" style={{ width: "100%", height: 120 }} />
      </div>
    </div>
  ) : loadError || !problem ? (
    <div className="cf-reading-pane">
      <div className="cf-error-state" role="alert">
        <h2>Problem unavailable</h2>
        <p>{loadError ?? "Requested problem could not be found."}</p>
        <div style={{ display: "flex", gap: 8 }}>
          <button
            type="button"
            className="cf-btn cf-btn-primary"
            onClick={() => void loadProblem(slug)}
          >
            <RefreshCw size={14} strokeWidth={1.75} aria-hidden="true" />
            <span>Retry</span>
          </button>
          <Link to="/" className="cf-btn cf-btn-secondary">
            <ArrowLeft size={14} strokeWidth={1.75} aria-hidden="true" />
            <span>Campaign</span>
          </Link>
        </div>
      </div>
    </div>
  ) : (
    <div className="cf-ide-left">
      <div className="cf-left-tabs" role="tablist" aria-label="Problem sections">
        <button
          type="button"
          role="tab"
          aria-selected={activeTab === "brief"}
          className="cf-left-tab"
          onClick={() => setActiveTab("brief")}
        >
          <FileText size={13} strokeWidth={1.75} aria-hidden="true" />
          <span>Brief</span>
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={activeTab === "pattern"}
          className="cf-left-tab"
          onClick={() => setActiveTab("pattern")}
        >
          <BookOpen size={13} strokeWidth={1.75} aria-hidden="true" />
          <span>Pattern</span>
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={activeTab === "solution"}
          className="cf-left-tab"
          onClick={() => setActiveTab("solution")}
        >
          <Code2 size={13} strokeWidth={1.75} aria-hidden="true" />
          <span>Solution</span>
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={activeTab === "notes"}
          className="cf-left-tab"
          onClick={() => setActiveTab("notes")}
        >
          <StickyNote size={13} strokeWidth={1.75} aria-hidden="true" />
          <span>Notes</span>
          {notes.trim().length > 0 && (
            <span className="cf-notes-dot" aria-label="Has personal notes" />
          )}
        </button>
      </div>

      <div className="cf-reading-pane">
        {activeTab === "brief" && (
          <>
            <header className="cf-problem-head">
              <div className="cf-lesson-meta-row">
                <Link to={`/act/${problem.act.slug}`} className="cf-act-crumb-pill">
                  Act {problem.act.order} · {problem.act.short_title}
                </Link>
                <span
                  className="cf-badge"
                  data-tone={problem.difficulty.toLowerCase()}
                >
                  {problem.difficulty}
                </span>
                {problem.status === "solved" && (
                  <span className="cf-badge" data-tone="easy">
                    <CheckCircle2 size={11} strokeWidth={1.75} aria-hidden="true" />
                    <span>
                      Solved{problem.xp_earned > 0 ? ` · +${problem.xp_earned} XP` : ""}
                    </span>
                  </span>
                )}
                {problem.clean_mastery && (
                  <span className="cf-clean-inline">
                    <Award size={12} strokeWidth={1.75} aria-hidden="true" />
                    <span>Clean Mastery</span>
                  </span>
                )}
              </div>

              <h1 className="cf-page-title">
                <span className="mono cf-prob-num">{problem.order}.</span>{" "}
                {problem.title}
              </h1>

              {problem.pattern_tags.length > 0 && (
                <div className="cf-tag-row">
                  {problem.pattern_tags.map((tag) => (
                    <span key={tag} className="cf-pattern-tag">
                      {tag}
                    </span>
                  ))}
                </div>
              )}
            </header>

            <section className="cf-doc-section">
              <MarkdownView content={problem.statement} />
            </section>

            {problem.examples.length > 0 && (
              <section className="cf-doc-section">
                <h2 className="cf-section-heading">Examples</h2>
                <div className="cf-examples-stack">
                  {problem.examples.map((ex, idx) => (
                    <div key={idx} className="cf-example-box">
                      <div className="cf-example-title mono">Example {idx + 1}</div>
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

            {problem.constraints.length > 0 && (
              <section className="cf-doc-section">
                <h2 className="cf-section-heading">Constraints</h2>
                <ul className="cf-constraints-list">
                  {problem.constraints.map((c, idx) => (
                    <li key={idx} className="mono">
                      {c}
                    </li>
                  ))}
                </ul>
              </section>
            )}

            {problem.total_hints > 0 && (
              <section className="cf-doc-section">
                <div className="cf-section-heading-row">
                  <h2 className="cf-section-heading">Progressive Hints</h2>
                  <span className="mono cf-cell-muted">
                    {problem.hints_revealed}/{problem.total_hints} revealed
                  </span>
                </div>

                {problem.hints.length > 0 && (
                  <div className="cf-hints-stack">
                    {problem.hints.map((hint, idx) => (
                      <div key={idx} className="cf-hint-card">
                        <div className="cf-hint-head">
                          <Lightbulb size={14} strokeWidth={1.75} aria-hidden="true" />
                          <span>{HINT_TIER_LABELS[idx] ?? `Hint ${idx + 1}`}</span>
                        </div>
                        <MarkdownView content={hint} compact />
                      </div>
                    ))}
                  </div>
                )}

                {problem.hints_revealed < problem.total_hints && (
                  <button
                    type="button"
                    className="cf-btn cf-btn-secondary cf-btn-sm cf-hint-reveal-btn"
                    disabled={revealingHint}
                    onClick={() => void handleRevealHint()}
                  >
                    <Lightbulb size={13} strokeWidth={1.75} aria-hidden="true" />
                    <span>
                      {revealingHint
                        ? "Revealing hint..."
                        : getNextHintLabel(
                            problem.hints_revealed,
                            problem.status === "solved"
                          )}
                    </span>
                  </button>
                )}
              </section>
            )}

            {problem.recent_submissions.length > 0 && (
              <section className="cf-doc-section">
                <button
                  type="button"
                  className="cf-disclosure-btn"
                  aria-expanded={showSubmissions}
                  onClick={() => setShowSubmissions((prev) => !prev)}
                >
                  <span style={{ display: "inline-flex", alignItems: "center", gap: 7 }}>
                    <History size={14} strokeWidth={1.75} aria-hidden="true" />
                    <span>
                      Recent Submissions ({problem.recent_submissions.length})
                    </span>
                  </span>
                  {showSubmissions ? (
                    <ChevronUp size={15} strokeWidth={1.75} aria-hidden="true" />
                  ) : (
                    <ChevronDown size={15} strokeWidth={1.75} aria-hidden="true" />
                  )}
                </button>
                {showSubmissions && (
                  <div className="cf-table-scroll" style={{ marginTop: 10 }}>
                    <table className="cf-data-table">
                      <thead>
                        <tr>
                          <th>Status</th>
                          <th>Passed</th>
                          <th>Time</th>
                          <th></th>
                        </tr>
                      </thead>
                      <tbody>
                        {problem.recent_submissions.map((sub) => (
                          <tr key={sub.id}>
                            <td>
                              <span
                                className="cf-status-pill"
                                data-status={sub.status}
                              >
                                {sub.status.replace("_", " ")}
                              </span>
                            </td>
                            <td className="mono">
                              {sub.passed_count}/{sub.total_count}
                            </td>
                            <td className="mono">{sub.runtime_ms.toFixed(1)} ms</td>
                            <td style={{ textAlign: "right" }}>
                              <button
                                type="button"
                                className="cf-copy-btn"
                                onClick={() => handleCodeChange(sub.code)}
                              >
                                Load
                              </button>
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
              </section>
            )}
          </>
        )}

        {activeTab === "pattern" && (
          <div>
            <div className="cf-pattern-tab-head">
              <div>
                <h2 className="cf-page-title" style={{ fontSize: "var(--cf-text-lg)" }}>
                  Act {problem.act.order}: {problem.act.title}
                </h2>
                <p className="cf-cell-muted" style={{ margin: "2px 0 0 0", fontSize: "var(--cf-text-xs)" }}>
                  In-place Pattern Briefing for this problem&apos;s Act.
                </p>
              </div>
              <Link to={`/act/${problem.act.slug}`} className="cf-btn cf-btn-secondary cf-btn-sm">
                Open Act Hub
              </Link>
            </div>
            <PatternBriefing briefing={problem.act.briefing} />
          </div>
        )}

        {activeTab === "solution" && (
          <div>
            {!problem.solution ? (
              <div className="cf-solution-gate">
                <div className="cf-callout-head">
                  <AlertTriangle
                    size={16}
                    strokeWidth={1.75}
                    className="cf-trap-icon"
                    aria-hidden="true"
                  />
                  <span>Reference Solution Locked Before First Solve</span>
                </div>
                <p className="cf-prose">
                  Inspecting the reference solution before your first Accepted
                  submission applies a <strong>-50% XP penalty</strong> and
                  forfeits the <strong>+15 Clean Mastery bonus</strong> for this
                  problem. Once you pass all tests, the solution unlocks with no
                  penalty.
                </p>
                <div className="cf-solution-gate-actions">
                  <button
                    type="button"
                    className="cf-btn cf-btn-secondary"
                    disabled={revealingSolution}
                    onClick={() => void handleRevealSolution()}
                  >
                    <Eye size={14} strokeWidth={1.75} aria-hidden="true" />
                    <span>
                      {revealingSolution
                        ? "Unlocking solution..."
                        : "Reveal Solution (-50% XP)"}
                    </span>
                  </button>
                </div>
              </div>
            ) : (
              <div className="cf-solution-view">
                <div className="cf-complexity-strip">
                  <div className="cf-complexity-chip">
                    <span className="cf-complexity-label">Time</span>
                    <span className="mono cf-complexity-val">
                      {problem.solution.time_complexity}
                    </span>
                  </div>
                  <div className="cf-complexity-chip">
                    <span className="cf-complexity-label">Space</span>
                    <span className="mono cf-complexity-val">
                      {problem.solution.space_complexity}
                    </span>
                  </div>
                </div>

                <section className="cf-doc-section">
                  <div className="cf-section-heading-row">
                    <h2 className="cf-section-heading">Optimal Python Solution</h2>
                    <div style={{ display: "flex", gap: 6 }}>
                      <button
                        type="button"
                        className="cf-copy-btn"
                        onClick={() => handleCodeChange(problem.solution!.code)}
                      >
                        Load into Editor
                      </button>
                      <button
                        type="button"
                        className="cf-copy-btn"
                        onClick={() => void handleCopySolution()}
                      >
                        {copiedSolution ? (
                          <>
                            <Check size={12} strokeWidth={1.75} aria-hidden="true" />
                            <span>Copied</span>
                          </>
                        ) : (
                          <>
                            <Copy size={12} strokeWidth={1.75} aria-hidden="true" />
                            <span>Copy</span>
                          </>
                        )}
                      </button>
                    </div>
                  </div>
                  <div className="cf-code-sheet">
                    <pre className="cf-md-pre">
                      <code>{problem.solution.code}</code>
                    </pre>
                  </div>
                </section>

                <section className="cf-doc-section">
                  <h2 className="cf-section-heading">Step-by-Step Explanation</h2>
                  <MarkdownView content={problem.solution.explanation} />
                </section>
              </div>
            )}
          </div>
        )}

        {activeTab === "notes" && (
          <div className="cf-notes-pane">
            <div className="cf-notes-toolbar">
              <div className="cf-notes-mode-group" role="group" aria-label="Notes mode">
                <button
                  type="button"
                  className="cf-tab-pill"
                  aria-selected={notesMode === "edit"}
                  onClick={() => setNotesMode("edit")}
                >
                  Edit Markdown
                </button>
                <button
                  type="button"
                  className="cf-tab-pill"
                  aria-selected={notesMode === "preview"}
                  onClick={() => setNotesMode("preview")}
                >
                  Preview
                </button>
              </div>
              <span
                className="cf-save-indicator"
                data-status={notesSaveStatus}
                aria-live="polite"
              >
                {notesSaveStatus === "saving" && "Saving..."}
                {notesSaveStatus === "saved" && (
                  <>
                    <Check size={12} strokeWidth={1.75} aria-hidden="true" />
                    <span>Saved to SQLite</span>
                  </>
                )}
                {notesSaveStatus === "error" && "Could not save notes"}
              </span>
            </div>

            {notesMode === "edit" ? (
              <textarea
                className="cf-notes-textarea"
                value={notes}
                onChange={(e) => handleNotesChange(e.target.value)}
                onBlur={() => void flushNotes()}
                placeholder="Write your invariant, edge cases, complexity notes, or mistakes to remember (Markdown supported)..."
                aria-label="Personal Markdown notes for this problem"
              />
            ) : notes.trim() ? (
              <div className="cf-notes-preview">
                <MarkdownView content={notes} />
              </div>
            ) : (
              <div className="cf-empty-box">
                No notes yet for this problem. Switch to Edit Markdown to capture
                your mental model or edge cases.
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );

  const rightPane = (
    <CodeWorkspace
      mode="problem"
      code={code}
      onChange={handleCodeChange}
      onRun={() => void handleRun()}
      onSubmit={() => void handleSubmit()}
      runLabel="Run"
      submitLabel="Submit"
      running={running}
      submitting={submitting}
      saveStatus={codeSaveStatus}
      onResetStarter={handleResetStarter}
      prevAction={
        problem?.prev_slug
          ? {
              label: "Previous Problem",
              onClick: () => navigate(`/problem/${problem.prev_slug}`),
            }
          : null
      }
      nextAction={
        problem?.next_slug
          ? {
              label: "Next Problem",
              onClick: () => navigate(`/problem/${problem.next_slug}`),
            }
          : null
      }
      consoleProps={{
        runResult,
        error: runError,
        lastAction,
        customInputSupported: true,
        customInput,
        onCustomInputChange: setCustomInput,
        onRunCustom: () => void handleRunCustom(),
        exampleCustomInput,
        rewardNextLabel,
        onRewardNext: handleRewardNext,
        actTitlesBySlug,
      }}
    />
  );

  return (
    <div className="cf-ide-shell">
      <SplitPane
        left={leftPane}
        right={rightPane}
        initialLeftPct={44}
        storageKey="cf-split-problem"
      />
    </div>
  );
}
