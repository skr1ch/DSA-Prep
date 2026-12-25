import { useEffect, useState } from "react";
import { Link, Navigate, Route, Routes, useParams } from "react-router-dom";
import { ArrowLeft } from "lucide-react";
import { CampaignProvider } from "./context/CampaignContext";
import { TelemetryBar } from "./components/TelemetryBar";
import { SettingsPopover } from "./components/SettingsPopover";
import { QuickJumpModal } from "./components/QuickJumpModal";
import { CampaignPage } from "./pages/CampaignPage";

interface RoutePlaceholderProps {
  section: string;
  paramKey: "slug" | "actSlug";
}

function RoutePlaceholder({ section, paramKey }: RoutePlaceholderProps) {
  const params = useParams();
  const identifier = params[paramKey] ?? "";

  return (
    <div style={{ padding: 24, overflowY: "auto" }}>
      <article className="cf-placeholder-page">
        <h1>{section}</h1>
        <p>
          Route target <code className="mono">{identifier}</code> is wired into the
          Codex Forge application router and telemetry shell. Workspace view will be
          mounted in this slot.
        </p>
        <Link to="/" className="cf-btn cf-btn-secondary" style={{ display: "inline-flex" }}>
          <ArrowLeft size={14} strokeWidth={1.75} aria-hidden="true" />
          <span>Back to Campaign Schematic</span>
        </Link>
      </article>
    </div>
  );
}

function AppShell() {
  const [settingsOpen, setSettingsOpen] = useState(false);
  const [quickJumpOpen, setQuickJumpOpen] = useState(false);

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
        event.preventDefault();
        setSettingsOpen(false);
        setQuickJumpOpen((prev) => !prev);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);

  return (
    <div className="cf-app-shell">
      <TelemetryBar
        settingsOpen={settingsOpen}
        onToggleSettings={() => {
          setQuickJumpOpen(false);
          setSettingsOpen((prev) => !prev);
        }}
        onOpenQuickJump={() => {
          setSettingsOpen(false);
          setQuickJumpOpen(true);
        }}
      />

      <main className="cf-main-viewport">
        <Routes>
          <Route path="/" element={<CampaignPage />} />
          <Route
            path="/forge/:slug"
            element={<RoutePlaceholder section="Python Forge Workspace" paramKey="slug" />}
          />
          <Route
            path="/act/:slug"
            element={<RoutePlaceholder section="Act Hub & Pattern Briefing" paramKey="slug" />}
          />
          <Route
            path="/problem/:slug"
            element={<RoutePlaceholder section="Problem IDE Workspace" paramKey="slug" />}
          />
          <Route
            path="/boss/:actSlug"
            element={<RoutePlaceholder section="Boss Recall Arena" paramKey="actSlug" />}
          />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>

      <SettingsPopover
        open={settingsOpen}
        onClose={() => setSettingsOpen(false)}
      />
      <QuickJumpModal
        open={quickJumpOpen}
        onClose={() => setQuickJumpOpen(false)}
      />
    </div>
  );
}

export function App() {
  return (
    <CampaignProvider>
      <AppShell />
    </CampaignProvider>
  );
}

export default App;
