import {
  useCallback,
  useEffect,
  useRef,
  useState,
  type ReactNode,
} from "react";
import Editor, { type OnMount } from "@monaco-editor/react";
import {
  Check,
  ChevronLeft,
  ChevronRight,
  Loader2,
  Play,
  RotateCcw,
  Send,
} from "lucide-react";
import { DRAFTING_MONOGRAPH_THEME, ensureMonacoConfigured } from "../lib/monaco";
import { useCampaign } from "../context/CampaignContext";
import { TestConsole, type TestConsoleProps } from "./TestConsole";

export type SaveStatus = "idle" | "saving" | "saved" | "error";

export interface WorkspaceNavAction {
  label: string;
  onClick: () => void;
}

interface CodeWorkspaceProps {
  mode: "problem" | "forge" | "boss";
  code: string;
  onChange: (nextCode: string) => void;
  onRun?: () => void;
  onSubmit?: () => void;
  runLabel?: string;
  submitLabel?: string;
  running: boolean;
  submitting: boolean;
  saveStatus?: SaveStatus;
  onResetStarter: () => void;
  prevAction?: WorkspaceNavAction | null;
  nextAction?: WorkspaceNavAction | null;
  extraToolbarRight?: ReactNode;
  consoleProps: Omit<TestConsoleProps, "mode" | "running" | "submitting">;
}

const DEFAULT_CONSOLE_HEIGHT = 250;
const MIN_CONSOLE_HEIGHT = 148;

