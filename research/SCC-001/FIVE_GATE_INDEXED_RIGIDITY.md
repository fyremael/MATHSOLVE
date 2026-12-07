# SCC-001: separable correction rigidity and five-gate indexed spectral census

Status: author-derived exploratory proofs and complete finite certificates in the stated domains; not independent adjudication, Lean certification or novelty assessment. Base 3e87b9adb8717842977a6d54c1c463545add98fd. Continues HIDDEN_SELECTOR_ACQUISITION.md, DIRECT_SUM_ACQUISITION.md and TRANSLATION_BANK_TRANSPORT.md. The target is the single output T1 XOR T1 on two independent blocks, with 256 points per side. Charge semantically mixed ANDs, grant all local functions for free, and permit arbitrary reuse. Prior lower/upper bounds are five and six; feedback rank <=1 excluded at five. This investigation proves a new packing obstruction, supplies an exact rank-two representation, and screens all five-gate formal histories. It does NOT decide the remaining unrestricted five-versus-six interval.

## 1. An exact obstruction to separable correction packing

Let T=T1, with its predecessor anchored rank-six feature sets A,B in F2^6, each 16 points including zero and spanning the space. Let R(G) denote centered binary rank. Define
    rho_2(T) = min_{G computable with <=2 mixed gates} R(T+G).
We prove rho_2(T)=2. This is a rank cost of a correction to a single decision table, not the complexity of independently materializing its residuals.

The upper bound is immediate: pair four of the six separated terms of T using two mixed gates, with free local corrections; the remaining two have centered rank two. For the lower bound suppose T=G+ab up to local terms, where a,b are arbitrary anchored local functions (rank zero allowed by taking a=0). A feedback-free two-gate G has rank <=4, so cannot attain rank six with one rank-one correction. With feedback, the first raw product is uv, and the second is the product of two affine raw coordinates with nonzero feedback on at least one operand. Expanding, and choosing an invertible linear symplectic change of the second raw pair, gives the common kernel
    H=(p+uv)q+c uv,  c in F2,
up to affine terms. The offset c includes the source output bit and any translations needed to anchor the raw maps. Independent row and column local maps remain arbitrary after these changes. A dead or unused gate cannot help. This two-gate normal form follows as in INDEXED_FACTORIZATION_RIGIDITY.md; no injectivity or rank-tightness is assumed for the two-gate part.

The centered expansion of H plus ab has SEVEN slots. If its evaluated row and column banks have dimensions d_x,d_y, its actual rank is >=d_x+d_y-7 by rank-nullity (the paired formal coefficient space is F2^7). Each dimension is >=6, so at least one is exactly six. On that side every evaluated slot belongs to the actual target bank, which is their common span. The opposite side need not be rank tight. This is the key to the finite test: enumerate only one fully visible bank, and allow the opposite local map to choose ANY feasible signature at each point.

On the visible side the six kernel features are u,v,q,t=p+uv,uq,vq, plus a. They are centered at the anchor. Represent each by its coefficient in F2^6 relative to the actual target bank. Products here are evaluated on the 16 points and membership is tested by a 64-entry lookup table, not by multiplying coefficient vectors. For the first five features u,v,q,uq,vq, rank must be at least four, since t and a add at most two. Thus q,u,v are nonzero and u!=v. The swap u<->v is a symmetry, so restrict to u<v. Enumerate all q, both u,v whose products with q are in the bank, then t and a subject to the seven-slot rank being six. Include both c offsets. On the opposite side the signature (U,V,Q,T0=P+UV) ranges over all 16 four-bit choices, plus an arbitrary correction bit d. The possible target coefficient vectors on that side are EXACTLY the set
    u V(Q+c)+v U(Q+c)+q T0+t Q+(uq)V+(vq)U+a d.       (1)
All products with scalar bits are in F2, and the additions of coefficient vectors are XOR. The actual opposite map exists iff every prescribed opposite-side coefficient vector belongs to this set: it can choose a signature independently at each point, with the zero signature/correction available at the anchor. The condition is necessary even if some choices would produce fewer mixed gates; allowing them only enlarges the search.

Complete finite certificate, independently running on both visible-side orientations:
  visible A: 36 unordered (u,v,q) triples of rank four, zero rank five;
             110592 admissible (triple,t,c,a) configurations, none fits B.
  visible B: 216 triples of rank four, 72 rank five;
             1105920 admissible configurations, none fits A.
The two counts include arbitrary local functions, both selector offsets, every allowed rank loss and both visible-side orientations. This is a complete exclusion, not a failed heuristic search. The canonical base T0 passes the same membership test as a positive control. Thus rho_2(T1)=2.

