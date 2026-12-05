# NS-CI-R014-A2-L5-52 — Moving annular probe and signed stress-charge dichotomy

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-51 merge 65f32d165644a34c1d1a05d55bae73aeefa76daa, blob 7ecd309032efcbfd3e1b22a830fe0c02277f9df7. Integration base dae3ce8f3768cd70997f6fb9f0ee06ceb9248414. This is an equation-level localized necessary cost for loss of a signed annular readout, with no global Wiener coherence assumption. It does not prove that loss of one readout destroys all coherence, that the cost is A2-integrable, or that A2 holds. No certification.

## 1. Heat-compensated moving observation

Let u be an unforced finite-energy Leray-Hopf solution on R^3 with viscosity nu>0, in its weakly continuous L2 representative. Use the same strict-high LP selector convention as L5-51: every p>Q satisfies ||u_p||_infty < c0 nu lambda_p, and Lambda=lambda_Q. If there is no finite Q, interpret Lambda as infinite. The estimates below also hold for classical solutions.

Fix a starting time t0 and a frequency lambda>=4, with the closed interval J=[t0,t0+tau], tau=1/(nu lambda^2), inside the solution's domain. Fix a real even smooth radial multiplier m supported in 1/2<|k|<2, identically one on 3/4<=|k|<=5/4, 0<=m<=1. Suppose a point X0 and a real unit vector e give

    A = e dot [m(D/lambda)u(t0)](X0)>0,   R=A/(nu lambda).

This is an observable amplitude, not a Fourier coherence or future persistence assumption. For a conventional smooth radial low-pass S_b with real symbol equal to 1 on |k|<=b and zero for |k|>=2b, set kappa=lambda/16, choose 0<mu<=kappa, and split

    v=S_mu u,  M=(S_kappa-S_mu)u,  H=(1-S_kappa)u,
    u=v+M+H.

The fixed cutoff v has a bounded spatial supremum and Lipschitz norm uniformly in time by Bernstein and the energy bound. The moving centre X solves X'=v(t,X), X(t0)=X0, in the Caratheodory sense (measurable time, uniformly Lipschitz bounded spatial vector field). Write b(t)=X'(t).

Define the real vector test phi(t,x) by the inverse Fourier transform in x of

    exp(-i k dot X(t)) exp(nu(t-t0)|k|^2) m(k/lambda) P_k e,

where P_k=I-k tensor k/|k|^2 and the standard inverse-transform normalization is used. The pressure projector is smooth on this annulus, so phi is solenoidal and Schwartz in space, of zero integral. The anti-heat factor is harmless because nu(t-t0)lambda^2<=1 and the multiplier has compact support. By differentiation,

    (partial_t + nu Delta + b(t) dot grad)phi=0.

Let C(t)=integral u(t,x) dot phi(t,x) dx. At t0, C(t0)=A because u is solenoidal. This is a signed readout, not an assertion of a single phase for the entire velocity. For every t in J,

    C(t)=e dot [m(D/lambda)exp(-nu(t-t0)Delta)u(t)](X(t)),

where the operator means the combined compactly supported multiplier, not an unbounded inverse heat operator applied separately. Its convolution kernel has L1 norm bounded by an absolute filter constant uniformly on J. Only O(1) physical LP blocks of frequencies comparable to lambda contribute. Thus whenever C(t)>=A/2 at an a.e. time with a finite selector,

    max_{p: lambda_p comparable to lambda} ||u_p(t)||_infty >= c A.

If R>=R_* for a fixed sufficiently large threshold constant, some such p violates the strict-high condition and Lambda(t)>=c lambda.

## 2. Exact signed identity; sweeping and low-low stress vanish

The actual weak equation implies, a.e. in J,

    C'(t)= S(t)
         = integral [(u-b) tensor (u-b)] : grad phi dx,

using (a tensor d)_{ij}=a_i d_j and (grad phi)_{ij}=partial_j phi_i. Indeed, the time derivative of the test cancels viscosity and the transport contribution b dot grad; the nonlinear term is integral u_i u_j partial_j phi_i. The other constant cross term integrates to zero by div u=0, and the constant-constant term integrates to zero. Pressure disappears because div phi=0. This identity is invariant under a spatially uniform transport velocity when the centre moves with that velocity. The test has no artificial viscous loss.

