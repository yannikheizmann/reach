# H040 — Exact affine input-symmetry discovery via wall-arrangement automorphisms (embryonic; scan-cleared)

**Status:** EMBRYONIC (registered 2026-11-23; rule-16 scan LANDED —
verdict SCOPED-NOVEL, five nearest works first-hand, below).
Family: GROUP THEORY / symmetry discovery — OUTSIDE the
exact-representation family (the §28 rule 14 mandate; F-G).

## Plain-language question (§30 rule 22)

**"Does a trained network's function have exact input
symmetries — mirrorings or swaps of the inputs that leave the
output EXACTLY unchanged — and can we find ALL of them by
checking which swaps preserve the network's wall structure, so
we can evaluate once per symmetric copy and store only one
copy?"** Goal property: INTERPRETABILITY (the function's
symmetry group is a crisp global summary) + COMPUTE (evaluate
once per orbit) + STORAGE (store the quotient). Scale: toy
probe (the frozen families + exp-024 cohort), real-net leg the
aspiration (any net whose canonical wall set the machinery can
compute).

## Central insight

The **function-side canonical wall set** (the F-A object: the
pruned wall locus that any two equal-function nets share —
canonical, implementation-independent) is a complete-enough
invariant that any exact affine symmetry of f on the box must
map the wall locus to itself with matching induced affine
pieces. Therefore symmetry DISCOVERY is not a learning
problem: it is a finite combinatorial enumeration (affine maps
of the box to itself — start with the signed-permutation group,
finite) filtered by wall-locus preservation and verified by
exact piece equality. Every discovered symmetry carries an
exact certificate; absence is certified by exhausting the
candidate group.

## Prior work and the exact novelty gap (scan, first-hand 2026-11-23)

1. **Grigsby, Lindsey, Rolnick, "Hidden Symmetries of ReLU
   Networks", ICML 2023 (PMLR 202:11734)** — parameter-space
   symmetries (θ-redundancy) via fold-set geometry; generic
   nets have none beyond neuron permutation/rescaling. DELTA:
   they study parameter redundancy for one f; we discover
   INPUT-space symmetries of f itself — same geometric toolkit
   (bent hyperplanes), different object and algorithm. Their
   caveat adopted below as a design rule.
2. **Soleymani, Tahmasebi, Jaillet, Jegelka, arXiv:2609.07031
   (COLT 2026)** — polynomial-time discovery of exact
   invariances FROM DATA over a subgroup lattice. DELTA:
   statistical discovery from samples; we discover from the
   net's internal combinatorial structure with exact symbolic
   verification — no data access needed.
3. **Hu, Li, Lin, LieSD, arXiv:2410.09841 (Neural Networks
   2025)** — recovers continuous Lie symmetry generators
   numerically via gradients of the trained net. DELTA: Lie
   (continuous) and numeric; we recover discrete exact affine
   maps combinatorially with equality certificates.
4. **Santos-Escriche, Lin, Jegelka, LieAugmenter,
   arXiv:2506.03914** — learns continuous symmetries DURING
   training via augmentations. DELTA: discovery-by-training vs
   our discovery-by-enumeration after training, exact.
5. **Otto et al., JMLR 26 (24-1315)** — unified optimization
   framework incl. symmetry-discovery losses over trainable
   group actions. DELTA: nonconvex approximate optimization vs
   our finite complete search + exact verification.

**Verdict: SCOPED-NOVEL.** The problem is actively worked; the
mechanism + guarantee (arrangement-automorphism discovery over
the FUNCTION-side canonical fold set, finite search, exact
certificates) appears unpublished. **Design rule from the scan
(Grigsby et al. caveat, binding):** the search must use the
function's canonical fold set on the box — never the
parameter-level arrangement, which can misrepresent f.

## Assumptions

Box domain; the frozen wall machinery computes the canonical
function-side wall locus + per-region pieces (standing asset);
candidate group = affine maps of the box to itself (start
discrete: signed coordinate permutations; continuous families
out of scope for the first probe).

## Expected failure cases

