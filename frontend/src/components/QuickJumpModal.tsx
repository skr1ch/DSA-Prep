import { useEffect, useMemo, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  CheckCircle2,
  Circle,
  CircleDot,
  Code2,
  Crown,
  Layers,
  Lock,
  Search,
  X,
} from "lucide-react";
import { useCampaign } from "../context/CampaignContext";

interface QuickJumpModalProps {
  open: boolean;
  onClose: () => void;
}

type JumpCategory = "all" | "problem" | "act" | "forge" | "boss";

interface JumpItem {
  id: string;
  category: Exclude<JumpCategory, "all">;
  title: string;
  subtitle: string;
  route: string;
  badge: string;
  badgeTone: "easy" | "medium" | "hard" | "forge" | "cobalt" | "neutral";
  status: "solved" | "attempted" | "unstarted" | "locked";
  searchText: string;
}

function fuzzyScore(query: string, target: string): number {
  const q = query.trim().toLowerCase();
  if (!q) return 1;
  const text = target.toLowerCase();

  const exactIdx = text.indexOf(q);
  if (exactIdx !== -1) {
    return 1000 - exactIdx * 2 - (text.length - q.length) * 0.1;
  }

  // Token match + ordered subsequence fallback
  let ti = 0;
  let score = 0;
  let streak = 0;
  for (let qi = 0; qi < q.length; qi++) {
    const ch = q[qi];
    if (ch === " ") continue;
    const found = text.indexOf(ch, ti);
    if (found === -1) return -1;
    if (found === ti) {
      streak += 1;
      score += 12 + streak * 4;
    } else {
      streak = 0;
      score += 4;
    }
    ti = found + 1;
  }
  return score;
}

