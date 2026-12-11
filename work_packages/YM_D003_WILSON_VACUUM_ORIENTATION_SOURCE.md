# YM-D003 — non-Abelian vacuum source response and uniform stationary curvature moments

**Status:** actual finite stationary fundamental SU(2) Wilson transfer bounds, improved bare plaquette moment estimates uniform in dyadic spatial volume, and quantitative ground-state response to a specifically non-Abelian spatial curvature source. Physical-band susceptibility and the gap on the selected running family remain open. No independent certification.

Base grandchallenge/MATHSOLVE@30aa2357a9fd9d7a27f4d20522a57adecacface9; consumes #1595 and #1600 (0a1a7a1a1a3cb958cf0ce70becba9725a2674f6b). Nine intervening changes HC/SCC/BSD/NS only. Readback CONTROL 79ebdb874644497ba497af88430f617c and 58f37144573f4c4c8be668d602ab4b. Programme #4296 submitted for protected admission. No controller or certification change.

## 1. Uniform stationary Wilson pressure and curvature moments

Let N=ell^3 spatial sites, ell=2^m>=4. Work in the actual infinite-time stationary ground-state chart of #1600. On full spatial link configurations the unnormalized positive symmetric transfer is M_beta(X,Y)=exp[-beta(S(X)+S(Y))/2-beta T(X,Y)], with S the sum of 3N spatial Wilson deficits and T the sum of 3N temporal deficits. Its positive simple top eigenfunction is gauge invariant by uniqueness, so its top eigenvalue lambda_beta is also the physical one. The electric convolution has normalized Haar integral z_beta=E_Haar exp[-beta(1-q0)] per link, and operator norm z_beta^(3N); the magnetic multipliers have norm at most 1. For beta>=1,

$$
z_\beta\le4\beta^{-3/2},\qquad
N^{-1}\log\lambda_\beta\le5-\tfrac92\log\beta .
$$

Indeed with polar angle theta, Haar density (2/pi)sin^2(theta), use 1-cos(theta)>=2theta^2/pi^2 and sin(theta)<=theta, integrate the Gaussian upper bound over [0,infinity). The constant is less than 4. The lower pressure bound follows by testing the full transfer on the normalized indicator of the product link ball of geodesic radius r=1/(4 sqrt(beta)) about identity. The top eigenvalue is physical although this trial function need not be invariant. Each link ball has Haar measure at least r^3/16 from the sine lower bound. Plaquette chord distance is at most 4r, so S<=24Nr^2, T<=6Nr^2 inside the paired balls. The Rayleigh quotient is at least (r^3/16)^(3N) exp(-30 beta N r^2). In particular

$$
-\tfrac92\log\beta-26\le p_\beta:=N^{-1}\log\lambda_\beta
\le-\tfrac92\log\beta+5 .
$$

These intentionally coarse constants are independent of spatial volume. Unlike the bare four-dimensional product Haar lower bound, the upper and lower estimates have the SAME logarithmic term. In particular p_(beta/2)-p_beta<=35 for beta>=2.

For the stationary plaquette moment estimate first use the finite periodic temporal length n=2^j>=4. Its Wilson partition function is the trace of the n-th transfer power on the physical subspace, by the temporal gauge construction and gauge projection (unnormalized electric kernel used above). The operator is positive trace class: the electric character coefficients are positive and summable with multiplicities at fixed beta, and multiplication is bounded. Hence lambda_beta^n<=Z_n<=lambda_beta^(n-1) tr(M_beta), with finite trace; the limit log Z_n/(nN) is p_beta. Local bounded finite-time observables converge to their stationary ground-state expectations by the simple top eigenvalue and spectral separation at this fixed spatial cutoff. No uniform time-limit rate assumed.

Use the same closed-unit-cube site-reflection chessboard inequality as #1595, on the rectangular dyadic torus (the folds in each coordinate are independent). Disseminating the event d_p>=delta across nN cubes forces H>=nN delta/4, since each plaquette belongs to at most four closed cubes. On this intersection split the Boltzmann weight into two equal halves and bound one by exp(-beta nN delta/8), leaving the FULL beta/2 partition function, rather than replacing it by Haar mass one. Thus

$$
\Pr_{\beta,n}(d_p\ge\delta)\le
\left(\frac{Z_n(\beta/2)}{Z_n(\beta)}\right)^{1/(nN)}
e^{-\beta\delta/8}.
$$

Take the infinite-time limit at fixed ell,beta. This holds for both spatial and temporal plaquettes. The bound transfers to closed tail events at continuity points, and to all delta by approaching from below (or using convergence of bounded measurable local insertions). We obtain

