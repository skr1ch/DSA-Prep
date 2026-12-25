import { useNavigate } from "react-router-dom";
import {
  ArrowRight,
  CheckCircle2,
  Circle,
  Code2,
  Crown,
  Lock,
  RotateCcw,
  ShieldCheck,
} from "lucide-react";
import type { CampaignState, SprintUnit } from "../types/api";

interface SprintRailProps {
  campaign: CampaignState;
}

function routeForUnit(unit: SprintUnit): string {
  return unit.kind === "forge"
    ? `/forge/${unit.slug}`
    : `/problem/${unit.slug}`;
}

function toneForDifficulty(diff: string): "easy" | "medium" | "hard" | "forge" {
  const lower = diff.toLowerCase();
  if (lower === "easy") return "easy";
  if (lower === "medium") return "medium";
  if (lower === "hard") return "hard";
  return "forge";
}

function paceLabel(pace: CampaignState["sprint"]["pace"], isOvertime: boolean): string {
  if (isOvertime) return "Overtime";
  if (pace === "ahead") return "Ahead";
  if (pace === "behind") return "Behind";
  return "On Track";
}

export function SprintRail({ campaign }: SprintRailProps) {
  const navigate = useNavigate();
  const { sprint, due_boss_recalls, summary } = campaign;

  const overallPct =
    sprint.total_units > 0
      ? Math.round((sprint.completed_units / sprint.total_units) * 100)
      : 0;

  const handleContinueSprint = () => {
    if (sprint.next_unit) {
      navigate(routeForUnit(sprint.next_unit));
    }
  };

  const masteryRows = [
    {
      label: "Forge",
      solved: summary.forge_completed,
      total: summary.forge_total,
      tone: "forge" as const,
    },
    {
      label: "Easy",
      solved: summary.by_difficulty.Easy.solved,
      total: summary.by_difficulty.Easy.total,
      tone: "easy" as const,
    },
    {
      label: "Medium",
      solved: summary.by_difficulty.Medium.solved,
      total: summary.by_difficulty.Medium.total,
      tone: "medium" as const,
    },
    {
      label: "Hard",
      solved: summary.by_difficulty.Hard.solved,
      total: summary.by_difficulty.Hard.total,
      tone: "hard" as const,
    },
  ];

  return (
    <aside className="cf-sprint-rail" aria-label="Sprint and Recall Rail">
      {/* Section 1: 7-Day Sprint Progress + Continue CTA */}
      <section className="cf-rail-section">
        <div className="cf-rail-heading-row">
          <h2 className="cf-rail-heading">7-Day Sprint</h2>
          <span
            className="cf-badge tabular-nums"
            data-tone={
              sprint.is_overtime
                ? "hard"
                : sprint.pace === "ahead"
                ? "easy"
                : sprint.pace === "behind"
                ? "medium"
                : "cobalt"
            }
          >
            {sprint.is_overtime
              ? `Day ${sprint.day_number}`
              : `Day ${sprint.day_number}/${sprint.total_days}`}{" "}
            · {paceLabel(sprint.pace, sprint.is_overtime)}
          </span>
        </div>

        <div className="cf-progress-track" aria-hidden="true">
          <div
            className="cf-progress-fill"
            data-complete={sprint.remaining_units === 0 ? "true" : "false"}
            style={{ width: `${overallPct}%` }}
          />
        </div>

        <div className="cf-sprint-stats-row tabular-nums">
          <span>
            <strong className="mono">{sprint.completed_units}</strong> /{" "}
            <span className="mono">{sprint.total_units}</span> units ({overallPct}%)
          </span>
          <span>
            Today:{" "}
            <strong className="mono">
              {sprint.today_completed}/{sprint.daily_quota}
            </strong>
          </span>
        </div>

        <div className="cf-cta-block">
          <button
            type="button"
            className="cf-btn cf-btn-primary cf-continue-btn"
            disabled={!sprint.next_unit}
            onClick={handleContinueSprint}
          >
            <span>
              {sprint.next_unit ? "Continue Sprint" : "All 160 Units Complete"}
            </span>
            <ArrowRight size={16} strokeWidth={1.75} aria-hidden="true" />
          </button>
          {sprint.next_unit && (
            <div className="cf-next-unit-hint" title={`${sprint.next_unit.act_title}: ${sprint.next_unit.title}`}>
              Next: <strong>{sprint.next_unit.title}</strong> ({sprint.next_unit.act_title})
            </div>
          )}
        </div>
      </section>

      {/* Section 2: Due Boss Recalls */}
      <section className="cf-rail-section">
        <div className="cf-rail-heading-row">
          <h2 className="cf-rail-heading">Due Boss Recalls</h2>
          <span className="mono tabular-nums" style={{ fontSize: "var(--cf-text-xs)", color: "var(--cf-ink-secondary)" }}>
            {due_boss_recalls.length} due
          </span>
        </div>

        {due_boss_recalls.length === 0 ? (
          <div className="cf-empty-box">
            No spaced-repetition recalls due today. Clear 60% of any Act to unlock its Boss Recall gate.
          </div>
        ) : (
          <div>
            {due_boss_recalls.map((recall) => (
              <div key={recall.act_slug} className="cf-recall-row">
                <div style={{ minWidth: 0 }}>
                  <div
                    style={{
                      display: "flex",
                      alignItems: "center",
                      gap: 6,
                      fontSize: "var(--cf-text-sm)",
                      fontWeight: 700,
                    }}
                  >
                    <RotateCcw size={13} strokeWidth={1.75} aria-hidden="true" />
                    <span
                      style={{
                        whiteSpace: "nowrap",
                        overflow: "hidden",
                        textOverflow: "ellipsis",
                      }}
                    >
                      Act {recall.order} · {recall.act_title}
                    </span>
                  </div>
                  <div
                    className="mono tabular-nums"
                    style={{ fontSize: "0.6875rem", marginTop: 2 }}
                  >
                    Review #{recall.review_count + 1} · due {recall.next_review_at}
                  </div>
                </div>
                <button
                  type="button"
                  className="cf-recall-launch"
                  onClick={() => navigate(`/boss/${recall.act_slug}`)}
                >
                  Launch
                </button>
              </div>
            ))}
          </div>
        )}
      </section>

      {/* Section 3: Today's Mission Checklist */}
      <section className="cf-rail-section" style={{ flex: 1 }}>
        <div className="cf-rail-heading-row">
          <h2 className="cf-rail-heading">Today&apos;s Mission</h2>
          <span className="mono tabular-nums" style={{ fontSize: "var(--cf-text-xs)", color: "var(--cf-ink-secondary)" }}>
            {sprint.today_mission.length} queued
          </span>
        </div>

        {sprint.today_mission.length === 0 ? (
          <div className="cf-empty-box">
            <div style={{ display: "flex", alignItems: "center", gap: 6, fontWeight: 600, color: "var(--cf-green-ink)", marginBottom: 4 }}>
              <CheckCircle2 size={14} strokeWidth={1.75} aria-hidden="true" />
              <span>Campaign complete</span>
            </div>
            All 160 curriculum units are solved. Revisit any Act or Boss Recall from the schematic to sharpen speed.
          </div>
        ) : (
          <ul className="cf-mission-list">
            {sprint.today_mission.map((unit) => (
              <li key={`${unit.kind}:${unit.slug}`}>
                <button
                  type="button"
                  className="cf-mission-row"
                  data-locked={!unit.unlocked ? "true" : "false"}
                  onClick={() => navigate(routeForUnit(unit))}
                >
                  <span className="cf-mission-info">
                    {!unit.unlocked ? (
                      <Lock
                        size={14}
                        strokeWidth={1.75}
                        style={{ color: "var(--cf-ink-subtle)", flexShrink: 0 }}
                        aria-hidden="true"
                      />
                    ) : unit.kind === "forge" ? (
                      <Code2
                        size={14}
                        strokeWidth={1.75}
                        style={{ color: "var(--cf-cobalt)", flexShrink: 0 }}
                        aria-hidden="true"
                      />
                    ) : (
                      <Circle
                        size={14}
                        strokeWidth={1.75}
                        style={{ color: "var(--cf-border-strong)", flexShrink: 0 }}
                        aria-hidden="true"
                      />
                    )}
                    <span className="cf-mission-text">
                      <span className="cf-mission-title">{unit.title}</span>
                      <span className="cf-mission-act">{unit.act_title}</span>
                    </span>
                  </span>

                  <span
                    className="cf-badge"
                    data-tone={toneForDifficulty(unit.difficulty)}
                  >
                    {unit.difficulty}
                  </span>
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>

      {/* Section 4: Compact Mastery Breakdown */}
      <section className="cf-rail-section">
        <div className="cf-rail-heading-row">
          <h2 className="cf-rail-heading">Mastery Summary</h2>
        </div>

        <div className="cf-mastery-rows">
          {masteryRows.map((row) => {
            const pct =
              row.total > 0 ? Math.round((row.solved / row.total) * 100) : 0;
            return (
              <div key={row.label} className="cf-mastery-row">
                <span className="cf-mastery-label">{row.label}</span>
                <div className="cf-mastery-bar" aria-hidden="true">
                  <div
                    className="cf-mastery-fill"
                    data-tone={row.tone}
                    style={{ width: `${pct}%` }}
                  />
                </div>
                <span className="cf-mastery-count tabular-nums">
                  {row.solved}/{row.total}
                </span>
              </div>
            );
          })}
        </div>

        <div className="cf-mastery-footer tabular-nums">
          <span style={{ display: "inline-flex", alignItems: "center", gap: 5 }}>
            <ShieldCheck size={14} strokeWidth={1.75} style={{ color: "var(--cf-green)" }} aria-hidden="true" />
            <span>
              Clean: <strong className="mono">{summary.clean_mastery_count}</strong>
            </span>
          </span>
          <span style={{ display: "inline-flex", alignItems: "center", gap: 5 }}>
            <Crown size={14} strokeWidth={1.75} style={{ color: "var(--cf-ochre)" }} aria-hidden="true" />
            <span>
              Bosses:{" "}
              <strong className="mono">
                {summary.bosses_passed}/{summary.bosses_total}
              </strong>
            </span>
          </span>
        </div>
      </section>
    </aside>
  );
}
