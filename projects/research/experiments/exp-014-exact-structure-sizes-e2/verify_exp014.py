#!/usr/bin/env python3
"""Post-run adversarial audit; not part of the original registration.

Known functions are derived from literal parameters, not graph output.
All checks use exact rational arithmetic. Run: python3 verify_exp014.py.
"""
import json
import os
from fractions import Fraction as F

import run_exp014 as m


def net(first, second, out):
    return m.rp.Net([2, len(first[1]), len(second[1]), 1],
                    [first, second, out])


def check(name, n, expected):
    r = m.analyze(n)
    assert r['f_regions'] == expected, (name, r)
    assert r['law_all_ok'] and r['bound_all_ok']
    assert r['sandwich_ok'] and not r['anomalies']
    return {'name': name, 'regions': r['f_regions'],
            'paths': r['fd_paths'], 'cells': r['total_cells']}


def main():
    # Cast every literal to Fraction, including adversarial fixtures.
    def exact(n):
        return m.rp.Net(n.sizes, [([[F(x) for x in row] for row in w],
                                   [F(x) for x in b]) for w, b in n.layers])

    fixtures = [
        # Four coincident parents; all next-layer bits also free.
        ('all_zero_double_covers', net(([[0, 0], [0, 0]], [0, 0]),
             ([[0, 0], [0, 0]], [0, 0]), ([[1, 1]], [0])), 1),
        # Crossing x=0 flips TWO first-layer bits, both nonconstant.
        ('proportional_parent_boundaries', net(([[1, 0], [1, 0]], [0, 0]),
             ([[1, 0], [0, 0]], [0, 0]), ([[1, 0]], [0])), 2),
        # Repeated nonzero forms cancel at output: all sides must glue.
        ('dupe_reader_cancellation', net(([[1, 0], [-1, 0]], [0, 0]),
             ([[1, -1], [1, -1]], [0, 0]), ([[1, -1]], [0])), 1),
        ('absolute_value_real_kink', net(([[1, 0], [-1, 0]], [0, 0]),
             ([[1, 0], [0, 1]], [0, 0]), ([[1, 1]], [0])), 2),
        # Tent: two disconnected zero-map regions. A fingerprint alone
        # gives 3 affine labels, but there are 4 connected regions.
        ('tent_disconnected_same_map', net(
             ([[1, 0], [1, 0], [1, 0]], [1, 0, -1]),
             ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [0, 0, 0]),
             ([[1, -2, 1]], [0])), 4),
        ('origin_fiber_overlap', m.e12.net_wdelta(0, 0), 2),
    ]
    checks = [check(name, exact(n), expected) for name, n, expected in fixtures]

    # This detects that wrong expected counts fail (not an always-green gate).
    try:
        check('deliberately_wrong_tent_count', exact(fixtures[4][1]), 3)
    except AssertionError:
        negative_control_rejected = True
    else:
        raise AssertionError('negative control was accepted')

    n48 = m.random_cohort([F(v) for v in (-2, -1, 0, 1, 2)], 150, 1401)[48]
    assert n48.layers[1][0][0] == [F(0), F(0)]
    assert n48.layers[1][1][0] == F(2)
    assert n48.layers[2] == ([[F(1), F(0), F(0)]], [F(0)])
    checks.append(check('R1_48_algebraic_constant_2', n48, 1))

    with open(os.path.join(m.HERE, 'results', 'results.json')) as f:
        data = json.load(f)['results']
    assert data['fiber']['f_regions_equal_2'] == 595
    assert data['fiber']['paths_span'] == [3, 18]
    parents = 0
    for cohort in ('fiber', 'R7', 'R1'):
        s = data[cohort]['summary']
        assert not s['law_violations'] and not s['bound_violations']
        assert s['sandwich_all_ok'] and s['anomaly_nets'] == 0
        parents += s['parents_total']
    assert parents == 2814
    result = {'checks': checks, 'negative_control_rejected': negative_control_rejected,
              'registered_parent_instances': parents,
              'net48_certificate': 'second row-channel constant 2; output selects only it'}
    with open(os.path.join(m.HERE, 'results', 'audit.json'), 'w') as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
