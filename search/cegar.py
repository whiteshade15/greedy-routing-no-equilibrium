# CEGAR search for a game without pure NE.
# mode gen: arbitrary monotone hit functions h_u (general hitting game); mode met: h_u induced by a symmetric distance order (general metric)
import sys, ctypes, itertools, time
from pysat.solvers import Cadical153
n=int(sys.argv[1]); mode=sys.argv[2]; maxit=int(sys.argv[3]); noties = len(sys.argv)>4 and sys.argv[4]=='noties'
lib=ctypes.CDLL('./nelib.so'); full=1<<n
S=Cadical153(); nv=0
def new():
    global nv; nv+=1; return nv
hv=[[0]*full for _ in range(n)]
for u in range(n):
    for X in range(full):
        if not X>>u&1: hv[u][X]=new()
for u in range(n):
    allm=(full-1)&~(1<<u); S.add_clause([hv[u][allm]])
    for X in range(full):
        if X>>u&1: continue
        for y in range(n):
            if y!=u and not X>>y&1: S.add_clause([-hv[u][X],hv[u][X|1<<y]])
if mode=='met':
    pairs=[(i,j) for i in range(n) for j in range(i+1,n)]; pid={}
    for k,(i,j) in enumerate(pairs): pid[(i,j)]=k; pid[(j,i)]=k
    m=len(pairs); L=[[0]*m for _ in range(m)]
    for p in range(m):
        for q in range(m):
            if p!=q: L[p][q]=new()
    for p in range(m):
        for q in range(m):
            if p==q: continue
            if p<q:
                S.add_clause([-L[p][q],-L[q][p]])
                if noties: S.add_clause([L[p][q],L[q][p]])
            for r in range(m):
                if r==p or r==q: continue
                S.add_clause([-L[p][q],-L[q][r],L[p][r]])
                S.add_clause([-L[p][r],L[p][q],L[q][r]])
    for u in range(n):
        for X in range(full):
            if X>>u&1: continue
            cs=[]
            for v in range(n):
                if v==u: continue
                if X>>v&1: continue   # v in X hits C(u,v)
                lits=[L[pid[(y,v)]][pid[(u,v)]] for y in range(n) if X>>y&1]
                c=new(); cs.append(c)
                S.add_clause([-c]+lits)
                for l in lits: S.add_clause([-l,c])
            for c in cs: S.add_clause([-hv[u][X],c])
            S.add_clause([hv[u][X]]+[-c for c in cs])
harr=(ctypes.c_ubyte*(n*full))(); out=(ctypes.c_int*(n*(n-1)//2))()
t0=time.time()
for it in range(maxit):
    if not S.solve():
        print(f"UNSAT after {it} profiles: every game of this class with n={n} has a pure NE  ({time.time()-t0:.1f}s)"); sys.exit(0)
    mdl=S.get_model(); val=lambda v: mdl[v-1]>0
    for u in range(n):
        for X in range(full):
            harr[u*full+X]= 1 if (not X>>u&1 and val(hv[u][X])) else 0
    if not lib.find_ne(n,harr,out):
        print("NO-NE GAME FOUND at iteration",it)
        if mode=='met':
            # print a distance matrix realising the order: rank of pair = number of pairs strictly below
            rk=[sum(1 for q in range(m) if q!=p and val(L[q][p])) for p in range(m)]
            for i in range(n): print(' '.join(str(0 if i==j else rk[pid[(i,j)]]+m+1) for j in range(n)))
        else:
            for u in range(n): print(u,[X for X in range(full) if harr[u*full+X]])
        sys.exit(0)
    # clause: this profile is not NE
    T=[0]*n; I=[0]*n; k=0
    for i in range(n):
        for j in range(i+1,n):
            s=out[k]; k+=1
            if s==1: T[i]|=1<<j; I[j]|=1<<i
            elif s==2: T[j]|=1<<i; I[i]|=1<<j
    cl=[]
    for u in range(n):
        cl.append(-hv[u][I[u]|T[u]])
        t=bin(T[u]).count('1')
        if t>=1:
            rest=[y for y in range(n) if y!=u and not I[u]>>y&1]
            for Sx in itertools.combinations(rest,t-1):
                X=I[u]
                for y in Sx: X|=1<<y
                cl.append(hv[u][X])
    S.add_clause(cl)
    if it%500==499: print("it",it+1,f"{time.time()-t0:.1f}s",flush=True)
print("iteration limit reached")
