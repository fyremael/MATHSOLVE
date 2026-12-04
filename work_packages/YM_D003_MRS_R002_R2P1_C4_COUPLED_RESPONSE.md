# YM-D003-MRS-R002-R2P1-C4 — coupled five-channel mass-response Jacobian

| Field | Result |
|---|---|
| Result status | Proved reference one-loop response identity; conditional summable-remainder criterion; full MRS transfer open |
| Conditional on | Fixed IR regulator; ordinary Euclidean covariant-gauge reference rules; canonical real field coordinates; fixed isotropic compact shell and propagator cutoff; finite invertible supported covariance or Landau limit; no implicit field/cutoff/domain changes |
| Strongest supported claim | All five local counterterm channels admit an explicit projected mass-response row; sufficiently small dimensionless marginal sensitivities leave the leading O(g^2) mass mark unchanged up to O(g^4). |
| Not claimed | Actual MRS running slopes, cancellation, uniform contraction, constructive convergence or physical mass gap |
| Support-route class | Negative result: bounded marginal coefficients alone do not control the marked response; supporting exact finite verification |
| Foundation | Classical finite matrix algebra and perturbative Euclidean shell integrals; actual constructive source chart and analytic uniformity remain deferred |
| Certification | Provisional native research, not independent certification |
| First executable step | Derive or falsify the required dimensionless marginal sensitivity estimates in the actual C4 scale recursion, including rescalings and subtraction. |

Exact Solve base 38b83b5eefc04acd50d5d6b892d13b0f172048f1. Consumes fixed-mean PR 1417 (cdcdcf82f41292ce52ad718fbb9b78c576378dd5), leading marked shell PR 1421 (7f1429affab2ba0e524ebf6cd9b75d33b2ca742d), C3 localization and mixed mark PR 1408. Forge source audits 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45.

## Plain object and source obstruction

Tuning the artificial local mass is calibration of the regulated action, not proof of a positive physical spectral gap. Turning a mass dial can also move the other dials. A derivative with every other dial held fixed is not the derivative along that coupled calibration path.

