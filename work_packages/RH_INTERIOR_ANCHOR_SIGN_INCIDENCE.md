# RH-001 Route C: the interior-anchor equivalence and sign-incidence necessity

2026-12-05. Exploratory author derivation, not certification. Continuation of the protected three-track roadmap (MATH-PROGRAMME #4054), using the actual protected Route C normalization. No new theorem dispatch, external RH premise admission, cofinal simple-evenness, actual CCM anchor bound, limiting operator or RH proof claimed. This note reuses rather than replaces R059, R062, R065, R077 and R080. In particular it distinguishes the valid conditional interlacing of R065 from the unresolved question of whether its coefficient-sign hypothesis holds for all admissible pairs.

Source base: MATHSOLVE a19816b298c28cc71aa1062f5f0eef1f4f8dc449. Relevant protected records: work_packages/RH_R059_PAIRED_ZERO_NORMAL_FAMILY.md (Sections 3–5), RH_R065_FINITE_BLOCK_RESOLVENT_OBSTRUCTION.md (Sections 4–5), RH_R080_SIGNED_PROJECTIVE_NORMALITY.md (Section 2), handoffs/RH-001/routes/ROUTE_C_DETERMINANT_CONVERGENCE.md (Sections 2, 6, 10–11). R065 Proposition 4.1 explicitly assumes c_0>0 and alpha_j=2(-1)^j c_j>0. Its Theorem 5.2 does not restate that hypothesis. Do not infer unconditional divergence for all simple-even states from that argument.

## 1. One quantitative condition replaces two abstract obligations

Let F be a nonzero even entire function of order at most one, all zeros real, normalized at i eta by F(i eta)=c>0. The finite CCM transform under R035/R056 has this order bound: its input is supported in [-a,a], so its Fourier integral has modulus bounded by its L1 norm times exp(a |Im z|); phase removal and scalar normalization preserve evenness and order. This is a per-function bound, not uniform in a. By the paired Hadamard factorization in R059, write

$$
F(z)/c=(z/(i\eta))^{2m_0}
 \prod_{x>0}\left(\frac{x^2-z^2}{x^2+\eta^2}\right)^{m_x},
\quad
Q_\eta(F)=m_0/\eta^2+\sum_{x>0}\frac{m_x}{x^2+\eta^2}.
$$

The positive zeros x carry their multiplicities m_x, including possible order 2m_0 at zero. Fix 0<b<eta. At z=ib every factor is strictly positive. In particular F(ib)>0 even when F(0)=0. Put Delta=eta^2-b^2. The exact log-ratio is

$$
L_b(F)=\log\frac{c}{F(ib)}
=m_0\log(\eta^2/b^2)+
 \sum_{x>0}m_x\log\frac{x^2+\eta^2}{x^2+b^2}.
$$

For y>=0 the logarithmic term equals int_(b^2)^(eta^2) (y+t)^(-1) dt. It lies between Delta/(y+eta^2) and Delta/(y+b^2). Apply also to y=0 with multiplicity m_0. All terms are nonnegative and summable by the paired factorization. Therefore

$$
\Delta Q_\eta(F)\le L_b(F)\le\Delta Q_b(F)
\le\Delta(\eta/b)^2 Q_\eta(F).
$$

This is an exact two-sided quantitative equivalence. For any family in the stated class, a uniform positive lower bound F(ib)>=epsilon is equivalent to uniform boundedness of Q_eta. Indeed it implies Q_eta<=log(c/epsilon)/Delta; conversely Q_eta<=C implies F(ib)>=c exp(-Delta(eta/b)^2 C). The anchor ratio is a zero-list-independent observable of a single finite CCM transform, not an imported zero list.

R059 then supplies its entire compact-disc bound. Alternatively, for R>=eta each product factor is bounded by exp((R^2-eta^2)/(x^2+eta^2)), and m_0<=eta^2 Q_eta controls the origin factor. Thus the lower interior anchor gives normality on the whole complex plane AND noncollapse at ib. No separate positivity or signed-variation bound is needed in this real-zero, order-one class. A nonzero locally uniform limit on any connected domain containing ib must be nonvanishing at ib by Hurwitz, so along a convergent subsequence with nonzero limit this condition is also necessary. For a general family, extract a subsequence with limsup F(ib)>0; the compactness conclusion applies to that subsequence only. R077's boundary-normalized cos(nz) example has F_n(ib)->0, so it does not violate the equivalence.

## 2. Consequence of divergent zero energy

If Q_eta(F_j)->infinity, F_j(ib)<=c exp(-Delta Q_eta(F_j))->0 at every 0<b<eta. Any compact-open limit on the critical strip is zero by the identity theorem. More strongly, no sequence of nonzero scalar multiples can converge locally uniformly there to a nonzero analytic function: for 0<b<d<eta,

$$
F_j(ib)/F_j(id)\le
 \exp(-(d^2-b^2)Q_d(F_j))
\le \exp(-(d^2-b^2)Q_\eta(F_j))\longrightarrow0.
$$

A nonzero analytic limit of real-zero entire functions has nonzero values at ib and id by Hurwitz, a contradiction. This statement does not address arbitrary z-dependent gauges (which must still preserve the relevant spectral information), or spectral subtraction, or other operator models.

In particular R065's sign-definite secular sector has Q_(1/2)>log(lambda)-2 by the interlacing plus untouched lattice argument, including its stated strict sign hypotheses. On that sector the raw normalized determinant route cannot converge to nonzero Xi even on the open strip. R065 Section 4 is conditional: the real-zero theorem alone gives no positive residues or strict interlacing with the *unmodified* scaling lattice. The unconditional wording of Section 5 therefore requires an additional sign theorem. We neither assert nor assume it. This is an important correction of scope, not rejection of the conditional R065 mathematics.

## 3. A necessary coefficient-incidence constraint in the actual finite basis

Use a=log(lambda), finite N, real even Fourier coefficients c_j (an overall nonzero scalar is irrelevant to the incidence statement). In the source convention the Fourier state is proportional to c_0+2 sum c_j cos(pi j x/a). Let w_j=(pi j/a)^2 and alpha_j=2(-1)^j c_j. The Fourier transform off the scaling lattice is proportional to

$$
\frac{\sin(az)}{z}
\left(c_0+\sum_{j=1}^N \alpha_j\frac{z^2}{z^2-w_j}\right).
$$

This is R065 (4.2)–(4.3); at z=pi j/a with 1<=j<=N, orthogonality gives a nonzero constant times c_j, not necessarily nonzero. For j>N there is an untouched zero.

Fix T>0 and M=min(N,floor(aT/pi)). If two consecutive alpha_j,alpha_(j+1), 1<=j<M, are nonzero with the same sign, their secular function has opposite infinite limits at the two ends of (w_j,w_(j+1)). Other terms are finite there and the function is continuous on the interval. Hence at least one positive real zero of F lies in (pi j/a, pi(j+1)/a). Disjoint intervals give distinct zeros; each zero c_j=0 instead supplies a zero at its lattice point. Both types of events are disjoint and distinct from untouched lattice zeros.

Consequently, with Z_T the number of positive zeros in (0,T] counted with multiplicity, define S_M the number of adjacent nonzero equal-sign alpha pairs and V_M the number of zero c_j among the first M entries. We have the exact integer inequality

$$
S_M+V_M+(\lfloor aT/\pi\rfloor-N)_+
\le Z_T\le (T^2+\eta^2)Q_\eta(F).
$$

The last inequality is immediate from the contribution of each such zero to Q_eta. The origin is not counted in Z_T; its nonnegative contribution to Q_eta can only strengthen the bound. Endpoints use floor and positive zeros; no double-counting.

Thus on ANY admissible cofinal sequence with the interior anchor bounded below, every fixed positive T admits only O_T(1) zero coefficients, adjacent equal-sign alpha pairs, or untouched low lattice zeros. There are on the order of aT/pi relevant indices; the inequality forces N>=floor(aT/pi)-O_T(1). Between the exceptional indices the residues alpha_j must alternate sign, equivalently the raw c_j must keep their sign. This is a new necessary condition derived from actual source coordinates without knowing the zero list or assuming the all-positive sign pattern. It is not sufficient: root multiplicities, magnitudes, energy at high frequencies and C5 are not controlled. No actual cofinal coefficient family has been constructed.

## 4. Surviving spectral-realization programme

The finite arithmetic construction remains zero-list-independent; record lambda,N, matrix conventions, exact simple-even predicate, fixed phase/anchor, and certified coefficient signs BEFORE using reference zeros for evaluation. The primary executable diagnostic is the signed integral ratio

$$
F(ib)=\frac{\int_0^a f(x)\cosh(bx)\,dx}
 {2\int_0^a f(x)\cosh(x/2)\,dx}.
$$

Use eta=1/2 and predeclare b=1/4; test with rigorous sign and interval arithmetic, not mere visual agreement. The necessary sign-incidence bound can reject a family or restrict viable schedules without computing any reference zeta zeros. A finite check cannot establish cofinality or the uniform bound.

Under an explicitly hypothetical RH premise, real zeros of Xi would be given, not the finite CCM simple-even hypothesis, this uniform interior-anchor bound, or identity of a limiting function with Xi. If the actual sequence has a positive interior anchor and normalized projective shape F_j(t)/F_j(ib)->Xi(t)/Xi(ib) on one nontrivial real interval, assuming the nonzero denominator Xi(ib), Montel and identity yield a nonzero entire limit proportional to Xi; entire normalization at i/2 now persists and fixes the factor to one. This remains conditional. The external Alpöge–Claude theorem is not imported into this derivation; the zero-realization objective remains independent of whether RH is available as a premise.

The primary residual is an actual source-pinned cofinal simple-even family with certified interior-anchor lower bound and the required shape transfer. If its coefficients instead fall into the divergent sector, a fundamentally different spectral subtraction or construction is required, not a better scalar normalization. Multiplicity and operator domain obligations remain separate.

## 5. Exact bounded checks

Run python3 scripts/rh_interior_anchor_incidence_check.py. The replay uses only rational synthetic finite products and finite secular-polynomial signs. It does not solve a CCM eigenproblem, establish actual signs, or certify the analytic theorem. The analytic proof is above. Replay counts are recorded separately in exact-head PR evidence.

Boundary: INTERIOR_ANCHOR_EQUIVALENT_TO_PAIRED_ZERO_ENERGY__CONDITIONAL_SIGN_SECTOR_COLLAPSE__COEFFICIENT_INCIDENCE_NECESSITY__ACTUAL_CCM_FAMILY_OPEN.
