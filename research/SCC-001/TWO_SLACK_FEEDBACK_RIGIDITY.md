# SCC-001: weighted flag incidence and two-slack bent feedback rigidity

Status: author-derived analytic results and exact regression; not independent mathematical adjudication, certification or novelty assessment. Protected base 96364da46b2c9daa960104ef9e507b903176c1cc. Successor to SWITCHED_BENT_NINE_GATE_EXCLUSION and COMMON_GAUGE_RESIDUE. One output, free affine operations, arbitrary binary AND reuse. We improve the general bent feedback rank bound, prove rank at most six at two slack, and reduce the two-block switched-bent upper bound to sixteen. Ten-gate feasibility remains open.

## 1. One shared row and column information set

For a bent function on n=2m bits, let t=m+s be the charged budget with s>=1. Use the exact raw spectral lift of SPECTRAL_STRATA: E=F2^(2t), strictly triangular feedback map D, rank kappa, raw frequency projection M, common quadratic sign Q, and inactive flag I=1+c+D b. The projected spectrum at scale 2^t is everywhere +/-2^s. M is surjective by full support, after removing the affine output shift. Write U=ker D, k=dim(U intersect ker M) and N=2^(2t-kappa). A flag I defines a raw affine stratum P_I by its flag equations and both zero coordinates at each inactive pair; its projected signed contribution has scale 2^|I|. Only |I|<=s affects the target residue mod 2^(s+1).

Choose an information set J of kappa independent ROW indices of D. The affine flags are determined uniquely by their restriction to J. Choose a coordinate information set C of kappa independent COLUMN indices of D: restriction of row(D) to these raw coordinates is injective. Let p_j in {0,1,2} be the number of C coordinates in raw pair j. Then sum_j p_j=kappa. For an inactive set I, let W_I be the coordinate-row subspace supported on its raw pairs. Write d_I=dim(row(D) intersect W_I). Its restriction to C is injective and supported on C within the pairs I; hence d_I<=sum_(j in I) p_j. Restricting the zero-coordinate equations to U has rank 2|I|-d_I. Thus P_I is empty or has cardinality
    |P_I| = N 2^(-2|I|+d_I).
Its projected support, even before any signed Gauss cancellation, has at most min(|P_I|,N 2^-k) points. This incorporates the actual coordinate constraints, not just the number of flags. Put w_j=2^(p_j-2). Then |P_I|/N<=prod_(j in I) w_j. All w_j<=1.

There is also a strict shared triangular constraint: if kappa>0, sum_(j in J) p_j<=kappa-1. Indeed the last row index in J has a nonzero row supported strictly after that pair, and this row has zero restriction to all pairs in J. An injective column information set must therefore include at least one coordinate outside those pairs. The two information sets need not coincide or be optimized, and both inequalities hold for every choice.

## 2. General slack bound

Coverage at the target residue requires all 2^(2t-2s) frequencies to occur in the union of low-weight projected strata. Since I -> S=I intersect J is injective and prod of weights outside J cannot increase the bound, necessarily
    2^(kappa-2s) <= sum_(S subset J, |S|<=s) prod_(j in S) w_j.          (1)
This is the weighted truncated elementary-symmetric sum of the same column information budget. It applies for every s, including arbitrary carry and sign patterns, without claiming sufficiency.

Taking x=1/2 in the positive generating polynomial bounds the right side by
    2^s prod_(j in J)(1+w_j/2) <= 2^s (27/16)^(kappa/2).
For the last inequality use log-convexity at p=0,1,2, or verify (5/4)^2 <= (9/8)(3/2). The factor is at most (9/8)*(4/3)^(p_j/2). Their product uses sum_(j in J)p_j<=kappa. Squaring and rearranging proves
    (64/27)^kappa <= 64^s.                                             (2)
In particular kappa<5s: (64/27)^5>64, as 64^4>27^5. Equivalently kappa<=floor(6s/log2(64/27)), approximately floor(4.819 s). The previous unweighted density estimate gave K(s) from 2^kappa<=4^s sum_{i<=s} binom(kappa,i); e.g. K(2)=9, K(12)=66. The new exact integer inequality yields kappa<=9 at s=2 and <=57 at s=12. The next section uses residue magnitudes, rather than coverage alone, to improve two slack sharply. At s=0 and s=1 retain the stronger predecessor results.

## 3. Two slack: modulo-eight mass instead of support alone

Now s=2, so every target coefficient is +/-4. Define the circular norm |a|_8=min_(z in Z)|a-8z| on integers. It satisfies the triangle inequality, because minimizing representatives may be added. Let Z_I be the actual signed contribution from stratum P_I at the common scale. Since all higher-weight terms vanish modulo eight,
    2^(2t-4) <= sum_(|I|<=2) sum_frequency |Z_I|_8/4
               <= sum_(|I|<=2) min(|M(P_I)|,2^(|I|-2)|P_I|).
