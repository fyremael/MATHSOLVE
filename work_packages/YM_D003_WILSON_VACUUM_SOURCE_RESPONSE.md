# YM-D003 — physical vacuum susceptibility and a massless signed-bias Wilson control

**Status:** exact finite stationary SU(2) physical transfer identity for the contact-reduced force-square vector, and an explicit compact U(1) Wilson cutoff trajectory with positive microscopic signed force bias and a massless resolved continuum scalar channel. No SU(2) continuum susceptibility bound, mass gap, phase bridge, novelty or certification.

Derivation base grandchallenge/MATHSOLVE@a2a80e317562f5d8ea0d67aba176c51d0916c274. Exact sources #1595 (3edd8720feb0f591e1f56a32c8d10415cb291965), physical gap reduction #1455, stationary chart #1495, and current AGENTS read in CONTROL 3a3c3e5e98104fe294c2d87334edad04 and 4a3353a3edc0494f9cc1454c577cf233. Programme #4289 submitted for protected merge. No controller or claim promotion. The countermodel is not the selected logarithmic-running SU(2) family.

## 1. Actual SU(2) physical transfer: the ground-state response

Use the finite spatial periodic Wilson transfer chart of #1455/#1495, with separate positive spatial and temporal couplings b_s,b_t. Let X,Y be consecutive spatial slices in temporal gauge. Put S(X)=sum of spatial plaquette deficits, T(X,Y)=sum of temporal plaquette deficits (one per spatial link). On gauge-invariant functions use the symmetric positive transfer with unnormalized kernel

$$
M(X,Y)=\exp[-b_s(S(X)+S(Y))/2-b_t T(X,Y)].
$$

Temporal gauge projection is the identity on invariant functions; use the full-link temporal-gauge Markov representative when conditioning on slices. Scalar electric normalizations would cancel in all subsequent centered formulas. The strictly positive continuous compact kernel has simple largest eigenvalue lambda and strictly positive normalized Haar L2 eigenfunction psi. It is invariant by common vertex gauges, as is psi. Character positivity gives 0<=K<=I for K=lambda^-1 psi^-1 M psi, stationary measure pi=psi^2 Haar. At finite spatial lattice the compact self-adjoint operator on centered functions has norm strictly below one. No uniform bound is assumed. For b_s,b_t>0 the kernel is analytic in norm, so the simple eigenpair is locally differentiable with psi chosen positive and normalized. Positivity and compactness of the configuration manifold ensure psi is bounded away from zero at each fixed lattice.

Set f=S-E_pi S and g(X)=E[T(X,X_1)|X_0=X]-E T under the actual stationary chain. The scalar source derivatives of the vacuum are v_s=partial_(b_s) log psi, v_t=partial_(b_t) log psi; both centered by normalization. Differentiate M psi=lambda psi. Since partial_(b_s) M=-(S(X)+S(Y))M/2 and partial_(b_t) M=-T(X,Y)M, division by lambda psi and centering give the exact equations

$$
(I-K)v_s=-\tfrac12(I+K)f,\qquad
(I-K)v_t=-g.
$$

This is the response of the actual ground-state vector, not a Monte Carlo derivative or an auxiliary Gibbs approximation. Reversibility ensures identical conditional past/future temporal-energy expectations. The inverse of I-K exists on the finite-lattice centered space, but its norm may diverge in physical limits.

Return to b_s=b_t=beta. In #1595 the centered force-square insertion W_n, with W_n=(beta/3) sum of force squares over links beginning at Euclidean time n, is contact-equivalent to the negative of the centered V_n=4S_n+3T_n+T_(n-1). Work with n>=2 strictly in the positive half, in the stationary infinite-time chart (no finite periodic time trace identified with vacuum). Site-reflected physical states of future-supported insertions are represented by their conditional expectations given X_0; for gauge-invariant insertions this is the ground-state Markov/transfer representation. Contact-null residuals pair to zero against all past probes, including functions of X_0. The Markov property gives the representative

$$
w_n=-K^{n-1}[4K f+(3K+I)g].
$$

The T_(n-1) term begins one step earlier than the other two; this placement is essential. Eliminate f,g using the exact source equations. With

$$
r=8K(I+K)^{-1}v_s+(3K+I)v_t,
$$

one obtains the physical factorization

$$
\boxed{w_n=(I-K)K^{n-1}r.}
$$

Every factor here acts in the same centered physical Hilbert space. In particular, with physical Hamiltonian H_a=-a^-1 log K and its spectral measure, the force-square state has exactly

$$
d\mu_{w_n}(E)=(1-e^{-aE})^2 e^{-2(n-1)aE}\,d\mu_r(E).
$$

