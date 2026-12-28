# The abstract 5-player "pentagon" hitting game: player u (mod 5) must have, among its neighbours,
# a member of each of {u+1,u+2},{u+2,u+3},{u+3,u+4},{u+4,u+1}. Cost = number of bought edges (infinite if a set is missed).
# Exhaustive check over all 3^10 ownership profiles without double edges (double edges are never NE) plus
# direct best-response test from the definition of this abstract game: no pure Nash equilibrium.
import itertools
n=5
fam=[[frozenset(((u+a)%5,(u+b)%5)) for a,b in ((1,2),(2,3),(3,4),(4,1))] for u in range(n)]
pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
def cost(u,T,I):
    N=T|I
    return len(T) if all(P&N for P in fam[u]) else 10**9
ne=0
for st in itertools.product(range(3),repeat=len(pairs)):
    T=[set() for _ in range(n)]
    for (i,j),s in zip(pairs,st):
        if s==1: T[i].add(j)
        elif s==2: T[j].add(i)
    I=[{w for w in range(n) if u in T[w]} for u in range(n)]
    ok=True
    for u in range(n):
        c=cost(u,T[u],I[u]); others=[w for w in range(n) if w!=u]
        if any(cost(u,set(S),I[u])<c for k in range(n) for S in itertools.combinations(others,k)): ok=False; break
    ne+=ok
print("pentagon game: profiles checked",3**len(pairs),"pure NE:",ne)
