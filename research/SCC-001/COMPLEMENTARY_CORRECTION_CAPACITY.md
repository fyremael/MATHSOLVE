# SCC-001: minimum-support correction descent and common-mask discharge

Status: author-derived exploratory mathematics and exact finite regression, not independent adjudication, Lean certification, or novelty assessment. Extends [Boolean multiplier capacity](BOOLEAN_MULTIPLIER_CAPACITY.md) and [partition moment capacity](PARTITION_MOMENT_CAPACITY.md). Exact research base cdcdcf82f41292ce52ad718fbb9b78c576378dd5. One Boolean target, free affine operations, charged ANDs, arbitrary reuse. Distinguish the cost of acquiring structure from the cost of subsequently using or annihilating it.

## 1. A support-descent lemma

Use the hypotheses of BOOLEAN_MULTIPLIER_CAPACITY.md: f has degree d>=4 and top exterior symbol H the sum of b>=2d disjoint degree-d volumes; arbitrary lower-degree terms and independent spectators permitted. Write q=1+f. For either p=f or p=q, multiplication by p raises the degree of every nonzero polynomial of degree <d by exactly d. Every polynomial P of degree <b supported on the corresponding fibre (pP=P) has a division P=pB with deg B<=deg P-d, unique if deg P<2d. These facts follow from the exterior sector homology and degree reduction in that note. Zero polynomials have degree minus infinity in the proof.

For any nonzero Boolean r, choose a nonzero Boolean w with wr=w of least possible degree e0. Such a w exists since r itself is admissible. Then e0<=deg r. Minimality is over all supported Boolean polynomials on the full input cube, not just subexpressions in the given circuit. The proof uses this witness existentially; it does not claim a cheap algorithm or that w is available in the circuit.

If pB is supported on w and deg B<e0, with e0+deg B<d, then B=0. Indeed p(1+w)B=0; the parenthesized polynomial has degree <d, so injectivity under p implies (1+w)B=0. Hence B is supported on w, thus on r, and minimality excludes nonzero B. The degree condition is essential to this argument. This is a local descent obstruction, not a lower bound on the number of stored correction directions. Without minimum support, a lower-degree supported polynomial can be nonzero: w=z+(1+z)xy contains the support of B=z, with deg B=1<deg w=3. For any q with the stated leading symbol on disjoint variables, qB is a nonzero supported quotient correction.

## 2. Higher-deficit first-high-gate exclusion

Let c>=1 be integral and suppose 4c+2<3d. For d>=4 this gives c+1<d. Consider Boolean u,v with deg u,deg v<=c and g=uv satisfying deg(fg)<=d+c+1. We show deg g<d. The case 2c<d is automatic. Otherwise suppose deg g>=d. The exact normal form from the predecessor gives g=fr+s, with r nonzero of degree e<=2c-d and deg s<=c+1. Choose the minimum-support witness w for r as in section 1, of degree e0<=e.

Absorption gives f r(1+u)=s(1+u). The right side is supported on f and has degree <=2c+1<2d<=b. By supported division there is A_u with

$$
s(1+u)=fA_u,\qquad \deg A_u\le a=2c+1-d.
$$

Since c+1<d, a<c. Multiply the absorption identity by w and use wr=w. Then f w(1+u+A_u)=0. Thus P=w(1+u+A_u) is supported on q=1+f and deg P<=e0+c<=3c-d<2d<=b. Division on the complementary fibre gives

$$
w(1+u+A_u)=q B_u,\qquad \deg B_u\le e0+c-d<e0.
$$

The right side is supported on w by the left side. Moreover e0+deg B_u<=2e0+c-d<=5c-3d<d, since 4c+2<3d implies 5c<4d. The support-descent lemma forces B_u=0. Therefore wu=w(1+A_u). The identical argument for v gives wv=w(1+A_v). Idempotence w^2=w yields

$$
wuv=(wu)(wv)=w(1+A_u)(1+A_v).
$$

But wuv=wg=fw+ws. Consequently

$$
fw=w((1+A_u)(1+A_v)+s).
$$

The left side has degree exactly d+e0 by injectivity, since e0<=2c-d<d. The right side has degree <=e0+max(2a,c+1)<e0+d: 2a=4c+2-2d<d by hypothesis, and c+1<d. Contradiction. No assumption that operand highest symbols multiply without overlap is used. The complementary quotient is forced to vanish on the selected minimum-support witness, not on every possible multiplier or gate in a general history.

## 3. Target-only feedback demand

Let kappa be the actual common feedback rank of a circuit and c=kappa+3-d. The elementary degree bound gives c>=1. PARTITION_MOMENT_CAPACITY.md gives deg(fh_i)<=d+c for every feedback feature and deg(fg_j)<=d+c+1 for every gate. If 4c+2<3d, injectivity below d forbids a feedback feature of degree strictly between c and d. In the largest-pivot ordering, before the first feedback feature of degree >=d, every gate through its pivot uses only affine inputs and earlier features of degree <=c. Section 2 excludes degree >=d in each such gate; their affine combination cannot have degree >=d. If no high feedback exists, the same argument applies to all gates and the final affine output cannot have degree d. Therefore

