import { defineConfig, type Plugin } from "vite";
import react from "@vitejs/plugin-react";

/**
 * Strips the default CDN URL from @monaco-editor/loader so the production
 * bundle contains zero external CDN references and operates 100% offline.
 */
function stripMonacoLoaderCdn(): Plugin {
  return {
    name: "strip-monaco-loader-cdn",
    enforce: "pre",
    transform(code, id) {
      if (id.includes("@monaco-editor/loader") || id.includes("@monaco-editor\\loader")) {
        const cleaned = code.replace(
          /https?:\/\/cdn\.jsdelivr\.net\/npm\/monaco-editor[^'"]*/g,
          ""
        );
        if (cleaned !== code) {
          return { code: cleaned, map: null };
        }
      }
      return null;
    },
  };
}

export default defineConfig({
  plugins: [stripMonacoLoaderCdn(), react()],
  server: {
    host: "127.0.0.1",
    port: 5173,
    proxy: {
      "/api": {
        target: "http://127.0.0.1:8765",
        changeOrigin: true,
      },
    },
  },
  build: {
    outDir: "dist",
    sourcemap: false,
    rollupOptions: {
      output: {
        manualChunks: {
          monaco: ["monaco-editor", "@monaco-editor/react"],
          vendor: ["react", "react-dom", "react-router-dom", "lucide-react"],
        },
      },
    },
  },
});
