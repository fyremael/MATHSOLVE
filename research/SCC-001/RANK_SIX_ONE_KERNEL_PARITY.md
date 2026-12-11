# SCC-001: rank-six one-kernel parity and shared polar rows

Status: author-derived proof with exact finite necessary-envelope replay; not independent mathematical adjudication, Lean certification, or novelty assessment. Protected base 7693786fe6d92c499c7ec81de84eb4fc85a38472. Continues RANK_SIX_AFFINE_FLAG_GRAPH, SIGNED_KERNEL_ROW_RIGIDITY and TWO_SLACK_FEEDBACK_RIGIDITY. One Boolean output, free affine operations, unrestricted triangular binary AND reuse.

**Theorem.** Every ten-AND realization of a bent function on sixteen bits has common feedback rank at most five. The rank-six zero-present, common-kernel-dimension-one sector is impossible. The sixteen-input two-block switched-bent target still has unrestricted interval [10,16], with remaining ten-gate feedback ranks 3,4,5.

## 1. Setup and exact linear flag graph

Use E=F2^20, D:E->F2^10, M:E->F2^16, U=ker D, R=row(D)=U^perp and K0=U intersect ker M. Suppose rank D=6. The earlier results force the inactive flag family to be im D, containing zero, and dim K0=1. Let z be its unique nonzero vector. Write N=|U|=2^14. There are eight frequency cosets of M(U), each of size N/2. As in the predecessors measure circular mass modulo eight in units of 1/16 of sum_frequency |Z|_8/(4N), where Z=2^10 W_F is everywhere +/-4. Thus each coset requires eight units, and total mass at least 64.

Take six independent row indices J including the latest nonzero row of D and six independent raw column coordinates C. Let p_i in {0,1,2} count selected columns at raw pair i. A selected coordinate is required at a pair later than the latest nonzero row. Relabel this pair 9, the other outside pairs 6,7,8, and J as 0,...,5. These labels are not chronology. The outside syndrome labels are independent, so choose H:F2^10->F2^4 with ker H=im D and h_i=H e_i satisfying h_6=1,h_7=2,h_8=4,h_9=8. Because row 9 is zero, h_i<8 for i in J. Since the syndrome offset is zero, singleton flags occur iff h_i=0 and two-inactive flags iff h_i=h_j. Pair 9 appears in no such flag.

For I a low flag, let P_I be its affine raw stratum, W_I the row space supported on its pairs, d_I=dim(R intersect W_I) and p_I=sum p_i. As before |P_I|=0 or N 2^(-2|I|+d_I) and d_I<=p_I. The mass upper bounds are 4 for the all-active packet (magnitude at most 2 on its coset), 2*2^p_i for singleton i and min(8,2^p_I) for edges. These are raw count and projection cap bounds, allowing empty strata and all phases. The actual shared quotient L is a three-dimensional subspace of F2^6 (J coordinates of D(ker M)). Every flag term has a coset determined by its J-label modulo this same L, up to one common shift; name the all-active cell zero.

Enumerate all p profiles with a entries 2 and b entries 1 in J, sorted; r=5-2a-b>=0. The other three outside weights are x>=y>=z' in {0,1,2}, with sum<=r. Their independent syndrome labels may be permuted to sort them. Pair 9 has at least one selected coordinate; choose p_9=min(2,6-2a-b-x-y-z'), permitting harmless underallocated profiles that cannot be actual. It is absent from all low flags. Enumerate h_i in 0..7, nondecreasing among equal weights. All actual profiles appear up to the stated permutations. Enumerate all 1395 three-dimensional subspaces L by generating the distinct spans of triples of independent nonzero vectors; reduced coset representatives give an arbitrary common numbering of the eight cells. Sum the mass caps globally and in each cell. Exactly 44 of 509604 graph profiles survive the global test; 1220 of their 61380 quotient extensions pass the per-cell test. No claim of realizability is made.

## 2. One common kernel, not independent signs

Write z_i for the two coordinates of z at pair i. Its support mask is Z_s={i:z_i!=0}, any nonempty subset of the ten pairs. If z vanishes on I, the projection kernel of P_I is K0; otherwise it is zero. A two-inactive packet is therefore zero modulo eight unless I meets Z_s. If it meets Z_s then its magnitude is four. A singleton meeting Z_s has magnitude two and its d_i<=1 (one nonzero U coordinate direction is exhibited by z_i); if not meeting Z_s it has magnitude zero or four. The all-active packet has magnitude zero or two. For an edge meeting Z_s, d_I<=3. These statements follow either from the exact quadratic-fibre formula or from summing two signs. They hold on the whole frequency coset, also for empty supports.

