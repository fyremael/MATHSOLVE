# SCC-001: prefix fibre annihilators and growing degree-deficit capacity

Status: author-derived exploratory proof and exact finite regression, not independent adjudication, Lean certification or novelty claim. Extends [degree-deficit transport](DEGREE_DEFICIT_TRANSPORT.md), [ordered feedback capacity](ORDERED_FEEDBACK_CAPACITY.md), and [prefix derivative demand](PREFIX_DERIVATIVE_DEMAND.md). Exact protected base d750ceba330e52aac16272f27a81b1836721f0f6. One Boolean output, free affine operations, charged products, unrestricted nonlinear reuse. This is a complementary leading-symbol obstruction, not a classification of all higher-deficit ideal generators.

## 1. Shared feedback fibres

Use the triangular representation of COMMON_FEEDBACK_RANK.md: rank kappa, quadratic formal polynomials h_i=H_i(x,h_<i), output R(x,h_1,...,h_kappa) of degree <=2. For 0<=l<=kappa, eliminate the last kappa-l formal feedback variables in reverse order. The resulting polynomial P(x,h_1,...,h_l) has degree <=q=kappa-l+2, since each substitution raises degree by at most one. This is exact even with unrestricted reuse. It uses the same feedback space as the spectral flag matrix, not a separately optimized circuit.

For a in F2^l define a Boolean polynomial on x by

$$
I_a(x)=\prod_{i=1}^l(1+a_i+H_i(x,a_{<i})).
$$

By triangular induction I_a is the indicator of the fibre (h_1(x),...,h_l(x))=a. Every factor is at most quadratic in x, hence deg I_a<=2l. Empty fibres give zero. The nonempty indicators partition the input cube (l=0 is the constant-one indicator). On that fibre f agrees exactly with P_a(x)=P(x,a), degree <=q. In the Boolean ring f I_a=P_a I_a. All indicators and suffix polynomials use the same actual prefix, including when its raw affine controls span the input dual. This is not a restriction to a fixed subspace of input directions.

## 2. Arbitrary-deficit target-only bound

Write A for the exterior algebra on the n-dimensional linear coordinate space, and H=[f]_d for the nonzero highest-degree symbol of a degree-d target with d>=3. Let a(H) be the least j for which multiplication H wedge - from A_j to A_(d+j) has a nonzero kernel. Zero codomain degrees are permitted. Since H!=0, a(H)>=1; since H wedge H=0 in characteristic two, a(H)<=d. It is an invariant of the target leading form under invertible affine changes of input coordinates, not circuit minimization. Its evaluation from dense coefficient arrays can be exponential in n, and efficient general evaluation from succinct targets is not asserted.

For any l with q=kappa-l+2<d, any nonempty fibre has nonzero highest symbol J=[I_a]_e of degree e<=2l. The identity f I_a=P_a I_a has right side of degree <=q+e<d+e. The degree-(d+e) product symbol on the left is H wedge J, zero also if d+e>n. Thus H wedge J=0, implying a(H)<=2l. This holds for every nonempty fibre, not just a selected favorable one. In particular take l=kappa+3-d, which is between 1 and kappa by the elementary degree bound and d>=3. Then

$$
\kappa\ge d-2+\left\lfloor\frac{a(H)-1}{2}\right\rfloor.
$$

Equivalently at deficit delta=kappa+2-d, the target must admit a nonzero annihilator in some degree <=2(delta+1). This is valid for every deficit and arbitrary feedback reuse. It recovers a strict extra unit if a(H)>=3 and two extra units if a(H)>=5, but does not imply the more detailed corrected-ideal conditions of the earlier small-deficit results. A high-degree annihilator alone is not a circuit construction.

There is a robust version independent of the degree of an approximating circuit F. For a candidate feedback rank kappa, take l=max(0,kappa+3-d); it is at most kappa, with q<d. If 2l<a(H), the product symbol H wedge J is nonzero for every nonempty fibre of F, including l=0. Therefore the Boolean discrepancy (f+F)I_a has degree exactly d+e, and is nonzero. A nonzero Boolean polynomial of degree D has uniform weight at least 2^(-D), by induction splitting a coordinate of a highest monomial (as in PREFIX_DERIVATIVE_DEMAND.md). Hence the uniform disagreement E between f and F satisfies

