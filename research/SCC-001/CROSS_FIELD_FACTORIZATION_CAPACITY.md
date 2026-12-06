# SCC-001: cross-field indexed factorization capacity

Status: author-derived exploratory mathematics and finite exact regression, not independent adjudication, Lean certification or novelty assessment. Research base 0963a831ce97acb24e0ec23d23d089460ffa0d54; concurrent protected depth-profile and certificate results through c3136cc8febdd1d799ed681db8f323fbbf40f245 inspected before rebinding. The [synchronized depth capacity](SYNCHRONIZED_DEPTH_CAPACITY.md) and [mixed depth capacity](MIXED_DEPTH_CAPACITY.md) notes establish exponential demand conditional on fixed mixed depth; the present cross-field constraint does not require a fixed depth. Continues [contextual acquisition tradeoff](CONTEXTUAL_ACQUISITION_TRADEOFF.md), [ordered feedback capacity](ORDERED_FEEDBACK_CAPACITY.md) and [common feedback rank](COMMON_FEEDBACK_RANK.md). Boolean functions, free affine operations, charged AND, arbitrary reuse, one output. The new demand concerns actual semantically mixed gates even if arbitrary pure local computations are granted for free. It is a growing linear lower bound, not a superlinear complexity or SAT separation claim.

## 1. A shared factorization in two fields

Split inputs into x in F2^n and y in F2^m. Classify the actual gates semantically as x-pure, y-pure, or mixed, with constants in the x-pure class as in CONTEXTUAL_ACQUISITION_TRADEOFF.md. Grant all pure outputs as local truth functions, regardless of their cost, dependencies or chronological position. Retain the s mixed gates in their original order, with operands decomposed into an x-local term, a y-local term, and a fixed affine combination of strictly prior mixed outputs. The final output has local terms A(x), B(y) and a fixed affine combination of the mixed outputs. All statements below are necessary for the original circuit and its relaxed representation; no claim that the pure functions can be cheaply precomputed.

Let alpha_j,beta_j be the binary coefficient columns on the prior mixed outputs for gate j. Let D have these 2s columns and s rows; kappa=rank D. This is the common feedback matrix of the relaxed but actual mixed history. It has strictly prior support, not a matrix chosen independently to fit each observed table. Formalizing the local operand terms uses 2s x-local bits and 2s y-local bits; their pairwise sums are the 2s independent raw operands of the common lift. Actual signatures need not be surjective or independent. The local output A+B is retained separately.

For the real sign matrix S_F(x,y)=(-1)^F(x,y), expand the phase of the formal mixed circuit into its exact Walsh expansion on the 2s raw operands. Each frequency in that expansion evaluates as a single separable sign function of x and y, because each raw operand is a sum of the two local terms. The affine local output multiplies the rows and columns by signs and does not change real rank. Consequently rank_R S_F is no larger than the number of nonzero lifted Walsh coefficients, with no requirement that their evaluated row/column functions remain independent.

We record the ordered count explicitly, using the established exact lifted recursion. A lifted frequency has active flags c+D z, where c is the affine output coefficient vector on mixed gates. A frequency survives precisely when both pair coordinates at each inactive gate vanish. Write I for the inactive set. Within one label the number of surviving frequencies is zero or 2^(2(s-|I|)-rank D_active), where D_active restricts to active gate pairs. Select a column basis of D, let p_j be the number (0,1,2) selected at pair j, and choose a kappa-coordinate row information set R for im D. Removing inactive columns retains at least kappa-sum_(j in I)p_j independent columns. Thus the count for I is at most 2^(2s-kappa) product_(j in I) 2^(p_j-2). Projection of labels on R is injective; dropping weights outside R can only enlarge this estimate. Sum over the possible projected inactive sets (all weights, not just low order). This gives at most

$$
2^{2s-\kappa}\prod_{j\in R}(1+2^{p_j-2}).
$$

Since sum_(j in R)p_j<=kappa, the same extremal product argument as ORDERED_FEEDBACK_CAPACITY.md bounds the product by (5/2)^(kappa/2): saturate the sum of p_j to kappa and replace pairs of ones by zero and two, since (3/2)^2< (5/4)*2. For an odd remainder the single factor 3/2<=sqrt(5/2). Hence

$$
\boxed{\mathrm{rank}_{\mathbb R} S_F\le 2^{2s}(5/8)^{\kappa/2}.}
$$

The rank is real algebraic rank, not sign-rank (which minimizes over arbitrary matrices with a specified sign pattern). This inequality allows arbitrary local functions and unrestricted mixed reuse; collisions only reduce rank. No use of actual Fourier frequencies on x or y is required.

## 2. Binary interaction rank on the SAME history

