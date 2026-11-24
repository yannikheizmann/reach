# H044 — Proof-carrying SMT extraction of the region complex + the exactness-cheapness boundary (CONFIRMED 2026-11-22; scan-cleared)

**Status:** CONFIRMED (P-C44 landed clean 2026-11-22 on the third
fire — two X-firings diagnosed first-hand and fixed via dated
AMENDMENTS 5 (crossover timing leak into the P-DET core) and 6
(pattern-seeded BFS gap on the all-patterns-empty degenerate);
W-H44 SUPPORTED first-hand from results-h044.json: all 9 nets
agree, both arms byte-reproducible, per-net nonempty UNSAT proof
objects, crossover measured — heavy nets SMT-favored ≈11×/≈18×,
light net disfavored ≈16×; independent second hand
ses_dfa8e071affezoHtfvL13itzVS ACCEPT 2026-11-22 — every bar
claim re-verified against the artifacts, arithmetic checked,
X-history confirmed honest, no wording overreach. Registered
2026-11-24; rule-16 scan LANDED —
verdict SCOPED-NOVEL, report:
audits/scan-h044-smt-boundary-2026-11-24/report.md; the two
load-bearing NEW characterizations re-verified FIRST-HAND by the
orchestrator at the abstracts: JIT-PL 2510.17622 = B&B prototype
with per-leaf property certificates, not SMT, no complex-level
proof object; 2512.24339 = property-verification certificate
calculus over ℚ, the complex never the deliverable). Family:
FORMAL VERIFICATION / SMT — outside the exact-representation
family (§28 rule 14 mandate; F-G).

## Plain-language question (§30 rule 22)

**"Can an off-the-shelf SMT solver produce, with a machine-
checkable proof, the complete exact region complex (every affine
piece and its cell) of a small ReLU network on a certified box —
and where does that route's cost cross over the direct
combinatorial enumeration the programme already uses? That
crossover is the measured boundary of when exactness is cheap."**
Goal property: COMPUTE (the §27-sanctioned boundary theory of
when exactness is cheap) + INTERPRETABILITY (proof-carrying
region certificates — extraction checkable without trusting any
solver). Scale: toy probe (small rational-weight nets on
certified boxes); real-net claims explicitly NOT made.

## Central insight

The programme's region complex is currently extracted by ONE
instrument (the frozen masked-form enumeration machinery). An
independent SMT route with proof objects would (a) CROSS-VALIDATE
that machinery (an independent-instrument agreement check on the
programme's central object), (b) attach checkable proofs to the
extraction itself, and (c) measure the SMT-vs-enumeration cost
crossover — a boundary datum either way. The proof-object
TECHNOLOGY exists (ℚ certificate kernels, entailment/Farkas
certificates); extraction-with-proofs + the crossover does not.

## Prior work and the exact novelty gap (scan 2026-11-24; two
## orchestrator-verified at the abstracts)

1. **JIT-PL Semantics (Duan, Liu, Zhang, Liu, Wang; arXiv
   2510.17622, 2025 — orchestrator-verified first-hand).**
   Guarded-CPWL transducer with budgeted B&B; shared carrier
   "supports region extraction"; minimal prototype, certificates
   per visited subdomain. DELTA: B&B, not an SMT-solver route;
   certificates are property-flavored leaf artifacts, not a
   proof object attesting the extracted complex; no crossover
   measurement.
2. **Proof-Carrying Verification via Rational Certificates
   (Gokavarapu; arXiv 2512.24339, 2026 — orchestrator-verified
   first-hand).** Exact PWL semantics as pattern-indexed
   polyhedra + a small ℚ certificate calculus (entailment +
   Farkas) with a sound/complete proof kernel. DELTA: machinery
   for certified PROPERTY reasoning; the complete region complex
   is never the deliverable; no extraction-cost study.
   TECHNOLOGY TO BUILD ON, not compete with: the H044 probe
   reuses this kernel style for complex-level certificates.
3. **APTP/APTPchecker (NeurIPS 2025).** Verifier-independent
   activation-pattern-tree proofs of DNN UNSAT property queries.
   DELTA: proofs certify property refutation, not a complex.
4. **Balestriero & LeCun (arXiv 2401.11188).** Exact parallel
   enumeration of partition regions (the strong enumeration
   arm). DELTA: no proof objects; compared only vs sampling.
5. **Traversing Local Polytopes (Xu, Vaughan, Chen, Zhang,
   Sudjianto; arXiv 2111.08922).** Complete BFS polytope
   traversal via LP feasibility. DELTA: no proof objects, no
   cost boundary.
   Adjacent: Serra et al. 2018 (exact region COUNTING — a
   number, not the complex); #P-hardness of counting (arXiv
   2505.16716) = the toy-scale justification; Isac et al. 2022
   (Marabou proof production — the proof-producing solver line).

**Verdict: SCOPED-NOVEL.** Every ingredient exists separately —
enumeration without proofs, proofs for property queries, region
tables via B&B — but no published work extracts the complete
canonical region complex on a box via SMT WITH a machine-
checkable proof object attesting the complex, and none measures
the extraction-vs-enumeration cost crossover.

## Cheapest informative test (probe design)

On a small frozen subset (3–5 ν-nets + 2–3 exp-024 cohort nets
+ 1 pencil control), both arms at exact ℚ: (a) the frozen
enumeration machinery's extraction; (b) SMT extraction with
proof objects — each pattern-cell certified nonempty and its
affine term certified correct (entailment/unsat certificates).
The two complexes must AGREE after canonicalization (structure
+ terms) — a machine cross-validation of the programme's central
instrument by an independent method — and per-net CPU time is
measured for both arms. Output: the crossover table + proof-
object sizes. Tooling smoke (solver choice, e.g. a proof-
producing Reluplex/Marabou-lineage solver or Z3 proof logs;
proof-log format) happens at prereg time. Minutes-to-hours
class.

## Support / weaken / refute

Support = the crossover table lands — EITHER direction is a
boundary datum (SMT cheaper on sparse-complex nets, or
enumeration cheaper everywhere; both change the when-is-
exactness-cheap answer) — plus agreement, the first independent
cross-instrument validation of the region machinery. Weaken =
proof production impractical for complex-level statements (a
negative boundary datum: proofs are not cheap — registrable
per §13). Refute = the complexes DISAGREE (an X-class
instrument falsifier: either the machinery or the SMT arm is
wrong; a load-bearing finding either way).

## Broader consequences

Proof-carrying exactness makes interpretability artifacts
trust-transferable (checkable by anyone with the kernel — the
2512.24339 principle applied to extraction, not properties);
the crossover feeds the compute-axis boundary theory §27
sanctions; and the agreement check de-risks every downstream
canonicity claim that rests on the enumeration machinery.

## Binding riders (from the scan; a prereg must carry all)

1. Mandatory citations: 2510.17622, 2512.24339, APTP (NeurIPS
   2025), Isac et al. 2022, 2401.11188, 2111.08922, Serra 2018,
   Montúfar 2014; positioned explicitly as "extraction with
   proofs, distinct from property verification and from count
   bounds".
2. Toy-scale-only scope, justified by #P-hardness of counting
   (2505.16716); no claims beyond measured instances.
3. The SMT arm must be proof-producing (Reluplex/Marabou
   lineage or declared equivalent); the enumeration arm must be
   the strong recursive/BFS algorithm — the frozen masked-form
   machinery qualifies (it is a recursive enumeration, not a
   naive 2^N pattern sweep).
