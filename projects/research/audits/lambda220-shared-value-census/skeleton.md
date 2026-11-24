# λ220 (unit 236) — W17-B: THE SHARED-VALUE CROSS-NET CENSUS — SKELETON (WRITE-FIRST)

**[Lane identity: W17-B (λ220 / unit 236) of the wave-17 register, audits/lambda218-wave17-register/report.md
§B (l.26–34) GOVERNED BY DATED AMENDMENT 1 §S3 + N3 (l.117–121) — the Amendment 1 S3/N3 tightening
GOVERNS; the superseded §B draft never fires. Unit arithmetic: 220+16 = 236 ✓. Minutes-class;
all compute nice 19; ceiling ≤ 2 CPU-min. ALL registered output PROVISIONAL §28 (the orchestrator
adjudicates at the machine records). Clock-read at this skeleton's compose: "Sun Nov 22 09:33:06 CET 2026"
(`date` output copied verbatim; the timestamp-erratum binding rule).]**

## §0. THE FROZEN SURFACE TEXT (transcribed VERBATIM from the register §B + Amendment 1's S3/N3
tightening — this is what this lane executes; nothing else)

- **Object**: census 123/256 — the value observed in BOTH hit mechanisms (verified: in fold-a0-s0's
  grid_W2 AND xor4-a0-s1's grid_w3) — across all 24 nets' stored grids, and register whether it is a
  rare shared ingredient of the two mechanisms or lattice-chance.
- **Pre-check (A6, discharged FIRST)**: the target-value pin — re-verify at the substrate that 123/256
  is present in fold-a0-s0's grid_W2 and xor4-a0-s1's grid_w3 (exact Fractions); if either fails, KILL.
- **The census**: over all 24 nets (Fraction-normalized, grid_W2 ∪ grid_w3 per net), count the nets
  containing 123/256; record the carrier list.
- **Bars (both-way, pre-declared — the outcome rule is the ≤3/≥4 split ALONE; the struck 'no hit
  association' clause NEVER fires)**: **(A) SHARED-INGREDIENT RARE** — 123/256 in ≤ 3 of 24 nets (the
  two hit nets + at most one other) → register "the two hit mechanisms share a rare ingredient; the
  'two independent mechanisms' framing is downgraded." **(B) LATTICE-CHANCE** — 123/256 in ≥ 4 nets →
  register "the cross-net 123/256 coincidence is lattice-chance; λ214's cross-net observation deflates;
  the two hit mechanisms remain independent." NO OTHER VERDICT.
- **The lattice baseline (report-only, never the outcome rule), PINNED to the λ216 frozen_null
  construction VERBATIM** (sha-anchored, never re-invented): the per-net grid-uniform null over the
  observed dyadic denominator/magnitude structure — per observed reduced denominator d, nonzero
  reduced dyadics k/d, gcd(|k|,d)=1, |k/d| ≤ observed max magnitude, drawn without replacement at the
  observed per-denominator multiplicity; sizes exact; no zeros (results-l216.json frozen_null.definition
  — read it and cited verbatim). Under this construction, compute the expected number of nets (of 24)
  containing a given value of 123/256's denominator class, and report it alongside the verdict.
- **Secondary panel (report-only, the Amendment-1 corrected referent)**: all values repeated within any
  single net's grid, censused cross-net — **carried by the multiplicity-free census (W17-A deliverable
  (i)): the panel is expected EMPTY and reports as confirmation, never as a new datum.** (This lane
  computes it independently — the cross-check IS the point.)
- Riders: per-net counts only; the POOLING BAN; λ187 AT-THIS-SAMPLE; ARITHMETIC-vs-ACTIVITY.