Fix any x0,y0 and form the centered binary table B_F(x,y)=F(x,y)+F(x,y0)+F(x0,y)+F(x0,y0). Centering kills all local additions. In the common feedback representation of the preceding section, largest-pivot echelon elimination gives a formal Boolean output on the raw local bits of total degree <=kappa+2 (COMMON_FEEDBACK_RANK.md). Briefly, choose a largest-index echelon basis of im D, make each feedback feature a quadratic in raw operands and earlier basis features, and eliminate in reverse order; substitution into a square-free polynomial increases degree by at most one per feature. Replacing raw operands by the sums of their two local bits does not increase formal degree. It follows that the mixed part of F on the 4s formal local bits has total degree <=kappa+2.

Put p=floor((kappa+2)/2). Every surviving cross monomial has nonzero degree on each side and degree <=p on at least one side. Collect monomials with x-degree <=p by their x-monomial; collect all remaining mixed monomials by their y-monomial (then y-degree <=p). Each collected term is separable over F2. Centering a separable product yields the product of centered factors and cannot increase the number of such terms. There are at most sum_(j=1)^p binom(2s,j) nonconstant formal monomials on either side (binomial zero beyond 2s). Thus

$$
\boxed{\mathrm{rank}_{\mathbb F_2}B_F\le 2\sum_{j=1}^{\lfloor(\kappa+2)/2\rfloor}\binom{2s}{j}.}
$$

This includes s=0 (rank zero, no cross terms). The same estimates apply to arbitrary subrectangles, with their own anchors, because restricting the local functions does not alter the common formal history. Both ranks are invariants of the actual indexed table, rather than a separately materialized bank of its rows. In particular if a target forces both high real sign rank and high centered binary rank, the real constraint bounds kappa above while the binary constraint bounds it below. They must be met by one common history. Reuse is retained in the triangular coefficient matrix and is not charged again for each evaluated local signature. This proves a necessary indexed-factorization condition beyond the previous binary rank-only ceiling.

## 3. Explicit single-output target forcing incompatible ranks at low budget

For k>=1 take x=(a,b), y=(c,d), with a,b,c,d independently in F2^k, and define

$$
f(a,b;c,d)=a\cdot c+b\cdot d+[a=d].
$$

The last term is the equality indicator, not a separately required output. Set N=2^k, M=N^2. The real sign matrix of this target is M by M and its rows are mutually orthogonal, each of squared norm M. Indeed, in a product of signs of two distinct rows (a,b),(a',b'), if a differs from a', the sum over c vanishes for each d. If a=a', the equality phases cancel and the sum over d vanishes because b differs from b'. Therefore real rank is M=2^(2k). With b=c=0, the binary submatrix is equality on a,d. Center at a=d=0 and remove the all-zero anchored row and column. The remaining (N-1)-square matrix is I+J over F2, where J is the all-ones matrix. Its kernel is exactly the constants (N-1 odd), so its rank is N-2. The full centered rank is at least N-2 because this is a submatrix with the same anchors. This couples full real sign rank with exponential centered binary rank in an explicit indexed family.

There is a direct upper bound of 2k-1 mixed gates in the relaxed model: each product (a_i+d_i)(b_i+c_i) supplies both dot-product terms after subtracting the two purely local products; equality needs k-1 products of affine equality bits. For k=1 the equality term is affine. Direct original evaluation uses 3k-1 products. The mixed upper construction is not claimed optimal.

Suppose s<=17k/16. The real rank condition gives

$$
2k\le2s-\lambda\kappa,\qquad \lambda=\tfrac12\log_2(8/5)>1/3,
$$

where the strict comparison follows from (8/5)^3>4. In particular s>=k and kappa<=6(s-k)<=3k/8 (strict if kappa>0). Consequently p<=3k/16+1 and 2s<=17k/8. At z=1/8, the binomial generating function gives B(2s,p)<=8^p(9/8)^(2s). Since (9/8)^11<4, section 2 bounds the binary centered rank above by

$$
2 B(2s,p)\le 2^{4+(167/176)k}.
$$

For k>=100 the exponent is strictly below k-1, contradicting N-2>2^(k-1). Therefore the minimum number of semantically mixed gates, even in the relaxation with arbitrary local truth functions free, obeys

$$
\boxed{C_{\mathrm{mixed}}(f)>\left\lfloor17k/16\right\rfloor,\qquad k\ge100.}
$$

The proof applies directly to every smaller mixed budget (padding with zero products need not increase the semantic mixed count). The elementary real rank bound alone gives only k; the preceding binary signature rank-only inequality does not exclude s=k. This is a strict joint-history improvement over these specified tests, not a claim of optimality or comparison against every known lower bound. It is a mixed-context cost result, not an improvement over all total AND lower bounds: the original target is bent on 4k bits, since summing over b and c in its full Walsh transform fixes d and a respectively, leaving a term of magnitude 2^(2k) before normalization. Other total-gate methods can already give larger floors. The point is to force additional actual mixed gates while granting all pure computation for free.

## 4. Approximation and the independent rigidity obligation

