import {
  useCallback,
  useEffect,
  useRef,
  useState,
  type ReactNode,
} from "react";

interface SplitPaneProps {
  left: ReactNode;
  right: ReactNode;
  initialLeftPct?: number;
  minLeftPct?: number;
  maxLeftPct?: number;
  storageKey?: string;
}

export function SplitPane({
  left,
  right,
  initialLeftPct = 44,
  minLeftPct = 28,
  maxLeftPct = 66,
  storageKey,
}: SplitPaneProps) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const [leftPct, setLeftPct] = useState<number>(() => {
    if (!storageKey) return initialLeftPct;
    try {
      const saved = window.localStorage.getItem(storageKey);
      if (saved) {
        const parsed = Number(saved);
        if (Number.isFinite(parsed) && parsed >= minLeftPct && parsed <= maxLeftPct) {
          return parsed;
        }
      }
    } catch {
      // Ignore storage access errors.
    }
    return initialLeftPct;
  });
  const [dragging, setDragging] = useState(false);

  const clampPct = useCallback(
    (pct: number) => Math.max(minLeftPct, Math.min(maxLeftPct, pct)),
    [minLeftPct, maxLeftPct]
  );

  useEffect(() => {
    if (!dragging) return;

    const handleMove = (event: MouseEvent) => {
      const rect = containerRef.current?.getBoundingClientRect();
      if (!rect || rect.width <= 0) return;
      const pct = ((event.clientX - rect.left) / rect.width) * 100;
      const clamped = clampPct(pct);
      setLeftPct(clamped);
    };

    const handleUp = () => {
      setDragging(false);
    };

    document.body.style.userSelect = "none";
    document.body.style.cursor = "col-resize";
    window.addEventListener("mousemove", handleMove);
    window.addEventListener("mouseup", handleUp);

    return () => {
      document.body.style.userSelect = "";
      document.body.style.cursor = "";
      window.removeEventListener("mousemove", handleMove);
      window.removeEventListener("mouseup", handleUp);
    };
  }, [dragging, clampPct]);

  useEffect(() => {
    if (!storageKey || dragging) return;
    try {
      window.localStorage.setItem(storageKey, String(Math.round(leftPct * 10) / 10));
    } catch {
      // Ignore storage write errors.
    }
  }, [storageKey, leftPct, dragging]);

  return (
    <div
      ref={containerRef}
      className="cf-split-h"
      data-dragging={dragging ? "true" : "false"}
    >
      <div className="cf-split-left" style={{ width: `${leftPct}%` }}>
        {left}
      </div>

      <div
        role="separator"
        aria-orientation="vertical"
        aria-label="Resize reading and editor panes"
        aria-valuemin={minLeftPct}
        aria-valuemax={maxLeftPct}
        aria-valuenow={Math.round(leftPct)}
        tabIndex={0}
        className="cf-split-divider-v"
        onMouseDown={(e) => {
          e.preventDefault();
          setDragging(true);
        }}
        onDoubleClick={() => setLeftPct(initialLeftPct)}
        onKeyDown={(e) => {
          if (e.key === "ArrowLeft") {
            e.preventDefault();
            setLeftPct((p) => clampPct(p - 2));
          } else if (e.key === "ArrowRight") {
            e.preventDefault();
            setLeftPct((p) => clampPct(p + 2));
          } else if (e.key === "Home") {
            e.preventDefault();
            setLeftPct(initialLeftPct);
          }
        }}
      >
        <span className="cf-split-grip-v" aria-hidden="true" />
      </div>

      <div className="cf-split-right">{right}</div>
    </div>
  );
}
