# Second review: the publication text (README.md, PROOF.md) of "A greedy routing reachability game with no pure Nash equilibrium"

Scope: the text that is about to be published, not the result (already checked in `review/REVIEW.md`). I am an AI reviewer
working in a separate session; I wrote `verify_sets.py` and `tiebreak.py` myself and did not modify anything outside this folder.
Tags: [P] proved here by a script of mine or a run of mine, with the output quoted or stored in this folder;
[C] cited from a source I read myself; [S] assumed, not checked.

## Verdict in one line
**Publishable after the listed fixes** (section 7). The mathematics of PROOF.md is correct and I could not break it; `run_checks.sh`
reproduces `run_checks.out` exactly. The fixes are about wording: two statements are wrong or do not run as written, several
claim more than the published folder shows, and the description of the first review hides two facts a reader needs.

## 1. What I ran
- `python3 verify_sets.py ../publication/instance_26.txt ../publication/instance_21.txt` -> `verify_sets.out`, 21 checks, "ALL CHECKS PASSED" [P].
- `sh run_checks.sh` on a scratch copy: output identical to `publication/run_checks.out` (diff empty), 105 s on 4 cores [P]. Copy: `run_checks.rerun.out`.
- First reviewer's two programs on the file `instance_21.txt` itself (the first reviewer only ran them on a matrix it built) [P]:
  `instance_21.txt: n=21 NO PURE NASH EQUILIBRIUM (UNSAT) rounds=88 ...` and `dfs n=21 metric=yes search_nodes=360447 NE_found=0 (search space exhausted)`.
- `sh review/run_all.sh` on a scratch copy: all outputs identical, 503 s (section 4) [P].
- `search/cegar.py` for n = 2, 3, 4, 5 in mode `met`, and n = 5 in mode `gen` [P], see section 2 (line 36).
- `python3 tiebreak.py ...` -> `tiebreak.out`: 8 tie-breaking trials with all 325 distances distinct [P].
- `python3 not_always_euclidean.py` -> `not_always_euclidean.out`: an 8-point metric with distances in {1001, 1200} that is not Euclidean [P].
- The arXiv PDF 2601.23126v1 (fetched, converted with pdftotext, read: abstract, section 1.1, section 4 headings and theorem
  statements, conclusion) and the arXiv API record [C].
- Not done: I could not open the AAMAS 2026 proceedings version (a web search returns a PDF on the proceedings site; that host
  is not reachable from this session). DBLP is not reachable either.

## 2. README.md, sentence by sentence
Line numbers are those of `publication/README.md`. "OK" means I checked the sentence against the stated evidence.

**Line 1, title.** Fair: literally true (one game, no pure equilibrium) and the limits follow at once. It does not say
"undirected" or "with ties"; acceptable because the first paragraph and the limits say both. Optional: add a subtitle.

**Line 3.** "Cyrus White (whiteshade15)": the only author name in the folder [P, grep].

**Line 5.**
- "(arXiv:2601.23126v1, AAMAS 2026)". **Unsupported by what I could read.** The v1 PDF contains no venue line and the arXiv
  record has no comment or journal reference [C]. A web search does return a PDF of this title on the AAMAS 2026 proceedings
  site, so the venue is probably right, but neither the author's notes, nor the first reviewer, nor I have read that version.
- The quotation is a verbatim part of the conclusion [C], but it is cut in the middle of a sentence with no mark. Full text
  in the PDF: "Moreover, proving that exact equilibria exist is an exciting open problem. We believe that our construction
  might already yield Nash equilibria, but proving this is challenging and requires additional structural insights."
