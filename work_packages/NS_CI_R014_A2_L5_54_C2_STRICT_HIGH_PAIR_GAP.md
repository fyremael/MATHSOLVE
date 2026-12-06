# NS-CI-R014-A2-L5-54 — Strict-high paired stress: two controlled regions and an actual snapshot separator

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-53 merge e7d09faae9c79160c2020b23ed5c89625c8f00c1, blob d0cf79cf610bb673c8f1fc2b7754d8607e887918; integration base 7d8f04e1bb87de4097b1a9f8950346d7019ab0c4. Work in fixed nondimensional spatial units; retain viscosity nu>0 for the positive estimate, set nu=1 for the separator. Actual Leray-Hopf equation, with A2 assumed only when asserting summability. This is a bound on the strict-high/strict-high part of the radial force, and a smooth unforced NSE initial-snapshot obstruction to a stronger pointwise bound. No claim about cumulative loss from that snapshot, no A2 closure or certification.

## 1. Strict-high stress in the optimized annular bank

Use the L5-53 envelope A(t) and maximizing bank multiplier T, whose support lies between lambda/4 and 4 lambda. Let u_p=Delta_p u for the fixed smooth LP partition of unity, with annular supports at fixed multiples of lambda_p=2^p (including a fixed inhomogeneous bottom block). The selector convention is ||u_p||_infty<c0 nu lambda_p for p>Q(t), Lambda=lambda_Q. Define the strict-high field U^+=sum_{p>Q}u_p and

    F_++ = -T P div(U^+ tensor U^+).

All sums below are instantaneous, not time derivatives of the split. The L2 convergence of LP partial sums and continuity of the projected output kernel from L1 to L-infinity justify the stress sum. The radial contribution is Re(qbar dot F_++), q the unit response of L5-53. Consider only the portion of an episode before first half crossing, so A>=nu lambda R/2, R=A(t0)/(nu lambda)>=R_*; activation implies lambda<=C_* Lambda a.e. The constants are uniform in episode scales, R and time.

Choose any K>=C_1 max(lambda,Lambda) with C_1 large in terms of LP support constants. Split the double sum into pairs with both shell frequencies <=K and pairs with at least one shell frequency >K. If the latter pair contributes to the output annulus, its two shell frequencies must be comparable within a fixed dyadic distance d. Indeed, for much smaller partner support, the triangle inequality bounds the output magnitude below by a fixed fraction of the larger shell frequency, exceeding 4 lambda. Thus all contributing remote pairs have both shell frequencies >=c K; they are already strict-high. This is exact support localization, including the pressure projection, which does not enlarge Fourier support.

The projected tensor-divergence kernel has L1 norm <=C lambda and L-infinity norm <=C lambda^4, uniformly over the bank and its parabolic window. For the first group use the threshold and the geometric sum of shell frequencies:

    ||F_++^(<=K)||_infty <= C lambda (sum_{Q<p,lambda_p<=K} c0 nu lambda_p)^2
                           <= C c0^2 nu^2 lambda K^2.

For the second group use L2 products and the bounded number of comparable partners:

    ||F_++^(>K)||_infty
        <= C lambda^4 sum_{lambda_p>=c K} ||u_p||_2^2
        <= C lambda^4 K^(-2)||grad u||_2^2.

The last step is LP finite-overlap Plancherel. For example, sum each product a_p a_q using 2a_p a_q<=a_p^2+a_q^2 and the finite degree d. These estimates also prove absolute convergence of the contributing far-pair output. They are upper bounds on magnitude and hence on destructive radial contribution, not a sign cancellation claim.

With D=nu||grad u||_2^2 we obtain

    |Re(qbar dot F_++)|/A
       <= C [c0^2 nu K^2/R + lambda^3 D/(nu^2 R K^2)].

This controls all strict-high pairs at once if the two terms can be assigned to common budgets.

## 2. Two summable regions and an amplitude-dependent corridor

Take R>=max(1,R_*) and K=C_2 sqrt(R) Lambda with C_2 sufficiently large to meet the support condition above. Then

    |Re(qbar dot F_++)|/A
       <= C [nu Lambda^2 + lambda^3 D/(nu^2 R^2 Lambda^2)].

Thus strict-high pairs are covered by a common A2/Leray density wherever

    R^2 Lambda^2 >= lambda^3

in fixed reference frequency units (equivalently insert a fixed reference wavenumber to homogenize units, with corresponding constants). This is sufficient, not necessary. It does not follow from the activation condition lambda<=C_* Lambda. For Lambda comparable to lambda it requires R at least of order sqrt(lambda) in those units. It is compatible with the energy Bernstein upper bound R<=C E sqrt(lambda)/nu but is not implied by it.

