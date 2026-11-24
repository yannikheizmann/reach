from fractions import Fraction as F
import itertools, random

# ---------- core: affine maps on box B=[-2,2]^2 in (w,x2) ----------
# affine represented as (c0, c1, c2): value = c0 + c1*w + c2*x2
def ev(p, a): return a[0] + a[1]*p[0] + a[2]*p[1]
def sub(a,b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])

CORNERS = [(F(-2),F(-2)),(F(2),F(-2)),(F(-2),F(2)),(F(2),F(2))]

# ---------- census ----------
def census(f, g):
    h = sub(f,g)  # h = h0 + h1 w + h2 x2
    vals = [min(ev(c,f),ev(c,g)) for c in CORNERS]
    h0,h1,h2 = h
    if h1==0 and h2==0:
        return max(vals)  # f-g constant (zero or nonzero): corners alone
    # ridge: h1 w + h2 x2 = -h0 ; intersect with box boundary
    pts=[]
    for wq in (F(-2),F(2)):        # edges w=const
        if h2!=0:
            x2=(-h0-h1*wq)/h2
            if abs(x2)<=2: pts.append((wq,x2))
    for xq in (F(-2),F(2)):        # edges x2=const
        if h1!=0:
            w=(-h0-h2*xq)/h1
            if abs(w)<=2: pts.append((w,xq))
    if not pts:
        return max(vals)  # ridge misses B entirely
    # unique points
    pts = sorted(set(pts))
    # endpoints of the segment: extreme along direction (h2,-h1) (perp to normal)
    if len(pts)>1:
        key = lambda p: p[0]*h2 - p[1]*h1
        ends = [min(pts,key=key), max(pts,key=key)]
    else:
        ends = pts  # degenerate: line touches box at a single point (corner)
    for p in ends:
        assert ev(p,f)==ev(p,g)
        vals.append(ev(p,f))
    return max(vals)

# ---------- independent LP: max v s.t. (w,x2) in B, f>=v, g>=v ----------
# constraints as (c_w, c_x, c_v, d) meaning c_w w + c_x x + c_v v + d <= 0
def lp_maxmin(f,g):
    cons=[]
    for s in (1,-1):
        cons.append((F(s),F(0),F(0),F(-2)))   # +-w<=2
        cons.append((F(0),F(s),F(0),F(-2))) # +-x<=2
    # v - f <= 0  -> -f1 w - f2 x + v - f0 <= 0
    cons.append((-f[1],-f[2],F(1),-f[0]))
    cons.append((-g[1],-g[2],F(1),-g[0]))
    best=None
    for trio in itertools.combinations(range(6),3):
        M=[[cons[i][0],cons[i][1],cons[i][2],-cons[i][3]] for i in trio]
        sol=solve3(M)
        if sol is None: continue
        w,x,v=sol
        if all(c[0]*w+c[1]*x+c[2]*v+c[3]<=0 for c in cons):
            if best is None or v>best: best=v
    return best

def solve3(M):
    # 3x3 exact Gaussian elimination; returns (w,x,v) or None
    A=[row[:] for row in M]
    n=3
    for col in range(n):
        piv=next((r for r in range(col,n) if A[r][col]!=0),None)
        if piv is None: return None
        A[col],A[piv]=A[piv],A[col]
        pv=A[col][col]
        A[col]=[e/pv for e in A[col]]
        for r in range(n):
            if r!=col and A[r][col]!=0:
                fac=A[r][col]
                A[r]=[A[r][j]-fac*A[col][j] for j in range(n+1)]
    return (A[0][n],A[1][n],A[2][n])

# ---------- chart specialization ----------
def chart_fg(t, alpha,beta,a,bp,c2,d2,k):
    # f = -(1+alpha t) w + c2 t x2 + t a ; g = -k beta t^2 + bp t w + d2 t x2
    f=(t*a, -(1+alpha*t), c2*t)
    g=(-k*beta*t*t, bp*t, d2*t)
    return f,g

def ridge_ABC(t, alpha,a,bp,c2,d2,k,beta):
    A = -(1+(alpha+bp)*t)
    B = (c2-d2)*t
    C = -(a*t + k*beta*t*t)  # = -t(a + k*beta*t)
    return A,B,C

def check_ridge_identity(f,g,A,B,C,t):
    # f-g should equal A w + B x2 - C
    h=sub(f,g)
    return h[1]==A and h[2]==B and h[0]==-C

# ---------- report helpers ----------
results=[]
def rep(name, cond, detail=""):
    results.append((name, cond, detail))