Justification in the Leray class: u tensor u is uniformly L1 in space, u is uniformly L2, and the translated test, its time derivative a.e., and its spatial derivatives have bounded relevant Schwartz seminorms on the compact interval (the path is absolutely continuous and bounded there). The usual solenoidal weak test identity extends to these tests: write a Schwartz vector potential using the multiplier ik cross/|k|^2 on the annulus, cut off the potential on expanding balls and take its curl, and approximate in time by smooth tests. The compact solenoidal approximants and their derivatives converge in the required L2 and uniform spatial norms; time mollification of the Lipschitz time-dependent test converges in integrated norms. Weak L2 continuity supplies the endpoint pairings. In particular C is absolutely continuous and the identity holds in integrated form at every endpoint. No regularity of the full velocity along X is used.

Since v+M=S_kappa u is supported in |k|<=2kappa, the product (v+M-b) tensor (v+M-b) has distributional Fourier support in |k|<=4kappa=lambda/4 (constants contribute at zero). It pairs to zero with grad phi, whose support is |k|>lambda/2. Therefore the signed stress is exactly

    S(t)=integral [H tensor H + H tensor M + M tensor H
                      + H tensor (v-b) + (v-b) tensor H] : grad phi dx.

In particular every surviving interaction includes a component H at frequencies >=kappa, and the far-low v enters only through its spatial increment from the probe centre. This is an exact removal of sweeping and low-low contamination, not the assertion that lower-mode deformation or pressure gradients never affect the observable.

## 3. Local stress estimate

Set W_lambda(t,x)=lambda^3(1+lambda|x-X(t)|)^(-8), and B_H^2=integral W_lambda |H|^2, B_M^2=integral W_lambda |M|^2, L=||grad v||_infty. The annular multiplier is uniformly smooth after rescaling; integration by parts in frequency gives

    |grad phi| <= C lambda^4(1+lambda|x-X|)^(-9)
               <= C lambda W_lambda.

In particular |x-X| |grad phi| <= C W_lambda. Since |v(t,x)-b(t)|<=L(t)|x-X(t)| and integral W_lambda is a fixed finite number, Cauchy-Schwarz gives

    |S(t)| <= C [lambda B_H(B_H+B_M)+L B_H].

Define the local mixed tail stress charge

    K(J')=integral_{J'} B_H(B_H+B_M) dt

for any subinterval J' of J. This has the scaling of velocity squared times time (invariant under fixed-viscosity NSE rescaling when all cutoffs and the path are rescaled). It is not itself the Leray dissipative energy or selector budget. A useful exact signed refinement is that only the accumulated negative contribution of S can lower C: C(t)=A+integral S. Hence loss to A/2 forces -integral S=A/2, and the negative part has integral at least A/2. Bounding its absolute value is sufficient, not necessary; sign cancellations have not been discarded from the underlying identity.

## 4. Remove the far-low deformation cost using the energy bound

