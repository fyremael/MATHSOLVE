# SCC-001: ordered feedback capacity and inactive-coordinate cost

Status: author-derived exploratory mathematics and finite regression, not independent adjudication, Lean certification or novelty claim. Continues COMMON_FEEDBACK_RANK.md (#1389, protected 771da84d9b5392ab75e03fbb6b6e327dc792c7db), at protected base 3d989e475c3b248ef9bc0f0f8f5a5f854901310d. Boolean circuits with free affine operations, unrestricted AND reuse, one output. We retain the ordered row and column profiles of the SAME triangular flag matrix.

## 1. Two ordered profiles

Use the established notation: D has t rows and 2t columns, columns at pair j supported on rows strictly before j; U=im D, k=rank D. Write E_j=span(e_1,...,e_j), k_j=dim(U intersect E_j), k_0=0. Each increment is zero or one. The row information set R={j:k_j-k_(j-1)=1} has k coordinates and restriction to R is injective on U: choose the largest-index echelon basis used in #1389, whose pivot indices are precisely R. This profile records where eventual feedback combinations can be supported, not when they are actually used.

Let a_j be rank of the first 2j columns of D, a_0=0. Choose a column basis by processing gate pairs in increasing order, retaining a column whenever it increases the span. Write p_j=a_j-a_(j-1) in {0,1,2}. These are the numbers of selected columns in each pair; sum p_j=k. The first 2j columns belong to U intersect E_(j-1), so
    a_j <= k_(j-1).
Every prefix of j gates, with any affine output formed from that prefix, has Boolean degree <=a_j+2 by the predecessor feedback-degree theorem applied to its actual truncated D. Thus the column profile concerns feedback already used, the row profile concerns its available support, and triangularity constrains both. One can instead use any column basis (including a suffix-greedy one); the spectral estimate below holds for every choice and can be minimized over them without changing soundness.

## 2. Weighted inactive-label capacity

Let b be a lifted frequency, a(b)=c+Db its flag vector, and I its set of inactive gates. In the exact common spectral recursion, any nonzero lifted coefficient with these flags requires b's two coordinates at each j in I to be zero, and its scaled magnitude is 2^|I| in units of 2^(-t). For a fixed label, the number of surviving points is either zero or exactly 2^(2(t-|I|)-rank D_active), where D_active restricts D to columns of active pairs. This is the number of solutions of a linear system on the active coordinates, not a count of possible independent packets.

Deleting inactive pairs removes at most sum_(j in I) p_j columns of the chosen basis. The remaining basis columns are independent, so rank D_active >= k-sum_(j in I) p_j. Consequently the number of surviving points for this label is at most
    2^(2t-k) product_(j in I) 2^(-(2-p_j)).
For each s>=0, define the polynomial
    P_R,p(X)=product_(j in R) (1+w_j X),  w_j=2^(p_j-2),
and C_R,p(s)=sum of its coefficients of degrees <=s. The inactive subsets of R distinguish all labels in c+U, since projection on R is injective. A label with |I|<=s has |I intersect R|<=s. Dropping the weights for I outside R can only increase the bound (all weights <=1). Summing over the possible distinct projected inactive sets gives
    # {b : surviving, |I|<=s} <= 2^(2t-k) C_R,p(s).       (A)

Let M be the common frequency projection to the r-dimensional input dual, with arbitrary rank, and include the affine output shift. A nonzero bit s of Z=2^t W_F(a) must have at least one surviving lifted summand with |I|<=s; all others are multiples of 2^(s+1) even with negative signs. Hence
    rho_s <= min(1, 2^(2t-r-k) C_R,p(s)).                 (B)
This is sound under fibre collisions, Gauss cancellations and rank-deficient M. It uses the common triangular equations and the inactive-coordinate constraints together. It does not assume the image of each label is disjoint. It refines the preceding binomial bound because w_j<=1. The count depends on the alignment of the two ordered profiles, not solely on k. It can be evaluated by multiplying k linear polynomials truncated to degree s, using O(k min(k,s)) rational arithmetic operations. The exact label-weight sum before dropping non-R weights is also a valid (potentially exponential) refinement.

Example: t=4, k=2. With independent feedback columns e_1 in pair 2 and e_2 in pair 3, R={1,2}, p=(0,1,1,0), C(1)=1+1/4+1/2=7/4. With columns e_1 in pair 2 and e_3 in pair 4, R={1,3}, p=(0,1,0,1), C(1)=1+1/4+1/4=3/2. The rank-only bound is 3 in both cases. These are distinct genuine triangular matrices, not arbitrary profiles. The profiles are implementation-dependent; changing gate ordering can change the estimate. Existence of a small bound for one implementation does not exclude all implementations of the target.

## 3. Eliminate the unknown profiles without losing the improvement

For 0<x<=1, C_R,p(s)<=x^(-s) P_R,p(x), since each term of degree <=s is multiplied by x^j>=x^s. The product depends on the distribution of p_j on R. Because sum_(j in R)p_j<=k, the number of p_j=2 cannot exceed the number of p_j=0. Replacing two p_j=1 factors by p=0,2 increases the product:
    (1+x/4)(1+x)-(1+x/2)^2=x/4>=0.
Increasing any remaining p_j from zero to one or two (within the available total k) also increases the product. Thus a uniform upper bound is
    P_R,p(x) <= ((1+x/4)(1+x))^(floor(k/2)) (1+x/2)^(k mod 2).
The bound follows by saturating the sum to k and repeatedly replacing pairs of ones; it is a relaxation of the actual ordered profiles, not a claim every extremal distribution is attainable. Since (1+x/2)<=sqrt((1+x/4)(1+x)), the looser but simpler bound is [sqrt((1+x/4)(1+x))]^k. Put b(x)=sqrt((1+x/4)(1+x))/2, which is strictly below one for 0<x<=1. Combining (B) with the independent degree demand d>=2 (k>=d-2 from #1389) gives the target-only inequality
    rho_s <= min(1, 2^(2t-r) x^(-s) b(x)^(d-2)).          (C)
Here d is a certified lower bound on the degree of the ideal circuit's output, not its gate count. For exact computation use the target's degree. The elimination preserves a strict gain over the unweighted Chernoff bound (1+x)/2 whenever d>2. It does not require a target-intrinsic estimate of any particular ordered profile.

At x=1/2, b(x)=sqrt(27)/8. For the balanced family of #1389, r=2m+2, gamma=m+1, t=gamma+s, odd-mask density >=1/2 and degree >=m+1. Equation (C) implies
    1/2 <= 8^s (sqrt(27)/8)^(m-1).
Let s=floor(m/5), m=5a+b with 0<=b<=4. Squaring the right side gives at most (64/27)*(27^5/64^4)^a. The ratio is less than one, and at a=16 the strict rational inequality 256*27^(5*16) < 27*64^(4*16) holds (checked in replay). Thus for m>=80 the bound contradicts the target density. Padding smaller circuits by zero products preserves the target; therefore
    C_times(f_m) >= m+2+floor(m/5), m>=80.
All ingredients are self-contained using the exact MOD3 degree and odd-mask calculation in #1389/#1357. This strengthens the 1/6 linear additive gain, not the asymptotic order. The constant is not claimed optimal. No external approximation theorem is required.

## 4. Loss-tolerant target demand and scope

For target f of granularity gamma and odd density rho, an ideal t-gate circuit differing on a fraction <=E of inputs (including the #1385 lossy transport model) has at least rho-4E*2^(2t-r) density in bit s=t-gamma, provided s>=0. If the target has certified distance D_(d-1)(f)>E from binary polynomials of degree <=d-1, then the ideal circuit must have degree >=d. Equation (C) now forces
    rho <= 4E*2^(2t-r) + 2^(2t-r) x^(-s) b(x)^(d-2).
Equivalently, for every d>=2 and 0<x<=1 the actual uniform error must satisfy
    E >= min(D_(d-1)(f), max(0, rho*2^(r-2t)-x^(-s)b(x)^(d-2))/4).
Indeed if E>=D_(d-1) the first alternative holds, otherwise the inequality follows from the degree demand. D_(d-1) is an independent polynomial approximation distance, not circuit minimization. This is a one-sided robust certificate even when the exact target degree is destroyed by a few input errors. The refined inactive-coordinate accounting improves its spectral term, but error transport still has the exponential dependence on slack identified in #1387. The exact MOD3 exclusion in section 3 uses E=0, not an assertion of constant-error robustness.

## 5. Exact finite replay

Run python3 research/SCC-001/ordered_feedback_capacity_replay.py (seed 120226). Checks 120 actual triangular histories with one through six gates, 420 prefix degree tests, 340 projected circuits including dependent operand maps, 1,724 label checks and 5,820 weighted capacity comparisons. Both forward and reverse greedy column bases are exercised. Of the lifted profile comparisons, 580 are strict improvements over the unweighted rank-only bound. Two explicit same-rank profile calibrations distinguish 7/4 from 3/2 at slack one. Checks 17,346 exact extremal-product inequalities across all distributions with k<=8 and sum p<=k, for x=1/4,1/2,1, and 921 exact rational exclusions for m=80,...,1000, including the base of the general geometric bound. Initial capture fe4b6cfcf1fb47f19d555882bab88f82, all passed. The robust consequence is a derivation from the predecessor transport inequality, not a new empirical error-tolerance estimate. Finite author-side evidence, not independent attestation or proof by enumeration.

## 6. Limitations and successor

These inequalities exploit the common rank profile and the cost of eliminating coordinates when flags are inactive. They are stronger than the predecessor unweighted bound and give an explicit improved exact linear coefficient. They do not establish a superlinear gate lower bound: even the refined bound becomes vacuous for sufficiently large budgets relative to r. The profile a_j is actual prefix use, while k_j is defined using the full circuit; neither is directly an observable of the target. The next substantive issue is to relate intermediate feedback utilization to independent target invariants, for example simultaneous derivative restrictions or joint high-degree coefficient demand, so that rank cannot be acquired in an arbitrary order at negligible cost. One should not infer any conservation law beyond the stated counts and degree bounds. No independent adjudication, Lean certification, efficient generic target evaluation, novelty assessment or unrestricted SAT lower bound.

Boundary: ORDERED_ROW_COLUMN_FEEDBACK_PROFILE__INACTIVE_COORDINATE_WEIGHTED_CAPACITY__ONE_FIFTH_LINEAR_ADDITIVE_GAIN__TARGET_INTRINSIC_PREFIX_DEMAND_OPEN.
