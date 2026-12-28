# 26-point candidate: cores 0..4, hub z=5, helpers: for i in 0..4 and twin t in 0,1:
#   h_{i,t} = 6+2i+t   (pair {i,i+1})        g_{i,t} = 16+2i+t  (pair {i-1,i+1}, second level i)
def build():
    n=26; D=[[0]*n for _ in range(n)]
    def s(a,b,x): D[a][b]=D[b][a]=x
    for i in range(5):
        for j in range(i+1,5): s(i,j,10)
        s(i,5,1)
    for h in range(6,n):
        s(5,h,103)
        for h2 in range(h+1,n): s(h,h2,200)
    for i in range(5):
        for t in range(2):
            h=6+2*i+t
            for c in range(5): s(c,h,100 if c in (i,(i+1)%5) else 101)
            g=16+2*i+t
            for c in range(5): s(c,g,100 if c in ((i-1)%5,(i+1)%5) else (101 if c==i else 102))
    for a in range(n):
        for b in range(n):
            if a!=b: D[a][b]+=1000
    return D
if __name__=="__main__":
    for r in build(): print(' '.join(map(str,r)))
