# SCC-001: full-support measurements, relative invisible ideals and affine-flat detection

Status: exploratory author-derived propositions and finite exact regression; no independent adjudication, Lean certification or novelty claim. Continues IDEAL_MEASUREMENT_TRANSFER.md (#1380, protected 2add58ff32d17484b9a7655f0fc0876b51009b01). One Boolean output, unrestricted AND reuse, free affine operations.

## 1. Refinement and a genuine faithfulness criterion

Let B be the finite Boolean function algebra, V0 the unital input feature space, f a target, and A a dual measurement annihilating V0 and f. Write K=A^perp and delta_A for the minimum additional joint leakage dimension over successful continuations. For A <= A' both annihilating V0 and f, restriction of syndrome spaces gives
    delta_A(V,f) <= delta_A'(V,f) <= delta_A(V,f)+dim(A'/A).
Indeed on every continuation the extra rank of the refined image modulo its starting image differs from the coarse rank increase by between zero and dim(A'/A), by rank-nullity applied to the restriction of duals; minimize, using an optimal coarse continuation for the upper bound. This allows a small-rank repair of a measurement to preserve any large blind spot.

Let s be the least remaining AND count from a reachable state V not containing f. On any nonredundant history stopped at first completion U, the gate count l equals dim U-dim V. Its leakage rank is
    l - (dim(U intersect K)-dim(V intersect K)).
The terminal output f lies in K and not in V. Taking a minimum and using dim(U intersect K)<=dim K gives
    max(0,s-dim K+dim(V intersect K)) <= delta_A(V,f) <= s-1.
Thus an additive bound on *unobserved dimension*, not a large fraction of observed dimensions, guarantees faithfulness. For V=V0 this loss is at most dim K-dim V0; full target-annihilating measurement has loss one. This is not an independent bound on s. In particular if the kernel excess over V0 is polynomial then a superpolynomial true demand cannot be hidden by this rank measurement. The issue is that rank close to 2^n as a percentage does not imply small kernel excess.

## 2. Split subalgebra transfer

Let sigma:B0->B and pi:B->B0 be unital algebra maps with pi sigma=id. For a dual measurement A on B and A0 on B0, suppose sigma^* A=A0 and pi^* A0 subset A. Assume pi(V)=V_b and sigma(V_b) subset V. For a target sigma(f0) annihilated by A (and V annihilated if it is the initial state), the exact leakage transfer is
    delta_A(V,sigma(f0)) = delta_A0(V_b,f0).
Here A0 is the pullback by sigma, and pi^* denotes precomposition by pi. Projection of any successful ambient continuation gives a quotient continuation; because pi^* A0 subset A, its added rank is at most the ambient added rank. Conversely lift an optimal B0 continuation via sigma, retaining V. For its features the ambient syndrome factors as the injection A0*->A* dual to sigma^*:A->A0. The extra rank modulo the already available ambient syndrome is at most the corresponding extra rank modulo the embedded syndrome of V_b. This gives the reverse inequality. No assumption that V contains only embedded features is needed. In the SCC initial setting both maps send affine inputs to affine inputs. The ordinary minimum gate complexities also agree for an embedded target from split initial states, by projection and lifting.

This captures invisible ideals relative to a computational subalgebra. Absence of an invisible ideal in B does not preclude an invisible ideal in B0.

## 3. A near-full-rank full-support measurement with exact demand

Take n=k+m independent input bits (z,y), k>=2, m>=2. B0 is the k-bit algebra and B the full n-bit algebra; sigma extends a function independently of y, pi sets y=0. Fix 1<=b<k, and let I_b in B0 consist of all functions vanishing on the Hamming ball of radius b, i.e. the span of monomials of degree>b. Let V0 be the full ambient affine space and define
    K=V0+sigma(I_b), A=K^perp.
The summands intersect trivially. Thus dim A=2^n-(n+1)-dim I_b. Every target sigma(f0), f0 in I_b, is annihilated. The induced base measurement A0=(affine(z)+I_b)^perp is exactly the degree 2 through b ANF band. To see sigma^*A=A0, any functional on B0 annihilating affine(z)+I_b extends by pi, whose pullback annihilates K; the reverse inclusion follows from sigma(affine(z)+I_b) subset K. Also pi^*A0 subset A, so section 2 applies.

There is no invisible nonzero ideal in B: for each point (z,y) take the parity functional on the four points obtained by varying two spectator bits while fixing all other bits. It annihilates affine functions and all y-independent functions, hence belongs to A. Every point is covered by such a functional. As every nonzero ideal contains a point indicator, no ideal lies in K. Yet by the predecessor, for each f0 in I_b,
    delta_A(V0,sigma(f0)) <= k+2 ceil(log2(k+1)).
For nonzero f0 it is at least b-1, and for each monomial of degree>b exactly b-1. This gives an independently estimated demand in a proper measurement with no invisible ideal.

Set b=floor(k/2), k=floor(n/2), m=n-k. The fraction dim A/2^n tends to one with deficit at most (n+1+2^k)/2^n. The invisible-target family has dimension at least 2^(k-2), with ordinary gate complexity >floor(2^(k/3)) for some members by the predecessor counting argument and restriction to y=0. All have O(n) measured demand. Thus even asymptotically complete measurement rank and full support together are insufficient.

## 4. Polynomial-rank repair detects every affine flat

A stronger candidate design condition is that the restriction of the measurement to every subalgebra given by an affine quotient of rank at least two has no invisible ideal. Even this condition fails to ensure large demand.

Let E=F2^n, identified linearly with the field F_(2^n). For 2<=r<=n define the F2-linear map M_r: exterior^r E -> F_(2^n) by
    M_r(a_1 wedge ... wedge a_r) = det(a_j^(2^i))_(0<=i<r,1<=j<=r).
The matrix is the Moore matrix. Frobenius is binary linear and the determinant alternating, so the map is well-defined. For independent a_j the determinant is nonzero: otherwise a nonzero linearized polynomial P(X)=sum_(i=0)^(r-1) c_i X^(2^i) vanishes on all a_j, hence on their entire binary span of cardinality 2^r. Its ordinary degree is at most 2^(r-1), contradicting the polynomial root bound. This supplies the complete property used here; no new claim about Moore determinants.

For each r apply M_r to the degree-r homogeneous ANF coefficient vector, identified with exterior^r E in the coordinate basis, then take its n binary output coordinates. Let C be the span of these linear measurements over all r. It annihilates the affine starting space and has dimension <=n(n-1). The indicator of an affine flat of codimension r is a product of r affine literals with independent linear parts. Its top-degree homogeneous ANF symbol is their exterior wedge (only the square-free terms of maximal degree contribute, signs are trivial over F2). Therefore the r-th block of C detects the indicator, because its Moore image is nonzero. No indicator of an affine flat of codimension >=2 belongs to C^perp.

For any surjective affine map q:F2^n->F2^r, r>=2, the embedded point indicators in the quotient algebra pull back to affine flat indicators of codimension r. Thus the pullback of C to this subalgebra detects every atom, and there is no invisible ideal there. Rank-zero or rank-one affine quotients cannot satisfy this criterion because all their functions are affine in the ambient inputs; they must be excluded. The construction is explicit upon choosing a field basis, with no randomness, and is a polynomial-rank linear measurement family, not an assertion that evaluating it on a succinct arbitrary circuit is efficient.

Now refine the near-full-rank measurement A of section 3 by A'=A+C. Choose targets in sigma(I_b) intersect C^perp. This single target family, independent of the selected member, has dimension at least dim I_b-n(n-1). In particular for k=floor(n/2), b=floor(k/2) and sufficiently large n it has dimension >=2^(k-3). A' annihilates every member, is proper (its kernel contains this family and V0), and its rank fraction tends to one at least as fast as that of A. It detects every affine flat of codimension >=2 and has no relative invisible ideal on ANY such affine quotient. By section 1, all these targets nevertheless satisfy
    delta_A'(V0,f) <= k+2 ceil(log2(k+1))+n(n-1).
Since restriction to y=0 preserves their ordinary complexity, elementary circuit counting on k bits gives some members of complexity >floor(2^(k/3)): the exponent for that gate budget is O(2^(2k/3)+k*2^(k/3)) < 2^(k-3) for sufficiently large k. This is an existential hardness statement about the explicitly defined linear target family, not an explicit hard member or an SAT lower bound.

The separation survives making the measurement full-support, asymptotically full-rank, and atom-detecting in all affine quotients simultaneously. In particular relative invisible ideals explain the unrefined example but are not a necessary explanation of the refined gap. Polynomial rank refinement cannot repair a superpolynomial gap in leakage demand. The proper quantitative issue is the cost of generating a large kernel intersection, not simply existence of an ideal or blindness to an atom. This also shows why testing one support geometry at a time cannot establish a lower bound.

## 5. Exact finite replay

Run python3 research/SCC-001/full_support_measurement_replay.py. Seed 120126. Exact dynamic programming on the 59-state three-input graph verifies 2,124 rank-refinement and faithfulness comparisons (three strict refinement gaps), and 448 split-state demand equalities. Thirteen full-support ambient fixtures on five through eight inputs verify 1,792 pointwise support witnesses, 108 actual monomial chain gates and projected-rank capacity on 78 actual histories. Finite-field arithmetic checks Fermat inversion at every nonzero field element; Moore measurements detect every affine flat of codimension at least two on two through five bits (all normal spaces and offsets), and every offset for sampled normal spaces on six through eight bits. Totals: 618 normal spaces and 13,312 flat indicators, with exact top-degree Moore determinant agreement. A ten-input fixture with eight active and two spectator bits, b=4, has unrefined kernel excess 93, refined target dimension 64, unrefined rank 920 and refined rank 949 out of 1,024; all refined targets become available in a single actual 756-gate history with coarse mask rank 7 and final refined leakage rank 36. This finite fixture illustrates leakage versus gates, not a complexity lower bound for any of its targets. All passed, capture b8d90f198ad74993b8dd151ca1a27f28. Finite author-side evidence, not independent attestation or proof by enumeration.

## 6. Boundary and successor

The full-support design requirement is insufficient, even in its strengthened affine-quotient form. We obtain an exact split-subalgebra transfer, a quantitative additive faithfulness criterion, independent exact degree-band demand under an ambient full-support measurement, and a deterministic polynomial-rank refinement detecting every affine flat. No explicit superpolynomial demand has been established. A successor should charge the creation of kernel directions along a history, rather than just measure final rank outside the kernel. The additive faithfulness inequality locates the missing accounting exactly, but charging every kernel direction restores ordinary gate count and is circular. Seek a structured, independently estimable intermediate kernel cost, or a full-support measurement with a provable bound on reachable kernel intersections substantially stronger than the ambient dimension bound. No independent adjudication, Lean certification, novelty or unrestricted SAT separation.

Boundary: FULL_SUPPORT_AND_AFFINE_FLAT_DETECTION_INSUFFICIENT__SPLIT_SUBALGEBRA_TRANSFER__POLYNOMIAL_RANK_REFINEMENT_BARRIER__REACHABLE_KERNEL_COST_OPEN.
