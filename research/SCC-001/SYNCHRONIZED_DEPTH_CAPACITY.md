# SCC-001: depth-profile capacity of synchronized continuation factorizations

Status: author-derived mathematics and exact finite regression, not independent adjudication, Lean certification or novelty assessment. Base 0963a831ce97acb24e0ec23d23d089460ffa0d54. Continues CONTEXTUAL_ACQUISITION_TRADEOFF.md, SELECTOR_ACQUISITION_TRANSPORT.md and JOINT_INTERPOLATION_CAPACITY.md. Free affine operations, charged binary AND, arbitrary reuse subject to an explicit mixed-depth bound. All results concern one indexed Boolean output.

## 1. Actual mixed history and weighted signature filtration

As in CONTEXTUAL_ACQUISITION_TRADEOFF, split inputs into x and y. Classify actual gate outputs semantically as x-pure, y-pure or mixed, with constants assigned to x-pure. Grant every pure function for free (even if obtained late); this is a relaxation for a necessary condition, not a claim about the cost of local preprocessing. Each mixed gate has operands of the form

    a(x)+b(y)+sum_(j<i) alpha_j g_j(x,y),

with fixed binary coefficients. The other operand has its own two local functions and mask. Define mixed depth d_i=1+max d_j over earlier mixed outputs with nonzero coefficient in either operand (empty max=0). This is the depth in the actual mixed dependency DAG after semantic pure functions are granted; pure gates that depend on mixed ones are not being declared freely movable in the original circuit. The relaxation explicitly supplies their local functions. Let s_i count mixed gates at depth i, s=sum s_i, and h=max d_i. A circuit with no mixed gates has output A(x)+B(y), hence centered rank zero.

Replace each of the two x-local operand functions and two y-local operand functions per mixed gate by formal Boolean coordinates; retain all actual masks on earlier mixed outputs. Give each coordinate introduced at depth i weight 2^(i-1), and constants weight zero. Inductively the formal polynomial for a depth-i gate has weighted degree <=2^i: each operand has degree <=2^(i-1), and multiplication adds weights before Boolean reduction (which only lowers weights). Free affine output combines mixed polynomials of weighted degree <=2^h, plus a separate local A(x)+B(y). This is a common polynomial on the formal signature coordinates, not separately chosen response polynomials. The actual local maps need not be independent or surjective. All identities hold after their simultaneous substitution.

## 2. Joint centered rank from a balanced degree cut

For fixed anchors x0,y0 define the binary centered table

    C_F(x,y)=F(x,y)+F(x,y0)+F(x0,y)+F(x0,y0).

Its rank r(F) is independent of the anchors: it is the rank of the bilinear pairing of the truth matrix restricted on each side to the even-sum coefficient space, since e_x+e_x0 span that space. Centering kills all purely local terms. A separated monomial u(x)v(y) becomes (u(x)+u(x0))(v(y)+v(y0)). Let

    P_s(q)=sum_(j<=q) [z^j] prod_(i=1)^h (1+z^(2^(i-1)))^(2s_i)

for nonnegative integer q. This bounds the number of formal monomials of weight <=q on EITHER side, including 1.

Fix any integer q with 0<=q<2^h. Every mixed monomial of the output either has x-weight <=q, or y-weight <=2^h-q-1. Group the first class by its x-monomial and the second by its y-monomial. Each group is a single separated product after summation over the opposite side; centering preserves this property. The constant monomials contribute nothing after centering. Hence

    r(F) <= P_s(q)+P_s(2^h-q-1)-2.                 (1)

All groups come from ONE formal expansion of the actual circuit; no independent choices of factors per selector are allowed. The rank inequality is invariant under separate permutations of x and y and additions of local functions. The balanced cut k=2^(h-1), q=k gives

    r(F) <= P_s(k)+P_s(k-1)-2
          <= B(2s,k)+B(2s,k-1)-2,               (2)

where B(D,k)=sum_(j=0)^min(D,k) binom(D,j). The full weighted profile matters: at h=2 the bound is binom(2s_1,2)+4s_1+2s_2. In particular adding late gates increases this upper bound only linearly, unlike adding early ones.

This is a target-derived necessary capacity on the actual synchronized mixed history, independent of local computation cost. It is not a rank invariant with a uniform unit drop per gate: the weighted monomial count depends on prior structure and allowed depth.

## 3. Exact depth-one characterization

When h=1, (1) with q=1 gives r(F)<=2s. Conversely write the centered table as a sum of r separated binary rank-one products a_j(x)b_j(y), by matrix rank factorization. Two terms can be acquired by one AND of

    (a_1(x)+b_2(y)) (a_2(x)+b_1(y)),

subtracting (in F2 adding) the purely local products a_1 a_2 and b_1 b_2 by free local computation. For an unpaired term use one separated AND. The local additions recover the original F from its centered table. All such gates have mixed depth one and local functions may be precomputed by arbitrary finite local circuits. Thus the minimum number of mixed ANDs with depth <=1, in the model granting local functions for free, is exactly

    ceil(r(F)/2).                               (3)

For r=0 no mixed gates are needed. This is a universal factorization theorem for the stated restricted model, not an assertion that ordinary total AND cost equals (3). Both sides use a common set of local features with one fixed gate expression for all contexts.

## 4. Explicit exponential depth-width separation, tight in exponent

Take E_n(x,y)=[x=y] on two n-bit blocks, n>=2. Its truth matrix is the N-by-N identity, N=2^n. The centered submatrix on nonanchor points (choose equal anchors) is I_(N-1)+J_(N-1), of rank N-2: the kernel consists exactly of the constant vector, since N-1 is odd. Therefore every actual circuit of mixed depth <=h (h>=1) with s mixed ANDs satisfies

    B(2s,k)+B(2s,k-1)>=2^n, k=2^(h-1).          (4)

