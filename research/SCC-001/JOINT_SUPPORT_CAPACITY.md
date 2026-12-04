# SCC-001: recursive support descent and joint continuation capacity

Status: author-derived exploratory mathematics and finite exact regression, not independent adjudication, Lean certification or novelty assessment. Continues [acquisition quotient capacity](ACQUISITION_QUOTIENT_CAPACITY.md), [Boolean multiplier capacity](BOOLEAN_MULTIPLIER_CAPACITY.md), and [prefix fibre annihilators](PREFIX_FIBRE_ANNIHILATOR.md). Research base f3d1d2b17db3cb90f70d75baa22b2cb0ccccba2a. One Boolean target, free affine operations, charged ANDs, arbitrary nonlinear reuse. Objective: independently justified demand on joint target-conditioned continuations rather than counting revealed correction directions.

## 1. Exact recursive supported-factor exclusion

Take a Boolean target f of degree d>=3 with highest exterior symbol H the sum of b>=2d disjoint degree-d block volumes. Arbitrary terms of degree below d and independent spectators are permitted. Let p be either f or 1+f. From the block-sector homotopy of PARTITION_MOMENT_CAPACITY.md, exterior multiplication by H is injective below d and its kernel in degree j<b is H wedge A_(j-d). Consequently multiplication by p on any nonzero Boolean polynomial of degree <d raises the degree by exactly d. If a polynomial g is supported on p (pg=g), of degree j<b, it admits g=pr with deg r<=j-d. To see this, H annihilates its top exterior symbol because deg(pg)=deg g. Lift an exterior preimage of its top symbol and subtract p times the lift. This preserves support and strictly lowers degree; no nonzero supported remainder below d exists. For j<2d the multiplier is unique by degree-injectivity below d. These arguments apply also for d=3, without the earlier notes' auxiliary restriction d>=4 for their numerical gate estimates. Use degree minus infinity for zero.

**Two-factor theorem.** If deg u,deg v<d and g=uv is supported on p, then g=0. Prove simultaneously for both choices of p by strong induction on M=max(deg u,deg v) for nonzero operands. M=0 is immediate since p is nonconstant; zero factors are trivial. Suppose g is nonzero. Then deg g<2d<=b, supported division gives g=pr with r nonzero and deg r<=deg u+deg v-d<min(deg u,deg v). Choose a nonzero Boolean polynomial w of minimum degree e among all w with wr=w. Such a witness exists (r itself is eligible), e<=deg r<M and e<d. This is an existential support argument on the full input cube, not a claim that w is available as a circuit feature or efficiently found.

For either operand h=u or h=v, absorption gives p w(1+h)=0, since p w=w g and g(1+h)=0. Thus w(1+h) is supported on the complementary fibre 1+p, and has degree <=e+deg h<2d<=b. Division gives

$$
w(1+h)=(1+p)B_h,\qquad \deg B_h\le e+\deg h-d<e.
$$

Since the left side is supported on w, (1+p)(1+w)B_h=0. Hence the product (1+w)B_h is supported on p. If B_h is nonzero, both its factors have degree at most e<M (if 1+w=0 the product is already zero), so the induction hypothesis forces that product to vanish. Thus w B_h=B_h, making B_h supported on w and then r. Its strict degree descent contradicts minimality unless B_h=0. Therefore w(1+h)=0 for each operand, i.e. wu=w=wv. It follows that wuv=w but wuv=pw, impossible since deg(pw)=d+e>e. This proves the theorem for every pair of degrees below d. The old cutoff 2A+2B+max(A,B)<4d was only needed when excluding (1+w)B_h by direct injectivity rather than recursive supported-factor exclusion. The induction decreases actual degree, applies to both fibres at every level, and terminates without a circular appeal to the new bound.

## 2. Joint product theorem with arbitrary many factors

Let a_1,...,a_L be any finite collection of Boolean polynomials each of degree <d (including constants; empty product is one). Suppose their product G is nonzero, supported on p, and has actual Boolean degree j<2d. Then G=pr with deg r<=j-d<d. Again choose minimum-degree w supported on r, of degree e<d. Each factor h=a_i absorbs G, so p w(1+h)=0, and by supported division w(1+h)=(1+p)B_h with deg B_h<=e+deg h-d<e. The product (1+w)B_h is supported on p and both its factors have degree <d. The two-factor theorem just proved forces it to vanish, whence B_h is supported on r and must be zero by minimality. Thus w a_i=w for every i, and wG=w=pw, contradicting degree-injectivity. In the empty case a nonconstant p cannot support the constant one. Therefore

