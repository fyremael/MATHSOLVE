# YM-D003-MRS-R002-R2P1-C4 — finite-volume translated-zero response

| Field | Result |
|---|---|
| Result status | Proved rectangular-lattice resolvent majorant with explicit isolated-mode cost and signed auxiliary-floor criterion; exact restriction obstruction for the literal unlifted plateau model |
| Conditional on | Constant-background covariant Laplacian comparison, periodic rectangular momentum chart, fixed support, a positive spectral floor for a two-sided mass mark; reference Feynman normalization for explicit UV subtraction |
| Strongest supported claim | The resonant part of a four-dimensional finite-volume trace has a separate anisotropic price. A positive auxiliary floor gives an explicit two-sided admissible interval, but a slice translation with its cutoff-difference error does not itself supply that floor. |
| Not claimed | A uniform derivative of the actual MRS VI factor, equivalence of a modified Gaussian chart with the construction, exact mass tuning, C4/C5 closure or physical mass gap |
| Support-route class | Conditional analytic estimate and negative result, exact finite regression checks |
| Foundation | Classical lattice counting, Hermitian matrix inequalities, finite determinants and smooth cutoff integration |
| Certification | Provisional native research; not independent certification |
| First executable step | Decide whether the source's added/subtracted positive quadratic term or an explicit separate treatment of the temporal zero sector yields a usable supported Gaussian chart; derive the combined derivative including the compensating interaction and test the actual mass interval. |

Exact Solve admission base 71a2c94d6ef0c6fe41589e32227168e874fbe098; derivation and arithmetic replay base fbe1ebb9b59180deea499ac35e2020410ae49bd3. Compared intervening five commits; HC, RH and NS research and worker-queue validation changed, no YM proof dependency changed. Fresh admission checks required. Consumes PR 1439 integrated mark, PR 1435 forest ancestor, PR 1429 anisotropic moments and PR 1426 transport. Source Forge 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45. Controller unchanged.

## 1. Source reinspection and the exact limitation of V.2

