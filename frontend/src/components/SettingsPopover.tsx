import { useEffect, useState } from "react";
import { RotateCcw, Trash2, X } from "lucide-react";
import { api, ApiError } from "../api/client";
import { useCampaign } from "../context/CampaignContext";

interface SettingsPopoverProps {
  open: boolean;
  onClose: () => void;
}

const FONT_SIZES = [13, 14, 15, 16, 17, 18] as const;

export function SettingsPopover({ open, onClose }: SettingsPopoverProps) {
  const { campaign, savingSettings, updateSettings, applyCampaign } = useCampaign();
  const [confirmSprintReset, setConfirmSprintReset] = useState(false);
  const [resetConfirmText, setResetConfirmText] = useState("");
  const [busyAction, setBusyAction] = useState<"sprint" | "all" | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const [statusNotice, setStatusNotice] = useState<string | null>(null);

  useEffect(() => {
    if (!open) {
      setConfirmSprintReset(false);
      setResetConfirmText("");
      setActionError(null);
      setStatusNotice(null);
      return;
    }

    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        event.preventDefault();
        onClose();
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [open, onClose]);

  if (!open || !campaign) {
    return null;
  }

  const { profile } = campaign;

  const handleToggleFreeRoam = async () => {
    setActionError(null);
    setStatusNotice(null);
    try {
      await updateSettings({ free_roam: !profile.free_roam });
    } catch (err) {
      setActionError(
        err instanceof ApiError ? err.detail : "Failed to update Free Roam setting."
      );
    }
  };

  const handleFontSize = async (size: number) => {
    if (size === profile.editor_font_size) return;
    setActionError(null);
    setStatusNotice(null);
    try {
      await updateSettings({ editor_font_size: size });
    } catch (err) {
      setActionError(
        err instanceof ApiError ? err.detail : "Failed to update editor font size."
      );
    }
  };

  const handleResetSprint = async () => {
    setBusyAction("sprint");
    setActionError(null);
    setStatusNotice(null);
    try {
      const next = await api.resetSprint();
      applyCampaign(next);
      setConfirmSprintReset(false);
      setStatusNotice("Sprint timer reset to Day 1. All solved progress kept.");
    } catch (err) {
      setActionError(
        err instanceof ApiError ? err.detail : "Failed to reset sprint timer."
      );
    } finally {
      setBusyAction(null);
    }
  };

  const handleResetAll = async () => {
    if (resetConfirmText !== "RESET") return;
    setBusyAction("all");
    setActionError(null);
    setStatusNotice(null);
    try {
      const next = await api.resetAll("RESET");
      applyCampaign(next);
      setResetConfirmText("");
      setStatusNotice("All local progress, drafts, and XP cleared.");
    } catch (err) {
      setActionError(
        err instanceof ApiError ? err.detail : "Failed to reset campaign progress."
      );
    } finally {
      setBusyAction(null);
    }
  };

  return (
    <>
      <div
        className="cf-popover-backdrop"
        onClick={onClose}
        aria-hidden="true"
      />
      <section
        id="cf-settings-popover"
        className="cf-settings-popover"
        role="dialog"
        aria-label="Workspace Settings"
      >
        <div className="cf-popover-header">
          <h2 className="cf-popover-title">Workspace Settings</h2>
          <button
            type="button"
            className="cf-header-btn cf-header-icon-btn"
            aria-label="Close settings"
            onClick={onClose}
          >
            <X size={15} strokeWidth={1.75} aria-hidden="true" />
          </button>
        </div>

        <div className="cf-popover-section">
          <div className="cf-setting-row">
            <div>
              <span className="cf-setting-label">Free Roam Mode</span>
              <p className="cf-setting-desc">
                Unlock all 18 Acts and Boss Recalls regardless of prerequisite progress.
              </p>
            </div>
            <button
              type="button"
              role="switch"
              aria-checked={profile.free_roam}
              aria-label="Toggle Free Roam Mode"
              className="cf-switch"
              disabled={savingSettings || busyAction !== null}
              onClick={() => void handleToggleFreeRoam()}
            >
              <span className="cf-switch-thumb" aria-hidden="true" />
            </button>
          </div>
        </div>

        <div className="cf-popover-section">
          <div className="cf-setting-row" style={{ alignItems: "center" }}>
            <span className="cf-setting-label">Editor Font Size</span>
            <span className="mono" style={{ fontSize: "0.75rem", color: "var(--cf-ink-secondary)" }}>
              {profile.editor_font_size}px
            </span>
          </div>
          <p className="cf-setting-desc">
            Applied to Monaco Editor across Python Forge, Problems, and Boss Recall.
          </p>
          <div className="cf-segmented" role="group" aria-label="Monaco font size">
            {FONT_SIZES.map((size) => (
              <button
                key={size}
                type="button"
                className="cf-segmented-btn tabular-nums"
                aria-pressed={profile.editor_font_size === size}
                disabled={savingSettings || busyAction !== null}
                onClick={() => void handleFontSize(size)}
              >
                {size}
              </button>
            ))}
          </div>
        </div>

        <div className="cf-popover-section">
          <span className="cf-setting-label">Reset Sprint Timer Only</span>
          <p className="cf-setting-desc">
            Restart the 7-day sprint clock at Day 1 while keeping solved problems, XP, and drafts.
          </p>
          <div style={{ marginTop: 10, display: "flex", gap: 8 }}>
            {!confirmSprintReset ? (
              <button
                type="button"
                className="cf-btn cf-btn-secondary"
                style={{ width: "100%", height: 34 }}
                disabled={busyAction !== null}
                onClick={() => setConfirmSprintReset(true)}
              >
                <RotateCcw size={14} strokeWidth={1.75} aria-hidden="true" />
                <span>Reset Sprint Timer</span>
              </button>
            ) : (
              <>
                <button
                  type="button"
                  className="cf-btn cf-btn-primary"
                  style={{ flex: 1, height: 34 }}
                  disabled={busyAction !== null}
                  onClick={() => void handleResetSprint()}
                >
                  {busyAction === "sprint" ? "Resetting..." : "Confirm Day 1"}
                </button>
                <button
                  type="button"
                  className="cf-btn cf-btn-secondary"
                  style={{ height: 34 }}
                  disabled={busyAction !== null}
                  onClick={() => setConfirmSprintReset(false)}
                >
                  Cancel
                </button>
              </>
            )}
          </div>

          <div className="cf-danger-zone">
            <h3 className="cf-danger-title">Full Progress Reset</h3>
            <p className="cf-danger-desc">
              Permanently deletes all XP, solves, drafts, notes, and Boss records. Type{" "}
              <strong className="mono">RESET</strong> to enable.
            </p>
            <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
              <input
                type="text"
                className="cf-input mono"
                value={resetConfirmText}
                onChange={(e) => setResetConfirmText(e.target.value)}
                placeholder="Type RESET"
                aria-label="Type RESET to confirm full progress wipe"
                autoComplete="off"
                spellCheck={false}
              />
              <button
                type="button"
                className="cf-btn cf-btn-danger"
                style={{ width: "100%", height: 34 }}
                disabled={resetConfirmText !== "RESET" || busyAction !== null}
                onClick={() => void handleResetAll()}
              >
                <Trash2 size={14} strokeWidth={1.75} aria-hidden="true" />
                <span>
                  {busyAction === "all" ? "Clearing Progress..." : "Reset All Progress"}
                </span>
              </button>
            </div>
          </div>

          {actionError && (
            <div className="cf-inline-error" role="alert">
              {actionError}
            </div>
          )}

          {statusNotice && (
            <div
              role="status"
              style={{
                marginTop: 8,
                padding: "8px 10px",
                borderRadius: "var(--cf-radius-xs)",
                border: "1px solid var(--cf-green-border)",
                backgroundColor: "var(--cf-green-tint)",
                color: "var(--cf-green-ink)",
                fontSize: "var(--cf-text-xs)",
              }}
            >
              {statusNotice}
            </div>
          )}
        </div>
      </section>
    </>
  );
}