More generally, without the corridor, strict-high pairs up to C_2 sqrt(R) Lambda have a common bound C nu Lambda^2. Strict-high pairs with larger shell frequency at least max(C_1 max(lambda,Lambda),lambda^(3/2)/sqrt(R)) have a common bound C D/nu^2 by the remote estimate. Choose the larger of the near boundary and the latter cutoff to avoid overlapping classifications; in between remains an uncovered interval when R^2 Lambda^2 is smaller than lambda^3 by the fixed constants. Shell comparisons and boundary factors are understood with the fixed LP constants. This statement concerns the contribution of pairs, not a change to the physical selector.

For disjoint episodes within the corridor the total absolute relative strict-high contribution is bounded by C(nu integral Lambda^2+nu^-2 integral D). Combine with the L5-53 far-low budget only for an exact decomposition without double counting: on the active part lambda<=C_* Lambda and R>=R_*, the far-low cutoff may be reduced by a fixed LP-dependent factor if necessary so that v contains no strict-high LP shell support (or instead expand the exact original stress first). The full U^+ tensor U^+ term is present unchanged in the original stress; its subtraction leaves all terms with at least one index <=Q. The far-low v term has no U^+ tensor U^+ contribution when v's support is below the strict-high shells. This can be enforced by replacing mu by min(mu,c_LP Lambda), preserving its earlier estimate. No claim is made that the residual near-active interactions are summable or that episodes can be packed.

## 3. A smooth whole-space separator for a pointwise common-budget estimate

We now show that an estimate of the entire strict-high pair contribution by a uniform multiple of Lambda^2+D+Lambda sqrt(D) fails for general smooth instantaneous data, even at *every maximizing bank response* and with fixed large normalized overshoot. The construction uses actual divergence-free finite-energy initial data of an unforced classical NSE solution, not a scalar shell ledger. It does not assert failure of a time-integrated estimate.

Set nu=1. Work first at dimensionless output scale one. Fix e=e_2, n=e_1, and a real Schwartz function b whose Fourier transform is a nonnegative even smooth bump positive on the ball of radius 1 and zero outside the ball of radius 3/2. Define

    f0 = (1/2) P div(b^2 e tensor e).

This is real solenoidal, with Fourier support in the ball of radius 3; f0 belongs to H^m for every m and to Fourier L1. The possible singularity of P at zero does not affect these properties; no Schwartz claim for f0 is needed. The Fourier transform of b^2 is positive on the ball of radius 2 by convolution, and the symbol of f0 is proportional to i k_2 P_k e. On an open subset of the radial unit annulus this is nonzero. Spherical cap averaging (L5-53) therefore gives

    a0 = max_(y,r,n') |T_(r,n')(0,D) f0(y)| > 0

for the fixed scale-one bank, with finite maximum by kernel decay. Here the reference start time is zero.

For a large real parameter l>0 define the divergence-free modulated high wave

    w_l = P[e b(y) cos(l y_1)].

For l>6 its Fourier support lies in the two balls of radius 3/2 about +/-l e_1; w_l is Schwartz. Since P_(+/-l e_1+z)e=e+O(1/l) on the fixed balls, with uniform constants,

    ||w_l-e b cos(l y_1)||_A <= C/l,
    ||w_l||_A+||w_l||_2 <= C,
    ||grad w_l||_2 <= C l,

where A here denotes Fourier L1 norm, not the bank amplitude. Product convolution and the compact output multiplier imply, uniformly over the initial bank and spatial points,

    -T P div(w_l tensor w_l) = -T f0 + O(1/l).

Indeed, the main product is b^2 e tensor e (1+cos(2l y_1))/2; its fast term has no support in the bank for large l. The difference in tensor Fourier L1 is O(1/l); the differentiated projected bank multiplier has bounded symbol uniformly, so the output error in supremum is O(1/l). This computation keeps the actual pressure projection and gives a signed effect.

Let lambda tend to infinity through dyadic values, set l=lambda^(1/4), K_h=lambda l=lambda^(5/4), and define actual initial data on R^3 by

    u(0,x)= (R/a0) lambda f0(lambda x) + gamma K_h w_l(lambda x),

