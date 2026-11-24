# λ65 chunk A — exp-028 FC-P1 certificate audit (UNIT 85, items a/b/c)

Date: 2026-11-20.  Auditor: independent second hand (λ65a), subagent path.
Remit: CRITIC-PROTOCOL.md lines 3871–3910, FIRST three verification items
only: (a) direct-evaluation verification of ≥3 of the 25 non-representability
certificates; (b) hand re-derivation of one PROVEN case (rand11); (c)
adversarial re-check of all 25 (is any "PROVEN" net actually representable?).
Coupling-calculus and witness-method items belong to chunk B — NOT audited
here.

Rules followed: 1–8 (lines 18–33), especially rule 2 (FLAW needs a runnable
counterexample or precise proof), rule 3 (clean verification is the expected
outcome), rule 7 (no git commands were run).

Method (from first principles): for each stored certificate I used ONLY the
stored explicit rational sample points (p_i, λ_i) plus the frozen machinery
(`run_fc1.py`: LCG `random_net`, `library_forms`, `dedup_forms`, `build_atoms`,
`atom_value`; `reps.net_eval` for the net forward pass).  The net was
REGENERATED from the pinned LCG (seed 1000k+7) — stored net parameters were
not trusted (and, for rand11, were additionally re-derived by hand from the
LCG, see item b).  Verification per certificate: (1) every atom A of the
regenerated FULL K≤2 atom family satisfies Σᵢ λᵢ·A(pᵢ) = 0 exactly
(Fractions); (2) Σᵢ λᵢ·f(pᵢ) = 1 exactly, where f is the regenerated net's
forward pass.  Together with the restriction argument this makes each
non-representability claim a global theorem on any domain containing the
stored points — exactly the T-28.4 proof structure claimed in the README.

Scratch scripts (not committed beyond this write; no git run):
- `audits/scratch-l65a/verify_certs.py` — all-certificates direct evaluation.
- `audits/scratch-l65a/rand11_hand.py` — rand11 hand-derivation data dump.

---

## Item (a): direct-evaluation verification of ≥3 certificates

Done for ALL 25 K≤2 certificates, not just 3 (cheap: full rigor, ~2 min).
Certificate sources: `certificates.json` (rand02 k2_full), 16 in
`certificates-census.json` (rand07–29), 8 in `e028c-classification.json`
(rand03/05/06/15/22/23/27/30).  Set = exactly the 25 the README claims
(17 solve-inconsistent = rand02 + 16 census; 8 constraint-generation = e028c).

Output of `verify_certs.py` (excerpt; every line a full exact check):

```
loaded 25 K<=2 certificates: ['rand02', 'rand03', 'rand05', ..., 'rand30']
rand02   k= 2 atoms=245(stored 245) wts=29 annih_fail=0 f-integral=1 | params={'b1': ['-5/3', '-2'], ...}
rand03   k= 3 atoms=245(stored 245) wts=40 annih_fail=0 f-integral=1
rand05   k= 5 atoms=203(stored 203) wts=53 annih_fail=0 f-integral=1
rand07   k= 7 atoms=245(stored 245) wts=37 annih_fail=0 f-integral=1
rand11   k=11 atoms=245(stored 245) wts=57 annih_fail=0 f-integral=1
rand18   k=18 atoms=203(stored 203) wts=24 annih_fail=0 f-integral=1
... (all 25 lines identical in structure)
rand30   k=30 atoms=245(stored 245) wts=34 annih_fail=0 f-integral=1

TOTAL K<=2 certificate failures: 0 / 25
```

Every certificate: 0 atoms failing annihilation, f-integral exactly 1, and
the regenerated full-library atom count matches the stored metadata (245 or
203 = 11 or 10 deduped library forms; the 203 cases have one L-form deduped
to a canonical-line duplicate, consistent with the dedup rule).  Weight
counts (24–57) match the README's claimed range "24–66 nonzero rational
weights" at the K≤2 level.

Bonus (T-28.5, same session): the rand02 K3wall+K≤2 certificate from
`certificates.json` was also verified by rebuilding the 525-atom family
(full K≤2 + all wall-form triples, both-sign, from the regenerated net's
3 wall-matched forms) — `atoms=525 (stored 525) wts=66 annih_fail=0
f-integral=1 -> PASS`.