**Substrate (read-only)**: audits/lambda204-cancellation-census/results-l204.json `/fm/per_net/*`
(sha256 de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d, asserted at load; all 24 nets
carry grid_W2 + grid_w3; sizes heterogeneous — 12 nets (6,3) [the a0 nets], 11 nets (6,2), bump-a1-s2
(5,2) — read per net, never assumed). Read-only also: audits/lambda216-t3-significance/results-l216.json
(sha256 430238b7423d22aa8d72d04887269dbbc10a767eaeddfb18aa27691981efafe6, asserted at load —
frozen_null.definition cited verbatim; the l216 machinery sha 256
cf54003a84e36cb13c145b52b5e98f7454d4b8c53ba5c5295e7afb8a05bb46db pinned per the register's S2 line —
NEVER imported, NEVER re-run; the baseline is an analytic expectation under the frozen construction,
computed from the grids' own occupancy structure, seconds-class). NEVER touch experiments/exp-045* or
PID 55101. NEVER open audits/lambda219-*/ (the concurrent W17-A lane).

## §1. THE PRE-CHECK (A6), DISCHARGED FIRST — RESULT

Discharged first-hand at the substrate BEFORE this skeleton was composed (exact Fractions,
Fraction('123/256')):

- 123/256 ∈ fold-a0-s0 grid_W2: **PRESENT** (fold-a0-s0 grid_W2 = ['-731/256', '-123/128',
  '-175/256', '-3/128', '123/256', '87/64'], sizes W2 6 / w3 3).
- 123/256 ∈ xor4-a0-s1 grid_w3: **PRESENT** (xor4-a0-s1 grid_w3 = ['-547/256', '-75/128',
  '123/256'], sizes W2 6 / w3 3).

**NO KILL.** The registered run re-verifies the pin at load (either presence failing at the
script's own re-read ⇒ KILL, declared never silent).

## §2. THE PLAN (the registered run — deterministic, nice 19, ≤ 2 CPU-min ceiling; the λ183/λ211/λ213
no-machinery-import idiom: JSON loads + exact-Fraction arithmetic only, no repo imports)

1. Load results-l204.json; assert sha; read `/fm/per_net/*` (24 nets, per-net grid sizes).
2. Re-verify the A6 target-value pin (both presences, exact Fractions) — fail ⇒ KILL.
3. THE CENSUS: per net, Fraction-normalize grid_W2 and grid_w3; a net CARRIES iff 123/256 ∈
   (grid_W2 ∪ grid_w3) (per-net membership, never pooled); record the carrier list (net name + which
   grid(s)); count carriers. NO POOLED GRID IS EVER CONSTRUCTED (the POOLING BAN).
4. THE VERDICT per the frozen bars: carriers ≤ 3 → (A) SHARED-INGREDIENT RARE; carriers ≥ 4 →
   (B) LATTICE-CHANCE. The struck 'no hit association' clause NEVER fires (Amendment 1 S3).
5. THE LATTICE BASELINE (analytic expectation under the λ216 frozen_null construction, report-only,
   computed from the grids' own occupancy structure — seconds-class; see §3, declared BEFORE any
   count is read).
6. THE SECONDARY PANEL (independent computation of the multiplicity-free census's referent): per net,
   all values with multiplicity ≥ 2 within a single net's stored grid — computed on THREE readings,
   all reported: (i) within grid_W2 alone, (ii) within grid_w3 alone, (iii) joint across the two
   grids of one net (the K1 census's own single-grid AND joint readings); then censused cross-net
   (each repeated value's cross-net carrier count). Expected EMPTY on all three readings ⇒ reports
   as CONFIRMATION of W17-A deliverable (i), never as a new datum.
7. Write results-l220.json (deterministic; timing keys declared; every number from this run).

## §3. THE LATTICE BASELINE — THE CONSTRUCTION DECLARED BEFORE READING ANY COUNTS (the
frozen_null definition cited VERBATIM from results-l216.json frozen_null.definition, sha-anchored
430238b7423d22aa8d72d04887269dbbc10a767eaeddfb18aa27691981efafe6):

> "per-net grid-uniform null over the observed dyadic denominator/magnitude structure (skeleton §5.1):
> per observed reduced denominator d, nonzero reduced dyadics k/d, gcd(|k|,d)=1, |k/d| <= observed max
> magnitude, drawn without replacement at the observed per-denominator multiplicity; sizes exact; no
> zeros (zero_in_grid_W2 FALSE x24 + CO-2 0/60 carried)"

The analytic expectation under THIS construction (never re-invented; the λ216 machinery itself is
NEVER run — the expectation is exact, so no draws are needed):

- **The value's denominator class**: 123/256 is reduced with denominator d = 256 (gcd(123, 256) = 1;
  123 = 3·41 odd). Its class members are the nonzero reduced dyadics k/256 with k odd — the pool
  members for d = 256 in the frozen construction.
- **Per net i, per grid g ∈ {grid_W2, grid_w3}** (each grid's own observed occupancy structure — the
  λ216 construction builds the classes PER GRID with that grid's own max magnitude and that grid's own
  per-denominator multiplicity):
  - M_{i,g} = the grid's own observed max magnitude (max |value| over the grid's Fraction-normalized
    values);
  - mult_{i,g} = the grid's observed multiplicity of reduced denominator 256 (count of values whose
    Fraction denominator == 256);
  - the d=256 pool: D_{i,g} = #{k : 1 ≤ k ≤ floor(M_{i,g}·256), gcd(k,256)=1} · 2 (both signs;
    the λ216 pool is exactly {±k/256 : k odd, 1 ≤ k ≤ floor(M_{i,g}·256)}; D ≥ mult always — each
    observed denominator-256 value is itself a pool member, asserted);
  - the gate: the fixed value 123/256 lies in grid g's d=256 pool iff 123 ≤ floor(M_{i,g}·256)
    (⟺ |123/256| ≤ M_{i,g});
  - under uniform without-replacement drawing of mult_{i,g} distinct pool members, the probability
    the fixed pool member 123/256 is drawn: p_{i,g} = mult_{i,g}/D_{i,g} if gated in (else 0 — not in
    the pool, never drawable).
