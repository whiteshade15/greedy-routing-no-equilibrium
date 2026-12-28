# 16-point candidate: cores 0..4, hub z=5, helpers h_i=6+i (pair {i,i+1}), g_u=11+u (pair {u-1,u+1})
def build():
    n=16; D=[[0]*n for _ in range(n)]
    def s(a,b,x): D[a][b]=D[b][a]=x
    for i in range(5):
        for j in range(i+1,5): s(i,j,10)
        s(i,5,1)
    for h in range(6,16):
        s(5,h,103)
        for h2 in range(h+1,16): s(h,h2,200)
    for i in range(5):
        h=6+i
        for c in range(5): s(c,h,100 if c in (i,(i+1)%5) else 101)
        g=11+i
        for c in range(5): s(c,g,100 if c in ((i-1)%5,(i+1)%5) else (101 if c==i else 102))
    for a in range(n):
        for b in range(n):
            if a!=b: D[a][b]+=1000
    return D
if __name__=="__main__":
    for r in build(): print(' '.join(map(str,r)))
