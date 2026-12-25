import { RefreshCw } from "lucide-react";
import { useCampaign } from "../context/CampaignContext";
import { SchematicTree } from "../components/SchematicTree";
import { SprintRail } from "../components/SprintRail";

export function CampaignPage() {
  const { campaign, loading, error, refreshCampaign } = useCampaign();

  if (loading && !campaign) {
    return (
      <div className="cf-campaign-layout" aria-busy="true" aria-label="Loading campaign">
        <div className="cf-schematic-pane" style={{ padding: 24, gap: 16 }}>
          <div className="cf-skeleton" style={{ width: 260, height: 28 }} />
          <div
            style={{
              display: "grid",
              gridTemplateColumns: "repeat(4, minmax(160px, 1fr))",
              gap: 18,
              marginTop: 12,
            }}
          >
            {Array.from({ length: 8 }).map((_, idx) => (
              <div key={idx} className="cf-skeleton" style={{ height: 92 }} />
            ))}
          </div>
        </div>
        <div className="cf-sprint-rail" style={{ padding: 16, gap: 14 }}>
          <div className="cf-skeleton" style={{ height: 112 }} />
          <div className="cf-skeleton" style={{ height: 84 }} />
          <div className="cf-skeleton" style={{ height: 220 }} />
        </div>
      </div>
    );
  }

  if (error && !campaign) {
    return (
      <div style={{ padding: 24, overflowY: "auto" }}>
        <div className="cf-error-state" role="alert">
          <h2>Campaign server unavailable</h2>
          <p>{error}</p>
          <button
            type="button"
            className="cf-btn cf-btn-primary"
            onClick={() => void refreshCampaign()}
          >
            <RefreshCw size={14} strokeWidth={1.75} aria-hidden="true" />
            <span>Retry Connection</span>
          </button>
        </div>
      </div>
    );
  }

  if (!campaign) {
    return null;
  }

  return (
    <div className="cf-campaign-layout">
      <SchematicTree campaign={campaign} />
      <SprintRail campaign={campaign} />
    </div>
  );
}