At finite lattice the transfer is injective by strict character coefficients and invertible multipliers (on physical states); the formula also works in K-spectral variables without logarithms. For E<=M the weight is at most (aM)^2. Since ||8K(I+K)^-1||<=4 and ||3K+I||<=4, this gives

$$
\|E_{[0,M]} w_n\|\le 4aM(\|v_s\|+\|v_t\|).
$$

Thus the microscopic force-square observable is a discrete physical-time difference of the actual vacuum coupling response. Without renormalizing W_n, nonvanishing finite-energy weight requires a sufficiently large vacuum response in that spectral sector; a bound o(a^-1) on its norm would exclude such weight. No such bound is claimed, and extensive source and observable normalization are important. This is not a gap bound. It identifies the exact low-energy matrix elements the orientation mechanism would need to control. A scalar insertion alone also does not span the centered physical domain.

For a shifted reflected autocorrelation C_w(j)=<w_n,K^j w_n>, finite-volume summability gives the additional exact identity

$$
C_w(0)+2\sum_{j\ge1}C_w(j)
=\langle K^{n-1}r,(I-K^2)K^{n-1}r\rangle .
$$

This follows by the geometric series, not by assuming a uniform physical correlation length. It supplies a direct source-susceptibility comparison and makes clear why a local signed force derivative cannot determine the physical decay of w_n. No equality to a zero-separation unreflected Euclidean W_n variance is asserted.

### The isotropic source and the physical low-energy band

The leading low-energy response depends on the actual isotropic vacuum derivative v=v_s+v_t=partial_beta log psi along b_s=b_t=beta, not two arbitrary source directions. Algebraically,

$$
r=4v-(I-K)\left[4(I+K)^{-1}v_s+3v_t\right].
$$

Let P_M=E_[0,M](H_a). Using 0<=E-(1-exp(-aE))/a<=a E^2/2 for E>=0 and ||(I+K)^-1||<=1 gives the exact finite-cutoff error estimate

$$
\|P_M(a^{-1}w_n-4H_a K^{n-1}v)\|
\le aM^2(2\|v\|+4\|v_s\|+3\|v_t\|).
$$

In fact the norms on the right can all be projected onto P_M. Thus after dividing the unrenormalized insertion by a, the leading low-energy quantity is the physical Hamiltonian applied to the vacuum's isotropic coupling derivative, with a controlled additional power of a on bounded energies. If these source norms themselves diverge with a or volume the error need not vanish; no uniform source regularity is assumed. This makes the candidate mass mechanism an actual vacuum susceptibility problem rather than an inferred smoothing-time scale. Normalization of the extensive spatial sum and the physical phase still require separate control.

## 2. Compact Abelian Wilson law has the same signed bias

Use U(1) on a periodic four-torus of side ell>=4, V=ell^4, link angles theta, plaquette angles phi=d theta mod 2 pi, H=sum_p(1-cos phi_p). The product-circle metric has Ricci zero. Write u_p=cos phi_p, d_p=1-u_p, F=grad H, Q(s)=E|F(Phi_s U)|^2 as before. All expectations at s=0 are in the actual compact Wilson law, not an assumed Gaussian. The Hessian diagonal is x_e=sum_(p incident e)u_p; its off-diagonal entry for the unique shared plaquette is plus or minus u_p. Adjoint transport is trivial. Conditional integration gives beta Q(0)=4(6V-EH). For the six oriented complex unit staples S_(e,j), let r_e=|sum_j S_(e,j)|, D_e=6-x_e=sum_(p incident e)d_p, G=sum_e(36-r_e^2), P=sum_p(1-u_p^2). Then |F_e|^2=r_e^2-x_e^2 and G=48H-sum_e D_e^2-|F|^2 pointwise. The conditional identity beta E_e|F_e|^2=E_e x_e and Hessian incidence give

$$
E\|\mathrm{Hess}H\|_{\mathrm{HS}}^2=216V-EG-12EP-Q(0).
$$

The Bochner identity on the flat product circles has Delta H=4(6V-H), so beta Q'(0)=-2 E||Hess H||^2+8Q(0). The initial covariant gradient rate is exactly 9Q(0): consecutive collinear forces have zero covariance by conditional integration by parts, and parallel forces separated by one perpendicular link have covariance -E u_p/beta (opposite boundary orientations of their unique shared plaquette). Summing the differences counts each plaquette twice, giving 8Q(0)+4(6V-EH)/beta. Hence

$$
Q'(0)+18Q(0)=\beta^{-1}
\left(72EH-2E\sum_e D_e^2-24E\sum_p d_p^2+8Q(0)\right).
$$

