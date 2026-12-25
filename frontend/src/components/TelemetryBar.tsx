import { useMemo } from "react";
import { Link, useLocation } from "react-router-dom";
import {
  ChevronRight,
  DraftingCompass,
  Flame,
  Lock,
  Search,
  SlidersHorizontal,
  Unlock,
} from "lucide-react";
import { useCampaign } from "../context/CampaignContext";

interface TelemetryBarProps {
  settingsOpen: boolean;
  onToggleSettings: () => void;
  onOpenQuickJump: () => void;
}

interface Crumb {
  label: string;
  to?: string;
}

export function TelemetryBar({
  settingsOpen,
  onToggleSettings,
  onOpenQuickJump,
}: TelemetryBarProps) {
  const { campaign, savingSettings, updateSettings } = useCampaign();
  const location = useLocation();

  const crumbs = useMemo<Crumb[]>(() => {
    const pathname = location.pathname;
    if (pathname === "/" || !campaign) {
      return [];
    }

    const parts = pathname.split("/").filter(Boolean);
    if (parts[0] === "forge" && parts[1]) {
      const lesson = campaign.forge.lessons.find((l) => l.slug === parts[1]);
      return [
        { label: "Python Forge", to: "/" },
        { label: lesson ? `${lesson.order}. ${lesson.title}` : parts[1] },
      ];
    }

    if (parts[0] === "act" && parts[1]) {
      const act = campaign.acts.find((a) => a.slug === parts[1]);
      return [
        { label: act ? `Act ${act.order} · ${act.title}` : parts[1] },
      ];
    }

    if (parts[0] === "problem" && parts[1]) {
      for (const act of campaign.acts) {
        const pip = act.pips.find((p) => p.slug === parts[1]);
        if (pip) {
          return [
            { label: `Act ${act.order} · ${act.short_title}`, to: `/act/${act.slug}` },
            { label: pip.title },
          ];
        }
      }
      return [{ label: parts[1] }];
    }

    if (parts[0] === "boss" && parts[1]) {
      const act = campaign.acts.find((a) => a.slug === parts[1]);
      return [
        {
          label: act ? `Act ${act.order} · ${act.short_title}` : parts[1],
          to: act ? `/act/${act.slug}` : "/",
        },
        { label: "Boss Recall" },
      ];
    }

    return [];
  }, [location.pathname, campaign]);

  const profile = campaign?.profile;
  const sprint = campaign?.sprint;

  const handleToggleFreeRoam = () => {
    if (!profile || savingSettings) return;
    void updateSettings({ free_roam: !profile.free_roam });
  };

  return (
    <header className="cf-header">
      <div className="cf-header-left">
        <Link to="/" className="cf-wordmark" aria-label="Codex Forge Campaign Map">
          <DraftingCompass
            size={18}
            strokeWidth={1.75}
            className="cf-wordmark-icon"
            aria-hidden="true"
          />
          <span>Codex Forge</span>
        </Link>

        {crumbs.length > 0 && (
          <nav className="cf-breadcrumb" aria-label="Breadcrumb">
            {crumbs.map((crumb, idx) => {
              const isLast = idx === crumbs.length - 1;
              return (
                <span
                  key={`${crumb.label}-${idx}`}
                  style={{ display: "inline-flex", alignItems: "center", gap: 6, minWidth: 0 }}
                >
                  <ChevronRight
                    size={14}
                    strokeWidth={1.75}
                    className="cf-breadcrumb-sep"
                    aria-hidden="true"
                  />
                  {!isLast && crumb.to ? (
                    <Link to={crumb.to} className="cf-breadcrumb-link">
                      {crumb.label}
                    </Link>
                  ) : (
                    <span className="cf-breadcrumb-current">{crumb.label}</span>
                  )}
                </span>
              );
            })}
          </nav>
        )}
      </div>

      <div className="cf-header-right">
        {profile && sprint && (
          <div className="cf-telemetry-group">
            <div
              className="cf-xp-meter"
              title={`Level ${profile.level} — ${profile.rank} (${profile.xp} XP, next level at ${profile.xp_next_level} XP)`}
            >
              <span className="cf-xp-level tabular-nums">Lv. {profile.level}</span>
              <div className="cf-xp-bar-track" aria-hidden="true">
                <div
                  className="cf-xp-bar-fill"
                  style={{ width: `${Math.max(4, Math.min(100, profile.progress_pct))}%` }}
                />
              </div>
              <span className="cf-xp-value tabular-nums">{profile.xp} XP</span>
            </div>

            <div
              className="cf-quota-pill tabular-nums"
              data-pace={sprint.pace}
              data-overtime={sprint.is_overtime ? "true" : "false"}
              title={
                sprint.is_overtime
                  ? `Sprint overtime on Day ${sprint.day_number}. ${sprint.remaining_units} units remaining.`
                  : `Day ${sprint.day_number} of ${sprint.total_days}. Today: ${sprint.today_completed}/${sprint.daily_quota} units.`
              }
            >
              <span>
                {sprint.is_overtime
                  ? `Overtime · Day ${sprint.day_number}`
                  : `Day ${sprint.day_number}/${sprint.total_days}`}
              </span>
              <span className="cf-quota-sep" aria-hidden="true">
                /
              </span>
              <span>
                {sprint.today_completed}/{sprint.daily_quota} today
              </span>
            </div>

            <div
              className="cf-streak-pill tabular-nums"
              data-active={profile.streak_days > 0 ? "true" : "false"}
              title={`${profile.streak_days}-day active streak`}
            >
              <Flame
                size={14}
                strokeWidth={1.75}
                className="cf-streak-icon"
                aria-hidden="true"
              />
              <span>{profile.streak_days}d</span>
            </div>
          </div>
        )}

        <div className="cf-divider-v" aria-hidden="true" />

        <button
          type="button"
          className="cf-header-btn"
          aria-pressed={profile?.free_roam ?? false}
          disabled={!profile || savingSettings}
          onClick={handleToggleFreeRoam}
          title="Toggle Free Roam to access any Act or Boss Recall without prerequisite locks"
        >
          {profile?.free_roam ? (
            <Unlock size={14} strokeWidth={1.75} aria-hidden="true" />
          ) : (
            <Lock size={14} strokeWidth={1.75} aria-hidden="true" />
          )}
          <span>Free Roam</span>
        </button>

        <button
          type="button"
          className="cf-header-btn"
          onClick={onOpenQuickJump}
          title="Quick Jump across lessons, acts, and problems"
        >
          <Search size={14} strokeWidth={1.75} aria-hidden="true" />
          <span>Jump</span>
          <kbd className="cf-kbd">Ctrl+K</kbd>
        </button>

        <button
          type="button"
          className="cf-header-btn cf-header-icon-btn"
          aria-label="Open workspace settings"
          aria-expanded={settingsOpen}
          aria-controls="cf-settings-popover"
          onClick={onToggleSettings}
          title="Workspace Settings"
        >
          <SlidersHorizontal size={15} strokeWidth={1.75} aria-hidden="true" />
        </button>
      </div>
    </header>
  );
}