$$
E\ge\sum_{a:I_a\ne0}2^{-d-\deg I_a}\ge2^{-d-2l}.
$$

The first inequality sums over disjoint fibres; there is no extra fan-out factor. This is an exact sufficient exclusion under sufficiently small error, not constant-error robustness for growing d. In particular for a rank ceiling K use l_max=max(0,K+3-d) and 2l_max<a(H); the bound E>=2^(-d-2l_max) holds uniformly for all ranks <=K. For arbitrary exact outputs of the same circuit, the fibre symbol annihilates all leading symbols with degree >q, a simultaneous condition. No efficient generic certificate search is asserted.

## 3. Explicit growing separation using disjoint volumes

Let b>=2 and d>=3; use b disjoint d-variable coordinate blocks, with volume elements v_i in exterior degree d. Put H=sum_i v_i; independent spectator coordinates are allowed. Then a(H)=min(b,d). For any nonzero homogeneous Z of degree j<min(b,d), choose one monomial m of Z. At least one block is disjoint from its support since j<b. The monomial m v_i in H wedge Z contains exactly one full block since d+j<2d. Its coefficient is one because neither a different block nor a different monomial for the same block can generate it. Thus the multiplication map is injective. For the opposite inequality, the product of one selected coordinate from each block annihilates H (degree b), and H itself annihilates H (degree d). Both are nonzero. This proves the exact annihilator degree without a circuit enumeration or a target-dependent representation search.

Consequently every implementation of a degree-d target with this leading symbol satisfies

$$
\kappa\ge d-2+\left\lfloor\frac{\min(b,d)-1}{2}\right\rfloor.
$$

In particular b=d gives an additive feedback-rank gain of floor((d-1)/2) over the elementary degree bound, growing without bound. This is a feedback-rank lower bound, not a superlinear gate lower bound. The target sum of monomials itself has a direct circuit using b(d-1) products. Spectator invariance of a(H) holds for every symbol by decomposing the exterior algebra into spectator monomials: multiplication acts separately on each coefficient, so no lower-degree annihilator is introduced.

## 4. Combined ordered spectral separator

For a bent target on 2m inputs, the normalized Walsh coefficients have magnitude 2^(-m). A gate budget t=m+s has bit-s density one in the scaled integer spectrum. Use the ordered profile capacity of ORDERED_FEEDBACK_CAPACITY.md. Its sum of coefficients up to degree s is bounded by that of

$$
P_k(X)=((1+X/4)(1+X))^{\lfloor k/2\rfloor}(1+X/2)^{k\bmod2}.
$$

Indeed increasing the selected column counts to total k increases the polynomial coefficientwise, and replacing two counts of one by zero and two increases the product by X/4, with all other coefficients unchanged. Hence the coefficientwise extremal argument is valid for truncated sums as well as point evaluations. Put C(k,s)=4^s 2^(-k) sum of the coefficients of P_k through degree s. The spectral inequality requires C(kappa,s)>=1. At fixed s the function is nonincreasing in k: the normalized even-to-odd factor is (1+X/2)/2, whose cumulative coefficients are bounded by those of 1. For odd-to-even compare (1+5X/4+X^2/4)/2 with 1+X/2; their cumulative coefficients are respectively (1/2,9/8,5/4,...) and (1,3/2,3/2,...). Convolving with a nonnegative common polynomial preserves cumulative inequalities. The function tends to zero for fixed s, since the truncated coefficients grow at most polynomially in k and the factor 2^(-k) decays exponentially. Thus the maximal feasible k, called K_ord(s), is well-defined. Exact arithmetic gives K_ord(1..12)=(3,8,12,17,21,26,30,35,40,45,49,54).

Let d>=3 and b>=2 with m>=bd and define the explicit bent family

$$
f(x,y)=x\cdot y+\sum_{j=0}^{b-1}\prod_{i=1}^d y_{jd+i},\qquad x,y\in\mathbb F_2^m.
$$

