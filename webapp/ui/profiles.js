/**
 * ui/profiles — color profiles.
 *
 * A profile is PURE DATA and fixes every color of the view: the
 * canvas vars, the hub (center), one entry per node kind, and the
 * link colors. Swapping the whole look of the visualization means
 * selecting a different profile in theme.js — one line, no renderer
 * changes. Add a new profile by adding an object here.
 *
 * reachWeb — the palette of the reach website (website/styles.css):
 *   ink #2A0000, ink-2 #6F5252, ink-3 #A39090, rose #DA8C8C,
 *   cream #FFEAA5; mint-deep #2E6B46 and direction blue added for
 *   the graph view.
 */
// the reach palette: each base literal is named once here; every
// alias, derived token (style.css :root), and canvas colour follows
const INK = "#2A0000";
const INK_2 = "#6F5252";
const INK_3 = "#A39090";
const WHITE = "#FFFFFF";
const CREAM = "#FFEAA5";
const ROSE = "#DA8C8C";
const rgba = (hex, a) => {
  const [r, g, b] = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16));
  return `rgba(${r}, ${g}, ${b}, ${a})`;
};
const INK_LINK = rgba(INK, .28);

export const reachWeb = {
  name: "reach-web",
  vars: {                       // page-level CSS variables
    "--bg": WHITE,              // paper
    "--bg-panel": WHITE,
    "--border": "var(--fg)",    // ink rules, as on the website
    "--fg": INK,                // ink
    "--fg-2": INK_2,            // ink-2
    "--fg-dim": INK_3,          // ink-3
    "--accent": "var(--fg)",
    "--accent-2": "var(--fg-2)",
    "--cream": CREAM,
    "--rose": ROSE,             // the reach accent (website --rose)
    "--shadow": "0 6px 20px var(--ink-soft)",
    "--shadow-side": "6px 0 24px var(--ink-soft)",
    "--shadow-side-l": "-6px 0 24px var(--ink-soft)",
    "--font": "Archivo, 'Helvetica Neue', Helvetica, Arial, sans-serif",
    "--ui": "-apple-system, BlinkMacSystemFont, 'Segoe UI', " +
            "Roboto, 'Helvetica Neue', Arial, sans-serif",
    "--fat": "'Abril Fatface', 'Bodoni 72', Georgia, serif",
    "--lmr": "'Latin Modern Roman', 'Bodoni 72', Georgia, serif",
    // THE node-name voice: every rectangle that IS a node —
    // the canvas rings, the connections fold, the literature
    // graph with its center chip and its cards — speaks this
    // face at this weight. One token, one change; every
    // surface follows, and the canvas can never drift from
    // the pane
    "--node-face": "'Latin Modern Roman', 'Bodoni 72', Georgia, serif",
    "--node-weight": "700",
    "--mono": "'DM Mono', ui-monospace, 'SF Mono', Menlo, monospace",
  },
  hub: {                        // the root: a bare stack — no disc.
                                // the reach mark centered ABOVE the
                                // goal text, edges start at the
                                // stack's extent + edgeGap
    text: INK,                  // goal text in ink
    mark: INK,                  // small dark red reach logo
    markR: 26,                  // logo radius in px (above the title)
    edgeGap: 10,                // margin the edges keep from the text
  },

  // research strands: the families' color voice — the defined
  // interval, pink -> lavender -> periwinkle -> teal, covered in
  // full at any family count: with enough strands the ramp is
  // FOLDED over the circle (adjacent strands color-close, the
  // lightness wave keeps mirrored pairs unique); with few
  // strands the interval walks the diametric way instead — end
  // strands opposite each other on the circle, each side
  // filling the middle toward the end it sits heuristically
  // nearer (see renderer's famTint)
  family: {
    ramp: ["#F2A9BC", "#CFA9EA", "#A9B4F0", "#93DED2"],
    textShade: .42,      // text = darker hue of the family fill
    lift: .09,           // lightness wave: opposite strands share a
                         // hue but not a lightness -> every color
                         // unique (a helix through color space)
  },

  // ---- the visual grammar: every channel carries one meaning ----
  // FILL = kind: what a node is. The video kind speaks the same
  // mark grammar as literature: one dark muted hue — the disc
  // its glyph draws white on, and its plain circles everywhere
  kind: {
    direction:          { fill: "#A9C4E5", text: "#1F3B63", label: "research" },
    literature:         { fill: "#2E6B46", text: WHITE, label: "literature" },
    video:              { fill: "#7B2E33", text: WHITE, label: "videos" },
    note:               { fill: "#3F5A6B", text: WHITE, label: "notes" },
    default:            { fill: INK_3, text: INK, label: "other" },
  },
  // SHAPE = kind: rect (soft corners), circle
  shape: {
    direction: "rect", literature: "circle", video: "circle",
    note: "circle",
    default: "rect",
  },
  link: {
    color: INK_LINK,                    // tree connectors
    crossColor: INK_LINK,               // cross arcs: one ink link tone
  },
};