$$
G=\prod_{i=1}^L a_i\ne0,\quad \deg a_i<d,\quad pG=G
\quad\Longrightarrow\quad \deg G\ge 2d.
$$

The bound is on the ACTUAL Boolean product degree, not the sum of factor degrees, so it handles idempotence, overlap, and cancellation. It is a genuinely joint condition: the number of factors can be arbitrarily large. It is also sharp uniformly over the family: for the pure target with b=2d, choose one variable x_i in each block and use G=product_i(1+x_i). It is a nonempty indicator contained in f=0, of degree 2d. Pair the literals into d quadratic factors. Each omitted literal allows a point with f=1 (all variables in its block one, each other block zero at its selected coordinate). This gives the boundary for the local product theorem and quadratic cell constraint, NOT a complete circuit with feedback rank 2d-3. The lower-order terms of a general target may change the sharp example but do not change the exclusion.

## 3. Target-conditioned joint continuation theorem

In the actual common-feedback triangular representation of COMMON_FEEDBACK_RANK.md, write kappa for rank, h_i=H_i(x,h_<i) with formal deg H_i<=2. At cut l, eliminate the suffix in reverse order. There is a shared continuation P(x,a) of degree <=q=kappa-l+2 on formal inputs x and l label bits a. For each a, the fibre indicator is

$$
I_a(x)=\prod_{i=1}^l(1+a_i+H_i(x,a_{<i})),
\qquad \deg I_a\le2l.
$$

The nonempty fibres partition the input cube and f agrees on each with P_a(x)=P(x,a), deg P_a<=q (PREFIX_FIBRE_ANNIHILATOR.md). When q<d the discrepancy f+P_a has the same top symbol H, so its complement 1+f+P_a is a target p of exactly the family in sections 1 and 2. On a nonempty fibre I_a it equals one. Since every indicator factor has degree <=2<d, the joint product theorem gives deg I_a>=2d. In particular l>=d. This uses the whole product of the actual shared prefix conditions, not a separate optimized representation of each fibre. It even holds if one relaxes joint suffix interpolation to arbitrary degree-q polynomials on each cell.

Taking l=kappa+3-d (1<=l<=kappa from the elementary degree bound and d>=3) gives q=d-1, so

$$
\boxed{\kappa\ge 2d-3}\qquad (d\ge3,\ b\ge2d).
$$

At a cut with l=d and q<d every nonempty fibre must have degree exactly 2d. Each quadratic factor must contribute its degree-two symbol, and their wedge product must be nonzero; otherwise the actual degree would be lower. Moreover the pure-input degree-two symbols of the formal H_i are independent of the preceding labels, so all fibres have the same degree-2d symbol, the wedge product of these d quadratic symbols. At least one fibre is nonempty, so the common symbol is nonzero and all 2^d label assignments occur. For b>2d, the common symbol J additionally lies in H wedge A_d by the block homology theorem. This gives a tighter common-partition condition for the next inquiry, beyond the rank inequality.

This is a necessary acquisition demand on the actual feedback directions at the cut where the degree bound for the suffix falls below d. In a minimum-AND circuit, gate outputs are linearly independent modulo affine inputs (otherwise delete the redundant gate and substitute its available affine expression in every subsequent operand and output). Thus the l independent largest-pivot feedback combinations are also independent as functions modulo affine inputs, and the demand l>=d cannot be met by repeatedly naming an already acquired feature. This does not assert that all nonminimum histories are independent or that every individual direction is indispensable across different histories. Nor does the argument charge revealed/discharged corrections; it uses an invariant of the target and the actual common triangular representation. The bound remains linear in d, and no superlinear SAT result follows.

## 4. Two-sided robust disagreement bound

For an arbitrary approximating circuit F with feedback rank kappa<2d-3, take l=max(0,kappa+3-d). Then l<=kappa, l<d and q=kappa-l+2<d. Its actual prefix partition and local P_a exist exactly as above for F, without assuming anything about the degree of F. On each nonempty cell, both Boolean polynomials

$$
I_a(f+P_a)=I_a(f+F),\qquad I_a(1+f+P_a)=I_a(1+f+F)
$$

