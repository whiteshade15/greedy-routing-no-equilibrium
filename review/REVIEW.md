# Independent adversarial review: "no pure Nash equilibrium on a 26-point metric" (greedy routing reachability game, undirected)

Reviewer programs are in this folder; nothing of the author's was reused or modified. Tags: [P] proved here by my script with the
quoted output, [C] cited from a source I actually read, [S] assumed, [G] conjectured.

## Verdict in one line
**Confirmed** for the statement as written (26-point metric, model of arXiv:2601.23126v1, no pure NE; Euclidean in R^25).
I could not break it. Caveats that matter for how the result is *presented* are in section 9 (ties, scope of the open problem).

## 1. The paper versus ENONCE.md  [C] (arXiv:2601.23126v1 PDF fetched and read: section 1.1, section 4.3/Algorithm 1 text, conclusion)
- Strategy: "each edge in S_u is of the form {u,v}, denoting that agent u buys an undirected edge to v"; E(s) is the union. Matches.
- Greedy path: "d(x_i,v) > d(x_{i+1},v) holds for all 1 <= i <= j-1 ... strictly closer". Strict. Matches.
- Cost: "c_u(s) = |S_u| + ω ... 0 if greedy routing is enabled for agent u and ∞ otherwise". Matches.
- Footnote 1: "For undirected edges, in NE no edge can be bought by both endpoints." Matches ENONCE.
- The paper states no general-position / distinct-distance assumption anywhere (full-text search for "general position", "distinct",
  "tie", "degenerate": only an unrelated remark on Delaunay "degenerate edges"). So metrics with ties are inside the model. [C]
- Open problem, exact words (conclusion): "Moreover, proving that exact equilibria exist is an exciting open problem. We believe
  that our construction might already yield Nash equilibria, but proving this is challenging and requires additional structural
  insights." The quotation in ENONCE.md is accurate.
- **Mismatch / understatement in ENONCE.md.** ENONCE says the sentence "ne précise pas le cadre". Literally true, but "our
  construction" is Algorithm 1 / Theorem 10 ("A 2-NE in Euclidean metrics of dimension D > 0, and a +2-NE in 2D Euclidean
  metric ... can be computed in polynomial time"), and the abstract calls 2D Euclidean "the realistic setting". Read in context
  the open problem is about **Euclidean** point sets (fixed dimension D, primarily the plane), not about general metrics.
  The claimed instance does answer the literal question for general metrics and for Euclidean space of dimension 25 with
  26 points, but D = n-1 is the degenerate end of "Euclidean": see 6 and 9. [C for the quotes, my reading for the scope]
- Not checked: the AAMAS 2026 proceedings version (only arXiv v1 exists on arXiv, per the arXiv API [C]); "Fiche Boundless
  CS-J-MECH-0100" cited in ENONCE (no access). [S]

## 2. instance_26.txt is a metric  [P]  (`python3 checks.py instance_26.txt`)
    (A) n=26 symmetric=True zero_diagonal=True positive_offdiag=True triangle_violations=0 (of 17576 triples) distinct_distances=[1001, 1010, 1100, 1101, 1102, 1103, 1200]
My own construction of the matrix from the verbal description in PREUVE.md equals the file (mutations.py, first line: True). [P]

