import { useState } from "react";
import { AlertTriangle, Check, Copy } from "lucide-react";
import type { ActBriefing } from "../types/api";
import { MarkdownView } from "./MarkdownView";

interface PatternBriefingProps {
  briefing: ActBriefing;
  className?: string;
}

export function PatternBriefing({ briefing, className }: PatternBriefingProps) {
  const [copied, setCopied] = useState(false);

  const handleCopyTemplate = async () => {
    try {
      await navigator.clipboard.writeText(briefing.template);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1800);
    } catch {
      // Clipboard unavailable.
    }
  };

  return (
    <div className={["cf-briefing", className ?? ""].filter(Boolean).join(" ")}>
      <section className="cf-briefing-section">
        <h3 className="cf-section-heading">Mental Model</h3>
        <MarkdownView content={briefing.mental_model} />
      </section>

      {briefing.triggers.length > 0 && (
        <section className="cf-briefing-section">
          <h3 className="cf-section-heading">Trigger Signals</h3>
          <div className="cf-table-scroll">
            <table className="cf-data-table">
              <thead>
                <tr>
                  <th>When the problem says</th>
                  <th>Reach for</th>
                </tr>
              </thead>
              <tbody>
                {briefing.triggers.map((item, idx) => (
                  <tr key={idx}>
                    <td>{item.signal}</td>
                    <td className="cf-trigger-target">{item.reach_for}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      )}

      {briefing.template && (
        <section className="cf-briefing-section">
          <div className="cf-section-heading-row">
            <h3 className="cf-section-heading">Canonical Python Template</h3>
            <button
              type="button"
              className="cf-copy-btn"
              onClick={() => void handleCopyTemplate()}
            >
              {copied ? (
                <>
                  <Check size={13} strokeWidth={1.75} aria-hidden="true" />
                  <span>Copied</span>
                </>
              ) : (
                <>
                  <Copy size={13} strokeWidth={1.75} aria-hidden="true" />
                  <span>Copy Template</span>
                </>
              )}
            </button>
          </div>
          <div className="cf-code-sheet">
            <pre className="cf-md-pre">
              <code>{briefing.template}</code>
            </pre>
          </div>
        </section>
      )}

      {briefing.complexity_table.length > 0 && (
        <section className="cf-briefing-section">
          <h3 className="cf-section-heading">Complexity Cheat Sheet</h3>
          <div className="cf-table-scroll">
            <table className="cf-data-table">
              <thead>
                <tr>
                  <th>Operation</th>
                  <th>Time</th>
                  <th>Space</th>
                  <th>Notes</th>
                </tr>
              </thead>
              <tbody>
                {briefing.complexity_table.map((row, idx) => (
                  <tr key={idx}>
                    <td className="cf-cell-strong">{row.operation}</td>
                    <td className="mono">{row.time}</td>
                    <td className="mono">{row.space}</td>
                    <td className="cf-cell-muted">{row.note}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      )}

      {briefing.traps.length > 0 && (
        <section className="cf-briefing-section">
          <h3 className="cf-section-heading">Classic Traps</h3>
          <ul className="cf-trap-list">
            {briefing.traps.map((trap, idx) => (
              <li key={idx} className="cf-trap-item">
                <AlertTriangle
                  size={15}
                  strokeWidth={1.75}
                  className="cf-trap-icon"
                  aria-hidden="true"
                />
                <span>{trap}</span>
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