- **Per net**: P_i = P(123/256 ∈ drawn grid_W2 ∪ drawn grid_w3) = p_{i,W2} + p_{i,w3} −
  p_{i,W2}·p_{i,w3} (the two grids' draws are independent under the null — separate pools, separate
  draws, the λ216 null_draw_pair draws W2 and w3 from their own classes).
- **THE REPORTED EXPECTATION**: E[#nets of 24 containing the fixed value 123/256] = Σ_{i=1..24} P_i,
  exact Fraction. Reported alongside the verdict, REPORT-ONLY, never the outcome rule. (The same
  formula with the value-dependent gate applies to any fixed class member k/256; 123/256 is the
  operative value and is the one reported.)

## §4. PRE-DECLARED OUTCOMES (both bars frozen; NO OTHER VERDICT)

- **(A) SHARED-INGREDIENT RARE** — carriers ≤ 3 → "the two hit mechanisms share a rare ingredient;
  the 'two independent mechanisms' framing is downgraded."
- **(B) LATTICE-CHANCE** — carriers ≥ 4 → "the cross-net 123/256 coincidence is lattice-chance;
  λ214's cross-net observation deflates; the two hit mechanisms remain independent."

## §5. RIDERS, FALSIFIERS, KILL CLAUSES (frozen)

- Riders: per-net counts only; the POOLING BAN (no union grids, never merge); λ187 AT-THIS-SAMPLE;
  ARITHMETIC-vs-ACTIVITY (arithmetic-layer membership only, never an activity-layer claim).
- Falsifiers: the target-value pin failing at the script's re-read (KILL); the baseline construction
  shopped post-read (never — pinned §3); any pooled statement (never emitted).
- The A6 pre-check discharged FIRST (§1): PASSED — no KILL.

## §6. COST CEILING + HYGIENE

- Minutes-class; ceiling ≤ 2 CPU-min (120 CPU-s); all compute nice 19; one process; expected
  seconds-class (pure artifact read + exact arithmetic; no machinery import). Smoke checks charged
  separately and declared.
- Wrapper protocol (binding): sha snapshot → UNMODIFIED executor re-run ISOLATED (untracked rerun
  artifacts) → byte-compare of results-l220.json (timing-class diffs ONLY — any content diff a FAIL)
  → verdict DECLARED never silent; a first-invocation FAIL preserved as evidence; cost ledger
  isolated on re-runs.

## §7. THE CLOSE CHAIN (the wave-16 standard)

Write-first skeleton (THIS file) committed + PUSHED before any implementation → registered run
(results-l220.json) → dated results layer appended to report.md (clock-read stamp, `date` output
copied verbatim) → wrapper → STATE tail window → THE ONE DATED LEDGER AMENDMENT (knowledge/
CRITIC-PROTOCOL.md): **λ220/236 consumed IN PLACE** (the held-label idiom — the concurrent W17-A
lane advances the marker λ219/235→λ220/236 at its own close; this lane may close before or after
that advance; the interleave recorded as a dated note per the wave-15 race-guard idiom — never a
record defect; a push race resolves as a clean fast-forward retry) → push → report back. The
ledger tail re-read IN FULL immediately before EVERY commit of this lane.

*Appends only, never a retro-edit. ALL PROVISIONAL §28.*
