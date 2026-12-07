# SCC-001: visible-bank quotient fibres and common-period obstruction

Status: author-derived exploratory proofs and exact finite certificates, not independent adjudication, Lean certification or novelty assessment. Research base f04a4c61a8df4ca8d1503c93a53b0f26be009cd3. Continues [five-gate indexed rigidity](FIVE_GATE_INDEXED_RIGIDITY.md), [hidden selector acquisition](HIDDEN_SELECTOR_ACQUISITION.md) and [direct-sum acquisition](DIRECT_SUM_ACQUISITION.md). Mixed ANDs charged, arbitrary local functions free, one Boolean output. The five-versus-six question for two copies of T1 remains open in the unrestricted model. This note excludes a further rank-loss sector through the indexed opposite fibres, and supplies a separate kernel-independent obstruction to common translation periods.

## 1. A one-sided visible-bank capacity theorem

Use the predecessor independent-selector kernel on disjoint formal raw pairs:

$$
H=\sum_{j=1}^h\left[(p_j+\sum_{i=1}^{r_j}u_{ji}v_{ji})q_j+\sum_{i=1}^{r_j}c_{ji}u_{ji}v_{ji}\right]+\sum_{l=1}^a w_lz_l.
$$

Here r_j>=1, c_ji are bits, r=sum r_j, s=r+h+a. The actual output is H(L(x)+R(y)) plus free local terms, with arbitrary indexed local maps into the 2s raw coordinates. No blockwise, linear or surjective hypothesis on those maps. This is a specified kernel class, not a normal form for all feedback ranks >=2. The centered expansion has formal rank D=2s+2r, with row slots (u_i,v_i,u_iq,v_iq) for each source pair, q,t=p+sum u_i v_i for each group, and w,z for each independent pair. The opposite paired list is (V_i(Q+c_i),U_i(Q+c_i),V_i,U_i), T=P+sum U_i V_i,Q, and Z,W respectively. Centering can be performed with raw maps zero at the anchors: translate the kernel by the sum of their anchor signatures, change p_j by the linear cross terms from translated source products, adjust c_ji by the selector translation, absorb remaining affine terms locally. This preserves the form and the dimensions of the evaluated centered banks. In what follows raw maps are in this normalized convention.

Let the target be the XOR of b independent copies of the obstructed table T1. Its anchored coefficient sets are A^b and B^b in F2^(6b), with A,B exactly the sixteen-point sets of INDEXED_FACTORIZATION_RIGIDITY. Its centered rank v=6b. The actual row bank V is the direct sum of b copies of the six-dimensional linear-evaluation bank on A. Assume the span of ALL evaluated centered formal row slots is V (equivalently has dimension v). Call this row visibility. The opposite evaluated bank need not have rank v, and D may exceed v. In particular this is weaker than rank tightness. We prove that with k the number of singleton groups r_j=1,

$$
6b\leq 2s+k,\qquad 6b<2s+k\quad\text{if }k>0.
$$

The non-strict inequality follows from a core capacity argument; its strictness requires the opposite indexed fibres, not just ranks.

For a group with r_j=m, its row core is W_j=span(q,u_i,v_i,u_iq,v_iq:1<=i<=m), excluding t. By row visibility every function here lies in V, including the products. Decompose W_j as the direct sum of W0=span((1+q)u_i,(1+q)v_i) and W1=span(q,qu_i,qv_i), supported on the two selector fibres. If one branch vanishes, dim W_j<=2m+1. Otherwise the disjoint-support localization theorem of HIDDEN_SELECTOR_ACQUISITION places BOTH branches, hence all of W_j, in a single target block. Its selector q is then a nonzero member of that block bank. For a single A bank and a nonzero q, let U_q={u: u and qu belong to V_A} and let P_q:U_q->U_q be multiplication by q, an idempotent. Then W0 is contained in ker P_q, W1 in im P_q. The complete finite selector profile is the predecessor profile of DIRECT_SUM_ACQUISITION, independently recomputed here:

| dim ker | dim im | count |
|---:|---:|---:|
|0|2|21|
|0|3|4|
|1|1|21|
|1|2|9|
|2|1|5|
|2|2|1|
|3|1|1|
|5|1|1|

Since dim W0<=2m and dim W1<=2m+1, these eight profiles give dim W_j<=max(4,2m+1) for every m>=1, including the case of a vanished branch. Thus a singleton contributes at most four core dimensions; a larger group contributes at most 2m+1. There are h additional t slots and 2a independent-pair slots. Summing these upper bounds on the span yields v<=2r+h+k+h+2a=2s+k. If equality holds, every core must attain its individual ceiling, the cores are in direct sum W, and the t and independent-pair slots give a basis of V/W. Each singleton has core dimension four, necessarily supported on a single original block by the branch localization lemma (if one branch vanished, it would have dimension <=3). We now exclude this exact equality by considering even ONE such singleton.

