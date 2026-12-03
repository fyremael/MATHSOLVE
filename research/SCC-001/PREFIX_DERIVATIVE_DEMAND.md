# SCC-001: simultaneous derivative demand at triangular cuts

Status: exploratory author-derived propositions and finite regression; not independent adjudication, Lean certification or novelty claim. Continues ORDERED_FEEDBACK_CAPACITY.md (#1393), protected base 595bb6cf9862f1380ca2d759032df36f4c41afa0. Boolean functions on r inputs, free affine operations, arbitrary AND reuse, one output. This work establishes a necessary condition at every cut, rather than optimizing a terminal spectral inequality.

## 1. Cut coordinates and suffix feedback

Use the triangular feedback matrix D from #1389, and split after j of t gates. Let V be the span of raw input linear forms in the first j operand pairs, let K=V^perp, so dim K>=max(0,r-2j). Every prefix gate is invariant under translation by K: induct over the gates, since both raw input forms and prior outputs are unchanged. This holds pointwise, not just for a random input.

Partition the rows of D into prefix and suffix. Let B be the span of the prefix-row restrictions of the columns in the suffix pairs, and b=dim B. Let h_1,...,h_b be the corresponding binary linear combinations of prefix gate values in a basis of B. These are invariant under K. Let lambda be the rank of the suffix-row restriction of D (equivalently the strictly triangular internal feedback matrix of the suffix). Then lambda=kappa-kappa_j where kappa=rank D, kappa_j=dim(im D intersect E_j) from #1393, by rank-nullity of the suffix-row projection. Also b<=min(j,2(t-j)), and b<=kappa_j+lambda (since prefix projection has rank at most kappa); no claim that b<=kappa_j in general.

Regard x and h as independent formal Boolean variables. The suffix has affine input forms in (x,h), with internal feedback rank lambda. By the echelon elimination proof of #1389 its output contribution is a polynomial R(x,h) of degree <=lambda+2. If t=j there is no suffix and take R to be zero. Including the raw affine output and prefix gate terms, the actual target of the circuit has the form
    F(x)=A(x)+P(x)+R(x,h(x)),
where A is affine and P is a prefix gate combination (hence K-invariant). In particular no output feedback is silently counted as a suffix operand. Put q=lambda+2. For any v in K define Delta_v f(x)=f(x+v)+f(x), with addition in F2. For p>=1, an iterated p-fold difference of F along K annihilates P, and the h(x) remain fixed through every translation. The formal differences of R lower degree by at least p in the Boolean polynomial ring on (x,h), since the difference of a monomial replaces at least one translated x factor by a constant. The affine output contributes at most a constant.

Consequently all q-fold differences along K are constant and all (q+1)-fold differences vanish. For 1<=p<=q, let RM_l be the space of input Boolean functions of degree <=l and put l=q-p. Define the target-intrinsic simultaneous derivative rank
    J_(p,l)(f,K)=dim span{ Delta_(v1)...Delta_(vp) f + RM_l : v_i in K }
in the quotient of all truth functions by RM_l. Each derivative of F is a linear combination of terms h_S(x) x_T, with |S|+|T|<=l; those with S empty are in RM_l. Thus every cut satisfies
    J_(p,q-p)(F,K) <= sum_(a=1)^min(b,q-p) binom(b,a) sum_(i=0)^(q-p-a) binom(r,i).    (A)
This bounds the entire family simultaneously; it does not charge reuse of prefix features separately for each derivative. A particularly useful last-degree case is
    J_(q-1,1)(F,K) <= b,    J_(q,0)(F,K)=0.                    (B)
The right side in (A) may be clipped by the dimension of the quotient. If q>r or p is too large the test may be vacuous. The constraint includes the direct affine output and permits redundant gates.

For an exact target f one may minimize J over subspaces K of dimension at least max(0,r-2j). The rank is monotone under inclusion, so it suffices to take that dimension. If the minimum exceeds the bound for a proposed profile (j,kappa_j,lambda,b), every circuit with that profile is excluded. This is a target-only necessary condition; finding the minimizing subspace or all derivatives can be hard. It is not a circuit enumeration or a claim that all prefix values are reconstructible. A supplied subspace and a list of derivative witnesses certify the rank for that subspace, not the minimum over all subspaces.

## 2. Highest-degree block obstruction

Let f be the sum of m disjoint monomials of degree d>=3 on r=md distinct variables, with blocks X_i of size d. Identify the leading ANF degree-d symbol with the alternating d-form on input directions given by the sum of the block volume forms. The degree-(d-p) symbol of a p-fold derivative is its p-fold contraction: verify on a product of distinct coordinate linear forms by expansion of Delta and retaining the highest remaining degree, then extend linearly. This is valid in characteristic two, with alternating meaning repeated direction gives zero.

Suppose 2<=q<d at a cut. All q-fold derivatives along K are constant. The degree-(d-q) component therefore vanishes. Since d-q>=1, the surviving symbols from distinct blocks occupy disjoint coordinate monomials, so each projected contraction of a block volume form must vanish. If the projection of K on a block has dimension >=q, choose q directions whose projected values are independent; contracting the nonzero volume form by these directions is nonzero (extend them to a basis). Contradiction. Thus every block projection of K has dimension <=q-1. The inclusion into the direct sum of projections gives dim K<=m(q-1). Hence
    2j >= m(d-q+1) = m(d-lambda-1) whenever lambda+2<d.        (C)
For q=d, the degree-zero contributions from distinct blocks can cancel and this argument is NOT valid. Equation (C) is a forced acquisition deadline: at every earlier cut, at least a specified internal suffix rank remains necessary. Equivalently for 2j<m(d-2) one must have lambda>=max(0,d-1-floor(2j/m)) unless lambda>=d-2 already; the precise safe statement is lambda>=min(d-2,max(0,d-1-floor(2j/m))). Use (C) itself to avoid rounding ambiguity. It constrains the nested profile, not just the terminal gate count.

## 3. Sharp cubic prefix deadline

Take d=3, r=3m and f_m=sum_i x_i y_i z_i. Suppose the suffix has no internal nonlinear feedback, lambda=0, q=2. For any direction v, the quadratic symbol of Delta_v f is the direct sum over blocks of the three coefficients v_x yz+v_y xz+v_z xy. The map from v to this symbol is linear and injective; thus J_(1,1)(f_m,K)=dim K for EVERY subspace K. By (B),
    b >= dim K >= 3m-2j.
Since b<=j and b<=2(t-j),
    j>=m,   3m<=2j+b<=2t.
Also, if all feedback rank has already been used by the prefix (a_j=kappa), then U is spanned by prefix columns, supported on E_(j-1). Hence lambda=0 and b<=kappa=a_j<=j-1. This requires 3m<=3j-1, so j>=m+1. No all-feedback-acquired prefix can occur earlier, regardless of circuit ordering. These statements concern actual feedback masks, including redundant ones; no invariant under arbitrary equivalent rewrites is asserted except the universal necessary inequalities.

The prefix deadline j>=m is attained by computing all m pair products x_i y_i first, then multiplying each by z_i and XORing the products. At j=m, lambda=0, b=m, K has exactly dimension m and the derivative rank is m. This is a sharp simultaneous derivative capacity example. It is not an improved total gate count for this family: its known granularity bound is 2m, attained by the same construction (each 3-bit monomial has granularity 2 and the Walsh transform of the disjoint sum factors). The new statement is a restriction on every possible implementation trajectory, not a new terminal lower bound.

## 4. Loss tolerance without multiplying by fan-out

Let F be the exact ideal t-gate implementation with uniform disagreement Pr[f!=F]<=E, including the certified local-error union model of #1385. For any p-tuple of directions the discrepancy of its derivative is supported on at most 2^p translates of the original discrepancy. Thus its uniform weight is <=2^p E. This follows by expanding the finite difference as a sum of translations; repeated translations can cancel and only improve the bound. For a combination of several derivatives, count the DISTINCT translations in its expansion; a bound of L2^p E suffices for L derivatives. There is no additional factor for circuit fan-out.

For a certified target derivative list of length L at a candidate K, suppose every nonempty binary combination has distance >2^p(C+1)E from RM_(q-p), where C is the integer right side of (A) and L>C. Then that cut is impossible: the ideal derivative images in the quotient have dimension <=C, so some nonempty subset of <=C+1 listed ideal images sums to zero (choose a basis and a dependent vector, or a zero vector). Its target combination would be within 2^p(C+1)E of the same Reed-Muller space, contradiction. It suffices to certify these short combinations. For p=1 the translation support of any combination of at most C+1 derivatives has size <=C+2, including the possible untranslated term. The improved threshold is (C+2)E. These are sufficient one-sided certificates, not an efficient general method for proving the required distances. To exclude an unknown cut they must hold for every allowed K, or be proved intrinsically.

For the cubic block target of section 3, any independent L directions give quadratic symbols linearly independent. Each nonzero combination of their derivatives differs from every affine function by a nonzero polynomial of degree <=2. A nonzero binary polynomial of degree <=a on r bits has uniform weight >=2^(-a): split on a variable occurring in a highest-degree monomial, write P=P0+x_i P1 and use that every input with P1=1 gives at least one nonzero value in the pair; induct on degree (a constant nonzero polynomial has weight one). Hence if dim K>b, the cut's loss must satisfy
    E >= 1/(4(b+2)).
In particular E<1/(4(j+2)) forces b>=dim K and the same cubic rank deadline as in section 3. This is a uniform explicit quantitative robust rank test.

The geometric block deadline (C) has a stronger constant-in-m loss tolerance at fixed d. If a projection of K to one block has dimension >=q, choose q directions as in section 2. The q-fold target difference has nonzero degree-(d-q) symbol, whereas the corresponding ideal difference is constant. Their discrepancy, a nonzero polynomial of degree <=d-q, has weight >=2^(-(d-q)). On the other hand it has weight <=2^q E. Therefore
    E < 2^(-d) implies (C) at every cut with q<d.
For cubic blocks this forces j>=m whenever lambda=0, even for any uniformly approximating implementation with E<1/8. This particular argument does not prove the sharper b>=dim K at that constant error; the separate rank test above needs the stated smaller tolerance. All statements are finite and self-contained, without an external approximation theorem.

## 5. Exact finite replay

Run python3 research/SCC-001/prefix_derivative_demand_replay.py (seeds 120226, 120227). Checks 120 actual gate histories, 595 cuts, 1,103 simultaneous derivative-rank and monomial-span tests (53 positive quotient ranks), and 1,179 translation-error checks. Each derivative span is generated over all directions in the computed prefix radical, with summed dimensions 3,156. Checks 640 disjoint-block contraction cases including 250 violating projections with explicit constant-distance witnesses, 96 cubic injection checks, three sharp prefix cuts, and 3,154 exact Walsh-derived distances of nonzero cubic derivative combinations to the affine space. All passed, capture 64a8f24137d943fc86966ff813e13ba5. Finite author-side regression, not independent attestation or proof by enumeration.

## 6. Scope and successor

We have a common cut representation and a simultaneous derivative-rank capacity with an intrinsic deadline, sharp on a family at the level of a cut. This makes a concrete distinction between terminal capacity and the chronological availability of structural relationships. It does not improve the optimal total gate count for the cubic calibration family, nor establish a superlinear bound. For late cuts with 2j>=r, K may be zero and this particular directional test is vacuous. A next substantive task is to retain target-visible derivative demand when the raw input controls have already spanned the input dual; e.g. use high-degree components of derivatives modulo the actual prefix filtration rather than its common translation radical. Such a bound must eliminate the unknown prefix without simply reintroducing circuit minimization. No general efficient evaluator, independent adjudication, Lean certification, novelty claim or SAT separation.

Boundary: TRIANGULAR_CUT_DERIVATIVE_QUOTIENT__SIMULTANEOUS_CROSS_FEEDBACK_CAPACITY__SHARP_PREFIX_DEADLINE__CONSTANT_ERROR_BLOCK_DEADLINE__POST_CONTROL_SATURATION_OPEN.
