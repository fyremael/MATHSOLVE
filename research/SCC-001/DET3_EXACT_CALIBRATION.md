# SCC: exact cross-product calibration and eight-AND binary determinant

2026-12-10 UTC. Steward-directed finite mathematical discovery, not new framework development. Protected base 0f2d4a223c05c3de22302c2d4728a8f0a8f4613a. Exploratory author-derived result; no independent adjudication, formal certification, or novelty claim. Free affine operations over F2, charged two-input ANDs, arbitrary nonlinear reuse, exact Boolean functions. Fixed determinant benchmark remains active. The exact determinant cost is NOT resolved.

## 1. Explicit upper bound

For rows x,y,z of a three-by-three matrix acquire
    p1=x1*y2
    p2=x2*y1
    p3=x3*(y1+y2+y3)
    p4=(x1+x2+x3)*y3
    p5=(x1+x3)*(y2+y3).
The cross-product coordinates are, respectively,
    c1=p1+p4+p5=x2*y3+x3*y2
    c2=p1+p3+p5=x1*y3+x3*y1
    c3=p1+p2=x1*y2+x2*y1.
Thus det3=z1*c1+z2*c2+z3*c3 uses eight ANDs. The prior SCC lower bound in DETERMINANT_JOINT_DEMAND.md is six. The resulting unrestricted interval is 6<=C_times(det3)<=8. No assumption that an optimal determinant history computes these three cofactor functions. The five-multiplication cross-product construction has historical precedent (https://www.researchgate.net/publication/221235776_A_Massively_Parallel_Optimizer_for_Expression_Evaluation); further comparison needed. Product-rank results in the formal polynomial model do not settle the Boolean optimum (https://arxiv.org/abs/1503.00822).

## 2. Exact unrestricted cross-product theorem

Let A be the seven-dimensional affine function space on six inputs, and let T be the span of the three quadratic leading symbols of c1,c2,c3. Work in the associated graded Boolean algebra, whose degree-two component is the exterior square of the input dual E=X direct sum Y. The highest-degree symbol of an AND of two affine forms with independent linear parts is a decomposable two-vector; its alternating polar rank is two. Each nonzero element of T has polar rank four: it has cross-block matrix a nonzero alternating three-by-three matrix, necessarily of rank two. Such an element can be written x(a) wedge y(b)+x(b) wedge y(a) for independent a,b in F2^3, with support U_X direct sum U_Y, U=span(a,b). Here x(a),y(a) denote the corresponding linear forms on the two blocks. Over F2 the nonzero alternating two-vector on each two-plane U is unique.

Suppose at most four charged gates compute the three outputs. Remove redundant gates. A first nonredundant gate has decomposable quadratic symbol q outside T. Its direction and the three outputs force exactly four nonaffine directions, so the final available space must be W=A+span of representatives of T and q. Every intermediate lies in W; in particular every intermediate has degree at most two. This restriction is a consequence of the budget, not a model assumption.

**Lemma 1 (one-defect coset).** There are at most two nonzero decomposable symbols in q+T (including q).

Proof. Suppose q+t1 and q+t2 are two additional distinct decomposable symbols, with distinct nonzero t1,t2 in T. Each sum of q with q+ti is ti of rank four, so the two decomposable support planes have direct sum equal to the support of ti. Thus supp(q) is contained in both supp(t1) and supp(t2). The corresponding two-planes U1,U2 in F2^3 are distinct, intersecting in a line span(a). Their doubled supports intersect in span(x(a),y(a)), of dimension two. Therefore q=x(a) wedge y(a). Choose b with a,b a basis of U1. Then
    q+t1=x(a) wedge y(a)+x(a) wedge y(b)+x(b) wedge y(a).
Its cross-block matrix on the two copies of U1 is [[1,1],[1,0]], invertible. Its polar rank is four, contradicting decomposability. QED.

T itself contains no nonzero decomposable symbol. Thus all decomposable symbols in W modulo A lie in a bank of at most two elements q1=q,q2 (the latter if it exists). If two, their sum is in T and has rank four; their support planes are disjoint. Choose affine coordinates with representatives q1=ab and q2=cd on four independent linear coordinates (a,b,c,d); lower-degree differences in representatives are already freely available.

**Lemma 2 (nonlinear reuse cannot escape the one-defect bank).** Let S=A+span(q1,q2), omitting q2 if absent. If u,v belong to S and uv belongs to W, then uv belongs to S.

Proof. If the two quadratic symbols of u,v are independent, their exterior product equals q1 wedge q2, nonzero because the support planes are disjoint. The product has degree four, impossible in W. If both symbols equal and nonzero, replace uv by u(u+v)+u using Boolean idempotence, leaving one affine factor; the added u is in S. If both are zero, the product has decomposable quadratic symbol (or zero), hence is in S when in W. In the remaining case write the product as (l+Q)*r with l,r affine, Q one of q1,q2,q1+q2. For degree at most two, the linear part of r must annihilate the exterior symbol of Q. For Q=q1 or q2 this means it is in the corresponding two-dimensional support plane (extend the two factors to a basis). Then Q*r is a scalar multiple of Q in the Boolean ring. For Q=q1+q2 no nonzero linear form annihilates the symbol: in coordinates ab+cd, each of the four coefficients yields a distinct cubic basis monomial, and directions outside the support yield distinct monomials as well. Thus r is constant. In either case Q*r is in S, so l*r lies in W and has decomposable symbol or zero; it is also in S by Lemma 1. The equal-symbol case was reduced by adding an available function, which preserves membership in W. QED.

The first gate lies in S, and Lemma 2 inductively confines every subsequent legal gate that stays inside W to S. Yet S has at most two nonaffine directions and cannot contain T of dimension three. Contradiction. Hence at least five charged products are necessary. Section 1 attains five. This is an author-derived algebraic proof against unrestricted nonlinear reuse, independent of the finite replay and of SAT solver outputs.

The same one-defect argument applies to the bank of all pairwise cross minors x_i*y_j+x_j*y_i for any block size n>=3: a sum of two decomposable symbols has rank at most four, so each nonzero target difference involved in Lemma 1 must have cross-block rank two and corresponds to a two-plane. Two distinct such planes intersect in dimension at most one, and if the intersection is zero the putative q support is impossible. The line case proceeds identically. For n>=3, at least binom(n,2)+2 gates are required by excluding one private direction; this is a linear-in-output-count bound, not a determinant transfer.

## 3. Exact replay and adversarial checks

det3_exact.py verifies all 512 matrices by comparing the eight-product expression both to the permutation expansion and to independent row-rank elimination. It verifies the cross-product lower bound with a separate finite safe-saturation argument: for each possible first-plane product q, the only possible four-gate endpoint is W above; iteratively acquire all products of currently available functions that belong to W. The greatest such attainable space must contain every history ending in W. The seven symmetry-orbit representatives cover all 651 two-dimensional planes in the six-bit input dual; closure dimension is eight or nine, not eleven. The complete symmetry-free replay evaluates ALL 651 planes, 39,562,880 products, with 511 closures of dimension eight and 140 of dimension nine. This eliminates reliance on the orbit census for the finite cross-product exclusion. It is not an independently authenticated execution.

For determinant SAT search, constants can be removed gate by gate: complementing operands only changes the product by an affine combination of already available operands. Changing the first two independent forms by GL(2,2) similarly changes the product by an available affine expression. Invertible left/right matrix multiplication and transpose preserve determinant over F2. Under these symmetries all 43,435 first-product planes fall into 14 orbits, enumerated in the replay. This is a complete first-plane reduction, not a bound on remaining circuits.

The CNF uses shared coefficient bits for both operand linear forms at each actual gate and the final affine readout, arbitrary earlier gate values, and Boolean Tseitin constraints on concrete input points. The last gate output coefficient is fixed one without losing any <=budget circuit: a shorter circuit can be padded with zero products. In every SAT model the full 512-point truth table is tested, and failed points are added. The solver is Glucose4 via python-sat 1.9.dev27 in a temporary isolated virtual environment. A pinned eight-gate witness passed the complete 512-point encoding (100316 variables,364277 clauses, zero conflicts). This is a positive encoding check, not proof of completeness by testing; the normalization and shared coefficient construction justify completeness. A future UNSAT result must carry its emitted exact CNF and proof and be checked by a separate proof checker before acceptance; no such result has been obtained.

At conflict budget 3000 per solve, all fourteen orbit cases at six gates and all fourteen at seven gates returned UNKNOWN on 68 points; no inferred exclusions. Three six-gate orbit cases with all 512 points and budget 20000 also returned UNKNOWN. No genuine six/seven-gate construction, no impossibility certificate. No claim that these small budgets represent exhaustive or substantial proof search. Do not report UNKNOWN as UNSAT.

Commands:
    python3 det3_exact.py
    python3 det3_exact.py --all-cross
    python3 det3_exact.py --self-test
    python3 det3_exact.py --sat 6 --limit 3000 --rounds 5
    python3 det3_exact.py --sat 7 --limit 3000 --rounds 5
    python3 det3_exact.py --sat 6 --full --limit 20000 --max-orbits 3
The first two require only standard Python; SAT modes need python-sat. Evidence det3_calibration_evidence.json includes full census and actual solver results. Script SHA256 a237bf0f37613a5a6a2747c5d7ae974e2aceaa271b5e635843b307285911ca2b. Captures b276088bef9d4abaa8dd12e54d5497c4 (initial witness/orbits), d0ff89d8eb594cf0adf416988f899e53 (28 bounded trials), 2a2a356c069e463884c2b987a9d43e43 (three full CNFs), 40285401a3564797bf5d8e70219c4169 (symmetry-free lower replay and positive SAT check).

## 4. Disposition

Concrete mathematical result: exact cross-product complexity five, and improved SCC determinant upper witness eight. The small single-output calibration remains unresolved: six versus seven versus eight. The lower bound on the vector bank does NOT force its materialization in a scalar determinant circuit, nor does it prove eight optimal even if cofactor identities are visible. Further work should directly attack the six-gate budget using target-specific budget consequences and proof-producing search, not add another general framework or public exposition. Literature search did not locate an exact unrestricted result for det3 or the cross-product lower bound; absence in this bounded search does not establish novelty or historical open status. Independent mathematical adjudication and formal verification remain necessary before promotion.

Boundary: CROSS_PRODUCT_EXACT_FIVE_AUTHOR_PROOF__ALL_651_FIRST_PLANES_EXCLUDED_AT_FOUR__DETERMINANT_EIGHT_AND_WITNESS__SIX_SEVEN_UNRESOLVED__NO_COFACTOR_MATERIALIZATION_INFERENCE.
