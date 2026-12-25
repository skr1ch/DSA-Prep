import { useEffect, useState } from "react";
import {
  AlertCircle,
  ArrowRight,
  Award,
  CheckCircle2,
  Clock,
  Cpu,
  Play,
  Sparkles,
  Terminal,
  Unlock,
  XCircle,
} from "lucide-react";
import type { ForgeTestSummary, RunResponse, RunStatus } from "../types/api";

export interface TestConsoleProps {
  mode: "problem" | "forge" | "boss";
  runResult: RunResponse | null;
  running: boolean;
  submitting: boolean;
  error: string | null;
  lastAction?: "run" | "submit" | "custom" | null;
  customInputSupported?: boolean;
  customInput?: string;
  onCustomInputChange?: (value: string) => void;
  onRunCustom?: () => void;
  exampleCustomInput?: string | null;
  rewardNextLabel?: string;
  onRewardNext?: () => void;
  actTitlesBySlug?: Record<string, string>;
  forgeTests?: ForgeTestSummary[];
}

function formatStatusLabel(status: RunStatus, mode: "problem" | "forge" | "boss", action?: "run" | "submit" | "custom" | null): string {
  switch (status) {
    case "accepted":
      if (mode === "forge") return "All Assertions Passed";
      if (action === "run" || action === "custom") return "Passed";
      return "Accepted";
    case "wrong_answer":
      return "Wrong Answer";
    case "runtime_error":
      return "Runtime Error";
    case "timeout":
      return "Time Limit Exceeded";
    case "syntax_error":
      return "Syntax Error";
    case "input_error":
      return "Invalid Custom Input";
  }
}