# ============ TASK 1: stress test ============
random.seed(12345)
rnd = lambda n: F(random.randint(-n*4, n*4), random.randint(1,4))
def rand_aff(n=4):
    return (rnd(n), rnd(n), rnd(n))

mismatches=0; ntests=0
def test(f,g,label=""):
    global mismatches,ntests
    c=census(f,g); l=lp_maxmin(f,g)
    ntests+=1
    if c!=l:
        mismatches+=1
        print("MISMATCH", label, f, g, "census",c,"lp",l)

for i in range(120):
    test(rand_aff(), rand_aff(), label=f"rand{i}")

# degenerate classes
# f-g nonzero constant
test((F(3),F(1),F(2)),(F(1),F(1),F(2)))
test((F(0),F(1),F(1)),(F(-5),F(1),F(1)))
# f=g
test((F(1),F(2),F(3)),(F(1),F(2),F(3)))
# f-g = w (vertical ridge w=0 through box)
test((F(0),F(1),F(0)),(F(0),F(0),F(0)))
# ridge parallel to a box side: f-g = x2 - 1 (horizontal ridge x2=1)
test((F(0),F(0),F(1)),(F(-1),F(0),F(1)))
# f-g = x2 - 5: ridge misses box
test((F(0),F(0),F(1)),(F(-5),F(0),F(1)))
# ridge through box corner: f-g = w + x2 + 4 (zero at (-2,-2))
test((F(0),F(1),F(1)),(F(-4),F(1),F(1)))
# constant ridge values: f-g = w, f = 7 - w + x2 (f constant =7 on w=0... f on ridge w=0: 7+x2 not const)
# make f constant on ridge: f-g = w; f = 3 - 2*w + 0*x2 -> on w=0 f=3 constant
test((F(3),F(-2),F(0)),(F(3),F(-3),F(0)))
# near-degenerate: ridge almost parallel, almost through corner
for i in range(40):
    f=rand_aff(8); g=rand_aff(8)
    h=sub(f,g)
    # force near-degenerate coefficients: tiny
    h=(rnd(8), F(random.randint(-4,4), 16), F(random.randint(-4,4),16))
    f=(rnd(8),rnd(8),rnd(8)); g=(f[0]-h[0],f[1]-h[1],f[2]-h[2])
    test(f,g,label=f"near{i}")
# ridge exactly hitting a corner with nonzero slope
test((F(2),F(1),F(1)),(F(0),F(0),F(0)))   # ridge w+x2=-2 through (-2,0)&(0,-2)
# f-g = -w - 2 : ridge w=-2 = box side
test((F(0),F(-1),F(0)),(F(2),F(0),F(1)))

print(f"TASK1: {ntests} instances, {mismatches} mismatches")
rep("Task1 lemma stress test", mismatches==0, f"{ntests} instances (random + degenerate classes), all census==LP")

# ============ TASK 2: ridge identity ============
# re-derive: f-g = -(1+alpha t)w - bp t w + (c2-d2)t x2 + t a + k beta t^2
#            = -(1+(alpha+bp)t) w + (c2-d2)t x2 + t(a + k beta t^2)
# line: A w + B x2 = C with A=-(1+(alpha+bp)t), B=(c2-d2)t, C=-t(a+k beta t^2)
id_ok=True
for i in range(200):
    t=rnd(3); alpha=rnd(3); beta=rnd(3); a=rnd(3); bp=rnd(3); c2=rnd(3); d2=rnd(3); k=rnd(3)
    f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
    A,B,C=ridge_ABC(t,alpha,a,bp,c2,d2,k,beta)
    if not check_ridge_identity(f,g,A,B,C,t): id_ok=False; print("ridge identity fail",t,alpha,beta,a,bp,c2,d2,k)
rep("Task2 ridge identity", id_ok, "re-derived f-g = -(1+(alpha+bp)t)w + (c2-d2)t x2 + t(a+k*beta*t^2); matches A,B,C as registered (200 random exact checks)")

