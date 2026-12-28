#!/usr/bin/env python3
# Second reviewer: independent check of every factual claim of PROOF.md (steps 1-4) against instance_26.txt.
# Written from scratch from the text of PROOF.md; no code of the author or of the first reviewer is imported.
# Usage: python3 verify_sets.py PATH/instance_26.txt [PATH/instance_21.txt]
import sys, itertools
D = [list(map(int, l.split())) for l in open(sys.argv[1]) if l.strip()]
n = len(D); assert n == 26 and all(len(r) == n for r in D)
P = range(n)
CORES = list(range(5)); Z = 5
def h(i, t): return 6 + 2 * (i % 5) + t
def g(i, t): return 16 + 2 * (i % 5) + t
HELP = list(range(6, 26))
pair = {}
for i in range(5):
    for t in (0, 1):
        pair[h(i, t)] = frozenset({i, (i + 1) % 5})
        pair[g(i, t)] = frozenset({(i - 1) % 5, (i + 1) % 5})
twin = {x: (x + 1 if (x - 6) % 2 == 0 else x - 1) for x in HELP}
def C(u, v): return frozenset(y for y in P if y != u and D[y][v] < D[u][v])
ok_all = True
def report(name, ok):
    global ok_all; ok_all &= bool(ok); print(f"{'OK  ' if ok else 'FAIL'} {name}")

# --- the instance paragraph ---
sym = all(D[i][j] == D[j][i] for i in P for j in P) and all(D[i][i] == 0 for i in P)
tri = all(D[i][j] <= D[i][k] + D[k][j] for i in P for j in P for k in P)
vals = sorted({D[i][j] for i in P for j in P if i < j})
report(f"metric: symmetric, zero diagonal, triangle inequality; distinct values {vals} ({len(vals)} values, {n*(n-1)//2} pairs)", sym and tri)
def spec(a, b):
    if a > b: a, b = b, a
    if b < 5: return 10
    if a < 5 and b == 5: return 1
    if a >= 6: return 200
    if a == 5: return 103
    x = b; i = (x - 6) // 2 if x < 16 else (x - 16) // 2
    if a in pair[x]: return 100
    if x >= 16 and a in ((i + 2) % 5, (i + 3) % 5): return 102
    return 101
report("matrix equals the verbal description of PROOF.md ('The instance') + 1000", all(D[a][b] == spec(a, b) + 1000 for a in P for b in P if a != b))
report("every helper has exactly its two pair cores as nearest points (README 'Instance')",
       all({y for y in P if y != x and D[x][y] == min(D[x][w] for w in P if w != x)} == set(pair[x]) for x in HELP))
report("v in C(u,v) for all u != v (notation line)", all(v in C(u, v) for u in P for v in P if u != v))

# --- step 1 ---
report("step 1: C(a,x) = {x} for each helper x and each core a of its pair", all(C(a, x) == {x} for x in HELP for a in pair[x]))
report("step 1: every C(x,v), x helper, v != x, contains all five cores (hence a and b)", all(set(CORES) <= C(x, v) for x in HELP for v in P if v != x))
cnt = [sum(1 for x in HELP if u in pair[x]) for u in CORES]
report(f"step 1: each core is in the pair of exactly 8 helpers {cnt}", cnt == [8] * 5)

# --- step 2 ---
report("step 2: C(u,z) = {z} for every core u", all(C(u, Z) == {Z} for u in CORES))
report("step 2: C(u,v) = {v,z} for cores u != v", all(C(u, v) == {v, Z} for u in CORES for v in CORES if u != v))
report("step 2: C(z,v) = {v} for a core v", all(C(Z, v) == {v} for v in CORES))
report("step 2: C(z,x) = {x} + cores for a helper x", all(C(Z, x) == {x} | set(CORES) for x in HELP))
report("step 2: z lies in no C(u,x), u core, x helper", all(Z not in C(u, x) for u in CORES for x in HELP))

# --- step 3 ---
ok3 = True
for u in CORES:
    for x in HELP:
        if u in pair[x]: continue
        inn = [v for v in P if v != u and x in C(u, v)]
        Q = C(u, x) - {x}
        ok3 &= inn == [x] and Q <= set(CORES) and len(Q) > 0 and C(u, twin[x]) == {twin[x]} | Q and u not in pair[twin[x]]
report("step 3: non-pair helper x lies in exactly one set of u, C(u,x) = {x} + Q, Q a non-empty set of cores, twin gives {x'} + Q", ok3)
report("step 3 (used silently): a pair helper of u lies in exactly one set of u, C(u,x) = {x}",
       all([v for v in P if v != u and x in C(u, v)] == [x] for u in CORES for x in HELP if u in pair[x]))

# --- step 4: which helper gives which Q ---
ok4 = True; table = {}
for u in CORES:
    exp = {}
    for t in (0, 1):
        exp[h(u + 1, t)] = {(u + 1) % 5, (u + 2) % 5}
        exp[h(u + 2, t)] = {(u + 2) % 5, (u + 3) % 5}
        exp[h(u + 3, t)] = {(u + 3) % 5, (u + 4) % 5}
        exp[g(u, t)] = {(u - 1) % 5, (u + 1) % 5}
        exp[g(u + 2, t)] = {(u + 1) % 5, (u + 2) % 5, (u + 3) % 5}
        exp[g(u + 3, t)] = {(u + 2) % 5, (u + 3) % 5, (u + 4) % 5}
    nonpair = [x for x in HELP if u not in pair[x]]
    ok4 &= set(nonpair) == set(exp) and all(C(u, x) - {x} == exp[x] for x in nonpair)
    if u == 0: table = {x: sorted(C(u, x) - {x}) for x in nonpair}