where R is a fixed sufficiently large positive number and gamma>0 is fixed sufficiently small, depending only on the fixed b, LP partition and c0. The low component is supported in |k|<=3 lambda. The high component is supported in two balls of radius (3/2)lambda about +/-K_h e_1. For all large lambda, their supports are disjoint, as are the high component and bank support. The high component has supremum <=C gamma K_h. Every LP block meeting its support has lambda_p comparable to K_h and ||Delta_p u||_infty<=C_LP gamma K_h; taking gamma small makes every such block strictly subthreshold. All other blocks above C lambda vanish. The initial bank amplitude is exactly A0=R lambda. Activation forces Lambda>=c lambda when R>=R_*, while the threshold argument gives Lambda<=C lambda. In particular every high-packet block has p>Q, so U^+ contains the entire high component. The strict-high part of the low component may be nonzero but has Fourier support <=3 lambda, supremum <=C_R lambda (only a bounded number of its shells can lie above Q since Lambda>=c lambda), and Fourier L1 <=C_R lambda. The mixed product of that component with the high wave cannot reach the bank by frequency support.

At every maximizing bank parameter and point at time zero, q is the unit vector of the low response Z=(R/a0)lambda T f0(lambda x). Rescaling the preceding signed computation to physical coordinates gives

    Re(qbar dot F_++) = -gamma^2 K_h^2 lambda a0 + O(gamma^2 K_h^2 lambda/l) + O_R(lambda^3).

The first term is identical at every maximizer because |T f0|=a0. The last error is the projected stress of the strict-high portion of the low component, bounded using its Fourier L1 or the output kernel. For fixed R,gamma and sufficiently large lambda the errors are smaller than half the main term. Hence

    -Re(qbar dot F_++)/A0 >= c_(R,gamma,b) K_h^2
                          = c_(R,gamma,b) lambda^(5/2).

The energy and dissipation are bounded as follows, using scaling and the disjoint Fourier supports:

    ||u(0)||_2^2 <= C_R lambda^(-1) + C gamma^2 K_h^2 lambda^(-3)
                 <= C_R lambda^(-1)+C gamma^2 lambda^(-1/2),

    D(0)=||grad u(0)||_2^2 <= C_R lambda + C gamma^2 K_h^4 lambda^(-3)
                           <= C_R lambda + C gamma^2 lambda^2.

Thus Lambda^2+D+Lambda sqrt(D)=O_(R,gamma)(lambda^2) whereas destructive relative strict-high stress is at least order lambda^(5/2). There is no scale-independent pointwise common-budget constant for this term, even allowing dependence on fixed R, fixed c0, and a uniform upper energy bound.

The data are smooth finite-energy (H^m for all m) and divergence-free, so standard local strong existence gives an actual unforced NSE trajectory for each lambda. The bank derivative at time zero can be interpreted one-sided; the signed force calculation itself holds at every maximizing label and needs no differentiable selector. For each fixed lambda the strict-high partition used at time zero may change later; no persistence of that partition or a uniform lifespan is asserted. Classical continuity permits the same obstruction on a sufficiently short positive interval if desired: choose strict margins for the high blocks, use continuity in H^m to keep all blocks above C lambda subthreshold and initial overshoot positive, and compactness of near-maximizers; possible changes of Q within a bounded index range only alter the bounded low error. This extension is not needed for the snapshot statement.

## 4. Why the time-integrated question is still live

The high waves in the separator have viscous time K_h^(-2), much shorter than the output viscous time lambda^(-2). Their instantaneous relative forcing has scale K_h^2/R (with fixed gamma), so its product with the high viscous time is only of order 1/R. This is a scale comparison, not a bound on actual time-integrated NSE interference: nonlinear interactions could regenerate the high waves or alter the phase. Neither a single snapshot nor the generic shell-energy ledger of L5-21 settles that temporal problem. A proof must use the actual strict-high evolution, signed correlation or repeated replenishment, rather than an instantaneous estimate of all pairs from the three common densities.

Next bounded task: derive a heat-time-weighted paired-tail transfer estimate, accounting for replenishment by near-active interactions and changes of Q. A useful test is whether decay of a remote pair can be paid once by its initial local stress, while regeneration requires a further charge. The near-active residual, migrations between banks and packing remain open. A2 OPEN, L5 active, L3/L4 closed, MATHCERT interface-only; blind cohort untouched.

Candidate disposition:
STRICT_HIGH_PAIRS_CONTROLLED_NEAR_SELECTOR_AND_VERY_REMOTE__AMPLITUDE_CORRIDOR_CLOSES_PAIR_BUDGET__ACTUAL_SIGNED_SNAPSHOT_EXCLUDES_GENERIC_INSTANTANEOUS_BOUND__TEMPORAL_REPLENISHMENT_OPEN.
