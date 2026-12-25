import { useEffect, useState } from "react";
import { Navigate, Route, Routes } from "react-router-dom";
import { CampaignProvider } from "./context/CampaignContext";
import { TelemetryBar } from "./components/TelemetryBar";
import { SettingsPopover } from "./components/SettingsPopover";
import { QuickJumpModal } from "./components/QuickJumpModal";
import { CampaignPage } from "./pages/CampaignPage";
import { ForgeLessonPage } from "./pages/ForgeLessonPage";
import { ActHubPage } from "./pages/ActHubPage";
import { ProblemIdePage } from "./pages/ProblemIdePage";
import { BossArenaPage } from "./pages/BossArenaPage";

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
          <Route path="/forge/:slug" element={<ForgeLessonPage />} />
          <Route path="/act/:slug" element={<ActHubPage />} />
          <Route path="/problem/:slug" element={<ProblemIdePage />} />
          <Route path="/boss/:actSlug" element={<BossArenaPage />} />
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
