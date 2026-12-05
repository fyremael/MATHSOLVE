# YM-D003-MRS-R002-R2P1-C4 — interacting resonant valley and norm-quartic mass response

| Field | Result |
|---|---|
| Result status | Proved exact charged resonant restriction of SU(2) curvature, divergence of the curvature-only amplitude integral at zero mass, and sharp two-sided interacting mass-response estimates with retained norm quartic |
| Conditional on | Aligned constant axial background, retained periodic charged resonant pair, finite real amplitude chart, fixed positive norm-quartic coefficient and positive Lebesgue weight in the isolated sector |
| Strongest supported claim | Yang–Mills curvature alone fails to control the resonant amplitudes even after integration transverse to its commuting valleys. A retained norm quartic repairs integrability and gives explicit mass derivative scaling; the response is controlled by the weak norm quartic or the background-induced quadratic term, not the stronger commutator quartic. |
| Not claimed | Actual MRS determinant replaced by this interacting integral, full conditional measure estimate with other modes/FP signs, counterterm retention after subtraction, source mass bracket, C4/C5 closure or physical gap |
| Support-route class | Conditional analytic estimate and exact negative result, finite algebra verification |
| Foundation | Classical SU(2) cross-product curvature, finite-dimensional Lebesgue integration and real analysis |
| Certification | Native provisional research; no independent certification |
| First executable step | Prove that the actual mixed-mode localized action and cutoff retain a positive norm-quartic or alternative coercive budget for the charged resonance, with the FP factor and normalization treated in the same chart. |

Admission base 5ba0963361f551c2ef8dc2d7ffb8ddb818fbe65e; derivation/replay base e5ceb53cf89c125cb6b6d3ffdf8c2d15081c3724. Compared intervening one commit: PNP-ABOVE WP63 only, no YM dependency changed. Consumes PR 1444 finite-volume mark (f9120efb3128ea42655b439021945d918c4ee572), PR 1439 integrated mark, PR 1435 forest ancestor, PR 1426/1429 coupled transport. Protected Forge source authorities 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45. Controller remains C4 authorized, not closed.

## 1. Source interface: do not confuse two quartics

