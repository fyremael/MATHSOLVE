# SCC M3: determinant continuation incidence and the all-cut signature ceiling

Exploratory author-derived theorem and exact finite regression, not independently adjudicated, Lean-certified, or novelty-certified. Source base bba249212312bd952b2d178ad9c67ed97b2c0f5e. Fixed binary determinant benchmark of CANONICAL_PROOF_SPINE.md; follows the disposition of DETERMINANT_SCHUR_REFACTOR.md. This tests a distinct candidate: impose the necessary continuation constraints of NECESSARY_CONTINUATION_COSETS.md jointly across row cuts, without charging for materialized minors. The conditional private-acquisition bound below is new within this derivation; the explicit common-map falsifier retires class/refinement-only constraints as a superlinear route. M3 remains open.

## 1. Exact target continuation geometry

Let m=k+r with k,r>=2, and split the rows into data X (k by m) and context Y (r by m). The target f_Y(X)=det([X;Y]) is zero for rank-deficient Y. For full row rank, it is a nonzero homogeneous polynomial of degree k in X, depending only on U=rowspace(Y): changing the ordered basis of U multiplies determinant by a nonzero scalar, necessarily 1 over F2. Its coefficients are complementary maximal minors of Y by determinant expansion.

Distinct U give distinct homogeneous polynomials. Intrinsically, the set of vectors v for which inserting v as the first data row makes the continuation identically zero in the other data rows is exactly U: outside U, extend v and a basis of U to a basis of the ambient space. A translation of X preserves the top degree-k coefficients, and adding an affine polynomial does not alter them since k>=2. Hence the continuation classes P(Y) modulo translations and affine corrections are exactly the Grassmannian of r-spaces and the one zero class. With G=[m r]_2 denoting the Gaussian binomial coefficient, M=G+1.

The common constant-derivative space in data is zero. For any nonzero shift H of X, choose U avoiding a nonzero row of H (possible since r<m). The induced shift in the k by k matrix of quotient coordinates modulo U is nonzero, and the quotient determinant has no nonzero constant-derivative direction by the proof in CANONICAL_PROOF_SPINE.md (valid for k>=2). The data-to-quotient map is onto, so this continuation has nonconstant derivative along H. Thus the intrinsic common data dimension d is km.

Apply the necessary continuation theorem to ANY actual history. Count j context-only AND outputs, and s data-bearing outputs, t=s+j. Keep actual chronology when expressing the latter gates using affine combinations of raw data, context functions and earlier data-bearing gates; granting the context functions for this normal form does not assume they can be precomputed separately. There is one common triangular H_form, linear raw data map L, and context map R with coordinates in the actual context-only feature bank. Equal quotient signatures C=R+im L imply equivalent continuations. Write l for the signature span dimension modulo constants and a for the dimension of its affine part modulo constants. The prior necessary system gives

$$
q:=\lceil\log_2(G+1)\rceil\le l\le2s-km,\qquad j\ge l-a,
\qquad \rho_a(P)\le2^{l-a}.
$$

Here rho_a is the minimum, over rank-a affine context maps, of the maximum number of classes on a fibre. All variables describe the SAME actual history. No minors or other auxiliary outputs are demanded.

## 2. Joint incidence bound for arbitrary affine context partitions

Let A be any rank-a linear map on the rm context bits. For an r-space U in F2^m let E_U=U^r be the space of context matrices with every row in U. Write d_U=rank(A restricted to E_U). Its full-row-rank subset is exactly the class U; relative to a basis of U it consists of GL(r,2). The fraction of E_U occupied by that subset is

$$
p_r=\prod_{i=1}^r(1-2^{-i})>1/4.
$$

The last inequality follows by separating the first factor 1/2 and bounding the remaining product below by 1 minus the finite sum of 2^(-i) for i>=2. Every image point of A on E_U has at most 2^(r^2-d_U) preimages. Thus the class U meets at least p_r 2^d_U different affine partition cells.

We prove the average d_U is at least ra/m. Choose a uniformly random ordered basis of the ambient m-space, and, independently, a uniformly random subset S of r basis vectors. For any fixed ordered basis, let F_i be the image under A of the space of matrices whose rows lie in the line of basis vector i. The full sum of F_i has dimension a. Put e_i=dim(sum of F_j for j<=i)-dim(sum of F_j for j<i). For any subset S, adding the selected F_i in increasing order gains at least e_i at each selected step, since the preceding selected sum is contained in the full preceding sum. Hence dim(sum over S F_i)>=sum over S e_i. Taking the uniform subset average gives at least ra/m. The space spanned by the selected random basis vectors is uniform over all r-spaces, so the asserted average follows.

Sum the class/cell incidences over U and divide by the 2^a cells. By convexity of 2^x the average, and hence the maximum, number of classes in a cell is at least

$$
p_r G\,2^{-(k/m)a}.
$$

Ignoring the zero class only weakens the bound. Affine offsets just relabel the cells. Taking the minimum over A proves the intrinsic profile bound

$$
\boxed{\rho_a(P)\ge p_rG\,2^{-(k/m)a}.}
$$

This is a simultaneous constraint across ALL full-rank context classes; it does not pick one favorable row-space basis or require the continuation polynomial to be available separately.

## 3. Necessary private acquisition, conditional on the data budget

Put b=log_2(p_r G). Combining section 2 with the same actual signature variables gives l>=b+(r/m)a. Since a>=l-j and l<=2s-km,

$$
\boxed{2s\ge km+q,\qquad k(2s-km)+rj\ge mb.}
$$

Equivalently j>=max(0,(mb-k(2s-km))/r). These are necessary for any interleaved original history. They do not assume separability of gate outputs beyond the semantic context-only classification, or impose a rank condition on intermediate functions.

