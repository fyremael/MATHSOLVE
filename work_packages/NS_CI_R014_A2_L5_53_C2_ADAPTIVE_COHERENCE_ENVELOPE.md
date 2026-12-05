# NS-CI-R014-A2-L5-53 — Adaptive annular coherence envelope and summable far-low strain

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-52 merge 50f015f9efb54e75867c83ba8cc1a15de4fcc305, blob 0382d576030e1d0a56eeb9c07c5c5f0724bf4ca6; integration base is that merge. Complementary predecessor L5-38 far-low jet-cost hierarchy. Actual unforced whole-space Leray-Hopf dynamics; conditional A2 for the summability result. This is a phase/polarization-insensitive annular amplitude envelope, not a classification of all local waves or a proof of A2.

## 1. Optimize the observable, not the trajectory

Let J=[t0,t0+tau], tau=1/(nu lambda^2), lambda>=4, contained in the solution domain. Let m be the smooth radial annulus multiplier of L5-52, supported in 1/2<|k|<2 and equal to one on 3/4<=|k|<=5/4. Choose a nonnegative smooth function chi on [-1,1], bounded by one, zero on [-1,1/2], positive near 1. Let n range over the unit sphere and r over [1/2,2]. Put

    T_(r,n)(t,k)=exp(nu(t-t0)|k|^2) m(k/(r lambda)) chi(n dot k/|k|),
    Z(t,x,r,n)=T_(r,n)(t,D) u(t,x) in C^3,
    A(t)=max_(x,r,n) |Z(t,x,r,n)|.

The complex cap response retains both quadratures; its Euclidean Hermitian norm is unchanged by multiplication by a common complex phase or a unitary change of output polarization. This is a statement about the observed response, not invariance under arbitrary frequency-dependent phases of the velocity. The maximum over x is translation-invariant; the sphere of n and Euclidean norm give invariance under rigid rotations of the spatial field and its vector components. The compact r-bank permits changes among comparable frequencies, not invariance under arbitrary dilation or frequency transfer outside that bank. The envelope can change when the spatial or spectral distribution changes. It is not a metric on an intrinsic equivalence class of all waves.

At t0, averaging the cap over uniform sphere measure gives the radial multiplier times the positive constant a_chi=integral chi(n dot e) dn (independent of the unit vector e). Thus

    A(t0) >= a_chi ||m(D/lambda)u(t0)||_infty.

The bank does not assume directional coherence of the entire field. Each combined multiplier is supported in lambda/4<|k|<4lambda. Its rescaled derivatives of every fixed order are uniformly bounded over J, r,n; the antiheat exponent is at most 16. Its convolution kernel has uniformly bounded L1 norm. Hence A(t) <= C max_(p: lambda_p comparable to lambda)||u_p(t)||_infty. If A(t)>=A0/2 with A0=A(t0)=nu lambda R, R>=R_* for sufficiently large fixed R_*, then at least one such block violates the strict-high threshold and Lambda>=c lambda. This is the actual velocity selector.

## 2. Exact weak dynamics of the maximum

Use the weakly continuous L2 representative of u. The pressure-projected weak equation, tested against the annular Schwartz kernels (justified by the solenoidal vector-potential approximation in L5-52), gives

    partial_t Z = F = -T_(r,n)(t,D) P div(u tensor u)

as a time-integrated equality at every (x,r,n). The multiplier time derivative cancels viscosity exactly. For the tensor divergence use (a tensor b)_(ij)=a_i b_j, (div F)_i=partial_j F_ij. For any fixed lambda the maps u tensor u in L1 to F in C_0(R^3 x [1/2,2] x S^2; C^3) have bounded operator norm, continuous in t (smooth kernels uniformly bounded and vanishing at spatial infinity). This follows first for compactly supported L1 functions by kernel decay and uniform continuity, then for L1 by approximation. The same holds for u in L2 to Z by the L2 kernel bound. Strong measurability of u follows from weak continuity in separable L2; u tensor u is strongly measurable in L1. Thus F is Bochner integrable in C_0 on J by the energy bound. The time-integrated equality proves Z is absolutely continuous there and differentiable in that norm a.e., with derivative F (Bochner Lebesgue differentiation). In fact it is Lipschitz for fixed lambda. No classical continuation is needed.

