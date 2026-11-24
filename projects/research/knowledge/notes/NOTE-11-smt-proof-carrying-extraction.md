# NOTE-11 — Proof-carrying SMT extraction of the region complex:
# an independent instrument, two instrument lessons, and the
# measured exactness-cheapness crossover (H044 / P-C44 arc)

**Status:** CONSOLIDATED NOTE (§30 rule 27) for the confirmed
H044 thread. Evidence chain: prereg
`audits/h044-smt-proof-carrying-extraction/skeleton.md` (amended
sha16 `eaa8db4e4022961e`) + executor `64ef1273627266f4`; landing
`results-h044.json` + `report.md` + `run-output-h044.txt`;
X-run evidence: first fire (`X-H44: P-DET divergence`, fixed by
AMENDMENT 5) and second fire (`fails:1` COMPLEXES DISAGREE on
`nu-1|-7|0`, fixed by AMENDMENT 6), each with first-hand scratch
diagnoses preserved (`diagnose-x-h44.py`,
`diagnose-nu-disagree.py` + dumped records); smoke batteries
v2 (13 checks, AMENDMENT 5) and v3 (14 checks, AMENDMENT 6);
second-hand ACCEPT (session `ses_dfa8e071affezoHtfvL13itzVS`,
2026-11-22 — every bar claim re-verified against the artifacts,
crossover arithmetic checked, X-history confirmed honest).
Hypothesis record: `hypotheses/H044-smt-proof-carrying-extraction.md`
(scan verdict SCOPED-NOVEL).

## 0. Plain-language question and answers

**Question (one sentence):** can a standard SMT solver produce,
with a machine-checkable proof, the complete exact region
complex of a small ReLU network on a certified box — and where
does that route's cost cross over the direct combinatorial
enumeration the programme already uses?

Three answers, measured on the frozen 9-net toy universe
(4 parameter-swept ν-nets, 3 trained "bump" nets, 2 hand-derived
pencil controls), all exact arithmetic over ℚ:

- **A (extraction with proofs, arm agreement):** YES. The SMT
  route reproduced the frozen masked-form machinery's complex —
  real walls and the full cell→term map — on **all 9 nets**,
  byte-reproducibly in both arms, with a nonempty UNSAT proof
  object per net (21k–268k chars, hash per net). This is the
  first independent-instrument cross-validation of the
  programme's central stored object.
- **B (the crossover, the boundary datum):** the SMT route is
  **cost-favored on the heavier nets**: ~11× faster (3.3 s vs
  36.7 s) on the 70-cell net and ~18× faster (11.4 s vs 208.7 s)
  on the 147-cell net, but ~16× *slower* on the light 48-cell
  net (1.5 s vs 0.09 s). Exactness via SMT is cheap exactly when
  the enumeration's exponential cell-work dominates the solver's
  per-query work — a measured instance of the "when is exactness
  cheap" boundary law on the §27-sanctioned leg.
- **C (instrument lessons, honest X-record):** the clean landing
  took three fires. Two X-firings — both instrument bugs, both
  caught by pre-registered tripwires, both diagnosed first-hand,
  fixed by dated append-only amendments, re-smoked with the
  failing class permanently guarded, then re-fired: (i) per-pass
  CPU timing strings leaked into the determinism-compared record
  (AMENDMENT 5 — the record's timing-EXCLUDED semantics now
  structurally asserted in both modes); (ii) the SMT arm's cell
  BFS was seeded only from strictly-realizable unit patterns,
  which do not exist on nets where a first-layer unit is never
  active on the box and second-layer terms are identically zero
  (AMENDMENT 6 — seeding now also comes from h1-feasible sign
  vectors, which always exist when cells do).

## 1. Definitions (self-contained; session jargon expanded)

A **ReLU network** here is a small fully-connected
rational-weight net f: ℝ² → ℝ on a certified box B (|x|, |y| <
2, strict interior). Its **region complex** on B is the complete
set of **affine pieces** of f on B together with the **cells**
(open regions of B cut by the candidate kink lines) and each
cell's **term** — the exact affine map f agrees with there — plus
the **real walls** (the lines across which the term genuinely
changes). The programme's incumbent extraction is the **masked
-form machinery** (arm a): an exact rational combinatorial
enumeration that stores walls, pattern table, and per-piece
terms in a byte-canonical form. The new instrument (arm b)
extracts the same object independently via the **Z3 SMT solver**
(QF_LRA over ℚ, proof mode): stage 1 enumerates all **unit
sign patterns** (which units are strictly active/inactive),
proving each unrealizable one UNSAT *with its proof term*;
stage 2 derives **candidate kink lines**; stage 3 realizes
**cells** of the candidate arrangement by a graph BFS with a
strict-feasibility oracle, computing each cell's term with an
exact witness certificate; stage 4 keeps the **real walls**
(edges where the term changes) and the canonical term map.
Agreement (the W-bar) means: identical real-wall list AND
byte-identical serialized complex. **P-DET** is the
determinism tripwire: the whole compared record must be
byte-identical across two in-process passes — a structural
guard that no pass-dependent data (CPU timings especially)
leaks into the compared core.