## 3. Lemma 1
Read line by line; I found no gap. (a) induction on the rank of d(x,v) is fine (needs d>0 off-diagonal so that v ∈ C(u,v)).
(b) "si": the path of y lives among points at distance <= d(y,v) < d(u,v) from v, hence avoids u and all edges at u; needs the
hypothesis "routing enabled for everyone in G(s)", which is stated. (c) uses that buying all edges gives finite cost. The
statement quantifies over all S ⊆ P\{u}, so profiles with an edge bought twice are handled correctly (S_u \ I_u is smaller). [P, by reading]
Brute force straight from the definition (`sh run_brute.sh`; grg.cpp mode `brute`): every one of the 2^(n(n-1)) strategy
profiles (double purchases included), cost by real greedy graph search, every one of the 2^(n-1) strategies of every agent as
deviation; compared **profile by profile** with the local test, on random metrics with and without ties (kind=0: 50+random
rank, K=0 all distinct, K>0 only K distance values; kind=1: squared distances of integer grid points in the plane, i.e. 2D
Euclidean order types with ties). Exact output [P]:
    brute n=4 K=0 kind=0 seed=101 metrics=500 with_ties=0 ... per-profile mismatches(definition vs local lemma)=0 | metrics where DFS count != definition count=0 | metrics without NE=0 | NE count range [6,32]
    brute n=4 K=3 kind=0 seed=102 metrics=500 with_ties=500 ... mismatches=0 | 0 | metrics without NE=0 | NE count range [2,64]
    brute n=4 K=2 kind=0 seed=103 metrics=500 with_ties=500 ... mismatches=0 | 0 | 0 | [4,64]
    brute n=4 K=3 kind=1 seed=104 metrics=500 with_ties=450 ... mismatches=0 | 0 | 0 | [2,32]
    brute n=5 K=0 kind=0 seed=105 metrics=150 with_ties=0   ... mismatches=0 | 0 | 0 | [8,168]
    brute n=5 K=4 kind=0 seed=106 metrics=150 with_ties=150 ... mismatches=0 | 0 | 0 | [4,256]
    brute n=5 K=2 kind=0 seed=107 metrics=150 with_ties=150 ... mismatches=0 | 0 | 0 | [8,1024]
    brute n=5 K=3 kind=1 seed=108 metrics=150 with_ties=150 ... mismatches=0 | 0 | 0 | [8,120]
    brute n=6 K=0 kind=0 seed=109 metrics=5 with_ties=0 ... profiles/metric=2^30 | mismatches=0 | 0 | 0 | [40,160]
    brute n=6 K=4 kind=0 seed=110 metrics=5 with_ties=5 ... profiles/metric=2^30 | mismatches=0 | 0 | 0 | [128,1440]
    brute n=6 K=3 kind=1 seed=111 metrics=5 with_ties=5 ... profiles/metric=2^30 | mismatches=0 | 0 | 0 | [48,288]
(2 600 metrics at n=4,5 and 15 at n=6; about 1.9e10 profiles compared in total; full lines in run_brute.out.)
Every small metric tested has an equilibrium (as the author says). Note: the game depends only on the order of the
distances, and every order type of a symmetric matrix is realised by a metric of the form "constant + rank", so kind=0
with K=0 samples all tie-free games uniformly by order type. [P for the runs; the remark is elementary]

## 4. Two independent exhaustive checkers for the 26-point instance (both rely on Lemma 1; neither is a sampler)
**Checker A, sat_check.py** (SAT + refinement, my own encoding: Glucose4 instead of CaDiCaL, own sequential counters instead
of pysat's totalizer, no "no double purchase" axiom, two clause types, every refuting deviation re-checked by real greedy
graph search on the deviated network).  `python3 sat_check.py instance_26.txt` [P]:
    instance_26.txt: n=26 NO PURE NASH EQUILIBRIUM (UNSAT) rounds=80 redundant-edge clauses=805 cardinality clauses=72 deviations re-checked by graph search=877
**Checker B, grg.cpp mode dfs** (no SAT solver: backtracking over the 325 pairs with 4 states each - none / one buys /
other buys / both - with only sound pruning derived from Lemma 1(c): coverage still possible; each bought edge has a
private set; lower/upper bound on the optimum; exact minimum-hitting-set test when an agent is fully decided).
`./grg dfs instance_26.txt` [P]:
    dfs n=26 metric=yes search_nodes=1592351 NE_found=0 (search space exhausted)