The norm A is absolutely continuous and differentiable a.e. When positive, it attains its maximum because Z vanishes at infinity uniformly in the compact bank. At every time at which both derivatives exist and A>0, for ANY maximizing (x,r,n), put q=Z/|Z|. Then

    A' = Re(conjugate(q) dot F).

Proof: for fixed maximizing parameter, the function |Z| touches A from below at that time; differentiability on both sides implies equality of their derivatives. Also Re(conjugate(q) dot partial_j Z)=0 at the spatial maximum, by spatial smoothness. There is no differentiation of an optimizing path or of a cap or scale label. Arbitrary changes of maximizing label are allowed. Components of F tangent to the response sphere (including infinitesimal common phase and polarization rotations) make zero radial contribution. A crossing A=A0/2 is therefore loss of the entire bank envelope, not merely loss of a signed coordinate at one location. It still need not be loss of coherence outside this finite-scale bank.

## 3. Exact removal of sweeping and low-low interactions at a maximum

Fix kappa=lambda/64 and allow a measurable instantaneous cutoff 0<mu(t)<=kappa. Let S_b be the low-pass of L5-52, equal to one on |k|<=b and zero on |k|>=2b. Write v=S_mu u, M=(S_kappa-S_mu)u, H=(1-S_kappa)u, u=v+M+H. At any maximizing (x,r,n), take the spatially constant vector b=v(t,x). Algebraically

    -T P div[(u-b) tensor (u-b)] = F + b dot grad Z.

This identity uses div u=0, constant b, and P u=u. Pairing radially at the maximum removes the last term exactly. No derivative of mu or b occurs. The product of the two low factors (v+M-b) has Fourier support <=4kappa=lambda/16, disjoint from the probe. Therefore

    A' = Re(conjugate(q) dot (F_mix+F_low)(t,x)),
    F_mix = -T P div[H tensor H+H tensor M+M tensor H],
    F_low = -T P div[H tensor (v-b)+(v-b) tensor H].

Here T is the maximizing bank multiplier at that instant and b is fixed in the spatial convolution. The identity includes pressure through P; no unprojected pressure estimate is used.

A further exact frequency localization improves L5-52. Choose a fixed smooth radial guard multiplier p_g(k/lambda) equal to one on lambda/5<=|k|<=5lambda and supported in lambda/8<|k|<8lambda. Denote U_g=p_g(D/lambda)u, G=||U_g||_infty. In F_low we may replace H by U_g exactly: the low factor including b has frequency <=lambda/32, the output is between lambda/4 and 4lambda, so the only possible partner frequencies lie in [7lambda/32,129lambda/32], where both the high-pass and guard symbols are one. This follows from distributional support of convolutions (low multiplier has compact support; alternatively approximate L2 Fourier transforms and pass in product L1, treating constants separately). Far-high components cannot participate in this low-high term. G is finite, measurable, and bounded for fixed lambda by C lambda^(3/2)||u||_2; no global Wiener condition.

## 4. A local radial stress estimate and adaptive far-low cutoff

Let W_(lambda,x)(y)=lambda^3(1+lambda|y-x|)^(-8), B_H(x)^2=integral W_(lambda,x)|H|^2, B_M(x)^2=integral W_(lambda,x)|M|^2, and L=||grad v||_infty. The projected tensor-divergence kernel of T has uniform bound C lambda^4(1+lambda|y-x|)^(-9). Therefore, by weighted Cauchy-Schwarz and |v(y)-v(x)|<=L|y-x|,

    |F_mix(t,x)| <= C lambda B_H(x)(B_H(x)+B_M(x)),
    |F_low(t,x)| <= C L G.

The second estimate uses the exact guard substitution and the first absolute spatial moment of the kernel, which is bounded uniformly in lambda. In particular, at any maximum,

    -A'/A <= C lambda B_H(B_H+B_M)/A + C L G/A.

The far-low term is now proportional to a guard-band amplitude, not the full high tail. A fixed guard-dominance hypothesis G<=M_0 A would make this term integrable relative to A under the L5-38 far-low strain budget. We can instead eliminate that hypothesis by moving the cutoff algebraically, at the cost of including more intermediate frequencies in M.

Assume A2, Lambda in L^2_t, and use Leray D(t)=nu||grad u||_2^2 in L^1_t. At times with A>0 and finite Lambda define

    theta(t)=A(t)/(A(t)+G(t)),
    mu(t)=min(kappa,[theta(t) Lambda(t)]^(2/3)).

