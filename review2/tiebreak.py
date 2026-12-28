#!/usr/bin/env python3
# Second reviewer: tie-breaking trials with ALL 325 distances distinct (the first reviewer's trials keep 13 to 23 ties).
# Usage: python3 tiebreak.py DIR_WITH_sat_check.py PATH/instance_26.txt
# Search: first reviewer's sat_check.Checker (SAT + refinement). Certification of each profile found: my own test of
# the local condition of Lemma 1(c) below (own minimum hitting set), not a definition-level test.
import sys, random, itertools
sys.path.insert(0, sys.argv[1])
from sat_check import Checker
orig = [list(map(int, l.split())) for l in open(sys.argv[2]) if l.strip()]; n = len(orig)
pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
def minhit_size(sets, cands, bound):
    sets = [s for s in sets]
    if not sets: return 0
    for k in range(1, bound + 1):
        for S in itertools.combinations(cands, k):
            if all(F & set(S) for F in sets): return k
    return bound + 1
def local_ne(D, T):
    I = [{w for w in range(n) if u in T[w]} for u in range(n)]
    for u in range(n):
        fam = {frozenset(y for y in range(n) if y != u and D[y][v] < D[u][v]) for v in range(n) if v != u}
        if not all(F & (I[u] | T[u]) for F in fam): return False
        rest = [F for F in fam if not (F & I[u])]
        cands = sorted(set().union(*rest)) if rest else []
        if len(T[u]) > 0 and minhit_size(rest, cands, len(T[u]) - 1) < len(T[u]): return False
    return True
for seed in range(1, 9):
    rng = random.Random(1000 + seed); off = list(range(len(pairs))); rng.shuffle(off)
    D = [[0] * n for _ in range(n)]
    for (i, j), o in zip(pairs, off): D[i][j] = D[j][i] = orig[i][j] * 1000 + o
    nd = len({D[i][j] for i, j in pairs})
    assert nd == len(pairs) and all(D[i][j] <= D[i][k] + D[k][j] for i in range(n) for j in range(n) for k in range(n))
    assert all((orig[a][b] < orig[c][d]) <= (D[a][b] < D[c][d]) for a, b in pairs for c, d in pairs)
    C = Checker(D); T = C.find_ne()
    if T is None: print(f"seed {1000+seed}: {nd} distinct of {len(pairs)}: NO NE (rounds {C.rounds})", flush=True)
    else:
        T = [set(T[u]) if not isinstance(T, dict) else set(T.get(u, ())) for u in range(n)]
        print(f"seed {1000+seed}: {nd} distinct of {len(pairs)}: NE FOUND (rounds {C.rounds}); my local test of Lemma 1(c): {local_ne(D, T)}", flush=True)