Let F be an approximant of uniform error E on the full 4k-bit cube. Let S be its real sign matrix. The squared Frobenius distance from the target sign matrix is 4E M^2. Project onto the orthogonal complement of the column space of S. Because the target sign matrix has product with its transpose M times the identity, the squared norm of its projection is M(M-rank_R S). Projection cannot increase the error norm, so

$$
\mathrm{rank}_{\mathbb R} S\ge(1-4E)M.
$$

This is a constant-error real-rank transport, independent of mixed budget. For the explicit equality-based target, however, the binary part is not constant-error stable. If E<=2^(-k-2), average over all fixed b,c slices; at least one slice on a,d incurs at most E N^2<=N/4 errors. Its target differs from equality only by local additions. Centering is multiplication by fixed binary linear row and column maps, so the rank of the centered perturbation is at most the number of changed entries. Hence the centered rank on that slice is at least 3N/4-2>N/2 for k>=4. Apply section 2 to that slice using the same formal history and independent anchors. Since E<=2^(-k-2), the real rank is >M/2 for k>=2. For s<=17k/16, section 1 therefore implies s>=k and kappa<6(s-k)+3, giving p<=3k/16+2 (using integer kappa). The same generating-function bound now gives rank <=2^(7+(167/176)k)<2^(k-1) for k>=200. This contradicts the slice demand. Thus the stated mixed-gate lower bound also holds for uniform error at most 2^(-k-2) when k>=200.

No constant-error claim for the combined bound: simply omit equality, which changes the target on fraction 2^(-k) and has k mixed gates in the relaxed model. Indeed high binary rank in the equality term is fragile. A general robust version of the cross-field test requires an independently proved lower bound on centered binary rank throughout the desired uniform Hamming ball (possibly on a target-selected family of rectangles), alongside the real sign singular-value demand. Counting produces hard tables nonconstructively as in CONTEXTUAL_ACQUISITION_TRADEOFF.md; that result does not itself certify the required pair of ranks. No such certificate at constant error is supplied here.

## 5. Capacity ceiling and successor

Both rank constraints depend on one actual D and permit reuse, but the ranks are still at most 2^min(n,m). The eliminated inequalities are vacuous as budget exclusions at sufficiently large linear s: put u=min(n,m), s=2u+2, and choose the relaxed numeric rank kappa=s-1. Then the real upper bound exceeds 2^u (lambda<1), and the binary cutoff floor((s+1)/2) is u+1, so its sum includes all nonempty subsets of a fixed u-element set; twice this count is at least 2^u for u>=1. This is a ceiling of the two aggregate rank inequalities, not a construction of a circuit. They do not track the indexed coefficients of the induced separable factors or how those factors compose in a common history. In particular there is no proof that a sum of rank demands for many rectangles represents independent original acquisition: those restrictions reuse the same features.

The next substantive target is to retain the actual indexed rank factorizations, not only their dimensions, under the shared mixed-gate expansion. Two compatible directions are to establish explicit robust binary rank rigidity for a full-real-rank target family (which would extend the present joint bound to constant error), and to derive a composition-sensitive demand on the common factor functions across overlapping rectangles that cannot be paid by simply increasing a scalar rank. The latter must survive the equality revelation and universal bank saturation counterexamples. The present result is an explicit indexed necessity theorem, but remains at linear scale. No superlinear explicit mixed-gate theorem, SAT separation, independent adjudication or certification.

## 6. Exact finite evidence

Run python3 research/SCC-001/cross_field_capacity_replay.py (standard library, seeds 202612067..202612069). Tests 384 actual interleaved semantic histories, 1,211 mixed gates, 63 late pure gates, 20,307 nonzero lifted terms, 21,600 full point reconstructions; exact rational real rank and binary elimination on full tables and selected subrectangles, 295 strict sign capacities and 288 nonzero centered ranks. Explicit family k=1..5: 3,142 row-pair orthogonality checks, five exact centered equality ranks, 6,368 direct mixed construction point checks. 901 exact rational exclusions for k=100..1000 and 801 small-error budget exclusions for k=200..1000. General proofs are symbolic, not based on finite enumeration. Additional 18 exact perturbed sign-rank and 504 slice binary-rank transport checks. PASS capture 56f5414492794358ab09e4a4363728e5; SHA-256 2164f3131bc61f3b92fd8e55f59cff51f066d7356e9f2b54b894fb0068946e31. A missing parity helper in the added error test was corrected before the complete replay. This is author-side regression, not independent verification. One oversized write rejected before execution, recovered with split writes.

Boundary: SHARED_CROSS_FIELD_INDEXED_RANK_CAPACITY__EXPLICIT_LINEAR_MIXED_GATE_DEMAND__SMALL_ERROR_TRANSFER__CONSTANT_ERROR_BINARY_RIGIDITY_AND_COMPOSITIONAL_ACQUISITION_OPEN.
