# NS-CI-R014-A2-L5-50 — Coherent escaping-band amplitude reconstruction

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-49 merge 71a2c94d6ef0c6fe41589e32227168e874fbe098, blob 7c5d3f3310047e8dcc9e7a2b74fa3c6303abd019; L5-35 blob 727b82d1830857c8ebc5d47a4a5be99a48842ba6. Integration base 43c71c007de013cf2153bd872a876402c8541e4a. This is a uniform two-parameter scalar normal-form theorem and a conditional periodic carrier reconstruction, not a selected whole-space NSE theorem. No MATHCERT certification.

## 1. Why the single-coefficient route loses information

Use normalized circle measure for Fourier coefficients and norms in this tranche; fixed factors of 2pi in L5-49's moment integrals do not affect uniform estimates. Write epsilon=e in (0,1/2], and use exactly the smooth family in L5-49, including the fixed smooth periodic k, ramp j, map chi, phase source G, and initial profile 1. In its notation J=chi_Z, H=F_Z, xi=H/J, and limiting amplitude A_0=exp(-integral xi^2 ds). On the plateau P_e=[s_*,s_*+e^2] and arc I, J=e^2, 1/(2e)<=xi<=1/e, and A_0>=exp(-3).

This carries order e^2 mass on I in physical coordinates. Even a lower mass bound of this size on |n|~1/(he) yields only a single coefficient of size >=c h^(1/2)e^(3/2) from O(1/(he)) modes. Under the L5-31 amplitude normalization A_car=nu N R_car, h=r^(-1/3), r<=R_car, the threshold ratio from that argument is >=c R_car h^(3/2)e^(5/2). It is not a uniform constant in arbitrary varying e. The full shell supremum need not be as small as the largest single coefficient.

## 2. Uniform finite-h approximation for the actual scalar equation

Consider the exact periodic scalar equation, with the L5-49 prescribed real v,G, zero residual and initial Phi=1,

    Phi_s+v Phi_Y+iG Phi/h=h^2(Phi_YY-Phi).

All constants below may depend on the fixed k, eta, S=4 and filter, never on e or h. Let f=F o chi^(-1), a=A_0 o chi^(-1), and U=a exp(-if/h). Then (partial_s+v partial_Y)f=G, (partial_s+v partial_Y)a=-f_Y^2 a, f_Y=xi o chi^(-1), and U(0)=1. Since J>=e^2, |H|+|H_Z|+|H_ZZ|<=C e, and |J_Z|+|J_ZZ|<=C, differentiation gives

    |xi|<=e^(-1), |xi_Z|<=C e^(-3), |xi_ZZ|<=C e^(-5).

For L=integral_0^s xi^2 dt, |L_Z|<=C e^(-4) and |L_ZZ|<=C e^(-6). Differentiating A_0=exp(-L) with L>=0 gives |(A_0)_Z|<=C e^(-4), |(A_0)_ZZ|<=C e^(-8). Chain rule in Y yields

    |f_YY|<=C e^(-5), |a_Y|<=C e^(-6), |a_YY|<=C e^(-12).

In the last bound use a_YY=J^(-2)(A_0)_ZZ-J^(-3)J_Z(A_0)_Z evaluated at the inverse map. Substitution into the exact equation gives the residual

    (partial_s+v partial_Y+iG/h-h^2(partial_Y^2-1))U
      = exp(-if/h)[-h^2(a_YY-a)+ih(2 f_Y a_Y+f_YY a)].

Its uniform supremum is at most C(h e^(-7)+h^2 e^(-12)). For W=Phi-U the same real-drift, imaginary-potential parabolic equation holds with negative residual and W(0)=0. The modulus inequality follows by differentiating (|W|^2+delta^2)^(1/2), using Cauchy-Schwarz on the diffusion term and passing delta->0 (the imaginary scalar potential contributes zero to the modulus derivative). The scalar maximum principle on the circle yields

    sup_[0,S] ||Phi-U||_infty <= C(h e^(-7)+h^2 e^(-12)).

This is a simultaneous uniform sufficient corridor, not an optimal exponent. No bound on v_Y in the modulus estimate is needed because the drift is in nondivergence form. Existence for each positive h,e follows from smooth periodic linear parabolic theory; no uniform classical derivative estimate is assumed.

## 3. Smooth band projection retains local amplitude

Fix a real even smooth compactly supported multiplier m on R, with 0<=m<=1, m=1 for 1/2<=|q|<=1 and m=0 outside 1/4<|q|<2. Write delta_h=h e. Let T_delta be the periodic Fourier multiplier m(delta n). Define K(t)=(2pi)^(-1) integral exp(iqt)m(q)dq, a Schwartz function. On periodic functions the exact operator is

    T_delta U(Y)=integral_R K(t) U(Y-delta t)dt.

Its infinity operator norm is bounded by ||K||_1 uniformly. Taylor expansion of f on a periodic lift gives

    |f(Y-delta t)-f(Y)+delta t f_Y(Y)|
       <= (delta^2 t^2/2)||f_YY||_infty.

Since a<=1 and |exp(ix)-exp(iy)|<=|x-y|, the exact convolution and Fourier inversion imply

    ||T_delta U - m(-e f_Y) U||_infty
       <= C[delta ||a_Y||_infty
             +(delta^2/h)||f_YY||_infty]
       <= C(h e^(-5)+h e^(-3)).

