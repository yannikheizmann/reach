# Canary Report — scratch-canary2 (read-and-report load class)

## 1. GOAL.md (lines 1–45)

No markdown headings appear in lines 1–45; the file opens with prose and a numbered instruction list. Top-level numbered sections found:

1. **Understand the ambition and preserve the full scope.**
2. **Work as independently and continuously as possible.**

(Lines 1–45 end mid-document; further numbered sections may exist beyond line 45.)

## 2. knowledge/CRITIC-PROTOCOL.md (lines 1–24) — dated disclosures

- **2026-11-19:** CRITIC units 29–46 and all earlier silently-dead launches were run as main-agent fallbacks (critic = generator, i.e. self-audits), so those units are PROVISIONAL; the launch-death cause (reasoning spirals against the 32k cap) was fixed on 2026-11-19 with low-reasoning compute-first prompts, dead sessions recovered via continuation, and gpt-oss-120b disqualified by a planted-error calibration.
- **2026-11-20 (user intervention §28, BINDING):** the λ62–λ77 blocker was diagnosed as context-window overflow (prompts too big, not a flaky environment); the trivial canary is retired in favor of a size-sensitive canary (a subagent reads 2–3 real files and reports contents), plus binding rules: file-path selective reading (small-prompt rule), one unit per subagent call (split rule), use of the long-context model variant, PROVISIONAL status for the overnight-session results, and fresh sessions on compaction warnings.

## 3. experiments/exp-028-hinge-expansions/README.md (lines 1–80)

This records exp-028, a pre-registered probe (FC-P1) testing whether small ReLU networks can be exactly represented as sparse expansions of hinge-product atoms (K ≤ 2) via exact interpolation on a 444-net universe (408 ν-family + 6 designed + 30 random rational nets). The headline verdict: all 408 family nets and all 6 designed nets are proven representable with tiny supports (the family collapses to a single hinge f = (x₂)₊), while 25 of 30 random nets are proven non-representable with verified certificates and 3 remain unresolved. The run also caught and corrected a census-stage escalation-guard bug (E-028-c/d) that had left some "consistent" results unverified, with all outputs preserved verbatim.