The first inequality follows pointwise from the target circular norm four; the second uses the cap four and the absolute sum over raw contributions. It is valid with every sign, carry and cancellation. Dividing by N and using section 1,
    2^(kappa-4) <= sum_(|I|<=2) min(2^-k, 2^(|I|-2) prod_(j in I) w_j). (3)
The sum is over actual affine flag labels (empty raw strata may be included harmlessly), NOT all weight-two vectors on t indices independently.

Let a and b count pairs in J with respectively two and one column information coordinates, and let the remaining kappa-a-b have none. Write r=kappa-2a-b>=1, the number of information coordinates outside J. The weights inside J are a copies of 1, b copies of 1/2, and kappa-a-b copies of 1/4. Let C=2^-k and
    q=max(1/2,2^(min(2,r)-2)).
Every projected singleton S={i} has at most one additional inactive pair outside J. With no additional pair its normalized mass bound before the cap is w_i/2; with one additional pair it is at most w_i*2^(min(2,r)-2). Thus its term is at most min(C,q*w_i). A projected pair {i,j} has exactly these two inactive pairs, giving min(C,w_i*w_j). There is at most one label for each S.

Case A: the zero flag occurs. Its raw stratum is a nonempty coset of U. Since every other contribution is even and the target is even, it cannot project injectively: k>=1. The zero projection S=empty corresponds to I=empty, with normalized mass <=1/4. Hence (3) is bounded above by
    min(C,1/4)+sum_i min(C,q*w_i)+sum_(i<j) min(C,w_i*w_j).             (4)
Using C=1/2 only enlarges it.

Case B: the zero flag does not occur. The label with zero projection on J is nonzero outside J. At some outside coordinate j0 its bit is one, so the affine equation is I_j0=1+sum_(i in J) alpha_i I_i for a fixed alpha. Every projected pair must have I_j0=0, and therefore alpha_i+alpha_j=1. Thus all two-element projected labels cross ONE common bipartition of J, not independent arbitrary pairs. The S=empty term, if present at weight <=2, is bounded before the cap by
    z=max(2^(min(2,r)-3),2^(min(4,r)-4)).
These are the one- and two-inactive bounds using at most r outside information coordinates. Consequently the RHS of (3) is at most
    min(C,z)+sum_i min(C,q*w_i)
        +sum_(i<j,alpha_i!=alpha_j) min(C,w_i*w_j).                    (5)
Use C=1 for a uniform upper bound. Every possible bipartition is included; no arbitrary independent fit of the allowed pairs is made.

By (2), kappa<=9. For each kappa=7,8,9 maximize (4) and (5) over integers a,b>=0, 2a+b<=kappa-1 and, in (5), all bipartitions of the weight multiset. Exact rational maxima (multiply by 16 to use integers):

    kappa     case A      case B      required
      7       117/16      113/16         8
      8       151/16       37/4         16
      9        95/8        87/8         32

The maxima are reproduced by the finite arithmetic loop in the replay, including all partitions; this is a small exhaustive inequality on integer parameters, NOT circuit enumeration. In every row both bounds are strictly below the necessary threshold. Therefore every two-slack bent realization has kappa<=6. The scalar bound K(2)=9 was not sufficient for this conclusion.

Retaining C=2^-k also constrains the intersection of the common feedback kernel with the projection kernel. For kappa=6, k>=3 is impossible in either case, and in case B already k>=2 is impossible (upper bound 15/4<4 at k=2). For kappa=5, k>=4 is impossible in either case, and in case B already k>=3 is impossible (upper bound 3/2<2). These are necessary constraints on the SAME M and D, not sufficient realizability conditions. In particular the sign-free mass bound cannot certify the existence of a compatible signed spectrum.

## 4. Common quotient mass: further rank-six pruning

All projected strata are contained in cosets of the SAME subspace M(U). This has dimension 2t-kappa-k. The quotient of the input frequency space by M(U) therefore has dimension kappa+k-4. The linear map from flag differences im D to this quotient has kernel D(ker M), of dimension 4-k: for raw b,b' the difference M(b+b') belongs to M(U) iff there is u in U with b+b'+u in ker M, equivalently D(b+b') lies in D(ker M). Under restriction to the row information set J, this kernel is a (4-k)-dimensional subspace L of F2^kappa. All flags in one projected-label coset of L contribute to exactly one frequency coset, up to a common affine offset. The target circular norm equals four at EVERY frequency. Hence for EACH coset of L the upper bounds on normalized mass of its projected labels must sum to at least C=2^-k. The global constraint (3) is the sum of these simultaneous inequalities.