- "For the variant with undirected edges, in general metric spaces, exact equilibria do not always exist": OK given the
  earlier review; the paper does treat general metric spaces in the undirected section ("General Metrics. We first study the
  simplest way for finding a Nash equilibrium ...", "Theorem 7. In general metric spaces, every SO is a 2-NE.") [C].
- "`instance_21.txt` is a 21-point sub-instance with the same property": true [P: it is the restriction of `instance_26.txt`
  to points 0..15, 16, 18, 20, 22, 24; three programs find no equilibrium]. **Missing:** there is no written proof for it.
  PROOF.md step 3 uses the twin of every non-pair helper, and in the 21-point instance the g helpers have no twin.

**Line 9.**
- "7 distinct values for 325 pairs": OK [P].
- "(14 trials out of 14)". **Not supported by the published folder.** `review/mutations.out` holds 8 trials. The other 6 are
  the author's own (unpublished French notes: "6 essais de l'auteur, 8 du relecteur"); no script or output for them is in
  `publication/`. Also, the 8 documented trials do not break all ties: they report "312 / 306 / 302 / 303 / 309 / 305 / 309 /
  304 distinct of 325", so some ties remain in each. I ran 8 further trials with all 325 distances distinct:
  an equilibrium exists in all 8 (`tiebreak.out`) [P; found with the first reviewer's SAT search, certified by my own test of
  the local condition, not from the raw definition].
- "Metric spaces with pairwise distinct distances are not settled": OK, honest.

**Line 10.**
- "The metric is Euclidean, but only in dimension 25 (20 for the 21-point instance)": OK [P: positive definite, 25 and 20
  pivots, rerun]. 
- "its distances lie between 1001 and 1200, so it is a perturbed regular simplex": acceptable as a description. Note that the
  first reviewer's stronger remark in `review/REVIEW.md` section 6, "such a metric is always Euclidean in dimension n-1", is
  **false in general**: 8 points in two groups of 4, 1200 inside a group and 1001 between groups, is a metric that is not
  Euclidean (`not_always_euclidean.out`) [P]. The Euclidean claim rests on the exact Gram computation only. The README does
  not repeat the false remark, but REVIEW.md is published with it.
- "Nothing is shown for the plane, which is the paper's main setting, nor for any fixed dimension." **The last part is wrong,
  against the author.** The 21 points lie in R^20, hence in R^D for every D >= 20, and the game depends only on the
  distances. So Euclidean point sets without equilibrium exist in every dimension D >= 20. What is not shown is the plane and
  every dimension below 20. ("the paper's main setting": the abstract says "the realistic setting with agents in 2D Euclidean
  space" [C].)
- "The authors' sentence most naturally refers to their Euclidean construction, so their question stays open there": fair
  reading; "our construction" is the algorithm of Theorem 10, stated for "Euclidean metrics of dimension D > 0" [C]. With the
  correction above, the honest statement is: open in the plane and in low dimension, and open without ties.

**Line 11.** Matches `review/REVIEW.md` section 7 [C]; my single web query found only the paper, its 2024 predecessor and
aggregator pages. "Semantic Scholar, DBLP and the proceedings version were not searched" is honest but incomplete (Google
Scholar and the authors' pages were not searched either), and "the proceedings version" was not *read*, which is a different
and more important gap than not searching it.

**Line 15, model.** OK against section 1.1 of the PDF [C]: undirected edge {u,v} bought by u; network is the union; strict
decrease "d(x_i, v) > d(x_{i+1}, v)"; cost "c_u(s) = |S_u| + ω", ω "equal to 0 if greedy routing is enabled for agent u and
∞ otherwise". "Equal distances are allowed by the paper": more exactly, they are not excluded; I found no general-position
or distinct-distance assumption, and the paper defines nearest neighbours as a set, "the set N(u) consists of points in P
with minimum distance to u" [C].

**Line 19, lemma.** Statement OK (PROOF.md Lemma 1(c)). The explanation in brackets is imprecise: "a greedy path from a
neighbour y of u towards v only visits points closer to v than u" is true only for a neighbour y that is itself closer to v
than u; a neighbour that is not closer may well route through u.

**Line 21.** "(`pentagon.py`, all profiles)": overstated. `pentagon.py` enumerates the 3^10 = 59 049 profiles in which no edge
is bought twice (its own header says so). All 2^20 profiles are covered by `review/checks.py` (`checks.out` line (C)).
The cost when a pair is missed (infinite) is not stated.

**Line 23.** OK [P: each helper has exactly its two pair cores as nearest points; `build_instance.py` reproduces the file].
"the twins make it useless to buy a helper in place of a core" is true for the 26-point instance only.

**Line 27.** "about 3 minutes" contradicts `run_checks.sh` line 2 ("About 5 minutes"). Measured here: 105 s on 4 cores [P].

**Lines 29-30.** OK.

**Line 31.**
- "a separate reviewer": the reviewer was an AI agent in a separate session (author's notes: "agent distinct, programmes
  distincts") [C]. A reader will take "a separate reviewer" for a person. Line 38 says only "AI assistance".
- "who did not use the files above": it did not run or reuse the author's programs, but it used `instance_26.txt` and read
  `verify_no_ne.py` and `pentagon.py` (it comments on both). 
- The report reviews the French working notes ENONCE.md and PREUVE.md and mentions `crosscheck/x.cpp` and `ne.h`; none of
  these is in `publication/`. PROOF.md is a later English text that the first reviewer never saw (its three writing gaps G1
  to G3 are closed in PROOF.md; I checked that, section 3).
- "2 615 random metrics on 4 to 6 points, with and without ties, no disagreement": OK (4 x 500 + 4 x 150 + 3 x 5; `run_brute.out`).
- "without the twins, or without the hub, an equilibrium exists": OK (`mutations.out`); "without the twins" means without any
  twin (16 points), since without the g twins only (21 points) there is still no equilibrium.
- Not said: both of the reviewer's exhaustive searches rely on the lemma, as the author's does.
- "in about 8 minutes": the reviewer wrote "on 4 cores". See section 4.

**Line 32.** "how the pentagon game was found (SAT search over abstract games)": supported, I ran `cegar.py 5 gen 200000`:
"NO-NE GAME FOUND at iteration 59048", and the game printed is the pentagon game (minimal hitting sets of player 0 are {1,3}
and {2,4}) [P]. "the size reduction to 21 points": `minim.out` supports it, but `minim.py` cannot be run from this folder: it
opens `D26.txt` and calls `nesat2.py`, neither of which is published.

**Line 36.**
- "`search/cegar.py 5 met`" **fails as written**: `maxit=int(sys.argv[3])` gives "IndexError: list index out of range" [P].
  It also has to be started inside `search/` (it loads `./nelib.so`).
- "Every metric space on at most 5 points has an equilibrium" needs the runs for 2, 3, 4 and 5 points, not only 5. With a
  third argument all four end with UNSAT: "UNSAT after 1 / 6 / 132 / 8647 profiles: every game of this class with n=2 / 3 / 4
  / 5 has a pure NE" (7.7 s for n = 5) [P, with the author's program; I read it and found its encoding sound, but I did not
  write an independent one].
- "Sizes 6 to 20 are not settled": OK.

**Line 38.** "listed as open in the Boundless Research catalogue (CS-J-MECH-0100, 28 December 2026)": no link, nothing in the
folder; neither reviewer had access [S]. "(Claude)": a product name, not a model identifier; see section 6.

## 3. PROOF.md as mathematics
**Lemma 1.** I tried to break each part and could not.
(a) needs v ∈ C(u,v), i.e. distinct points at positive distance: true in a metric. (b) "if": the path of y stays at distance at
most d(y,v) < d(u,v) from v, so it avoids u; a deviation of u changes only edges at u. (c) both directions follow; a deviation
with finite cost must meet every C(u,v) by (b), so nothing cheaper exists. A doubly bought edge is excluded by minimality.

**Sets C(u,v)** [P, `verify_sets.out`, own script written from the text of PROOF.md]:
- The matrix equals the verbal description of "The instance" plus 1000; it is a metric with 7 values.
- Step 1: C(a,x) = {x}; every C(x,v) contains all five cores; each core is in the pair of exactly 8 helpers. The case
  analysis of step 1 is right: with a and b both forced neighbours of x, the reply of x is minimum only if both bought x.
- Step 2: C(u,z) = {z}; C(u,v) = {v,z}; C(z,v) = {v}; C(z,x) = {x} ∪ cores; z lies in no C(u,x); the hub's unique minimum
  reply is the set of cores that did not buy it.
- Step 3: a non-pair helper lies in exactly one set of u, C(u,x) = {x} ∪ Q with Q a non-empty set of cores, and the twin gives
  {x'} ∪ Q. The argument (x useless, or x and x' replaced by one core of Q) is right.
- Step 4, which helper gives which Q: exactly as stated. For u = 0: h_1 -> {1,2}, h_2 -> {2,3}, h_3 -> {3,4}, g_0 -> {1,4},
  g_2 -> {1,2,3}, g_3 -> {2,3,4}.
- Step 4, "each of the last two contains one of the pairs": true, and each contains **two** of the four pairs
  ({u+1,u+2,u+3} contains {u+1,u+2} and {u+2,u+3}).
- Step 4, lifting, including the case where u owns the hub edge: I enumerated, for every core u, every set J_u of cores and
  both owners of the hub edge (160 situations), all replies of u in the instance. The minimum size is always
  8 + [u owns the hub edge] + (pentagon minimum for J_u), and the minimum replies are exactly "8 pair helpers, z if u owns that
  edge, and a minimum pentagon reply". So a cheaper pentagon reply K' always gives a cheaper reply in the instance; z stays
  in "the other purchases of u" when u owns it. No minimum reply contains a non-pair helper.
- The pentagon game: `pentagon.py` reran with "profiles checked 59049 pure NE: 0" [P]; 2^20 profiles in `review/checks.out` [C].

**Defects of the text, none an error:**
- Last line: "checked directly on the whole instance" reads as a check from the definition. All three programs use Lemma 1(c).
- "The pentagon game": the cost when a pair is missed is not stated.
- The 21-point instance is not covered and PROOF.md does not say so (its title says 26 points, which is correct).

## 4. `run_checks.sh` and the 21-point claim
- `run_checks.sh`: 8 lines of output, identical to `run_checks.out` [P]. 105 s.
- 21 points, author's side: `verify_no_ne.py instance_21.txt` -> "NO PURE NASH EQUILIBRIUM (UNSAT after 39 refinement
  rounds), n=21" [P, rerun].
- 21 points, in `review/`: exactly one line of `mutations.out`, "twins only on h helpers (21 pts) n=21 SAT: NO NE (rounds 88)
  DFS: NO NE", produced by `mutations.py` on a matrix built by its own `build(2,1)`, plus item 4 of section 8 of REVIEW.md.
  `review/` does not contain or read `instance_21.txt`. The link between the two is: same points in the same order (cores,
  hub, h twins, one g per index), and my run of `sat_check.py` on the file gives the same "rounds=88" [P].
- `review/run_all.sh` on a scratch copy: all eight output files (`checks.out`, `sat26.out`, `dfs26.out`, `dfs16.out`,
  `sat16.out`, `run_brute.out`, `sat_small.out`, `mutations.out`) reproduced identically (diff empty) [P]. Time: 503 s on
  4 cores, while another job of mine used one core for 2 of those minutes; "about 8 minutes" is right for 4 cores.

## 5. Is "Limits" honest and complete?
Honest in spirit: ties, dimension and novelty are stated before the result is explained. What a specialist would still object to:
1. The dimension sentence is wrong in the direction that undersells the result (line 10, above).
2. "14 trials" is not documented; the documented trials keep some ties.
3. No limit says that every exhaustive search relies on the lemma, and that the lemma was compared with the raw definition
   only for 4 to 6 points (REVIEW.md says it: "the lemma is not machine-checked at n=26").
4. No limit says that the 21-point instance has no written proof.
5. No limit says that nobody has read the proceedings version, and that no human expert has reviewed the work: both reviews
   are by AI agents.
6. Context from the paper is missing, and a specialist will look for it: the paper already proves "Theorem 4. Best response
   cycles exist." and "Theorem 7. In general metric spaces, every SO is a 2-NE." [C]. So approximate equilibria always exist,
   and this example shows only that "2-approximate" cannot be improved to "exact" in general metric spaces with ties.
7. Optional: the author's notes record an unfinished attempt at an 86-point example without ties (solver did not conclude).
   Saying "an attempt at a tie-free example was inconclusive" would be more complete than "not settled".

## 6. Signature and privacy [P, grep over all 34 files of `publication/`, `review/` and `search/` included]
- Author name: only "Cyrus White (whiteshade15)", in README.md line 3 and LICENSE line 3. No other personal name.
- No e-mail address, no URL, no `/mnt/`, `/home/`, `/tmp/`, `/root/`, `/Users/` path, no hidden file, no binary file.
- No model identifier. The word "Claude" appears once (README line 38, the AI-assistance sentence). That is a product name;
  keep it or replace it by "an AI assistant" according to the author's wish.
- Left-over internal names (not private, but dangling): ENONCE.md, PREUVE.md, `crosscheck/x.cpp`, `ne.h` in REVIEW.md;
  PREUVE.md in `review/checks.py` and `checks.out`; `grg2.cpp` in `review/mutations.py` line 2; `D26.txt`, `nesat2.py`,
  `Dtrial.txt`, `Dmin.txt` in `search/minim.py`. "Boundless Research ... CS-J-MECH-0100" is an outside reference with no link.

## 7. Fixes, with replacement wording
Must fix (wrong, or does not run, or claims more than the folder shows):

**F1. README line 10.** Replace "Nothing is shown for the plane, which is the paper's main setting, nor for any fixed
dimension." by:
> Since 21 points in dimension 20 also lie in every higher dimension, Euclidean point sets without equilibrium exist in every dimension from 20 on (with ties). Nothing is shown for the plane, which is the paper's main setting, nor for any dimension below 20.

**F2. README line 9.** Replace "(14 trials out of 14)" by:
> (in all 16 trials kept here: 8 by the first reviewer, `review/mutations.out`, where 302 to 312 of the 325 distances are distinct, and 8 by the second reviewer with all 325 distances distinct, `review2/tiebreak.out`; these equilibria are certified by the lemma, not from the raw definition)

If `review2/` is not published, write instead: "(8 trials out of 8 in `review/mutations.out`; 302 to 312 of the 325 distances are distinct there, so some ties remain)".

**F3. README line 36.** Replace the bracket by:
> (`cd search && g++ -O2 -shared -fPIC -o nelib.so nelib.cpp && for n in 2 3 4 5; do python3 cegar.py $n met 1000000; done`, each run ends with "UNSAT ... every game of this class ... has a pure NE"; rerun by the second reviewer with this program, not checked with an independent one)

**F4. README line 31.** Replace "report and programs of a separate reviewer who did not use the files above:" by:
> report and programs of a separate review done by a second AI agent, which did not run or reuse the programs above (it shares only `instance_26.txt`). The report was written about the French working notes of this project (ENONCE.md for the statement, PREUVE.md for the proof, and an author's cross-check program), which are not included; README.md and PROOF.md are the later English versions. It contains:

and add after "mutation controls (...)": "Both searches use the lemma." and replace "without the twins" by "without any twin
(16 points)", and "in about 8 minutes" by "in about 8 minutes on 4 cores".

**F5. README line 5.** Replace "`instance_21.txt` is a 21-point sub-instance with the same property." by:
> `instance_21.txt` is a 21-point sub-instance (one g helper per pair instead of two) with the same property; for it there is no written proof, only three exhaustive searches (`verify_no_ne.py`, and the reviewer's two programs: line "twins only on h helpers (21 pts)" of `review/mutations.out`).

**F6. README line 5 and line 11.** Replace "(arXiv:2601.23126v1, AAMAS 2026)" by "(arXiv:2601.23126v1, 30 January 2026; a
version is in the AAMAS 2026 proceedings)" and replace the last sentence of line 11 by:
> Semantic Scholar, DBLP, Google Scholar and the authors' pages were not searched. The AAMAS 2026 proceedings version of the paper was not read: everything here refers to arXiv v1.

Better: read the proceedings version before publishing (model, footnote 1, conclusion) and then delete that last sentence.

**F7. README line 21.** Replace "(`pentagon.py`, all profiles)" by:
> (the cost is infinite if a pair is missed; `pentagon.py` checks the 59 049 profiles in which no edge is bought twice, `review/checks.py` all 2^20 profiles)

**F8. README line 27 and `run_checks.sh` line 2.** Use the same figure in both: "about 2 to 5 minutes".

**F9. Limits, add one bullet:**
> - Every exhaustive search here, the reviewer's two included, uses the lemma below. The lemma has a short written proof and was compared with the raw definition only on metrics with 4 to 6 points. The two reviews were done by AI agents; no human expert has checked this work.

Should fix (precision):

**F10. README line 19.** Replace "a greedy path from a neighbour y of u towards v only visits points closer to v than u" by
"a greedy path towards v from a neighbour y of u that is closer to v than u only visits points closer to v than u".

**F11. README line 5, quotation.** Give the full sentences: "Moreover, proving that exact equilibria exist is an exciting open
problem. We believe that our construction might already yield Nash equilibria, but proving this is challenging and requires
additional structural insights."

**F12. PROOF.md last line.** Replace by:
> The same statement is checked by exhaustive search on the whole instance by `verify_no_ne.py` and by the two programs in `review/` (`sat_check.py`, `grg.cpp`). All three use Lemma 1(c). The 21-point instance is covered by these searches only, not by the proof above: there the g helpers have no twin and step 3 does not apply.

**F13. PROOF.md step 4.** Replace "each of the last two contains one of the pairs" by "each of the last two contains two of
the four pairs". In "The pentagon game" add "(infinite cost if one of them is missed)" after "pays the number of edges it buys".

**F14. README, after line 11 or in "What else is known here", add the context:**
> The paper itself proves that best response dynamics can cycle (Theorem 4) and that approximate equilibria exist: in general metric spaces every social optimum is a 2-approximate equilibrium (Theorem 7). The example here shows only that "approximate" cannot always be replaced by "exact".

**F15. README line 15.** Replace "Equal distances are allowed by the paper" by "Equal distances are not excluded by the paper
(it assumes neither general position nor distinct distances)".

**F16. README, erratum for the published review** (do not edit REVIEW.md silently), one sentence in the `review/` item:
> One remark of that report is wrong (section 6: a metric with distances between 1001 and 1200 is not always Euclidean); the Euclidean claim rests on the exact Gram computation only.

**F17. Dangling names.** Either add to line 32 "`minim.py` is kept as a record and does not run here (it used working copies
named `D26.txt` and `nesat2.py`)", or rename inside `minim.py`. Fix the comment `grg2.cpp` -> `grg.cpp` in `review/mutations.py`
only with a note that the reviewer's file was touched. Give a link for the Boundless catalogue entry or drop the sentence.

## 8. Weakest point
Of the text: the description of the checking. A reader of line 31 will believe that a person independent of the author
reviewed the proof now published. In fact an AI agent reviewed an earlier French version, PROOF.md was not seen by it, and
every machine check of the 26-point claim (three programs, two authors) stands on one hand-proved lemma. None of this makes
the result doubtful to me, but the README must say it.
Of the substance, unchanged from the first review: the example needs exact ties and has affine dimension 20 or 25; with
F1 the dimension limit becomes "open below dimension 20" rather than "nothing for any fixed dimension".
Of my own review: I did not read the AAMAS proceedings version, and my tie-free equilibria are certified by the lemma only.

## 9. What would change my mind
- Towards "not publishable": the proceedings version restricting the model (distinct distances, general position) or
  withdrawing or changing the open-problem sentence; an earlier publication of the same example; a profile, at any size,
  where the raw definition and the local test of the lemma disagree.
- Towards "publishable as is": nothing short of the fixes F1 to F9; F3 in particular is a command that fails when typed.

## Files in this folder
- `verify_sets.py`, `verify_sets.out`: sets C(u,v), steps 1 to 4, lifting, identity of the 21-point file.
- `tiebreak.py`, `tiebreak.out`: 8 tie-free perturbations (needs the first reviewer's `sat_check.py`: first argument is its folder).
- `not_always_euclidean.py`, `not_always_euclidean.out`: counterexample to the remark in REVIEW.md section 6.
- `run_checks.rerun.out`: my rerun of the author's `run_checks.sh`.
