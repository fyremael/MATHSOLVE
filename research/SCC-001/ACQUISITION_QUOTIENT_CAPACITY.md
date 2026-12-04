# SCC-001: acquisition quotient obstruction and two-sided supported-factor capacity

Status: author-derived exploratory mathematics and exact finite regression, not independent adjudication, Lean certification, or novelty assessment. Continues [complementary correction capacity](COMPLEMENTARY_CORRECTION_CAPACITY.md), [Boolean multiplier capacity](BOOLEAN_MULTIPLIER_CAPACITY.md), and [ideal measurement transfer](IDEAL_MEASUREMENT_TRANSFER.md). Exact research base 5b12582fbb3735798380a019d63847a66107173b. Boolean functions, free affine operations, charged ANDs, unrestricted reuse. The question is whether a quotient of individually dischargeable corrections can support target-intrinsic indispensable acquisition.

## 1. Exact fixed-mask quotient and its universal collapse

Let B be the Boolean function algebra on the finite input cube, q=1+f, C=qB, and K_m={w in C:mw=0} for a Boolean continuation multiplier m. Every ideal of B is a support ideal: it is spanned by the point indicators it contains, since multiplying by a point indicator extracts that component of any element. In particular K_m consists of functions supported on the intersection of the supports of q and 1+m.

For any finite family M of masks, put m_M=1+product_(m in M)(1+m), the indicator of their union of supports (zero for the empty family). The common kernel K_M=intersection_(m in M) K_m is (1+m_M)C. The map pi_M:w->m_M w has image m_M C and kernel K_M; C/K_M is naturally isomorphic to m_M C. Equivalently the simultaneous observation w->(mw)_(m in M) has the same kernel. Thus observations distinguish exactly those corrections supported on points seen by at least one mask. This is an exact quotient, not a count of distinct products or syntactic obligations.

For a nonconstant affine coordinate z, both z and 1+z are available at no nonlinear acquisition cost, and

$$
K_z\oplus K_{1+z}=C,
\qquad K_z\cap K_{1+z}=0.
$$

Indeed w=zw+(1+z)w, and the components have disjoint supports. Any linear quotient which kills every correction individually annihilable by some admissible affine mask must kill all of C. Conversely the common kernel for a family containing these two masks is zero, so quotienting only universally invisible corrections over all available affine continuations is just the identity. This does not exclude other equivalence relations on histories, target-specific families of actual continuations, or nonlinear acquisition measures. It rules out the naive continuation-independent annihilator quotient, even without allowing the zero mask or the constant-one mask.

## 2. Acquisition versus changing visibility

Write V_j for the span of the affine inputs and first j actual gate outputs, U_j=V_j intersect C. Then U_j is nested and its dimension grows by at most one per charged gate, because V_j grows by at most one. For any FIXED family M the observed rank r_M(U)=dim pi_M(U)=dim U-dim(U intersect K_M) is monotone along this history and increases by at most one per gate. Summing these increments charges independent acquired directions only once. No target lower bound beyond this rank law follows automatically: for a single output f, membership f in V_t does not require a large specified subspace of C to be available. Even adding 1 to f only forces q itself. The fixed-mask dimension law is a capacity statement, not yet the required demand estimate.

If the family increases from M to M' and U to U' in one gate, the exact rank identity is