are nonzero: otherwise I_a would be supported on one of the fibres of f+P_a despite its degree <2d and quadratic factorization. Each has degree at most d+deg I_a. A nonzero Boolean polynomial of degree D has uniform weight at least 2^(-D), by induction on the degree and variable count (split on one coordinate of a highest monomial; the difference between the two restrictions has degree D-1 and is nonzero). Sum over disjoint cells. For uniform error E=Pr[f!=F],

$$
\min(E,1-E)\ge\sum_{a:I_a\ne0}2^{-d-\deg I_a}\ge 2^{-d-2l}.
$$

Thus for a rank ceiling K<2d-3 the lower bound holds uniformly with l=max(0,K+3-d); in particular error strictly below 2^(-3d+2) requires rank at least 2d-3. This is not constant-error robustness as d grows. Both agreement and disagreement are bounded, rather than assuming the approximation has the same degree or leading symbol.

## 5. Ordered spectral exclusions

Take the bent family x dot y + sum_i v_i(y) on 2m bits, m>=bd, b=2d, with the ordered spectral thresholds K_ord(s) from PREFIX_FIBRE_ANNIHILATOR.md. At gate budget m+s the feedback rank is <=K_ord(s). At d=6,b=12,m>=72,s=2 the previous nine-fifths demand was 8, compatible with K_ord(2)=8, whereas the new demand is 9, giving C_times>=m+3. At d=8,b=16,m>=128,s=3 the previous demand 11 was compatible with ceiling 12, whereas the new demand 13 is not, giving C_times>=m+4. At d=11,b=22,m>=242,s=4 the previous demand 17 equals the ceiling, whereas the new demand 19 excludes that budget. Twenty-three exact rational separating parameter pairs exist in 4<=d<80,1<=s<=12, compared with the previous nine-fifths inequality. Pad smaller circuits by zero products. A direct construction costs <=2m, so these are stronger necessary linear inequalities, not optimality claims or superlinear lower bounds. The robust rank theorem is stated separately; no additional robustness of the ordered spectral exclusion is claimed here.

## 6. Exact finite replay and limitations

Run python3 research/SCC-001/joint_support_replay.py (standard library; seeds 202612047,202612048). Sparse ANF computation distinguishes Boolean from exterior multiplication. Checks 8,960 nonzero two-factor products, 899 joint products, 2,903 high-degree exclusions overall, 562 two-factor exclusions beyond the previous numeric range, 375 overlap/repeated-factor cases, four exact sharp boundary fixtures (d=3..6), and 2,111 supported division steps. For 546 actual random sparse AND histories with the shared feedback basis recovered from their operand matrix, checks 546 cuts, 824 nonempty and 44 empty cells, exact suffix elimination, partition of unity, factorization, and 824 agreement and 824 disagreement checks. On 114 of these histories (d=3, 18 input bits) additionally computes full 2^18-point truth tables via integer bitsets and tests the two-sided error bound. Twelve exact rational spectral thresholds and 23 strict separating pairs. PASS capture b0be374bc1314aebb0576647b169ee1f; script SHA-256 df918065f3e649b6582cd8630a27bb26f3e7d487f3c0b2421388d83859dbf2d5. First execution timed out expanding a large product of 24 affine literals into ANF; bounded the exact sharp-boundary expansion to d<=6, retaining the symbolic proof for all d and the other test ranges. This is exact finite regression, not proof by enumeration, independent adjudication or novelty assessment.

The joint obstruction closes the complete below-d two-factor range, and rules out any nonempty degree-<2d product cell on which the target agrees with any polynomial of degree below d. The sharp pure-target cell demonstrates the ceiling of this local degree threshold, not the sharpness of the circuit lower bound. At the tight cut l=d, all labels occur and all nonempty indicators share the same nonzero exterior product of d quadratics. For b>2d it is divisible by H. The next task is to test whether that common leading symbol and simultaneous continuation interpolation can coexist: either rule out tight partitions, or exhibit an exact joint compatibility construction and quantify the remaining capacity. A general cumulative law for necessary acquisition beyond linear degree bounds, efficient general minimum-support search, superlinear SAT separation, independent mathematical adjudication, Lean certification and novelty assessment remain open.

Boundary: RECURSIVE_COMPLEMENTARY_SUPPORT_DESCENT__FULL_LOW_DEGREE_TWO_FACTOR_EXCLUSION__JOINT_PRODUCT_DEGREE_BARRIER__TWO_D_MINUS_THREE_FEEDBACK_BOUND__TWO_SIDED_ROBUST_DISAGREEMENT__TIGHT_CUT_COMMON_SYMBOL_COMPATIBILITY_OPEN.