The author's own `verify_no_ne.py` was not run by me; the two results above are independent of it.
Positive controls [P]:
    dfs n=16 metric=yes search_nodes=281759 NE_found=480 (search space exhausted)      (16-point variant of search/build16.py)
    definition-level verification of first NE (all cheaper deviations of every agent, graph search): IS A NASH EQUILIBRIUM
    instance_16_control.txt: n=16 NASH EQUILIBRIUM FOUND rounds=51 ...  definition-level verification ...: IS A NASH EQUILIBRIUM
    sat_check --small: metrics=2600 metrics where SAT NE-count != brute-force (definition) NE-count: 0
    (checker B's NE count equals the definition-level count on all 2 615 small metrics: column "DFS count != definition count" = 0)
Mutation controls (`python3 mutations.py`, both checkers agree wherever B finishes) [P]; found equilibria on 21-36 points are
certified by the local test only (definition-level verification is done for n<=20):
    original 26 points                                   SAT: NO NE   DFS: NO NE
    16 points, no twins                                  SAT: NE FOUND  DFS: NE FOUND (verified by definition)
    twins only on h helpers (21 pts)                     SAT: NO NE   DFS: NO NE        <- smaller counterexample, see 9
    twins only on g helpers (21 pts)                     SAT: NE FOUND  DFS: NE FOUND
    26 minus one twin h_{0,1} (25 pts)                   SAT: NE FOUND  DFS: NE FOUND
    26 minus one twin g_{0,1} (25 pts)                   SAT: NO NE   DFS: NO NE
    level 102 replaced by 101                            SAT: NE FOUND  DFS: NE FOUND
    level 102 replaced by 103                            SAT: NO NE   DFS: NO NE
    no centre z (25 pts)                                 SAT: NE FOUND  DFS: NE FOUND
    helper-helper 200 -> 150, core-core 10 -> 50, levels renumbered 11..17 (order-isomorphic)   NO NE / NO NE (as it must be)
    helper-helper 200 -> 102 (order changed)             SAT: NE FOUND  DFS: NE FOUND
    triplets instead of twins (36 pts)                   SAT: NO NE   (DFS not run, n>32)
    points relabelled by a random permutation            SAT: NO NE   DFS: NO NE
    ties broken at random, strict order kept, seeds 1..8 SAT: NE FOUND in every seed (DFS: timeout)   <- see 9
The answer changes in a sensible way: each ingredient the written proof uses (twin h helpers, level 102, centre z, all the
ties) is necessary, the ingredients it does not use are not.

## 5. The written reduction (steps 1-4) against the real sets C(u,v)  [P]  (`python3 checks.py instance_26.txt`)
    (B1) C(a,x)={x} for every helper x and both pair cores a: True;  every C(x,v) contains the pair of x: True (indeed all 5 cores: True)
    (B2) C(u,z)={z}, C(u,v)={v,z} for cores: True;  centre z: C(z,v)={v}, C(z,x)={x}∪cores (not discussed in PREUVE.md): True
    (B3) non-pair helper x lies only in C(u,x)={x}∪Q, Q⊆cores, twin gives {x'}∪Q: True
    (B4) the Q sets of core u are exactly {u+1,u+2},{u+2,u+3},{u+3,u+4},{u+4,u+1},{u+1,u+2,u+3},{u+2,u+3,u+4} with the stated helpers: True
    (B5) shapes of all C(u,v) for a core u: [(x), (z), (1,z), (2,z), (3,z), (4,z), (1,2,x), (1,4,x), (2,3,x), (3,4,x), (1,2,3,x), (2,3,4,x)]
    (C) pentagon game: profiles=1048576 (of which with a doubly bought edge: 989527), pure NE=0 (with double edge: 0)
Every factual sentence of steps 1-4 is true on the instance. The pentagon game has no pure NE over all 2^20 profiles, double
purchases included (the author's pentagon.py only enumerates the 3^10 profiles without double purchase; the omission is harmless).
Gaps in the *writing* (all fillable, none an error):
- G1. The centre z is never treated as a player. Needed and true: C(z,v)={v} for cores, C(z,x) ⊇ cores, so z is adjacent to all
  cores and buys nothing else; each edge z-core is bought by exactly one side, and whichever side buys it, it is mandatory for both.
- G2. Step 4 ends with "donc" where an argument is needed: if T_u (cores bought by u) were not a best response in the pentagon
  game, a smaller T' would give the smaller strategy (8 mandatory helpers) ∪ ({z} if z does not buy u) ∪ T' in the instance,
  which meets every C(u,v) because the two triples contain pentagon pairs and steps 1-3 fix everything else. One sentence is missing.
- G3. Step 1 does not say that helpers buy nothing at all (in particular not z and not other helpers); it follows from S_x=∅
  as derived, but step 3 uses "x' n'achète rien" silently (that is why u must buy x' itself).

## 6. Euclidean embedding  [P]  (checks.py, exact rational arithmetic, double-centred Gram matrix, different from the author's base-point Gram)
    (D) centred Gram matrix exact: positive semidefinite=True, rank=25, smallest pivot=250268.7  => isometric embedding in R^25 exists and in no lower dimension
    (float cross-check) eigenvalues: min=-2.328e-10, second=475363.6, max=720087.9; #eig>1: 25
True, but weak: 26 points whose distances all lie in [1001,1200] are a perturbed regular simplex; such a metric is always
Euclidean in dimension n-1. The affine dimension is exactly 25, so this particular matrix says nothing about R^24 or below.

## 7. Novelty search (not a proof of novelty)
- export.arxiv.org API: `all:"greedy routing" AND all:Nash`, `all:"greedy routing" AND all:equilibria`, `all:"greedy routing
  reachability" OR au:Machaira OR all:"greedy routing game"`: only 2601.23126 (v1 only) and its predecessor 2403.15307
  (Berger, Friedrich, Lenzner, Machaira, Ruff, "Strategic Network Creation for Enabling Greedy Routing", AAAI'25; not read by me). [C]
- api.openalex.org: full-text search "greedy routing reachability games"; title filter; `cites:W7162258214` -> one citing
  record, an unrelated SSRN philosophy text. No follow-up found. [C]
- zenodo.org/api: `"greedy routing" AND "Nash"` -> 0 hits. [C]
- api.semanticscholar.org: HTTP 429 (rate limited), **not searched**. Not searched either: DBLP, Google Scholar, the AAMAS 2026
  proceedings, the authors' pages. Nothing found where I looked; the indexes lag by months.

## 8. Defects found (none invalidates the result)
1. ENONCE.md understates the scope issue: in context the open problem concerns the authors' Euclidean construction (section 1).
2. ENONCE.md calls crosscheck/x.cpp an "énumération directe de la formulation 1". It is not: ne.h skips every profile with a doubly
   bought edge and computes best responses by hitting sets of reachability sets computed in the *undeviated* graph, i.e. it already
   uses the key step of Lemma 1(b). The conclusion is nevertheless right (my definition-level brute force, section 3).
3. PREUVE.md steps 1-4: gaps G1, G2, G3 above.
4. PREUVE.md "Non traité : ... dimensions entre 2 et 24" is too pessimistic: dropping the 5 g-twins gives a 21-point sub-metric
   with no equilibrium [P, both checkers], Euclidean in dimension <= 20 as a subset of a Euclidean set. The g-twins are not needed.
5. PREUVE.md should say explicitly that the result needs ties: every random tie-breaking I tried has an equilibrium (section 4).
6. verify_no_ne.py: header says "any n<=~20" but is used at n=26; unused parameter `cand_limit`; a stale half-sentence comment
   ("forbid owning any |Sx|+1 of... (add for all subsets of current T_u)"). Cosmetic. Its min-hitting-set routine enumerates
   combinations by brute force, which is why it needs minutes where 0.5 s suffices.
7. pentagon.py and the SAT check exclude double purchases by fiat (justified by footnote 1 / Lemma 1, but it is an assumption of
   the program, not something it checks). My programs do not exclude them and get the same answer.
8. "Trouvé par recherche SAT (search/cegar.py 5 gen)": provenance claim, not checked, irrelevant to correctness.

## 9. Final assessment
**Verdict: confirmed.** [P] instance_26.txt is a metric; [P] by two independent exhaustive searches of mine it has no pure Nash
equilibrium, given Lemma 1; [P] Lemma 1 agrees with the raw definition on 1.9e10 profiles and I find its written proof
complete; [P] the written reduction to the pentagon game is factually correct and the pentagon game has no pure NE;
[P] the metric is Euclidean of affine dimension exactly 25.

**Weakest point.** Not correctness but significance: (i) the counterexample lives entirely on exact ties (7 distance values among
325 pairs; a point strictly closer is required, so ties block routing). 8 out of 8 random tie-breaking perturbations have an
equilibrium. (ii) "Euclidean" is obtained only at dimension n-1 (25, or 20 for the 21-point sub-instance), whereas the paper's
open problem is attached to its Euclidean construction and its headline setting is the plane. Whether the authors would regard a
highly degenerate, high-dimensional instance as settling their open problem is a matter of interpretation [G]; the paper's
model does allow it [C]. The plane, fixed low dimension, and tie-free metrics all remain open, as PREUVE.md says.

**What it depends on.** Lemma 1 (hand proof, plus brute-force agreement at n<=6 only: the lemma is not machine-checked at n=26);
correctness of my two checkers (cross-validated against definition-level brute force on 2 615 small metrics, positive and
mutation controls) and of Glucose4 for checker A only; reading of the model from arXiv v1 (strict inequality, ties allowed).

**What would change my mind.** A strategy profile on instance_26.txt that survives a definition-level check; a flaw in Lemma 1(b)
(e.g. a profile, at any n, where definition and local test disagree); evidence that the published AAMAS version or the authors
restrict the model to distinct distances / general position or to fixed-dimension Euclidean space (the result would then be
correct but would not answer their question); or a prior publication of the same non-existence result.

## Files (all runnable; `sh run_all.sh` runs everything, about 8 minutes on 4 cores)
- grg.cpp: `g++ -O2 -std=c++17 -o grg grg.cpp`; `./grg brute n K R seed kind [dumpfile]`, `./grg dfs FILE [limit] [strong]`
- sat_check.py: `python3 sat_check.py FILE` or `--small small.txt`;  checks.py: `python3 checks.py instance_26.txt`
- mutations.py, run_brute.sh, run_all.sh; outputs: checks.out sat26.out dfs26.out dfs16.out sat16.out run_brute.out
  sat_small.out mutations.out (mutations.out shipped here was produced with a 120 s DFS limit; the script now uses 20 s).
- Seeds are fixed in the scripts (brute: 101-111; mutations: permutation seed 1, tie-breaking seeds 1-8).
