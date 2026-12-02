# SCC-001: filtered feedback transport and one-deficit exterior ideal obstruction

Status: author-derived exploratory proof and bounded exact replay. Not independent mathematical adjudication, Lean certification, or a novelty claim. Extends [feedback seed divisibility](FEEDBACK_SEED_DIVISIBILITY.md) and [common feedback rank](COMMON_FEEDBACK_RANK.md), exact protected base 938eed7f9502a9137ff4186127ffbbe9e1f9c8f1. Free affine operations, charged AND gates, arbitrary reuse.

## 1. Exact transport of all degree layers

For variables x and h use the homogeneous algebra R over F2[z] with relations v^2=zv for each variable v. It is free as an F2[z]-module with square-free monomial basis v_S: the product of v_S and v_T is z^|S intersect T| v_(S union T). The explicit associative multiplication verifies this presentation and normal-form uniqueness. Evaluating z=1 gives Boolean multiplication, and z=0 gives exterior multiplication.

For any Boolean polynomial P of degree at most b, write its unique degree-b homogenization as the sum of its monomials v_S with their coefficients and factors z^(b-|S|). This works also for b larger than the number of variables. Each quadratic feedback polynomial H_i(x,h_<i) has degree-two homogenization Htilde_i, including its lower terms. At a reverse elimination step the homogeneous polynomial of degree b splits uniquely as P=P_0+h_i P_1, where P_0,P_1 are homogeneous in the remaining variables of degrees b,b-1 respectively. Define

$$
\mathcal T_i(P)=zP_0+\widetilde H_i P_1.
$$

It has degree b+1 and dehomogenizes at z=1 to the exact Boolean substitution. By uniqueness it is exactly the homogenization at the new bound. The operation is linear over F2[z] on the free modules (with degree shift one), not a ring homomorphism. In particular it preserves divisibility by every power of z. Begin with the degree-two homogenization of any output polynomial from COMMON_FEEDBACK_RANK.md; applying T_i in descending order from kappa to 1 yields the exact degree-(kappa+2) homogenization of its target. For any nonnegative deficit delta, reduction modulo z^(delta+1) commutes with the entire recursion and retains precisely the degree layers kappa+2 through kappa+2-delta (negative degrees omitted). The z=0 case is the predecessor maximal-degree exterior recurrence. These maps share the actual same feedback H_i across all outputs; this is a transport theorem, not an efficient algorithm in input bit count or a lower bound from the jets alone.

## 2. Quadratic exterior homology and a one-loss correction

Let q be a Boolean polynomial of degree at most two on n bits. By an invertible linear coordinate change and translation, put it in the form q=Q+L+c, where Q=sum_(j=1)^r a_j b_j, L is linear in the remaining (radical) coordinates, and c is constant. Here the polar rank of q is 2r. The normal form follows by recursively splitting pairs of polar value one and taking their orthogonal complement. Translating each paired coordinate removes both paired linear coefficients. Use the same symbol Q in the exterior algebra A on the new linear forms. Changes of affine coordinates induce the corresponding exterior change on highest homogeneous symbols; hence a statement of existence of an exterior ideal in these coordinates transfers back.

Multiplication by Q is a degree-two square-zero map. Its kernel at exterior degree e is the direct sum of its image from degree e-2 and a space P_e with basis the degree-e monomials containing exactly one of a_j,b_j for every j, with arbitrary radical coordinates. Proof: split the monomial basis by which pairs have a single fixed coordinate present. For all other pairs the monomial contains either neither or both coordinates. If at least one such pair remains, choose one and define the linear operator deleting its full pair when present, and zero otherwise. Its anticommutator with multiplication by Q is the identity on that component: the contribution of the chosen pair gives identity, other pair operations cancel in characteristic two. Hence kernel equals image there. If every pair is single, Q kills every monomial and there are no images in the component. This proves the direct decomposition, including r=0 and the radical variables. In particular P_e=0 when e<r.

One-loss lemma: suppose deg S<=d-1 and deg(qS)<=d, for d>=2. In the above coordinates the degree-d symbol of the Boolean product lies in the exterior ideal (Q,L). If r>d-1, it lies in (Q) alone.

Proof: let U be the degree-(d-1) part of S, including zero. Its degree-(d+1) product with Q must vanish, so Q wedge U=0. Write U=Q wedge V+P with P in P_(d-1) using the homology splitting. Lift V to its square-free Boolean polynomial of degree d-3 (zero if d<3). Replacing S by S+(1+q)V leaves qS unchanged since q^2=q, preserves its degree bound, and makes its top layer exactly P. Write S'_(d-2) for the next layer of the new multiplier. The degree-d part of qS is now