## 2. Opposite-fibre compatibility excludes saturation

Fix a singleton core of dimension four in the equality case. Identify it as a subspace W_j of the six-dimensional coefficient space of its actual A block. Write its five evaluated functions as q,u,v,uq,vq, with products in the actual truth-function algebra. The two full signature maps can be arbitrarily nonlocal; we do NOT suppose their restrictions split across blocks.

In the target row bank V, the centered column at y has coefficient vector b(y) in B^b. The quotient b(y) mod W fixes all opposite Q_j and all opposite independent-pair coordinates, because the row t and pair slots form a basis modulo W. With Q for the chosen group fixed, its contribution to the core can vary only by a member of

$$
D(Q+c)=\mathrm{span}(q,uq+(Q+c)u,vq+(Q+c)v).
$$

Indeed the explicit contribution is u V(Q+c)+v U(Q+c)+q T+(uq)V+(vq)U, plus tQ. U,V,T can vary arbitrarily and independently as raw bits; granting all such choices is exact for that group. The tQ term is fixed. Take two prescribed opposite coefficient vectors differing only in this block, with their difference in W_j. Their quotient mod W agrees, so all extra-slot coefficients are equal. Subtract their expansions. Since the cores are in direct sum, the entire difference in W_j must come from this singleton's core contribution. Thus for every nonempty fibre C of B modulo W_j (keeping all other target column coordinates fixed), there must exist a SINGLE bit z such that

$$
C+C\subseteq D(z).
$$

Here C+C means the set of pairwise sums in the actual opposite coefficient set; it is equivalent to requiring the span of differences from any one representative to lie in D(z). No assertion that the formal features themselves are locally computable on the other side is used. This tests simultaneously all columns with the same quotient value, rather than a separate choice of selector for each pair.

The finite certificate is small and complete. Evaluate each of the 64 coefficient vectors on the sixteen A points as a 16-bit mask. For each of the 63 nonzero q, enumerate u<v with u,v nonzero and both product masks in the evaluation lookup table. Keep exactly the triples for which rank(q,u,v,uq,vq)=4. There are 36 such triples. For each, W_j is a four-dimensional subspace of F2^6. Partition the sixteen prescribed B vectors into cosets of W_j (compute a representative min(b+W_j)). Test the differences of every fibre against D(0) and D(1) by binary span membership. In EVERY one of the 36 triples all four nonempty cosets fail BOTH tests. That is 144 individually excluded opposite fibres. Swapping u,v changes neither W nor D; rank four requires all q,u,v nonzero with u!=v. This exhausts the required choices. Both offsets c are already allowed because z can take either value.

An independent reverse-side check uses the B bank for the row features and the prescribed A vectors for the opposite coefficients. Of its 216 rank-four triples, 108 have four nonempty fibres with allowed-bit masks (0,0,2,2), 72 have (0,1,1,1), and 36 have three fibres with (0,0,1). A mask of 0 means neither bit works, 1 means only zero, 2 only one, 3 both. Every reverse triple has a bad fibre. The canonical T0 control has 216 rank-four triples, each with three fibres and no bad fibre: 108 have masks (1,2,2), 108 have (1,1,2). The test is a necessary condition on a specified factorization, not in general sufficient. These are complete finite certificates for the fixed base sets, not statistical inferences from random embeddings.

Consequently equality v=2s+k is impossible if k>0. The row-visible independent-selector theorem follows for arbitrary b, arbitrary source counts and arbitrary local maps. In integer form, for k>0 it requires s>=3b-floor((k-1)/2); if k=0 it requires s>=3b. This is stronger than the previous rank-tight sector: formal rank D may exceed v, as long as all evaluated row slots belong to V. For TWO independent selector groups k<=2, so s>=3b whenever the row bank is visible. At s=5,b=2 no such realization exists. For the case of two singleton groups and one independent pair, D=14 and v=12; every five-gate realization in this class must have evaluated row rank at least 13. If the evaluated row and column ranks are m,n, rank-nullity gives m+n<=D+v=26, with each >=12. Hence only (13,12),(13,13),(14,12) remain in this class. If both cores have rank four on a visible opposite bank and its other slots complete the quotient basis, the reverse certificate excludes that configuration as well. This does NOT exclude all column-visible embeddings, arbitrary interacting feedback kernels, or even all rank-two histories with both echelon interaction bits zero: those need not have the independent-selector form. The five-versus-six unrestricted interval remains open.

## 3. A separate obstruction to common periods, with no kernel restriction

