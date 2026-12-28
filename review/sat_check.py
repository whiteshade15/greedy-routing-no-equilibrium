#!/usr/bin/env python3
# Reviewer's independent exact checker (SAT + refinement), written from the definitions, not from verify_no_ne.py.
#   python3 sat_check.py FILE            -> decides existence of a pure NE for the distance matrix in FILE
#   python3 sat_check.py --small FILE    -> FILE lines "n count d00 d01 ..." (from grg brute); counts ALL NE and compares
# Differences from the author's checker: Glucose4 instead of CaDiCaL; own sequential-counter cardinality encoding
# (both directions) instead of pysat ITotalizer; NO "no double purchase" axiom (double purchases are legal profiles and
# must be refuted like any other); two kinds of learnt clauses (redundant-edge clauses without cardinality, and
# cardinality clauses); every deviation used to refute a candidate is re-checked by real greedy graph search.
# Soundness of UNSAT relies on Lemma 1(b): in a profile where greedy routing is enabled, u's cost after deviating to S'
# is |S'| iff I_u ∪ S' meets every C(u,v).
import sys, itertools
from pysat.solvers import Glucose4

def fams(D):
    n=len(D); return [sorted(set(frozenset(y for y in range(n) if y!=u and D[y][v]<D[u][v]) for v in range(n) if v!=u),key=lambda s:(len(s),sorted(s))) for u in range(n)]

def min_hit(sets):
    """minimum hitting set by branch and bound (own code)"""
    best=[None]
    def rec(ch):
        if best[0] is not None and len(ch)>=len(best[0]): return
        un=[P for P in sets if not (P&ch)]
        if not un: best[0]=set(ch); return
        P=min(un,key=len)
        for y in sorted(P): rec(ch|{y})
    rec(frozenset()); return best[0]

def greedy_connected(D,adj,u):
    n=len(D)
    for v in range(n):
        if v==u: continue
        seen={u}; st=[u]; ok=False
        while st:
            x=st.pop()
            if x==v: ok=True; break
            for y in adj[x]:
                if y not in seen and D[y][v]<D[x][v]: seen.add(y); st.append(y)
        if not ok: return False
    return True

def graph(n,T,skip=None,extra=()):
    adj=[set() for _ in range(n)]
    for a in range(n):
        tgt = extra if a==skip else T[a]
        for w in tgt: adj[a].add(w); adj[w].add(a)
    return adj