The free Gaussian U(1) force has normalized initial slope -18 (three transverse modes per nonzero momentum; sum lambda=8V and sum lambda^2=72V). Since sum_e D_e^2<=24 sum_p d_p^2, the displayed excess is positive whenever E sum d_p^2 < EH, and then Q'(0)/Q(0)+18>8/beta. This condition holds for every fixed finite torus at sufficiently large beta, by the actual weak-coupling compact-measure limit proved next. No uniform threshold in ell required for our diagonal trajectory.

## 3. Actual compact-measure Gaussian limit at fixed lattice

The plaquette map is a continuous homomorphism from the compact link torus into the plaquette torus; its image G is a compact connected subtorus. Product Haar pushes forward to normalized Haar on G, by translation invariance and uniqueness. The Wilson weight depends only on the image. Its unique minimum on G is the identity (all plaquette deficits zero), regardless of the flat link moduli. In a sufficiently small neighborhood of that identity, principal plaquette angles b lie in the tangent space B=im d over the reals, with Haar a constant times Lebesgue measure there. This follows from the exponential chart of the closed subgroup G; the possible other branches of the ambient plaquette-angle chart are excluded by choosing the neighborhood sufficiently small at this fixed lattice. There is a positive action minimum on its compact complement. Near zero,

$$
H(b)=\tfrac12\|b\|^2+O(\|b\|^4),\qquad H(b)\ge c\|b\|^2 .
$$

Laplace scaling b=beta^-1/2 z, Gaussian domination on the chart and the exponentially small complementary mass give convergence of sqrt(beta) times principal plaquette angles, in distribution and all fixed polynomial moments, to the standard Gaussian on B. The limiting covariance is the orthogonal projection onto B. This is a direct finite-dimensional proof on the exact compact Wilson measure, not an assertion about all sufficiently large FIXED beta in infinite volume. In particular beta EH->dim(B)/2>0 and E sum d_p^2=O(beta^-2) for each fixed lattice. Thus the strict sign in section 2 holds for all sufficiently large beta at that lattice. Constants may depend on ell. This includes topological winding sectors in the compact integration; all plaquette configurations outside the identity chart are exponentially suppressed at the fixed lattice in this limit. No assertion of their uniform suppression on growing volumes.

## 4. A massless resolved scalar channel in a diagonal continuum limit

Fix a physical spatial smoothing length L>0. On each lattice with mesh a and period R=a ell in all four directions, take magnetic components B_i=a^-2 sqrt(beta) times the principal spatial plaquette angle in the complementary oriented plane (cyclic orientation). Apply the ordinary scalar spatial lattice heat operator exp(-L^2 Delta_sp) to each B_i, where Delta_sp is the positive spatial Laplacian in physical units. This is gauge invariant in U(1), uses only ONE time slice, and requires no time smearing or color transport. At a chosen spatial site form the centered square sum O_L=sum_i (B_(L,i)^2-E B_(L,i)^2). Its separated-time two-point function is in a reflection-positive scalar channel. At fixed finite a,R, section 3 gives convergence of the requisite first four moments and two-time correlation to those of the exact noncompact Gaussian field strength. The factor sqrt(beta) retains nontrivial fluctuations. Principal angles are bounded measurable at each finite lattice, sufficient for these correlations.

Compute the Gaussian continuum limit. At lattice momenta q_mu=2 pi n_mu/ell let d_mu=e^(i q_mu)-1. The Gaussian covariance on exact plaquette forms is d(d^*d)^+ d^*, with d the one-form coboundary and + the Moore-Penrose inverse. In Fourier space it projects onto exterior multiplication by the vector d_mu. For magnetic components the diagonal multiplier for B_i, apart from a^-4 and heat smearing, is (sum_(j spatial,j!=i)|d_j|^2)/(sum_mu |d_mu|^2). Cross multipliers contain the corresponding momentum products and placement phases. At zero total momentum the projection is zero. Spatial zero momentum contributes no magnetic field. The temporal Fourier sum for nonzero spatial momentum, lambda=sum_(i spatial)|d_i|^2, is

$$
\frac1\ell\sum_{q_0}\frac{e^{iq_0 n}}{2-2\cos q_0+\lambda}
=\frac{e^{-\omega n}+e^{-\omega(\ell-n)}}{2\sinh\omega(1-e^{-\ell\omega})},
\qquad \cosh\omega=1+\lambda/2 .
$$

This follows by summing the infinite-line resolvent over periodic images or solving its difference equation. Put p=2 pi spatial integer/R. At fixed R, physical time T=na tending to specified T in [0,R], omega/a->|p| and lambda/a^2->|p|^2. The smeared component covariance tends by spatial cubic symmetry and parity to delta_ij c_(L,R)(T), with

$$
c_{L,R}(T)=\frac1{3R^3}\sum_{p\ne0}|p|e^{-2L^2|p|^2}
\frac{e^{-|p|T}+e^{-|p|(R-T)}}{1-e^{-|p|R}}.
$$

