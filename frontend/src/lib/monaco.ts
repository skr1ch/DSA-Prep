import * as monaco from "monaco-editor";
import editorWorker from "monaco-editor/esm/vs/editor/editor.worker?worker";
import { loader } from "@monaco-editor/react";

export const DRAFTING_MONOGRAPH_THEME = "drafting-monograph";

interface MonacoGlobalScope {
  MonacoEnvironment?: {
    getWorker: (_moduleId: string, _label: string) => Worker;
  };
}

let configured = false;

/**
 * Configures Monaco Editor to run strictly from locally bundled ESM assets
 * and registers the custom Drafting Monograph native dark theme.
 */
export function ensureMonacoConfigured(): typeof monaco {
  if (configured) {
    return monaco;
  }

  const scope = self as unknown as MonacoGlobalScope;
  scope.MonacoEnvironment = {
    getWorker() {
      return new editorWorker();
    },
  };

  loader.config({ monaco });

  monaco.editor.defineTheme(DRAFTING_MONOGRAPH_THEME, {
    base: "vs-dark",
    inherit: true,
    rules: [
      { token: "", foreground: "EEF0F5", background: "191D24" },
      { token: "comment", foreground: "58A677", fontStyle: "italic" },
      { token: "keyword", foreground: "60A5FA", fontStyle: "bold" },
      { token: "keyword.control", foreground: "60A5FA", fontStyle: "bold" },
      { token: "storage", foreground: "60A5FA", fontStyle: "bold" },
      { token: "storage.type", foreground: "93C5FD" },
      { token: "string", foreground: "F5B547" },
      { token: "string.escape", foreground: "FCD34D", fontStyle: "bold" },
      { token: "number", foreground: "FB923C" },
      { token: "constant.numeric", foreground: "FB923C" },
      { token: "type", foreground: "93C5FD" },
      { token: "type.identifier", foreground: "93C5FD" },
      { token: "identifier", foreground: "EEF0F5" },
      { token: "function", foreground: "E2E8F0", fontStyle: "bold" },
      { token: "delimiter", foreground: "919AA9" },
      { token: "operator", foreground: "B4BCC9" },
      { token: "invalid", foreground: "FCA5A5", fontStyle: "underline" },
    ],
    colors: {
      "editor.background": "#191D24",
      "editor.foreground": "#EEF0F5",
      "editor.lineHighlightBackground": "#212630",
      "editor.lineHighlightBorder": "#2A303C",
      "editor.selectionBackground": "#1E3A6E",
      "editor.inactiveSelectionBackground": "#212630",
      "editor.selectionHighlightBackground": "#1E3A6E88",
      "editorCursor.foreground": "#60A5FA",
      "editorLineNumber.foreground": "#646E80",
      "editorLineNumber.activeForeground": "#EEF0F5",
      "editorGutter.background": "#15181E",
      "editorIndentGuide.background1": "#232934",
      "editorIndentGuide.activeBackground1": "#3B4354",
      "editorBracketMatch.background": "#1E3A6E",
      "editorBracketMatch.border": "#60A5FA",
      "editorWidget.background": "#15181E",
      "editorWidget.border": "#2A303C",
      "editorSuggestWidget.background": "#15181E",
      "editorSuggestWidget.border": "#2A303C",
      "editorSuggestWidget.selectedBackground": "#172542",
      "editorError.foreground": "#EF4444",
      "editorWarning.foreground": "#E5A032",
      "scrollbarSlider.background": "#2A303C99",
      "scrollbarSlider.hoverBackground": "#3B4354CC",
      "scrollbarSlider.activeBackground": "#5A6578CC",
    },
  });

  configured = true;
  return monaco;
}

export { monaco };