For b independent copies, suppose two gates per block are used for block-local computations G_i, and then any number of depth-one mixed products with arbitrary local functions are used for the correction. The remaining target is XOR_i(T_i+G_i); its centered rank is the sum of the component ranks, at least 2b. Therefore at least b correction gates are required by the exact depth-one theorem. This excludes every strategy of this specified form saving any gates, including the five-gate scheme of computing two separate two-gate kernels and packing one correction term from each into a single product. This does not exclude kernels whose local signatures mix blocks, or a correction gate feeding on earlier mixed outputs.

## 2. Exact rank-two reduction before evaluating the local signatures

Choose a largest-pivot echelon basis of the actual two-dimensional feedback column span, with basis masks h1,h2 in increasing pivot order. Write h_i also for the corresponding combination of gate outputs. Let each formal raw pair be a_j,b_j and let its two feedback masks have coefficient vectors alpha_j,beta_j in this basis. For any output mask w, expand the products selected by w in formal h1,h2, using h_i^2=h_i:
    R_w=Q_w+A_w h1+B_w h2+epsilon_w h1 h2.
Here Q_w is the sum of the disjoint raw pair monomials selected by w; A_w,B_w are affine raw functions obtained from the cross terms and the repeated-feedback terms. epsilon_w is the parity, over selected gates, of det(alpha_j,beta_j). Constants in operands were absorbed in raw coordinates. Strict chronology implies h1=Q1 and h2=Q2+L h1 for the corresponding masks, with L affine. Thus every output kernel at rank two is exactly
    H=Q0+Q2 B+Q1(A+L B+epsilon Q2+epsilon L).          (2)
No independently chosen quadratics or affine multipliers: all of them are extracted from the SAME triangular feedback matrix and output mask. This is a parameterized exact reduction, not a claim to classify affine-equivalence orbits.

The two sources of interaction are L with nonzero linear part (a source for h2 uses h1) and epsilon=1 (an output gate sum contains an odd determinant count). Since each raw pair is independent in the formal lift, L has nonzero linear part iff a gate in the chosen h2 mask has a nonzero feedback operand. The four combinations are exhaustive in this echelon convention; they are not asserted invariant under arbitrary kernel rewrites. For either bit nonzero, quartic terms may occur, but can cancel in the Boolean ring. In particular equation (2) is not an exterior-degree-only approximation.

## 3. Singular-spectrum necessity for arbitrary indexed embeddings

Write F(x,y)=A(x)+B(y)+H(L(x)+R(y)), as in the previous common-lift theorems. For this target F=T1 XOR T1 there are 256 sign rows and columns distinct modulo sign. This follows from the spanning anchored base feature sets and their Cartesian products. Thus both actual signature maps into the 10-bit raw cube of any five-gate candidate are injective. They need not be affine or surjective. The actual sign matrix is, up to row and column signs, a submatrix of the 1024-square translation matrix of (-1)^H. On the full cube its singular values are 1024 times the absolute normalized Walsh coefficients, by orthogonal character diagonalization.

For a general such embedding of an N-by-M target into a q-square common translation matrix, let lambda_i be its singular values divided by sqrt(NM), decreasing, and w_i the decreasing absolute normalized Walsh coefficients of the formal kernel, padded by zeros. Then
    lambda_i <= (q/sqrt(NM)) w_i.                       (3)
This follows by restriction on each side, whose unnormalized selection operators have norm one, and singular-value monotonicity under contractions. Injectivity is essential.

There is a complementary inequality NOT requiring injectivity: each Walsh term gives a separated sign outer product of normalized nuclear norm w_i. Delete the first k terms. The retained part has rank at most k, and the nuclear norm of the remainder is at most sum_(i>k) w_i. The best rank-k approximation in nuclear norm has error sum_(i>k) lambda_i (singular-value variational principle). Hence
    sum_(i>k) lambda_i <= sum_(i>k) w_i,  k>=0.           (4)
For completeness the lower bound on that error follows from singular-value interlacing under addition of a rank-k matrix: sigma_i(F-G)>=sigma_(i+k)(F), followed by summation; the truncated singular expansion attains it. These inequalities retain the actual shared kernel spectrum. They go beyond support cardinality, and neither claims that satisfying them implies an indexed embedding.

## 4. Exact five-gate census

The base sign Gram characteristic polynomial, verified by exact traces and Newton identities of its 16-square integer Gram matrix, is
    z^6(z-48)(z-32)(z-24)^4(z-16)(z^3-64z^2+1024z-3072).
