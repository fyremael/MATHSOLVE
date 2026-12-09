# SCC-001: common derivative-product capacity at five gates

Status: author-derived mathematics with complete finite certificates in the stated budget, not independent adjudication, Lean certification or novelty assessment. Base bba249212312bd952b2d178ad9c67ed97b2c0f5e. Continues COMMON_DISPLACEMENT_COMPATIBILITY.md, TRANSLATION_BANK_TRANSPORT.md and FIVE_GATE_INDEXED_RIGIDITY.md. Charge mixed ANDs; grant all local functions and affine operations. The target is the XOR of two independent T1 blocks. We obtain a joint constraint on all five-gate kernels, without a feedback-rank or depth restriction. This excludes all affine row signature images and some near-affine images, not the entire five-gate budget.

## 1. The common second-order bank

Use the common formal lift on ten independent raw bits:
    g_j=(a_j+alpha_j dot g_<j)(b_j+beta_j dot g_<j), j=1,...,5.
Constant offsets can be absorbed in raw coordinates. The actual local maps need not be linear, and the output may include affine additions. Let U be the span of 1 and ALL translation differences of ALL five formal gate functions. This is the common bank of TRANSLATION_BANK_TRANSPORT, not just one terminal mask. Let U^(2)=span{uv:u,v in U}, using actual Boolean pointwise multiplication. Then
    U^(2) subset RM(6,10).                              (1)
Here RM(d,n) is the space of Boolean functions of algebraic degree at most d on n bits. The proof is a complete finite certificate after an exact reduction by changes of operand coordinates. In particular (1) is not an asymptotic generalization from sampled histories. It holds for all feedback ranks and output masks, including dead or padded gates. Degree six is sharp: a five-gate chain computing the product of six independent raw bits has two first differences whose product is that six-bit monomial. The statement concerns a joint product of acquired relations, not the degree of either factor in isolation.

## 2. Exact normalization of all feedback histories

At gate j write its operands p=r+alpha dot g_<j and q=s+beta dot g_<j. Apply any invertible binary 2-by-2 matrix [[A,B],[C,D]] to the operand pair. Boolean idempotence and determinant AD+BC=1 give
    (Ap+Bq)(Cp+Dq)=pq+AC p+BD q.
The replacement gate g'_j therefore differs from g_j by a linear form in the current raw pair and earlier gate outputs. The earlier gate outputs are unchanged at this step. The new raw pair is the same invertible transform of (r,s), and the new feedback masks are (A alpha+B beta,C alpha+D beta).

In every later operand, substitute g_j=g'_j+AC p+BD q. Its coefficient of g'_j is unchanged; its earlier feedback coefficients are adjusted and its raw coordinate is changed by a linear combination of the current raw pair. The output is updated by the same substitution, including an affine raw correction. The total raw-coordinate change is invertible: it has an invertible 2-by-2 diagonal block and strictly lower block-triangular shears. Iterating from the first to the last gate preserves the triangular form and the span of all gates modulo affine forms. In particular the common translation bank including constants transforms by an invertible linear raw-coordinate substitution. This follows because the span of all translated differences is stable under translation, and the difference of an affine form is constant. Boolean algebraic degree is invariant under invertible affine substitutions (substitute in both directions). The product-space inclusion (1) is therefore invariant as well. No independence of the actual evaluated local signatures is required for these formal-coordinate identities.

For a feedback pair spanning a zero-, one-, or two-dimensional space in F2^(j-1), choose respectively (0,0), (v,0) for the unique nonzero vector, or the two smallest of the three nonzero vectors of the plane in integer order. GL(2,F2) is transitive on ordered bases and on nonzero pairs with a given line span. Thus this is a complete representative family; it need not be a classification of inequivalent circuits. With k previous gates the count is
    1+(2^k-1)+(2^k-1)(2^k-2)/6.
For k=0,...,4 these counts are 1,2,5,15,51; their product is 7650. This replaces the enumeration of 2^20 arbitrary triangular pairs by a complete normalized census. All output masks are covered together by the common bank; no separate output-mask enumeration is required.

## 3. Complete finite algebraic certificate

Represent a square-free ANF by a 1024-bit integer indexed by subsets of the ten raw variables. The Boolean Mobius transform is its own inverse; pointwise AND in truth coordinates implements multiplication. For every canonical history construct its five ANFs from the triangular gate definitions. The coordinate difference operator on ANFs sends each monomial containing that coordinate to the monomial with it deleted, and annihilates the other monomials. Start a linear basis with 1 and every coordinate difference of every gate, and close under the ten coordinate differences by a queue of newly independent generators. This produces exactly U: each shift equals a product of (1+coordinate difference) operators, and every nonempty product of coordinate differences is a sum of translations with even augmentation.

Choose elimination pivots of highest degree first, breaking ties by integer order. This gives the actual degree of every basis vector. Check products of every unordered pair of basis vectors, including squares; multiplication is bilinear. Pairs with degree sum at most six require no transform. For all others transform to truth coordinates, take bitwise AND, transform back, and test that every coefficient of degree seven through ten vanishes. The complete census is:

| Maximum degree of U | Histories |
|---:|---:|
|1|1|
|2|157|
|3|1176|
|4|3004|
|5|3312|

All 2,768,950 nontrivial basis-product tests passed, and maximum attained product degree is six. The normalization theorem and bilinearity make this a complete certificate over the five-gate model, not merely verification of canonical output masks. No degree-six claim for products of three or more members, or t+1 claim for arbitrary t, is made.

## 4. Target-intrinsic joint necessity

For T1 the anchored feature sets A,B in F2^6 are the existing sets in hidden_product_incidence_replay.py; both span F2^6 and have sixteen distinct points. Two independent blocks have feature sets A^2,B^2 with dimension twelve and 256 points. In integer coefficient encoding there is exactly one row point of A with bit mask 4 set, namely point 12. In A^2 the two linear feature functions selecting this bit in the first and second blocks have supports of size sixteen, and their product has singleton support at coefficient 780=12+64*12. This is a property of the target independent of realization.

In any representation F(i,j)=P_i+Q_j+H(x_i+y_j), subtract the reference column. Every resulting row function is a restriction to X={x_i} of a translated difference of H plus a constant. Since the opposite coefficient differences span the target pairing space, every target row linear feature (up to a constant) is a linear combination of those differences. Hence all row features, including the two rare indicators, have extensions in U on the SAME raw coordinates. The analogous assertion holds on the column side. This remains true for arbitrary local maps and arbitrary factor rank loss, since the target feature pairing is nondegenerate. Distinct target rows modulo constants ensure x_i are distinct (and likewise y_j).

Let e(x) be the product of the two extended rare indicators. By (1) its degree is at most six on the raw ten-dimensional cube. Its restriction to the actual row signature set X is exactly the indicator of the distinguished row x_*. On any affine flat L through x_* of dimension d>=7, e restricts to a nonzero degree-at-most-six polynomial. Its support has at least 2^(d-6) points: the elementary Reed-Muller minimum-weight bound follows inductively by splitting on one coordinate, with equal restrictions giving twice the weight of a degree-at-most-six function on one fewer bit, and unequal restrictions giving total weight at least the weight of their nonzero degree-at-most-five difference. Affine substitution preserves the degree bound. Only one support point lies in X, so necessarily
    |L minus X| >= 2^(d-6)-1.                            (2)

Consequences:
* No five-gate representation has an affine eight-flat row signature image.
* No full seven-flat in X contains the distinguished row.
* Even an eight-flat through the distinguished row containing 254 or 255 of the 256 row signatures is excluded (at least three points of the flat must be absent).
* For EVERY full affine flat L of dimension >=7 contained in X, the parity of every pairwise product of the actual row features, including constants, is zero on the corresponding target rows. The same moment condition holds for full flats on the column side. This follows by summing degree-at-most-six restrictions over the flat. More generally any set of signature points annihilating RM(6,10) annihilates all these target products; this is a simultaneous finite moment test.

In terms of displacement matching, if all translations in a seven-dimensional subgroup carry the distinguished raw row into X, the whole affine orbit would be a forbidden flat. This is a collective condition on 127 nonzero displacements, not the earlier near-full pair-matching bound. Partial lower-overlap matches need not produce such an orbit. The absence of large flats is possible in arbitrary 256-point subsets of the raw cube, so (2) does not exclude all possible five-gate maps. We do NOT conclude six gates are necessary unrestrictedly, or identify each missing raw point as an extra gate.

The simple individual degree bound deg H<=feedback rank+2 would already exclude full affine row images for feedback rank<=2 by the single rare indicator (a nonzero degree-three function on eight bits has weight >=32). The new joint test handles ALL ranks, and forbids a seven-flat through the corner even at higher rank. It is the simultaneous realization of the two independently forced indicators in one common derivative bank that matters.

## 5. Evidence and boundary

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/derivative_product_degree_replay.py. The exact finite certificate checks 7,650 complete canonical histories and 2,768,950 nontrivial basis products; other basis pairs are covered by the degree-sum bound. Independently checks 122,880 point identities for 120 actual noncanonical histories and their invertible normalization, 48 common bank spans against direct enumeration of all shifts, the target singleton and a sharp degree-six witness. Seed 2026120804. Preliminary degree-seven test passed and was strengthened to degree six; an exploratory six-gate sampled test reached the command timeout, and no six-gate or general budget theorem is inferred from it. Exact committed replay and predecessor regression required before protected admission. Author-side finite evidence only.

The decisive next question is whether the same actual shared derivative-product law can exclude nonaffine signature sets through their moment relations, not just affine or near-affine ones. A general t+1 product-degree theorem is not established; the present complete finite five-gate result is useful without assuming such an extrapolation. The unrestricted five-versus-six interval remains open. No certification, novelty or superlinear acquisition claim.

Boundary: EXACT_OPERAND_NORMALIZATION__COMPLETE_FIVE_GATE_DERIVATIVE_PRODUCT_CAPACITY__TARGET_SINGLETON_COMPOSITION__AFFINE_AND_NEAR_AFFINE_ROW_EMBEDDINGS_EXCLUDED__GENERAL_NONAFFINE_EMBEDDING_OPEN.