For the actual representation F(x,y)=A_0(x)+B_0(y)+H(L(x)+R(y)), let X,Y be the signature images in the raw group G=F2^(2s). Distinct target sign rows and columns modulo sign force each map injective. Define P_X={h:X+h=X}, P_Y={h:Y+h=Y}; these are linear subspaces. Any nonzero h in their intersection induces fixed-point-free permutations of BOTH index sets by translation, and preserves the absolute row Gram matrix: simultaneously translate the two signatures and H is unchanged, while local additions only change row and column signs. Therefore it is a fixed-point-free involution on rows preserving the graph whose vertices are rows and whose distinct vertices are adjacent iff their sign inner product is nonzero.

For T1 this graph has connected components of sizes nine and seven. In the signed edge presentation of the predecessor, delta=0 gives the connected line graph of K_(3,3). The six unsigned delta=1 edges form the connected line graph of K_(2,3), and the negative edge joins three of them, giving the second connected component. Distinct delta groups are orthogonal. For a tensor of b T1 sign matrices the Gram matrix is the tensor of their Gram matrices. Its nonzero graph, with loops permitted when describing the product, has connected components precisely the Cartesian products of the base components: a nonzero edge cannot change a component label, and paths inside a product can change one coordinate at a time because diagonals are nonzero. The unique largest component has 9^b vertices, an odd number. Any graph automorphism must preserve that component. A fixed-point-free involution cannot act on an odd set. Hence

$$
P_X\cap P_Y=\{0\}.
$$

This holds for every actual history, arbitrary feedback and arbitrary rank loss, and indeed every injective common translation embedding even without a gate restriction. Write p_X=dim P_X and p_Y=dim P_Y. Since each image has size 16^b, both p<=4b; also p_X+p_Y<=2s. The numbers of period cosets in the actual two images are 2^(4b-p_X),2^(4b-p_Y), so their product is at least 2^(8b-2s). At b=2,s=5 the summed period deficiencies are at least six. If one signature image is an affine eight-flat, the other period dimension is at most two; both affine images are impossible. This restriction concerns image sets and does not purport to count the nonlinear gates needed to construct local maps (which are free). Arbitrary aperiodic dense signature sets exist, so it is not a six-gate lower bound.

More generally if two row signatures differ by h and two column signatures differ by the SAME h, the four-corner Boolean difference of the table vanishes: the two kernel arguments occur twice and local terms cancel. In the anchored target representation a(x) dot b(y), this means that the spaces spanned by all a(x)+a(x') on h-matched row pairs and all b(y)+b(y') on h-matched column pairs are orthogonal under the common target pairing. Their dimensions sum to at most 6b. The period theorem is an independent global obstruction, stronger than the assertion that such individual pairs are compatible: full simultaneous matchings would give an impossible graph automorphism. Partial matchings need not preserve the full Gram graph, and cannot be ruled out by applying the odd-component argument to them. This gives concrete common-displacement constraints on the remaining indexed embeddings.

## 4. Exact evidence and next boundary

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/indexed_fibre_replay.py. Complete finite certificates: 63 nonzero selector profiles, 36 row rank-four triples and 144 incompatible fibres, 216 reverse triples and 828 fibres, 216 canonical control triples and 648 compatible fibres. Exact evaluation of 600 independent-selector expansions and 600 fixed-quotient differences, using varying numbers of source groups and source products, with independent offset bits. Literal two- and four-component Gram graphs of T1 and its two-block tensor. Also 180 common-period translation histories, 1,580 period actions preserving absolute Gram entries and 6,320 shared-displacement rectangles; seeds 2026120716 and 2026120717. PASS capture 66e09c65196a464bbade5cf9cfd4c5b1, SHA-256 1fc2be25104781d46e0d03f8fd63fc0541c65e30d3b8490c5f872f13ec838c30. A set/list equality error in the period test was corrected and the entire script replayed. Oversized staging command recovered by splitting. No independent verification. The finite tests establish the enumerated base certificates, and regression supports but does not replace the general deductions.

The remaining five-gate independent-selector embeddings require a hidden row direction, with the three rank pairs above in the two-singleton case. The next task is to derive quotient-fibre compatibility when a shared hidden row direction is allowed; simply applying the visible-bank test to the projection of a core is invalid because that projection need not preserve pointwise multiplication. A separate route is to quantify partial displacement compatibility for arbitrary interacting kernels using the orthogonal pair-span condition, without assuming either signature image has periods. Do not infer an unrestricted six-gate lower bound or a general superlinear acquisition law.

Boundary: VISIBLE_BANK_SELECTOR_CAPACITY__OPPOSITE_INDEXED_FIBRE_SATURATION_EXCLUSION__INDEPENDENT_TWO_SELECTOR_HIDDEN_ROW_NECESSITY__NO_COMMON_TRANSLATION_PERIOD__INTERACTING_OR_HIDDEN_EMBEDDING_OPEN.
