/**
 * stylepacks/codex — Theme: the default look of the radial view.
 * Pure data. All COLORS come from a swappable color profile
 * (profiles.js); this file only binds the profile to the view's
 * structure (box metrics, fan geometry, connector swing, labels).
 */
import { reachWeb } from "./profiles.js";

const PROFILE = reachWeb;        // <- swap the color profile here

export const Theme = {
  meta: { name: "codex/" + PROFILE.name, kind: "Theme" },

  tokens() {
    return {
      name: "codex-" + PROFILE.name,
      vars: PROFILE.vars,
      // color lookup for a node box, by kind
      kindColor: (kind) =>
        PROFILE.kind[kind] || PROFILE.kind.default,
      // the full visual of a node: fill/text from kind (+ origin),
      // shape from kind, border + motion from status (bundles take
      // the most telling status of their contents)
      nodeStyle(model, id) {
        const n = model.get(id);
        const kc = (n.origin === "novel" && PROFILE.kind[n.kind + ":novel"])
          || PROFILE.kind[n.kind] || PROFILE.kind.default;
        let st = n.status;
        if (!st && model.hasChildren(id)) {
          const seen = new Set(model.subtree(id)
            .map(c => (model.get(c) || {}).status).filter(Boolean));
          st = PROFILE.statusRank.find(x => seen.has(x)) || null;
        }
        const ss = PROFILE.status[st] || PROFILE.status.default;
        return { kc, status: st || null, ss,
          shape: PROFILE.shape[n.kind] || PROFILE.shape.default,
          stroke: ss.active ? PROFILE.active : kc.text };
      },
      profile: PROFILE,
      // the title color on a family fill: a darker hue of that
      // same color (each channel scaled toward black)
      familyText: (hex) => {
        const k = (PROFILE.family.textShade ?? .42);
        return "#" + [1, 3, 5].map(i =>
          Math.round(parseInt(hex.slice(i, i + 2), 16) * k)
            .toString(16).padStart(2, "0")).join("");
      },
      // u in [0,1] across the family ramp anchors (piecewise RGB)
      familyColor: (u) => {
        const R = PROFILE.family.ramp;
        const hx = (c) => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
        const seg = (R.length - 1) * Math.min(Math.max(u, 0), 1);
        const i = Math.min(Math.floor(seg), R.length - 2), k = seg - i;
        const a = hx(R[i]), b = hx(R[i + 1]);
        return "#" + a.map((v, j) =>
          Math.round(v + (b[j] - v) * k).toString(16).padStart(2, "0"))
          .join("");
      },
      activeStatuses: Object.keys(PROFILE.status)
        .filter(k => PROFILE.status[k].active),
      hub: PROFILE.hub,
      chip: {                  // attribute satellites: small colored
        len: 20, thick: 9,     // chips, no text — the kind is read
        radius: 3,             // from the color (see the legend);
      },                       // the title shows on hover
      box: {
        radius: 4,             // corner rounding of "rect" boxes
        padX: 34, padY: 20,     // air between the text and the
                               // rectangle — generous, visible air;
                               // boxes grow and the ring rooms/
                               // loads follow (all measured)
        maxWidth: 240,          // px cap on a line: box length bound;
                               // the box always fits its measured text
        maxLines: 2,           // labels wrap; boxes point outward, so
        lineGap: 1.25,         //   lines stack across the thin side
      },
      // passed to the Orderer (see layouts/order.js DEFAULTS and
      // layouts/ORDERING.md); empty = the validated defaults
      order: {},
      // passed to the Layouter (see layouts/radial.js for the keys)
      radial: { leafAlign: "depth", leafSpacing: 6, innerRadius: 580,
        ringGap: 260, branchGap: 7.5, stagger: "auto", startAngle: 0 },
      // the FIXED view: the webapp boots framed on the hub + the
      // first ring and never moves — no pan, no wheel, no zoom.
      // fitLayer: the deepest ring the frame is built around;
      // fitSlack: ghost room beyond it, in fractions of ringGap;
      // fade: opacity by layer (index = layer; hub 0, ring 1=1) —
      // the rest turns to ghosts, brighter towards the middle
      fixed: { fitLayer: 1, fitSlack: 0.62,
        fade: [1, 1, 0.32, 0.08, 0.02] },
      link: {
        color: PROFILE.link.color,   // one neutral color, all boxes
        swing: 0.4,        // control-arm share of the span: small =
        //                  long straight ends, bend in the middle
        twist: 0.5,        // radians the trunks swirl out of the hub
        minSwing: 26,      // minimum sigmoid bend for short hops (px)
        width: 1.5, opacity: .6,
        crossWidth: .7, crossOpacity: .25, crossColor: PROFILE.link.crossColor,
        crossPull: 0.35,   // how far cross-links bend to the center
      },
      label: {
        size: 15,         // deep rings
        mid: 17,          // ring 2
        branch: 22,       // ring 1 (families)
        branchWidth: 300,  // wider cap for family labels
        maxChars: 30,     // cap on chars per wrapped line = box length
        gap: 12,          // air between boxes along the ring
        rootSize: 30, rootWidth: 360,
        // tier typography: the reach face at the hub and ring 1,
        // the standard LaTeX voice (Latin Modern Roman — the
        // maintained Computer Modern) on the deeper research rings
        rootFont: "Abril Fatface", rootWeight: 400,
        branchFont: "Abril Fatface", branchWeight: 400,
        deepFont: "Latin Modern Roman", deepWeight: 700,
      },
      node: { typeColor: () => "#2A0000", typeColors: {},
        sizeByDepth: () => null },
      edge: { typeColor: () => PROFILE.link.color, typeColors: {} },
      status: { match: () => null },
    };
  },
};
