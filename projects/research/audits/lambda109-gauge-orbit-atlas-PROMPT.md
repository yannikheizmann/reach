# λ109 (unit 125) — W4-1 SEED TEST: the gauge-orbit atlas G(N) and the orbit-completeness census on the λ78 ground truth (H021; fired by the orchestrator 2026-11-21 afternoon)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding, read it
first). Task: run the W4-1 seed test from the wave-4 slate — the
GAUGE-ORBIT ATLAS G(N) and the ORBIT-COMPLETENESS census on the
frozen λ78 f-equal pairs. Results PROVISIONAL (§28); the
orchestrator adjudicates with first-hand re-verification.

## WRITE-FIRST + PREREGISTRATION (binding, in this order)

1. Create audits/lambda109-gauge-orbit-atlas/report.md with the
   skeleton (definitions, the precise atlas specification, the
   derivation/implementation plan, the PRE-REGISTERED both-way
   bars, PENDING verdict, dated) and commit (prefix
   "λ109 orbit:") BEFORE any other work. Bars frozen at that
   commit.
2. Then implement, run, verify, and land the verdict per the bars.

## The ratified candidate definition (audits/lambda107-wave4-synthesis/report.md, W4-1 section — read it IN FULL)

**The object.** For a net N: the gauge-orbit atlas G(N) := the
computable collection of exactly-f-preserving moves applicable to
N — parameter-side transformations T with f(T(N)) = f(N) verified
EXACTLY (Fractions) on the certified box — together with the
reachability structure they generate. **The census question:**
for the λ78 ground truth — the pairs (N, N′) that are
arrangement-vertex-PROVEN f-equal on [−2,2]² yet have DIFFERENT
func_keys — is every such pair CONNECTED by a finite chain of
atlas moves (N = M₀ → M₁ → … → M_k = N′, each step an atlas move
on the intermediate net, each step exactly f-preserving)?

## The atlas inventory to start from (verify each against its source; extend honestly if you find more)

- **Classical gauges (λ99/λ104, κ-safe):** weight rescaling
  (positive scalars through a ReLU unit with inverse scaling of
  the next layer's weights); permutation of units; dead-unit
  connecting-weight absorption (λ104's M3 — SURVIVED its probe).
- **λ104's κ-BREAKING but f-preserving moves (must be in the
  atlas if they verify):** M1 (off-box wall revival via P2b: dead
  row → (1,0,−5), box-inactive) and M4 (P2a recombination shear,
  the GLR-23 mechanism (iv), globally f-preserving). Read
  audits/lambda104-kappa-third-gauge/report.md + probe_gauge.py
  + results.json for the exact witnesses and mechanisms.
- **The λ104 caution (binding):** M4's recombination family is
  CONTINUOUS — the atlas is likely richer than any finite move
  set. Your census must therefore be honest about scope: you are
  deciding whether the 91 pairs are connected by the moves you
  can EXACTLY VERIFY, and any UNCONNECTED pair is either (a) a
  hidden-symmetry witness (a genuinely new move class) or (b) a
  limit of your atlas. The preregistration must encode this
  distinction and state which verdict each outcome supports.

## The ground truth (locators)

- audits/critique-l78-fg-p1-entropy.md l.73–75, l.276: the 91/91
  arrangement-vertex-proven f-equal pairs with different
  func_keys (sampled from the hunt's 93 split groups:
  audits/l78-fg-p1-audit-results.json, hunt.split_groups_
  equal_fp_diff_fk = 93).
- The nets are from the frozen universe (fc1.random_net, pinned
  streams); λ99's profile.py (audits/lambda99-h017-profile-seed/)
  is reusable and SAFE to import (build_params() etc.); the λ92
  off-by-one convention: net n ↔ build_params()[n−1].
- NEVER import probe_l92.py (module-level execution overwrites
  frozen JSON). Copy frozen code with dated provenance notes.

## Pre-registered both-way bars (declare BEFORE any run; both must be falsifiable)

- **BAR-CONNECT:** ALL 91 proven pairs are connected by exact
  atlas chains — then the atlas is a completeness candidate on
  the degenerate strata and the canonical-form program has its
  first constructive leg (report the chain lengths, the move-type
  census per chain, and the hardest pair).
- **BAR-WITNESS:** at least one proven pair is NOT connected by
  your atlas (after exhausting the declared move inventory
  honestly) — then EITHER exhibit the exact obstruction witness
  (the pair + the certified non-membership argument) → a new
  hidden-symmetry candidate extending GLR-23, OR show the
  obstruction is an atlas-scope artifact (a near-miss chain —
  state exactly which move type is missing and why).
- **BAR-PARTIAL:** some connected, some not — report the split
  exactly; both sub-verdicts as above per pair.
- Pre-commit the chain-verification protocol: every step of every
  claimed chain is verified by TWO independent exact engines
  (e.g. net_eval vs route_eval, or an independent f-equality
  checker on a fresh grid + the arrangement-vertex test), 0
  disagreements allowed; chain steps must be machine-checkable
  by the orchestrator re-running your script.

## Constraints

- Read-only on the repo EXCEPT audits/lambda109-gauge-orbit-atlas/
  (create it). Do NOT edit any record, the portfolio, or STATE.
- Minutes-scale compute MAX (this is a seed test; if the full 91
  is too slow, preregister a frozen SAMPLE + the full census as
  the follow-up — but prefer the full 91 if it fits).
- Exact Fractions everywhere; int line coefficients coerced at
  load (silent floats otherwise); tropics.certified_box(net)
  returns (constraints, M) — scalar SECOND.
- UNTOUCHABLE: experiments/exp-042-h008-pocket-tilt (in flight),
  audits/lambda105-census-base-rate (landing in progress).
- If anything in THIS prompt looks garbled, record it and
  proceed (λ100/λ101 lesson).

Commit incrementally (prefix "λ109 orbit:"), push, end with the
concise verdict summary.
