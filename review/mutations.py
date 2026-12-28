#!/usr/bin/env python3
# Reviewer's positive and mutation controls. Usage: python3 mutations.py   (needs ./grg compiled from grg.cpp, sat_check.py)
import subprocess, random, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sat_check import Checker
def build(twin_h=2,twin_g=2,far=102,hub=True,hh=200,cc=10,levels=None,nh=5):
    pts=[('c',i) for i in range(5)]+([('z',)] if hub else [])
    pts+=[('h',i,t) for i in range(5) for t in range(twin_h)]+[('g',i,t) for i in range(5) for t in range(twin_g)]
    n=len(pts); D=[[0]*n for _ in range(n)]
    def d(p,q):
        if p[0]>q[0]: p,q=q,p
        a,b=p[0],q[0]
        if a=='c' and b=='c': return cc
        if a=='c' and b=='z': return 1
        if a in 'gh' and b in 'gh': return hh
        if b=='z' and a in 'gh': return 103
        if a=='c' and b=='h': return 100 if p[1] in (q[1],(q[1]+1)%5) else 101
        if a=='c' and b=='g': return 100 if p[1] in ((q[1]-1)%5,(q[1]+1)%5) else (101 if p[1]==q[1] else far)
        raise Exception((p,q))
    for i in range(n):
        for j in range(n):
            if i!=j:
                p,q=pts[i],pts[j]
                if p[0]=='z' and q[0]!='z': D[i][j]=d(q,p)+1000
                else: D[i][j]=d(p,q)+1000
    return D
def is_metric(D):
    n=len(D); return all(D[i][i]==0 for i in range(n)) and all(D[i][j]==D[j][i] and (i==j or D[i][j]>0) for i in range(n) for j in range(n)) and all(D[i][j]<=D[i][k]+D[k][j] for i in range(n) for j in range(n) for k in range(n))
def run(name,D,expect=""):
    n=len(D); assert is_metric(D), name
    C=Checker(D); T=C.find_ne(); sat="NE FOUND" if T is not None else "NO NE"
    dfs="-"
    if n<=32:
        f=f"mut_tmp.txt"; open(f,"w").write("\n".join(" ".join(map(str,r)) for r in D)+"\n")
        try:
            out=subprocess.run(["./grg","dfs",f,"1"],capture_output=True,text=True,timeout=20).stdout
            dfs="NE FOUND" if "NE_found=1" in out else ("NO NE" if "NE_found=0 (search space exhausted)" in out else "?")
            if "FAILED" in out: dfs+=" (DEFINITION CHECK FAILED)"
            elif "IS A NASH" in out: dfs+=" (verified by definition)"
        except subprocess.TimeoutExpired: dfs="timeout"
    print(f"{name:62s} n={n:2d}  SAT: {sat:8s} (rounds {C.rounds:3d})  DFS: {dfs}   {expect}")
orig=[list(map(int,l.split())) for l in open("instance_26.txt")]
assert build()==orig; print("my own construction of the 26-point matrix equals instance_26.txt: True")
run("original 26 points",orig,"claim: no NE")
run("16 points, no twins (author: has NE)",build(1,1),"author: NE")
run("twins only on h helpers (21 pts)",build(2,1))
run("twins only on g helpers (21 pts)",build(1,2))
D=[r[:7]+r[8:] for k,r in enumerate(orig) if k!=7]; run("26 minus one twin h_{0,1} (25 pts)",D)
D=[r[:17]+r[18:] for k,r in enumerate(orig) if k!=17]; run("26 minus one twin g_{0,1} (25 pts)",D)
run("level 102 replaced by 101",build(far=101))
run("level 102 replaced by 103 (ties with z-helper)",build(far=103))
run("no centre z (25 pts)",build(hub=False))
run("helper-helper 200 -> 150 (same order)",build(hh=150),"order-isomorphic: expect no NE")
run("core-core 10 -> 50 (same order)",build(cc=50),"order-isomorphic: expect no NE")
run("helper-helper 200 -> 102 (order changed)",build(hh=102))
run("triplets instead of twins (36 pts)",build(3,3),"expect no NE (same argument)")
lv={v:i for i,v in enumerate(sorted(set(x for r in orig for x in r if x)))}
run("levels renumbered 11..17 (order-isomorphic)",[[0 if x==0 else 11+lv[x] for x in r] for r in orig],"order-isomorphic: expect no NE")
perm=list(range(26)); random.Random(1).shuffle(perm)
run("points relabelled by random permutation (seed 1)",[[orig[perm[i]][perm[j]] for j in range(26)] for i in range(26)],"expect no NE")
for seed in range(1,9):
    rng=random.Random(seed); n=26; D=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n): D[i][j]=D[j][i]=orig[i][j]*1000+rng.randrange(1000)
    assert len(set(D[i][j] for i in range(n) for j in range(i+1,n)))>300 or True
    nd=len(set(D[i][j] for i in range(n) for j in range(i+1,n)))
    run(f"ties broken at random, strict order kept (seed {seed}, {nd} distinct of 325)",D,"generic perturbation")
