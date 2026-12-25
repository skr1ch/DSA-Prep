import {
  useCallback,
  useEffect,
  useMemo,
  useRef,
  useState,
  type MouseEvent as ReactMouseEvent,
} from "react";
import { useNavigate } from "react-router-dom";
import {
  Crown,
  Lock,
  Maximize2,
  Minus,
  Plus,
  RotateCcw,
} from "lucide-react";
import type { ActSummary, CampaignState, ProblemPip } from "../types/api";

interface SchematicTreeProps {
  campaign: CampaignState;
}

interface NodePosition {
  col: number;
  row: number;
}

interface PositionedNode {
  id: string;
  order: number;
  title: string;
  shortTitle: string;
  sprintDay: number;
  route: string;
  unlocked: boolean;
  solvedCount: number;
  totalCount: number;
  unlockThreshold: number;
  masteryTier: "none" | "bronze" | "silver" | "gold";
  bossPassed: boolean;
  bossDue: boolean;
  isFocus: boolean;
  pips: {
    key: string;
    title: string;
    status: "solved" | "attempted" | "unstarted";
  }[];
  x: number;
  y: number;
  col: number;
  row: number;
}

interface SchematicEdge {
  id: string;
  from: string;
  to: string;
  path: string;
  startX: number;
  startY: number;
  endX: number;
  endY: number;
  satisfied: boolean;
}

const NODE_W = 180;
const NODE_H = 92;
const COL_GAP = 42;
const ROW_GAP = 22;
const COL_STEP = NODE_W + COL_GAP;
const ROW_STEP = NODE_H + ROW_GAP;
const LEFT_MARGIN = 16;
const TOP_MARGIN = 58;
const TOP_BUS_Y = 38;

const TIER_LABELS = [
  "Foundation",
  "Core",
  "Linear",
  "Search & List",
  "Hierarchy",
  "Branching",
  "Graph & DP",
  "Capstone",
] as const;

const TOPOLOGY: Record<string, NodePosition> = {
  "python-forge": { col: 0, row: 1.5 },
  "arrays-hashing": { col: 1, row: 1.5 },
  "two-pointers": { col: 2, row: 1.0 },
  stack: { col: 2, row: 2.2 },
  "binary-search": { col: 3, row: 0.4 },
  "sliding-window": { col: 3, row: 1.5 },
  "linked-list": { col: 3, row: 2.6 },
  trees: { col: 4, row: 1.5 },
  tries: { col: 5, row: 0.3 },
  "heap-priority-queue": { col: 5, row: 1.4 },
  backtracking: { col: 5, row: 2.5 },
  greedy: { col: 6, row: 0 },
  intervals: { col: 6, row: 1 },
  graphs: { col: 6, row: 2 },
  "1d-dp": { col: 6, row: 3 },
  "advanced-graphs": { col: 7, row: 0 },
  "math-geometry": { col: 7, row: 1 },
  "2d-dp": { col: 7, row: 2 },
  "bit-manipulation": { col: 7, row: 3 },
};

const CANVAS_W = LEFT_MARGIN * 2 + 8 * NODE_W + 7 * COL_GAP;
const CANVAS_H = TOP_MARGIN + 4 * NODE_H + 3 * ROW_GAP + 24;

function buildOrthogonalPath(
  fromNode: PositionedNode,
  toNode: PositionedNode,
  inPortIndex: number,
  inPortTotal: number
): { path: string; startX: number; startY: number; endX: number; endY: number } {
  const startX = fromNode.x + NODE_W;
  const startY = fromNode.y + NODE_H / 2;
  const endX = toNode.x;

  // Spread multiple incoming ports evenly along the target node's left edge
  const endY =
    inPortTotal === 1
      ? toNode.y + NODE_H / 2
      : toNode.y + (NODE_H * (inPortIndex + 1)) / (inPortTotal + 1);

  // Overhead bus lane for multi-column skip edge (heap-priority-queue -> advanced-graphs)
  if (toNode.col - fromNode.col > 1) {
    const exitMidX = startX + Math.round(COL_GAP * 0.42);
    const entryMidX = endX - Math.round(COL_GAP * 0.56);
    const path = [
      `M ${startX} ${startY}`,
      `H ${exitMidX}`,
      `V ${TOP_BUS_Y}`,
      `H ${entryMidX}`,
      `V ${endY}`,
      `H ${endX}`,
    ].join(" ");
    return { path, startX, startY, endX, endY };
  }

  // Offset vertical bus slightly when two source groups share a column gutter
  let gutterRatio = 0.5;
  if (fromNode.id === "heap-priority-queue") gutterRatio = 0.42;
  if (fromNode.id === "backtracking") gutterRatio = 0.58;
  if (fromNode.id === "graphs") gutterRatio = 0.62;
  if (fromNode.id === "1d-dp") gutterRatio = 0.36;

  const midX = Math.round(startX + COL_GAP * gutterRatio);

  if (Math.abs(startY - endY) < 1) {
    return {
      path: `M ${startX} ${startY} H ${endX}`,
      startX,
      startY,
      endX,
      endY,
    };
  }

  const path = `M ${startX} ${startY} H ${midX} V ${endY} H ${endX}`;
  return { path, startX, startY, endX, endY };
}