Reopened Magnen, Rivasseau and Seneor (MRS), CMP 155 (1993), 325–383, DOI 10.1007/BF02097397, [author-uploaded full text](https://www.researchgate.net/publication/251358884_Construction_of_YM_4_with_an_infrared_cutoff). Source II.21b allows zero temporal frequency in the lowest temporal slice. V.A pp. 357–358 identifies shifted zeros for aligned backgrounds; Appendix A.27–29 gives the reslicing comparison. III.6–7 obtains a stabilizing independent norm-quartic counterterm by choice of cutoff; IV.1 pp. 353–354 identifies positivity of curvature and positive definiteness of this norm quartic in the initial finite-cutoff integral, but distinguishes their field-size control and the contribution of axial positivity. IV.4–5 and following discussion separates covariant quadratic forms, residual interactions and localized large-field factors. V.E/VI.1 associates the uncancelled background norm and curvature terms with a relative BF/FP determinant, not the interacting fluctuation integral derived below. The HTML is not a byte-locked PDF; exact running coefficients and off-critical normalization remain separate. In particular, allowing p0=0 in a slice is not proof that every shifted zero is retained by the complete determinant chart.

The critical question is whether the original action can regularize the resonant amplitudes without a fictitious Gaussian floor. Curvature alone is degenerate; the independent norm quartic can repair that degeneracy if it survives the required local subtraction/normalization. The following is an exact restriction of the canonical curvature and norm operators, followed by a theorem for their isolated positive amplitude measure. It is not a derivation of an unrestricted interacting sector factor for the complete MRS construction.

## 2. Exact real charged resonant amplitudes

Use the canonical convention F_mu,nu=partial_mu A_nu-partial_nu A_mu+g A_mu cross A_nu, action integral sum_mu,nu |F_mu,nu|^2/4. Let B_mu=B_mu^3 e3, B_0=0, constant, and a_mu=g B_mu^3. Suppose a is a nonzero permitted periodic spatial momentum (so both +/-a real Fourier partners are present). Let R(x) rotate color about e3 through angle -a dot x; then D_mu(B) R(x)v=0 for constant v. For d=3 spatial components (axial fluctuations with A_0=0), or d=4 in the ordinary Feynman reference chart, set
$$
A_\mu(x)=R(x)(X_\mu e_1+Y_\mu e_2),\quad X,Y\in\mathbb R^d.
$$
The full field is B+A, with F(B)=0 and D(B)A=0. Its curvature is g R(x)((X_mu Y_nu-X_nu Y_mu)e3), so its action restricted to the resonant amplitudes is exactly
$$
\frac{|\Delta|g^2}{2}|X\wedge Y|^2,\qquad
|X\wedge Y|^2=|X|^2|Y|^2-(X\cdot Y)^2 .
$$
The background covariant gauge condition D(B) dot A vanishes as well. This is the full curvature restricted to this family, not a perturbative quartic truncation. Norm squared is pointwise |B+A|^2=|B|^2+|X|^2+|Y|^2, since B is along e3 and the fluctuation perpendicular. Thus an action norm term a_ct |B+A|^4/24 contributes (after subtracting its background-only constant)
$$
|\Delta|\frac{a_{ct}}{24}\left[S^2+2|B|^2 S\right],\quad S=|X|^2+|Y|^2.
$$
A mass term tau |B+A|^2/2 contributes |\Delta| tau S/2 plus background constant. All coefficients here are induced action signs, positive a_ct is stabilizing. At exact resonance p0=0, a bare axial temporal gradient gives no coercivity on this subspace. A cutoff excluding the pair or a nonconstant background changes the restriction. No assumption that the full MRS FP factor is positive on it.

The curvature quartic is exactly zero whenever X and Y are parallel. This is an actual commuting flat direction in this reference family (F=0), not merely a lower bound that loses positivity. The existence of such a ray does not by itself prove divergence of the full amplitude integral; the transverse volume has to be counted.


## 3. Sharp amplitude integral theorem

For alpha,beta>=0, mu real and integer d>=2 define
$$
Z_j(\alpha,\beta,\mu)=\int_{\mathbb R^{2d}} S^j
 e^{-\alpha |X\wedge Y|^2-\beta S^2-\mu S}\,dX\,dY,
\quad j=0,1,2,\ldots .
$$
Assume beta>0 and mu>=-K sqrt(beta) for fixed K>=0; alternatively beta=0, mu>0. Define
$$
L=(\sqrt{\beta}+\max(\mu,0))^{-1/2},\quad A=\alpha L^4.
$$
For each fixed j there are positive finite constants c,C depending only on d,j,K such that
$$
c L^{2d+2j}(1+A)^{-(d-1)/2}
\le Z_j\le
C L^{2d+2j}(1+A)^{-(d-1)/2}.
$$
These bounds are uniform in alpha,beta,mu on the stated domain, including alpha=0.

Proof: by symmetry split into |X|>=|Y| and its reverse (equal norm boundary measure zero). Write X=r n, n on the unit sphere; Y=t n+z, z perpendicular to n. Then S=r^2+t^2+|z|^2, r^2<=S<=2r^2 in the sector, |X wedge Y|^2=r^2|z|^2, measure |S^(d-1)| r^(d-1) dr dt dz. Integrate |t|<=r and z in ball radius r, bounding the transverse Gaussian by C min(r^(d-1),(alpha r^2)^(-(d-1)/2)), interpreting the latter as infinity when alpha=0. For mu>=0 use exp(-beta r^4-mu r^2), and at least one of beta L^4>=1/4 or mu L^2>=1/2 holds. For mu<0, L=beta^-1/4, and use exp(-beta r^4+2K sqrt(beta) r^2). In either case scaling r=L u yields an integrable uniform radial envelope with all fixed positive moments. If A<=1 use the volume bound, obtaining Z_j<=C L^(2d+2j); if A>=1 use the transverse Gaussian bound, giving Z_j<=C alpha^(-(d-1)/2) L^(2+2j). These combine to the stated upper bound.

For a lower bound restrict r in [L,2L], |t|<=r/2 and |z|<=min(r/2,1/(sqrt(alpha) r)) with the latter interpreted as infinity at alpha=0. This subset satisfies |Y|<=r. Here alpha r^2 |z|^2<=1, beta S^2 and mu_+ S bounded by constants since beta L^4<=1 and mu_+ L^2<=1. The negative mu term only increases the integrand. Also S^j>=L^(2j). The radial measure and t-width give factor of order L^(d+1), while the z-ball gives L^(d-1) min(1,A^(-(d-1)/2)), with fixed constants. This proves the lower bound, and hence the theorem.

**Curvature-only obstruction.** If beta=mu=0 and alpha>0, choose r>=max(1,alpha^-1/4), |t|<=r/2 and |z|<=min(r/2,1/(sqrt(alpha)r)). The exponential is bounded below, and for r sufficiently large the radial integral is bounded below by c alpha^(-(d-1)/2) integral r dr. It diverges, for every d>=2; the transverse suppression does not save it. With mu<0 and beta=0 the same domain has exp(|mu|r^2) growth and diverges. At alpha=0 divergence is immediate. For beta=0, mu>0, fixed alpha>0 and mu decreasing to zero the theorem gives Z_0 comparable to alpha^(-(d-1)/2)/mu and Z_1/Z_0 comparable to 1/mu. Thus even unrestricted nonperturbative integration of the commutator quartic alone leaves a singular mass response.



## 4. Signed mass response and actual coupling price

For the positive isolated measure normalized by Z_0 the two-sided bounds yield
$$
c_j L^{2j}\le E[S^j]\le C_j L^{2j}.
$$
For beta>0 the log partition function is differentiable in mu on every compact real interval by dominated convergence, and
$$
-\partial_\mu\log Z_0=E[S]\asymp (\sqrt\beta+\mu_+)^{-1},\qquad
0\le\partial_\mu^2\log Z_0=\operatorname{Var}(S)\le C L^4 .
$$
The estimates hold for mu>=-K sqrt(beta), and for beta=0, mu>0 locally. When alpha>>beta and |mu|<=K sqrt(beta), Z_0 is of order alpha^(-(d-1)/2) beta^(-1/2), while E[S] is of order beta^(-1/2). The much stronger curvature quartic does not improve the order of the normalized mark. Splitting mu into mu+f in the reference quadratic and multiplying the unnormalized density by exp(f S) recovers exactly Z_j(alpha,beta,mu), without Neumann smallness when beta>0. A normalized Gaussian chart requires its normalization to be retained.

Set X_phys=k X, Y_phys=k Y, B_phys=k Bhat, W=|Delta|k^4 and m=tau/k^2. In the isolated action of Section 2,
$$
\alpha=Wg^2/2,\qquad \beta=W a_{ct}/24,\qquad
\mu=Wm/2+2\beta|\widehat B|^2 .
$$
The background-only constant is removed; its explicit mass derivative belongs to the combined background factor. At fixed other parameters,
$$
-\partial_m\log Z_0=\frac W2 E[S]\asymp
\frac{W}{\sqrt\beta+\mu_+}.
$$
The unnormalized derivative is -(W/2) Z_1. Conditional on the retained a_ct comparable to g^4 (NOT established after running subtractions), without the positive quadratic cross term the signed mass radius sufficient for the estimate is of order g^2/sqrt(W) and the mark of order sqrt(W)/g^2. With the cross term and |Bhat| comparable to 1/g, mu at m=0 is of order W g^2; for W>=1 it dominates or matches sqrt(beta), so the mark is of order g^(-2). This persists on |m|<=c g^2 with sufficiently small c relative to the retained cross coefficient. More generally the lower endpoint must obey Wm/2+2beta|Bhat|^2>=-K sqrt(beta). These orders refer to the log factor per amplitude block, not a trace density or Jacobian. Without the cross term, h comparable to k and h_0/h comparable to g give W of order g^(-1) up to constants, mark of order g^(-5/2) per box (g^(-3/2) after division by W). Integrability alone does not prove small feedback.

A separately retained ancestor factor exp(-c/g^delta) would absorb these polynomial costs while retaining half its exponent, likewise for fixed higher moments. This does not establish the actual reserve, number of resonances or graph multiplicities.

## 5. Mixed-mode absolute estimate

Suppose on a fixed periodic region B, the resonant A and residual U are mutually orthogonal in real L2 (the resonant pair has nonzero momentum and U omits it and the background). In physical units set S=|X|^2+|Y|^2 and T=|B|^2+|Delta|^(-1)||U||_2^2. Cauchy-Schwarz gives
$$
\int_\Delta |B+A+U|^4 dx\ge |\Delta|(S+T)^2,
$$
because the integrated squared norm is exactly |Delta|(S+T). The positive norm quartic supplies beta S^2+2 beta T S+beta T^2 in dimensionless variables, even if mixed curvature terms preclude a separate commutator bound. For a separately established lower bound on the actual action
$$
\mathcal S(B,A,U;m)\ge \beta S^2+\mu_U S+V(B,U;m),
$$
with beta>0 and mu_U>=-K sqrt(beta), the absolute unnormalized resonant integral with mark (W/2)S is bounded by C exp(-V) (W/2) L_U^(2d+2), where L_U=(sqrt(beta)+max(mu_U,0))^-1/2. This uses Section 3 with alpha=0. A polynomial factor bounded by P(B,U)(1+sqrt(S))^D costs a finite larger moment order and thus another polynomial in L_U, times exp(-V)P. Remaining integrals, coefficients and polynomial degree still need uniform control. This inequality itself is independent of the residual mode-space dimension.

Actual MRS includes FP factors that can be signed or vanish, cutoffs, gauge averaging, subtractions and relative normalization. An absolute upper bound gives no lower bound for a signed partition integral or even a positive conditional normalization. Section VI's background-only norm quartic multiplying a Gaussian determinant is not equivalent to integrating the resonant amplitudes with the norm quartic. An exact split and compensation of the original localized measure would be needed. The normalized estimate in Section 4 is restricted to its positive isolated chart.

## 6. Trust quartet and proof debt

**Proved:** exact resonant curvature and norm restriction; divergence of curvature-only amplitude integral including transverse volume; sharp two-sided partition/moment theorem and signed mass response; exact compensation in positive chart; mixed-mode norm-quartic absolute bound. **Checked:** 800 rational rotation/wedge checks, 200 commuting valley controls, 32 coupling-scale checks. **Open:** actual source resonant pair support, retained norm coefficient and cross term, mixed-mode conditional/absolute factor, FP and background normalization, coupling allocation and mass tuning. **External verification:** independent analytic/source-semantic review.

| Debt class | Node | Discharge criterion |
|---|---|---|
| SEMANTIC_CORRESPONDENCE | BGDET | exact resonant pair support and localized integration/normalization, not replacement of VI by a model |
| ANALYTIC_ESTIMATE | BGDET | retain norm-quartic coercivity after gauge/forest compensation; bound mixed residual action and FP factors with coupling/volume charges |
| MISSING_LEMMA | BGDET/C4-MARK | actual combined marked relative normalization and ancestor reserve accounting, background constant and coefficient derivatives |
| MISSING_LEMMA | C4-FLOW | actual weighted blocks, marginal reference evolution and diagonal normalization |
| UNPROVED_BRIDGE | C4-BRIDGE/C5 | invariant nonlinear interval/bracket, bare map and full background stability |
| EXTERNAL_SOURCE | BGDET | independent primary-source check of support and normalization |

Reader exercise: take X=r n and Y=t n+z. The curvature only sees z, whose typical width is 1/(sqrt(alpha) r). With |t| of order r the radial density grows like r. A norm quartic cuts off the valley at r of order beta^-1/4, so the mass insertion is of order beta^-1/2. Compare with the positive quadratic cross term proportional to beta|Bhat|^2.

Replay CONTROL capture 9862a07a355c4bcf9a180e29ef861e94, output SHA256 fc3a06cce1f8337c8571bd48906a50ffcf180b64ca3c4b83e7392804de5c49a5. Fraction arithmetic for d=3,4, rational rotations, Gram determinant/wedge identity and parallel decomposition, commuting controls and coupling scales. Checks algebra, not actual source graphs or analytic integration proof. One bounded CPU run.

First executable step: derive the exact localized finite-cutoff split of the resonant pair in the actual IV/V action, track the stabilizing norm quartic and mixed terms through V.E/VI normalization and counterterm cancellation, and either establish retained coercivity with residual absolute FP/ancestor budget or exhibit the first specific constructor where that budget is lost. Background-only stability is not the needed fluctuation estimate. C4/C5 open; no continuum, OS, IR removal or physical mass gap claim.
