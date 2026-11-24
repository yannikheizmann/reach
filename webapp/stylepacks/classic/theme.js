/**
 * stylepacks/classic — Theme: "classic dark".
 *
 * Pure data. Renders nothing. Provides CSS variables (applied by
 * the kernel to :root) and token maps consumed by the renderer,
 * the detail panel, and widgets. Adding a theme = adding a file
 * like this one + selecting it in config.js.
 */

const TYPE_COLORS = {
  goal: "#f5c518",
  direction: "#8b949e",
  hypothesis: "#58a6ff",
  test: "#d2a8ff",
  experiment: "#7ee787",
  proven: "#3fb950",
  idea: "#ffa657",
  "open-question": "#ff7b72",
  limitation: "#f85149",
  finding: "#ffce45",
  note: "#a5d6ff",
  record: "#79c0ff",
  tool: "#d0bfff",
};

const EDGE_COLORS = {
  contains: "#30363d",
  records: "#58a6ff",
  "tested-by": "#d2a8ff",
  informs: "#7ee787",
  answers: "#3fb950",
  asks: "#ff7b72",
  amends: "#ffa657",
  contradicts: "#f85149",
  supersedes: "#f0883e",
  reuses: "#a5d6ff",
  limits: "#f85149",
  follows: "#8b949e",
  "same-family": "#79c0ff",
};

const STATUS_STEMS = [
  [/x fired|fired-x/i, "#f85149", "X fired"],
  [/w fire/i, "#3fb950", "W fires"],
  [/k fire|k-reading/i, "#58a6ff", "K reading"],
  [/diagnos/i, "#f85149", "diagnosed"],
  [/in-flight|in flight|running/i, "#d29922", "in flight"],
  [/register/i, "#8b949e", "registered"],
  [/held|gated|user/i, "#bc8cff", "held"],
  [/landed clean|landed$/i, "#3fb950", "landed"],
  [/supersede|drop|clos/i, "#6e7681", "closed"],
];

export const Theme = {
  meta: { name: "classic-dark", kind: "Theme" },

  tokens() {
    return {
      name: "classic-dark",
      vars: {
        "--bg": "#0d1117",
        "--bg-panel": "#161b22",
        "--bg-inset": "#21262d",
        "--border": "#30363d",
        "--fg": "#e6edf3",
        "--fg-dim": "#8b949e",
        "--accent": "#58a6ff",
        "--accent-2": "#d2a8ff",
        "--shadow": "0 8px 24px rgba(0,0,0,.45)",
        "--font":
          "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif",
        "--mono":
          "ui-monospace, SFMono-Regular, Menlo, monospace",
      },
      node: {
        typeColor: (t) =>
          TYPE_COLORS[t] || "#8b949e",
        typeColors: TYPE_COLORS,
        sizeByDepth: (d) => Math.max(14, 40 - 6 * d),
      },
      edge: {
        typeColor: (t) =>
          EDGE_COLORS[t] || "#484f58",
        typeColors: EDGE_COLORS,
      },
      status: {
        match: (s) => {
          for (const [re, color, label] of STATUS_STEMS)
            if (re.test(s || "")) return { color, label };
          return null;
        },
      },
    };
  },
};
