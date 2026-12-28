# 8 points, two groups of 4: inside a group 1200, between groups 1001. A metric with all distances in [1001,1200] that is NOT Euclidean.
n=8; D=[[0 if i==j else (1200 if (i<4)==(j<4) else 1001) for j in range(n)] for i in range(n)]
assert all(D[i][j]<=D[i][k]+D[k][j] for i in range(n) for j in range(n) for k in range(n))
b=[1]*4+[-1]*4
q=sum(b[i]*b[j]*D[i][j]**2 for i in range(n) for j in range(n))
print("metric with distances in {1001,1200}, n=8; sum b_i b_j d_ij^2 with b=(1,1,1,1,-1,-1,-1,-1), sum b=0:",q,"(> 0, so not of negative type, so not Euclidean in any dimension)")
