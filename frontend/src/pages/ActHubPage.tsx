import { useCallback, useEffect, useMemo, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import {
  ArrowLeft,
  ArrowRight,
  Award,
  BookOpen,
  CheckCircle2,
  Circle,
  CircleDot,
  Clock,
  Crown,
  ListChecks,
  Lock,
  RefreshCw,
} from "lucide-react";
import { api, ApiError } from "../api/client";
import { useCampaign } from "../context/CampaignContext";
import type { ActDetail, MasteryTier } from "../types/api";
import { PatternBriefing } from "../components/PatternBriefing";

function formatMasteryLabel(tier: MasteryTier): string {
  switch (tier) {
    case "gold":
      return "Gold Mastery";
    case "silver":
      return "Silver";
    case "bronze":
      return "Bronze";
    default:
      return "In Progress";
  }
}

export function ActHubPage() {
  const { slug = "" } = useParams<{ slug: string }>();
  const navigate = useNavigate();
  const { campaign } = useCampaign();

  const [act, setAct] = useState<ActDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<"problems" | "briefing">("problems");

  const freeRoam = campaign?.profile.free_roam ?? false;

  const loadAct = useCallback(async (targetSlug: string) => {
    setLoading(true);
    setError(null);
    try {
      const data = await api.getActDetail(targetSlug);
      setAct(data);
      setActiveTab(data.solved_count === 0 ? "briefing" : "problems");
    } catch (err) {
      setError(
        err instanceof ApiError ? err.detail : "Unable to load Act details."
      );
      setAct(null);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (!slug) return;
    void loadAct(slug);
  }, [slug, freeRoam, loadAct]);

  const prereqTitles = useMemo(() => {
    if (!act || !campaign) return [];
    return act.prerequisites.map((preSlug) => {
      if (preSlug === "python-forge") return "Act 0: Python Forge";
      const found = campaign.acts.find((a) => a.slug === preSlug);
      return found ? `Act ${found.order}: ${found.short_title}` : preSlug;
    });
  }, [act, campaign]);

  const nextProblem = useMemo(() => {
    if (!act || act.problems.length === 0) return null;
    return act.problems.find((p) => p.status !== "solved") ?? act.problems[0];
  }, [act]);

  if (loading && !act) {
    return (
      <div className="cf-hub-scroll" aria-busy="true">
        <div className="cf-hub-container">
          <div className="cf-skeleton" style={{ width: 160, height: 18, marginBottom: 14 }} />
          <div className="cf-skeleton" style={{ width: "100%", height: 136, marginBottom: 20 }} />
          <div className="cf-skeleton" style={{ width: "100%", height: 320 }} />
        </div>
      </div>
    );
  }

  if (error || !act) {
    return (
      <div className="cf-hub-scroll">
        <div className="cf-error-state" role="alert">
          <h2>Act unavailable</h2>
          <p>{error ?? "Requested Act could not be found."}</p>
          <div style={{ display: "flex", gap: 8 }}>
            <button
              type="button"
              className="cf-btn cf-btn-primary"
              onClick={() => void loadAct(slug)}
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
    );
  }

  const remainingForBoss = Math.max(0, act.unlock_threshold - act.solved_count);
  const bossAccessible = act.boss.unlocked || freeRoam;

  return (
    <div className="cf-hub-scroll">
      <div className="cf-hub-container">
        <div className="cf-hub-top-link">
          <Link to="/" className="cf-back-link">
            <ArrowLeft size={14} strokeWidth={1.75} aria-hidden="true" />
            <span>Back to Campaign Schematic</span>
          </Link>
          <span className="mono cf-cell-muted">Sprint Day {act.sprint_day}</span>
        </div>

        <header className="cf-hub-header">
          <div className="cf-hub-header-main">
            <div className="cf-hub-title-row">
              <h1 className="cf-hub-title">
                Act {act.order}: {act.title}
              </h1>
              <span
                className="cf-mastery-badge"
                data-tier={act.mastery_tier}
              >
                {act.mastery_tier === "gold" && (
                  <Crown size={12} strokeWidth={1.75} aria-hidden="true" />
                )}
                <span>{formatMasteryLabel(act.mastery_tier)}</span>
              </span>
              {!act.unlocked && (
                <span className="cf-badge">
                  <Lock size={11} strokeWidth={1.75} aria-hidden="true" />
                  <span>Locked</span>
                </span>
              )}
            </div>

            <div className="cf-hub-progress-row">
              <span className="mono cf-hub-ratio">
                {act.solved_count}/{act.total_count} solved
              </span>
              <span className="cf-hub-sep" aria-hidden="true">·</span>
              <span className="cf-hub-threshold">
                Unlock threshold: {act.unlock_threshold}/{act.total_count}
              </span>
              {!act.unlocked && prereqTitles.length > 0 && (
                <>
                  <span className="cf-hub-sep" aria-hidden="true">·</span>
                  <span className="cf-hub-prereq">
                    Requires {prereqTitles.join(", ")} (or enable Free Roam)
                  </span>
                </>
              )}
            </div>

            <div className="cf-hub-pips" aria-label="Problem completion overview">
              {act.problems.map((prob) => (
                <button
                  key={prob.slug}
                  type="button"
                  className="cf-hub-pip"
                  data-status={prob.status}
                  onClick={() => navigate(`/problem/${prob.slug}`)}
                  title={`${prob.order}. ${prob.title} (${prob.difficulty}) — ${prob.status}`}
                  aria-label={`Open ${prob.title} (${prob.status})`}
                />
              ))}
            </div>
          </div>

          <div className="cf-boss-panel" data-state={act.boss.due ? "due" : act.boss.passed ? "gold" : bossAccessible ? "ready" : "locked"}>
            <div className="cf-boss-panel-head">
              <Crown size={15} strokeWidth={1.75} aria-hidden="true" />
              <strong>Boss Recall</strong>
            </div>
            <p className="cf-boss-panel-desc">
              {act.boss.due
                ? `Spaced-repetition review is due (+40 XP).`
                : act.boss.passed
                ? `Gold Mastery earned.${act.boss.next_review_at ? ` Next review ${act.boss.next_review_at}.` : ""}`
                : act.boss.stage1_passed
                ? "Stage 1 cleared. Cold Re-Solve is waiting."
                : bossAccessible
                ? "Pass 2/3 pattern quiz + 1 cold re-solve (+150 XP)."
                : `Solve ${remainingForBoss} more problem${remainingForBoss === 1 ? "" : "s"} to unlock Boss Recall.`}
            </p>
            <button
              type="button"
              className={
                act.boss.due || (bossAccessible && !act.boss.passed)
                  ? "cf-btn cf-btn-primary cf-btn-sm"
                  : "cf-btn cf-btn-secondary cf-btn-sm"
              }
              disabled={!bossAccessible}
              onClick={() => navigate(`/boss/${act.slug}`)}
            >
              {!bossAccessible ? (
                <>
                  <Lock size={13} strokeWidth={1.75} aria-hidden="true" />
                  <span>Locked</span>
                </>
              ) : act.boss.due ? (
                <>
                  <Clock size={13} strokeWidth={1.75} aria-hidden="true" />
                  <span>Start Review (+40 XP)</span>
                </>
              ) : act.boss.stage1_passed && !act.boss.passed ? (
                <>
                  <span>Resume Stage 2</span>
                  <ArrowRight size={13} strokeWidth={1.75} aria-hidden="true" />
                </>
              ) : act.boss.passed ? (
                <span>Practice Boss Recall</span>
              ) : (
                <>
                  <span>Enter Boss Arena</span>
                  <ArrowRight size={13} strokeWidth={1.75} aria-hidden="true" />
                </>
              )}
            </button>
          </div>
        </header>

        <div className="cf-hub-controls">
          <div className="cf-view-tabs" role="tablist" aria-label="Act sections">
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === "problems"}
              className="cf-view-tab"
              onClick={() => setActiveTab("problems")}
            >
              <ListChecks size={15} strokeWidth={1.75} aria-hidden="true" />
              <span>Problems</span>
              <span className="cf-tab-count mono">{act.total_count}</span>
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === "briefing"}
              className="cf-view-tab"
              onClick={() => setActiveTab("briefing")}
            >
              <BookOpen size={15} strokeWidth={1.75} aria-hidden="true" />
              <span>Pattern Briefing</span>
            </button>
          </div>

          {nextProblem && (
            <button
              type="button"
              className="cf-btn cf-btn-primary cf-btn-sm"
              onClick={() => navigate(`/problem/${nextProblem.slug}`)}
            >
              <span>
                {act.solved_count === 0
                  ? `Start: ${nextProblem.title}`
                  : act.solved_count < act.total_count
                  ? `Continue: ${nextProblem.title}`
                  : `Review: ${nextProblem.title}`}
              </span>
              <ArrowRight size={14} strokeWidth={1.75} aria-hidden="true" />
            </button>
          )}
        </div>

        {activeTab === "briefing" ? (
          <div className="cf-hub-sheet">
            <PatternBriefing briefing={act.briefing} />
          </div>
        ) : (
          <div className="cf-hub-sheet cf-hub-table-sheet">
            <div className="cf-table-scroll">
              <table className="cf-problem-table">
                <thead>
                  <tr>
                    <th style={{ width: 42 }}>Status</th>
                    <th style={{ width: 44 }}>#</th>
                    <th>Problem</th>
                    <th style={{ width: 100 }}>Difficulty</th>
                    <th style={{ width: 120 }}>Mastery</th>
                    <th style={{ width: 104, textAlign: "right" }}>Best Time</th>
                    <th style={{ width: 82, textAlign: "right" }}>XP</th>
                  </tr>
                </thead>
                <tbody>
                  {act.problems.map((row) => {
                    const diffTone = row.difficulty.toLowerCase();
                    return (
                      <tr
                        key={row.slug}
                        className="cf-problem-row"
                        onClick={() => navigate(`/problem/${row.slug}`)}
                      >
                        <td>
                          {row.status === "solved" ? (
                            <CheckCircle2
                              size={16}
                              strokeWidth={1.75}
                              className="cf-check-pass"
                              aria-label="Solved"
                            />
                          ) : row.status === "attempted" ? (
                            <CircleDot
                              size={16}
                              strokeWidth={1.75}
                              className="cf-check-attempted"
                              aria-label="Attempted"
                            />
                          ) : (
                            <Circle
                              size={16}
                              strokeWidth={1.75}
                              className="cf-check-idle"
                              aria-label="Unstarted"
                            />
                          )}
                        </td>
                        <td className="mono cf-cell-muted">{row.order}</td>
                        <td>
                          <div className="cf-prob-title-cell">
                            <Link
                              to={`/problem/${row.slug}`}
                              className="cf-prob-link"
                              onClick={(e) => e.stopPropagation()}
                            >
                              {row.title}
                            </Link>
                            {row.pattern_tags.length > 0 && (
                              <div className="cf-tag-row">
                                {row.pattern_tags.map((tag) => (
                                  <span key={tag} className="cf-pattern-tag">
                                    {tag}
                                  </span>
                                ))}
                              </div>
                            )}
                          </div>
                        </td>
                        <td>
                          <span className="cf-badge" data-tone={diffTone}>
                            {row.difficulty}
                          </span>
                        </td>
                        <td>
                          {row.clean_mastery ? (
                            <span className="cf-clean-inline">
                              <Award size={13} strokeWidth={1.75} aria-hidden="true" />
                              <span>Clean</span>
                            </span>
                          ) : row.status === "solved" ? (
                            <span className="cf-cell-muted">
                              {row.solution_peeked
                                ? "Solution peeked"
                                : row.hints_revealed > 0
                                ? `${row.hints_revealed} hint${row.hints_revealed > 1 ? "s" : ""}`
                                : "Solved"}
                            </span>
                          ) : (
                            <span className="cf-cell-muted">—</span>
                          )}
                        </td>
                        <td className="mono cf-cell-muted" style={{ textAlign: "right" }}>
                          {row.best_runtime_ms !== null
                            ? `${row.best_runtime_ms.toFixed(1)} ms`
                            : "—"}
                        </td>
                        <td className="mono" style={{ textAlign: "right" }}>
                          {row.xp_earned > 0 ? `+${row.xp_earned}` : "—"}
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
