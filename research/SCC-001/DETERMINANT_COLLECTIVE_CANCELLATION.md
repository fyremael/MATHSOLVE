# SCC M3: degree-filtered collective cancellation and common affine control

Steward-directed continuation of CANONICAL_PROOF_SPINE.md, #1506, #1523, #1526, #1528 and #1538. Exact inspection base aea5775852205e9ceb5101e08a235f7a55d294ef. Fixed single Boolean output determinant, m-by-m binary matrices, N=m^2 input bits. Arbitrary AND reuse and free affine operations. Author-derived exploratory mathematics, bounded exact replay, not independent adjudication, Lean certification or novelty claim. This tests the necessary cost of shared cancellation, not a new benchmark or a claim that the intermediates are minors.

## 1. A sharp determinant-specific parallel-fibre degree law

Let K be ANY linear subspace of the matrix input space, dimension r. The Boolean degree of f(A+X), X in K, is computed in any linear coordinate basis of K; it is invariant under affine coordinate changes. Then

$$
\max_A \deg_X\det(A+X)\ \ge\ \lceil r/m\rceil .
$$

In particular if every parallel fibre has degree at most d then r<=md. For integer 0<=d<=m this bound is sharp: take K to be all matrices supported on d fixed rows. Multilinearity gives degree at most d on every fibre, and the dimension is md. A constant restriction has degree zero (the zero function also assigned degree zero here).

Proof for r>0. Choose a row-echelon basis H_i of K using row-major ordering of matrix entries, with distinct leading (first nonzero) entries and zeros in all earlier positions. Its r pivot positions form a bipartite row-column edge set. Partition the full m-square grid into m cyclic perfect matchings (j-i modulo m), so some matching contains k>=ceil(r/m) pivot edges. Restrict to the k associated basis variables z_i, other K coordinates zero. Let I,J be the selected distinct pivot rows and columns. In the k-square minor of X(z)=sum_i z_i H_i on I,J, the coefficient of the product of all k variables is ONE. Indeed a term containing k distinct variables in a product of k linear entries uses each once. Each such variable can occur only in a row at or after its pivot row. Since all selected rows must be used, their assignment is forced to the pivot rows (sum the row indices). In each row the assigned variable can occur only at or after its pivot column. Summing the column indices now forces the pivot columns as well. The unique surviving contribution has coefficient one. Reduction by Boolean idempotence cannot generate a degree-k square-free monomial from a repeated variable in a product of k entries.

Use the exact expansion over F2

$$
\det(A+X)=\sum_{I',J':|I'|=|J'|}
\det A_{(I')^c,(J')^c}\det X_{I',J'}.
$$

This follows by expanding the permutation terms and grouping the rows and columns chosen from X. In the coefficient C(A) of the product of the selected k variables, minors of X of order less than k contribute zero. Those of order k contribute homogeneous complementary minors of A of degree m-k. These have pairwise disjoint ANF supports (their row/column sets specify the support); the particular I,J has coefficient one. Larger-order X minors may contribute after Boolean reduction, but their complementary A minors have smaller degree and cannot cancel this component. Thus C is a nonzero member of the minor space, with degree m-k (including the constant case k=m). Some A gives C(A)=1, proving the law. This uses actual determinant coefficients, not a generic rank or degree bound on arbitrary polynomials.

There is a quantitative fibre-density version. The minor space M_m of #1523 is the binary affine Grassmann code under evaluation; Theorem 16 of Beelen, Ghorpade and Hoholdt, Affine Grassmann Codes, arXiv:0911.1298 (https://arxiv.org/abs/0911.1298v1), gives its relative minimum distance
    p_m=prod_(i=1)^m (1-2^(-i)).
Use its square-matrix case over F2, where their ell=m and total Grassmann parameter is 2m. Consequently C is nonzero at a fraction at least p_m of bases A. At least that fraction of all parallel fibres have degree >=k: the property of having that degree is constant across a fibre and contains every base with C(A)=1. In particular p_m>2/7 uniformly, by retaining the first four factors and lower bounding the tail product by one minus its sum, obtaining 4725/16384>2/7. For m<4 the product is larger. The density uses the imported minimum-distance theorem; the dimension law itself is elementary and independent of it.

## 2. Actual-history collective control, with arbitrary nonlinear reuse

Let V_j be the actual available span of 1, raw inputs and first j product outputs g_i=u_i v_i. Operands are their actual Boolean functions represented as affine combinations of earlier available functions. Let W be ANY function subspace containing 1 (a common control bank, not necessarily affine). Fix a degree cutoff b>=1. Call a gate covered if at least one of its two actual operand functions is in W. Let s be the number of UNCOVERED gates with actual output degree >b. Do not count a covered product repeatedly when its controlling operand is reused.