export function SchematicTree({ campaign }: SchematicTreeProps) {
  const navigate = useNavigate();
  const viewportRef = useRef<HTMLDivElement | null>(null);
  const [hoveredId, setHoveredId] = useState<string | null>(null);
  const [fitScale, setFitScale] = useState<number>(0.85);
  const [zoomMode, setZoomMode] = useState<"auto" | "fit" | "manual">("auto");
  const [manualScale, setManualScale] = useState<number>(1);
  const [dragging, setDragging] = useState<boolean>(false);
  const dragOriginRef = useRef<{
    clientX: number;
    clientY: number;
    scrollLeft: number;
    scrollTop: number;
  } | null>(null);

  useEffect(() => {
    const el = viewportRef.current;
    if (!el) return;

    const updateFit = () => {
      const availW = Math.max(320, el.clientWidth - 48);
      const availH = Math.max(280, el.clientHeight - 48);
      const nextFit = Math.min(1, availW / CANVAS_W, availH / CANVAS_H);
      setFitScale(Number(Math.max(0.45, nextFit).toFixed(3)));
    };

    updateFit();
    const observer = new ResizeObserver(updateFit);
    observer.observe(el);
    return () => observer.disconnect();
  }, []);

  const scale = useMemo(() => {
    if (zoomMode === "fit") return fitScale;
    if (zoomMode === "manual") return manualScale;
    // Auto mode keeps text crisply readable on load while honoring wide screens
    return Number(Math.max(0.74, Math.min(1, fitScale)).toFixed(3));
  }, [zoomMode, fitScale, manualScale]);

  const handleZoomStep = useCallback(
    (delta: number) => {
      setZoomMode("manual");
      setManualScale((prev) => {
        const base = zoomMode === "manual" ? prev : scale;
        return Number(Math.min(1.25, Math.max(0.5, base + delta)).toFixed(2));
      });
    },
    [zoomMode, scale]
  );

  const handleMouseDown = (event: ReactMouseEvent<HTMLDivElement>) => {
    // Only drag-pan when clicking empty canvas background, not node buttons
    if ((event.target as HTMLElement).closest("button")) return;
    const el = viewportRef.current;
    if (!el) return;
    setDragging(true);
    dragOriginRef.current = {
      clientX: event.clientX,
      clientY: event.clientY,
      scrollLeft: el.scrollLeft,
      scrollTop: el.scrollTop,
    };
  };

  const handleMouseMove = (event: ReactMouseEvent<HTMLDivElement>) => {
    if (!dragging || !dragOriginRef.current || !viewportRef.current) return;
    const dx = event.clientX - dragOriginRef.current.clientX;
    const dy = event.clientY - dragOriginRef.current.clientY;
    viewportRef.current.scrollLeft = dragOriginRef.current.scrollLeft - dx;
    viewportRef.current.scrollTop = dragOriginRef.current.scrollTop - dy;
  };

  const stopDragging = () => {
    setDragging(false);
    dragOriginRef.current = null;
  };

  const focusActSlug = campaign.sprint.next_unit?.act_slug ?? null;

  const { nodes, edges, incomingByNode, outgoingByNode } = useMemo(() => {
    const nodeMap = new Map<string, PositionedNode>();

    // Act 0: Python Forge
    const firstUnsolvedForge =
      campaign.forge.lessons.find((l) => !l.completed) ??
      campaign.forge.lessons[0];
    const forgePos = TOPOLOGY["python-forge"];
    const forgeNode: PositionedNode = {
      id: "python-forge",
      order: 0,
      title: campaign.forge.title,
      shortTitle: "Python Forge",
      sprintDay: 1,
      route: firstUnsolvedForge ? `/forge/${firstUnsolvedForge.slug}` : "/",
      unlocked: true,
      solvedCount: campaign.forge.completed_count,
      totalCount: campaign.forge.total_count,
      unlockThreshold: campaign.forge.total_count,
      masteryTier: campaign.forge.mastered
        ? "gold"
        : campaign.forge.completed_count > 0
        ? "bronze"
        : "none",
      bossPassed: campaign.forge.mastered,
      bossDue: false,
      isFocus: focusActSlug === "python-forge",
      pips: campaign.forge.lessons.map((lesson) => ({
        key: lesson.slug,
        title: `${lesson.order}. ${lesson.title} (${
          lesson.completed ? "completed" : "unstarted"
        })`,
        status: lesson.completed ? "solved" : "unstarted",
      })),
      x: LEFT_MARGIN + forgePos.col * COL_STEP,
      y: TOP_MARGIN + forgePos.row * ROW_STEP,
      col: forgePos.col,
      row: forgePos.row,
    };
    nodeMap.set(forgeNode.id, forgeNode);

    // Acts 1-18
    const rawPrereqs = new Map<string, string[]>();
    rawPrereqs.set("python-forge", []);

    for (const act of campaign.acts as ActSummary[]) {
      const pos = TOPOLOGY[act.slug] ?? { col: 7, row: 0 };
      const node: PositionedNode = {
        id: act.slug,
        order: act.order,
        title: act.title,
        shortTitle: act.short_title,
        sprintDay: act.sprint_day,
        route: `/act/${act.slug}`,
        unlocked: act.unlocked,
        solvedCount: act.solved_count,
        totalCount: act.total_count,
        unlockThreshold: act.unlock_threshold,
        masteryTier: act.mastery_tier,
        bossPassed: act.boss_passed,
        bossDue: act.boss_due,
        isFocus: focusActSlug === act.slug,
        pips: act.pips.map((pip: ProblemPip) => ({
          key: pip.slug,
          title: `${pip.title} [${pip.difficulty}] — ${pip.status}`,
          status: pip.status,
        })),
        x: LEFT_MARGIN + pos.col * COL_STEP,
        y: TOP_MARGIN + pos.row * ROW_STEP,
        col: pos.col,
        row: pos.row,
      };
      nodeMap.set(node.id, node);

      const prereqs =
        act.prerequisites.length > 0 ? act.prerequisites : ["python-forge"];
      rawPrereqs.set(act.slug, prereqs);
    }

    const incomingMap = new Map<string, Set<string>>();
    const outgoingMap = new Map<string, Set<string>>();
    for (const id of nodeMap.keys()) {
      incomingMap.set(id, new Set());
      outgoingMap.set(id, new Set());
    }

    const edgeList: SchematicEdge[] = [];
    for (const [targetId, prereqs] of rawPrereqs.entries()) {
      const toNode = nodeMap.get(targetId);
      if (!toNode || prereqs.length === 0) continue;

      // Sort incoming prerequisites top-to-bottom so ports never cross
      const sortedPrereqs = [...prereqs].sort((a, b) => {
        const na = nodeMap.get(a);
        const nb = nodeMap.get(b);
        return (na?.row ?? 0) - (nb?.row ?? 0);
      });

      sortedPrereqs.forEach((sourceId, idx) => {
        const fromNode = nodeMap.get(sourceId);
        if (!fromNode) return;

        incomingMap.get(targetId)?.add(sourceId);
        outgoingMap.get(sourceId)?.add(targetId);

        const geom = buildOrthogonalPath(
          fromNode,
          toNode,
          idx,
          sortedPrereqs.length
        );
        const satisfied =
          sourceId === "python-forge"
            ? campaign.forge.mastered
            : fromNode.solvedCount >= fromNode.unlockThreshold;

        edgeList.push({
          id: `${sourceId}->${targetId}`,
          from: sourceId,
          to: targetId,
          ...geom,
          satisfied,
        });
      });
    }

    return {
      nodes: Array.from(nodeMap.values()),
      edges: edgeList,
      incomingByNode: incomingMap,
      outgoingByNode: outgoingMap,
    };
  }, [campaign, focusActSlug]);

  const activeIncoming = hoveredId ? incomingByNode.get(hoveredId) : undefined;
  const activeOutgoing = hoveredId ? outgoingByNode.get(hoveredId) : undefined;

  return (
    <section className="cf-schematic-pane" aria-label="Campaign Skill Tree">
      <div className="cf-schematic-topbar">
        <div className="cf-schematic-heading-group">
          <h1 className="cf-schematic-title">Campaign Schematic</h1>
          <span className="cf-schematic-subtitle tabular-nums">
            {campaign.summary.completed_units}/{campaign.summary.total_units} units ·{" "}
            {campaign.acts.filter((a) => a.unlocked).length + 1}/19 unlocked
          </span>
        </div>

        <div className="cf-schematic-controls">
          <div className="cf-schematic-legend" aria-label="Progress legend">
            <span className="cf-legend-item">
              <span
                className="cf-legend-swatch"
                style={{ backgroundColor: "var(--cf-green)" }}
              />
              <span>Solved</span>
            </span>
            <span className="cf-legend-item">
              <span
                className="cf-legend-swatch"
                style={{ backgroundColor: "var(--cf-ochre)" }}
              />
              <span>Attempted</span>
            </span>
            <span className="cf-legend-item">
              <span
                className="cf-legend-swatch"
                style={{ backgroundColor: "var(--cf-border-subtle)" }}
              />
              <span>Unstarted</span>
            </span>
            <span className="cf-legend-item">
              <Crown
                size={12}
                strokeWidth={1.75}
                style={{ color: "var(--cf-ochre)" }}
                aria-hidden="true"
              />
              <span>Boss Cleared</span>
            </span>
          </div>

          <div className="cf-zoom-group" role="group" aria-label="Schematic zoom">
            <button
              type="button"
              className="cf-zoom-btn"
              aria-label="Zoom out"
              onClick={() => handleZoomStep(-0.1)}
            >
              <Minus size={13} strokeWidth={1.75} aria-hidden="true" />
            </button>
            <button
              type="button"
              className="cf-zoom-btn tabular-nums"
              aria-pressed={zoomMode === "fit"}
              onClick={() => setZoomMode("fit")}
              title="Fit entire schematic in viewport"
            >
              <Maximize2 size={12} strokeWidth={1.75} style={{ marginRight: 4 }} aria-hidden="true" />
              Fit
            </button>
            <button
              type="button"
              className="cf-zoom-btn tabular-nums"
              aria-pressed={zoomMode === "manual" && manualScale === 1}
              onClick={() => {
                setZoomMode("manual");
                setManualScale(1);
              }}
              title="Reset to 100% scale"
            >
              {Math.round(scale * 100)}%
            </button>
            <button
              type="button"
              className="cf-zoom-btn"
              aria-label="Zoom in"
              onClick={() => handleZoomStep(0.1)}
            >
              <Plus size={13} strokeWidth={1.75} aria-hidden="true" />
            </button>
          </div>
        </div>
      </div>

      <div
        ref={viewportRef}
        className="cf-schematic-viewport"
        data-dragging={dragging ? "true" : "false"}
        onMouseDown={handleMouseDown}
        onMouseMove={handleMouseMove}
        onMouseUp={stopDragging}
        onMouseLeave={stopDragging}
      >
        <div
          style={{
            width: Math.ceil(CANVAS_W * scale),
            height: Math.ceil(CANVAS_H * scale),
            position: "relative",
          }}
        >
          <div
            className="cf-schematic-stage"
            style={{
              width: CANVAS_W,
              height: CANVAS_H,
              transform: `scale(${scale})`,
            }}
          >
            {/* Tier column headers */}
            {TIER_LABELS.map((label, colIdx) => (
              <div
                key={label}
                className="cf-tier-header"
                style={{
                  left: LEFT_MARGIN + colIdx * COL_STEP,
                  width: NODE_W,
                }}
              >
                {label}
              </div>
            ))}

            {/* Orthogonal SVG bus lines */}
            <svg
              className="cf-schematic-svg"
              width={CANVAS_W}
              height={CANVAS_H}
              viewBox={`0 0 ${CANVAS_W} ${CANVAS_H}`}
              aria-hidden="true"
            >
              {edges.map((edge) => {
                const isIncoming = hoveredId !== null && edge.to === hoveredId;
                const isOutgoing = hoveredId !== null && edge.from === hoveredId;
                const isHighlighted = isIncoming || isOutgoing;
                const isDimmed = hoveredId !== null && !isHighlighted;

                let stroke = edge.satisfied ? "#8A8F99" : "#C9C5BA";
                let strokeWidth = edge.satisfied ? 1.5 : 1.25;
                if (isIncoming) {
                  stroke = "#1D4ED8";
                  strokeWidth = 2.25;
                } else if (isOutgoing) {
                  stroke = "#B45309";
                  strokeWidth = 2.25;
                }

                return (
                  <g
                    key={edge.id}
                    opacity={isDimmed ? 0.25 : 1}
                    style={{ transition: "opacity 150ms cubic-bezier(0.16, 1, 0.3, 1)" }}
                  >
                    <path
                      d={edge.path}
                      fill="none"
                      stroke={stroke}
                      strokeWidth={strokeWidth}
                      strokeDasharray={edge.satisfied || isHighlighted ? undefined : "4 3"}
                      strokeLinejoin="miter"
                      strokeLinecap="square"
                    />
                    {/* Source solder point */}
                    <circle
                      cx={edge.startX}
                      cy={edge.startY}
                      r={isHighlighted ? 3 : 2.25}
                      fill={isHighlighted ? stroke : "#FCFBF8"}
                      stroke={stroke}
                      strokeWidth={1.25}
                    />
                    {/* Target directional terminal arrowhead */}
                    <polygon
                      points={`${edge.endX},${edge.endY} ${edge.endX - 6},${edge.endY - 3.2} ${edge.endX - 6},${edge.endY + 3.2}`}
                      fill={stroke}
                    />
                  </g>
                );
              })}
            </svg>

            {/* Interactive Act Sheet Nodes */}
            {nodes.map((node) => {
              const isRelatedIncoming = activeIncoming?.has(node.id) ?? false;
              const isRelatedOutgoing = activeOutgoing?.has(node.id) ?? false;
              const isSelf = hoveredId === node.id;
              const isDimmed =
                hoveredId !== null &&
                !isSelf &&
                !isRelatedIncoming &&
                !isRelatedOutgoing;

              const relatedAttr = isRelatedIncoming
                ? "incoming"
                : isRelatedOutgoing
                ? "outgoing"
                : undefined;

              const footnoteText = !node.unlocked
                ? node.order === 1
                  ? "Finish Python Forge"
                  : `Need prereq ≥ 60%`
                : node.order === 0
                ? node.bossPassed
                  ? "Forge mastered"
                  : `${node.totalCount - node.solvedCount} lessons left`
                : node.bossPassed
                ? "Boss cleared"
                : node.solvedCount >= node.unlockThreshold
                ? "Boss ready"
                : `${node.unlockThreshold - node.solvedCount} to unlock next`;

              return (
                <button
                  key={node.id}
                  type="button"
                  className="cf-node-card"
                  style={{
                    left: node.x,
                    top: node.y,
                    width: NODE_W,
                    height: NODE_H,
                  }}
                  data-locked={!node.unlocked ? "true" : "false"}
                  data-focus={node.isFocus ? "true" : "false"}
                  data-mastery={node.masteryTier}
                  data-related={relatedAttr}
                  data-dimmed={isDimmed ? "true" : "false"}
                  onMouseEnter={() => setHoveredId(node.id)}
                  onMouseLeave={() => setHoveredId((prev) => (prev === node.id ? null : prev))}
                  onFocus={() => setHoveredId(node.id)}
                  onBlur={() => setHoveredId((prev) => (prev === node.id ? null : prev))}
                  onClick={() => navigate(node.route)}
                  aria-label={`Act ${node.order}: ${node.title}, ${node.solvedCount} of ${node.totalCount} solved${
                    !node.unlocked ? ", locked" : ""
                  }${node.bossPassed ? ", boss cleared" : ""}`}
                >
                  <div>
                    <div className="cf-node-head">
                      <span className="cf-node-code tabular-nums">
                        ACT {node.order} · D{node.sprintDay}
                      </span>
                      <span className="cf-node-badges">
                        {node.bossDue && (
                          <span className="cf-node-due-tag" title="Boss Recall review due">
                            <RotateCcw size={9} strokeWidth={2} aria-hidden="true" />
                            <span>Due</span>
                          </span>
                        )}
                        {!node.unlocked ? (
                          <Lock
                            size={12}
                            strokeWidth={1.75}
                            style={{ color: "var(--cf-ink-subtle)" }}
                            aria-hidden="true"
                          />
                        ) : node.bossPassed ? (
                          <Crown
                            size={13}
                            strokeWidth={1.75}
                            style={{ color: "var(--cf-ochre)" }}
                            aria-hidden="true"
                          />
                        ) : null}
                      </span>
                    </div>

                    <div className="cf-node-title-row">
                      <span className="cf-node-title" title={node.title}>
                        {node.shortTitle}
                      </span>
                      <span className="cf-node-ratio tabular-nums">
                        {node.solvedCount}/{node.totalCount}
                      </span>
                    </div>
                  </div>

                  <div>
                    <div className="cf-node-pips" aria-hidden="true">
                      {node.pips.map((pip) => (
                        <span
                          key={pip.key}
                          className="cf-pip"
                          data-status={pip.status}
                          title={pip.title}
                        />
                      ))}
                    </div>

                    <div className="cf-node-footnote">
                      <span>{footnoteText}</span>
                      {node.isFocus && (
                        <span
                          className="mono"
                          style={{
                            color: "var(--cf-cobalt)",
                            fontWeight: 600,
                          }}
                        >
                          ACTIVE
                        </span>
                      )}
                    </div>
                  </div>
                </button>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
}