$$
Q\wedge S'_{d-2}+Q\wedge\sum_{j=1}^r(\partial_{a_j}+\partial_{b_j})P+L\wedge P.
$$

Indeed each monomial of P overlaps each pair of Q in exactly one coordinate, so its Boolean product with that pair raises degree by one; the same term is obtained by exterior multiplying Q by the monomial with that chosen coordinate deleted. All other pairs give zero in that latter exterior product. The constant c cannot contribute at degree d, and the lower terms of S' contribute only through the stated degree-(d-2) layer. Thus the formula accounts exactly for the one-overlap correction, not an assumption that exterior multiplication suffices. When r>d-1, P is zero. For q affine, Q=0 and the statement is immediate. Negative degree layers are zero.

## 3. Common corrected quadratic ideal at one unit of deficit

Use the feedback representation of COMMON_FEEDBACK_RANK.md. Let kappa>=2 and put d=kappa+1. After eliminating h_kappa,...,h_3, the remaining Boolean polynomial P(x,h_1,h_2) has degree <=kappa=d-1, since each substitution raises the bound by at most one. Write it uniquely as

$$
P=p_{00}+h_1p_{10}+h_2p_{01}+h_1h_2p_{11}.
$$

The coefficient degrees are at most d-1,d-2,d-2,d-3 respectively. Put q_1=H_1(x) and H_2(x,h_1)=q_2(x)+h_1ell(x), with q_2 quadratic or lower, ell affine. In the Boolean ring h_1^2=h_1, hence substituting both feedbacks gives

$$
f=p_{00}+q_2p_{01}+q_1 S,
\qquad S=p_{10}+ell\,p_{01}+(q_2+ell)p_{11}.
$$

Here deg S<=d-1 and the first two terms have degree <=d. If deg f<=d, necessarily deg(q_1 S)<=d. Apply section 2 to q_1, in coordinates where q_1=Q_1+L+c, and let Q_2 be the degree-two symbol of q_2 in those coordinates. Then

$$
[f]_d\in (Q_1,Q_2,L)_d.
$$

The same two quadratic generators and possible linear correction apply to every output of degree <=d from this feedback system. If the polar rank of q_1 is >2(d-1), or its canonical radical-linear term vanishes, the linear correction may be omitted. All quantities come from the SAME first two feedback features. This is a necessary ideal-membership condition; it does not assume independent assignment of output coefficients or suffice to construct a circuit. The existence condition transfers to original coordinates by the exterior action on the highest degree symbol.

The linear correction is essential for this particular shared-seed statement. With bits a,b,z,c, let g_1=z(b+1), g_2=(a+z)b, g_3=a(g_1+g_2), g_4=cg_3. Feedback rank is two with h_1=g_1+g_2=ab+z and h_2=g_3. Thus Q_1=ab, Q_2=0, L=z. Output abc+azc has degree three and is not in the exterior ideal (ab). It is in (ab,z). This example establishes an actual Boolean-overlap/linear-term exception, not hardness of that easy target.

## 4. Explicit target excluding two quadratic seeds plus a linear correction

Let d>=6 and take six disjoint d-dimensional coordinate blocks; let H be the sum of their six exterior volumes. Extra independent coordinates are permitted. Multiplication by H is injective on every exterior degree j with 0<=j<=5. Indeed for any monomial of a nonzero degree-j element Z, some block is disjoint from its support, since j<6. Wedge with that block's volume to obtain a nonzero degree-(d+j) monomial. This output contains exactly one entire block, since d+j<2d. No other block term, nor a different input monomial using the same block, produces it. Therefore H wedge Z is nonzero. This gives an independently specified target property, not a circuit enumeration.

Suppose H belongs to (Q_1,Q_2,L) for any two exterior quadratics and any linear form. If L is nonzero, quotient by (L), the exterior algebra of the quotient degree-one space. The image Hbar still has injective multiplication on degrees 0..4: if Hbar wedge Zbar=0, lift Zbar, wedge the relation with L, and obtain H wedge Z wedge L=0. Injectivity in degree j+1 gives Z wedge L=0, hence Z belongs to (L) (extend L to a basis). If L=0 use the original algebra. In either case the nonzero resulting element Hbar belongs to (Q_1bar,Q_2bar), and injectivity holds in degrees 0..4.