The sign is from the negative phase exp(-if/h); the even multiplier selects both signs. Combining with Section 2 gives

    ||T_delta Phi - m(-e f_Y) U||_infty
       <= C(h e^(-7)+h^2 e^(-12)).

On Y=chi(s,I), s in P_e, e f_Y lies in [1/2,1], so m=1 and |U|=a>=exp(-3). There exists a fixed c_*>0 such that for every 0<e<=1/2 and 0<h<=c_* e^7,

    |T_(he) Phi(s,Y)|>=exp(-3)/2
    for all s in P_e, Y in chi(s,I).

Indeed h e^(-7)<=c_* and h^2 e^(-12)<=c_*^2 e^2. The result is pointwise and uniform across the degenerating family, with no diagonal selection or inference from moments. Local amplitude survives spectral dilution because a coherent shell recombines many coefficients. This does not assert that arbitrary spectral measures or arbitrary phases yield this behavior.

## 4. Periodic physical carrier and selector charge

On a physical torus with X=N x_1, Y=N x_2 (N a positive integer on the standard 2pi torus), define the vertical reconstructed carrier

    z(t,x)=A_car Re[exp(iX) Phi(s,Y)],
    dt=h^2/(nu N^2) ds, A_car=nu N R_car.

Use a standard smooth inhomogeneous dyadic LP partition in physical frequency with fixed finite annular overlap, and lambda_p comparable to 2^p. Take h e small enough that the support of T_(he) on z is contained in a physical annulus with radii fixed multiples of N/(he). The transverse multiplier acts on the real carrier because m is real and even. Taking the supremum over X gives

    ||T_(he) z||_infty=A_car ||T_(he) Phi||_infty.

Only O(1) dyadic blocks intersect the filtered support (the number is independent of h,e,N). For the explicit periodic carrier z, use the LP partition of unity and the uniform L-infinity norm of the transverse filter to obtain

    A_car exp(-3)/2 <= ||T_(he) z||_infty
       <= ||K||_1 sum_{p in intersecting blocks} ||Delta_p z||_infty.

Consequently for every s in P_e at least one such p has ||Delta_p z||_infty>=c A_car and lambda_p~N/(he), with uniform constants. The selected index may vary with time. The ratio to the viscous threshold scale satisfies

    lambda_p^(-1)||Delta_p z||_infty>=c nu R_car h e.

For the isolated vector carrier u=(0,0,z), the same estimate applies to ||Delta_p u||_infty. More generally the same conclusion requires the full physical field to retain this projected carrier amplitude (e.g. it is the vertical component of the field). No claim for arbitrary superposed/cancelling fields or a localized whole-space packet is made. For the L5-31 relation R_car>=r=h^(-3), the ratio divided by nu is at least c e/h^2. It exceeds any fixed positive threshold c_0 for sufficiently small c_* in h<=c_*e^7. A violating shell must have p<=Q in the programme's strict-high convention. Hence the selector computed for this reconstructed periodic field obeys Lambda>=c N/(he) throughout P_e (if Q is infinite the lower bound is automatic; smooth field has finite Q). Integrating in physical time,

    integral_{t(P_e)} Lambda^2 dt >= c/nu,

since |P_e|=e^2. This is an actual LP lower bound for the reconstructed field, not just an exponent calculation. It is not an unforced periodic NSE solution in general: v,G are imposed scalar coefficients, and no horizontal NSE equation or selected whole-space extraction was proved. The theorem does not establish a charge for an arbitrary NSE packet.

## 5. General local criterion and open boundary

The filter proof identifies a transferable sufficient local criterion: for a WKB field a exp(-if/h) in the transverse coordinate, uniform amplitude a>=a_*>0 at one location with e f_Y in the passband, bounded a, a small error in L-infinity after projection (or before, by uniform kernel norm), and small he ||a_Y||_infty+(he)^2 ||f_YY||_infty/h imply a uniform filtered amplitude. A physical LP transfer with a uniform reconstruction lower bound, sufficient carrier Reynolds amplitude R_car h e, and a time set of measure >=c e^2 then suffices for c/nu charge. The explicit L5-49 family meets these conditions in the conservative corridor h<=c_*e^7, but the corridor is not claimed necessary. A selected whole-space NSE packet may lack local coherence, have nontrivial multidimensional geometry, have significant projection errors, or lie outside this corridor. No uniform estimate for such cases is inferred.

The next bounded scientific task is to derive the local band-projection/coherence contract and its two-parameter error control for actual selected packets, or construct a precise separator with destructive interference or incompatible scales. Preserve the alternative expansion/signed-source channels, episode selection/packing and continuation obligations. A2 unproved, L5 active, L3/L4 closed, MATHCERT interface-only; blind cohort untouched.

Candidate disposition:
COHERENT_ESCAPING_SHELL_RECONSTRUCTS_ORDER_ONE_AMPLITUDE_IN_UNIFORM_SCALAR_CORRIDOR__PERIODIC_CARRIER_PAYS_CHARGE__SELECTED_NSE_COHERENCE_OPEN.