Source reinspection: MRS, CMP 155 (1993) 325–383, DOI 10.1007/BF02097397, [author-uploaded full text](https://www.researchgate.net/publication/251358884_Construction_of_YM_4_with_an_infrared_cutoff), III.1 lists the norm quartic, norm quadratic, Laplacian quadratic, divergence-square and Yang–Mills quartic counterterms, with coefficients a_rho,b_rho,c_rho,d_rho,e_rho. Section V.E explicitly distinguishes ordinary and background gauge, calls for recurring gauge restoration and exact mass tuning, and prefers homothetic gauge to reduce wave-function normalization. Section VI.16 checks determinant/counterterm matching, with A^2/2 and A^4/24 normalization. Section II.A deletes the Fourier zero mode in the functional integral; the constant external field used below is a formal probe of the local zero-momentum coefficient, not a retained random mode. The HTML rendering is not a byte-locked PDF; the formulas below are derived in named canonical coordinates rather than asserted to be identical to the source's trace conventions.

## Working model and restricted calculation

Let t multiply |A|^2/2 in the Euclidean action. Use a,b,c,d,e channel names as in III.1 but canonical coefficients: t is the mass coordinate instead of b, a multiplies |A|^4/24, c multiplies A(-Delta)A, d multiplies (div A)^2, and e multiplies the pure commutator quartic potential with the same tensor normalization as the canonical g^2 quartic. Thus the commutator term has coefficient g^2+e; e is additive, not relative. The source's e_rho and lambda^4 convention must be mapped to this coordinate. All coefficients are action-sign coefficients. Fix gauge fixing zeta(div A)^2/2, z=1/zeta, scalar cutoff chi on gluon propagators and chi_gh on ghosts. Work on a continuum shell away from zero, with fixed weights. For r=|p| define the transverse and longitudinal weights

$$
x=(\chi^{-1}+2c+t/r^2)^{-1},\quad
y=(\zeta\chi^{-1}+2c+2d+t/r^2)^{-1}.
$$

Zero-support weights are zero, and in the Landau limit y=0. Assume denominators are positive on the support. The gluon inverse Hessian in a color block is G=r^(-2)(x P_T+y P_L). Let the constant probe be A=s w, w a unit rank-one color/spacetime direction; local mass means the s-second derivative at zero. The source trace and SU(2) generator normalization, finite-volume replacement, and actual background source chart are separate bridges.

## Exact ordinary-sector one-loop row

For the two charged colors the Hessian derivatives from the curvature action are the cubic matrices +/- g r V and quartic matrices 2(g^2+e)(I-uu^T), with V=2hI-u n^T-n u^T, n=p/r, u the unit spacetime probe, h=u dot n. The neutral color contributes no curvature vertices. Taking the second derivative of the Gaussian log determinant gives Tr(G H-G B G B)/2 over the full real adjoint space. Angular averaging h^2=1/4 yields the polynomials

$$
f(x,y)=\tfrac92x+\tfrac32 y-3x^2-\tfrac32xy,\qquad
A(x,y)=\tfrac7{12}(3x+y),\quad E(x,y)=\tfrac32(3x+y).
$$

For the norm quartic, the second external derivative of its fluctuation Hessian is a(I/3+2ww^T/3) on 12 coordinates. Its half-trace is a[Tr G_full/6+w^T G_full w/3], giving A after angular averaging. For the additive commutator quartic, only the two charged sectors contribute, giving E. The ordinary ghost inverse operator in the charged basis has a linear shift +/- g s p dot u relative to p^2. Its negative log determinant second derivative is positive, and its angular-averaged contribution is g^2 chi_gh^2/(2r^2); it has no explicit mass mark at fixed ghost parameters. This uses ordinary FP vertices, not the MRS large-field determinant. With radial cutoffs the reference one-loop local coefficient (bare t counted once; all integrals per d^4p/(2pi)^4) is

$$
m_{\rm ref}(t)=t+\int_{\rm shell}\frac{1}{r^2}
\{g^2[f(x,y)+\chi_{\rm gh}^2/2]+a A(x,y)+e E(x,y)\}.
$$

The expression is exact for the stated one-loop log-determinant model with the quadratic counterterms resummed into G; it is not an all-orders 1PI effective action. There is no tree constant-field mass contribution from c,d,a,e. Cubic and quartic vertices are held to the stated independent coordinate conventions. With fixed g,a,c,d,e, and t=c=d=a=e=0, its t derivative reproduces PR 1421 including the cutoff polynomial.

Allow g,a,c,d,e to be differentiable paths of t at fixed shell and gauge/cutoff. Define P=g^2 f_x+a A_x+e E_x and Q=g^2 f_y+a A_y+e E_y. Then

$$
\frac{dm_{\rm ref}}{dt}=1+\int_{\rm shell}\frac{1}{r^2}
\left\{2gg'[f+\chi_{\rm gh}^2/2]+a'A+e'E
-Px^2(r^{-2}+2c')-Qy^2(r^{-2}+2c'+2d')\right\}.
$$

This follows by differentiating the two denominators and the polynomial, with the bare term separated. Thus the exact reference partial derivatives at fixed t are J_a=integral A/r^2, J_e=integral E/r^2, J_c=integral -2(Px^2+Qy^2)/r^2, J_d=integral -2Qy^2/r^2, J_g=integral 2g(f+chi_gh^2/2)/r^2. The partial mass response is 1-integral(Px^2+Qy^2)/r^4. The additional chain-rule row is not determined by the undifferentiated values of the running counterterms.

For the fixed T-independent linear local projector P_mass, tree derivatives of the derivative-quadratic and quartic operators vanish in the two-point zero-momentum channel. Loop insertions do not vanish. A fixed forest subtraction commutes with differentiation, but the projected local coefficients it produces depend on t; their derivatives must be included when reinserted. An explicitly t-dependent projector introduces its own derivative. If field rescaling A=Z(t)^(-1/2) A_canon is used, the corresponding normalized quadratic coefficient is m/Z and its derivative is m'/Z-m Z'/Z^2; at a zero of m the second term vanishes but the first is still divided by Z. The actual MRS normalization and derivative of the background determinant ratio require separate identification.


## Quantitative criterion: dimensionless slopes

Consider shells k<=r<=Mk at fixed M>1, x,y uniformly bounded and 0<=chi,chi_gh<=1. Suppose at a reference point |a|+|e|<=C g^4. For an exact comparison with the massless free plateau/cutoff expression also require |c|+|d|+|t|/k^2<=C g^2 and a uniformly bounded inverse reference covariance weight (equivalently use the resolvent identity for the weights and assume their uniform upper bound). Suppose dimensionless local slopes satisfy

$$
k^2(|a'|+|e'|+|gg'|)\le Cg^4,\qquad
k^2(|c'|+|d'|)\le Cg^2.
$$

Then every additional chain-rule term is O(g^4) per shell, uniformly in k. Proof: f,A,E and first derivatives are bounded on the fixed compact x,y rectangle, P,Q=O(g^2), and integral_shell r^(-2) is C_M k^2. The intrinsic partial mass mark receives O(g^4) corrections because |x-chi|+|y-z chi|=O(g^2) by the scalar resolvent identity at fixed z and because a,e=O(g^4); integral_shell r^(-4) is independent of k. No derivatives of a varying cutoff or gauge parameter are covered. If these inequalities apply to actual dimensionless local RG coordinates, g_i^2<=C/(i+i0) makes the correction absolutely summable. The leading O(g^2) term still need not be summable. This criterion does not establish the inequalities, a scalar multiplicative recursion, or transport of the local derivatives to a common bare parameter.

Bounded undifferentiated coefficients alone do not imply the slopes. For fixed k,g>0, a(t)=g^4 sin(t/(g^2 k^2)) satisfies |a|<=g^4 but k^2 a'(0)=g^2. Its quartic contribution J_a a' is of leading order on any nontrivial positive shell. Reversing its sign reverses this contribution; the ordinary-sector partial mass coefficient alone cannot decide cancellation along a coupled flow. This is a counterexample to an inference from amplitude bounds, not a candidate MRS flow. In the actual theory the values and derivatives may be constrained together by gauge restoration. Their explicit slope estimates must be proved, not inferred from ordinary power counting.

## Spine, trust quartet and proof debt

D003 -> MRS-R002 -> MT1-A1 -> R2P1-C4-MARK -> coupled local response. Consumes C3 local quadratic projection and earlier reference-sector trace; provides an explicit Jacobian row and a conditional criterion, not C4 closure.

**Proved:** the reference one-loop row, its dimensionless sufficient bounds, and the failure of amplitude-only inference. **Checked:** 1458 exact rational matrix derivative and norm-quartic trace cases plus angular averages. **Open:** source-normalized running slopes, additional determinant/field/forest marks, exact C4 flow and C5 stability. **External verification:** primary-source semantic and independent analytic review before promotion.

| Debt class | Blocked node | Discharge criterion |
|---|---|---|
| SEMANTIC_CORRESPONDENCE | C4-MARK | identify source action coefficients, trace/coupling normalization, local projection, anisotropic shells and finite-volume mode treatment |
| MISSING_LEMMA | C4-MARK | derive local marginal sensitivity bounds and their transport along the actual coupled RG flow |
| ANALYTIC_ESTIMATE | C4-FLOW | bound all higher marked forests and accumulated coupled normalization uniformly |
| UNPROVED_BRIDGE | C5 | prove full background determinant/counterterm derivative compatibility |
| FOUNDATIONAL_PROFILE_GAP | C4-BRIDGE | establish the actual constructive source chart and allowed differentiation |
| EXTERNAL_SOURCE | C4-MARK | independently confirm exact equations and source conventions |

Replay: CONTROL 9b0fa4cb49df4c1bb46c9a25ec516e37, output SHA256 1b2bf0e6f881a857ef643142580aa0749e28b8045b9d965f7be997d08fc5af61. 1458 cases, 27 rational unit directions, nine weight pairs, five derivative directions plus norm-quartic traces. The angular average uses the four coordinate axes, exact for these quadratic angular polynomials. Reader exercise: take x=y=1; f=3/2, A=7/3, E=6, and compare J_a with J_e. For the amplitude counterexample, differentiate the sine at zero. Arithmetic verification does not certify actual MRS graphs.

First executable step: take the source scale-local effective interaction and derive the mass insertion into each marginal local coefficient (two-point p^2/divergence and four-point norm/commutator), establish the derivative dimensions and prove the local slopes above or locate the first unsuppressed term. Output explicit marked local shell formulas and a transfer estimate; keep the bare-to-running parameter sensitivity separate. No new Work Package, C4/C5 closure, continuum/OS/IR claim or physical mass gap.

