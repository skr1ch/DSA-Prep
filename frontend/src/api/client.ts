import type {
  ActDetail,
  BossCodeSubmitResponse,
  BossQuizGradeResponse,
  BossRetryStage2Response,
  BossSession,
  CampaignState,
  DraftSaveResponse,
  ForgeLessonDetail,
  ForgeLessonSummary,
  HealthResponse,
  HintRevealResponse,
  NotesSaveResponse,
  ProblemDetail,
  Profile,
  RunResponse,
  SettingsPatchIn,
  SolutionRevealResponse,
  SprintResponse,
} from "../types/api";

export class ApiError extends Error {
  readonly status: number;
  readonly detail: string;

  constructor(status: number, detail: string) {
    super(detail);
    this.name = "ApiError";
    this.status = status;
    this.detail = detail;
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const headers = new Headers(init?.headers);
  if (init?.body !== undefined && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }

  let response: Response;
  try {
    response = await fetch(path, { ...init, headers });
  } catch {
    throw new ApiError(
      0,
      "Cannot reach local Codex Forge server. Verify the backend is running on port 8765."
    );
  }

  const contentType = response.headers.get("content-type") ?? "";
  const isJson = contentType.includes("application/json");

  if (!response.ok) {
    let detail = `Request failed (${response.status})`;
    if (isJson) {
      try {
        const body = (await response.json()) as { detail?: unknown };
        if (typeof body.detail === "string" && body.detail.trim()) {
          detail = body.detail;
        }
      } catch {
        // Keep HTTP status fallback detail.
      }
    }
    throw new ApiError(response.status, detail);
  }

  return (await response.json()) as T;
}

export const api = {
  /* Health */
  getHealth(): Promise<HealthResponse> {
    return request<HealthResponse>("/api/health");
  },

  /* Campaign & Sprint */
  getCampaign(): Promise<CampaignState> {
    return request<CampaignState>("/api/campaign");
  },

  getSprint(): Promise<SprintResponse> {
    return request<SprintResponse>("/api/sprint");
  },

  updateSettings(patch: SettingsPatchIn): Promise<Profile> {
    return request<Profile>("/api/settings", {
      method: "POST",
      body: JSON.stringify(patch),
    });
  },

  resetSprint(): Promise<CampaignState> {
    return request<CampaignState>("/api/settings/reset-sprint", {
      method: "POST",
    });
  },

  resetAll(confirm: string): Promise<CampaignState> {
    return request<CampaignState>("/api/settings/reset-all", {
      method: "POST",
      body: JSON.stringify({ confirm }),
    });
  },

  /* Act 0: Python Forge */
  listForgeLessons(): Promise<ForgeLessonSummary[]> {
    return request<ForgeLessonSummary[]>("/api/forge");
  },

  getForgeLesson(slug: string): Promise<ForgeLessonDetail> {
    return request<ForgeLessonDetail>(`/api/forge/${encodeURIComponent(slug)}`);
  },

  saveForgeDraft(slug: string, code: string): Promise<DraftSaveResponse> {
    return request<DraftSaveResponse>(`/api/forge/${encodeURIComponent(slug)}/draft`, {
      method: "POST",
      body: JSON.stringify({ code }),
    });
  },

  runForgeLesson(slug: string, code: string): Promise<RunResponse> {
    return request<RunResponse>(`/api/forge/${encodeURIComponent(slug)}/run`, {
      method: "POST",
      body: JSON.stringify({ code }),
    });
  },

  /* Acts 1-18 */
  getActDetail(slug: string): Promise<ActDetail> {
    return request<ActDetail>(`/api/acts/${encodeURIComponent(slug)}`);
  },

  /* NeetCode 150 Problems */
  getProblemDetail(slug: string): Promise<ProblemDetail> {
    return request<ProblemDetail>(`/api/problems/${encodeURIComponent(slug)}`);
  },

  runProblemCode(
    slug: string,
    code: string,
    mode: "run" | "custom" = "run",
    customInput?: string | null
  ): Promise<RunResponse> {
    return request<RunResponse>(`/api/problems/${encodeURIComponent(slug)}/run`, {
      method: "POST",
      body: JSON.stringify({
        code,
        mode,
        custom_input: customInput ?? null,
      }),
    });
  },

  submitProblemCode(slug: string, code: string): Promise<RunResponse> {
    return request<RunResponse>(`/api/problems/${encodeURIComponent(slug)}/submit`, {
      method: "POST",
      body: JSON.stringify({ code }),
    });
  },

  revealProblemHint(slug: string): Promise<HintRevealResponse> {
    return request<HintRevealResponse>(`/api/problems/${encodeURIComponent(slug)}/hint`, {
      method: "POST",
    });
  },

  revealProblemSolution(slug: string): Promise<SolutionRevealResponse> {
    return request<SolutionRevealResponse>(`/api/problems/${encodeURIComponent(slug)}/solution`, {
      method: "POST",
    });
  },

  saveProblemDraft(slug: string, code: string): Promise<DraftSaveResponse> {
    return request<DraftSaveResponse>(`/api/problems/${encodeURIComponent(slug)}/draft`, {
      method: "POST",
      body: JSON.stringify({ code }),
    });
  },

  saveProblemNotes(slug: string, notesMd: string): Promise<NotesSaveResponse> {
    return request<NotesSaveResponse>(`/api/problems/${encodeURIComponent(slug)}/notes`, {
      method: "POST",
      body: JSON.stringify({ notes_md: notesMd }),
    });
  },

  /* Boss Recall */
  getBossSession(actSlug: string): Promise<BossSession> {
    return request<BossSession>(`/api/boss/${encodeURIComponent(actSlug)}`);
  },

  submitBossQuiz(
    actSlug: string,
    answers: number[],
    elapsedSeconds?: number
  ): Promise<BossQuizGradeResponse> {
    return request<BossQuizGradeResponse>(`/api/boss/${encodeURIComponent(actSlug)}/quiz`, {
      method: "POST",
      body: JSON.stringify({
        answers,
        elapsed_seconds: elapsedSeconds ?? null,
      }),
    });
  },

  retryBossStage2(actSlug: string): Promise<BossRetryStage2Response> {
    return request<BossRetryStage2Response>(
      `/api/boss/${encodeURIComponent(actSlug)}/retry-stage2`,
      { method: "POST" }
    );
  },

  runBossCode(actSlug: string, code: string): Promise<RunResponse> {
    return request<RunResponse>(
      `/api/boss/${encodeURIComponent(actSlug)}/run-code`,
      {
        method: "POST",
        body: JSON.stringify({ code }),
      }
    );
  },

  submitBossCode(
    actSlug: string,
    code: string,
    elapsedSeconds?: number
  ): Promise<BossCodeSubmitResponse> {
    return request<BossCodeSubmitResponse>(
      `/api/boss/${encodeURIComponent(actSlug)}/submit-code`,
      {
        method: "POST",
        body: JSON.stringify({
          code,
          elapsed_seconds: elapsedSeconds ?? null,
        }),
      }
    );
  },
};