At kappa=6 we enumerate the relaxed profiles (a,b,r), sorted multiset of weights, and all common bipartitions in case B, with the same envelopes as (4)-(5). We may sort the weights since every L and every bipartition are enumerated. Every subspace L of the required dimension is enumerated once by reduced row echelon form with increasing leftmost pivots; free entries are all nonpivot coordinates to the right of a row pivot. Discard a profile if its total bound is below four; then accumulate its per-label bounds in each quotient coset. Use integer units of 1/16. Every surviving profile is still only an upper envelope, not an actual spectral packet family. The counts are:

    zero flag    k   eligible profiles   quotient tests    pass
    absent       0         368               239568        15620
    absent       1         226               315270         1068
    present      1           8                11160          381
    present      2           6                 3906           18

The other rank-six cases were excluded in section 3. There are 651 subspaces for dimension four or two in six coordinates, and 1395 for dimension three. A profile includes the bipartition mask when the zero flag is absent (complement masks may represent the same cut, and are both counted). These 569904 exact quotient tests show that the simultaneous mass constraints are much more restrictive than their aggregate, but do not remove all relaxed cases. In particular at k=2 with the zero flag present, only the weight-count triples (a,b,r)=(0,4,2),(0,5,1),(1,3,1) survive. Signs, phases, actual flag attainability and the common raw triangular realization are NOT tested by this finite relaxation. It is invalid to infer a ten-gate lower-bound exclusion from it.

## 5. Consequences and the sixteen-input target

By COMMON_FEEDBACK_RANK the degree of any output is at most kappa+2. Thus two slack implies degree<=8. A bent target of degree >=9 requires at least m+3 ANDs; the old unweighted rank bound alone did not exclude degrees nine through eleven at two slack. At degree eight a nonzero sum of pure forms in two disjoint input blocks cannot occur at two slack either: kappa must be six, and the saturated common quadratic divisor theorem of FEEDBACK_SEED_DIVISIBILITY and the pure-block nondivisibility lemma of SWITCHED_BENT_NINE_GATE_EXCLUSION exclude it. For example take x dot y plus two independent degree-eight y monomials (m>=16). This is bent by character summation and has the indicated pure high-degree symbol; the quadratic x dot y does not affect that symbol. The conclusion is a linear lower bound m+3, not superlinear.

For the actual target F on sixteen inputs, the earlier nine-gate exclusion remains in force. Any ten-gate realization now needs 3<=kappa<=6 (the quartic seed obstruction excludes kappa<=2), with the common kernel conditions above. We have NOT excluded these remaining ranks.

There is a constructive improvement to the upper bound. In one four-pair switched-bent block write w=x_1, s=y_1, U=prod_(i=2)^4(1+y_i), V=prod_(i=2)^4(1+x_i). Then
    f_4=sum_(i=2)^4 x_i y_i + U + s(w+U+V).
The first sum uses three ANDs, U,V each two, and the last term one. This is an eight-gate circuit. The previous nine-gate-per-block witness unnecessarily materialized x_1*y_1 separately. Two disjoint copies, with free XOR of outputs, give sixteen ANDs. The current unrestricted interval is [10,16]. The replay verifies all 65536 input values.

The remaining ten-gate question requires additional signed/phase or primal feedback constraints at ranks three through six. Even the common quotient relaxation retains some rank-six profiles, and does not prove that they are attainable. The weighted incidence theorem alone has no contradiction there. Do not extrapolate the numerical rank reduction into a ten-gate exclusion or an exact minimum.

## 6. Replay and exact boundary

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/two_slack_feedback_replay.py (standard library, seed 2026121008). The proof is symbolic apart from explicitly bounded integer maximizations and quotient enumeration. Initial expanded PASS capture 16b1da71ee0c407695dee0a3772d9659. The replay checks the exact envelopes, 64 general integer bounds, 153 triangular matrix/projection pairs with 2924 exact stratum counts, 1041 low-weight residue strata and 39216 projected frequencies, including 16 flat modulo-eight residue controls. It checks the circular norm, exact raw stratum sizes, row and column information sets and the common weighted bound against actual signed projections. The independent bit-parallel and pointwise evaluator checks the explicit sixteen-gate witness on all 65536 inputs. Quotient counts are a necessary relaxation, not proof of realization.

Boundary: GENERAL_WEIGHTED_FLAG_INCIDENCE_RANK_LT_FIVE_SLACK__TWO_SLACK_RANK_AT_MOST_SIX__COMMON_QUOTIENT_MASS_CENSUS__SIXTEEN_GATE_WITNESS__TEN_GATE_FEASIBILITY_OPEN.