(1) Generic and most TRAINED nets have no nontrivial exact
input symmetries → the exploitation axis nulls at toy scale
(an honest result: input-side genericity, the Grigsby
genericity claim measured on trained nets). (2) Symmetric-task
nets have only APPROXIMATE symmetries (exactness is
measure-zero) — salvageable instrument: the DISTANCE to
symmetry (how far the wall locus bends from symmetric). (3)
Wall-preservation alone admits false candidates — handled by
the exact piece-equality stage.

## Cheapest informative test (probe design)

(a) POSITIVE CONTROLS first: hand-constructed nets with known
exact input symmetries on the box (f depending only on x1+x2;
|x1−x2| constructions) — the discovery must find exactly the
right group, nothing more. (b) Then the frozen 408-net family +
the exp-024 trained cohort: count exact symmetries per net.
Minutes-class, exact ℚ.

## Support / weaken / refute

Support = positive controls discovered exactly; any trained-net
symmetry found (would be a new trained-scale law connecting
training to exact function structure — the F-G anchor
candidate). Weaken = function-side vs parameter-side
discrepancies mishandled. Refute = wall-preservation + piece
equality failing to certify f∘A = f (would falsify the
completeness premise — unlikely: exact piece equality on
overlapping cells IS equality on the box).

## Broader consequences

A symmetry-discovery instrument with exact certificates feeds
H042 (a symmetry is a self-dedup), the canonical-form storage
lane (quotient forms), and interpretability (the function's
group as a global summary). If trained nets DO carry exact
symmetries (e.g. induced by data augmentation), the
once-per-orbit compute and quotient-storage legs open.

## P1 results (run of record landed 2026-11-24 06:03 CET,
## adjudicated first-hand same day; finalization-regime
## landing per the user's 2026-11-24 order)

Run of record: 457 nets (4 controls + 36 trained + 9 random +
408 ν-family), fallback=false, 3656 candidate tests, wall
70433 s (DATED ENVELOPE AMENDMENT #1 governs; no pathology;
output gate 119 lines ≤ 150 ✓). P-DET: the two production
passes' event streams identical (56 recall events × 2 = 112
battery FAILs, verified against the flushed pass-1/pass-2
streams mid-run and the final tally).

**X-S40 FIRES BY THE LETTER** — the frozen bar demands 0
recall failures; 56 measured (all 8 recall nets × 7 non-id
elements). **Diagnosed BENIGN, first-hand**
(audits/h040-input-symmetry-discovery/diagnose-recall-ps40.py
+ the full 45-net roster diagnose-recall-output.txt — the
roster file itself commits at the finalization close, after
its last nets print): every
recall net is FUNCTION-CONST with a NONEMPTY stored wall-line
set; R.build stores walls unclipped, so stage-1's
line-preservation test fails on out-of-box lines while
stage-2 correctly certifies the full B₂ group (const_class:
16 nets, all_full_B2=true; the S=∅ const nets read "both"
via vacuous stage-1). The bar's "mathematically impossible"
phrasing presupposed a nonempty IN-BOX fold locus — a
definitional gap in the frozen bar, NOT a certificate defect;
the certificate is unfalsified (controls byte-exact). Never
silently reclassified: a successor re-run requires the
const-class recall exemption amendment (noted in the
skeleton's landing note; NOT authored — instrument work is
halted by the user's finalization order).

**K-S40 (the scientific reading, delivered):** every
nonconst trained net has a TRIVIAL B₂ group (finds=[]; all 22
per_trained_group_sizes = 1); random cohort 0 nontrivial; the
ν-family's designed {id, neg1} groups confirmed 408/408
(histogram {2: 408}); fold-set filter precision measured:
816 ν-class stage-1-only false candidates at min
distance-to-symmetry 2 (neg2/neg12 — the coarse-fold-line
class the design predicted); controls byte-exact (C-SWAP
{id,swap}, C-ABS1 four sign flips, C-ABS2 all eight, C-NEG
trivial). SCOPE: B₂ genericity on this toy corpus only; no
Aff(2) claim; the orbit/quotient-storage legs stay CLOSED
(the trained-scale exact-symmetry anchor is null at toy
scale). Confusion closes exactly: ν 408×8 tests → both 816 +
s1_only_false 816 + neither 1632; O/R+CTRL 49×8 → both 116 +
neither 220 + recall 56; total 3656.

Decision changed (rule 21): the strand's trained-scale anchor
is null; the instrument stands certified on controls + the
designed family; no successor work is opened by this landing.
