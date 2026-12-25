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
 * and registers the custom Drafting Monograph light theme.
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
    base: "vs",
    inherit: true,
    rules: [
      { token: "", foreground: "181A1F", background: "FCFBF8" },
      { token: "comment", foreground: "15803D", fontStyle: "italic" },
      { token: "keyword", foreground: "1D4ED8", fontStyle: "bold" },
      { token: "keyword.control", foreground: "1D4ED8", fontStyle: "bold" },
      { token: "storage", foreground: "1D4ED8", fontStyle: "bold" },
      { token: "storage.type", foreground: "1D4ED8" },
      { token: "string", foreground: "B45309" },
      { token: "string.escape", foreground: "92400E", fontStyle: "bold" },
      { token: "number", foreground: "9A3412" },
      { token: "constant.numeric", foreground: "9A3412" },
      { token: "type", foreground: "1E40AF" },
      { token: "type.identifier", foreground: "1E40AF" },
      { token: "identifier", foreground: "181A1F" },
      { token: "function", foreground: "181A1F", fontStyle: "bold" },
      { token: "delimiter", foreground: "4E535E" },
      { token: "operator", foreground: "4E535E" },
      { token: "invalid", foreground: "DC2626", fontStyle: "underline" },
    ],
    colors: {
      "editor.background": "#FCFBF8",
      "editor.foreground": "#181A1F",
      "editor.lineHighlightBackground": "#EAE8E0",
      "editor.lineHighlightBorder": "#D6D3C9",
      "editor.selectionBackground": "#DBEAFE",
      "editor.inactiveSelectionBackground": "#EAE8E0",
      "editor.selectionHighlightBackground": "#DBEAFE88",
      "editorCursor.foreground": "#1D4ED8",
      "editorLineNumber.foreground": "#767B86",
      "editorLineNumber.activeForeground": "#181A1F",
      "editorGutter.background": "#F6F5F0",
      "editorIndentGuide.background1": "#E3E0D6",
      "editorIndentGuide.activeBackground1": "#B7B3A6",
      "editorBracketMatch.background": "#DBEAFE",
      "editorBracketMatch.border": "#1D4ED8",
      "editorWidget.background": "#FCFBF8",
      "editorWidget.border": "#D6D3C9",
      "editorSuggestWidget.background": "#FCFBF8",
      "editorSuggestWidget.border": "#D6D3C9",
      "editorSuggestWidget.selectedBackground": "#DBEAFE",
      "editorError.foreground": "#DC2626",
      "editorWarning.foreground": "#B45309",
      "scrollbarSlider.background": "#D6D3C999",
      "scrollbarSlider.hoverBackground": "#B7B3A6CC",
      "scrollbarSlider.activeBackground": "#767B86CC",
    },
  });

  configured = true;
  return monaco;
}

export { monaco };
