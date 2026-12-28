# Exact check that a distance matrix (file) is Euclidean: Gram matrix G_ij=(d_0i^2+d_0j^2-d_ij^2)/2 (i,j>=1) is positive definite,
# by exact rational LDL^T (all pivots > 0). Then points x_i = rows of L*sqrt(diag) realise the distances exactly, x_0 = 0.
import sys
from fractions import Fraction as Fr
D=[list(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]; n=len(D); shift=int(sys.argv[2]) if len(sys.argv)>2 else 0
d=[[Fr(D[i][j]+(shift if i!=j else 0)) for j in range(n)] for i in range(n)]
m=n-1; G=[[(d[0][i+1]**2+d[0][j+1]**2-d[i+1][j+1]**2)/2 for j in range(m)] for i in range(m)]
A=[r[:] for r in G]; piv=[]
for k in range(m):
    p=A[k][k]; piv.append(p)
    if p<=0: print("NOT positive definite at pivot",k,float(p)); sys.exit(1)
    for i in range(k+1,m):
        f=A[i][k]/p
        if f:
            for j in range(k,m): A[i][j]-=f*A[k][j]
print(f"n={n}, shift={shift}: Gram matrix positive definite, {m} positive pivots, min pivot/d^2 = {float(min(piv))/float(d[0][1]**2):.4f}")
print("=> Euclidean in dimension",m)
