# E18 mathematics review — MAIN-AGENT-SIDE (chunk died silently 2/2)

Status: executed by the main agent per the exp-017 B17 precedent
(review-type chunk, two silent deaths: ses_e10856262ffe… and
ses_e1081d82affe…); independent confirmation chunk E18v2 launched
afterward. Claims under review: analysis.md F-5 + README §2.2
(walls bullet, tie convention) + §5 P-E(iii)/(v).

## A. Necessity (every wall line is required) — SOUND, one
routine repair to the written argument.

As written: "at an interior point of such a face, every other line
is locally constant." Gap: another line ℓ′ could cross the wall
line ℓ exactly AT the chosen face point. Repair (standard): the
face F has infinitely many relative-interior points and only
finitely many are crossings with other lines, so choose x ∈
relint(F) off every other line; then a small ball at x has every
other line constant-signed, contains points b⁺, b⁻ on either side
of ℓ inside the two different-term cells, and b⁺, b⁻ share their
pattern on S∖{ℓ} — one pattern region meeting two pieces:
invalid. Conclusions unaffected; the repair is added to F-5 below.

## B. Sufficiency (the wall set is enough) — SOUND, one repair
(the vertex case).

As written: "a convex region meeting two pieces would have to cross
a wall face." Gap: pieces can touch at a POINT (vertex) with no
shared face. Repair: it suffices that every boundary point y of a
piece lies ON a wall line. Faces: direct. Vertices: the cells at y
form a (half-)fan covering a neighborhood; walking the fan from a
cell inside the piece to one outside, some consecutive pair
straddles the piece boundary and shares a dim-1 edge through y —
a wall face, so a wall line passes through y. Then an open convex
pattern region R containing such a segment point y would contain a
ball meeting both sides of that wall line, contradicting R's
constant strict sign on it. (No cell-pair faces lie on the box
boundary — parents meet on u-lines, same-parent cells on form
lines — so the fan argument holds at box-boundary vertices too.)

## C. Tie-correctness (points ON wall lines) — SOUND.

At x on a wall line: π(x) uses ≥0⟹+. Moving ε from x into the +
side of every tied line (a nonempty sector: crossing lines give a
(+,+) sector; the same-geometric-line case is excluded by
orientation canonicalization) realizes π(x) strictly, so π(x) is
assigned to the piece meeting that sector. If x is interior to a
piece straddling the line, that piece is selected; if x is on a
wall face or crossing, the selected piece's closure contains x,
and f is continuous PWL, so g_P(x) = f(x). All cases correct.

## D. OQ6 conjecture labeling — HONEST.

analysis.md F-5: "conjecture-grade; not proven here — a decision
tree could re-use lines adaptively, and the formal model of OQ6 is
not yet fixed." The caveat is present; open-questions.md OQ6 and
map.md carry the same grade. No overclaim found.

## E. Totality machine-check — COVERED as claimed.

P-E(iii): grid [−4,4]² step 1/2 on all 414 nets (414×289 exact
routed evaluations) + [−M,M]² step 1 on the six; P-E(v): "every
pattern realized at any grid point is assigned … no unassigned
pattern is hit." The run's grid gate fails on any unassigned
pattern (route_eval returns None), and the run passed 6,223/0.

## Verdict

E18 (main-agent-side) VERDICT: PASS — both written-argument gaps
(A, B) are repairable with routine observations that do not change
any conclusion, registered table, or measured verdict; the
repairs are being added to analysis.md F-5 as audit-driven
precision, disclosed in the correction trail.