## 2. The measured record (all first-hand from
## `results-h044.json` / `report.md`)

| net | real walls | cells | proof chars | t_mach | t_SMT | agree |
|---|---|---|---|---|---|---|
| nu-1\|-7\|-2 | 1 | 2 | 38071 | 17 ms | 81 ms | ✓ |
| nu-1\|-7\|-1 | 1 | 2 | 37561 | 13 ms | 77 ms | ✓ |
| nu-1\|-7\|-1/2 | 1 | 2 | 38647 | 17 ms | 78 ms | ✓ |
| nu-1\|-7\|0 | 1 | 2 | 41672 | 12 ms | 78 ms | ✓ |
| tr-bump-a0-s0 | 0 | 48 | 136492 | 93 ms | 1476 ms | ✓ |
| tr-bump-a1-s0 | 10 | 70 | 75129 | 36.7 s | 3.3 s | ✓ |
| tr-bump-a2-s1 | 12 | 147 | 268053 | 208.7 s | 11.4 s | ✓ |
| pencil | 1 | 2 | 21468 | 23 ms | 41 ms | ✓ |
| pencil2 | 3 | 4 | 110577 | 47 ms | 180 ms | ✓ |

`nu-1|-7|0` realizes **0** strict unit patterns (all 32 proven
empty — a never-active first-layer unit plus identically-zero
second-layer pre-activations) yet agrees fully: the AMENDMENT 6
h1-seeded cells realize the correct 1-wall, 2-cell complex.
`tr-bump-a0-s0` has 0 real walls (affine on the box — declared
trivial at registration; its 48 candidate cells all carry one
term). CPU 535.8 s of the 1800 s ceiling; P-DET byte-identical
(AMENDMENT 5's structural no-timing invariant confirmed by the
independent second hand).

## 3. Nearest works and the exact delta (scan 2026-11-24;
## ≥3 per §29 rule 17)

1. **JIT-PL Semantics, arXiv:2510.17622** — guarded-CPWL
   transducer + budgeted branch-and-bound, minimal prototype,
   per-leaf *property* certificates. Delta: not SMT, no
   complex-level proof object, no cost crossover measurement.
2. **Proof-Carrying Verification via Rational Certificates,
   arXiv:2512.24339** — ℚ certificate calculus + sound/complete
   proof kernel over pattern-polyhedra semantics, for PROPERTY
   verification. Delta: the complex is never the deliverable;
   this note's result is extraction-with-proofs of the complex
   itself. (This is also the natural build-on for *checking* the
   proof objects beyond Z3's own kernel.)
3. **APTP, NeurIPS 2025** — verifier-independent pattern-tree
   proofs of UNSAT *property* queries. Delta: property queries,
   not extraction.
4. **Balestriero–LeCun arXiv:2401.11188; Xu et al.
   arXiv:2111.08922; Serra et al. 2018** — exact parallel
   enumeration, BFS polytope traversal, exact counting. Delta:
   no proofs, no independent-instrument agreement check.
The joint object — complete complex extraction via SMT with a
machine-checkable proof object attesting the complex + the
measured SMT-vs-enumeration crossover — was unoccupied (scan
verdict SCOPED-NOVEL).

## 4. Limitations and scope (binding honesty rails)

- **Toy universe only** (9 nets, one certified box each;
  region-count #P-hardness justifies toy scale). No real-net
  claim is made or implied; the real-net leg is user-gated.
- The crossover numbers are **corpus-specific single
  measurements** on the pinned box; they support the
  qualitative law (SMT-favored when enumeration's cell-work
  dominates), not a universal constant.
- The proof objects are **Z3-attested** (proof terms captured,
  hashed, and verified nonempty per net); end-to-end checking in
  an independent proof kernel (the 2512.24339 line) is future
  work.
- P-DET byte-identity rests on the run record plus the
  structural invariant (not a JSON flag) — noted by the second
  hand, accepted.
- The degenerate-structure coverage classes (never-active
  units; identically-zero terms) are guarded by smoke S12 for
  the registered universe; a changed universe re-registers the
  battery.

## 5. The instrument-lesson record (the two X-firings)

Both falsifier firings were **instrument bugs caught by
pre-registered tripwires**, and both belong to one recurring
class: *a full-run-only failure mode absent from the smoke
battery because the subset does not exercise it* (the third
instance in the programme's record; P-M45's X was the first).
The X-protocol (first-hand scratch diagnosis → fix → dated
append-only amendment → re-smoke with the failing class
permanently guarded → clean re-fire) has now closed two such
findings on this unit alone; the cost of each was ~9 CPU-min
per re-fire plus diagnosis, against the tripwires' zero
false-positive record. The transferable rule: **the compared
deterministic core and the smoke battery must exercise every
execution path the full run takes** — subset-gated blocks and
timing channels are the two known leak shapes.

## 6. Extensions (ranked, none fired)

1. Proof-kernel checking of the captured objects
   (build on arXiv:2512.24339) — removes the Z3 trust anchor.
2. A larger-box / larger-net crossover sweep to place the
   SMT/enumeration boundary as a function of cell count
   (compute-bound; queue-disciplined).
3. Real-net leg (user-gated; H042/H045 corpus nets).
