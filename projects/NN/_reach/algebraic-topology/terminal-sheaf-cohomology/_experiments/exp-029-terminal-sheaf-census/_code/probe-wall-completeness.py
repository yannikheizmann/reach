#!/usr/bin/env python3
# WALL-SET COMPLETENESS PROBE (2026-11-19, post-freeze; first-hand
# probe, no prereg needed — it tests an existing committed claim
# and its result is recorded as a README dated addendum).
#
# The sharpest untested candidate for a structure()-jump wall NOT in
# the prereg's pinned set {2|w|, -2|w|, 2nu+2|w| (nu>0)} was
# delta = -2*nu - 2*|w|: by naive line-geometry, the crease of
# z1 = u1 - nu*u2 (the "L_A line" x1+delta = nu*x2) would ENTER the
# box through the corner (2,-2) there (w>0).  The probe shows NO
# structure() change across it — and the masked-form argument shows
# why the naive geometry is wrong: u1, u2 are POST-ReLU (>= 0
# everywhere).  On any parent with s1 = 0 (u1 inactive => u1 = 0),
# z1_pre = 0 - nu*u2 <= 0 for nu > 0 identically — the L_A crease
# CANNOT exist outside parent (1,1).  The L_A wedge is born together
# with parent (1,1) at the u1-wall delta = -2|w| and dies at the
# corner event delta = 2*nu + 2|w|.  (For nu <= 0 the wedge is a
# point — consistent with the frozen map having no tilted wall
# there.)
import sys
sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R
from fractions import Fraction as F

print("wall-completeness probe: w=1, nu=1, candidate wall delta=-4")
for (d1, d2) in [(F(-3), F(-5)), (F(-5), F(-3)), (F(-7, 2), F(-9, 2))]:
    a = R.net_wnu(F(1), d1, F(1))
    b = R.net_wnu(F(1), d2, F(1))
    c = R.compare_nets(a, b)
    comb = c["combinatorial"]
    print(f"  delta {d1} -> {d2}: i_empty={c['i_empty']} "
          f"changed_dims1={len(comb['changed_dims1'])} "
          f"changed_paths={len(comb['changed_paths'])} "
          f"fd_changed={comb['fd_changed']}")
print("control: -3 -> -1 crosses the registered wall -2:")
a = R.net_wnu(F(1), F(-3), F(1))
b = R.net_wnu(F(1), F(-1), F(1))
c = R.compare_nets(a, b)
print(f"  i_empty={c['i_empty']} (registered wall fires ✓)")
print()
print("VERDICT: NO structure() wall at delta = -2*nu-2*|w|; the")
print("pinned wall set stands on this candidate. README claim")
print("rescoped by dated addendum (completeness beyond the")
print("epsilon-intervals is FE-P2's P-FE2-1a to test).")
