# Exact pure-NE search for the undirected greedy routing game on a finite metric (distance matrix file), tested up to n=26. Profiles with an edge bought by both endpoints are excluded from the start (never NE, footnote 1 of the paper).
# Uses the local characterisation (hitting game) + lazy SAT: find profile with coverage, refine with improvement clauses.
import sys, itertools
from pysat.solvers import Cadical153
from pysat.card import ITotalizer
D=[list(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]; n=len(D)
C=[[frozenset(y for y in range(n) if y!=u and D[y][v]<D[u][v]) for v in range(n)] for u in range(n)]
fam=[sorted(set(C[u][v] for v in range(n) if v!=u),key=lambda s:(len(s),sorted(s))) for u in range(n)]
own=[[0]*n for _ in range(n)]; nv=0
for u in range(n):
    for w in range(n):
        if u!=w: nv+=1; own[u][w]=nv
S=Cadical153()
for u in range(n):
    for w in range(u+1,n): S.add_clause([-own[u][w],-own[w][u]])
    for P in fam[u]: S.add_clause([l for y in P for l in (own[u][y],own[y][u])])
tot=[]
for u in range(n):
    t=ITotalizer(lits=[own[u][w] for w in range(n) if w!=u],ubound=n-1,top_id=nv); nv=t.top_id
    for c in t.cnf.clauses: S.add_clause(c)
    tot.append(t.rhs)   # rhs[k] true if at least k+1 of the lits are true
def minhit(sets,cand_limit=None):
    sets=[s for s in sets]
    if not sets: return ()
    elems=sorted(set().union(*sets))
    for k in range(1,len(elems)+1):
        for Sx in itertools.combinations(elems,k):
            ss=set(Sx)
            if all(ss&P for P in sets): return Sx
it=0
while True:
    if not S.solve(): print(f"NO PURE NASH EQUILIBRIUM (UNSAT after {it} refinement rounds), n={n}"); break
    m=S.get_model(); T=[{w for w in range(n) if w!=u and m[own[u][w]-1]>0} for u in range(n)]
    I=[{w for w in range(n) if w!=u and u in T[w]} for u in range(n)]
    bad=False
    for u in range(n):
        res=[P for P in fam[u] if not (P&I[u])]
        Sx=minhit(res)
        if len(Sx)<len(T[u]):
            bad=True
            # minimal I' subset of I[u] such that Sx ∪ I' hits everything
            Imin=set(I[u])
            for w in sorted(I[u]):
                J=Imin-{w}
                if all((P&J) or (P&set(Sx)) for P in fam[u]): Imin=J
            # whenever I_u ⊇ Imin, u can do with |Sx| edges: forbid owning any |Sx|+1 of... (add for all subsets of current T_u)
            S.add_clause([-own[w][u] for w in Imin]+[-tot[u][len(Sx)]])
    if not bad:
        print("NASH EQUILIBRIUM FOUND after",it,"rounds")
        for u in range(n): print(u,"buys",sorted(T[u]))
        break
    it+=1
