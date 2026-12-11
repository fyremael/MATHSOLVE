# SCC-001: exact affine flag graph and chronological saturation at ten gates

Status: author-derived mathematical result with finite exhaustive necessary-envelope replay; not independent mathematical adjudication, Lean certification, or novelty assessment. Protected predecessor 1283c0ed4edd62ea8da9755ae18135f848b210f7 (PR #1586). One Boolean output, arbitrary affine operations and triangular binary AND reuse.

**Theorem.** For a bent function on sixteen input bits computed with ten AND gates and common feedback rank six, the affine inactive-flag family must contain zero. With the preceding kernel theorem, this forces the common kernel intersection to have dimension exactly one. The remaining rank-six sector and ranks three through five are open; the switched-bent target still has bounds [10,16].

## 1. Exact syndrome graph

Use the common spectral lift from TWO_SLACK_FEEDBACK_RIGIDITY and SIGNED_KERNEL_ROW_RIGIDITY. E=F2^20, D:E->F2^10 is strictly triangular in operand pairs, rank(D)=6, M:E->F2^16 is surjective, U=ker D, K0=U intersect ker M, k=dim K0. The target scaled spectrum is +/-4. Assume zero does not belong to the affine flag family F=1+c+im D. Its syndrome representation is
    F={I:H I=v}, H:F2^10->F2^4 surjective, ker H=im D, v!=0.
Write h_i=H e_i. A weight-one flag e_i occurs iff h_i=v. A weight-two flag e_i+e_j occurs iff h_i+h_j=v. This is the exact graph: a disjoint union of complete bipartite components indexed by unordered syndrome pairs {h,h+v}, with singleton flags on the side h=v. Empty strata can be ignored in upper bounds. We are counting possible flags, not asserting that their raw strata exist.

Choose six independent row indices J of D including its latest nonzero row. The four outside indices have independent quotient labels, since projection of im D to J is an isomorphism. Choose six independent raw column coordinates C. The latest nonzero row is supported strictly after its own pair, so at least one chosen column coordinate lies at a pair after that row. At this pair the flag is constant on F. Call it pair 9, and order the other three outside indices as 6,7,8, the six in J as 0,...,5. These are labels only, not chronology. In the syndrome basis h_6=1,h_7=2,h_8=4,h_9=8, all h_j for j in J are <8, since the pair-9 coordinate vanishes on im D. The fourth bit of v is the constant flag value f9. Thus the exact affine flag graph, before raw stratum constraints, is covered by h_j in {0,...,7} and v in {1,...,15}. No choice of chronology is excluded by this relabeling.

Let p_j be the number of selected column coordinates in pair j, so 0<=p_j<=2, sum p_j=6, p_9>=1. Put w_j=2^p_j. In units of 1/16 of normalized circular mass (normalization as in #1583), the necessary mass is 64. The upper mass of a singleton is min(16*2^-k,2w_i); of an edge it is min(16*2^-k,w_i w_j). This is the raw stratum-size and projection cap of #1583. Since zero is absent, k>=2 has already been excluded at rank six. It suffices to consider k=0,1.

## 2. Exact finite bound

Enumerate a,b counts of p=2 and p=1 among J, sorted by p; r=5-2a-b>=0. Enumerate the three other outside weights in nonincreasing order x,y,z in {0,1,2}, with x+y+z<=r. This covers their possible weights by permuting their independent quotient labels. The actual p_9 is at least one and at most two; if f9=1, enlarge p_9 to 2, which can only increase the mass; if f9=0 no low flag uses pair 9 and its weight is immaterial. Enumerate v with the specified fourth bit and nonzero syndrome. Enumerate all six h_j in 0..7 nondecreasing within each equal-weight group; every actual choice is represented by an index permutation. These permutations are only for the finite mass test, never for a chronological claim.

Sum the exact singleton and edge upper masses over the graph. The exhaustive integer computation in rank_six_flag_graph_replay.cpp gives:
    f9  k     tests       maximum  saturated    dimension exclusion  chronology exclusion
     0  0     3567228     64       10           5                    5
     0  1     3567228     64       1            1                    0
     1  0     4076832     60       0            0                    0
     1  1     4076832     52       0            0                    0
All counts are counts of necessary envelope profiles, not circuits. At f9=1 the maximum is strictly below 64. Every surviving profile has f9=0, v a single outside basis bit, all six h_j for j in J in {0,v}, and exactly seven vertices in A={i:h_i=0} and B={i:h_i=v}. The remaining three vertices have zero flag coordinate on all of F. Exactly five selected column coordinates lie in A union B. Every vertex there with p_i>0 belongs to at least two distinct singleton/edge supports, and in all survivors the uncapped sum also equals 64. These assertions are checked for every survivor. In particular no mass cap permits a row defect to be hidden behind a smaller cap.

## 3. Saturation forces local rows

Let R=row(D), W_I the raw coordinate row space on pairs I, d_I=dim(R intersect W_I). The raw stratum size is either zero or |U| 2^(-2|I|+d_I), with d_I<=sum_(i in I)p_i. Thus attainment of the uncapped mass upper bound forces the stratum nonempty and d_I=sum_(i in I)p_i: otherwise its mass is at most half the bound, including any signed projection cancellation. Since the total bound equals the demand 64, every singleton and edge in each surviving graph must attain its uncapped bound.

Restriction from R to C is an isomorphism. For each selected raw column c at a pair i let R_c be the unique row restricting to its unit vector on C. A full-mass flag I containing i forces R_c in W_I. As each weighted vertex belongs to at least two distinct flags (either two edges or a singleton and an edge), their coordinate supports intersect in W_{i}. Hence R_c is supported only at pair i. These rows are independent across all selected coordinates. In particular the total p_A=sum_(i in A)p_i and p_B=sum_(i in B)p_i give independent local rows supported in A and B respectively.

## 4. A joint dimension and chronology obstruction

In every surviving graph the flag family is exactly all vectors supported in A union B with odd B-parity. Indeed the seven corresponding syndrome labels are either 0 or v, and the resulting direction space has dimension six, equal to dim im D. Write its direction space V=F2^A direct sum E_B where E_B is the even-parity subspace of F2^B.

Each row R_c is a unique linear functional on V pulled back along D. For an A vertex i and a selected coordinate there, saturation of the edges {i,j} for all j in B gives actual preimages b of those flags, with b_i=0. Taking differences of these preimages shows the functional annihilates every e_j+e_l in B, hence E_B. For a B vertex j, saturation of its singleton and edges {i,j} for all i in A similarly shows its selected rows annihilate F2^A. Constant offsets in the affine flag equations cancel in the differences. Therefore
    p_A <= |A|,   p_B <= |B|-1.
The replay checks that six of the eleven profiles violate one of these inequalities.

The remaining five have p_B=|B|-1 and |B|>=2. The B-supported selected rows span the entire pullback of E_B^* (they annihilate F2^A and are independent). Consequently any raw vector supported outside B has zero B component under D: all the functionals in E_B^* vanish on that component. The full projection of D onto B must therefore be generated by raw operand pairs in B alone. But the chronologically latest row in B has no nonzero entry in any column pair in B, by strict triangularity. This forces the B image into the even-parity space with that coordinate zero, of dimension |B|-2. It cannot equal E_B, whose dimension is |B|-1. Contradiction. This argument uses actual gate chronology regardless of how the envelope labels were permuted.

Thus every rank-six ten-gate history with absent zero flag is impossible. If zero is present, an injective projection on its stratum (k=0) would have odd mass somewhere, contrary to bentness; #1586 excludes k>=2. The sole remaining rank-six sector has zero flag present and k=1. No claim that this sector is realizable.

## 5. Replay and limits

Compile with g++ -O3 -std=c++17 -Wall -Wextra research/SCC-001/rank_six_flag_graph_replay.cpp -o /tmp/rank-six-flag-graph; run the resulting executable. Exact integer enumeration checks 15,288,120 profiles across the four cases, their maximum masses, all eleven saturated profile properties, and the two exhaustive contradiction types. Initial local PASS capture 1491b66be691444aaf83aaa4cd51c1ad. Rerun signed_kernel_rigidity_replay.py as predecessor. This proof uses a finite exact inequality and symbolic dimension/chronology lemmas, not exhaustive enumeration of 10-gate circuits. The result is specific to sixteen-input bent targets at ten gates (four outside flag coordinates). It does not improve the numerical gate lower bound or establish a superlinear family. No independent mathematical certification or novelty claim.

Boundary: TEN_GATE_RANK_SIX_ABSENT_ZERO_FLAG_EXCLUDED__EXACT_SYNDROME_GRAPH__FULL_MASS_LOCAL_ROWS__CHRONOLOGICAL_EVEN_PARITY_CONFLICT__RANK_SIX_ZERO_PRESENT_K1_OPEN.