$$
\boxed{\Pr_\beta(d_p\ge\delta)\le e^{35}e^{-\beta\delta/8}},
\qquad
E_\beta d_p^k\le e^{35}k!(8/\beta)^k
$$

for integer k>=1 and beta>=2. The constants are nonsharp, but the moments no longer have logarithmic losses. This is an actual stationary cutoff-uniform moment estimate, not a statement of clustering, continuum smoothness, or a new general chessboard inequality. It uses the established site-reflection method and exact Wilson transfer. At each fixed finite spatial lattice, bare action density is O(1/beta) uniformly in dyadic volume, and the local second moment is O(1/beta^2). In particular the microscopic fractional signed bias calculation of #1595 can be applied in the stationary chart with the sharper O(1/beta) upper order, but we do not use it as a gap criterion. The proof here does not assert the same constants on arbitrary finite aspect ratios before the time limit.

## 2. A non-Abelian source with a uniform equilibrium signal

At each spatial site x choose the based plaquettes P_12(x), P_13(x) in the positive directions. For unit quaternions P=(p0,p), Q=(q0,q), define J(P,Q)=1-Re(PQP^-1Q^-1)=2|p cross q|^2. It vanishes identically for commuting groups; this is a probe of noncommuting curvature, not the ordinary plaquette energy. Define the dimensionless spatial source

$$
V_\beta(X)=\beta^2\sum_x J(P_{12}(x),P_{13}(x)).
$$

The factor beta^2 compensates bare weak-coupling curvature sizes; it is NOT a physical continuum operator renormalization. From J<=8 d_12 d_13 and the second moment of section 1,

$$
N^{-1}E_\beta V_\beta\le C_J=1024e^{35}.
$$

A uniform positive lower bound follows directly from the actual conditional Gibbs law. Hold every spacetime link except the two positive direction-1 links based at x+2 and x+3 fixed. These two links lie in the respective plaquettes, belong to no common elementary plaquette (ell>=4), and their conditional law factorizes. Each law is an S^3 tilt exp(t q0)/z with t<=6 beta, after an orthogonal rotation. The two plaquette quaternions are orthogonal linear images of these two independent variables. This local conditional law holds in the stationary Wilson chart, for instance by the local infinite-time DLR limit of finite periodic Wilson measures.

In the tilted S^3 law, the longitudinal raw second moment E q0^2 is at least 1/4, by evenness of the Haar marginal and the monotone reweighting cosh(t |q0|). The three transverse raw second moments are equal. For 0<=t<=1 every raw second moment is at least e^-2/4 by density comparison with Haar. For t>=1 use E(1-q0^2)=3 A(t)/t, where A=E q0, A'(t)=Var(q0)>=0, and A(1)>=1/(4e) by q0 sinh(q0)>=q0^2 and the bound on the denominator. Consequently the raw second moment matrix of each rotated quaternion is bounded below by I/[32(1+t)], hence by I/(224 beta) for beta>=1. Compress to the three imaginary coordinates; write the resulting raw matrices as M_p,M_q. They both dominate m I_3 with m=1/(224 beta). Conditional independence gives

$$
E[J\mid\text{other links}]
=2(\mathrm{tr}M_p\,\mathrm{tr}M_q-\mathrm{tr}(M_pM_q))
\ge 12m^2 .
$$

The last bound follows by expanding each matrix as m I plus a positive matrix; for positive A,B, tr(AB)<=tr(A)tr(B). Thus

$$
c_J:=3/12544\le N^{-1}E_\beta V_\beta\le C_J
$$

uniformly in beta>=2 and dyadic spatial volume. No typical noncommutative configuration or Gaussian independence of full fields is assumed. This lower bound measures actual noncommuting local curvature fluctuations, not an exclusive nonperturbative effect: a Gaussian Lie-algebra-valued field with several color components can also have noncommuting values. It makes no claim about a physical smoothing length.

## 3. Actual vacuum restructuring under the curvature source

At fixed beta deform the spatial transfer by the source parameter eta>=0:

$$
M_\eta(X,Y)=e^{-\eta V_\beta(X)/2} M_\beta(X,Y)e^{-\eta V_\beta(Y)/2}.
$$