For balanced even m with k=r=m/2, q=m^2/4+O(1) and b=m^2/4+O(1). Indeed 2^(kr)<=G<=4*2^(kr) by the Gaussian product and the same product lower bound. Then s>=3m^2/8+O(1). If s is at its smallest permitted integer value, or within a fixed additive constant of it, the second inequality forces j>=m^2/4-O(1). This yields total >=5m^2/8-O(1) under THAT tight data-budget hypothesis. We have not proved that such histories exist, that this is the true minimum data budget, or that an optimal determinant circuit lies in this regime. The unconditional determinant bound of DETERMINANT_JOINT_DEMAND.md is unchanged. The point is to independently account for private directions if a continuation interface has little spare capacity.

## 4. All-cut signature ceiling: a single actual cheap gate bank

The preceding constraints might appear to yield much more when imposed over every row partition at once. They do not, even if the raw operand maps must come from one common actual gate history, rather than independently chosen maps for each cut.

Let m>=4 be even and N=m^2. Choose a uniformly random ordered basis of the N-dimensional input dual, grouped into N/2 pairs (u_i,v_i). For a fixed row of m coordinates and a fixed pair, the probability both forms vanish on that row's direction space is

    ((2^(N-m)-1)/(2^N-1))*((2^(N-m)-2)/(2^N-2)) < 2^(-2m).

This follows because an ordered basis pair is uniformly distributed over independent pairs. The union bound over m rows and N/2 pairs is less than m^3*2^(-2m)/2<1 for m>=4 (the ratio decreases thereafter). Thus there is a basis for which no pair misses any row. Compute the N/2 independent quadratic products g_i=u_i v_i. They depend on every row: for a direction h in that row on which at least one form is nonzero, the derivative is u_i(h)v_i+v_i(h)u_i+u_i(h)v_i(h), nonconstant by independence of u_i,v_i. Consequently for EVERY nontrivial row split the SAME bank has s=N/2, j=0. Its total raw map from the entire matrix to all operand coordinates is an invertible linear map.

Under any row cut, the images of the two complementary coordinate spaces through this SAME map are complementary. Therefore the quotient of the context image by the data image is injective, and consists of affine coordinates of full context rank rm. In the necessary continuation system one has d<=rank L=km, l=a=rm. The target class map for determinant, or for any other target, factors through this injective signature, the refinement profile has rho_(rm)=1, and all of the class-incidence bounds hold simultaneously. This uses one genuine gate bank, one actual common raw linear map, and actual disjoint gate classifications for every cut. It is not a collection of independently optimized partitions.

What fails is the missing semantic requirement on the common triangular kernel itself. The bank consists of quadratic functions and cannot compute determinant of degree m by an affine readout. If the kernel is relaxed to an arbitrary truth function on its raw coordinates, choose determinant composed with the inverse raw map, consistently for every cut. But this ignores the original budget for realizing that kernel. Neither the actual quadratic bank nor the arbitrary relaxed kernel is claimed to be a low-cost determinant circuit.

Thus even simultaneously requiring all row-cut class factorizations and affine refinement profiles, and retaining one genuine underlying bank with consistent raw maps and resource classifications, admits a linear-budget witness. No aggregate of those signature-only tests can exclude every linear-budget history. This is a specific falsifier of the proposed relaxation, not a falsifier of the full exact determinant circuit problem. Counting overlapping cuts cannot fix the omission: one bank passes every test. The same result would hold if all column cuts were added, by doubling the union bound (still below one), but the finite replay only tests row cuts.

## 5. Consequence for the necessary-acquisition programme

The target forces all the indexed continuations, their row-space distinctions, and their joint affine incidence. The necessary private charge is substantial if the data interface is near saturation. Yet at a larger but still linear budget, the common signature can simply retain all raw inputs. Thus information retained is not the same as computation acquired.

The next acceptance test must constrain the common kernel as an operation, not its ability to identify contexts. In the fixed determinant benchmark, a candidate must exploit compatibility of the degree-m matching coefficients with exact two-sided rank-one affinity within the SAME triangular circuit. It must charge the cost of the common nonlinear response to these identified contexts, not the number of contexts or their row-space labels. Neither the present profile theorem nor the cheap bank supplies the missing superlinear bound. Do not sum cut inequalities or assert that an optimal history must use the tight data budget. Retire the all-row-cut class/refinement-only relaxation as a primary superlinear mechanism. Retain its conditional private-charge theorem as supporting evidence; primary spectral and selected Schur elimination routes remain parked as in the protected disposition.

## 6. Evidence

Run python3 research/SCC-001/determinant_continuation_incidence_replay.py. Script pinned at 25dd3eba259d6b946d27546ff7e52880526243a7, SHA256 668b1754915ecde347b1ab252421834e740d641456b314ec4bdfc61dcdd678e5. Capture 547d6d30a72a41cea7d74a312e395bcb: PASS 65,536 complete order-four continuation evaluations and 255 nonconstant data directions; 36,000 full-rank class-image checks over 288 sampled affine maps of every rank at orders four and five; exact integer incidence inequalities; three actual full-rank dense gate banks at even orders four, six and eight, checking all 330 nontrivial row cuts. The random-basis union bound and incidence proof establish the uniform results; finite testing is not independent certification. No unrestricted superlinear lower bound, P/NP separation or novelty assertion.

Boundary: DETERMINANT_GRASSMANNIAN_CONTINUATIONS__JOINT_AFFINE_INCIDENCE__TIGHT_DATA_BUDGET_PRIVATE_CHARGE__ONE_LINEAR_BANK_PASSES_ALL_ROW_CUT_SIGNATURE_TESTS__COMMON_NONLINEAR_RESPONSE_CAPACITY_OPEN.