Since exterior quadratics square to zero, (Q_1bar wedge Q_2bar) wedge Hbar=0. Injectivity in degree four implies Q_1bar wedge Q_2bar=0. If either quadratic has polar rank >=6, the section 2 homology calculation at degree two (below its half-rank) forces the other to be a scalar multiple of it. Then Hbar belongs to a single quadratic ideal, contrary to injectivity in degree two (or nonzeroness if that generator vanishes). Otherwise both quadratics have rank <=4, so each is the sum of at most two decomposable bivectors. Their ideal is contained in an ideal generated by at most four linear forms, choosing one factor per bivector. Wedge Hbar with the product of a basis of the span of those forms. It vanishes, contradicting injectivity in that degree (including zero if the span is zero). This proves that H does not belong to ANY ideal (Q_1,Q_2,L), not just those with a common low-rank seed.

For a target of degree d with this leading symbol, the elementary feedback bound requires kappa>=d-2. Saturated rank d-2 is excluded by the previous single quadratic divisor theorem, also by section 4 injectivity. Rank d-1 is excluded by section 3 and the joint ideal obstruction. Therefore kappa>=d. This is two units stronger than the degree-only feedback-rank bound and one stronger than the saturated-divisor obstruction on this target. It is a structural bound on arbitrary feedback reuse, not yet a superlinear gate lower bound.

## 5. Strict combined spectral separator

Use K(s) from FEEDBACK_SEED_DIVISIBILITY.md: the largest k satisfying 4^s B(k,s)>=2^k, where B(k,s)=sum_{j=0}^{min(k,s)} binomial(k,j). For s>=2 set d=K(s)+1 and m>=6d. (K(2)=9 and K is nondecreasing.) On two m-bit blocks define the explicit bent target

$$
f(x,y)=x\cdot y+\sum_{j=0}^{5}\prod_{i=1}^{d} y_{jd+i}.
$$

The target has degree d, and Walsh coefficients of magnitude 2^(-m), by summing over x as in the predecessor. Odd residue density is one and granularity is m. At budget t=m+s the common spectral-density bound forces kappa<=K(s)=d-1, while section 4 requires kappa>=d. Padding with zero products excludes all smaller budgets as well. Thus C_times(f)>=m+s+1. The elementary degree-density and saturated seed tests alone do not rule out kappa=d-1 at this budget: the latter applies only at kappa=d-2. For s=2, d=10,m>=60 this excludes m+2 gates. A direct implementation costs at most m+6(d-1), linear in m. This is a strict improvement over the preceding specified necessary tests for this target family, not every possible known lower bound. No asymptotic superlinear demand or SAT separation follows.

## 6. Exact replay and boundary

Run python3 research/SCC-001/degree_deficit_replay.py, standard library only. Seeded actual triangular AND circuits (1,225; input counts 3..7, gates 1..7) compare 4,900 gate-output ANFs by independent truth-table Mobius transformation with 19,320 homogenized jet recursions (deficits zero, one, two, and full, where distinct). The replay independently canonicalizes first seeds by symplectic coordinate changes and verifies 554 actual one-deficit ideal memberships. Checks all 152 exterior homology layers for n=2..8 and possible half-ranks, 1,548 one-loss product instances including 604 nonzero departures from the quadratic-only ideal, and the explicit rank-two feedback exception. 5,543 block injectivity witness checks (exhaustive small and seeded large), 12 exact integer spectral thresholds, and a small analogous bent target with 4,096 independently transformed Walsh coefficients. The larger explicit family uses the symbolic character-orthogonality proof, not its exponentially large full truth table. PASS capture 8b6f6acd4e5944d1b349daf41e5da4ff; replay SHA-256 4a2cc96c0364c002eaf8faa11fdc8c77073deda0aca2998802fea7c4ff1d12f3. Finite regression is not independent proof or certification.

The exact z-adic recursion is established for arbitrary deficit, and the first nonsaturated layer has a genuine independent joint-ideal obstruction with a verified Boolean correction. The next mathematical obligation is to control the ideal/homology corrections across two or more units of deficit; the one-loss proof does not automatically iterate, because several overlapping degrees and feedback polynomials interact. A superlinear or superpolynomial lower bound would require a quantitative obstruction robust under growing deficit and independent of circuit search. No unrestricted SAT claim, independent adjudication, Lean certification or novelty claim.

Boundary: EXACT_ALL_DEFICIT_TRANSPORT__ONE_DEFICIT_CORRECTED_COMMON_IDEAL__SIX_BLOCK_FEEDBACK_RANK_SEPARATOR__GROWING_DEFICIT_CAPACITY_OPEN.