The continuum diagonal numerator is |p|^2-p_i^2, temporal resolvent contributes 1/(2|p|), and cubic averaging contributes 2/3. Off-diagonal terms vanish by parity after the continuum limit. Dominated convergence at fixed R follows from centered momenta, lambda/a^2>=4|p|^2/pi^2, omega comparable to sqrt(lambda) for bounded lattice lambda, and 1-e^-ell omega bounded below for p!=0. Multipliers after the temporal sum and physical normalization are bounded by a constant times |p| exp(-c L^2 |p|^2) at fixed R. This is absolutely summable even at T=0. The finite time period is retained; no periodic trace is identified with a ground state.

As R->infinity at fixed finite T the sum converges to

$$
c_L(T)=\frac1{6\pi^2}\int_0^\infty p^3 e^{-2L^2p^2-Tp}\,dp .
$$

Extra periodic-time images vanish in the Riemann sum: away from p=0 exponentially, near p=0 use |p| coth(|p|R/2)<=|p|+2/R and elementary lattice-point counts. Gaussian smearing controls the large momentum tail. This is the vacuum Maxwell magnetic covariance, also obtained by the transverse Gaussian transfer. Wick's rule gives the scalar correlation

$$
C_L(T)=6c_L(T)^2
=\frac1{6\pi^4}\left(\int_0^\infty p^3e^{-2L^2p^2-Tp}\,dp\right)^2 .
$$

It has C_L(0)>0 finite. It is the Laplace transform of the positive measure with density

$$
\frac{d\mu_L}{dE}=\frac1{6\pi^4}\int_0^E p^3(E-p)^3
e^{-2L^2[p^2+(E-p)^2]}\,dp,\qquad E>0.
$$

Every interval (0,epsilon) has strictly positive spectral mass. Equivalently C_L(T) is asymptotic to 6/(pi^4 T^8) as T->infinity by scaling p by T and dominated convergence. The nonzero centered resolved scalar channel is gapless despite spatial smoothing at fixed L. This is physical-time correlation, not smoothing-time evolution.

A single diagonal Wilson sequence realizes these conclusions: take R_j=2^j, choose dyadic ell_j=2^(j+k_j), a_j=2^-k_j with k_j increasing sufficiently rapidly that the Gaussian finite-lattice correlations approximate fixed-R_j continuum correlations to error 1/j on a growing finite list of positive rational times and at zero (nearest lattice times). Then choose beta_j>=j sufficiently large to satisfy the strict signed bias of section 2 and the compact-measure moment convergence to the Gaussian correlations to error 1/j on that list. The lists may exhaust nonnegative rationals, including all positive-time Gram entries; the same diagonal construction applies to finitely many smeared field-strength polynomial moments. The limiting displayed scalar kernel is continuous with positive Laplace representation and is the vacuum free-field scalar sector. Its spectral support accumulates at zero. This is a constructed compact Wilson trajectory, not a proof at fixed beta or prescribed logarithmic beta(a). Couplings may grow arbitrarily fast as required by finite-volume Laplace convergence. No claim about the selected non-Abelian continuum phase. We do not transfer the Villain-action Coulomb phase theorem to the Wilson action.

## 5. Consequence

The signed microscopic orientation mechanism by itself is not a sufficient mass-generation criterion: an actual compact Wilson family has it at every chosen cutoff and a nonzero spatially resolved physical scalar sector with arbitrarily low excitation energies. This rules out extrapolating just the sign or its compact-curvature algebra, not a specifically non-Abelian quantitative enhancement. On SU(2) the exact physical factorization locates the unresolved quantity in the low-energy vacuum source response, with precise time placements and contact subtraction. Next target: genuinely non-Abelian estimates of this response or physical contraction for the dense resolved observable algebra on the actual running trajectory. A bound on one scalar channel is not a whole-space gap. No new sampling, certification or independent review.

## 6. Replay and admission

CONTROL 583b3e14607d4170b6d9f6e4f409284e, output SHA256 981b4a8c82d8d08c5c01834e6eda56efd2b48075f4d995157a138e74ecd983e7: 96 exact finite source-factor and susceptibility controls, three Abelian lattice incidence/flat trace checks, exact rational full compact U(1) field identities, symbolic signed comparison, 64 floating Fourier projection checks, 36 periodic temporal resolvents, scalar density coefficient and asymptotic checks. These are regression controls, not independent mathematical verification or simulation of a continuum trajectory. Source gate passed. Prior Programme #4289 merged e1b6cea3a3f793583ca41cf72d7d55bafc66c611. No controller/certification mutation. Final candidate replay in PR comments.