export function QuickJumpModal({ open, onClose }: QuickJumpModalProps) {
  const { campaign } = useCampaign();
  const navigate = useNavigate();
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState<JumpCategory>("all");
  const [activeIndex, setActiveIndex] = useState(0);

  const items = useMemo<JumpItem[]>(() => {
    if (!campaign) return [];
    const list: JumpItem[] = [];

    for (const lesson of campaign.forge.lessons) {
      list.push({
        id: `forge:${lesson.slug}`,
        category: "forge",
        title: `${lesson.order}. ${lesson.title}`,
        subtitle: "Act 0 · Python Forge",
        route: `/forge/${lesson.slug}`,
        badge: "Forge",
        badgeTone: "forge",
        status: lesson.completed ? "solved" : "unstarted",
        searchText: `forge act 0 ${lesson.order} ${lesson.title} ${lesson.slug} ${lesson.summary}`,
      });
    }

    for (const act of campaign.acts) {
      list.push({
        id: `act:${act.slug}`,
        category: "act",
        title: `Act ${act.order}: ${act.title}`,
        subtitle: `${act.solved_count}/${act.total_count} solved · Day ${act.sprint_day}`,
        route: `/act/${act.slug}`,
        badge: act.boss_passed ? "Crown" : `Day ${act.sprint_day}`,
        badgeTone: act.boss_passed ? "medium" : "neutral",
        status: !act.unlocked
          ? "locked"
          : act.solved_count === act.total_count && act.total_count > 0
          ? "solved"
          : act.solved_count > 0
          ? "attempted"
          : "unstarted",
        searchText: `act ${act.order} ${act.title} ${act.short_title} ${act.slug} day ${act.sprint_day}`,
      });

      if (act.boss_unlocked) {
        list.push({
          id: `boss:${act.slug}`,
          category: "boss",
          title: `Boss Recall · ${act.title}`,
          subtitle: act.boss_due
            ? "Spaced-repetition review due"
            : act.boss_passed
            ? "Cleared — Practice recall"
            : "Stage 1 Quiz + Stage 2 Cold Solve",
          route: `/boss/${act.slug}`,
          badge: act.boss_due ? "Due" : "Boss",
          badgeTone: act.boss_due ? "medium" : "cobalt",
          status: act.boss_passed ? "solved" : "unstarted",
          searchText: `boss recall ${act.order} ${act.title} ${act.slug}`,
        });
      }

      for (const pip of act.pips) {
        const tone =
          pip.difficulty === "Easy"
            ? "easy"
            : pip.difficulty === "Medium"
            ? "medium"
            : "hard";
        list.push({
          id: `problem:${pip.slug}`,
          category: "problem",
          title: pip.title,
          subtitle: `Act ${act.order} · ${act.short_title}`,
          route: `/problem/${pip.slug}`,
          badge: pip.difficulty,
          badgeTone: tone,
          status: !act.unlocked && pip.status === "unstarted" ? "locked" : pip.status,
          searchText: `${pip.title} ${pip.slug} ${act.title} ${act.short_title} ${pip.difficulty}`,
        });
      }
    }

    return list;
  }, [campaign]);

  const filtered = useMemo(() => {
    const scored: { item: JumpItem; score: number }[] = [];
    for (const item of items) {
      if (category !== "all" && item.category !== category) continue;
      const score = fuzzyScore(query, item.searchText);
      if (score > 0) {
        scored.push({ item, score });
      }
    }
    if (query.trim()) {
      scored.sort((a, b) => b.score - a.score);
    }
    return scored.slice(0, 60).map((entry) => entry.item);
  }, [items, category, query]);

  useEffect(() => {
    if (open) {
      setQuery("");
      setCategory("all");
      setActiveIndex(0);
      window.setTimeout(() => inputRef.current?.focus(), 0);
    }
  }, [open]);

  useEffect(() => {
    setActiveIndex(0);
  }, [query, category]);

  useEffect(() => {
    if (!open) return;

    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        event.preventDefault();
        onClose();
      } else if (event.key === "ArrowDown") {
        event.preventDefault();
        setActiveIndex((prev) =>
          filtered.length === 0 ? 0 : (prev + 1) % filtered.length
        );
      } else if (event.key === "ArrowUp") {
        event.preventDefault();
        setActiveIndex((prev) =>
          filtered.length === 0
            ? 0
            : (prev - 1 + filtered.length) % filtered.length
        );
      } else if (event.key === "Enter" && filtered[activeIndex]) {
        event.preventDefault();
        navigate(filtered[activeIndex].route);
        onClose();
      }
    };

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [open, filtered, activeIndex, navigate, onClose]);

  if (!open) return null;

  const renderStatusIcon = (item: JumpItem) => {
    if (item.category === "boss") {
      return (
        <Crown
          size={15}
          strokeWidth={1.75}
          style={{
            color: item.status === "solved" ? "var(--cf-ochre)" : "var(--cf-cobalt)",
            flexShrink: 0,
          }}
          aria-hidden="true"
        />
      );
    }
    if (item.category === "act") {
      return (
        <Layers
          size={15}
          strokeWidth={1.75}
          style={{
            color: item.status === "locked" ? "var(--cf-ink-subtle)" : "var(--cf-cobalt)",
            flexShrink: 0,
          }}
          aria-hidden="true"
        />
      );
    }
    if (item.status === "solved") {
      return (
        <CheckCircle2
          size={15}
          strokeWidth={1.75}
          style={{ color: "var(--cf-green)", flexShrink: 0 }}
          aria-hidden="true"
        />
      );
    }
    if (item.status === "attempted") {
      return (
        <CircleDot
          size={15}
          strokeWidth={1.75}
          style={{ color: "var(--cf-ochre)", flexShrink: 0 }}
          aria-hidden="true"
        />
      );
    }
    if (item.status === "locked") {
      return (
        <Lock
          size={14}
          strokeWidth={1.75}
          style={{ color: "var(--cf-ink-subtle)", flexShrink: 0 }}
          aria-hidden="true"
        />
      );
    }
    if (item.category === "forge") {
      return (
        <Code2
          size={15}
          strokeWidth={1.75}
          style={{ color: "var(--cf-cobalt)", flexShrink: 0 }}
          aria-hidden="true"
        />
      );
    }
    return (
      <Circle
        size={14}
        strokeWidth={1.75}
        style={{ color: "var(--cf-border-strong)", flexShrink: 0 }}
        aria-hidden="true"
      />
    );
  };

  const tabs: { id: JumpCategory; label: string }[] = [
    { id: "all", label: "All" },
    { id: "problem", label: "Problems" },
    { id: "act", label: "Acts" },
    { id: "forge", label: "Forge" },
    { id: "boss", label: "Boss" },
  ];

  return (
    <div
      className="cf-modal-overlay"
      onClick={onClose}
      role="presentation"
    >
      <div
        className="cf-quickjump-dialog"
        role="dialog"
        aria-modal="true"
        aria-label="Quick Jump"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="cf-quickjump-search-row">
          <Search
            size={16}
            strokeWidth={1.75}
            style={{ color: "var(--cf-ink-secondary)", flexShrink: 0 }}
            aria-hidden="true"
          />
          <input
            ref={inputRef}
            type="text"
            className="cf-quickjump-input"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Jump to problem, Act, Python Forge lesson, or Boss Recall..."
            aria-label="Search curriculum"
          />
          <button
            type="button"
            className="cf-header-btn cf-header-icon-btn"
            aria-label="Close quick jump"
            onClick={onClose}
          >
            <X size={15} strokeWidth={1.75} aria-hidden="true" />
          </button>
        </div>

        <div className="cf-quickjump-tabs" role="tablist" aria-label="Filter results">
          {tabs.map((tab) => (
            <button
              key={tab.id}
              type="button"
              role="tab"
              aria-selected={category === tab.id}
              className="cf-tab-pill"
              onClick={() => setCategory(tab.id)}
            >
              {tab.label}
            </button>
          ))}
        </div>

        <ul className="cf-quickjump-list" role="listbox" aria-label="Matching items">
          {filtered.length === 0 ? (
            <li style={{ padding: "24px 16px", textAlign: "center", color: "var(--cf-ink-secondary)", fontSize: "var(--cf-text-sm)" }}>
              No curriculum entries match "{query}". Try a problem slug, Act name, or difficulty.
            </li>
          ) : (
            filtered.map((item, index) => (
              <li key={item.id} role="option" aria-selected={index === activeIndex}>
                <button
                  type="button"
                  className="cf-quickjump-item"
                  data-active={index === activeIndex ? "true" : "false"}
                  onMouseEnter={() => setActiveIndex(index)}
                  onClick={() => {
                    navigate(item.route);
                    onClose();
                  }}
                >
                  <span className="cf-quickjump-item-main">
                    {renderStatusIcon(item)}
                    <span className="cf-quickjump-item-title">{item.title}</span>
                  </span>
                  <span className="cf-quickjump-item-meta">
                    <span className="cf-quickjump-item-sub">{item.subtitle}</span>
                    <span className="cf-badge" data-tone={item.badgeTone}>
                      {item.badge}
                    </span>
                  </span>
                </button>
              </li>
            ))
          )}
        </ul>

        <div className="cf-quickjump-footer">
          <span>
            <kbd className="cf-kbd">Up</kbd> / <kbd className="cf-kbd">Down</kbd> move ·{" "}
            <kbd className="cf-kbd">Enter</kbd> open · <kbd className="cf-kbd">Esc</kbd> close
          </span>
          <span className="mono tabular-nums">{filtered.length} shown</span>
        </div>
      </div>
    </div>
  );
}