Summing over x gives normalized Walsh coefficient 2^(-m)(-1)^(h(u)+u dot v), where h is the sum of monomials, so the spectral premise holds. Its top symbol is the disjoint-volume H of section 3 (the x block and unused y coordinates are spectators for this symbol only). Whenever d-2+floor((min(b,d)-1)/2)>K_ord(s), every circuit at t=m+s is impossible. Padding smaller circuits by zero gates gives C_times(f)>=m+s+1. For example s=3, b=d=11 and m>=121: the ordered spectral cap at k=12 is 655/512, while at k=13 it is 3155/4096; hence kappa<=12. The new bound requires kappa>=14. The previous degree and one-deficit rank tests only impose kappa>=11 on this family, so these do not yield the same exclusion when combined with this ordered capacity test. No comparison with all known bounds is asserted. The direct circuit uses at most m+b(d-1) gates, which is <=2m for m>=bd. This is a strict budget exclusion for explicit targets, not superlinear demand.

The same example tolerates E<2^(-19) uniform error: the residue loss bound of COMMON_FEEDBACK_RANK.md, using its robust packet predecessor, gives density >=1-4E*2^(2s). For s=3 this is >3155/4096 when E<2^(-19), forcing kappa<=12 for any ideal approximating implementation at t=m+3. Then l_max=4 and section 2 yields E>=2^(-11-8), a contradiction. This is a small absolute threshold for this fixed-degree family, not uniform robustness for unbounded d. For an approximation with fewer gates use the same padding argument. No external approximation theorem is used.

## 5. Capacity ceiling and remaining mathematical obligation

For a single nonzero homogeneous positive-degree symbol H, H wedge H=0, hence a(H)<=d. This bounds the strongest feedback-rank demand from section 2 by d-2+floor((d-1)/2), at most linear in the input count. The disjoint-volume construction b=d attains the maximal possible annihilator degree, not necessarily the minimum circuit rank. The test thus handles arbitrary deficit but does not remain informative at superlinear rank budgets, and it cannot itself supply a superlinear or superpolynomial SAT lower bound. This is a precise ceiling of this scalar invariant, not a no-go for the whole shared fibre partition, simultaneous mixed-degree identities, or other structural capacity methods. In particular there is information in the fact that all fibres form a partition of unity and their indicators come from one common triangular prefix, rather than being arbitrary unrelated annihilators. The next obligation is to retain this shared partition structure, its lower-degree layers and its continuation under successive prefixes; derive a target-only lower bound on joint partition/continuation complexity rather than the first nonzero annihilator. Do not infer an unrestricted resource conservation law from the present result.

## 6. Exact finite replay

Run python3 research/SCC-001/prefix_fibre_annihilator_replay.py (standard library; seeds 20261203 and 20261204). Generates 1,200 actual triangular circuits with 3..7 inputs and 1..8 products; independently computes truth-table fibres, symbolic indicator polynomials and suffix substitutions for all 4,962 prefix cuts. Checks 28,198 nonempty fibres, 19,654 leading-symbol annihilations, and 531 nonvacuous robust discrepancy tests. Explicit block families give 9,853 unique-coefficient witnesses and five full small-cube linear injectivity rank comparisons; the degree-minimizing annihilator is checked in every block fixture. Checks 12 exact rational ordered spectral thresholds and 960 monotonicity comparisons. PASS capture bb82296de6fa47ecb14acb2973b97967; replay SHA-256 d4d170586cd525173afcd22d6665479f8a4f3561c669cb6c8b89bdcada6e91a7. The bent example and combined robust threshold are analytic deductions, not full enumeration of the large target. Finite author-side regression is not independent verification or mathematical certification.

Boundary: SHARED_PREFIX_FIBRE_ANNIHILATION__ARBITRARY_DEFICIT_TARGET_RANK_BOUND__ORDERED_SPECTRAL_SEPARATOR__SINGLE_SYMBOL_LINEAR_CEILING__JOINT_PARTITION_CONTINUATION_OPEN.