**VERDICT (a): VERIFIED** — all 25 stored K≤2 certificates (and the K=3-wall
rand02 certificate) pass independent direct evaluation against nets
regenerated from the frozen LCG; ≥3 required, 25(+1) delivered.

---

## Item (b): hand re-derivation of rand11

Full transcript in `rand11_hand.py` output.  Hand derivation, all arithmetic
below done by hand (and cross-checked against the script):

**Net parameters from the LCG.**  Seed = 1000·11+7 = 11007.  First draws:
x ← (1664525·11007 + 1013904223) mod 2³²; draw value = (x mod 25 − 12)/6.
The first 14 draws are 1/3, 1/3, −4/3, −2/3, −2/3, 1/3, −4/3, −5/6, 2/3,
7/6, −1/3, 0, 11/6, 1/2, giving b1 = (1/3, 1/3), W2 = [[−4/3, −2/3],
[−2/3, 1/3]], b2 = (−4/3, −5/6), outw = (2/3, 7/6) — exactly the stored
`params` record for rand11 in results.json (printed by the script).

**f and its walls, by hand.**  u₁ = (x₁+1/3)₊, u₂ = (x₂+1/3)₊;
v₁ = (−4/3·u₁ − 2/3·u₂ − 4/3)₊ ≡ 0 everywhere (argument strictly negative
for u ≥ 0); v₂ = (−2/3·u₁ + 1/3·u₂ − 5/6)₊; f = (7/6)·v₂.
- In the strip x₁ < −1/3 (u₁ = 0): v₂ kinks at u₂ = 5/2, i.e. x₂ = 13/6 →
  wall line x₂/3 − 13/18 = 0, i.e. form (0, 1/3, −13/18) [= L2:1:(1,)].
- With both units active (x₁ > −1/3): v₂ kinks where −2/3(x₁+1/3) +
  1/3(x₂+1/3) = 5/6 ⇒ −2x₁ + x₂ = 17/6 ⇒ x₂ = 2x₁ + 17/6 → wall
  (2/3, −1/3, 17/18) (canonical form of L2:1:(0,1) = (−2/3, 1/3, −17/18)).
- Crossing x₁ = −1/3 with v₂ > 0: the x₁-slope of f jumps from 0 (u₁ = 0) to
  −7/9 → wall (1, 0, 1/3) [= L1:0].