On any nonempty common-value fibre of W, every covered product becomes a constant times its other operand. Treat the actual low-degree (<=b) gate outputs as formal Boolean atoms of degree <=b in the original variables, along with the raw input atoms. They are used as functions, not asserted to be cheaply recomputed or independently materialized. Substitution in original chronological order leaves every covered high-degree output affine in those atoms and earlier uncovered high-degree outputs. There remain only s formal products in this representation. Reverse substitution of their triangular quadratic equations raises formal degree by at most one per product. Thus on every fibre the SAME target agrees with a polynomial in the original raw variables of degree <= b(s+1). The coefficients of this polynomial can depend on the common fibre. This is a representational degree statement, not an actual reduced circuit count for b>1. For b=1 the atoms are genuinely affine and it also gives an actual <=s-AND circuit on each affine control fibre.

If the control bank consists of affine functions of the inputs and has dimension a+1, its fibres are exactly all translates of a linear subspace K of dimension N-a. Combining with section 1 gives

$$
\boxed{a+mb(s+1)\ge m^2.}
$$

This holds for EVERY actual determinant circuit and EVERY such common affine control bank, with the same actual operands and degree cut used throughout. In particular at b=1, a+m s>=N-m. If a circuit has t gates and s_0 gates with neither operand affine, choose W to contain one affine operand per remaining gate and 1. Then a<=t-s_0, s<=s_0, hence

$$
t+(m-1)s_0\ge m(m-1).
$$

For the restricted class of circuits in which every gate has at least one actual affine operand, t>=m(m-1). More generally a linear-budget circuit must trade affine controls against genuinely nonlinear×nonlinear gates. For a fixed W with a small, at least ceil((N-a)/m)-1 uneliminated nonaffine products are required on at least p_m of its parallel fibres, even if the residual computation is refactored: its degree demands that many gates. These are not summed across fibres.

The control-rank law is sharp as a degree-only condition: section 1's d-row subspace attains the dimension bound, and the degree-one case is realized by fixing all but one row in the ordinary Leibniz formula (order each product with that free row first). No sharpness claim for determinant gate count. This is a new quantitative target-specific tradeoff, not an improved unrestricted lower bound beyond #1506. The coefficient m multiplying s makes the standalone inequality vacuous for s>=m-1; affine control rank never exceeds N. It cannot by itself rule out all O(N)-gate histories.

## 3. Hidden defects at every degree-growth scale

Let B be the Boolean truth-function space and M=M_m its minor subspace. By #1523 M is exactly the kernel of all two-sided rank-one second-difference tests. Use the actual quotient pi:B->B/M and h(V)=dim pi(V). This measures the independent cancellation defects, not the number of evaluated fibres or separate nonaffinity witnesses. No closure under multiplication is assumed.

First strengthen #1506's leading-symbol theorem from the full determinant to any nonzero homogeneous linear combination H of k-square minors, k>=1. Multiplication by H in the exterior algebra is injective on every degree j<k. Proof: multigrade by the vector of row counts followed by column counts, with lexicographic order on these integer vectors. The maximal nonzero multidegree component H_0 is a single k-square minor, since its row and column sets determine it. For any nonzero homogeneous exterior element Z of degree j<k take its maximal multidegree component Z_0. Multiplication by H_0 is injective in degree j by the unique-matching argument of #1506 in its k-square block, extended to spectator variables by decomposing in their exterior monomials. Thus H_0 wedge Z_0!=0. Its multidegree is the sum of the two maxima, which no other pair of multidegree components can reach by additive lexicographic ordering. Therefore H wedge Z!=0. H wedge H=0 by characteristic two and square-free exterior multiplication, so the first annihilator degree is exactly k.

If a Boolean g has degree k and leading symbol H of this form, then for every nonzero p of degree <k,
    deg(g p)=k+deg p.
This follows from the associated graded exterior product, also when g has arbitrary lower-degree terms. In particular if g is a product u v and either factor is nonconstant of degree less than k, contradiction: gu=g by Boolean idempotence for the factor u, whereas the degree formula gives deg(gu)>k. Thus such a product cannot first create degree k from smaller degrees. No assumption that its lower-order coefficients already lie in M.

Consequently whenever an actual gate raises the maximum available degree to k, its leading symbol is NOT in the order-k minor span (zero span if k>m). Its quotient class pi(g) is independent of ALL earlier quotient classes, since adding an older function of strictly smaller degree cannot cancel that nonminor leading symbol. More precisely its filtered quotient degree is exactly k: it cannot be represented by any lower-degree polynomial modulo M. The record degrees strictly increase and at most double at each record. Starting from affine degree one, every actual history with maximal degree D therefore satisfies

$$
\boxed{D\le 2^{h(V)},\qquad h(V)\ge\lceil\log_2 D\rceil.}
$$

For determinant D>=m, with at least one defect of filtered degree >=m. More generally the number of independent record classes at degrees >b is at least max(0,ceil(log_2(D/b))) for integer b>=1. They remain independent modulo the quotient of the degree-<=b space. This is a true necessary hidden acquisition, not a cost attributed to revealing a minor. It is weak quantitatively, and does not show that nonrecord visible acquisitions require distinct additional hidden classes. The record test also applies to the degree of a nonminor target and is insufficient alone.

