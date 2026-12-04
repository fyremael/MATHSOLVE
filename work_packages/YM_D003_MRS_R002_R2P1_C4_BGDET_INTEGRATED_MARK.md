# YM-D003-MRS-R002-R2P1-C4 — integrated background determinant mass mark

| Field | Result |
|---|---|
| Result status | Proved one-sided continuum constant-background Gaussian trace bound with explicit quadratic subtraction in the Feynman specialization; precise finite-mode resonance obstruction |
| Conditional on | Source VI constant-background algebra in Feynman gauge, fixed radial cutoff with infrared support floor k>0, common mass insertion into the supported inverse covariance, nonnegative mass parameter, continuum momentum integration |
| Strongest supported claim | Shifted spectral zeros need not obstruct the integrated single mass mark in four dimensions. Subtraction of the explicit quadratic Taylor term gives a UV-uniform remainder, including noncommuting constant SU(2) backgrounds. |
| Not claimed | Actual MRS homothetic finite-volume determinant derivative, cancellation of running counterterms, two-sided admissible mass interval, C4/C5 closure, physical mass gap |
| Support-route class | Conditional analytic estimate and negative result, supporting exact finite verification |
| Foundation | Classical Hermitian matrix inequalities and Lebesgue momentum integration; actual finite-volume supported chart remains unresolved |
| Certification | Provisional native research, not independent certification |
| First executable step | Establish the translated-cutoff/finite-mode comparison for the actual MRS relative determinants and the quadratic counterterm derivative; verify support and signs for the common mass parameter. |

Exact Solve admission base 32c1176aeb990babcac0e00af2439e4948d235f6; derivation and replay base 701ce74bc8548d21109f4213af4dd4b95e4874ba. Compared intervening seven commits; only HC, BSD and NS records changed, no YM or governance changes. Consumes PR 1435 (forest ancestor), PR 1429 (anisotropic moment), PR 1426 (transport), PR 1421 (ordinary gauge mark). Source Forge 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45. No change to controller.

## 1. Exact source interface and scope

