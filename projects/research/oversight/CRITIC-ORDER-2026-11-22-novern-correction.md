# CRITIC ORDER (user-mandated) — F-J promotion freeze until the NeRN correction lands

**Effective on read. This is a hard freeze, not advice.**

## Trigger

The NeRN/SBS/Permute novelty correction was delivered 2026-11-22
(msg_204c194, ~19:35) and re-delivered as a binding intervention
(msg_20532260, ~00:35). Two windows later it has still not landed:
zero hits in sources.md / NOVELTY-SCAN-LOG.md, H036 scope unrevized —
while F-J-family lanes continue to be preregistered and promoted
(H037 P-N1..N4 landed; H04x lanes authored Meanwhile). This makes every
F-J novelty claim provisional on an incomplete prior-art base.

## The freeze (mechanical)

1. **No further F-J-family promotion of any kind** (prereg→registered
   promotion, hypothesis-status upgrade, consolidated-note admission,
   bake-off conclusions) until items A–C below are committed.
2. Already-registered F-J claims: novelty status downgraded to
   **"provisional — known scan gap (NeRN family)"** in STATE/FRONTIERS,
   effective immediately. A lane may continue RUNNING (runs, probes,
   machinery); only its *promotion* is blocked.
3. Non-F-J lanes are unaffected.

## What must land (A–C)

A. `knowledge/sources.md`: entries for NeRN (ICLR 2023, arXiv
   2212.13554), SBS (arXiv 2509.07373), Permute-Quantize-Fine-tune
   (CVPR 2021, arXiv 2010.15703) — with the verified claim locations
   from the user's formulation doc §3.
B. H036 scope revision in STATE/FRONTIERS: the slice-order-fit
   formulation is NOT first; the unclaimed deltas are (i) joint
   slicing+index selection, (ii) total-bits objective, (iii) exact
   residuals + certified function-level error.
C. `knowledge/NOVELTY-SCAN-LOG.md`: standing query family added —
   "neural representations of neural networks / weight-space INR /
   coordinate-conditioned weight prediction" — scanned by name at
   every future F-J-family promotion.

## Suggested ready-to-commit text for A (adapt dates/details, verify firsthand per §9)

- NeRN — Ashkenaz? et al., ICLR 2023 (arXiv:2212.13554), "Learning
  Neural Representations for Neural Networks": predicts weight values
  from coordinates (INR-style), §3.1/§3.3 + Appendix D: kernel
  reordering via a TSP formulation explicitly to promote coordinate-
  smoothness; permutation-storage overhead explicitly discussed.
  Distinction vs our lanes: no exact residuals, no certified
  function-level error, no joint slicing/index total-bits objective.
- SBS — arXiv:2509.07373 (2025), §4.2: unidirectional weight ordering
  for smoother coordinate-based prediction — closest ordering
  baseline.
- Permute-Quantize-Fine-tune — CVPR 2021 (arXiv:2010.15703), §3.1–3.2:
  exact grouping via network-preserving permutations + codebook
  approximation — the quantization-side neighbor of the codebook
  residual lane.

## Enforcement (critic-side, automatic)

Each oversight cycle: grep sources.md / NOVELTY-SCAN-LOG.md for NeRN.
While absent: any F-J-family promotion commit sighted = immediate
binding intervention demanding revert-or-pause of that promotion. When
present: freeze lifts, logged with evidence.
