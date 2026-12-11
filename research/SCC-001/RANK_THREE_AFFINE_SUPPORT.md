# SCC-001: extensive feedback support excludes common kernel dimension three or four in the zero-absent sector

Status: author-derived symbolic proof with exact necessary-envelope census, not independent adjudication, certification or novelty assessment. Protected base 559f55e87f05b9f7988af96ba86ef9420ec71fe2. Continues FEEDBACK_SUPPORT_DIMENSION (#1617), SPECTRAL_PRIMAL_NORMAL_FORM (#1615), RANK_THREE_CLIQUE_GEOMETRY (#1616). Same sixteen-input two-block switched-bent target, free affine operations and arbitrary triangular AND reuse.

**Result.** A ten-gate realization of this target with feedback rank three must have zero absent, at least six nonzero feedback rows, and common kernel dimension one or two. There are at most five low-weight flags. The rank-three zero-absent k=3 sector is excluded by 1056 saturated necessary extensions, of which 864 contradict primal unit-flag rigidity and 192 contradict a common polar equation. k=4 is excluded symbolically. No claim about k=1,2 or ranks four and five; [10,16] unchanged.

## 1. Support versus low-weight flags

Use E=F2^20, D:E->V=im D (rank three), U=ker D, M:E->F2^16 surjective, K=ker M, K0=K intersect U, k=dim K0. Let F=1+c+V be the affine inactive-flag family. It has eight distinct labels, and zero is absent by #1617. The support size r of V is at least six by essential dimension, at most nine by triangularity.

Each varying coordinate contributes four ones over the eight flags. If six chosen flags have weight at most two, every varying coordinate contributes at least two ones on them. Total weight is at most twelve and at least 2r>=12. Equality forces r=6, no constant-one positions, and both omitted labels equal to one at every varying position. They then coincide, impossible. Thus there are at most five flags of weight <=2. This also excludes seven or eight such flags by taking any six.

Only those flags matter modulo eight at scale 2^10. The common frequency quotient has 2^(k-1) cells; k>=1 by dimension, k<=4. At k=4 eight cells cannot be covered by five packets. No sign assumptions are needed.

## 2. Exact flag enumeration for k=3

Write N=|U|=2^17. Use the predecessor integer circular mass normalization: 16 times sum_frequency |Z|_8/(4N); the total target mass is eight and each of four cells requires two units. A column information set has three raw coordinates, at most two from each pair. At least one is at a constant flag coordinate: the latest nonzero row of D has nonzero entries only at strictly later pairs, all with zero feedback row, and must have nonzero restriction to any column information set. With p_I the number of selected coordinates on inactive pairs I, the raw mass upper bound is 2*2^p_I for a singleton and 2^p_I for an edge, capped by two in every cell.

Choose any three independent row coordinates of V as the first three labels (relabeling only, not gate chronology), and parameterize flags by their values u in F2^3 at these positions. Each coordinate is an affine function bit(a,u)=dot(a>>1,u)+(a&1), a in 0..15. The first three types are 2,4,8. The other seven can be sorted by type since we do not fix chronology yet. Enumerate all such tuples with 6<=r<=9, zero absent and some low flags. Enumerate selected coordinate multiset (three pair indices, no triple, at least one constant flag position). Sum raw caps; retain total at least eight. Enumerate the seven possible lines L=D(K) in V; its cosets index cells by u mod L (translation does not affect coverage). Retain every cell mass at least two.

There are 39407 flag profiles, 87297 flag/information-set extensions passing total mass, and 7916 passing the cell test. For each retain the multiset of coordinate types on the union of low flags and the list of their u labels. This gives 85 keys. Sorting these types and forgetting all other positions and the selected information set relaxes constraints, so no actual circuit is lost. Every omitted coordinate vanishes on all low flags; the full flag differences are still known on the retained keys. The actual affine offset 1+c is one of the eight labels, not necessarily the one at u=0; it must be enumerated separately below.

## 3. Common column span and attainability census

For each key let P_i be the two-column span at retained pair i and W the aggregate span at all omitted pairs. Enumerate P_i of rank <=2 in the kernel of the coordinate slope at i (strict chronology), and any of the sixteen subspaces W of F2^3. Require that the endpoint dependency graph is acyclic: if any direction in P_i is nonzero in row j then j must precede i. This is tested by repeatedly removing vertices with no remaining predecessors. We relax all chronology involving omitted pairs. Require the spans together have rank three. By PRIMAL_HYPERPLANE_FEEDBACK, a pair with span rank <=1 cannot cause rank loss on deletion in a minimal ten-gate history of this target. Check this for every retained pair.

For each low flag I compute C_I, the span of all columns outside I, and d_I=3-dim C_I. The raw stratum is nonempty iff u xor b belongs to C_I, where b is the affine parameter of 1+c; enumerate all eight b. A nonempty stratum has N*2^(-2|I|+d_I) elements. For an edge to contribute modulo eight the projection K0 onto its four raw coordinates must be injective, since every even-size fibre gives an even sum of signs. Hence d_I<=1, and its upper mass is min(2,2^d_I). For a singleton a nonzero residue requires d_I<=1: if d_I=2, U has zero projection on its pair, so the projection fibre has dimension three. A binary quadratic sign sum on a three-dimensional affine space is zero or has magnitude four or eight, so multiplying by two vanishes modulo eight. **When d_I=1, a fibre of dimension two with nondegenerate polar phase can contribute.** Do not discard this possibility. Assign mass at most two to either d_I=0 or d_I=1. These are necessary upper bounds only. Check total eight and two in each cell for each of the seven L.

The exact census tests 135894 common span tuples. 1056 extensions survive. Every survivor has four low flags, two singletons and two edges, each upper mass two in its own cell. Therefore every actual packet must saturate its bound. The replay asserts the following two exhaustive structural cases for every survivor.

## 4. Three retained positions: primal unit contradiction

864 extensions have three retained positions, say i,j,c. The low flags are {i},{j},{i,c},{j,c}. The difference of two actual flags is the full unit vector e_c in V (all omitted positions vanish on those flags). By PRIMAL_HYPERPLANE_FEEDBACK, P_c must have dimension two, and by SPECTRAL_PRIMAL_NORMAL_FORM its deletion loss must be zero. In every surviving tuple either dim P_c<2 or the other spans together have dimension <3. Both contradict the respective theorem. No spectral sign choices can cure this obstruction.

## 5. Six retained positions: shared singleton phase excludes an edge

The other 192 extensions have six retained positions, with singleton positions i,j and two disjoint edges. Both P_i=P_j=0, and both singleton deletion losses are zero. For at least one eligible edge I, the sum of its endpoint column spans is contained in the line spanned by u_i xor u_j. These properties are checked exactly in every surviving extension.

We prove that the two saturated singleton packets force that edge to vanish. Since P_i=0, U projects surjectively onto the two raw coordinates at pair i. A singleton stratum projects to at most a fraction 2^(a-2) of its cell, where a is the rank of K0 on that pair (count the U directions after imposing its two zero coordinates and then quotient by K0 intersect their kernel). Saturation forces a=2, since circular magnitude is capped at four. Its projection fibre then has dimension one, generated by a nonzero z_i in K0 with z_i zero on pair i. Saturation requires phase agreement on every such fibre of the nonempty stratum.

Let B be the polar form of the common quadratic sign Q. Agreement implies B(z_i,U intersect {b_i=0})=0 by differencing raw points. As P_i=0, U contains the entire raw coordinate plane at i, and z_i vanishes there, so B(z_i,U)=0. Hence z_i is symplectically dual to the row f D for some functional f on V: B(z_i,v)=f(Dv). Since P_j=0, z_i also vanishes at j. The j singleton is saturated too, so the kernel of K0 projection to pair j is a line and z_i=z_j=z. The shared phase equation on both singleton strata gives
    Q(b+z)+Q(b)=Q(z)+Q(0)+f(Db)=0.
Taking the difference between these equations yields f(u_i xor u_j)=0 (the common affine offset cancels). On the specified edge, both column spans are contained in this same line. Therefore the two raw pair components of z vanish there, by nondegeneracy of the local alternating form. Its edge projection fibre has even cardinality, and its signed residue multiplied by four vanishes modulo eight. This contradicts saturation of that edge. This uses the same actual common quadratic phase, not independent packet signs.

All 1056 extensions are thus impossible, proving the k=3 exclusion.

## 6. Replay and limits

Compile with g++ -O3 -std=c++17 -Wall -Wextra -Werror research/SCC-001/rank_three_affine_support_replay.cpp -o /tmp/scc-affine-support and run. The self-contained integer census covers the affine flag, shared span, offset and quotient possibilities; symbolic lemmas exclude all its final necessary envelopes. Initial exploratory Python enumeration timed out; C++ replaced it. Initial singleton mass filter incorrectly omitted the possible symplectic two-dimensional fibre at deletion loss one. Corrected filter includes it, with unchanged 1056 survivor count (capture 7765a90107aa4d1bbb7312212d4469cb); the final replay also asserts both singleton losses zero in the six-position case. Counts are not circuit counts, no existence or independent certification claimed. Replay predecessor support dimension and clique census.

Boundary: RANK_THREE_ZERO_ABSENT_KERNEL_AT_MOST_TWO__SUPPORT_LIMIT_FIVE_LOW_FLAGS__COMMON_SATURATED_SINGLETON_POLAR_CONFLICT__K1_K2_AND_RANKS_FOUR_FIVE_OPEN.