Reopened MRS, CMP 155 (1993) 325–383, DOI 10.1007/BF02097397, [author-uploaded rendering](https://www.researchgate.net/publication/251358884_Construction_of_YM_4_with_an_infrared_cutoff), VI.1–3 pp. 368–369, VI.6–13 pp. 370–372, VI.14–19 and Appendix A. VI.1 combines the background Gaussian determinant to power -1/2, the FP determinant, the remaining counterterms and constant-background curvature action. Normalization is relative to zero background. VI.2/9 gives the 12-dimensional BF block, reducing at zeta=1 to four identical three-dimensional color matrices I+psi(P^2-p^2 I), with psi=kappa(p^2)/p^2. VI.6–8 identifies Hermitian P_mu through D_mu=i P_mu, P_0=p_0 I in axial background, and K_FP=-partial D. VI.13 gives its normalized three-dimensional determinant. VI.14 uses continuum radial integration; VI.16–17 compare unmarked quadratic terms with III. Appendix A.27–29 discusses homothetic positivity comparison and shifted spectral zeros for aligned backgrounds, and calls for translated cutoffs around them. The HTML equations are imperfectly rendered; the Feynman specialization above is explicit in VI.14 and Appendix A. No exact source PDF byte lock or independently reviewed reconstruction of the general-gauge formula is claimed.

Here work on the Feynman block, not the homothetic gauge parameter required for the full construction. Fix background b_mu=g B_mu (canonical adjoint normalization, b_0=0), b=(sum |b_mu|^2)^(1/2), and H_mu=i[b_mu cross] Hermitian on C^3; changing the overall sign of H_mu just reverses the shift. Write P_mu=p_mu I+H_mu and S=sum P_mu^2. Thus the normalized source block is Q_b/p^2 with
$$
Q_b=(1-\kappa)p^2 I+\kappa S .
$$
Use fixed radial 0<=kappa<=1, zero for |p|<k and outside a finite UV cutoff, k>0. This support hypothesis is an explicit model of a fixed-IR continuum integral, not a claim about all actual MRS localization cutoffs. Define a mass coefficient tau by adding tau I to the supported inverse covariance p^2/kappa+S-p^2 I, hence Q_b(tau)=Q_b+tau kappa I on the support. Zero support contributes zero. This is the explicit common mass mark in this chart; the actual source running b_rho and its sign/scale are still to be identified. Do not confuse this tau with the background ratio y/x used in VI.14. At fixed b, coupling, gauge, cutoff and FP parameters, the FP operator has no explicit tau insertion in this model. The ordinary fixed-gauge reference coefficient of PR 1421 is different: the covariant background kinetic block here is not the ordinary Hessian with fixed ordinary gauge fixing.

## 2. Shifted zero: a uniform integrated bound

For each mu, H_mu has real eigenvalues in [-b,b] (for SU2 they are 0,+/-|b_mu|). Let L be the Cartesian product of the negatives of these spectra, at most 81 points in R^4 (at most 27 with b_0=0). For any unit color vector v,
$$
\langle v,Sv\rangle=\sum_\mu\|(p_\mu I+H_\mu)v\|^2
\ge \operatorname{dist}(p,L)^2.
$$
This uses the spectral theorem separately for each Hermitian matrix, so no commutativity is needed. The inequality need not locate the true zeros: it gives a finite containing set of possible zeros. Convexity of the scalar reciprocal, or the simpler minimum bound, gives for almost every p
$$
\operatorname{Tr}Q_b^{-1}\le
3\left(\frac{1}{|p|^2}+\sum_{a\in L}\frac{1}{|p-a|^2}\right).
$$
Indeed Q_b >= min(p^2,dist(p,L)^2) I. The same holds for Q_b(tau) for tau>=0. For any center a the integral of |p-a|^-2 over |p|<=R is <= C R^2: if |a|<=2R translate into the ball of radius 3R; otherwise |p-a|>=R and use the volume of the ball. For R>0,
$$
\int_{|p|\le R}\operatorname{Tr}Q_b(tau)^{-1}d^4p\le C R^2,
$$
uniform in b,kappa,UV cutoff and tau>=0. Finitely many zero points are disregarded in Lebesgue integration; they cannot be disregarded in a discrete sum. The same continuum bound extends to any 12-dimensional positive unnormalized block admitting Q_b^general >= c[(1-kappa)p^2 I+kappa S tensor I_4] with c>0 uniform; Appendix A.27 motivates checking this comparison in the actual chart, not assuming it. The trace coefficient in the general gauge is not computed here.


## 3. Marked quadratic coefficient and UV subtraction

For the relative Gaussian log factor in the chosen chart, at tau=0 the single mass derivative density is
$$
D_b(p)=-2\kappa\left(\operatorname{Tr}Q_b^{-1}-3/p^2\right).
$$
The factor -2 combines four Lorentz copies and the Gaussian -1/2 exponent. The free denominator mark is included. At nonnegative tau replace both inverse blocks by their tau-deformed versions (reference scalar p^2+tau kappa). The trace formula and the integrated bound justify the right derivative of the log ratio at zero on each finite continuum cutoff by dominated convergence of difference quotients; positivity at a.e. p suffices. It does not justify a two-sided variation through a zero.

Let V=2 sum p_mu H_mu and U=sum H_mu^2, so Q_b=p^2 I+kappa(V+U). Then Tr V=0, Tr U=2b^2, spherical average Tr V^2=2p^2 b^2. The even-in-p quadratic Taylor part of Tr Q_b^-1-3/p^2 is
$$
-\kappa\operatorname{Tr}U/p^4+\kappa^2\operatorname{Tr}V^2/p^6.
$$
Thus after angular averaging (denoted brackets), the quadratic term of D_b is
$$
T_2 D_b(r)=4\kappa(r^2)^2(1-\kappa(r^2))b^2/r^4.
$$
In particular this coefficient is zero on the plateau kappa=1 and nonnegative in transition, unlike the ordinary-gauge reference mark. The cancellation is between two background covariant-Laplacian terms in this chart, not a cancellation of the entire MRS marked mass equation. If the mark is instead H=I in Q_b itself, the outer kappa is absent and the coefficient is 4 kappa(1-kappa)b^2/r^4; the difference matters.

For r>=8b>0, norm kappa(V+U)/r^2 <= 2b/r+b^2/r^2<1/2. Expand the inverse as an absolutely convergent geometric matrix series. Under p->-p, V changes sign, U does not. Average the two signs, remove the quadratic terms, and bound all remaining terms: degree >=4 in b/r. Concretely the second-order U^2 term, third-order terms with two V and one U or three U, and the geometric tail of order >=4 have norm <= C(b/r)^4. Thus
$$
|\langle D_b\rangle-T_2 D_b|\le C b^4/r^6
$$
uniform in the cutoff profile. Integrate r^3 dr for r>=max(k,8b); the contribution is <= C b^4/max(k,8b)^2. For k<=r<8b use the integrated inverse estimate of Section 2 and bound the quadratic subtraction by C b^2 integral_k^(8b) dr/r. The resulting UV-uniform subtracted single-mark density integral obeys
$$
\left|\int (D_b-T_2 D_b)\,\frac{d^4p}{(2\pi)^4}\right|
\le C\begin{cases}
b^4/k^2,&8b\le k,\\
b^2[1+\log(8b/k)],&8b>k .
\end{cases}
$$
The subtraction is radial; angular integration is done before the estimate, which is not an absolute bound on the anisotropic angular quadratic coefficient. If desired subtract the full direction-dependent quadratic term before absolute integration, using the same even symmetrization. At b=0 the integral is zero. Constants are independent of UV depth. A normalized box mass mark tau=k^2 m multiplies this density by k^2 |Delta|; the resulting cost is bounded by C |Delta| k^4 (b/k)^2[1+log_+(8b/k)] (or the quartic small-field expression). This is a polynomial/logarithmic price in background size, not a uniform bounded activity by itself. To absorb it one needs a source-proved retained stability weight or background integration estimate, especially for the unbounded b variable.



## 4. Combined derivative and the exact counterterm boundary

In action sign conventions write the relative factor on a common fixed chart as Gaussian ratio times FP ratio times exp(-U_ct(B,tau)-U_cl(B,tau)); normalize every factor at B=0. At a nonzero FP factor, differentiate its log absolute value if a signed determinant is used. At fixed background/coupling/gauge/cutoff and classical action, the explicit FP and classical derivatives are zero in the chosen mass deformation. Then the combined logarithmic derivative is the integrated D_b times box volume minus partial_tau U_ct, with a possible extra derivative if the chart or any running coefficient changes. In the reference chart the quadratic derivative needed to remove T_2 is exactly
$$
\partial_\tau U_{ct,2}=|\Delta|\, b^2\int 4\kappa^2(1-\kappa)|p|^{-4}\,d^4p/(2\pi)^4 .
$$
This is the compensating derivative in the *defined model*, not the value of the actual MRS counterterm derivative. The source VI.16–17 matches unmarked terms; that matching cannot be differentiated off the stated massless slice without establishing the relevant family. In particular the actual t A^2/2 action may also contribute an explicit background mass term, and moving lower-scale coefficients contribute their chain-rule marks. Do not count the bare mass twice or infer that the source has the derivative prescribed by this reference subtraction. The quartic counterterm derivative, gauge normalization and moving cutoff terms still require the actual coupled flow. FP zeros need direct product differentiation instead of a logarithmic formula; no claim of positivity of the signed FP factor.

## 5. Discrete resonance is a genuine separate obligation

For an aligned constant background, the three covariant-Laplacian eigenvalues are p^2, |p+a|^2, |p-a|^2 for a spatial vector a (a_0=0). At a nonzero periodic momentum p=a on an exact kappa=1 plateau, the last eigenvalue is zero. A positive tau regularization then gives one eigenvalue tau, and its inverse contributes 1/tau. The reference inverse is finite. No uniform pointwise or discrete trace estimate follows from the continuum bound. Even near such a mode, one cannot replace the lattice sum by a radial integral without a separate comparison or exclude the mode without recording the changed chart. For this collinear plateau model the FP eigenvalues are p^2,p^2+p dot a,p^2-p dot a. At p close to a along the same ray, a single FP factor vanishes linearly, whereas the BF ratio to power -1/2 has four Lorentz copies and hence a fourth-order inverse distance singularity at tau=0. A single FP zero does not in general remove the divergence in the naive per-mode product. This is a restricted algebraic warning, not a claim that the actual MRS translated-cutoff construction leaves that mode untreated. Appendix A.27–29 explicitly discusses translated zeros and cutoffs; the remaining task is to implement those source cutoffs on the same supported determinant chart and establish a mass-uniform bound for the *combined* derivative, including finite-volume normalization. A one-sided continuum derivative also does not give the negative mass direction required for a general tuning interval.

## 6. Trust quartet and proof debt

**Proved:** finite-set lower spectral bound, uniform integrated single-mark estimate, explicit quadratic Feynman-background coefficient, UV-uniform subtracted remainder and discrete plateau resonance obstruction under stated assumptions. **Checked:** 192 exact PSD comparisons, 16 angular trace identities, 128 discrete regularization cases. **Open:** actual source mass-coordinate transfer, homothetic block bound on the localized chart, finite-mode treatment, running counterterm/FP derivatives and ancestor budget, two-sided admissibility and C4 flow. **External verification:** independent source/analytic review before promotion.

| Debt class | Node | Completion criterion |
|---|---|---|
| SEMANTIC_CORRESPONDENCE | BGDET | common supported actual VI BF/FP and counterterm chart, exact mass mark and source sign |
| ANALYTIC_ESTIMATE | BGDET | cutoff and periodic-mode estimate near translated zeros with relative trace uniform in depth; general homothetic comparison |
| MISSING_LEMMA | C4-MARK | actual combined derivative including running counterterms, FP/gauge/chart terms and retained ancestor suppression |
| MISSING_LEMMA | C4-FLOW | actual weighted Jacobian and bounded marginal reference transport |
| UNPROVED_BRIDGE | C4-BRIDGE/C5 | admissible interval and bracket, exact bare map and combined stability |
| EXTERNAL_SOURCE | BGDET | independently inspect exact source formula, including translated cutoff and finite-volume conventions |

Reader exercise: compare the continuum integral of 1/|q|^2 over a ball with a single lattice point at q=0 regularized by tau. Then use the quadratic coefficient 4 kappa^2(1-kappa) to explain why an interior plateau calculation alone cannot match the complete cutoff transition. The artificial mass dial in this argument is not the physical spectral gap.

Replay CONTROL capture 043483c8153f4f3d84837944c957a8fb, output SHA256 e6c94c68de1261a52239532ed25b36d35b967f4a0a305138aa7b793cc40e69b7. Exact SymPy Hermitian principal minors for 16 noncommuting constant backgrounds, four momenta and three cutoff weights; 16 trace moment identities and 128 Fraction resonance checks. The arithmetic does not certify the continuum estimates or actual MRS graphs. Bounded CPU only.

First executable step: reconstruct the support and translated zero treatment of IV/V.2 and Appendix A.27–29 in the VI relative determinant, and determine whether the actual normalization permits a uniform discrete/continuum marked trace estimate on an admissible mass interval. Isolate the matching quadratic running-counterterm derivative rather than impose the model value. No C4/C5 completion, continuum/OS/IR removal or physical gap claim.