$$
r_{M'}(U')-r_M(U)=\dim(U\cap K_M)-\dim(U\cap K_{M'})+r_{M'}(U')-r_{M'}(U).
$$

The last difference is zero or one (actual acquisition under fixed new observation); the first two terms measure revelation of existing directions. They are nonnegative and need not be bounded by any constant independent of the input dimension. This is not a loss of information under an increasing family; it is a change of what the rank counts.

For an actual preterminal fixture, take the pure disjoint-volume f with d>=3, b>=2d and independent spectators z,y_1,...,y_N,v,u. Acquire z times each block monomial by chains of d products, and form w=qz by free XOR, then W_i=w y_i by N products as in the predecessor. All nonlinear gate outputs vanish on z=0. Thus for every U=V intersect C, restriction to z=0 is affine and satisfies f times that restriction equals zero. Multiplication by f is injective on affine functions on the z=0 cube by exterior injectivity below d, so the restriction is zero. The entire U is invisible for the initial family M={1+z}. Acquire the new mask m=zv in one gate, genuinely independent of all prior features (the monomial zv is absent). For M'=M union {m}, the N old W_i become independent visible directions, since mW_i=q z v y_i are independent (set all block coordinates zero). Thus the revelation term alone is at least N. The gate does not compute N images or charge N acquisitions; it exposes the capacity of a common mask. The new mask can actually be used at the next gate, e.g. (u+sum_i W_i)m; this output includes the new monomial uzv. All nonlinear outputs still vanish on z=0, so f remains outside the affine span. This gives a genuine preterminal visibility jump, not merely a change in a formal rank after the target has been computed. If one instead starts with all affine masks, the fixed family already has trivial common kernel. There is no universal bounded-increment law for this adaptive rank alone.

## 3. Stronger local obstruction from supported products

We now give positive target demand independent of the quotient failure. Use f of degree d>=4 with top exterior symbol the sum of b>=2d disjoint d-block volumes, permitting arbitrary lower terms and spectators. For p=f or p=1+f, multiplication by p raises the degree of each nonzero polynomial of degree <d by exactly d. Every p-supported polynomial of degree <b divides by p with degree drop d, uniquely if its degree is <2d. These are the proved homology consequences in BOOLEAN_MULTIPLIER_CAPACITY.md. Use degree minus infinity for zero.

**Two-sided supported-factor lemma.** Let polynomials a,b0 have degree bounds A,B respectively with 0<=A,B<d and 2A+2B+max(A,B)<4d. If a b0 is supported on either fibre p, then a b0=0. To prove this, suppose a b0 is nonzero. Supported division gives a b0=p r, with nonzero r, deg r<=A+B-d<d. In particular A+B>=d. Choose nonzero w of minimum degree e among all Boolean polynomials supported on r (wr=w), so e<=deg r. For either operand h=a or h=b0, the identity p w(1+h)=0 follows from p w=p w a b0 and Boolean absorption. Then w(1+h) is supported on 1+p, and degree <=e+deg h<2d<=b. Divide by 1+p:

$$
w(1+h)=(1+p)B_h,\qquad \deg B_h\le e+\deg h-d<e.
$$

Since the left side is supported on w, we have (1+p)(1+w)B_h=0. If B_h is nonzero, deg((1+w)B_h)<=2e+deg h-d<=2A+2B+max(A,B)-3d<d. Injectivity forces (1+w)B_h=0, so B_h is supported on w and hence on r. Its strictly smaller degree contradicts minimality. Therefore B_h=0 for each operand, giving wa=w=wb0. Hence w a b0=w, but w a b0=p w. This is impossible because deg(pw)=d+e>e. The argument uses the same minimum-support witness for both operands and exact Boolean absorption, not an exterior product approximation. The numerical condition is sufficient, not proved sharp.

## 4. Application to an actual first high-degree gate

Let c>=1 be integral with 5c+3<4d. For d>=4 this ensures c+1<d. Suppose u,v have degree <=c, g=uv, and deg(fg)<=d+c+1. If 2c<d, degree >=d for g is already impossible. Otherwise, assuming deg g>=d, the normal-form theorem gives g=fr+s, with r nonzero, deg r<=2c-d and deg s<=c+1. Absorption gives s(1+u)=fr(1+u); thus s(1+u) is supported on f. Apply the supported-factor lemma with A=c+1,B=c: its hypothesis is exactly 5c+3<4d. The same argument applies to s(1+v). Consequently both products vanish and fr(1+u)=fr(1+v)=0.

Choose a nonzero minimum-degree w supported on r, with e=deg w<=2c-d<d. Since f w(1+u)=0, complementary division gives w(1+u)=(1+f)D_u with deg D_u<=e+c-d<e; the degree of the dividend is <=e+c<2d<=b. The product (1+f)D_u is supported on w, so (1+f)(1+w)D_u=0. If D_u is nonzero, the degree of (1+w)D_u is <=2e+c-d<=5c-3d<d. Injectivity implies D_u is supported on w, contradicting its smaller degree by minimality. Hence w(1+u)=0, and similarly w(1+v)=0. It follows that wuv=w. But wuv=wg=fw+ws, so (1+f)w=ws. The left side has degree exactly d+e, whereas the right side has degree <=c+1+e<d+e. Contradiction. Notice that we first eliminate a product supported on f, rather than bounding the degree of the product of two reduced operands as in the previous seven-quarters proof. All overlaps are retained in the Boolean ring.

In an actual circuit let kappa be the common feedback rank and c=kappa+3-d>=1. The joint partition moment inequalities give deg(fh_i)<=d+c and deg(fg_j)<=d+c+1 for every feedback feature and gate. The exterior injectivity below d implies that every h_i has degree <=c or >=d. In the largest-pivot ordering, before and through the pivot of the first high-degree feedback feature, all gate operands are affine combinations of inputs and strictly earlier, low-degree features, and hence have degree <=c. The preceding gate obstruction then forbids degree >=d in every such gate, also forbidding it in their affine combination h_i. If no high feedback exists, the same obstruction forbids all high gates, so the final affine combination cannot have degree d. Therefore

$$
\boxed{\kappa\ge d-3+\left\lceil\frac{4d-3}{5}\right\rceil}\qquad(d\ge4,\ b\ge2d).
$$

The asymptotic coefficient increases from 7/4 to 9/5, an additive improvement growing as d/20, and the bound is never weaker on this range. This is a target-intrinsic necessary rank inequality, not a superlinear resource lower bound. In particular, this argument is not proof that the requisite rank directions are independent modulo every future continuation. The quotient theorem of sections 1 and 2 explains why that naive inference would be invalid.

## 5. Exact spectral exclusions and evidence

Use the bent targets x dot y + sum_i v_i(y) on 2m bits with m>=bd, b=2d, and the ordered spectral thresholds K_ord(s) from PREFIX_FIBRE_ANNIHILATOR.md. At gate budget m+s the feedback rank is <=K_ord(s). At d=14,b=28,m>=392,s=5 the previous demand 21 is compatible with K_ord(5)=21, while the new demand 22 is not, giving C_times>=m+6. Likewise (d,s)=(19,7),(22,8),(30,11) yield new ranks 31,36,51 against ceilings 30,35,49, respectively, where the previous ranks were compatible. The exact rational threshold computation finds four separating pairs in 4<=d<80,1<=s<=12. Padding smaller circuits by zero products excludes them too. Direct construction costs <=2m, so these are improvements relative to the previous tests, not claims of a superlinear or universally optimal bound. No robustness threshold for this exact argument is asserted.

Run python3 research/SCC-001/acquisition_quotient_replay.py, standard library, seeds 202612044..202612046. Exact finite truth-space quotient checks: 150 splits, 1,200 decompositions, 150 rank transport identities including explicit common-kernel and simultaneous-observation rank checks. Sparse ANF actual preterminal histories: 20 fixtures, 240 independent directions revealed by one common mask; strict affine-span nonmembership of f and strict acquisition of the mask and its subsequent output verified. Two-sided factor checks: 9,570 actual products, all nonzero, including 2,424 high-degree supported-product rejections; 416 exact supported quotient recoveries. Gate checks: 5,784 actual products, 1,081 high-degree rejections, 284 in the newly covered degree range. Twelve exact spectral thresholds and four separating parameter pairs. PASS capture c7987b562e2c47ee82635439cf9eb3e9; SHA-256 05c440e17f054c91b7d8833f87f75e7934ff5db81fdd7b6254247f210d3645f9. Finite regression is not a proof by enumeration or independent adjudication. General results use the displayed symbolic identities.

## 6. Remaining necessary acquisition problem

There is an exact fixed-observation rank capacity and an exact separation of acquisition from revelation under changing observations. Quotienting every individually dischargeable correction collapses the entire correction module, whereas taking all admissible affine observations gives the identity. An adaptive visibility rank can jump arbitrarily in one gate without acquiring the revealed directions anew. Thus neither universal discharge equivalence nor uncorrected adaptive visibility rank is the desired cumulative law. The supported-factor lemma nevertheless strengthens a target-only acquisition obstruction (first high-degree feature) without counting discharged directions. Its cutoff 5c+3<4d is sufficient, not asserted optimal; the argument still has a linear degree ceiling.

The next mathematical obligation is a continuation-sensitive law that transports already acquired directions across changes of observation without charging revelation again, and has an independently provable demand specifically for target completion. Candidate: use a fixed target-conditioned family of joint continuation tests on a common history, together with the exact acquisition/revelation decomposition; impose simultaneous compatibility of those tests rather than count independent raw correction directions. It must be shown that successful histories force a nontrivial lower bound on the charged acquisition part, not merely that the rank of a supplied history is computable. No unrestricted SAT separation, efficient general evaluator, superlinear bound, novelty assessment, Lean certification or independent adjudication.

Boundary: UNIVERSAL_DISCHARGE_QUOTIENT_COLLAPSE__EXACT_ACQUISITION_REVELATION_TRANSPORT__PRETERMINAL_VISIBILITY_JUMP__TWO_SIDED_SUPPORTED_FACTOR_EXCLUSION__NINE_FIFTHS_FEEDBACK_BOUND__TARGET_CONDITIONED_ACQUISITION_DEMAND_OPEN.
