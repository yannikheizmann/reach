# exp-016 B16: adversarial Claim-A search (main-agent run)

Executed main-agent-side after 3 silent chunk failures.
Claim A: no eps2 != 0 flip is T2-admissible (full level,
any parent-map) in the fully-cutting [2,2,2,1] W1=I class
unless the flipped row is form-vanishing at every parent
or in a duplicate group. REFUTATION = T1+T2-passing flip
with ALL flipped rows non-exempt.

candidates: 630 unique specs across classes C1-C5
out-of-class (dims1 not all 2): 0
no T1+T2-passing eps2 != 0: 615
T1+T2-passing flips, all flipped rows exempt: 0
REFUTATIONS: 15

REFUTES C5  b1=(1, 1) rows=(((1, -1), 0), ((1, 1), 0)) outw=(0, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(1, 1) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 0) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(1, 1) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(1, -1) rows=(((1, -1), 0), ((1, 1), 0)) outw=(0, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(1, -1) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 0) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(1, -1) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(Fraction(1, 2), Fraction(1, 2)) rows=(((1, -1), 0), ((1, 1), 0)) outw=(0, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(Fraction(1, 2), Fraction(1, 2)) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 0) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(Fraction(1, 2), Fraction(1, 2)) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(Fraction(3, 2), Fraction(1, 2)) rows=(((1, -1), 0), ((1, 1), 0)) outw=(0, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(Fraction(3, 2), Fraction(1, 2)) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 0) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(Fraction(3, 2), Fraction(1, 2)) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(Fraction(-3, 2), Fraction(1, 2)) rows=(((1, -1), 0), ((1, 1), 0)) outw=(0, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(Fraction(-3, 2), Fraction(1, 2)) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 0) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]
REFUTES C5  b1=(Fraction(-3, 2), Fraction(1, 2)) rows=(((1, -1), 0), ((1, 1), 0)) outw=(1, 1) tuple=((0, 0), (1, 0), (1, 0), (0, 1)) rowclass=[(False, False, False), (False, False, False)]

VERDICT: REFUTED