- NOT a wall: x₂ = −1/3 (L1:1's line) — on both sides v₂ is locally 0 there
  (with u₁ = 0: v₂ = 0 until x₂ = 13/6; with u₁ > 0: at x₂ = −1/3 the
  argument −2/3·u₁ − 5/6 < 0), so f ≡ 0 locally ⇒ no kink.
These are exactly the 3 walls recorded by the frozen `reps.build` ground
truth: {(0,1/3,−13/18), (2/3,−1/3,17/18), (1,0,1/3)} — "only 3 walls" as
the remit stated.  The wall-matched (pruned) forms are exactly 3:
L1:0, L2:1:(1,), L2:1:(0,1).  The full library has 11 forms
(2 L1 + 6 L2 + 3 L3, none deduped away except by canonical line — the
script lists all 11 with tags), giving 245 atoms.

**Hand spot-checks of f** (all match stored certificate f-values):
p = (−4, 5/2): v₂ = 1/3·17/6 − 5/6 = 1/9 ⇒ f = 7/54 ✓;
p = (−3, 7/2): v₂ = 1/3·23/6 − 5/6 = 4/9 ⇒ f = 14/27 ✓;
p = (−3, 4): v₂ = 13/9 − 5/6 = 11/18 ⇒ f = 77/108 ✓;
p = (0, 7/2): v₂ = −2/9 + 1/3·23/6 − 5/6 = 2/9 ⇒ f = 7/27 ✓;
p = (0, 3): v₂ = −2/9 + 10/9 − 5/6 = 1/18 ⇒ f = 7/108 ✓.

**Hand verification of the stored certificate** (57 weights).  Two checks
done fully by hand:

(1) Atom A = (x₂/3 − 13/18)₊ (the S:1 single of wall form 1) has exactly 13
nonzero contributions; with common denominator 3150 for the "big" terms and
7 for the rest:
- (2570742/175)(1/9) = 5141484/3150;  (−615267/125)(5/18) = −4306869/3150;
  (−1413324/175)(1/9) = −2826648/3150;  (180603/50)(4/9) = 5056884/3150;
  (−25029/25)(11/18) = −1927233/3150;  (−80487/25)(1/9) = −1126818/3150.
  Sum of positives 5141484+5056884 = 10198368; negatives 4306869+2826648+
  1927233+1126818 = 10187568; difference 10800/3150 = **24/7**.
- Remaining 7 terms: (198/7)(1/9) = 22/7; (−1044/35)(5/18) = −58/7;
  (162/7)(1/9) = 18/7; (−144/7)(1/9) = −16/7; (36/7)(5/18) = 10/7;
  (−9/7)(4/9) = −4/7; (36/7)(1/9) = 4/7.  Sum = (54−78)/7 = **−24/7**.
- Total: 24/7 − 24/7 = **0** ✓ (all other 51 weights contribute A = 0).

(2) f-integral: f is nonzero at exactly 11 of the 57 points; common
denominator 94500:
179951940 − 150740415 − 98932680 + 176990940 − 67453155 − 39438630
+ 346500 − 913500 + 283500 + 31500 − 31500 = 94500 ⇒ **= 1** ✓
(term-by-term: (2570742/175)(7/54) = 179951940/94500;
(−615267/125)(35/108) = −150740415/94500; (−1413324/175)(7/54) =
−98932680/94500; (180603/50)(14/27) = 176990940/94500; (−25029/25)(77/108)
= −67453155/94500; (−80487/25)(7/54) = −39438630/94500; (198/7)(7/54) =
11/3; (−1044/35)(35/108) = −29/3; (162/7)(7/54) = 3; (36/7)(7/108) = 1/3;
(−9/7)(7/27) = −1/3.)

The remaining 244 atom annihilations are the same computation (script
output: `annih_fail=0` over all 245 atoms of the regenerated full library).

**VERDICT (b): VERIFIED** — rand11's net parameters, 3-wall structure, f
values, and (by explicit hand fraction arithmetic) one full atom
annihilation and the f-integral of the stored 57-weight certificate all
re-derive correctly from first principles.

---

## Item (c): adversarial — is any "PROVEN" net actually representable?

If any of the 25 "PROVEN" nets were actually representable over its full
K≤2 library, its certificate would be mathematically impossible (a measure
annihilating the whole atom span cannot give f integral 1 when f is in the
span) and the direct check of item (a) would have FAILED on it.  I therefore
re-ran the direct check on ALL 25 (the cheap full-sweep; see item (a)
output): **0 / 25 failures** — every certificate annihilates every atom of
the regenerated FULL library and gives ∫f dμ = 1 exactly.  Additionally:
- the atom families were rebuilt from the regenerated nets (not copied from
  the stored `n_atoms`), and the counts matched the stored metadata in all
  25 cases — so the certificates were extracted against the same full
  libraries the regeneration produces;
- the rand02 K=3-wall variant (the only stronger-family rescue attempted)
  also verifies, so even the wall-triple enrichment does not close the gap
  for rand02, as T-28.5 claims.

No counterexample exists at the certificate level; each PROVEN net is
therefore non-representable over its full K≤2 pattern-line library on any
domain containing its certificate points (restriction argument).  This
adversarial search found nothing to overturn.

**VERDICT (c): VERIFIED** — no "PROVEN" net failed the direct check; the
refutation of P-FC-1 at census scale (25/30 randoms) stands as recorded.

---

## Summary

- Item (a): VERIFIED — all 25 K≤2 certificates pass independent direct
  evaluation (regenerated LCG nets, exact Fractions, 0 annihilation
  failures, ∫f dμ = 1 each; + the rand02 K3wall certificate).
- Item (b): VERIFIED — rand11 re-derived by hand (LCG → parameters → f →
  3 walls → certificate arithmetic, two checks fully hand-summed).
- Item (c): VERIFIED — adversarial full sweep found no representable "PROVEN"
  net; P-FC-1 refutation stands.

No issues found.  Verified: certificates.json (both entries),
certificates-census.json (16), the 8 e028c certificates, the README's §2
census table (25/2/3 random split consistent with the certificate set),
T-28.4 and T-28.5 as far as the certificate mathematics reaches, and the
frozen LCG net-generation convention (hand-checked at k=11).
