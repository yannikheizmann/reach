# exp-021 design notes — REGION-at-d3 (PRE-REGISTRATION scratch)

Status: DESIGN ONLY. Nothing here is frozen, registered, or run. The
exp-020 audit must close first. These notes preserve the design
arithmetic so the registration can be written carefully next.

## The question (STATE next-action 2, from finding 22 / exp-018)

Does the d=2 REGION eval/storage win (finding 22) survive the
dimension lift to d=3? Exp-020 built and validated the d=3 readout
machinery (d3mach) and answered the wall-inventory question; the
efficiency question is the remaining dimension-lift thread.

## Universe (all nets already built and machinery-validated, exp-020)

- Part A embedded ν-family [3,2,3,1]: 408 nets.
- Part B tilted prism [3,2,3,1] (u₂ = x₂+x₃): 408 nets.
- Part C non-prism [3,3,3,1] (u₂ = x₂, u₃ = x₃): 136 nets.

## The three f-collapses (hand-derived here; MUST be re-derived
## carefully + probe-validated BEFORE the registration freeze)

- Embedded: f = σ(z₁) − σ(z₂) + σ(z₃) with z₁ = z₂ (dupe) ⟹
  f = σ(h₂) = σ(σ(x₂)) = σ(x₂). Parameter-INDEPENDENT (w, δ, ν do
  not enter f). Pieces {0, x₂}: P = 2; walls {x₂ = 0}: W = 1.
- Tilted: h₂ = σ(x₂+x₃) ⟹ f = σ(σ(x₂+x₃)) = σ(x₂+x₃).
  Pieces {0, x₂+x₃}: P = 2; walls {x₂+x₃ = 0}: W = 1.
- Non-prism: v = σ(x₂)+σ(x₃) ⟹ f = σ(v) with v ∈ {0, x₂, x₃, x₂+x₃}
  piecewise; σ(v): on {x₂>0, x₃>0}: x₂+x₃; {x₂>0, x₃≤0}: x₂;
  {x₂≤0, x₃>0}: x₃; {x₂≤0, x₃≤0}: 0.
  Pieces {0, x₂, x₃, x₂+x₃}: P = 4; walls {x₂=0}, {x₃=0}: W = 2.
  (NOTE: {x₂+x₃=0} is NOT a wall — it separates no two f-pieces;
  the x₂+x₃-piece and the 0-piece touch only along the dim-1 line
  {x₂=0, x₃=0}. Caught while drafting: a naive 3-wall count is
  WRONG. W = 2.)

## Registered models (exp-018 §2, dimension-generic port)

- ops_NET(d=3) = (2d+1)·n1 + (2n1+1)·n2 + 2·n2 = 7·n1 + (2n1+3)·n2.
  Embedded/tilted (n1=2, n2=3): 35. Non-prism (n1=3, n2=3): 48.
- ops_REGION(d=3) = (2d+1)·W + 1 + 2d = 7W + 7.
  Embedded/tilted (W=1): 14. Non-prism (W=2): 21.
- bytes_NET = 16·#p + 16: [3,2,3,1] #p = 21 → 352;
  [3,3,3,1] #p = 28 → 464.
- bytes_REGION = 16·(d+1)·(P+W) + 2^W + 8 = 16·4·(P+W) + 2^W + 8.
  Embedded/tilted: 16·4·3 + 2 + 8 = 202. Non-prism:
  16·4·6 + 4 + 8 = 396.

## Expected headline (to be re-derived and frozen as predictions)

The win SURVIVES but NARROWS: ops 35→14 (2.50×), 35→14 (2.50×),
48→21 (2.29×); bytes 352→202 (1.74×), 352→202 (1.74×), 464→396
(1.17×). Driver: byte growth 16·(d+1) per form and the P-growth on
the family whose function genuinely gains pieces with the coordinate
count (n1=3). The d=2 family win was 2.08×; the dupe-driven
parameter redundancy shrinks but does not vanish.

Canonicalization collapse (the d=2 P-C analog, now at scale): all
408 embedded nets → ONE byte-identical REGION object; all 408
tilted → one; all 136 non-prism → one. 952 nets → 3 objects.

## The F-5 port (wall-minimality at d=3) — the new mathematical piece

- Necessity: dimension-generic (face-point argument: at a
  relative-interior point of a wall face — now a dim-2 polygon —
  every other plane is locally constant).
- Sufficiency: convexity of wall-pattern regions: generic.
- The VERTEX case is the 3D-specific element: pieces may touch at a
  point/edge without a shared face; the d=2 fan argument becomes a
  SPHERICAL argument (on a small sphere around the vertex, the cell
  complex cuts a spherically-convex fan; a consecutive in/out pair
  shares a dim-2 face through the vertex). State as
  conjecture-grade + machine-check (per-wall removal breaks routing
  on a fine 3D grid; no proper subset routes correctly).
- Tie convention: sign ≥ 0 ⟹ bit 1, same as d=2; needs re-verification
  at d=3 tie loci (wall planes through grid points).

## Machinery needs

- Wall-plane extraction from d3mach cell structures: same-parent
  cell pairs differing in exactly one form bit (wall = that form's
  zero PLANE), adjacent-parent pairs differing in exactly one
  u-bit (wall = that u-form's zero plane), confirmed by the d=3
  adjacency test; orientation-canonicalization of planes
  (a,b,c,d) ~ ±(first-nonzero-positive). collect_planes3 (exp-019,
  E-020-pre-1 audited) exists as a cross-check source.
- Routing evaluation gate: exact equality of routed f vs the net on
  a fine 3D grid (and a certified-box grid), all 952 nets.
- CELLS-at-d3 baseline for the P-D ordering: per-parent live forms
  and cells are already computed by readouts3 (exp-020 results).

## Discipline reminders for the registration

- Derive every expected value BEFORE the probe; probe first; FAILs
  preserved; §0 append-only log from E-021-pre-1 onward.
- The f-collapse claims above are hand-derived and MUST be probed
  (the dupe z₁=z₂ is the same mechanism exp-013/017 relied on, but
  probe-verify at d=3 anyway).
- Honest scope: universe = the three designed families; the
  wall-minimality 3D vertex lemma is conjecture + machine-check;
  no wall-clock claims; conversion one-time, cost-registered.
- Costs: readouts3 worst ≤ 1.4 s/net (exp-020) — the 952-net sweep
  is ~10 min worst-case; grid gates at d=3 are the main new cost,
  budget carefully (CPU, 8 GB, disk discipline).
