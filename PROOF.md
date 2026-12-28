# Proof that the 26-point instance has no pure Nash equilibrium

Notation: N_u is the set of neighbours of u in the network, I_u the set of agents who bought the edge to u, S_u the set bought by u, and C(u,v) = { y ≠ u : d(y,v) < d(u,v) } (it contains v).

## Lemma 1 (local characterisation)

(a) If N_u meets C(u,v) for all u ≠ v, greedy routing works for everybody.
(b) If greedy routing works for everybody and u replaces S_u by S', then u still has a greedy path to every v if and only if I_u ∪ S' meets every C(u,v).
(c) Hence a profile is an equilibrium if and only if, for every u, S_u has minimum size among the sets S such that I_u ∪ S meets all C(u,v), v ≠ u.

Proof. (a) Induction on the rank of d(x,v): x has a neighbour y strictly closer to v, and y has a greedy path. (b) "Only if": the first step of a greedy path is a neighbour of u strictly closer to v, and after the deviation the neighbours of u are I_u ∪ S'. "If": take y in (I_u ∪ S') ∩ C(u,v). Before the deviation y has a greedy path to v; all its points are at distance at most d(y,v) < d(u,v) from v, so the path avoids u and every edge at u, and it still exists after the deviation. (c) In an equilibrium all costs are finite (buying all edges gives a finite cost), so routing works for everybody and (b) applies. Conversely, if the local condition holds for every u, (a) gives routing for everybody and (b) says nobody can do better. Note that such an S_u is disjoint from I_u, so no edge is bought twice. ∎

## The instance

Points: cores c_0..c_4 (indices 0..4), hub z (index 5), helpers h_{i,t} = 6+2i+t with pair {c_i, c_{i+1}} and g_{i,t} = 16+2i+t with pair {c_{i-1}, c_{i+1}}, i mod 5, t in {0,1} (two twins per pair).
Distances before adding 1000: core-core 10; core-hub 1; helper-helper 200; hub-helper 103; core-helper 100 if the core is in the helper's pair, otherwise 101, except that for g_{i,t} the cores c_{i+2} and c_{i+3} are at 102. Adding 1000 to every distance keeps the order of distances and gives the triangle inequality (1200 ≤ 1001 + 1001).

## The pentagon game

Players u mod 5. Player u needs a neighbour in each of {u+1,u+2}, {u+2,u+3}, {u+3,u+4}, {u+4,u+1} and pays the number of edges it buys (infinite cost if one of them is missed). It has no pure equilibrium: `pentagon.py` (59 049 profiles) and `review/checks.py` (2^20 profiles, edges bought twice included).

## Reduction

Let s be an equilibrium of the instance; we use Lemma 1(c).

1. Helper x with pair {a,b}: C(a,x) = C(b,x) = {x}, so a and b are neighbours of x. Every C(x,v) contains a and b (for v a core, z or a helper, all cores are strictly closer to v than x is; for v = a, a itself). If a ∈ I_x, then x has nothing left to meet, so S_x = ∅, so b ∈ I_x too. If a ∉ I_x, then a ∈ S_x; b ∈ I_x would give S_x = ∅, so b ∈ S_x and |S_x| ≥ 2, although a single core is enough for x: contradiction. Hence S_x = ∅, and every core buys the 8 helpers whose pair contains it.
2. Core u: C(u,z) = {z}, so u is a neighbour of z, and C(u,v) = {v,z} for a core v is met by z. The hub as a player: C(z,v) = {v} for a core v and C(z,x) = {x} ∪ cores for a helper x. Being adjacent to the five cores is all it needs, and it buys no helper. Each hub-core edge may belong to either endpoint; this does not matter below because z lies in no set C(u,x), x a helper.
3. By step 1, helpers buy nothing, so no helper is in I_u. A helper x whose pair does not contain u lies in exactly one set of u, namely C(u,x) = {x} ∪ Q with Q a set of cores; its twin x' gives {x'} ∪ Q. If u bought x: either a core of Q is a neighbour of u and x is useless, or u also buys x' and a single core of Q replaces both. In both cases S_u is not minimum. So u buys no such helper.
4. For player u the sets Q are {u+1,u+2}, {u+2,u+3}, {u+3,u+4} (helpers h), {u-1,u+1} (helpers g_u), and {u+1,u+2,u+3}, {u+2,u+3,u+4} (helpers g_{u+2}, g_{u+3}); each of the last two contains two of the four pairs. Let K_u be the cores bought by u and J_u the cores that bought u. By steps 1 to 3, K_u ∪ J_u meets the four pairs. If K_u were not of minimum size for this (J_u being fixed), a smaller K' together with the other purchases of u would be a cheaper reply in the instance: all sets of u stay met (those of helpers by K' ∪ J_u, the others by z and the forced helpers). So the purchases between cores form an equilibrium of the pentagon game, which has none. Contradiction. ∎

The same statement is checked by exhaustive search on the whole instance by `verify_no_ne.py` and by the two programs in `review/` (`sat_check.py`, `grg.cpp`). All three use Lemma 1(c). The 21-point instance is covered by these searches only, not by the proof above: there the g helpers have no twin and step 3 does not apply.