Call magnitude-two packets odd because their residue divided by two is odd modulo two, irrespective of signs. All other packets are even. In any one frequency coset the XOR of odd packet supports must be empty: the target is divisible by four. If their upper masses are m_1,...,m_l and even mass upper sum e, then the total circular mass is at most
    e+min(sum m_i, 2*(sum m_i-max m_i)),
with the empty sum and maximum zero. Indeed any one odd support is contained in the union of all others, and all odd packets have the same magnitude two. Apply this to every cell using the raw caps with the z-touch restrictions. Out of 1248060 support-mask tests 1056 survive. All surviving profiles have h_i=0 on the six J indices. This property is asserted for every survivor by the replay; hence all six variable flags are independent coordinate flags and the others identically zero. Only the column profiles (2,1,1,1,0,0;0,0,0,1) and (2,2,1,0,0,0;0,0,0,1) remain.

## 3. Exact polar relations from the parity equations

Let B be the polar form of the common Q, the direct sum of nondegenerate alternating pair forms. Define the raw linear row ell_i(b)=B_i(z_i,b_i) (zero iff z_i=0), ell=sum_i ell_i=B(z,b). These rows vanish on z, so their restrictions to U descend to M(U). A coset of a particular flag has raw preimages b_I+u, u in U, and two preimages in each fibre differ by z. If z_i!=0, a singleton flag i projects to the points where the i-th pair of b_I+u lies in span(z_i), because exactly one of those two preimages can have that pair zero. This condition is precisely ell_i(b_I+u)=0. It is an affine hyperplane indicator on M(U), or the constant zero or one when the linear form vanishes there. The all-active packet has odd support where Q(b_0+u+z)+Q(b_0+u)=0, likewise an affine indicator with linear part ell restricted to U. The affine translations within each frequency coset change constants only.

Consequently parity zero in a nonzero quotient cell forces the sum of ell_i over touched singleton flags in that cell to vanish on U. In cell zero it forces ell plus the sum over zero-cell touched singletons to vanish on U. Summing all eight linear relations also gives the sum of ell_i over touched outside pairs in R. Thus for each nonzero cell l let G_l be its touched singleton indices, and let G_0 be the touched outside indices. For every nonempty G_l the nonzero row r_l=sum_(i in G_l) ell_i belongs to R. The supports of these mandatory rows are pairwise disjoint. This conclusion uses only the linear parts, never independent phase fitting.

## 4. Shared row-space deficits and forced support

The restriction of R to C is an isomorphism. Let S mark the pairs on which ell_i has nonzero restriction to the selected columns. For every touched pair with p_i=2 it must be marked; with p_i=0 it cannot be marked; with p_i=1 either is possible. Enumerate all such S. Every nonempty G_l must meet S, otherwise its nonzero mandatory row is invisible on C. For a flag I, if a mandatory row has all its selected coordinates in I but has support outside I, it provides a direction in the preimage of the selected-coordinate subspace on I that is not in W_I. Moreover all such directions are linearly independent modulo W_I, because their outside supports are disjoint. Thus
    d_I <= p_I - #{l: G_l nonempty, (G_l intersect S) subset I, G_l not subset I}.
Combine with d_I<=2|I|-1 when z touches I. Recompute the mass bounds with this new d_I (reject negative bounds) and the same odd-mass parity inequality in each cell. Exactly 450 extensions survive, counting the selection S, not actual raw row spaces.

Use the selected coordinates as a basis for R: for c in C let R_c be the unique row with restriction equal to the unit vector at c. For each packet with uncapped bound m=2*2^p_i (singleton) or 2^p_I (edge), whenever our current upper bound still equals m, test replacing that packet's cap by m/2 while retaining all other caps. If its cell then cannot attain eight, actual mass must exceed m/2; the raw-count formula forces d_I=p_I. Every selected basis row R_c with c at a pair in I must then be supported within I. Intersect these necessary support constraints across all such packets. No inference about saturation is made from a cap that was already reduced.

