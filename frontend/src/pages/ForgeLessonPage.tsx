import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import {
  ArrowLeft,
  ArrowLeftRight,
  Check,
  CheckCircle2,
  ChevronDown,
  ChevronUp,
  Circle,
  Copy,
  RefreshCw,
  XCircle,
} from "lucide-react";
import { api, ApiError } from "../api/client";
import { useCampaign } from "../context/CampaignContext";
import type { ForgeLessonDetail, RunResponse } from "../types/api";
import { CodeWorkspace, type SaveStatus } from "../components/CodeWorkspace";
import { MarkdownView } from "../components/MarkdownView";
import { SplitPane } from "../components/SplitPane";

export function ForgeLessonPage() {
  const { slug = "" } = useParams<{ slug: string }>();
  const navigate = useNavigate();
  const { campaign, refreshCampaign } = useCampaign();

  const [lesson, setLesson] = useState<ForgeLessonDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);

  const [code, setCode] = useState("");
  const [saveStatus, setSaveStatus] = useState<SaveStatus>("idle");
  const [running, setRunning] = useState(false);
  const [runResult, setRunResult] = useState<RunResponse | null>(null);
  const [runError, setRunError] = useState<string | null>(null);
  const [copiedSyntax, setCopiedSyntax] = useState(false);
  const [showReference, setShowReference] = useState(false);

  const saveTimerRef = useRef<number | null>(null);
  const dirtyRef = useRef<{ slug: string; code: string } | null>(null);

  const flushDraft = useCallback(async () => {
    if (saveTimerRef.current !== null) {
      window.clearTimeout(saveTimerRef.current);
      saveTimerRef.current = null;
    }
    const pending = dirtyRef.current;
    if (!pending) return;
    dirtyRef.current = null;
    setSaveStatus("saving");
    try {
      await api.saveForgeDraft(pending.slug, pending.code);
      setSaveStatus("saved");
    } catch {
      setSaveStatus("error");
    }
  }, []);

  const requestSeqRef = useRef(0);

  const loadLesson = useCallback(async (targetSlug: string) => {
    const reqId = ++requestSeqRef.current;
    setLoading(true);
    setLoadError(null);
    setRunResult(null);
    setRunError(null);
    setSaveStatus("idle");
    setShowReference(false);
    try {
      const data = await api.getForgeLesson(targetSlug);
      if (reqId !== requestSeqRef.current) return;
      setLesson(data);
      setCode(data.code_draft ?? data.starter_code);
    } catch (err) {
      if (reqId !== requestSeqRef.current) return;
      setLoadError(
        err instanceof ApiError
          ? err.detail
          : "Unable to load Python Forge lesson."
      );
      setLesson(null);
    } finally {
      if (reqId === requestSeqRef.current) {
        setLoading(false);
      }
    }
  }, []);

  useEffect(() => {
    if (!slug) return;
    void flushDraft().then(() => loadLesson(slug));
  }, [slug, flushDraft, loadLesson]);

  useEffect(() => {
    return () => {
      if (saveTimerRef.current !== null) {
        window.clearTimeout(saveTimerRef.current);
      }
      const pending = dirtyRef.current;
      if (pending) {
        dirtyRef.current = null;
        void api.saveForgeDraft(pending.slug, pending.code);
      }
    };
  }, []);

  const handleCodeChange = useCallback(
    (nextCode: string) => {
      setCode(nextCode);
      if (!slug) return;
      dirtyRef.current = { slug, code: nextCode };
      setSaveStatus("saving");
      if (saveTimerRef.current !== null) {
        window.clearTimeout(saveTimerRef.current);
      }
      saveTimerRef.current = window.setTimeout(() => {
        saveTimerRef.current = null;
        const pending = dirtyRef.current;
        if (!pending) return;
        dirtyRef.current = null;
        void api
          .saveForgeDraft(pending.slug, pending.code)
          .then(() => setSaveStatus("saved"))
          .catch(() => setSaveStatus("error"));
      }, 600);
    },
    [slug]
  );

  const handleResetStarter = useCallback(() => {
    if (!lesson) return;
    handleCodeChange(lesson.starter_code);
    setRunResult(null);
    setRunError(null);
  }, [lesson, handleCodeChange]);

  const handleRun = useCallback(async () => {
    if (!lesson || running) return;
    await flushDraft();
    setRunning(true);
    setRunError(null);
    try {
      const result = await api.runForgeLesson(lesson.slug, code);
      setRunResult(result);
      setSaveStatus("saved");
      if (result.status === "accepted") {
        setLesson((prev) =>
          prev
            ? {
                ...prev,
                completed: true,
                xp_earned: Math.max(prev.xp_earned, result.reward?.xp_gained ?? prev.xp),
              }
            : prev
        );
        void refreshCampaign();
      }
    } catch (err) {
      setRunError(
        err instanceof ApiError
          ? err.detail
          : "Unable to execute Forge drill against the local server."
      );
    } finally {
      setRunning(false);
    }
  }, [lesson, running, flushDraft, code, refreshCampaign]);

  const handleCopySyntax = async () => {
    if (!lesson) return;
    try {
      await navigator.clipboard.writeText(lesson.syntax_reference);
      setCopiedSyntax(true);
      window.setTimeout(() => setCopiedSyntax(false), 1800);
    } catch {
      // Clipboard unavailable.
    }
  };

  const actTitlesBySlug = useMemo(() => {
    const map: Record<string, string> = {};
    for (const act of campaign?.acts ?? []) {
      map[act.slug] = `Act ${act.order}: ${act.title}`;
    }
    return map;
  }, [campaign?.acts]);

  const lessonsList = campaign?.forge.lessons ?? [];

  const handleRewardNext = useCallback(() => {
    if (!lesson) return;
    if (lesson.next_slug) {
      navigate(`/forge/${lesson.next_slug}`);
    } else {
      navigate("/act/arrays-hashing");
    }
  }, [lesson, navigate]);

  const rewardNextLabel = lesson?.next_slug
    ? "Next Lesson"
    : "Enter Act 1: Arrays & Hashing";

  const leftPane = loading ? (
    <div className="cf-reading-pane" aria-busy="true">
      <div className="cf-skeleton" style={{ width: "62%", height: 28, marginBottom: 14 }} />
      <div className="cf-skeleton" style={{ width: "92%", height: 16, marginBottom: 10 }} />
      <div className="cf-skeleton" style={{ width: "86%", height: 16, marginBottom: 24 }} />
      <div className="cf-skeleton" style={{ width: "100%", height: 140, marginBottom: 16 }} />
      <div className="cf-skeleton" style={{ width: "100%", height: 110 }} />
    </div>
  ) : loadError || !lesson ? (
    <div className="cf-reading-pane">
      <div className="cf-error-state" role="alert">
        <h2>Lesson unavailable</h2>
        <p>{loadError ?? "Requested Python Forge lesson could not be found."}</p>
        <div style={{ display: "flex", gap: 8 }}>
          <button
            type="button"
            className="cf-btn cf-btn-primary"
            onClick={() => void loadLesson(slug)}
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
    <div className="cf-reading-pane">
      <div className="cf-lesson-head">
        <div className="cf-lesson-meta-row">
          <span className="cf-badge cf-badge-neutral mono" data-tone="forge">
            Lesson {lesson.order} of {lessonsList.length || 10}
          </span>
          {lesson.completed ? (
            <span className="cf-badge" data-tone="easy">
              <CheckCircle2 size={12} strokeWidth={1.75} aria-hidden="true" />
              <span>Completed · +{lesson.xp_earned || lesson.xp} XP</span>
            </span>
          ) : (
            <span className="cf-badge" data-tone="medium">
              +{lesson.xp} XP
            </span>
          )}
        </div>
        <h1 className="cf-page-title">{lesson.title}</h1>
        <p className="cf-page-lead">{lesson.summary}</p>
      </div>

      <section className="cf-doc-section">
        <MarkdownView content={lesson.monograph} />
      </section>

      {lesson.comparison_note && (
        <section className="cf-callout-box" aria-label="Language comparison">
          <div className="cf-callout-head">
            <ArrowLeftRight size={15} strokeWidth={1.75} aria-hidden="true" />
            <span>
              {lesson.order <= 5
                ? "Beginner Syntax Mental Model"
                : "Coming from C++ / Java / JS"}
            </span>
          </div>
          <MarkdownView content={lesson.comparison_note} compact />
        </section>
      )}

      {lesson.syntax_reference && (
        <section className="cf-doc-section">
          <div className="cf-section-heading-row">
            <h2 className="cf-section-heading">Syntax Reference</h2>
            <button
              type="button"
              className="cf-copy-btn"
              onClick={() => void handleCopySyntax()}
            >
              {copiedSyntax ? (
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
          <div className="cf-code-sheet">
            <pre className="cf-md-pre">
              <code>{lesson.syntax_reference}</code>
            </pre>
          </div>
        </section>
      )}

      {lesson.tests.length > 0 && (
        <section className="cf-doc-section">
          <h2 className="cf-section-heading">Drill Assertions</h2>
          <ul className="cf-checklist">
            {lesson.tests.map((test, idx) => {
              const matched =
                runResult?.results.find((r) => r.name === test.name) ??
                runResult?.results[idx];
              const state = matched
                ? matched.passed
                  ? "pass"
                  : "fail"
                : "idle";
              return (
                <li key={test.name} className="cf-checklist-item" data-state={state}>
                  {state === "pass" ? (
                    <CheckCircle2
                      size={15}
                      strokeWidth={1.75}
                      className="cf-check-pass"
                      aria-hidden="true"
                    />
                  ) : state === "fail" ? (
                    <XCircle
                      size={15}
                      strokeWidth={1.75}
                      className="cf-check-fail"
                      aria-hidden="true"
                    />
                  ) : (
                    <Circle
                      size={15}
                      strokeWidth={1.75}
                      className="cf-check-idle"
                      aria-hidden="true"
                    />
                  )}
                  <div className="cf-checklist-text">
                    <span className="cf-checklist-name mono">{test.name}</span>
                    {test.description && (
                      <span className="cf-checklist-desc">{test.description}</span>
                    )}
                  </div>
                </li>
              );
            })}
          </ul>
        </section>
      )}

      {lesson.solution_code && (
        <section className="cf-doc-section">
          <button
            type="button"
            className="cf-disclosure-btn"
            aria-expanded={showReference}
            onClick={() => setShowReference((prev) => !prev)}
          >
            <span>Reference Python Solution</span>
            {showReference ? (
              <ChevronUp size={15} strokeWidth={1.75} aria-hidden="true" />
            ) : (
              <ChevronDown size={15} strokeWidth={1.75} aria-hidden="true" />
            )}
          </button>
          {showReference && (
            <div className="cf-code-sheet" style={{ marginTop: 10 }}>
              <pre className="cf-md-pre">
                <code>{lesson.solution_code}</code>
              </pre>
            </div>
          )}
        </section>
      )}
    </div>
  );

  const rightPane = (
    <CodeWorkspace
      mode="forge"
      code={code}
      onChange={handleCodeChange}
      onRun={() => void handleRun()}
      runLabel="Run Drill"
      running={running}
      submitting={false}
      saveStatus={saveStatus}
      onResetStarter={handleResetStarter}
      prevAction={
        lesson?.prev_slug
          ? {
              label: "Previous Lesson",
              onClick: () => navigate(`/forge/${lesson.prev_slug}`),
            }
          : null
      }
      nextAction={
        lesson
          ? {
              label: rewardNextLabel,
              onClick: handleRewardNext,
            }
          : null
      }
      consoleProps={{
        runResult,
        error: runError,
        lastAction: "run",
        customInputSupported: false,
        rewardNextLabel,
        onRewardNext: handleRewardNext,
        actTitlesBySlug,
        forgeTests: lesson?.tests,
      }}
    />
  );

  return (
    <div className="cf-forge-shell">
      <nav className="cf-lesson-strip" aria-label="Python Forge lessons">
        <Link to="/" className="cf-strip-back">
          <ArrowLeft size={14} strokeWidth={1.75} aria-hidden="true" />
          <span>Campaign</span>
        </Link>
        <div className="cf-strip-divider" aria-hidden="true" />
        <div className="cf-strip-pills">
          {lessonsList.map((item) => {
            const isActive = item.slug === slug;
            return (
              <button
                key={item.slug}
                type="button"
                className="cf-lesson-pill"
                data-active={isActive ? "true" : "false"}
                data-completed={item.completed ? "true" : "false"}
                onClick={() => navigate(`/forge/${item.slug}`)}
                title={`${item.order}. ${item.title}`}
              >
                <span className="mono">{item.order}</span>
                {item.completed && (
                  <Check size={11} strokeWidth={2.25} aria-hidden="true" />
                )}
              </button>
            );
          })}
        </div>
        <div className="cf-strip-progress mono">
          {campaign ? `${campaign.forge.completed_count}/${campaign.forge.total_count} complete` : ""}
        </div>
      </nav>

      <div className="cf-forge-body">
        <SplitPane
          left={leftPane}
          right={rightPane}
          initialLeftPct={44}
          storageKey="cf-split-forge"
        />
      </div>
    </div>
  );
}