The same law applies simultaneously to every affine restriction obtained by fixing all entries outside a k-square block, since specialization sends each minor to a sum of minors of the remaining block by Laplace expansion. In a coordinate Schur chart fixing the complementary diagonal block to a permutation matrix and adjacent blocks to zero, the target is det_k. Restriction of the common original defect quotient maps to the local defect quotient, so the local degree records are genuinely required, but their counts cannot be added across charts. An explicit O(m)-gate counterexample to a relaxation consisting of the simultaneous sparse projections and these local record-degree demands is Q_m of #1501: on every such coordinate chart it becomes Q_k, whose row/column-sparse projections are det_k, hence degree >=k. Its one actual 2m-1 gate history already has the required local record defects on every chart. This does NOT satisfy exact rank-one affinity; it falsifies only that projected/profile relaxation.

## 4. A common support-capacity law for shared multipliers

For any Boolean selector q (even outside M), let M_b(q) be the subspace of minor codewords supported on the fibre q=b. At most one of these spaces can have dimension >=3. Otherwise choose a three-dimensional subspace in each. In such a subspace every coordinate in its union support appears in exactly four of the eight codewords, and all seven nonzero words have weight at least p_m times the cube size. Each union support therefore occupies at least 7p_m/4 of the cube. Their disjointness contradicts 7p_m/2>1. Thus min(dim M_0,dim M_1)<=2. If q is itself a nonconstant member of M, each fibre indicator belongs to M; dimension >=2 on both fibres would split each indicator into two nonzero disjoint-support minor words, giving four disjoint words of relative weight >1/4. So the smaller dimension is at most one.

Let V be ANY actual available span. The dimensions of its two subspaces supported on the q fibres are at most h(V)+dim M_b(q), by rank-nullity for their restrictions of the SAME quotient pi. Suppose actual shared products q u_i are in V along with q,u_i,1. Put S=span(1,q,u_i), and let R be the rank of the product classes modulo S. Choose R independent such classes. Both q u_i and (1+q)u_i represent these same independent classes; the latter is the former plus u_i. On the corresponding fibres they give R independent supported functions in addition to the nonzero indicator q or 1+q from S. Therefore

$$
R\le h(V)+1,\qquad
R\le h(V)\ \text{if }q\in M.
$$

For a constant q, R=0. No hidden source visibility or rank-tight factorization is assumed. This is a joint capacity law for a shared multiplier, and holds for actual products even when their source functions were themselves obtained by nonlinear reuse. In the determinant-selector case, the space of minor words supported on det=1 is exactly span(det): determinant attains the imported minimum distance and any other nonzero minor supported there would have to equal it. Thus the second bound is especially transparent on that fibre. The bound is attained on arbitrarily many relations by q=a_00 and u_i=a_0i, i>0: their products are independent same-row quadratic defects, outside M by the minor ANF characterization. Here R=h=m-1, using exactly m-1 gates. It is not established that computing the single determinant output requires any such large shared-multiplier group. The inequality must not be converted into an adjugate or materialized-minor cost. Overlap of hidden quotient spaces across DIFFERENT selectors remains uncontrolled.

## 5. Disposition

The fixed benchmark now supplies a sharp parallel-fibre degree demand, a real common-control tradeoff on arbitrary histories, and a separate graded lower bound on independent hidden cancellation defects. The imported code minimum distance yields quantitative support and reuse constraints. These go beyond rank-one affinity alone and retain exact coefficients where claimed. They still do not force superlinear acquisition: the affine-control inequality allows s of order m, the record-profile demand is logarithmic in degree, and the shared-selector capacity needs a target-forced large group that has not been established. Do not add these charges as if they were disjoint.

The next indispensable bridge is to constrain **which actual nonlinear products can share the same hidden quotient directions while maintaining the full degree-m minor and exact rank-one cancellation**, in a way that forces a larger common demand than any of these scalar or single-selector tests. In particular the affine-control tradeoff is useful only if the same actual hidden-acquisition structure independently limits uncovered nonlinear×nonlinear products; there is no such bound here. Do not resume spectral saturation, selected-chart elimination, or class-only continuation routes already parked by #1517/#1528/#1538. Retain #1506's unconditional determinant bound. No superlinear result or independent mathematical certification.

Replay: PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/determinant_collective_cancellation_replay.py. Exact pivot matching and translated coefficient checks, small-cube minor-code distance, exterior injectivity of homogeneous minor combinations, degree records and affine control on actual triangular histories, shared-selector capacity, sparse-projection counterexamples. The symbolic proofs and cited theorem, not sampling, justify the general statements.

Boundary: SHARP_PARALLEL_FIBRE_DETERMINANT_DEGREE__ACTUAL_AFFINE_CONTROL_NONLINEAR_REUSE_TRADEOFF__ALL_MINOR_LEADING_SYMBOL_INJECTIVITY__INDEPENDENT_GRADED_CANCELLATION_DEFECTS__SHARED_MULTIPLIER_CAPACITY__TARGET_FORCED_MULTI_SELECTOR_DEMAND_OPEN.
