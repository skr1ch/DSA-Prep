import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useState,
  type ReactNode,
} from "react";
import { api, ApiError } from "../api/client";
import type { CampaignState, SettingsPatchIn } from "../types/api";

interface CampaignContextValue {
  campaign: CampaignState | null;
  loading: boolean;
  error: string | null;
  savingSettings: boolean;
  refreshCampaign: () => Promise<void>;
  applyCampaign: (next: CampaignState) => void;
  updateSettings: (patch: SettingsPatchIn) => Promise<void>;
}

const CampaignContext = createContext<CampaignContextValue | null>(null);

export function CampaignProvider({ children }: { children: ReactNode }) {
  const [campaign, setCampaign] = useState<CampaignState | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);
  const [savingSettings, setSavingSettings] = useState<boolean>(false);

  const refreshCampaign = useCallback(async () => {
    setError(null);
    try {
      const data = await api.getCampaign();
      setCampaign(data);
    } catch (err) {
      const message =
        err instanceof ApiError
          ? err.detail
          : "Unable to load campaign state from the local server.";
      setError(message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void refreshCampaign();
  }, [refreshCampaign]);

  const applyCampaign = useCallback((next: CampaignState) => {
    setCampaign(next);
    setError(null);
    setLoading(false);
  }, []);

  const updateSettings = useCallback(async (patch: SettingsPatchIn) => {
    setSavingSettings(true);
    try {
      const updatedProfile = await api.updateSettings(patch);
      if (patch.free_roam !== undefined) {
        const refreshed = await api.getCampaign();
        setCampaign(refreshed);
      } else {
        setCampaign((prev) =>
          prev ? { ...prev, profile: updatedProfile } : prev
        );
      }
    } finally {
      setSavingSettings(false);
    }
  }, []);

  return (
    <CampaignContext.Provider
      value={{
        campaign,
        loading,
        error,
        savingSettings,
        refreshCampaign,
        applyCampaign,
        updateSettings,
      }}
    >
      {children}
    </CampaignContext.Provider>
  );
}

export function useCampaign(): CampaignContextValue {
  const ctx = useContext(CampaignContext);
  if (!ctx) {
    throw new Error("useCampaign must be used inside CampaignProvider");
  }
  return ctx;
}
