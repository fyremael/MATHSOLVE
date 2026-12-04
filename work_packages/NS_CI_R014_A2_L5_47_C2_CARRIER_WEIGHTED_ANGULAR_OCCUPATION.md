# NS-CI-R014-A2-L5-47 — Finite-band cubic angular strain and packet occupation

## Scope

Tracker MATHSOLVE#59. Protected mathematical predecessor L5-46, merge 18948c96dac5f0297daa47cb0a1c05a983054835, proof blob 475b79cac741fdefabc6f946882e4effac550f3d. Integration base 229a76ee86899511974ed9d86ed7189d9995ecab. Other inputs: L5-35 limiting frame, L5-38 amplitude-weighted angular gradient identity, L5-39 exact elliptic shear calibration, L5-31 finite coherent shear. Non-reserved conditional research; A2 open; no MATHCERT or blind-cohort adjudication.

## 1. Finite-degree angular-length theorem

Let b: T -> R^d, d>=2, be a real vector trigonometric polynomial of degree at most m, with b(Y) nonzero everywhere. Use unnormalized circle length dY on [0,2pi]. Set e=b/|b|. Then

    integral_T |e'| dY <= 2 pi m.

Proof: take any cyclic ordered partition Y_0,...,Y_l=Y_0+2pi. Let n be uniform on the unit sphere in R^d. For a pair of unit vectors p,q, the probability their scalar products with n have opposite signs is angle(p,q)/pi. Indeed the direction of the projection of n onto their span is uniform on its circle by rotational invariance; the two opposite-sign sectors have total angular length twice the angle. Collinear cases follow directly. The exceptional normals for which a partition sample vanishes have measure zero. A normal for which n dot b is identically zero is also exceptional, since b is nonzero at any chosen point. Otherwise n dot b is a nonzero real trigonometric polynomial of degree at most m; multiplying its Laurent expression by z^m gives a nonzero ordinary polynomial of degree at most 2m. It has at most 2m distinct zeros on the circle. Every strict sign change across adjacent partition samples forces a distinct zero in that open arc. Thus the number of sign changes is at most 2m almost surely. Taking expectation yields

    sum_i angle(e(Y_i),e(Y_{i+1})) <= 2 pi m.

The length of a smooth sphere curve is the limit of these geodesic polygon lengths on partitions with mesh tending to zero (or their supremum), giving the theorem. No lower bound on inf |b| enters the constant. The case m=0 has e constant. Exact b zeros are not covered; no global direction through a zero is assumed.

## 2. Cubic angular strain with carrier-amplitude weight

By the L5-38 pointwise identity, |b|^2 |e'|^2 <= |b'|^2. Multiplying by |e'| and using Section 1 gives

    integral_T |b|^2 |e'|^3 dY <= 2 pi m ||b'||_infty^2.

For the explicit extracted scalar model v(s,Y)=beta(s) B(s,Y), B=ell(s) dot e(s,Y), ||ell(s)||<=1 and ell independent of Y, this implies

    integral_T |b|^2 (-v_Y)_+^3 dY
      <= 2 pi m |beta|^3 ||b_Y||_infty^2.

The sign or spatial projection cannot increase the absolute derivative. If a different extraction includes Y-dependent projection, derivative/normalization terms, or unbounded spectral complexity, this theorem does not automatically apply.

## 3. Exact occupation interface for L5-46

Let chi be the L5-35 orientation-preserving periodic characteristic map, J=chi_Z>0, R=|A|^2, rho=JR, alpha=v_Y o chi and g=G_Y o chi. Define the physical packet density

    w(s,Y)=R(s,chi^{-1}(s,Y)).

By change of variables, exactly

    integral rho alpha_-^3 dZ = integral w (-v_Y)_+^3 dY,
    integral rho |g|^2 dZ = integral w |G_Y|^2 dY.

In particular rho is not the squared carrier amplitude. For constant C>=0 define the occupation excess

    E_C = integral_0^S integral_T
            (w-C|b|^2)_+ (-v_Y)_+^3 dY ds.

Pointwise w <= C|b|^2+(w-C|b|^2)_+. Under the finite-band extraction above,

    K_alpha := integral rho alpha_-^3 dZ ds
       <= 2 pi m C integral_0^S |beta|^3 ||b_Y||_infty^2 ds + E_C.

