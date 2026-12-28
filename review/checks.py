#!/usr/bin/env python3
# Reviewer's checks: (A) metric axioms, (B) reduction steps 1-4 of PREUVE.md against the real sets C(u,v),
# (C) pentagon game by own enumeration over ALL 2^20 profiles (double purchases included), (D) Euclidean embedding, exact.
# Usage: python3 checks.py instance_26.txt
import sys, itertools
from fractions import Fraction as Fr
D=[list(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]; n=len(D)
# ---- (A)
assert all(len(r)==n for r in D)
sym=all(D[i][j]==D[j][i] for i in range(n) for j in range(n)); diag=all(D[i][i]==0 for i in range(n))
pos=all(D[i][j]>0 for i in range(n) for j in range(n) if i!=j)
tri=sum(1 for i in range(n) for j in range(n) for k in range(n) if D[i][j]>D[i][k]+D[k][j])
vals=sorted(set(D[i][j] for i in range(n) for j in range(i+1,n)))
print(f"(A) n={n} symmetric={sym} zero_diagonal={diag} positive_offdiag={pos} triangle_violations={tri} (of {n**3} triples) distinct_distances={vals}")
# ---- (B)
C=lambda u,v: frozenset(y for y in range(n) if y!=u and D[y][v]<D[u][v])
cores=list(range(5)); z=5; helpers=list(range(6,26)); CS=frozenset(cores)
pair={}
for i in range(5):
    for t in range(2):
        pair[6+2*i+t]=frozenset({i,(i+1)%5}); pair[16+2*i+t]=frozenset({(i-1)%5,(i+1)%5})
twin=lambda x: x^1 if x%2==0 else x-1   # 6/7, 8/9, ... 16/17 ...
ok1=all(C(a,x)==frozenset({x}) for x in helpers for a in pair[x])
ok1b=all(pair[x]<=C(x,v) for x in helpers for v in range(n) if v!=x)
ok1c=all(CS<=C(x,v) for x in helpers for v in range(n) if v!=x)
print(f"(B1) C(a,x)={{x}} for every helper x and both pair cores a: {ok1};  every C(x,v) contains the pair of x: {ok1b} (indeed all 5 cores: {ok1c})")
ok2=all(C(u,z)==frozenset({z}) for u in cores) and all(C(u,v)==frozenset({v,z}) for u in cores for v in cores if u!=v)
okz=all(C(z,v)==frozenset({v}) for v in cores) and all(C(z,x)==frozenset({x})|CS for x in helpers)
print(f"(B2) C(u,z)={{z}}, C(u,v)={{v,z}} for cores: {ok2};  centre z: C(z,v)={{v}}, C(z,x)={{x}}∪cores (not discussed in PREUVE.md): {okz}")
ok3=True; Qs={u:{} for u in cores}
for u in cores:
    for x in helpers:
        if u in pair[x]: continue
        cx=C(u,x); Q=cx-{x}
        only=[v for v in range(n) if v!=u and x in C(u,v)]
        if not (x in cx and Q<=CS and only==[x] and C(u,twin(x))==Q|{twin(x)} and pair[twin(x)]==pair[x]): ok3=False
        Qs[u][x]=Q
print(f"(B3) non-pair helper x lies only in C(u,x)={{x}}∪Q, Q⊆cores, twin gives {{x'}}∪Q: {ok3}")
ok4=True
for u in cores:
    got=set(Qs[u].values()); r=lambda *a: frozenset((u+k)%5 for k in a)
    exp={r(1,2),r(2,3),r(3,4),r(4,1),r(1,2,3),r(2,3,4)}
    if got!=exp: ok4=False
    # which helper gives which Q, as claimed in step 4
    for x,Q in Qs[u].items():
        i=(x-6)//2 if x<16 else (x-16)//2
        if x<16: want=frozenset({i,(i+1)%5})
        elif i==u: want=r(4,1)
        elif i==(u+2)%5: want=r(1,2,3)
        elif i==(u+3)%5: want=r(2,3,4)
        else: want=None
        if Q!=want: ok4=False
print(f"(B4) the Q sets of core u are exactly {{u+1,u+2}},{{u+2,u+3}},{{u+3,u+4}},{{u+4,u+1}},{{u+1,u+2,u+3}},{{u+2,u+3,u+4}} with the stated helpers: {ok4}")
# full list of distinct C-sets per type, to see nothing else exists
allsets_core=set(); 
for u in cores:
    for v in range(n):
        if v!=u: allsets_core.add(tuple(sorted(str((y-u)%5) if y<5 else ('z' if y==5 else 'x') for y in C(u,v))))
print(f"(B5) shapes of all C(u,v) for a core u (cores relative to u, x = one helper): {sorted(allsets_core,key=lambda t:(len(t),str(t)))}")
# ---- (C) pentagon, all 2^20 profiles (each player any subset of the 4 others), cost straight from the abstract definition
fam=[[frozenset(((u+a)%5,(u+b)%5)) for a,b in ((1,2),(2,3),(3,4),(4,1))] for u in range(5)]
oth=[[w for w in range(5) if w!=u] for u in range(5)]
subs=[[frozenset(s) for k in range(5) for s in itertools.combinations(oth[u],k)] for u in range(5)]
INF=10**9; ne=0; ne_double=0; tot=0; dbl=0
def cost(u,S,I): N=S|I; return len(S) if all(P&N for P in fam[u]) else INF
for prof in itertools.product(*subs):
    tot+=1; I=[frozenset(w for w in range(5) if w!=u and u in prof[w]) for u in range(5)]
    isd=any(prof[u]&I[u] for u in range(5)); dbl+=isd
    if all(cost(u,prof[u],I[u])<=min(cost(u,S,I[u]) for S in subs[u]) for u in range(5)): ne+=1; ne_double+=isd
print(f"(C) pentagon game: profiles={tot} (of which with a doubly bought edge: {dbl}), pure NE={ne} (with double edge: {ne_double})")
# ---- (D) Euclidean embedding, exact rationals. Centred Gram matrix G=-1/2 J D2 J (26x26); PSD of rank r <=> embeds in R^r, not lower.
J=[[Fr(int(i==j))-Fr(1,n) for j in range(n)] for i in range(n)]; D2=[[Fr(D[i][j]**2) for j in range(n)] for i in range(n)]
mul=lambda A,B:[[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
G=[[-x/2 for x in r] for r in mul(mul(J,D2),J)]
# exact symmetric elimination with diagonal pivoting: G PSD iff all pivots >0 until the remaining block is exactly zero
A=[r[:] for r in G]; idx=list(range(n)); piv=[]; psd=True
while idx:
    p=max(idx,key=lambda i:A[i][i])
    if A[p][p]<0: psd=False; break
    if A[p][p]==0:
        psd=all(A[i][j]==0 for i in idx for j in idx); break
    piv.append(A[p][p]); idx.remove(p)
    for i in idx:
        f=A[i][p]/A[p][p]
        for j in idx: A[i][j]-=f*A[p][j]
    if any(A[i][i]<0 for i in idx): psd=False; break
print(f"(D) centred Gram matrix exact: positive semidefinite={psd}, rank={len(piv)}, smallest pivot={float(min(piv)):.1f}  => isometric embedding in R^{len(piv)} exists and in no lower dimension")
try:
    import numpy as np
    w=np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in G]))
    print(f"    (float cross-check) eigenvalues: min={w[0]:.3e}, second={w[1]:.1f}, max={w[-1]:.1f}; #eig>1: {(w>1).sum()}")
except ImportError: pass
