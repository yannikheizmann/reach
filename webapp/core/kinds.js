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
}

export const kinds = new KindRegistry()
  .register({ name: "root", label: "Root", color: "#111111",
              description: "The research question everything traces back to." })
  .register({ name: "direction", label: "Direction", color: "#2563eb",
              description: "A research direction / subproblem." })
  .register({ name: "literature", label: "Literature", color: "#9333ea",
              description: "Background literature: one node per work." })
  .register({ name: "experiment", label: "Experiment", color: "#d97706",
              description: "The agent's own experiment: prereg, code, outputs." })
  .register({ name: "claim", label: "Claim", color: "#1a7f37",
              description: "The wrapped, closed atomic knowledge point: findings, formalization, proof, limitations as its parts." })
  .register({ name: "code", label: "Code", color: "#5c6bc0",
              description: "Executable artifacts of a node: scripts, notebooks, run logs — one record per file." });