The three distinct cubic roots lie in the disjoint intervals (3.881,3.890), (19.414,19.430), (40.667,40.700), verified by integer sign changes. Thus 1000 times the ten nonzero base singular values have ordered rational lower bounds
    6928,6377,5656,4898,4898,4898,4898,4406,4000,1970.
The exact sign matrix of the two-block target is a Kronecker product. Its 100 nonzero normalized singular values have lower bounds given by the sorted 100 pair products of these integers divided by 256000000. This implies a normalized nuclear norm greater than 299/32. No floating eigensolver is required for the certificate.

For the formal kernel, Walsh magnitudes belong to {2^(-a):0<=a<=5}. Keep the exact histogram h_j(c,a) at prefix j for all output masks c. Initially the empty mask has one coefficient of magnitude one. For a mask excluding the last gate, adding unused raw bits leaves the histogram unchanged. For a mask including that gate, the fresh-pair Fourier identity gives four disjoint frequency fibres, each an old phase with one of the four predecessor masks c,c XOR alpha,c XOR beta,c XOR alpha XOR beta, with magnitudes halved. Add their four histograms and increase the exponent by one. This is an exact common-history recurrence and includes repeated masks with their distinct frequency fibres.

Enumerate all 2^20 strictly triangular pairs of feedback columns on five mixed gates, and all output masks. Exclude syntactically dead histories: every gate must be used by some later gate or appear in the output mask. In a finite acyclic graph this ensures each gate reaches an output; a dead gate could be removed, leaving a four-gate circuit already excluded. There are 1,048,576 matrices and 14,082,649 syntactically live matrix/mask descriptions; these are NOT inequivalent kernels. For each description require support >=100, the nuclear sum scaled by 32 >=300, the tail inequalities (4) at cumulative histogram breakpoints, and individual inequalities (3) at the first index of each nonempty magnitude bin (q/sqrt(NM)=4). For (4), between two consecutive breakpoints the formal tail is affine and the target lower tail is discrete convex since the lower singular bounds are decreasing, so endpoints suffice for this particular lower-bound filter. The tests use integer multiplication and exact sorted lower bounds. The finite counts are:

| Feedback rank | Matrices | Live descriptions | Support >=100 | All spectral tests |
|---:|---:|---:|---:|---:|
|0|1|1|1|0|
|1|465|1320|1302|1224|
|2|32550|187056|184176|169164|
|3|390600|3894912|3711744|3215376|
|4|624960|9999360|9998064|6038208|

Ranks zero and one are already impossible by the earlier target proofs; the positive count for rank one illustrates that spectral tests are not sufficient. The rank-two counts split by the two interaction bits of (2):

| L nonconstant | epsilon | Live | All spectral tests |
|---:|---:|---:|---:|
|0|0|13752|13752|
|0|1|17352|16560|
|1|0|77976|69876|
|1|1|77976|68976|

All four rank-two sectors retain candidates. The spectrum reduces the eligible rank-four descriptions substantially, but neither the rank-two normal form nor this census excludes the remaining indexed embeddings. No claim that these candidates are realizable. The base correction theorem excludes the separate-block packing strategy, not arbitrary nonlocal local maps or interacting feedback.

## 5. Evidence and next boundary

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/five_gate_rigidity_replay.py with a C++17 compiler (standard library). Complete finite correction test: 110592 row-visible and 1105920 column-visible configurations, canonical positive control. Exact Gram characteristic polynomial and rational root brackets; 3656 rank-two mask normal forms and 136448 point evaluations; 109 independent evaluated histories and 1490 direct Walsh histogram checks. Complete five-gate integer census as above. Seeds 2026120702,2026120703. Initial rational root endpoint 40.666 was insufficient for the selected lower square; corrected to 40.667 with a fresh exact sign-change proof and replay. PASS capture 7fb3f6a33ea940da8c483c4d71e28966. Finite certificates cover the enumerated domains completely; the seeded regression supports, but does not replace, the symbolic identities.

The independent-block two-gate-plus-correction strategy is exhausted, and the remaining rank-two histories are reduced to the four exact interaction sectors. The next substantive obligation is common indexed embedding exclusion or construction in these sectors (and ranks three/four). In particular equations (3)-(4) discard the incidence of shared frequencies across rows and columns. A stronger test should retain the signature sets' common translation displacements and the target's two-sided product relations. Do not infer an unrestricted six-gate lower bound, or superlinear acquisition, from the reduced candidate counts.

Boundary: EXACT_RANK_ONE_CORRECTION_EXCLUSION__BLOCK_LOCAL_PACKING_OBSTRUCTION__RANK_TWO_COMMON_NORMAL_FORM__FIVE_GATE_SINGULAR_SPECTRUM_CENSUS__INDEXED_EMBEDDING_OPEN.
