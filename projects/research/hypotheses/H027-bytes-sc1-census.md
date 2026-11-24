# H027 — The bytes_SC1 census: the byte cost of the canonical SC1 Kahlert–Chua global form (wave-4 candidate W4-7; record opened 2026-11-21 afternoon at the λ112 seed-test adjudication, per the declared wave-4 record-creation convention)

**Status: SEED-TESTED — MIXED (the closing datum landed; H006's
storage-shape question CLOSES at this scope).** Family: storage
measurement. λ-number: λ112 (unit 128). Audit:
audits/lambda112-bytes-sc1-census/ (report.md — skeleton d4aa28f
frozen before any run; results 0f38bcf; adjudicated ACCEPT after
full orchestrator re-run, byte-matching).

## The object

**bytes_SC1(N):** the serialized byte cost of the
SC1-normalized Kahlert–Chua global form per net (the λ103
canonical-at-3-flats convention: the det-class d with s(φ) = d),
under the declared FING encoding, compared against the frozen
columns bytes_region (exp-050/exp-051, agreeing 28/28) and
bytes_mom_W (H014's pinned zeroth-W-moment fingerprint, 25–33
bytes).

## Seed-test results (λ112, adjudicated)

- **BAR-SC1-LEAN: 0/28; BAR-SC1-FAT: 0/28 → MIXED (the
  preregistered third branch).**
- **THE CLOSING DATUM — the canonical form is UNIFORMLY leaner
  than the region representation: 28/28**, bytes_SC1 85–180
  (median 141) vs bytes_region 304–904 (median 656); per-net
  ratio 0.175–0.306, median **0.211** — the SC1 global form costs
  ≈ 21% of the piece table's bytes, with the margin tracking
  complexity (the region model's 2^n routing table inflates
  superlinearly; the SC1 coefficient count grows as 3 + n + Σδ).
  **Convention-stable:** SC1-16 < region also 28/28 under the
  A-UNI16 neutral encoding; line-gcd normalization moves the
  cohort total by 1 byte.
- **The fingerprint gap, honestly framed:** every moment
  fingerprint is cheaper (25–33 bytes) but buys NO evaluation of
  f — the 3.1–6.9× gap is the price of a representation over a
  fingerprint (apples-to-oranges, recorded not adjudicated).
- **Verification:** V1–V7 all PASS (19 s, exact): both serializers
  agree on every count; the frozen moments reproduced by an
  independent moment engine 28/28; positive controls exact
  (β_SC1 = 1/2 and −1/2); no k ≥ 4 flats, no fallbacks, no solve
  failures. Three machinery bugs were caught by the battery's own
  assertions BEFORE any bar was read, all recorded in the dated
  log (parallel-distinct false-fire; comma double-count; 2×
  centroid divisor).

## Honest scoping

Cohort scope: the exp-038 28-net LCG cohort (M = 47/3 … 595/2,
all certified boxes containing W = [−4,4]²; kink-escape 0/28);
encoding-convention sensitivity reported alongside (the ratio
band 0.175–0.306 is the invariant claim; absolute byte counts
are convention-bound). H006's own jump-sheaf comparison is a
different accounting (recorded as context in the audit).

## Nearest works (scan-grade; §29 owed before any FINDING)

H006 (the incumbent storage question this closes); H014/exp-050
(the frozen columns); Kahlert–Chua (the global form itself);
λ103 (the SC1 convention). A byte census of a canonical global
form vs a region table on a frozen NN cohort is not made by any
engaged source — scan-grade verdict, re-audit owed.

---

## DATED §29 GATE LAYER (per λ116, adjudicated 2026-11-21 afternoon): PASSED — BAR-NOVEL; H006's closing datum is citable at FINDING-eligible scope

The §29 re-audit engaged the representation-size literature
first-hand (the Kahlert–Chua ERL M89/32 in-repo verified text —
l.281–288: the global form CLAIMS to "contain the minimal
number of parameters" and NAMES the "table of matrices" contrast
WITHOUT MEASURING either; Drammis 2403.00860; OpenBox KDD 2018 —
region/LLC counts without global-form byte comparison; SyReNN
1908.06223; Darwiche–Marquis JAIR 17 — Boolean succinctness
theory without NN instantiation; RRS in-repo): **no engaged
source MEASURES byte cost of a canonical global PWL form vs a
region table on a defined NN cohort with exact machinery and
declared encoding sensitivity.** Kahlert–Chua's minimality
CLAIMS are credited as the theoretical backdrop the census
finally MEASURES (and partially vindicates: the SC1 form at ≈21%
of region bytes, uniform 28/28).