Use depth h even if the actual depth is smaller; its profile can be padded with zero layers. At h=1 the optimum is 2^(n-1)-1 by (3), not merely a materialization cost. In general when k<=n, (4) implies 2s>=n-1; this implies k<=2s (if k=n then n is an even power of two and 2s is even). From B(D,k)<=(eD/k)^k for k<=D (binomial generating function at k/D), we obtain

    s >= (k/(2e)) 2^((n-1)/k).                  (5)

This is an exponential lower bound for fixed mixed depth, even with unlimited local computation, free affine operations and arbitrary reuse of actual mixed outputs subject to that depth.

A matching-scale construction partitions the n bits into k nonempty blocks of sizes b_i differing by at most one. Each block equality has depth-one optimum 2^(b_i-1)-1 (for b_i=1 it is affine). Compute these flags in parallel using (3), then combine all k by a balanced binary AND tree of log2(k) layers. The number of mixed ANDs is

    sum_i 2^(b_i-1)-1 <= k 2^(ceil(n/k)-1)-1.    (6)

The total mixed depth is <=h. The lower and upper bounds differ by a universal constant factor (e.g. 4e), and have the same exponential scale in n/k. The construction uses local computation that is uncharged here; no claim of matching ordinary gate size. At h=1 (3) is exact. With h>=ceil(log2 n), the direct balanced product of n affine equality bits has n-1 mixed ANDs. The fixed-depth separation does not extend to arbitrary depth.

A different consequence of (4), using B(2s,k)<=(2s+1)^k (encode each subset of size <=k by an ordered list padded to k positions), is

    n-1 <= 2^(h-1) log2(2s+1).

Thus polynomial mixed gate count forces h>=log2(n)-log2(log2 n)-O(1). This remains true with arbitrarily expensive local preprocessing. It identifies an independently necessary hierarchy of synchronized interactions, not a claim that the 2^n residuals are separately acquired.

## 5. Robustness boundary

The predecessor CONTEXTUAL_ACQUISITION_TRADEOFF proves that if an approximate equality table has M correct diagonal ones and at most H off-diagonal ones, its binary rank is >=ceil(M^2/(M+2H)) for M>0. Centering subtracts at most two rank-one matrices, so r(F)>=max(0,ceil(M^2/(M+2H))-2). Combining with (1) gives the same fixed-depth exponential scale for M>=cN and H<=CN (fixed c>0,C>=0), with the corresponding constants. These are class-sensitive error assumptions, not uniform pair-cube constant error: the zero function has error 1/N. No claim of uniform-error exponential equality hardness.

The unrestricted model can increase mixed depth and reuse interactions. This tranche is a depth-profile tradeoff in the original history after pure-function relaxation, not an unrestricted superlinear gate lower bound, an ordinary SAT lower bound, or a proof of P versus NP. Next: find a target-conditioned obligation across different depth cuts that cannot be satisfied merely by increasing depth or rearranging a cheap interaction tree. The precise obstacle is now visible: rank demand at a fixed cut can be exponentially large, but increasing the depth allows its capacity to grow multiplicatively.

## 6. Exact finite evidence and arithmetic examples

Run PYTHONDONTWRITEBYTECODE=1 python3 -u research/SCC-001/synchronized_depth_replay.py from repo root. Seeds 202612067..202612068. Final PASS: 192 actual histories (960 charged gates, 786 semantically mixed, 114 pure gates after mixed ones); 900 common formal output reconstructions, 2780 simultaneous grouped degree cuts, 490 strictly stronger weighted-profile bounds than the unweighted bound. The regression independently groups the terms of each reconstructed actual polynomial and checks centered matrix equality and the rank bound. Depth-one construction: 66064 truth tables (all 2-by-2 and 4-by-4, seeded rectangular/larger), 20 balanced equality constructions up to n=8, and 56 exact integer depth-width thresholds up to n=1024. Final capture a39877d6a1854686bbd30c110d49f650; script SHA-256 d1f2228565019bc40c4fe666f8571527efe059f8e929600fd819b3fe9f3595e0. Initial combined document write exceeded the service limit and was split. Initial expanded symbolic control timed out twice; the bounded finite test cohort (five rather than seven gates, twelve rather than twenty-four trials per split) completed. Final full suite took 7.420 seconds; no claim about scaling of symbolic expansion. The tests are author-side finite regressions, not the proof or independent attestation.

For n=128, exact integer lower thresholds from (4) and balanced construction upper bounds from (6):

| h | Lower | Upper |
|---|---:|---:|
| 1 | 170141183460469231731687303715884105727 | same |
| 2 | 13043817825332782212 | 18446744073709551615 |
| 3 | 4753162652 | 8589934591 |
| 4 | 123351 | 262143 |
| 5 | 874 | 2047 |
| 6 | 110 | 255 |
| 7 | 64 | 127 |

These are mixed gate bounds with local functions free, not total ordinary circuit size or a timing comparison. No claim of exact optimum beyond depth one. The general theorem follows from the simultaneous polynomial factorization and rank proof, not these examples.

Boundary: COMMON_WEIGHTED_SIGNATURE_FILTRATION__EXACT_DEPTH_ONE_FACTORIZATION__EXPONENTIAL_FIXED_MIXED_DEPTH_DEMAND__MATCHING_SCALE_BALANCED_CONSTRUCTION__UNRESTRICTED_CUMULATIVE_DEMAND_OPEN.