The exact row consistency test retains the selected information identity, the support intersections, all mandatory polar rows, and R z=0. It can be performed on six-bit columns independently except for the last equation. Normalize the pair coordinates as follows: if z_i!=0, choose the local basis so ell_i is one coordinate and z_i the other coordinate's unit vector. If p_i=1, preserve the selected basis vector and choose the remaining vector with the required ell_i value (zero when the selected vector has value one, one when it has value zero). For p_i=2 choose any adapted basis of the selected plane, for p_i=0 any adapted basis of the pair. In characteristic two every invertible two-dimensional basis change preserves the alternating pair form. This preserves pair supports, the selection information isomorphism and triangularity; any affine phase change is irrelevant to the linear relations used here. Thus it suffices to use the selected first coordinate for p_i=1, and ell_i on the first coordinate for touched pairs in S, the second otherwise.

For each raw column j, its six-bit row-basis vector v must be zero on rows forbidden by the support intersections, equal to the appropriate unit vector if selected, and satisfy each mandatory-row equation. In the latter equation the coefficient vector is r_l restricted to C and its right hand side is ell_i on column j if i is in G_l, zero otherwise. Enumerate all submasks of allowed rows and keep those satisfying these conditions. A column with no possibilities is a contradiction. For columns where z is nonzero, start with the reachable sum zero and repeatedly take all XOR sums with the allowed column vectors. If zero is not in the final reachable set, R z=0 is impossible. All other columns only need nonemptiness. This is an exact test for the stated linear constraints (still a relaxation of actual triangular realizability and actual phases).

Only nine profiles survive, each with p=(2,1,1,1,0,0;0,0,0,1), Z_s intersect J={1,2,3,4,5}, and the singleton cells of indices 0,1,2,3 distinct and nonzero. The remaining singleton indices 4 and 5 are in cell zero. The replay asserts these properties for each of the nine profiles. By the polar equations, ell_1,ell_2,ell_3 and the sum ell_out over outside pairs lie in R. In contrast ell_4+ell_5 is nonzero (disjoint nonzero pair supports) but invisible on C, so cannot be in R. Since z_0=0, ell=ell_1+ell_2+ell_3+ell_4+ell_5+ell_out is not in R.

## 5. Final deficit in the all-active cell

Because ell does not vanish on U, its descended affine parity equation on M(U) is nonconstant. The all-active packet is supported on exactly half of its cell, and has magnitude two there. Its normalized mass in our integer units is therefore two, not four. Singleton flags 4 and 5 touch z and have p_i=0, so their mass upper bound is two each. The only edge in cell zero is {4,5} (all other singleton cells are distinct nonzero), of mass at most one. Outside pairs are constant zero flags. All other packets have at least three inactive positions and vanish modulo eight. The mass upper bound in cell zero is
    2+2+2+1 = 7 < 8.
This contradiction eliminates every one of the remaining nine configurations. Together with the predecessor exclusions, rank six is impossible at sixteen inputs and ten gates.

A corollary from COMMON_FEEDBACK_RANK, which bounds degree by rank(D)+2, is that any sixteen-input bent function of degree eight requires at least eleven ANDs. This follows by padding any shorter circuit to ten gates with unused gates if needed. For example, on two eight-bit blocks, x dot y + product_i y_i is bent (character summation over x) and has degree eight. This corollary is distinct from the switched-bent target of degree four. No stronger numerical lower bound for that target follows yet.

## 6. Exact replay and boundary

Compile and run:
    g++ -O3 -std=c++17 -Wall -Wextra -Werror research/SCC-001/rank_six_one_kernel_replay.cpp -o /tmp/rank-six-one-kernel
    /tmp/rank-six-one-kernel
The replay independently checks the entire necessary-envelope census and survivor properties. Counts:
    graph profiles             509604
    global mass survivors          44
    common quotient tests       61380
    quotient survivors           1220
    kernel support tests      1248060
    odd-mass survivors           1056
    mandatory-row survivors       450
    forced-row consistency          9
    final zero-cell survivors       0
These counts have different extension bases at successive stages; they are neither counts of distinct circuits nor claims of actual realizability. Initial local exact result capture 3d89b641b5084d29940b4e6dba416119. The final row-space test includes only necessary constraints, and every actual history is represented by a profile via the stated relabelings and basis choices. The predecessor rank-six graph replay is required. Independent mathematical scrutiny, novelty assessment and Lean certification remain outstanding.

Boundary: TEN_GATE_BENT_FEEDBACK_RANK_AT_MOST_FIVE__ONE_KERNEL_POLAR_PARITY__COMMON_ROW_DEFICIT__ZERO_CELL_SEVEN_LT_EIGHT__SWITCHED_BENT_RANKS_THREE_THROUGH_FIVE_OPEN.