# ============ TASK 3: master-law reproduction ============
GRID=(F(-1,2),F(-1,4),F(1,4),F(1,2))
tables = {
 "X1":((-1,-1,1,-1,1,0,1),(F(5,16),F(3,32),F(9,16),F(5,4))),
 "X2":((-1,-1,3,-1,1,0,1),(F(1,16),F(1,96),F(9,16),F(5,4))),
 "X3":((0,-1,3,-1,1,0,1),(F(0),F(0),F(9,16),F(5,4))),
 "X4":((0,-1,1,-1,1,0,1),(F(1,3),F(1,10),F(9,16),F(5,4))),
 "X5":((-1,-1,1,0,1,0,2),(F(1,2),F(1,8),F(1,8),F(1,2))),
 "X6":((-1,-1,1,-1,0,1,1),(F(13,16),F(41,96),F(17,16),F(3,2))),
 "X7":((-1,-1,1,-1,0,-1,1),(F(13,16),F(41,96),F(17,16),F(3,2))),
 "D18":((-1,-1,1,-1,0,0,1),(F(1,16),F(1,96),F(9,16),F(5,4))),
 "D23":((0,-1,1,-1,0,0,1),(F(0),F(0),F(9,16),F(5,4))),
 "BC1":((-1,-1,1,-1,1,1,1),(F(17,16),F(49,96),F(17,16),F(9,4))),
 "BC2":((-1,-1,1,-1,-1,1,1),(F(9,16),F(11,32),F(17,16),F(11,8))),
 "H0":((0,-1,1,-2,1,1,1),(F(7,8),F(11,24),F(25,16),F(13,4))),
 "H1":((0,-1,1,-2,1,-1,1),(F(-1,8),F(1,8),F(25,16),F(19,8))),
 "CEx":((0,0,-4,-4,8,4,1),(F(8),F(7,2),F(4),F(8))),
}
master_ok=True
for name,(params,reg) in tables.items():
    alpha,beta,a,bp,c2,d2,k=params
    for t,r in zip(GRID,reg):
        f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
        c=census(f,g); l=lp_maxmin(f,g)
        ok = (c==r) and (l==r)
        if not ok:
            master_ok=False
            print(f"MASTER MISMATCH {name} t={t}: census={c} lp={l} registered={r}")
rep("Task3 master-law tables (census & LP vs registered)", master_ok,
    "X1-X7,D18,D23,BC1,BC2,H0,H1,CEx at t=-1/2,-1/4,+1/4,+1/2")

# geometry/dominance claims
def geo(name,t,alpha,beta,a,bp,c2,d2,k):
    return ridge_ABC(t,alpha,a,bp,c2,d2,k,beta)

# BC1 at t=+1/2: A=B=0, f-g = +1/4 constant => min = g; value 9/4 at (-2,2)
alpha,beta,a,bp,c2,d2,k=(-1,-1,1,-1,1,1,1)
t=F(1,2); f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
h=sub(f,g)
bc1_ok = (h[1]==0 and h[2]==0 and h[0]==F(1,4))
# min(f,g)=g since f-g>0 => g smaller; max of g on box: g = -k beta t^2 + bp t w + d2 t x2
gmax = g[0] + abs(g[1])*2 + abs(g[2])*2
bc1_ok = bc1_ok and (gmax==F(9,4)) and (ev((F(-2),F(2)),g)==F(9,4)) and (lp_maxmin(f,g)==F(9,4)) and (census(f,g)==F(9,4))
rep("BC1 A=B=0 at t=+1/2: f-g=+1/4, min=g, value 9/4 at (-2,2)", bc1_ok)

# H0 at +1/2: A=B=0, value 13/4
alpha,beta,a,bp,c2,d2,k=(0,-1,1,-2,1,1,1)
t=F(1,2); f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
h=sub(f,g); A,B,C=geo("H0",t,alpha,beta,a,bp,c2,d2,k)
h0_ok = (A==0 and B==0)
# find max of min: LP
h0_ok = h0_ok and lp_maxmin(f,g)==F(13,4) and census(f,g)==F(13,4)
rep("H0 A=B=0 at t=+1/2, value 13/4", h0_ok)

# H1: constant ridge at t=-1/2, both endpoints -1/8; horizontal ridge x2=-1/4 at +1/2, value 19/8; corner 25/16 at +1/4
alpha,beta,a,bp,c2,d2,k=(0,-1,1,-2,1,-1,1)
t=F(-1,2); f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
h=sub(f,g)  # h = -(1-2t)w + 2t x2 + t(1 - t^2)... check
# ridge endpoints
def ridge_endpoints(f,g):
    h=sub(f,g); h0,h1,h2=h
    pts=[]
    for wq in (F(-2),F(2)):
        if h2!=0:
            x2=(-h0-h1*wq)/h2
            if abs(x2)<=2: pts.append((wq,x2))
    if h2!=0 and h1!=0:
        for xq in (F(-2),F(2)):
            w=(-h0-h2*xq)/h1
            if abs(w)<=2: pts.append((w,xq))
    pts=sorted(set(pts))
    key=lambda p: p[0]*h2 - p[1]*h1
    if len(pts)>=2: return [min(pts,key=key),max(pts,key=key)]
    return pts