class Checker:
    def __init__(self,D):
        self.D=D; n=self.n=len(D); self.fam=fams(D); self.nv=0
        self.b=[[0]*n for _ in range(n)]
        for u in range(n):
            for w in range(n):
                if u!=w: self.nv+=1; self.b[u][w]=self.nv
        self.S=Glucose4(); self.rounds=0; self.nred=0; self.ncard=0; self.nverified=0
        for u in range(n):                                   # necessary: a neighbour strictly closer to every target
            for P in self.fam[u]: self.S.add_clause([l for y in P for l in (self.b[u][y],self.b[y][u])])
        # ge[u][k] <-> u buys at least k edges (sequential counter, full equivalence)
        self.ge=[]
        for u in range(n):
            xs=[self.b[u][w] for w in range(n) if w!=u]; m=len(xs)
            prev=[None]*(m+2)                                 # prev[j]: among first i lits at least j true
            for i in range(1,m+1):
                cur=[None]*(m+2)
                for j in range(1,i+1):
                    self.nv+=1; c=self.nv; cur[j]=c; x=xs[i-1]
                    a=prev[j] if j<=i-1 else None             # at least j among first i-1
                    bb=prev[j-1] if j-1>=1 else ('T' if j-1==0 else None)   # at least j-1 among first i-1
                    if j-1>i-1: bb=None
                    # c <-> a or (x and bb)
                    if a is not None: self.S.add_clause([-a,c])
                    if bb=='T': self.S.add_clause([-x,c])
                    elif bb is not None: self.S.add_clause([-x,-bb,c])
                    alts=[]
                    if a is not None: alts.append(a)
                    if bb=='T': self.S.add_clause([-c]+alts+[x])
                    elif bb is not None:
                        self.S.add_clause([-c]+alts+[x]); self.S.add_clause([-c]+alts+[bb])
                    else: self.S.add_clause([-c]+alts)
                prev=cur
            self.ge.append(prev)                              # ge[u][k], k=1..m
    def profile(self):
        m=self.S.get_model(); n=self.n
        return [frozenset(w for w in range(n) if w!=u and m[self.b[u][w]-1]>0) for u in range(n)]
    def refute(self,T):
        """returns True if a clause was added (T is not a NE); False if T is a NE by the local test"""
        n=self.n; D=self.D; bad=False
        I=[frozenset(w for w in range(n) if w!=u and u in T[w]) for u in range(n)]
        adj=graph(n,T)
        for u in range(n):
            assert greedy_connected(D,adj,u), "coverage clauses should imply greedy routing (Lemma 1a)"
        for u in range(n):
            # (i) redundant bought edge y: every set containing y is met by another neighbour
            for y in sorted(T[u]):
                wit=[]; red=True
                for P in self.fam[u]:
                    if y in P:
                        o=[w for w in P if (w in I[u]) or (w in T[u] and w!=y)]
                        if not o: red=False; break
                        w=o[0]; wit.append(-self.b[w][u] if w in I[u] else -self.b[u][w])
                if red:
                    S2=T[u]-{y}; self.check_dev(T,u,S2)
                    self.S.add_clause([-self.b[u][y]]+sorted(set(wit))); self.nred+=1; bad=True; break
            else:
                # (ii) cheaper hitting set
                res=[P for P in self.fam[u] if not (P&I[u])]
                Sx=min_hit(res)
                if len(Sx)<len(T[u]):
                    self.check_dev(T,u,Sx)
                    Imin=set(I[u])
                    for w in sorted(I[u]):
                        J=Imin-{w}
                        if all((P&J) or (P&Sx) for P in self.fam[u]): Imin=J
                    self.S.add_clause([-self.b[w][u] for w in sorted(Imin)]+[-self.ge[u][len(Sx)+1]]); self.ncard+=1; bad=True
        return bad
    def check_dev(self,T,u,S2):
        """definition-level: after u switches to S2, u is still greedy connected and pays strictly less"""
        adj=graph(self.n,T,skip=u,extra=S2)
        assert len(S2)<len(T[u]) and greedy_connected(self.D,adj,u), "claimed improving deviation is not one"
        self.nverified+=1
    def find_ne(self):
        while self.S.solve():
            T=self.profile()
            if not self.refute(T): return T
            self.rounds+=1
        return None

def verify_by_definition(D,T):
    """all 2^(n-1) deviations of every agent, real graph search (n<=16 or so)"""
    n=len(D); adj=graph(n,T)
    for u in range(n):
        if not greedy_connected(D,adj,u): return False
        others=[w for w in range(n) if w!=u]
        for k in range(len(T[u])):
            for S2 in itertools.combinations(others,k):
                if greedy_connected(D,graph(n,T,skip=u,extra=S2),u): return False
    return True

if __name__=="__main__":
    if sys.argv[1]=="--small":
        tot=0; bad=0
        for line in open(sys.argv[2]):
            a=list(map(int,line.split())); n=a[0]; cnt=a[1]; D=[a[2+i*n:2+(i+1)*n] for i in range(n)]
            if n>int(sys.argv[3]) if len(sys.argv)>3 else False: continue
            C=Checker(D); mine=0
            while True:
                T=C.find_ne()
                if T is None: break
                mine+=1
                C.S.add_clause([(-C.b[u][w] if w in T[u] else C.b[u][w]) for u in range(n) for w in range(n) if u!=w])
            tot+=1; bad+=(mine!=cnt)
        print(f"sat_check --small: metrics={tot} metrics where SAT NE-count != brute-force (definition) NE-count: {bad}")
    else:
        D=[list(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]; n=len(D)
        C=Checker(D); T=C.find_ne()
        st=f"rounds={C.rounds} redundant-edge clauses={C.nred} cardinality clauses={C.ncard} deviations re-checked by graph search={C.nverified}"
        if T is None: print(f"{sys.argv[1]}: n={n} NO PURE NASH EQUILIBRIUM (UNSAT) {st}")
        else:
            print(f"{sys.argv[1]}: n={n} NASH EQUILIBRIUM FOUND {st}")
            print("  profile:", {u:sorted(T[u]) for u in range(n) if T[u]})
            if n<=16: print("  definition-level verification (all cheaper deviations, graph search):", "IS A NASH EQUILIBRIUM" if verify_by_definition(D,T) else "FAILED")
