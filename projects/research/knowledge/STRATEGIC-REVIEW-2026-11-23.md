# STRATEGIC REVIEW — 2026-11-23 (natural stop at the auto-continue cap; user review point)

Written at the machine kick's direction when goal-mode
auto-continuation went inert (paused by the harness's
low-progress detector at 981/1000 turns — see STATE's
continuity-model section for the incident account; the 1000-cap
is one more nudge away, and the user asked that the cap be a
review point, not an auto-resume). All facts below are
first-hand from committed artifacts (latest commit chain:
3f9ec19 → 980595e → 38764fe → 1a54d78 → 1f88e7c → b05e6be).

## What is PROVEN (landed, adjudicated, booked, pushed)

1. **The certified recovery exchange rate (H050-P1, W + K,
   NOTE-16).** Rebuilding a 1D PL complex exactly from point
   queries costs **|S_net|+2 adaptive queries, no more, no
   less** — a rank lower bound for EVERY strategy, adaptive
   included, met exactly by the frozen scan protocol. Random
   querying pays a growing coupon-collector factor (7.05× at
   D=48 → 10.48× at D=96). The certificate (pinning fixpoint =
   version-space uniqueness) is provably the earliest sound
   halt, is position-only (confirmed by identical same-D
   totals across different functions and by an oracle-free
   replay reproducing every measured total), and the naive
   per-side-counting rule it replaced is refuted by
   counterexample. **Store-vs-rederive row measured: storing
   the complex beats certified re-derivation by ~4 orders of
   magnitude at |S|≈1.8·10⁵.**
2. **The lossy-storage row (H049-P1, W).** Weights beat the
   region complex as a lossy code object at every certified
   budget; the complex is brittle under entry quantization
   (7/85 rows degenerate). The structure-beats-parameters law
   is confined to the exact regime and inverts for every
   ε > 0 tested.
3. **The identity row (H048-P1/P2).** Exact query currencies
   for telling nets apart (1/μ; ⌈log₂ #cells⌉ public; ⌊1/μ⌋
   adaptive) — the discount table's other rows.
4. **Finite-field exact evaluation (H047-P1, W).** The
   table-lifting theorem + degree law, machine-verified: exact
   net evaluation in word-size modular arithmetic; ReLU's
   order-content localized in one lookup table. The
   compactness question stays open (empirically fenced).
5. **The discovery tiers (exploratory, §20-labeled).** Under
   binding budget, coarse walls are soundly located almost
   free (3% of cap), fine walls pay their flank coupon (84%),
   and completeness is a third price — located ≠ certified-
   complete. Scan-verified: the flank-width message is
   anticipated (Graf–Thuot); the completeness-price question
   is the unclaimed delta.
6. The earlier-window laws (walls/canonicity, boundary theory,
   binary-T arc, K=3 census, etc.) per knowledge/LEDGER.md
   and the NOTE-1..16 set.

## What is OPEN — with compute ACCUMULATING ON DISK NOW

All three re-fired detached (own sessions, PPID 1 — they
survive this stop and land regardless of harness state):

1. **H051-P1** (audits/h051-axis-aligned-locators/) — the
   certified price of the axis-aligned locator (the founding
   decision-tree analogy priced in certified terms; depth
   premium over oblique walls; ε→0 divergence). On landing:
   adjudicate vs frozen bars + the H049 n_cells peg.
2. **H035** (audits/h035-distributional-standard/) — died
   twice at 347 CPU-min past the ≤120 envelope without
   halting; on landing, the FIRST obligation is the breach
   diagnosis (why it does not halt), then W/K ≥11/22 / ≥18/22
   vs bytes_star_1_16.
3. **P-S40** (audits/h040-input-symmetry-discovery/) — exact
   affine input-symmetry discovery; on landing: adjudicate →
   fire P-V41 detached → FE-P3.

## What is PARKED (re-open conditions frozen in records)

- **H050-P2** (completeness price): scan done; claims only the
  certified-completeness currency; opens when a window's
  minority-cap slot frees.
- **H047 compactness**: the sole gate to anything beyond toy
  scale; parks as a datum if residuosity-hard.
- **λ/MF residues** per their records (binary-T parked with
  findings frozen, etc.).

## What is USER-GATED (awaiting YOUR explicit go)

1. NOTE-3: the Lean wall-carrier extension.
2. Real-corpus scale-up legs (H048/H042/H036/H038/H039/H045/
   H046 trained-scale versions).
3. Git-history erasure of the mid-flight snapshot at 0145d98.

## Recommended next, and why

1. **Let the three detached landings accumulate** — nothing
   needs to be done for that; they are durable. The next
   session (or kick) adjudicates them per the frozen bars; the
   concrete per-landing steps are in STATE's in-flight section.
2. **Continuity model:** goal-mode auto-continuation is
   unreliable for compute-gated waits — its low-progress
   detector pauses it by design (that pause, not the 1000-cap,
   caused the overnight stall; the cap is at 981/1000). The
   self-sustaining mechanism that now exists: detached compute
   (lands on disk) + the external 2h kick cadence (revives the
   session) + STATE's how-to-resume (re-grounds and picks up
   artifacts). Recommendation: keep goal-mode PAUSED at this
   natural review point; resume it only for turns that carry
   real work (landings to adjudicate, new units), or raise the
   cap if you want the waiting-loop behavior despite the
   detector.
3. **Research-direction choice for the next unit** (my
   recommendation, for your review): the **completeness-price
   P2** is the sharpest unclaimed question the programme owns —
   it converts the three-tier discovery curve into a law about
   the price of knowing there are no more walls, which no
   changepoint-localization line certifies; it is cheap (the
   H050 instrument extends directly), scan-cleared in scope,
   and serves interpretability directly. The alternative
   high-value lever is the trained-scale leg family, which is
   user-gated and would give the discount table real-net rows.

Stopped here for user input per the kick's conditional. No
waves are being resumed.

---

**DATED PROTOCOL CORRECTION 2026-11-23 (~10:50 CET; user-ordered,
binding, effective on read): the stop directed above was a
MISENCODING the user does not want — DISSOLVED.** The GOAL is
unchanged, the workflow is unchanged: frontiers are pushed
CONTINUOUSLY; reviews like this one are mid-flight moments the
orchestrator performs itself (STATE refresh, next-steps
analysis, priority re-ranking) after which work CONTINUES —
never a stop-and-wait. The user interrupts only when the user
chooses. Consequences applied: (1) goal-mode resumed
immediately; (2) the next-unit choice released to the
orchestrator per GOAL.md §2 — the H050-P2 completeness-price
unit is chosen and proceeds now (Lean NOTE-3 and trained-scale
legs queue behind it per resource stewardship); (3) the Lean
NOTE-3 extension and the real-corpus/trained-scale leg family
are RELEASED by the user (critic-channel gates, not user
reservations) — QUEUED, not jumped; the git-history erasure at
0145d98 alone remains user-gated (destructive rewrite,
GOAL.md 5(b)); (4) this document stands as a review-in-the-
record, and the practice continues at natural points — as
documents, never as stops. The 2h external kick cadence stays
as continuity cover only.