Use the fixed frequency units of the L5-38 hierarchy; the cutoff may also be expressed with a fixed reference unit and corresponding constants. At exceptional times use kappa. No spatial derivative of the cutoff is involved. Fourier Cauchy-Schwarz yields L<=C mu^(3/2)||grad u||_2 (apply Cauchy-Schwarz on the low ball to |k| uhat). Hence

    L G/A <= C Lambda ||grad u||_2 theta G/A
          <= C nu^(-1/2) Lambda D^(1/2) =: b_*(t).

In particular b_* is integrable over the entire time domain under A2+Leray and its integral is bounded by C nu^(-1/2)||Lambda||_L2 ||D||_L1^(1/2). The cutoff is allowed to become arbitrarily small when G/A is large. There is no claim of a lower bound on mu or of summability of the enlarged M.

For rigorous episode integration with A>=A0/2, choose a measurable maximizing parameter. Such a choice exists: Z is continuous in t in C_0, its maxima over the compact interval with A>=A0/2 lie in one compact spatial ball (uniform spatial vanishing by compactness of the time image in C_0), and the compact-valued argmax correspondence admits a measurable selection by the measurable maximum theorem. Alternatively take the largest value of B_H(B_H+B_M) over the maximizing set, a measurable maximum of a spatially continuous function with measurable time dependence. All estimates hold at every maximizing parameter, so neither uniqueness nor an absolutely continuous path is required. Fix such a selection for the charge.

Define K(I)=integral_I B_H(x(t))(B_H(x(t))+B_M(x(t))) dt. If A0=nu lambda R, R>=R_*, there are the following alternatives.

(i) No first crossing of A0/2 in J: actual selector charge integral_J Lambda^2 dt>=c/nu.

(ii) First crossing at t1: exact radial loss gives

    log 2 = -integral_[t0,t1] A'/A dt
          <= (2C lambda/A0) K([t0,t1]) + C integral_[t0,t1] b_* dt.

Here constants can be absorbed into b_*; its bound remains as above. Thus either the common A2/Leray far-low budget spends a fixed positive amount, or K>=c A0/lambda=c nu R. The logarithmic identity counts only net radial loss; the upper bound on the residual uses absolute magnitude and is not a signed cancellation estimate for F_mix.

For any finite or countable collection of disjoint selected episode intervals with R>=R_* in a finite-budget A2 time domain, the number of (i) is bounded by C nu integral Lambda^2. The number of (ii) assigned to the far-low branch integral b_*>=c is bounded by C integral b_*. Both bounds are uniform in episode scales and guard ratios. All other crossings have K>=c nu R. Thus the far-low contribution cannot repeatedly destroy the optimized readout at no cost. This count is conditional on disjointness; no selection or packing theorem is asserted.

## 5. Exact boundary and budget comparison

The optimized observable has removed fixed-coordinate phase and polarization loss, uniform translation, cap selection and comparable-frequency label changes as observer artifacts. The remaining radial stress is a property of the actual weak equation and a loss of the whole specified bank. The adaptive cutoff charges far-low deformation to a common finite budget without requiring global spectral coherence or guard dominance. However the mixed high/intermediate term can include all frequencies above the shrinking mu. L5-52's estimate, applied instantaneously, remains

    B_H(B_H+B_M) <= C lambda^2/mu ||grad u||_2^2.

It is not uniformly integrable across scales or vanishing mu from A2+Leray. Its critical L6 comparison would again use the desired objective. Neither the finite bank nor this estimate proves global destruction of coherence: transfers outside the bank may remain dynamically active. The scalar turnover separator of L5-15/L5-52 still blocks closure from magnitude budgets alone; it is not an actual solution.

Next: split the residual radial stress into near-active interactions and strict-high paired tails using the actual selector; seek a signed or scale-transfer estimate with summable charge, rather than applying the absolute global bound. Include the possibility of migration beyond the bank and do not assume disjoint episodes are available. A2 open, L5 active, L3/L4 closed, MATHCERT interface-only; blind cohort untouched.

Candidate disposition:
OPTIMIZED_COMPLEX_ANNULAR_ENVELOPE_REMOVES_SIGNED_READOUT_ROTATION_AND_SWEEPING__ADAPTIVE_GUARD_CUTOFF_MAKES_FAR_LOW_LOG_LOSS_SUMMABLE_UNDER_A2_LERAY__MIXED_RADIAL_STRESS_AND_PACKING_OPEN.