Only eta=0 is the unmodified Wilson family. This is an auxiliary gauge-invariant source for differentiation; its positive multipliers preserve transfer positivity, not necessarily all spatial reflection properties. Its normalized positive top eigenfunction psi_eta and eigenvalue lambda_eta are analytic locally in eta at every finite lattice, as in #1600. Let K_eta be the corresponding ground-state Markov transform, pi_eta=psi_eta^2 Haar, f_eta=V_beta-E_eta V_beta, v_eta=partial_eta log psi_eta, and p(eta)=N^-1 log lambda_eta. The pressure derivative is p'(eta)=-m(eta)=-N^-1 E_eta V_beta. The exact spatial-source identity of #1600 gives

$$
(I-K_\eta)v_\eta=-\tfrac12(I+K_\eta)f_\eta .
$$

Differentiating the expectation using the normalized ground state and solving the finite centered equation gives

$$
N p''(\eta)=-2\langle v_\eta,f_\eta\rangle
=\langle f_\eta,(I+K_\eta)(I-K_\eta)^{-1}f_\eta\rangle .
$$

In particular m is nonincreasing. There is no assumption of uniform invertibility of I-K. The fidelity susceptibility of the normalized Haar wavefunction is chi(eta)=||v_eta||^2 in pi_eta, by normalization and direct differentiation of psi_eta. This is a special exact transfer version of familiar ground-state fidelity response (e.g. https://doi.org/10.1088/1367-2630/aceb14), not a novelty claim for quantum information geometry.

Now show an actual change in this vacuum's curvature expectation with constants uniform in beta and spatial volume. In the product-ball trial bound of section 1 use r=(4 sqrt(beta)(1+eta)^(1/4))^-1. On the ball J<=2(4r)^4=512r^4, so eta V_beta<=512 eta beta^2 N r^4<=2N and the original action cost is at most 30 beta N r^2<=2N. The Haar volume gives

$$
p(\eta)\ge-\tfrac92\log\beta-\tfrac94\log(1+\eta)-26.
$$

The original pressure upper bound gives p(0)-p(eta)<=31+(9/4)log(1+eta). Convexity implies m(eta)<= [31+(9/4)log(1+eta)]/eta for eta>0. For eta_*=10^6 this is less than c_J/2 (use log(1+10^6)<14). Hence

$$
m(0)-m(\eta_*)\ge c_J/2,\qquad
\int_0^{\eta_*}p''(\eta)d\eta\ge c_J/2 .
$$

Because K_eta is positive, (I+K_eta)/(I-K_eta)>=I on the centered spectral subspace. Squaring this ratio in the formula for chi gives 4 chi>=N p''. Consequently

$$
\boxed{\frac1N\int_0^{\eta_*}\chi(\eta)d\eta\ge c_J/8.}
$$

This is a nonzero integrated physical-vacuum fidelity response per spatial lattice site to the explicitly non-Abelian source, on the actual deformed transfers, not an initial smoothing derivative. Constants are very conservative; eta_* is an auxiliary source strength, not a physical crossover coupling. This integrated bound neither establishes large endpoint fidelity distance, nor a lower bound at eta=0, nor a response at fixed physical length. The corresponding Abelian commutator source vanishes identically and has zero response.

## 4. Pointwise vacuum susceptibility at the undeformed Wilson law

The integrated result in section 3 concerns the dense source along deformed laws. For a pointwise lower bound at the original law take the sparse source V_sparse=beta^2 sum_(x in A) J_x, where A is the spatial sublattice of coordinates divisible by four (N/64 sites on dyadic ell>=4). Select the two direction-1 links based at x+2 and x+3 for each x in A. These are distinct, no two share a spacetime plaquette, and each J_x depends on only its own two selected links. Indeed the selected basepoint offsets are e_2,e_3, which differ by two coordinate steps; between distinct sublattice sites the offset difference cannot be a single unit step on the torus. Condition on all other spacetime links. The selected links are independent under the undeformed Wilson law, and so are the J_x. The selected link variables lie on the spatial slice, so the ordinary stationary slice variance dominates the mean conditional variance given the larger spacetime complement.

For each pair fix the second quaternion Q temporarily, writing q for its imaginary part. The function of the first quaternion P is the quadratic form J=P^T A_Q P on R^4. Its eigenvalues are 0,0,2|q|^2,2|q|^2. The tilted law of P has some center a on S^3 and conditional on u=P dot a the remaining direction xi is uniform on the unit sphere in the three-dimensional space a-perp:

$$
P=u a+\sqrt{1-u^2}\,\xi .
$$

The restriction A_T of A_Q to a-perp has eigenvalues including zero and 2|q|^2 by dimension intersection with the two eigenspaces (if q=0 the bound is trivial). Hence the squared Hilbert-Schmidt norm of its traceless part is at least 2|q|^4. For a uniform S^2 direction the variance of xi^T A_T xi is 2/15 times this norm squared, by the fourth moments of the sphere. Its linear part has zero covariance with this quadratic part by odd symmetry. Therefore at fixed u,Q the variance of J is at least (4/15)(1-u^2)^2 |q|^4. Using section 2's raw second moment lower bound and independence of P,Q, Jensen twice gives the uniform conditional estimate

$$
\mathrm{Var}(J\mid\text{other links})\ge
\frac4{15}\left(\frac3{224\beta}\right)^4.
$$

In particular Var_pi(V_sparse)>=N c_V/64, with c_V=(4/15)(3/224)^4. For the actual spatial-source derivative v_sparse=partial_eta log psi_eta at eta=0 using V_sparse in the transfer, the same spectral formula as section 3 gives

$$
\boxed{\frac{\|v_{\rm sparse}\|^2}{N}
\ge\frac{c_V}{256}>0.}
$$

This pointwise result uses the actual non-Abelian Wilson ground state with no source turned on and is uniform in bare coupling and dyadic spatial volume. It is a lower bound on the full physical Hilbert-space fidelity metric, not on any bounded physical-energy band. The source is dimensionless, bare-normalized, and orientation-specific. It is not claimed to be a renormalized scalar field. No claim of nonperturbative enhancement over a multicolor free-field surrogate.

## 5. Which part of this response survives physical time?

The exact spatial-source formula applies to any bounded gauge-invariant function on one spatial slice, including physically smoothed observables; the latter need independent construction and normalization. For such a source f centered at the given eta and corresponding v, use H_a=-a^-1 log K. On the centered physical space the exact spectral multiplier is

$$
d\mu_v(E)=\tfrac14\coth^2(aE/2)\,d\mu_f(E).
$$

The pressure curvature per site satisfies

$$
N p''=4\int\tanh(aE/2)\,d\mu_v(E)
=\int\coth(aE/2)\,d\mu_f(E).
$$

For the dense commutator source of section 3, this implies the actual integrated low-energy bound, with P_[0,M](H_a) at each eta,

$$
\frac1N\int_0^{\eta_*}\|P_{[0,M]}f_\eta\|^2 d\eta
\le C_J\tanh(aM/2).
$$

Indeed the left integrand is bounded by tanh(aM/2) N p'', and the integrated pressure curvature is m(0)-m(eta_*)<=C_J. This upper bound tends to zero for the specified bare normalization PER LATTICE SITE, averaged over the auxiliary source interval; it is not a bound at eta=0 or after arbitrary physical-volume normalization. The integrated energy-weighted fidelity norm is bounded above by N C_J/4 and below by N c_J/8, but the unweighted fidelity norm could grow if low-energy source response grows. A lower bound on the full fidelity norm in section 4 can be satisfied entirely by cutoff-scale energies. Do not infer physical spectral retention or gap.

For context, a bounded physical-time filtered response is measured by the spectral mass of exp(-T H_a)v, after a justified physical source normalization. Trace anomaly/stress tensor identification additionally requires the running coupling coefficient and renormalized separated insertions (compare Suzuki, https://academic.oup.com/ptep/article/2013/8/083B03/1592174, and Giusti/Pepe, https://arxiv.org/abs/1503.07042). No trace-anomaly identification is asserted by beta^2 J or by pressure curvature. The current proof gains an actual uniform equilibrium moment estimate and a quantitative non-Abelian vacuum susceptibility but does not determine the infrared part. Next objective is to control this spectral response for a spatially resolved source with a verified physical normalization, distinguishing it from Gaussian multicolor fluctuations. Full gap still requires the dense physical contraction of #1455; phase correspondence remains open. No new simulations or independent mathematical certification.

## 6. Verification and admission

CONTROL 99c8aaa8c23f4929923293eef56fdf15, output SHA256 4a68c0621806d324e98e180c4aa4698dceae2a4345882d915a3efd0f0f372a12: 96 exact rational source/susceptibility identities, 288 spectral band comparisons, 16 finite numerical eigenpair derivative checks, three sparse conditional incidence controls, 48 exact tangent quadratic variance bounds, 32 positive-matrix orientation bounds and pressure constants. These are regression checks of analytic arguments, not independent certification. Source gate passed. Admission base 784ad1b2e993922081070e1682fbb24f30425481; five intervening BSD/NS changes do not alter YM dependencies. Exact candidate replay to be recorded in PR.
