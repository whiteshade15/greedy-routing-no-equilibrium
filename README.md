# A greedy routing reachability game with no pure Nash equilibrium

Cyrus White (whiteshade15)

**Result.** Lenzner and Machaira, "Greedy Routing Reachability Games" (arXiv:2601.23126v1, 30 January 2026; a version is in the AAMAS 2026 proceedings), study a network creation game on the points of a metric space and write in their conclusion: "Moreover, proving that exact equilibria exist is an exciting open problem. We believe that our construction might already yield Nash equilibria, but proving this is challenging and requires additional structural insights.". For the variant with undirected edges, in general metric spaces, exact equilibria do not always exist: `instance_26.txt` is a metric space on 26 points whose game has no pure Nash equilibrium. `instance_21.txt` is a 21-point sub-instance (one g helper per pair instead of two) with the same property; for it there is no written proof, only three exhaustive searches (`verify_no_ne.py`, and the first reviewer's two programs: line "twins only on h helpers (21 pts)" of `review/mutations.out`, rerun on the file itself by the second reviewer).

**Limits, stated first.**

- The example relies on exact ties between distances (7 distinct values for 325 pairs). When the ties are broken at random while keeping the strict order, an equilibrium reappears (in all 16 trials kept here: 8 by the first reviewer, `review/mutations.out`, where 302 to 312 of the 325 distances are distinct, and 8 by the second reviewer with all 325 distances distinct, `review2/tiebreak.out`; these equilibria are certified by the lemma, not from the raw definition). Metric spaces with pairwise distinct distances are not settled.
- The metric is Euclidean, but only in dimension 25 (20 for the 21-point instance): its distances lie between 1001 and 1200, so it is a perturbed regular simplex. Since 21 points in dimension 20 also lie in every higher dimension, Euclidean point sets without equilibrium exist in every dimension from 20 on (with ties). Nothing is shown for the plane, which is the paper's main setting, nor for any dimension below 20. The authors' sentence most naturally refers to their Euclidean construction, so their question stays open there.
- Novelty is not established. On 28 December 2026 nothing was found in the arXiv API, OpenAlex (title search and works citing the paper) and Zenodo. Semantic Scholar, DBLP, Google Scholar and the authors' pages were not searched. The AAMAS 2026 proceedings version of the paper was not read: everything here refers to arXiv v1.
- Every exhaustive search here, the reviewers' programs included, uses the lemma below. The lemma has a short written proof and was compared with the raw definition only on metrics with 4 to 6 points. The two reviews were done by AI agents; no human expert has checked this work.
- The paper itself proves that best response dynamics can cycle (Theorem 4) and that approximate equilibria exist: in general metric spaces every social optimum is a 2-approximate equilibrium (Theorem 7). The example here shows only that "approximate" cannot always be replaced by "exact".

## Model

Each agent u, a point of a finite metric space (P, d), buys a set S_u of undirected edges {u,v}. The network is the union of all bought edges. A greedy routing path from u to v is a path along which the distance to v strictly decreases at every step. The cost of u is |S_u| if u has a greedy routing path to every other point, and infinite otherwise. A pure Nash equilibrium is a profile in which no agent can strictly lower its cost by changing its own set. Equal distances are not excluded by the paper (it assumes neither general position nor distinct distances) and block a greedy step.

## Why there is no equilibrium

**Lemma.** Let C(u,v) = { y ≠ u : d(y,v) < d(u,v) } and let I_u be the set of agents who bought the edge to u. A profile is an equilibrium if and only if, for every u, S_u is a smallest set S such that I_u ∪ S meets C(u,v) for every v ≠ u. (If greedy routing works for everybody, a greedy path towards v from a neighbour y of u that is closer to v than u only visits points closer to v than u, so it never uses u; hence a deviation of u is judged by its new neighbourhood alone.)

**Pentagon game.** Five players u in Z/5; player u needs a neighbour in each of {u+1,u+2}, {u+2,u+3}, {u+3,u+4}, {u+4,u+1} and pays one per bought edge. This abstract game has no pure equilibrium (the cost is infinite if a pair is missed; `pentagon.py` checks the 59 049 profiles in which no edge is bought twice, `review/checks.py` all 2^20 profiles).

**Instance.** Five core points, one hub close to all cores, and 20 helper points in twin pairs, each helper having two cores as its nearest points. The hub removes all constraints between cores except those created by helpers; the twins make it useless to buy a helper in place of a core. The equilibria of the instance then restrict to equilibria of the pentagon game, which has none. The full argument is in `PROOF.md`; distances are generated by `build_instance.py`.

## Checking

    pip install python-sat && sh run_checks.sh      # about 2 to 5 minutes; expected output in run_checks.out

- `verify_no_ne.py`: exact search on the whole instance (SAT with refinement, using the lemma). Expected: `NO PURE NASH EQUILIBRIUM`.
- `pentagon.py`: the abstract game. `check_euclidean.py`: exact Gram matrix test.
- `review/`: report and programs of a separate review done by a second AI agent, which did not run or reuse the programs above (it shares only `instance_26.txt`). The report was written about the French working notes of this project (ENONCE.md for the statement, PREUVE.md for the proof, and an author's cross-check program), which are not included; README.md and PROOF.md are the later English versions. One remark of that report is wrong (section 6: a metric with distances between 1001 and 1200 is not always Euclidean, see `review2/not_always_euclidean.py`); the Euclidean claim rests on the exact Gram computation only. It contains: a SAT search with a different solver and encoding, a backtracking search in C++ (both searches use the lemma), a brute-force test of the lemma against the raw definition (2 615 random metrics on 4 to 6 points, with and without ties, no disagreement), and mutation controls (for example: without any twin (16 points), or without the hub, an equilibrium exists). `sh review/run_all.sh` reruns them in about 8 minutes on 4 cores.
- `review2/`: report and programs of a third AI agent that reviewed an earlier draft of this README and of PROOF.md (the line numbers and quotations in its report refer to that draft; its corrections are applied here). It checked every set C(u,v) used in the proof against `instance_26.txt` (`verify_sets.py`) and the tie-breaking trials (`tiebreak.py`).
- `search/`: how the pentagon game was found (SAT search over abstract games) and the size reduction to 21 points (`minim.py`, run from `search/`). Not needed for the proof.

## What else is known here

Every metric space on at most 5 points has an equilibrium (`cd search && g++ -O2 -shared -fPIC -o nelib.so nelib.cpp && for n in 2 3 4 5; do python3 cegar.py $n met 1000000; done`; each run ends with "UNSAT ... every game of this class ... has a pure NE"; rerun by the second reviewer with this program, not checked with an independent one). Sizes 6 to 20 are not settled.

The question is listed as open (card CS-J-MECH-0100, read on 28 December 2026) in the Boundless Research catalogue of open problems, https://github.com/BoundlessResearch/OpenProblems. This work was done with AI assistance (Claude).

## Licence

MIT, see `LICENSE`.