This is a sufficient interface, not a claim that E_C vanishes. Carrier scaling is fixed in the packet coordinates; C transforms with that normalization. If G(s,.) is a trigonometric polynomial of degree at most l with ||G||_infty<=L(s), Fourier coefficient bounds give ||G_Y||_infty <= l(l+1)L(s) (sum |k| for -l<=k<=l). Hence

    K_g := integral rho |g|^2 dZ ds
      <= l^2(l+1)^2 integral_0^S M0(s) L(s)^2 ds.

For example uniform M0, bounded degree and amplitude of G and beta, bounded ||b_Y||_infty, and uniform E_C suffice on a fixed S. Then the L5-46 budget 16 K_alpha + 8 K_g is controlled. For the L5-31 fixed finite coherent heat shear, beta=0 and G is the finite fixed heat-evolving profile; the source bound is unconditional within that periodic calibration. The generic extracted whole-space G and v are not proved to have these properties. If A(0)=1, uniform pointwise w<=C|b|^2 would already require uniform nondegeneracy at initialization; an integrated excess estimate is the less restrictive target.

## 4. Exact periodic NSE carrier: sharp occupation-weight obstruction

Reuse L5-39's unforced periodic NSE solution

    u(t,x,y,z)=a(t)(0,epsilon cos(kx),sin(kx)),
    a(t)=A_0 exp(-nu k^2 t), 0<epsilon<=1.

Its advection term vanishes, it is divergence free and solves the heat equation; its shell supremum, kinetic energy, Leray dissipation and threshold-active parabolic occupancy envelopes are uniform in epsilon with k,A_0,nu fixed, as established in L5-39. This is not a finite-energy whole-space solution.

In Y=kx use the normalized carrier b_epsilon=(epsilon cos Y,sin Y) (embedded in R^3 if desired), r^2=epsilon^2 cos^2 Y+sin^2 Y. The scalar component B=sin Y/r obeys

    B'=epsilon^2 cos Y/r^3.

On |Y-pi|<=epsilon (epsilon<=1), cos Y<=-1/2 and r^2<=2epsilon^2, so

    (-B')_+ >= 2^(-5/2) epsilon^(-1).

There r<=sqrt(2)epsilon, while r>=epsilon everywhere. For every p in [0,2),

    integral_T r^p (-B')_+^3 dY
      >= 2^(-13/2) epsilon^(p-2) -> infinity.

At p=2 the preceding angular-length theorem supplies a uniform upper bound, since m=1 and ||b'||_infty<=1. Thus the amplitude-squared exponent is sharp within this family for this absolute cubic mechanism. Higher weights p>=2 are also bounded here since r<=1.

To test the actual density change of variables, impose the scalar model v=B, G=0 with A(0)=1 on this normalized direction profile (not an assertion that it is the direction transport selected from the NSE shear). The smooth periodic flow exists for each epsilon, H=0, R=1, w=1, M0=2pi. Therefore for fixed S>0,

    K_alpha = S integral_T (-B')_+^3 dY >= S 2^(-13/2) epsilon^(-2).

All Q_j for j>0 vanish. This is an exact limiting-frame separator for inferring the weighted cubic budget from carrier scalar budgets without a packet occupation/extraction theorem. It has degenerate phase and may have nonuniform frame geometry; it is NOT a selected-packet realization, a failure of selector charge, or an A2 counterexample. The physical shear has zero x velocity; its actual trajectories are not the imposed scalar direction flow. The two claims (exact unforced carrier, conditional scalar frame) must not be conflated.

## 5. Consequence and successor

The absolute cubic strain estimate is now denominator-free at the natural carrier-amplitude-squared weight in one dimension for finite spectral degree. The missing step is occupation matching, not an all-streamline lower amplitude bound. Prove a uniform E_C bound from actual selected whole-space packet dynamics, or avoid this absolute budget by a signed/time-correlated mechanism; derive extraction complexity and beta/b derivative bounds and the source profile control. The L5-46 D4 lower bound, uniform finite-h moment transfer, physical measurable-time reconstruction, competing compression ledger channels, and packing remain open. No U2/U3/U4 control. No universal integrability or global regularity claim. Blind issues #424/#425 untouched.

Candidate disposition:
FINITE_BAND_CARRIER_WEIGHTED_CUBIC_ANGULAR_STRAIN_CONTROLLED__PACKET_OCCUPATION_EXCESS_AND_EXTRACTION_OPEN.