report("step 4: Q sets are {u+1,u+2},{u+2,u+3},{u+3,u+4} (h_{u+1},h_{u+2},h_{u+3}), {u-1,u+1} (g_u), {u+1,u+2,u+3} (g_{u+2}), {u+2,u+3,u+4} (g_{u+3})", ok4)
print("     for u = 0: " + ", ".join(f"{'h' if x < 16 else 'g'}_{((x-6)//2) if x < 16 else ((x-16)//2)},{(x-6)%2}:{q}" for x, q in sorted(table.items())))
four = lambda u: [frozenset({(u + a) % 5, (u + b) % 5}) for a, b in ((1, 2), (2, 3), (3, 4), (4, 1))]
triples = lambda u: [frozenset({(u + 1) % 5, (u + 2) % 5, (u + 3) % 5}), frozenset({(u + 2) % 5, (u + 3) % 5, (u + 4) % 5})]
cnts = [[sum(1 for p in four(u) if p <= T) for T in triples(u)] for u in CORES]
report(f"step 4: each 3-element set contains at least one of the four pairs (number contained: {cnts[0]})", all(c >= 1 for r in cnts for c in r))

# --- step 4, lifting, by brute force over ALL replies of a core in the instance ---
# For each core u, each set J of cores that bought u, and each owner of the hub edge (z in I_u or not), with
# I_u = J (+ z): minimum size of S with I_u + S meeting all C(u,v), over all S (25 candidates; elements forced by
# singleton sets are fixed, the remaining 16 are enumerated), and the list of all minimum sets.
def penta_min(u, J):
    others = [w for w in CORES if w != u]
    for k in range(5):
        for K in itertools.combinations(others, k):
            if all(p & (set(K) | J) for p in four(u)): return k
okL = True; okNoHelper = True; nsit = 0
for u in CORES:
    fam = {C(u, v) for v in P if v != u}
    others = [w for w in CORES if w != u]
    forced_h = {x for x in HELP if u in pair[x]}
    free = others + [x for x in HELP if u not in pair[x]]
    for k in range(5):
        for J in itertools.combinations(others, k):
            for zin in (False, True):
                nsit += 1
                I = set(J) | ({Z} if zin else set())
                forced = set()
                for F in fam:
                    if len(F) == 1 and not (F & I): forced |= F
                assert forced == forced_h | (set() if zin else {Z})
                rest = [F for F in fam if not (F & (I | forced))]
                best = None; mins = []
                for r in range(len(free) + 1):
                    for S in itertools.combinations(free, r):
                        s = set(S)
                        if all(F & s for F in rest): mins.append(s)
                    if mins: best = r; break
                pm = penta_min(u, set(J))
                okL &= (best == pm) and (len(forced) + best == 8 + (0 if zin else 1) + pm)
                okNoHelper &= all(s <= set(others) for s in mins)
                # every minimum reply restricted to cores is a minimum pentagon reply and conversely
                pmins = [set(K) for K in itertools.combinations(others, pm) if all(p & (set(K) | set(J)) for p in four(u))]
                okL &= sorted(map(sorted, mins)) == sorted(map(sorted, pmins))
report(f"step 4 lifting: in all {nsit} situations (core u, J_u, hub edge owned by u or by z) the minimum reply size in the instance is 8 + [u owns the hub edge] + pentagon minimum, and the minimum replies are exactly: 8 pair helpers + (z if u owns it) + a minimum pentagon reply", okL)
report("step 3 consequence: no minimum reply of a core contains a non-pair helper", okNoHelper)

# --- helpers and hub as players: unique best replies ---
okH = True
for x in HELP:
    fam = {C(x, v) for v in P if v != x}
    a, b = sorted(pair[x])
    # a and b are forced neighbours; x buys them or they buy x. Enumerate the 4 ownership cases and any extra buyers.
    for I in ({a, b}, {a}, {b}, set()):
        need = [F for F in fam if not (F & I)]
        m = 0 if not need else min(r for r in range(1, 4) for S in itertools.combinations([y for y in P if y != x], r) if all(F & set(S) for F in need))
        # equilibrium requires S_x minimum AND a, b neighbours: S_x must contain {a,b} - I
        okH &= (m == len({a, b} - I)) == (I == {a, b})
report("step 1 conclusion: a helper's reply can be minimum while a and b are both its neighbours only if both bought it (then S_x is empty)", okH)
famz = {C(Z, v) for v in P if v != Z}
okZ = True
for k in range(6):
    for I in itertools.combinations(CORES, k):
        need = [F for F in famz if not (F & set(I))]
        cands = [y for y in P if y != Z]
        mins = []
        for r in range(0, 7):
            mins = [set(S) for S in itertools.combinations(cands, r) if all(F & set(S) for F in need)]
            if mins: break
        okZ &= mins == [set(CORES) - set(I)]
report("step 2: the hub's unique minimum reply is the set of cores that did not buy it (no helper)", okZ)

# --- 21-point file ---
if len(sys.argv) > 2:
    E = [list(map(int, l.split())) for l in open(sys.argv[2]) if l.strip()]
    keep = list(range(16)) + [16, 18, 20, 22, 24]
    report("instance_21.txt = instance_26.txt restricted to points 0..15,16,18,20,22,24 (g twins t=1 removed), in that order",
           E == [[D[a][b] for b in keep] for a in keep])
    v21 = sorted({E[i][j] for i in range(21) for j in range(i)})
    print(f"     instance_21: distinct values {v21} for {21*20//2} pairs; g helpers have no twin there, so step 3 of PROOF.md does not apply to it")
print("ALL CHECKS PASSED" if ok_all else "SOME CHECK FAILED")