export function TestConsole({
  mode,
  runResult,
  running,
  submitting,
  error,
  lastAction,
  customInputSupported = false,
  customInput = "",
  onCustomInputChange,
  onRunCustom,
  exampleCustomInput,
  rewardNextLabel,
  onRewardNext,
  actTitlesBySlug,
  forgeTests,
}: TestConsoleProps) {
  const [activeTab, setActiveTab] = useState<"results" | "custom">("results");
  const [selectedIndex, setSelectedIndex] = useState<number>(0);

  useEffect(() => {
    if (!customInputSupported && activeTab === "custom") {
      setActiveTab("results");
    }
  }, [customInputSupported, activeTab]);

  useEffect(() => {
    if (!runResult) {
      setSelectedIndex(0);
      return;
    }
    if (runResult.status === "input_error" && customInputSupported) {
      setActiveTab("custom");
      return;
    }
    setActiveTab("results");
    const firstFailed = runResult.results.findIndex((tc) => !tc.passed);
    setSelectedIndex(firstFailed >= 0 ? firstFailed : 0);
  }, [runResult, customInputSupported]);

  const busy = running || submitting;
  const selectedCase =
    runResult && runResult.results.length > 0
      ? runResult.results[Math.min(selectedIndex, runResult.results.length - 1)]
      : null;

  const reward = runResult?.status === "accepted" ? runResult.reward : null;
  const isAlreadyDone = Boolean(reward?.already_solved || reward?.already_completed);

  return (
    <section className="cf-console" aria-label="Test execution console">
      <div className="cf-console-header">
        <div className="cf-console-tabs" role="tablist" aria-label="Console views">
          <button
            type="button"
            role="tab"
            aria-selected={activeTab === "results"}
            className="cf-console-tab"
            onClick={() => setActiveTab("results")}
          >
            <Terminal size={13} strokeWidth={1.75} aria-hidden="true" />
            <span>Test Results</span>
            {runResult && runResult.total_count > 0 && (
              <span
                className="cf-console-ratio mono"
                data-pass={runResult.status === "accepted" ? "true" : "false"}
              >
                {runResult.passed_count}/{runResult.total_count}
              </span>
            )}
          </button>

          {customInputSupported && (
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === "custom"}
              className="cf-console-tab"
              onClick={() => setActiveTab("custom")}
            >
              <span>Custom Input</span>
              {runResult?.status === "input_error" && (
                <span className="cf-dot-alert" aria-label="Input error" />
              )}
            </button>
          )}
        </div>

        <div className="cf-console-telemetry">
          {busy && (
            <span className="cf-console-busy mono">
              {submitting ? "Evaluating submission..." : "Running tests..."}
            </span>
          )}
          {!busy && runResult && (
            <>
              <span
                className="cf-status-pill"
                data-status={runResult.status}
              >
                {runResult.status === "accepted" ? (
                  <CheckCircle2 size={12} strokeWidth={1.75} aria-hidden="true" />
                ) : (
                  <XCircle size={12} strokeWidth={1.75} aria-hidden="true" />
                )}
                <span>{formatStatusLabel(runResult.status, mode, lastAction)}</span>
              </span>
              <span className="cf-telemetry-metric mono" title="Total execution time">
                <Clock size={12} strokeWidth={1.75} aria-hidden="true" />
                <span>{runResult.total_runtime_ms.toFixed(1)} ms</span>
              </span>
              {runResult.peak_memory_kb > 0 && (
                <span className="cf-telemetry-metric mono" title="Peak memory">
                  <Cpu size={12} strokeWidth={1.75} aria-hidden="true" />
                  <span>{Math.round(runResult.peak_memory_kb)} KB</span>
                </span>
              )}
            </>
          )}
        </div>
      </div>

      <div className="cf-console-body">
        {activeTab === "custom" && customInputSupported ? (
          <div className="cf-custom-pane">
            <div className="cf-custom-toolbar">
              <span className="cf-custom-help">
                Pass a JSON array of positional arguments matching the method signature.
              </span>
              <div className="cf-custom-actions">
                {exampleCustomInput && (
                  <button
                    type="button"
                    className="cf-btn cf-btn-secondary cf-btn-sm"
                    disabled={busy}
                    onClick={() => onCustomInputChange?.(exampleCustomInput)}
                  >
                    Load Example 1
                  </button>
                )}
                <button
                  type="button"
                  className="cf-btn cf-btn-primary cf-btn-sm"
                  disabled={busy || !customInput.trim()}
                  onClick={() => onRunCustom?.()}
                >
                  <Play size={12} strokeWidth={1.75} aria-hidden="true" />
                  <span>Run Custom</span>
                </button>
              </div>
            </div>

            {runResult?.status === "input_error" && runResult.error && (
              <div className="cf-alert-box cf-alert-error" role="alert">
                <AlertCircle size={15} strokeWidth={1.75} aria-hidden="true" />
                <div>
                  <strong>Custom input could not be parsed.</strong>
                  <p>{runResult.error}</p>
                </div>
              </div>
            )}

            <textarea
              className="cf-custom-textarea mono"
              value={customInput}
              onChange={(e) => onCustomInputChange?.(e.target.value)}
              placeholder={exampleCustomInput ?? "[[2, 7, 11, 15], 9]"}
              spellCheck={false}
              aria-label="Custom test case JSON arguments"
            />
          </div>
        ) : (
          <div className="cf-results-pane">
            {error && (
              <div className="cf-alert-box cf-alert-error" role="alert">
                <AlertCircle size={15} strokeWidth={1.75} aria-hidden="true" />
                <div>
                  <strong>Execution failed</strong>
                  <p>{error}</p>
                </div>
              </div>
            )}

            {reward && (
              <div className="cf-reward-banner" role="status" aria-live="polite">
                <div className="cf-reward-main">
                  <div className="cf-reward-title-row">
                    <CheckCircle2
                      size={17}
                      strokeWidth={1.75}
                      className="cf-reward-check"
                      aria-hidden="true"
                    />
                    <strong className="cf-reward-title">
                      {isAlreadyDone
                        ? mode === "forge"
                          ? "Lesson verified — already completed"
                          : "Accepted — already solved"
                        : mode === "forge"
                        ? "Lesson Completed"
                        : "Accepted"}
                    </strong>
                    {reward.xp_gained > 0 && (
                      <span className="cf-xp-chip mono">
                        +{reward.xp_gained} XP
                      </span>
                    )}
                    {reward.clean_mastery && !isAlreadyDone && (
                      <span className="cf-clean-chip">
                        <Award size={12} strokeWidth={1.75} aria-hidden="true" />
                        <span>Clean Mastery</span>
                      </span>
                    )}
                  </div>

                  {!isAlreadyDone && reward.xp_gained > 0 && (
                    <div className="cf-reward-breakdown mono">
                      <span>Base +{reward.base_xp}</span>
                      {reward.penalty_pct > 0 && (
                        <span className="cf-breakdown-penalty">
                          -{reward.penalty_pct}% assist
                        </span>
                      )}
                      {reward.clean_bonus > 0 && (
                        <span className="cf-breakdown-good">
                          Clean +{reward.clean_bonus}
                        </span>
                      )}
                      {reward.streak_bonus > 0 && (
                        <span className="cf-breakdown-ochre">
                          Streak +{reward.streak_bonus}
                        </span>
                      )}
                    </div>
                  )}

                  {(reward.leveled_up || reward.unlocked_acts.length > 0) && (
                    <div className="cf-reward-unlocks">
                      {reward.leveled_up && (
                        <span className="cf-unlock-chip cf-unlock-level">
                          <Sparkles size={12} strokeWidth={1.75} aria-hidden="true" />
                          <span>
                            Level {reward.new_level} · {reward.new_rank}
                          </span>
                        </span>
                      )}
                      {reward.unlocked_acts.map((actSlug) => (
                        <span key={actSlug} className="cf-unlock-chip">
                          <Unlock size={12} strokeWidth={1.75} aria-hidden="true" />
                          <span>
                            Unlocked: {actTitlesBySlug?.[actSlug] ?? actSlug}
                          </span>
                        </span>
                      ))}
                    </div>
                  )}
                </div>

                {onRewardNext && rewardNextLabel && (
                  <button
                    type="button"
                    className="cf-btn cf-btn-primary cf-btn-sm cf-reward-cta"
                    onClick={onRewardNext}
                  >
                    <span>{rewardNextLabel}</span>
                    <ArrowRight size={14} strokeWidth={1.75} aria-hidden="true" />
                  </button>
                )}
              </div>
            )}

            {runResult?.error && (
              <div className="cf-alert-box cf-alert-error" role="alert">
                <AlertCircle size={15} strokeWidth={1.75} aria-hidden="true" />
                <div style={{ minWidth: 0, flex: 1 }}>
                  <strong>{formatStatusLabel(runResult.status, mode, lastAction)}</strong>
                  <pre className="cf-error-trace mono">{runResult.error}</pre>
                </div>
              </div>
            )}

            {!busy && !runResult && !error && (
              <div className="cf-console-empty">
                {mode === "forge" && forgeTests && forgeTests.length > 0 ? (
                  <div>
                    <p className="cf-console-empty-lead">
                      Run your drill (<kbd className="cf-kbd">Ctrl+Enter</kbd>) to verify{" "}
                      {forgeTests.length} assertions locally.
                    </p>
                  </div>
                ) : mode === "boss" ? (
                  <p className="cf-console-empty-lead">
                    Press <kbd className="cf-kbd">Ctrl+Enter</kbd> to run visible tests, or{" "}
                    <kbd className="cf-kbd">Ctrl+Shift+Enter</kbd> to submit your cold re-solve.
                  </p>
                ) : (
                  <p className="cf-console-empty-lead">
                    Press <kbd className="cf-kbd">Ctrl+Enter</kbd> to run visible cases, or{" "}
                    <kbd className="cf-kbd">Ctrl+Shift+Enter</kbd> to submit against the full test suite.
                  </p>
                )}
              </div>
            )}

            {runResult && runResult.results.length > 0 && (
              <div className="cf-cases-wrap">
                <div className="cf-case-pills" role="tablist" aria-label="Test cases">
                  {runResult.results.map((tc, idx) => (
                    <button
                      key={`${tc.index}-${tc.name}`}
                      type="button"
                      role="tab"
                      aria-selected={idx === selectedIndex}
                      className="cf-case-pill"
                      data-passed={tc.passed ? "true" : "false"}
                      onClick={() => setSelectedIndex(idx)}
                    >
                      {tc.passed ? (
                        <CheckCircle2 size={13} strokeWidth={1.75} aria-hidden="true" />
                      ) : (
                        <XCircle size={13} strokeWidth={1.75} aria-hidden="true" />
                      )}
                      <span>{tc.name || `Case ${idx + 1}`}</span>
                    </button>
                  ))}
                </div>

                {selectedCase && (
                  <div className="cf-case-detail">
                    <div className="cf-case-detail-meta">
                      <span className="cf-case-detail-name">
                        {selectedCase.name || `Case ${selectedIndex + 1}`}
                      </span>
                      <span className="mono cf-cell-muted">
                        {selectedCase.runtime_ms.toFixed(1)} ms
                      </span>
                    </div>

                    <div className="cf-diff-grid">
                      {selectedCase.input_display && (
                        <div className="cf-diff-block">
                          <span className="cf-diff-label">Input</span>
                          <pre className="cf-diff-value mono">{selectedCase.input_display}</pre>
                        </div>
                      )}

                      {selectedCase.expected_display && (
                        <div className="cf-diff-block">
                          <span className="cf-diff-label">Expected</span>
                          <pre className="cf-diff-value mono">{selectedCase.expected_display}</pre>
                        </div>
                      )}

                      {selectedCase.actual_display && (
                        <div
                          className="cf-diff-block"
                          data-tone={selectedCase.passed ? "pass" : "fail"}
                        >
                          <span className="cf-diff-label">Actual</span>
                          <pre className="cf-diff-value mono">{selectedCase.actual_display}</pre>
                        </div>
                      )}

                      {selectedCase.stdout && (
                        <div className="cf-diff-block">
                          <span className="cf-diff-label">Stdout</span>
                          <pre className="cf-diff-value mono">{selectedCase.stdout}</pre>
                        </div>
                      )}

                      {selectedCase.error && (
                        <div className="cf-diff-block" data-tone="fail">
                          <span className="cf-diff-label">Error</span>
                          <pre className="cf-diff-value mono">{selectedCase.error}</pre>
                        </div>
                      )}
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        )}
      </div>
    </section>
  );
}