Let E=sup_{J}||u(t)||_2, finite. Bernstein (or Fourier Cauchy-Schwarz on the low ball) gives L<=C E mu^(5/2). Young's inequality gives L B_H <= (lambda/2)B_H^2+(1/(2lambda))L^2. Consequently for any J'=[t0,t] contained in J,

    |C(t)-A| <= C lambda K(J') + C E^2 mu^5/(nu lambda^3).

The last term uses |J'|<=tau. Choose mu<=lambda/16 satisfying

    E^2 mu^5 <= c_* nu A lambda^3

with sufficiently small fixed c_*>0 depending on the filters. This is always possible for A>0 and finite E; E cannot be zero here. In particular, for R>=R_* the choice

    mu = min(lambda/16, (c_* nu^2 R_* / E^2)^(1/5) lambda^(4/5))

works. This is a fixed-in-time scale for the episode, not a differentiation of the moving dissipation index. The exponent 4/5 is the energy-Bernstein strain cutoff appearing here because of the parabolic duration and the normalization A=R nu lambda. It is not a sharp general dynamical cutoff.

Now assume R>=R_*. There are two alternatives:

* If the signed readout never falls to A/2 over J, the actual selector satisfies Lambda>=c lambda a.e. on J, and integral_J Lambda^2 dt >= c/nu.
* Otherwise let t1 be the first crossing of A/2, which exists by absolute continuity. The signed identity and absorbed far-low bound imply

      K([t0,t1]) >= c A/lambda = c nu R.

  The signed observable itself also satisfies -integral_[t0,t1] S=A/2. Until the first crossing, the selector is activated at comparable scale a.e.; thus there can be a selector cost as well. A single probe crossing need not mean the entire frequency band becomes inactive, nor that local coherence in every direction or phase has been destroyed.

This is a genuine whole-space PDE dichotomy without the global exponentially narrow Fourier corridor of L5-51. The failure charge is scale-invariant and grows with normalized overshoot, but it is a *different* local mixed stress budget. It is not established that this second charge must also incur a scale-independent selector or Leray cost.

## 5. Precisely what the known budgets buy

For H and M, fixed smooth multipliers are bounded on Lp for 1<p<infty, with scale-independent constants. Fourier support gives

    ||H||_2 <= C lambda^(-1)||grad u||_2,
    ||M||_2 <= C mu^(-1)||grad u||_2.

Using W_lambda<=lambda^3 gives B_H<=C lambda^(1/2)||grad u||_2 and B_M<=C lambda^(3/2) mu^(-1)||grad u||_2. Thus

    K(J') <= C lambda^2/mu integral_{J'} ||grad u||_2^2 dt.

A crossing under the absorbed far-low bound forces only

    nu integral_[t0,t1] ||grad u||_2^2 dt
         >= c nu A mu/lambda^3 = c nu^2 R mu/lambda^2.

Even at the largest admissible mu<=lambda/16 the expression on the right is at most a constant times nu^2 R/lambda; it is not a scale-independent lower bound as lambda increases with R fixed. For a fixed fraction cutoff mu=lambda/16, the absorption condition may fail; nevertheless L^2<=C mu^3||grad u||_2^2 yields directly from Section 3 and Young the unconditional first-crossing lower bound c nu A/lambda^2=c nu^2 R/lambda. This uses the path for that fixed fraction cutoff, not an inference about a crossing for a different moving centre. Neither bound by itself prevents an infinite number of separated high-frequency episodes from fitting within the finite dissipation budget.

There is also a critical-norm estimate: Holder and ||W_lambda||_(3/2)<=C lambda imply B_H^2+B_M^2<=C lambda ||u||_6^2, so on any J' of length <=tau,

    K(J') <= C lambda integral_{J'} ||u||_6^2 dt
           <= C nu^(-1/2) (integral_{J'} ||u||_6^4 dt)^(1/2).

Thus a loss branch has integral ||u||_6^4 dt >= c nu^3 R^2, if that integral is finite (otherwise the lower bound is automatic). This is the critical integrability objective itself, not an available budget. Using its finiteness to finish A2 would be circular.

For comparison, the earlier L5-15 scalar turnover fixture has nu=1, R_n=2^n, lambda_n=R_n^4, amplitude A_n=R_n lambda_n, duration 1/(R_n lambda_n^2), and energy level R_n^2/lambda_n. A model local tail amplitude B_H=A_n, B_M=0 on the episode yields K_n=R_n, while the selector charge is 1/R_n and the dissipative energy cost is R_n/lambda_n=R_n^(-3). This obeys the scaling of the displayed local-to-global dissipation upper estimate at a fixed fraction cutoff; it is not an actual solution or a realization of the signed probe loss. It illustrates why these budget comparisons cannot establish summability of K without additional equation-specific information. No assertion is made that actual NSE realizes that scalar ledger.

## 6. Frontier

The prior L5-51 initial-global-coherence theorem is complemented by a general moving-probe loss identity and alternative charge for actual Leray-Hopf dynamics. Neither large global Wiener residual nor uniform low-mode sweeping prevents the derivation. The remaining problem is to bound or charge the signed *destructive* stress containing at least one genuinely high-frequency factor, relative to actual selected episodes. Possible next routes: adaptive probe phase or polarization (loss of one signed readout may be harmless rotation); time-integrated sign cancellation; strict-high/near-active decomposition and spatially localized dissipation; or a provable charge when the probe leaves the passband. The present estimate does not guarantee that the mixed tail stress is controlled by A2 plus Leray, and it does not address the selection and packing needed for a non-summable global cost. No A2 closure, arbitrary-packet parabolic residence, or certification claim. L5 active; L3/L4 closed; MATHCERT interface-only; blind cohort untouched.

Candidate disposition:
MOVING_HEAT_COMPENSATED_ANNULAR_PROBE_REMOVES_SWEEPING_AND_LOW_LOW_STRESS__SELECTOR_OR_SCALE_INVARIANT_LOCAL_TAIL_CHARGE__SIGNED_STRESS_SUMMABILITY_OPEN.