export function CodeWorkspace({
  mode,
  code,
  onChange,
  onRun,
  onSubmit,
  runLabel = "Run",
  submitLabel = "Submit",
  running,
  submitting,
  saveStatus = "idle",
  onResetStarter,
  prevAction,
  nextAction,
  extraToolbarRight,
  consoleProps,
}: CodeWorkspaceProps) {
  const { campaign } = useCampaign();
  const fontSize = campaign?.profile.editor_font_size ?? 14;

  const containerRef = useRef<HTMLDivElement | null>(null);
  const [consoleHeight, setConsoleHeight] = useState<number>(DEFAULT_CONSOLE_HEIGHT);
  const [draggingV, setDraggingV] = useState<boolean>(false);
  const [confirmingReset, setConfirmingReset] = useState<boolean>(false);

  // Keep latest handlers in refs for Monaco commands and window shortcuts
  const onRunRef = useRef(onRun);
  const onSubmitRef = useRef(onSubmit);
  const busyRef = useRef(running || submitting);

  useEffect(() => {
    onRunRef.current = onRun;
    onSubmitRef.current = onSubmit;
    busyRef.current = running || submitting;
  }, [onRun, onSubmit, running, submitting]);

  useEffect(() => {
    ensureMonacoConfigured();
  }, []);

  // Global keyboard shortcut fallback when focus is outside Monaco
  useEffect(() => {
    const handleKeyDown = (event: KeyboardEvent) => {
      if (!(event.ctrlKey || event.metaKey) || event.key !== "Enter") return;
      // If inside Monaco's textarea, Monaco's registered command handles it
      const target = event.target as HTMLElement | null;
      if (target && target.closest(".monaco-editor")) return;
      if (busyRef.current) return;

      if (event.shiftKey) {
        const handler = onSubmitRef.current ?? onRunRef.current;
        if (handler) {
          event.preventDefault();
          handler();
        }
      } else if (onRunRef.current) {
        event.preventDefault();
        onRunRef.current();
      }
    };

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, []);

  const handleEditorMount: OnMount = useCallback((editor, monacoInstance) => {
    monacoInstance.editor.setTheme(DRAFTING_MONOGRAPH_THEME);

    editor.addCommand(
      monacoInstance.KeyMod.CtrlCmd | monacoInstance.KeyCode.Enter,
      () => {
        if (!busyRef.current && onRunRef.current) {
          onRunRef.current();
        }
      }
    );

    editor.addCommand(
      monacoInstance.KeyMod.CtrlCmd |
        monacoInstance.KeyMod.Shift |
        monacoInstance.KeyCode.Enter,
      () => {
        if (busyRef.current) return;
        const handler = onSubmitRef.current ?? onRunRef.current;
        if (handler) {
          handler();
        }
      }
    );
  }, []);

  // Vertical resize between editor and test console
  useEffect(() => {
    if (!draggingV) return;

    const handleMove = (event: MouseEvent) => {
      const rect = containerRef.current?.getBoundingClientRect();
      if (!rect || rect.height <= 0) return;
      const maxH = Math.max(MIN_CONSOLE_HEIGHT, Math.round(rect.height * 0.65));
      const nextH = Math.round(rect.bottom - event.clientY);
      setConsoleHeight(Math.max(MIN_CONSOLE_HEIGHT, Math.min(maxH, nextH)));
    };

    const handleUp = () => {
      setDraggingV(false);
    };

    document.body.style.userSelect = "none";
    document.body.style.cursor = "row-resize";
    window.addEventListener("mousemove", handleMove);
    window.addEventListener("mouseup", handleUp);

    return () => {
      document.body.style.userSelect = "";
      document.body.style.cursor = "";
      window.removeEventListener("mousemove", handleMove);
      window.removeEventListener("mouseup", handleUp);
    };
  }, [draggingV]);

  const busy = running || submitting;
  const isForge = mode === "forge";

  return (
    <div
      ref={containerRef}
      className="cf-workspace"
      data-dragging={draggingV ? "true" : "false"}
    >
      <div className="cf-workspace-toolbar">
        <div className="cf-toolbar-group">
          {onRun && (
            <button
              type="button"
              className={
                isForge
                  ? "cf-btn cf-btn-primary cf-btn-sm"
                  : "cf-btn cf-btn-secondary cf-btn-sm"
              }
              disabled={busy}
              onClick={onRun}
              title={`${runLabel} (Ctrl+Enter)`}
            >
              {running ? (
                <Loader2 size={13} strokeWidth={1.75} className="cf-spin" aria-hidden="true" />
              ) : (
                <Play size={13} strokeWidth={1.75} aria-hidden="true" />
              )}
              <span>{running ? "Running..." : runLabel}</span>
              <kbd className={isForge ? "cf-kbd cf-kbd-on-cobalt" : "cf-kbd"}>
                Ctrl+Enter
              </kbd>
            </button>
          )}

          {onSubmit && (
            <button
              type="button"
              className="cf-btn cf-btn-primary cf-btn-sm"
              disabled={busy}
              onClick={onSubmit}
              title={`${submitLabel} (Ctrl+Shift+Enter)`}
            >
              {submitting ? (
                <Loader2 size={13} strokeWidth={1.75} className="cf-spin" aria-hidden="true" />
              ) : (
                <Send size={13} strokeWidth={1.75} aria-hidden="true" />
              )}
              <span>{submitting ? "Submitting..." : submitLabel}</span>
              <kbd className="cf-kbd cf-kbd-on-cobalt">Ctrl+Shift+Enter</kbd>
            </button>
          )}

          {saveStatus !== "idle" && (
            <span
              className="cf-save-indicator"
              data-status={saveStatus}
              aria-live="polite"
            >
              {saveStatus === "saving" && "Saving..."}
              {saveStatus === "saved" && (
                <>
                  <Check size={12} strokeWidth={1.75} aria-hidden="true" />
                  <span>Saved</span>
                </>
              )}
              {saveStatus === "error" && "Draft not saved"}
            </span>
          )}
        </div>

        <div className="cf-toolbar-group">
          {extraToolbarRight}

          {confirmingReset ? (
            <div className="cf-inline-confirm">
              <button
                type="button"
                className="cf-btn cf-btn-danger cf-btn-xs"
                onClick={() => {
                  setConfirmingReset(false);
                  onResetStarter();
                }}
              >
                Reset Code
              </button>
              <button
                type="button"
                className="cf-btn cf-btn-secondary cf-btn-xs"
                onClick={() => setConfirmingReset(false)}
              >
                Cancel
              </button>
            </div>
          ) : (
            <button
              type="button"
              className="cf-btn cf-btn-secondary cf-btn-sm"
              disabled={busy}
              onClick={() => setConfirmingReset(true)}
              title="Reset editor back to starter code"
            >
              <RotateCcw size={13} strokeWidth={1.75} aria-hidden="true" />
              <span>Reset</span>
            </button>
          )}

          {(prevAction || nextAction) && (
            <div className="cf-nav-pair">
              <button
                type="button"
                className="cf-icon-nav-btn"
                disabled={!prevAction}
                onClick={() => prevAction?.onClick()}
                title={prevAction ? `Previous: ${prevAction.label}` : "No previous item"}
                aria-label={prevAction ? `Previous: ${prevAction.label}` : "No previous item"}
              >
                <ChevronLeft size={15} strokeWidth={1.75} aria-hidden="true" />
              </button>
              <button
                type="button"
                className="cf-icon-nav-btn"
                disabled={!nextAction}
                onClick={() => nextAction?.onClick()}
                title={nextAction ? `Next: ${nextAction.label}` : "No next item"}
                aria-label={nextAction ? `Next: ${nextAction.label}` : "No next item"}
              >
                <ChevronRight size={15} strokeWidth={1.75} aria-hidden="true" />
              </button>
            </div>
          )}
        </div>
      </div>

      <div className="cf-editor-pane">
        <Editor
          language="python"
          theme={DRAFTING_MONOGRAPH_THEME}
          value={code}
          onChange={(val) => onChange(val ?? "")}
          onMount={handleEditorMount}
          loading={
            <div className="cf-editor-loading">
              <Loader2 size={16} strokeWidth={1.75} className="cf-spin" aria-hidden="true" />
              <span>Loading Python editor...</span>
            </div>
          }
          options={{
            fontSize,
            fontFamily:
              '"JetBrains Mono", ui-monospace, SFMono-Regular, Consolas, monospace',
            fontLigatures: false,
            lineHeight: Math.round(fontSize * 1.55),
            minimap: { enabled: false },
            scrollBeyondLastLine: false,
            automaticLayout: true,
            tabSize: 4,
            insertSpaces: true,
            wordWrap: "off",
            renderLineHighlight: "all",
            padding: { top: 12, bottom: 12 },
            smoothScrolling: true,
            cursorBlinking: "smooth",
            bracketPairColorization: { enabled: false },
            overviewRulerBorder: false,
            hideCursorInOverviewRuler: true,
          }}
        />
      </div>

      <div
        role="separator"
        aria-orientation="horizontal"
        aria-label="Resize editor and test console"
        tabIndex={0}
        className="cf-split-divider-h"
        onMouseDown={(e) => {
          e.preventDefault();
          setDraggingV(true);
        }}
        onDoubleClick={() => setConsoleHeight(DEFAULT_CONSOLE_HEIGHT)}
        onKeyDown={(e) => {
          if (e.key === "ArrowUp") {
            e.preventDefault();
            setConsoleHeight((h) => Math.min(540, h + 24));
          } else if (e.key === "ArrowDown") {
            e.preventDefault();
            setConsoleHeight((h) => Math.max(MIN_CONSOLE_HEIGHT, h - 24));
          } else if (e.key === "Home") {
            e.preventDefault();
            setConsoleHeight(DEFAULT_CONSOLE_HEIGHT);
          }
        }}
      >
        <span className="cf-split-grip-h" aria-hidden="true" />
      </div>

      <div className="cf-console-pane" style={{ height: consoleHeight }}>
        <TestConsole
          mode={mode}
          running={running}
          submitting={submitting}
          {...consoleProps}
        />
      </div>
    </div>
  );
}
