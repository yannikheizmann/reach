/**
 * research-visualization — node-kind registry (presentation side).
 *
 * The crawler assigns every node a structural `kind` (root,
 * direction, literature, …) from the same registration pattern.
 * Here each kind declares how it may be PRESENTED: display label
 * and any visual hints. Style packs read this registry for
 * coloring, filtering, and views — so a new kind becomes styleable
 * by registering it, with nothing hard-coded per project.
 *
 * `color: null` means "no hint yet — use the pack's default".
 * (The minimal pack currently renders everything black.)
 */
export class KindRegistry {
  constructor() { this._m = new Map(); }

  register(meta) {
    if (!meta || typeof meta.name !== "string")
      throw new Error("kinds: register() needs a name");
    this._m.set(meta.name, { color: null, shape: null, ...meta });
    return this;
  }

  get(name) { return this._m.get(name) || null; }

  all() { return [...this._m.values()]; }

  /** the kinds that own a reserved bundle folder of records
   *  (literature's _literature, video's _videos). Every shared
   *  special-node behavior asks this: which bundle a node id
   *  names, which color its tab shines, whose node its locate
   *  pairs to. One registration, every surface follows. */
  bundles() { return this.all().filter(k => k.bundle); }

  /** the kind a bundle node id belongs to, or null. A bundle's
   *  id ends with its reserved folder name — "_literature",
   *  "_videos" — and the root's own bundle is the bare suffix,
   *  no slash (the exact shape that once slipped every
   *  "/_literature" pattern; the law is asked once, here) */
  bundleOf(id) {
    if (typeof id !== "string") return null;
    for (const k of this.bundles()) {
      const b = k.bundle;
      if (id === b || id.endsWith("/" + b)) return k;
    }
    return null;
  }

  /** the owner a bundle's records pair back to: the bundle's
   *  parent node id ("." for the root's own bundle) */
  bundleOwner(id) {
    const k = this.bundleOf(id);
    if (!k) return null;
    return id === k.bundle ? "." : id.slice(0, -k.bundle.length - 1);
  }
}

/** the color wheel's sort key: hue measured from red, lightness
 *  breaking hue ties — so a special kind's mark rides beside
 *  its color kin, on EVERY surface that rows a node's special
 *  kinds: the canvas's stacked dots, the title's badge doors.
 *  The day further kinds join, a light blue lands next to a
 *  dark blue; the row reads as a spectrum, never a shuffle.
 *  Surfaces pass the fill they actually draw — the theme's kind
 *  fill — so both surfaces speak one left-to-right law */
export const hueKey = (fill) => {
  const m = /^#([0-9a-f]{6})$/i.exec(fill || "");
  if (!m) return [0, 0];
  const v = parseInt(m[1], 16);
  const r = (v >> 16 & 255) / 255, g = (v >> 8 & 255) / 255,
    b = (v & 255) / 255;
  const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
  let h = 0;
  if (d) {
    if (mx === r) h = 60 * (((g - b) / d) % 6);
    else if (mx === g) h = 60 * ((b - r) / d + 2);
    else h = 60 * ((r - g) / d + 4);
  }
  if (h < 0) h += 360;
  return [h > 180 ? h - 360 : h, (mx + mn) / 2];
};

export const kinds = new KindRegistry()
  .register({ name: "root", label: "Root", color: "#111111",
              description: "The research question everything traces back to." })
  .register({ name: "direction", label: "Direction", color: "#2563eb",
              description: "A research direction / subproblem." })
  .register({ name: "literature", label: "Literature", color: "#9333ea",
              bundle: "_literature", tone: "lit",
              description: "Background literature: one node per work." })
  .register({ name: "video", label: "Videos", color: "#7B2E33",
              bundle: "_videos", tone: "vid",
              description: "Curated videos: one node per recording." })
  .register({ name: "note", label: "Notes", color: "#3F5A6B",
              bundle: "_notes", tone: "note",
              description: "Your own pages: one node per note." });
