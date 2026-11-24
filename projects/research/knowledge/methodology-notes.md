# Methodology Notes (distilled from sources GOAL.md §16–§25 requires us to read)

Sources read so far (fetched 2026-11-16, marked verified):
- Tao, "Be sceptical of your own work" (terrytao.wordpress.com, career advice).
- Tao, "Learn the limitations of your tools" (same site).
- Beel, Kan & Baumgart, "Evaluating Sakana's AI Scientist..." (arXiv:2502.14297, v3
  Oct 2025; SIGIR Forum 2025) — abstract fetched.
- Still pending: Tao "Ask yourself dumb questions"; the Anthropic/Cursor
  engineering posts; Lean verification guidance (queued in STATE.md next actions).

## Practical rules we adopt (from Tao's two essays)
1. Seek counterexamples BEFORE building positive results; a counterexample that
   kills a conjecture is a publishable-grade finding and identifies "the
   enemy" (the obstruction a real method must neutralize).
2. Distrust any step where a hard problem suddenly becomes easy (our Step-5
   detector). For us: any transformation that suddenly makes a ReLU net
   "compact and exact" must be checked against pigeonhole/depth-separation
   bounds (Front D) before celebration.
3. Maintain a growing library of small model cases and counterexamples that
   any proposed representation must handle (GOAL.md §17): dead units,
   duplicated/coincident units, always-on/off units, tie points, unbounded
   vs boxed domains, scalar-output vs multi-output, rescaled parameterizations.
4. Know when our tools CANNOT work: exact region enumeration is exponential
   in depth in general; state merging only helps if reachable states are few;
   LP/scipy handles higher dimensions but only approximately (floats) —
   exactness arguments must then be stated with tolerances, a weaker claim.
5. Stress-test contradiction-style arguments by removing the assumption
   (e.g., if a "no compact representation exists" argument also works for
   networks with trivially small function classes, the argument is wrong).
6. State tool limitations in every record (they identify exactly where the
   next breakthrough must come from, and protect credibility).

## From the AI-Scientist evaluation (arXiv:2502.14297, abstract-level)
- Independent evaluation found: poor novelty assessment (established ideas
  called novel), 42% of experiments failing from coding errors, flawed or
  misleading results, hallucinated numbers. Lesson: our novelty claims need
  explicit nearest-neighbor comparisons; our experiments need
  pre-registered criteria + raw artifacts; verification is a separate role
  from generation. (Their numbers concern that system, not us — we adopt the
  procedural lessons, not the conclusions.)

## Workflow experiment status (GOAL.md §22 pilot — in progress)
- Persistence: GOAL.md pushed & verified byte-identical on origin/main ✓.
- Recovery: STATE.md written; resume procedure defined; to be tested by an
  actual resumption (next cycle must re-verify pilot artifacts itself).
- Background shells + background subagents: functional (notifications work).
- Network: system DNS broken; workaround documented (D003); harness web tools
  unaffected. Pure-Python exact experiments possible without any packages.