ends=ridge_endpoints(f,g)
h1_ok = len(ends)==2 and all(ev(p,f)==F(-1,8) and ev(p,g)==F(-1,8) for p in ends)
t=F(1,2); f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
A,B,C=geo("H1",t,alpha,beta,a,bp,c2,d2,k)
# A = -(1+(0-2)*1/2)=0, B=(1-(-1))*1/2=1, C=-1/2*(1 - 1/4)= -3/8 -> x2 = C/B = -3/8?? wait B=1, x2* = C/B
h1_ok = h1_ok and (A==0 and B==1 and C/B==F(-1,4))
h1_ok = h1_ok and lp_maxmin(f,g)==F(19,8) and census(f,g)==F(19,8)
t=F(1,4); f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
# corner at +1/4: value 25/16 should be a corner min
h1_ok = h1_ok and max(min(ev(c,f),ev(c,g)) for c in CORNERS)==F(25,16)
rep("H1 constant ridge (-1/8 both endpoints) at -1/2; horizontal x2=-1/4 at +1/2 (19/8); corner 25/16 at +1/4", h1_ok)

# BC2: horizontal ridge x2=1/4 at +1/2 value 11/8; ridge at -1/2,-1/4,+1/2; corner 17/16 at +1/4
alpha,beta,a,bp,c2,d2,k=(-1,-1,1,-1,-1,1,1)
bc2_ok=True
for t in GRID:
    f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
    A,B,C=geo("BC2",t,alpha,beta,a,bp,c2,d2,k)
    bc2_ok = bc2_ok and check_ridge_identity(f,g,A,B,C,t)
t=F(1,2); A,B,C=geo("BC2",t,alpha,beta,a,bp,c2,d2,k)
bc2_ok = bc2_ok and (A==0 and C/B==F(1,4))
t=F(1,2); f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
bc2_ok = bc2_ok and lp_maxmin(f,g)==F(11,8)
t=F(1,4); f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
bc2_ok = bc2_ok and max(min(ev(c,f),ev(c,g)) for c in CORNERS)==F(17,16)
# ridge exists at -1/2,-1/4,+1/2 (A,B not both zero)
for t in (F(-1,2),F(-1,4),F(1,2)):
    A,B,C=geo("BC2",t,alpha,beta,a,bp,c2,d2,k)
    bc2_ok = bc2_ok and not (A==0 and B==0)
rep("BC2 horizontal ridge x2=1/4 at +1/2 (11/8); ridge at -1/2,-1/4,+1/2; corner 17/16 at +1/4", bc2_ok)

# CEx: corner-dominated at +1/4 (4 > crossing-line max 3); ridge point (3/2,-2) f=g=7/2 at -1/4;
#      ridge-corner touches at +-1/2 with f=g=8 at (2,-2) resp (-2,2)
alpha,beta,a,bp,c2,d2,k=(0,0,-4,-4,8,4,1)
cex_ok=True
t=F(1,4); f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
cornermax=max(min(ev(c,f),ev(c,g)) for c in CORNERS)
ends=ridge_endpoints(f,g)
crossmax=max(ev(p,f) for p in ends)
cex_ok = cex_ok and cornermax==4 and crossmax==3 and cornermax>crossmax
cex_ok = cex_ok and lp_maxmin(f,g)==4
t=F(-1,4); f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
p=(F(3,2),F(-2))
cex_ok = cex_ok and ev(p,f)==F(7,2) and ev(p,g)==F(7,2) and lp_maxmin(f,g)==F(7,2)
for t,corner in ((F(-1,2),(F(2),F(-2))),(F(1,2),(F(-2),F(2)))):
    f,g=chart_fg(t,alpha,beta,a,bp,c2,d2,k)
    ends=ridge_endpoints(f,g)
    cex_ok = cex_ok and corner in ends and ev(corner,f)==8 and ev(corner,g)==8 and lp_maxmin(f,g)==8
rep("CEx corner-dominance 4 > crossing-line max 3 at +1/4; ridge (3/2,-2) f=g=7/2 at -1/4; ridge-corner touches (2,-2)/(-2,2) with f=g=8 at -1/2/+1/2", cex_ok)

print()
allok=True
for name,ok,detail in results:
    print(("VERIFIED  " if ok else "FAILED   ")+name+("" if ok else "  << "+detail))
    allok = allok and ok
print()
print("OVERALL:", "ALL VERIFIED" if allok else "FAILURES PRESENT")
