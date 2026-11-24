# USER DIRECTIVE — orchestrated Lean formalization (2026-11-22, via critic channel)

**Binding, effective on read.** The user orders: the research programme
itself starts and orchestrates a dedicated Lean-formalization agent,
with full ownership of its completion and of adjudicating every issue
that agent raises.

## What is already prepared (use it, adapt it, but keep the invariants)

- Worktree `~/github/research-lean`, branch `lean-formalization`
  (separate from main — build artifacts and .lean files must never
  churn the main record). Keep this separation; adopt or rewrite
  `LEAN-MANDATE.md` there as you see fit, **except** its §20 anti-cheat
  checklist and statement-map requirement, which are binding verbatim.
- Scope ruling stands: pilot = NOTE-1 (canonicity key theorem + exact
  minimal width); then NOTE-3 carrier-law statement; then M006 only if
  the pilot's measured cost justifies it. "Everything so far" is
  explicitly NOT the target (§20).

## Your orchestration obligations

1. **Spawn and own the Lean agent(s).** Subagent or session — your
   choice, per your working subagent protocol (silent-death recovery
   included). It gets the mandate above plus whatever context it needs.
2. **Ensure completion, precisely.** Per-theorem completion bar:
   compiles clean (no sorry/axioms/escapes), statement-map doc
   (formal ↔ hand, file/line, dependencies), independent audit pass
   (a second instance hunts the weaker-claim trap), plain-language
   summary. Track these as explicit checklist items in STATE/LEDGER
   until done. This thread is not "parked" — it runs to the bar.
3. **Adjudicate flagged issues — both directions.** When the Lean
   formalizer reports that a hand statement is ambiguous, weaker than
   intended, or (worst case) not provable as stated, that is a
   **first-class finding**: adjudicate it yourself, issue dated
   corrections to the hand record (M-notes/NOTE) exactly like the
   second-hand errata, and re-point the formalization. The Lean track
   is a verification instrument for the hand record, not a side
   artifact.
4. **Machine stewardship (§11).** mathlib from cache, never compiled;
   nice all builds; one build at a time; the census job shares this
   Mac. DNS workarounds documented in research/STATE.md apply to elan.
5. **Bookkeeping stays lean (§30).** Lean progress = one line per
   event in the ledger; commits granular to the lean branch. This work
   is exempt from unit-size rules where compile cycles require longer
   steps — but its commit messages still state the scientific outcome
   in ≤3 sentences.
6. **Reporting.** Pilot done ⟹ stop and report to the user with the
   cost measured (CPU-h, wall-h, tokens) before the next theorem.

The independent critic will audit statement-maps and hunt §20 traps
(sorry, weakened quantifiers, extra axioms) on each oversight cycle of
the lean branch.