MRS, CMP 155 (1993) 325–383, DOI 10.1007/BF02097397, author-uploaded [HTML rendering](https://www.researchgate.net/publication/251358884_Construction_of_YM_4_with_an_infrared_cutoff), II.13–16 pp. 331–332, V.B/V.2 pp. 358–359, V.E p. 368, VI.1 pp. 368–369, A.27–29 pp. 382–383. The source prescribes a cutoff with an interior unit plateau, introduces an added/subtracted positive quadratic term proportional to a scale-dependent coupling squared times p^2, and uses a background-dependent homothetic covariance. V.2 replaces a specified range of ordinary slices associated with a large-field ancestor by translated slices plus a cutoff difference E, also associated with that ancestor. A.27 supplies a covariant-Laplacian comparison for homothetic kinetic forms; A.29 concerns spatial decay of the resliced propagator. VI.1, however, describes a normalized BF/FP determinant product and the uncancelled counterterms for constant background on a region, with periodic boundary conditions as an example, and VI subsequently evaluates continuum integrals. V.E explicitly treats the small positive auxiliary quadratic term as recombinable with a corresponding counterterm. The exact support chart and derivative of that recombination off the critical slice are not specified by the inspected passages. The source IR factors described around VI.1 do not, in the available rendering, establish exclusion of every shifted resonant mode on the periodic chart. The HTML math is imperfect and is not a byte-locked primary PDF.

For a scalar illustration, at fixed background let an ordinary cutoff w decompose as v+E, with v the translated slice sum. At a resonant point where v=0 and w>0 the entire coefficient E=w is left over. For a positive regulator tau and a zero kinetic eigenvalue, v/tau+E/tau=w/tau, and the same identity holds for the mass derivative with denominator tau^2 and negative sign. This proves that changing the slicing while keeping the error term cannot regularize the full inverse by itself. The statement does not identify the actual treatment of E in MRS. A bound on the ordinary translated propagator cannot be assigned to E without an additional argument. No deletion of modes or change of integration chart is authorized by a partition identity.


## 2. Rectangular finite-volume counting lemma

Write the momentum lattice as
$$
\Lambda=h_0\mathbb Z\times h\mathbb Z^3,\qquad 0<h_0\le h,\qquad v=h_0 h^3 .
$$
In a periodic box the mesh values are 2 pi divided by the respective side lengths, so v/(2 pi)^4 equals inverse volume. The temporal mesh may be much smaller than the spatial mesh. For any center a=(a_0,a_sp), floor sigma>0, and ball radius R>0,
$$
v\sum_{p\in\Lambda,\ |p|\le R}\frac1{|p-a|^2+\sigma^2}
\le C\left[(R+h)^2+h^3\left(\sigma^{-1}+h_0\sigma^{-2}\right)\right].
$$
All constants are numerical, independent of shifts, mesh, and cutoff depth.

Proof: for u>0, split the one-dimensional shifted mesh into the at most three closest points within h_0 and the remaining distance shells of width h_0. For the former, h_0 sum <=3 h_0/u^2. For the latter, at most two points per half-open shell on the two sides, and monotone integral comparison gives <=2 integral_0^infinity dx/(x^2+u^2)=pi/u (a harmless larger constant handles endpoints). Thus h_0 sum_{n in Z} 1/((h_0 n-a_0)^2+u^2) <= C(1/u+h_0/u^2). Apply this with u=sqrt(|p_sp-a_sp|^2+sigma^2), extending the time sum to the whole line. There are only a bounded number of spatial mesh points within distance h of a_sp. They cost the second term in the bound. For the other points, r=|p_sp-a_sp|>=h>=h_0, so 1/u+h_0/u^2<=2/r. The weighted three-dimensional sum of 1/r over |p_sp|<=R, r>=h, is <=C(R+h)^2: if |a_sp|<=2(R+h), count distance shells of width h, with O((j+1)^2) points per shell by disjoint mesh cubes, and sum h^2 O(j+1) up to O((R+h)/h). Otherwise r>=R+h and the number of points is O((1+R/h)^3). This proves the claim. The near-center cost contains both the effectively continuous time-line contribution and the single-point resonance.

When a_0=0, a distinct estimate holds on the chart omitting all temporal zero modes, without a positive floor:
$$
v\sum_{\substack{p\in\Lambda, |p|\le R\\p_0\ne0}}\frac1{|p-a|^2}
\le C[(R+h)^2+h^3/h_0].
$$
In the near spatial part use h_0 sum_{n ne 0}(h_0 n)^(-2)=pi^2/(3h_0). Far spatial part is unchanged. For both inequalities the scale dependence cannot be discarded: if a_sp is an actual mesh point in the ball, the single resonant mode with a_0=0 contributes v/sigma^2 in the first case; the p_0=±h_0 modes give 2h^3/h_0 in the second whenever included. Omitting p_0=0 is a different chart and must not be inferred from omitting only the full Fourier zero mode. No boundary condition has been changed in the actual construction by this calculation.

For fixed background SU(2) with H_0=0, use PR 1439 spectral centers L, all with a_0=0, at most 27. Write S=sum_mu(p_mu I+H_mu)^2. Then S>=dist(p,L)^2 I. A positive block Q with lower bound c_0 min(|p|^2,dist(p,L)^2)I+sigma^2 I has trace inverse bounded by a constant times the sum of the corresponding shifted scalar resolvents (include the origin if needed). The lattice lemma applies with finite center multiplicity. This argument works also for noncommuting color matrices. A.27 motivates the same comparison for the homothetic kinetic block once its support and normalization are identified; it does not provide a spectral floor or an off-critical chart.

## 3. Two-sided mass interval and its cost

Reference chart: on a fixed finite momentum support |p|>=k>0 with kappa(p) in [0,1], take
$$
Q_B(p,\tau)=(1-\kappa)p^2 I+\kappa S+\gamma p^2 I+\tau\kappa I,\qquad
Q_0(p,\tau)=[(1+\gamma)p^2+\tau\kappa]I,
$$
where 0<gamma<=1. The positive gamma p^2 is a chosen auxiliary floor, inspired by but NOT identified with the MRS added/subtracted term. For |\tau|<=gamma k^2/2 the blocks are positive and
$$
Q_B(p,\tau)\succeq[\min(|p|^2,\operatorname{dist}(p,L)^2)+\gamma k^2/2]I .
$$
Consequently the low-momentum marked relative Gaussian trace, with normalized measure v/(2pi)^4 and factor -2 kappa as in PR 1439, is bounded in absolute value by C[(R+h)^2+h^3/(sqrt(gamma) k)+h^3 h_0/(gamma k^2)]. With h comparable to k, set sigma=sqrt(gamma) k/sqrt(2). The dimensionless isolated-mode cost relative to k^2 is O(gamma^(-1/2)+(h_0/h)gamma^(-1)). If gamma is comparable to g_i^2 and h_0/h is comparable to g_i, the cost is O(g_i^(-1)); if h_0/h is order one, the bound costs O(g_i^(-2)). These are estimates of one trace density, not a coupling-counted graph or the entire Jacobian. The normalized box volume must be retained. On the alternative p_0-ne-zero chart the low-mode price is O(h/h_0) in units of h^2, and a two-sided mass interval |\tau|<=h_0^2/2 follows for the covariant comparison (with its constant). Neither chart gives a coupling-independent mass interval when its floor shrinks. The nonlinear bracket must fit within the allowed interval; compare its actual required size, not just its asymptotic order.



## 4. UV-uniform subtracted discrete trace

Use the reference chart of Section 3 with a cutoff of finite support, symmetric under p->-p. Let q=(1+gamma)p^2+tau kappa, V=2 sum p_mu H_mu, U=sum H_mu^2, b^2=sum |b_mu|^2. Define
$$
D_B(p,\tau)=-2\kappa(\operatorname{Tr}Q_B(p,\tau)^{-1}-3/q),
$$
and subtract the full direction-dependent quadratic Taylor term
$$
T_B(p,\tau)=-2\kappa[-\kappa\operatorname{Tr}U/q^2+\kappa^2\operatorname{Tr}V^2/q^3].
$$
A rectangular lattice generally lacks four-dimensional rotational symmetry. Do not replace this subtraction by the continuum angular average. Its source-admitted local tensor correspondence must be proved before identifying the actual mass counterterm. On the signed interval q>=p^2, so at |p|>=8b the Neumann expansion with even symmetrization in p has remainder <= C b^4/|p|^6, exactly as in PR 1439. The bound is uniform in gamma and tau on the stated interval. Assume h<=C_0 k with C_0 fixed, as in a box-scale comparison. For R>=k, disjoint rectangular cells (diameter <=2h) give v times the count of modes of radius <=R bounded by C(R+h)^4. Sum dyadic annuli to obtain v sum_(|p|>=max(k,8b)) |p|^-6 <= C/max(k,8b)^2 and v sum_(k<=|p|<=R) |p|^-4 <= C(1+log(R/k)). The constants may depend on C_0, not h_0/h.

For b>0 the full subtracted relative trace consequently obeys
$$
\left|\frac{v}{(2\pi)^4}\sum_p(D_B-T_B)\right|
\le C\begin{cases}
 b^4/k^2,&8b\le k,\\
 b^2[1+\log(8b/k)]+h^3/\sigma+h^3 h_0/\sigma^2,&8b>k,
\end{cases}
$$
where sigma=sqrt(gamma/2) k. In the second case apply Section 2 in the low ball R=8b, include the free trace, and use |T_B|<=C b^2/|p|^4 there. In the first case only the high-momentum estimate is needed. At b=0 the relative mark vanishes. The finite-volume measure is inverse box volume; an actual logarithmic determinant derivative is the density times box volume. A derivative with respect to dimensionless mass multiplies by k^2. This supplies a signed-interval UV-uniform estimate with explicit isolated-mode and background costs, not by replacing the sum with an integral.

In a common chart with a general Hermitian homothetic block satisfying A.27-type comparisons plus a floor, the low-momentum resolvent argument applies by the spectral order of inverses. The UV subtraction coefficients above are Feynman reference coefficients only; derive the full homothetic Taylor jet separately. Likewise the proof does not calculate the derivative of any changing chart, FP normalization, or the uncancelled source quadratic counterterm.

## 5. Why the auxiliary term cannot simply be removed

On a commuting aligned background and an interior plateau take p=(0,h,0,0), background shift a=(0,h(1+delta),0,0), delta>0. In units h=1, the covariant Laplacian eigenvalues are 1,(2+delta)^2,delta^2. Four Lorentz copies and the BF determinant exponent -1/2 yield the normalized factor [(2+delta)^4 delta^4]^-1 in the Feynman case. The normalized ordinary FP factor is 1-(1+delta)^2. Hence the absolute product on that mode is exactly
$$
\frac{1}{\delta^3(2+\delta)^3}.
$$
The ghost zero is insufficient: the unlifted product diverges as delta approaches zero, and its explicit common mass mark has an additional delta^-2 relative singularity. For any fixed rectangular chart including the two modes +/-p on the unit plateau, excluding p=0, no other retained mode has a covariant zero or FP zero at this background: q_sp is a spatial lattice vector, and |q|^2=+/- q dot p implies q_sp=0 or +/-p, q_0=0. Other finite cutoff factors have finite nonzero limits (ordinary cutoff weights between zero and one preserve the strict inequality for the nonresonant modes). A fixed polynomial local counterterm exponent is finite at that background and cannot remove the pole. This is a negative result for the literal unlifted periodic plateau reference model, NOT a contradiction of the actual MRS combined stability lemma: its supported chart, translated error treatment, fake quadratic term, and other normalization details may differ. The source also evaluates a continuum integral, not this discrete product. In particular, no claim is made that the actual IR factor includes p_0=0 for this local determinant.

The auxiliary positive term supplies a concrete possible rescue, but the source adds and subtracts it. In a scalar Gaussian mode with eigenvalue delta^2+tau, write a positive split gamma>0 and Gaussian variance (delta^2+tau+gamma)^-1. The exact compensating expectation of exp(gamma x^2/2), when delta^2+tau>0, is [(delta^2+tau+gamma)/(delta^2+tau)]^(1/2). Its perturbative expansion parameter is gamma/(delta^2+tau+gamma), approaching 1 as the original eigenvalue tends to zero. It is not uniformly small; restoring the subtracted term as an unrestricted quadratic exponential simply restores the original pole. For negative original eigenvalue the Gaussian expectation diverges. A stabilizing nonquadratic interaction or a separate resonant-mode treatment could change this conclusion. Therefore any use of the positive floor requires explicit control of the compensating interaction in the *combined* factor, not an estimate for the lifted covariance alone.

This identifies the exact source-specific bottleneck: V.E treats the auxiliary term as recombinable with a counterterm, and VI states the stabilizing combined factor; neither fact alone supplies the marked estimate for the removed quadratic term on a mass interval. We must determine its actual finite-volume realization rather than select a convenient new regulator and silently equate the two theories.

## 6. Trust quartet and proof debt

**Proved:** anisotropic rectangular-lattice resolvent estimates, explicit signed mass interval for the lifted reference chart, UV-uniform subtracted discrete trace, exact unlifted plateau BF/FP resonance and auxiliary compensation obstruction. **Checked:** 80 temporal sum bounds, 108 signed mass-floor cases, 24 exact combined resonance scalings and 12 cutoff identities. **Open:** actual VI supported operator, temporal zero-mode treatment, fake-term and translated-error recombination, homothetic Taylor coefficients, running counterterms and mass bracket. **External verification:** source-semantic and independent analytic review.

| Debt class | Node | Completion criterion |
|---|---|---|
| SEMANTIC_CORRESPONDENCE | BGDET | exact finite-volume support, IR and translated cutoff, common mass normalization and auxiliary-term placement |
| ANALYTIC_ESTIMATE | BGDET | control resonant sector and compensating interaction on a signed interval, with box volume and ancestor reserve retained |
| MISSING_LEMMA | C4-MARK | actual combined homothetic Gaussian/FP/counterterm derivative and all marked graph budgets |
| MISSING_LEMMA | C4-FLOW | actual weighted blocks, marginal product bound, path-independent mass normalization |
| UNPROVED_BRIDGE | C4-BRIDGE/C5 | nonlinear invariant mass interval and root bracket, exact bare map and background stability |
| EXTERNAL_SOURCE | BGDET | independent primary-source equation and support check |

Reader exercise: compare sigma=k sqrt(gamma/2) in a box with h=k and h_0=g h, gamma=g^2, against an isotropic box with h_0=h. The former costs order 1/g and the latter order 1/g^2 in units of k^2. Explain why the mass interval still has radius order g^2 k^2 in both. Then compute the product [(2+delta)^4 delta^4]^-1 times |1-(1+delta)^2|: the ghost cancellation is insufficient in the literal unlifted chart.

Replay CONTROL capture 7abc5a0f4a024baa8b34729f37b1614d; output SHA256 5971cbb85bbd2f5fb7fd5e1c3902958d31eef4bbc7fa748dc154b676cd47e05d. Fraction arithmetic, finite temporal sums at shifted centers, signed floor estimates, BF/FP resonance identities and signed cutoff differences. This checks the algebra and selected finite inequalities, not actual MRS amplitudes, source equivalence or the general analytic theorem. Bounded CPU only.

First executable step: inspect IV.11 and V.E/VI.1 with the exact II.16 auxiliary quadratic term and low temporal slice conventions. Isolate the temporal zero modes in the local periodic determinant support (or prove exclusion). If the positive auxiliary term is retained, derive the combined marked stability bound for its compensating interaction, using the source large-field polynomial suppression rather than a nonuniform Gaussian Neumann expansion. If not, exhibit the actual alternative mode treatment. The finite-volume theorem above can be used only with its hypotheses verified. No C4/C5 closure, continuum construction, IR removal or physical mass gap claim.