$$
\kappa\ge d-3+\left\lceil\frac{3d-2}{4}\right\rceil,
\qquad d\ge4,\quad b\ge2d.
$$

The asymptotic coefficient improves from 5/3 to 7/4, an additive difference growing as d/12. This remains linear in degree and in input count, not a cumulative superlinear acquisition law. No robustness threshold is claimed for this exact support argument.

## 4. Common-mask discharge before target completion

Take the pure disjoint-volume Boolean target f=sum_i v_i of degree d>=3; use independent spectator inputs z,y_1,...,y_N,u. Define q=1+f and W_i=q z y_i. These functions are independent: the ANF contains the distinct terms z y_i, and multiplication by q on degree-two multipliers is injective for the disjoint-volume family b>=d. Alternatively set every block variable to zero. The common continuation m=1+z satisfies m W_i=0 for all i, so multiplication by m has rank zero on their N-dimensional span. The full correction space is not destroyed in the stored state; rather its entire contribution to this continuation is annihilated. This distinction is essential.

The functions can be acquired by a genuine preterminal circuit. Compute z v_i separately by chains of d products starting from z; sum them with z by free XOR to obtain w=qz; compute W_i=w y_i, using N more products. All existing gates vanish on z=0, where the target remains a degree-d function. Therefore f is not in the available affine span. Now compute the single charged gate

$$
g=(u+\sum_{i=1}^N W_i)(1+z)=u(1+z).
$$

It is a genuinely new function in the available span: all prior nonlinear features are independent of u, so no affine combination of them and the inputs contains the ANF monomial uz. On z=0 the new gate is affine too, so f is still unavailable. The active correction directions in this continuation have been discharged together, at cost one, for arbitrary N. On the range b>=2d, d>=3, the W_i have the unique supported-fibre quotients z y_i by the division theorem (d+2<b and d+2<2d). These are not fictitious independent obligations: the W_i were acquired as actual available features. There is no claim that one gate separately computes N outputs, that storage rank decreases, that their acquisition was free, or that this deliberately masked circuit realizes a small feedback rank. It disproves a universal lower bound proportional to the dimension of the correction subspace annihilated by a common continuation, as a charge on that continuation. A cumulative invariant must account for which directions were necessary to acquire and for shared annihilator structure; raw correction rank is not such a debt measure.

## 5. Ordered spectral exclusions and ceiling

Use the bent family x dot y + sum_i v_i(y) on 2m bits, m>=bd, and the ordered spectral thresholds K_ord(s) of PREFIX_FIBRE_ANNIHILATOR.md. The case d=9,b=18,m>=162,s=3 has previous five-thirds demand 12, compatible with K_ord(3)=12, whereas the new bound is 13, hence C_times>=m+4. At d=12,b=24,m>=288,s=4 the old demand 17 is compatible with K_ord(4)=17, the new demand 18 is not, hence C_times>=m+5. At d=17,b=34,m>=578,s=6 the old demand 26 is compatible with K_ord(6)=26, the new demand 27 is not. Exact rational comparisons give eight separating pairs for s<=12,d<80. Pad smaller circuits by zero products; a direct construction has <=2m gates. These are improvements over the specified previous tests, not over every known bound. No superlinear or SAT claim.

The new local argument fails when 2a>=d; minimum-support descent alone does not force the reduced product to have degree below d. The earlier local fixture at c=d-1 remains compatible. The preterminal reuse construction establishes a precise discharge-counting barrier but does not disprove all cumulative potentials, nor prove that corrections necessary for computing a specified target can always be acquired cheaply. The next substantive task is to characterize independent necessary acquisition in the quotient of correction modules by common annihilating continuations, with a target-intrinsic demand and a per-gate acquisition law. A measure that merely sums the dimensions killed by subsequent gates is invalid. No efficient general minimum-support search, independent adjudication, Lean certification or novelty assessment is asserted.

## 6. Exact finite replay

Run python3 research/SCC-001/complementary_correction_replay.py, standard library, seeds 202612041 and 202612042. Exact sparse square-free ANF and exterior multiplication are separate operations. The replay enumerates nonzero subfunctions of small spectator masks (126 minimum-support masks, 110 lower-degree rejection checks, 126 supported quotient recoveries, 318 total division steps, nine nonminimal exceptions); checks 5,064 actual Boolean products, 764 high-degree rejections, including 202 in the newly covered range, and 4,300 low-degree cases; verifies 20 preterminal reuse fixtures and 240 independent correction directions with common-mask annihilation, including exact affine-span nonmembership of f and strict acquisition of g. Small d=3,b=3 reuse fixtures check direct identities without invoking the larger-block division theorem. Checks twelve exact spectral thresholds and eight separating pairs. PASS capture 9f19ad37481c4bbd8483114455aaa306; SHA-256 fa2d2cb8c20f9ccd04cedb18edca1b7bf926bf2504c6d8507ca2ce82e309458d. Finite regression, not an independent proof; general claims use the symbolic support-descent and masked-circuit arguments.

Boundary: MINIMUM_SUPPORT_COMPLEMENTARY_DESCENT__SEVEN_QUARTERS_FEEDBACK_DEGREE_BOUND__PRETERMINAL_COMMON_MASK_DISCHARGE__NECESSARY_ACQUISITION_QUOTIENT_OPEN.
