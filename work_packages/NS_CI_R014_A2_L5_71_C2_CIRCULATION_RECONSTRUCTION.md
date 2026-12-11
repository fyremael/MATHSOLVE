# NS-CI-R014-A2-L5-71 — Necessary circulation divergence and material vortex-flux reconstruction

## Scope

Tracker MATHSOLVE#59; integration base 9b36fac2103276f4df64503efe53492e69b556f7. Protected L5-70 merge 784ad1b2e993922081070e1682fbb24f30425481, proof blob 1d9bbe51439c5c13c29a99e15ede421a04f35b77. Return to actual vortex geometry. Derive a necessary divergence of round-circle circulation at A2 gradient records without assuming vorticity alignment or a strong local vorticity value there. Use exact Kelvin transport of those circles to identify the necessary material flux acquisition or geometric recruitment; quantify the persistence of coherent vortex flux under the buffered low Euler defect. These are necessary conditions, not an unconditional fine-cascade theorem. No threshold change, independent initial-data separator, autonomous Euler limit, A2 closure or independent certification.

## 1. Round circulation detects annular deformation

For a smooth finite-energy solenoidal field f on R³, write omega_f=curl f. For center x, oriented unit normal e and radius rho>0 let C(x,e,rho) be the positively oriented boundary of the Euclidean disk D(x,e,rho) perpendicular to e. Define

    Gamma_f(x,e,rho)=oint_C f dot dx
                    =int_D omega_f dot e dA,
    C_f(rho)=sup_(x,e) |Gamma_f(x,e,rho)|.

The circulation is unchanged by adding a constant velocity. All fields considered at a classical time have bounded derivatives and these suprema are finite at each fixed radius. Let lambda_q=2^q. There exists a fixed sufficiently small alpha>0, depending only on the annular LP support, such that

    ||grad Delta_q f||inf <= C lambda_q² C_f(alpha/lambda_q).    (1)

Proof: first take e to be one of the coordinate unit normals. The disk-average operator acting on omega_f dot e has multiplier d(rho xi_perp), where

    d(z)=(1/pi) int_(|y|<=1 in R²) exp(i z dot y) dy.

Here xi_perp is projection of xi onto the plane. This is smooth, real, d(0)=1 and bounded away from zero on a fixed neighborhood of zero. Choose alpha so that rho=alpha/lambda_q gives |rho xi_perp| in that neighborhood on a fixed enlarged annular support. The average equals Gamma_f(x,e,rho)/(pi rho²). Divide the annular multiplier by d on that enlarged support, extending with a smooth compact annular cutoff. Its inverse Fourier kernel has uniformly bounded L1 norm by rescaling and uniform bounds on finitely many derivatives. Thus each component of Delta_q omega_f is bounded by C rho^-2 C_f(rho). Equivalently insert an enlarged annular cutoff in this argument and apply the annular inverse-curl gradient multiplier, since div f=0 and grad f is a degree-zero multiplier of omega_f away from zero frequency. This proves (1) for the gradient tensor with only the three coordinate directions needed. No global L-infinity Riesz-transform estimate is used.

The same bound with a fixed smooth low filter S_j preceding the block follows by its uniformly bounded L1 kernel. If f=S_(j+d)u, then Gamma_f is the convolution in center of Gamma_u with the low-filter kernel, for each fixed orientation and radius. Hence C_f(rho)<=C C_u(rho); large filtered circulation implies a comparably large actual circulation at the same radius (not necessarily the same center). This does not assert that all unfiltered circulations are controlled by their low parts.

## 2. A necessary divergence on shrinking circles

Use the actual classical first-singular trajectory of L5-66, with gradient records M_n=||grad u(t_n)||inf increasing to infinity, K_n dyadic comparable to sqrt(M_n/nu), viscosity nu fixed and E=sup_t||u||2 finite. Normalize as in L5-68; write delta_n=nu int_(t_n-(B+1)/(nu K_n²))^t_n Lambda² for a fixed B>=1, and D_n=nu K_n²(t_n-t_base) for the preceding classical history. Under A2 delta_n->0. Choose the quantitative escaping cutoff k_n=K_n r_n, dyadic, with r_n² comparable to C2 delta_n+D_n^-1/2, using the fixed sufficiently large C2 of L5-68. Then k_n->infinity, r_n->0. Under the sufficient locked-threshold comparison of L5-68 and sufficiently small fixed tolerance, the inner low velocity w_n=S_(log2 k_n)u carries a fixed fraction of the actual terminal gradient:

    ||grad w_n(t_n)||inf >= c M_n.                            (2)

No assumption that the vorticity supremum is comparable to M_n is made. The threshold comparison is unchanged and remains to be calibrated for the exact locked selector. Put ell_n=S_(log2 k_n+d)u with the fixed buffer of L5-69. Thus S_(log2 k_n)ell_n=w_n.

The very low physical frequencies below a dyadic d_n comparable to eta(M_n/E)^(2/5) have gradient <=C E d_n^(5/2), by the low kernel L2 bound. Fix eta sufficiently small so this is at most half the lower bound in (2). Expand the remaining inner low gradient in homogeneous annuli with physical indices q in [log2 d_n-O(1),log2 k_n+O(1)]. Equivalently subtract S_(log2 d_n)w_n from w_n, using support and uniformly bounded filters; (2) then implies

    c M_n <= C sum_q ||grad Delta_q ell_n(t_n)||inf
            <= C sum_q lambda_q² C_ell_n(alpha/lambda_q)
            <= C k_n² max_q C_ell_n(alpha/lambda_q).          (3)

All sums in (3) are finite, and the final geometric frequency sum has no shell-count logarithm. The first inequality uses the same low energy bound for w_n, whose L2 norm is <=CE. If the intermediate band is empty the lower bound (2) is impossible. The constants in (3) are independent of n.

There is therefore a radius rho_n in

    c/k_n <= rho_n <= C (E/M_n)^(2/5)

and a center/orientation at that radius for which, changing constants to allow a near supremum,

    |Gamma_ell_n(t_n)| >= c M_n/k_n²
                      >= c nu/(C2 delta_n+D_n^-1/2).         (4)

At the same radius an actual round circle for u also has circulation magnitude at least the right side up to a fixed constant, by the convolution identity following (1). Both radii tend to zero and both circulation magnitudes in units of nu tend to infinity. Orient each selected circle so its signed circulation is positive. This is a necessary consequence of A2 first-singularity at sufficient threshold, even for a strain-dominated gradient record. It is stronger geometrically than observing a high dimensionless Reynolds ratio in a Fourier block: it identifies a real closed-curve circulation which is conserved by smooth unforced Euler material transport. It is not a claim that this circulation is localized to a coherent vortex core, or that the selected loops at different times are related by material transport.

One corollary is exclusion of A2 first singularity if actual circulation over all round circles of radius at most a fixed positive rho_0 is uniformly bounded in time, without requiring that bound to be small in units of viscosity. The same corollary holds if the selected buffered circles have such a uniform bound. The proof is the contradiction with (4). This is an additional condition, not a conclusion of A2 or a new unconditional regularity result.

## 3. Exact material flux reconstruction in the full actual velocity

Fix a common earlier regular time a. For each selected actual u circle at b=t_n, follow its spanning disk backwards by the full actual material flow, giving a smooth material surface S_n(t) and boundary C_n(t) on [a,b]. The individual classical interval ensures existence of the flow and smooth immersed (in fact embedded) disks. Use the transported orientation. Write Gamma_n(t)=oint_C_n(t) u dot dx and A_n(t)=area S_n(t). Exact differentiation of the line integral gives the Kelvin identity

    d Gamma_n/dt = nu oint_C_n(t) Delta u dot dx
                 = nu int_S_n(t) Delta omega dot n dA.       (5)

The gradient of kinetic energy produced by differentiating the line element integrates to zero on the closed loop, as does the pressure gradient. The last equality is Stokes on the transported surface, with Delta commuting with curl. Thus all material flux changes are viscosity-induced in the full unforced equation. There is no assumed sign for that change.

Let P_n=nu int_a^b (int_S_n(t) Delta omega dot n dA)_+ dt. It is a nonnegative *signed-flux positive-part* expenditure, not the usual Leray dissipation. Then

    c nu/(C2 delta_n+D_n^-1/2)
           <= |Gamma_n(a)|+P_n
           <= ||omega(a)||inf A_n(a)+P_n.                    (6)

An alternative initial bound is ||u(a)||inf length(C_n(a)). For the same earlier regular time these velocity/vorticity norms are finite. Hence any such hypothetical A2 singularity must recruit material loops with unbounded initial circulation (and in that case unbounded initial area and length), or accumulate unbounded positive viscous circulation input, or both, in the sense that the sum on the right of (6) diverges. This is an actual material reconstruction obligation, without the assumed directional sampling in L5-70. A uniform bound on the two terms on the right excludes A2 singularity. The initial disks at time a are not round; finite initial energy does not bound circulation over arbitrary highly folded material boundaries. Nor is P_n bounded by the usual energy dissipation by the argument here; it samples Delta omega on moving surfaces and may have either sign before the positive part.

The inverse deformation provides a quantitative geometric allowance. With m(t)=||grad u(t)||inf and Sigma(t,b)=int_t^b m(s)ds, the inverse flow derivative has operator norm <=exp(Sigma(t,b)). Since the flow preserves volume, the area distortion, i.e. the norm of its cofactor, also has bound <=exp(Sigma(t,b)): in three dimensions cof D=D^-T for det D=1, and the forward derivative has the same exponential upper bound. Therefore A_n(t)<=pi rho_n² exp(Sigma(t,b)), and length(C_n(t))<=2 pi rho_n exp(Sigma(t,b)). Equation (6) implies, if P_n is below half its lower demand and ||omega(a)||inf>0,

    Sigma(a,b) >= log[c nu/
                  (rho_n² ||omega(a)||inf (C2 delta_n+D_n^-1/2))].

The right side tends to infinity; if the initial vorticity is identically zero the assumed flux demand must be supplied by P_n. This is a quantitative necessary inverse material deformation or viscous input, not a bound by the selector clock. The initial area and length may grow even though the final disks shrink.

## 4. Coherent low-vortex flux on a fixed record slab

For the actual fixed buffered low ell of L5-69 in either physical or normalized variables, use its exact pressure-coupled forced Euler equation

    ell_t+(ell dot grad)ell+grad p[ell]=F_E.

Here viscosity is included in F_E, and ||grad F_E||inf<=C m G_(j-C0)+C mu R²m with R an enlarged low support radius, mu the viscosity in the chosen coordinates. The actual low flow Phi is volume-preserving, but differs from the full u flow. Do not transport one velocity's circulation by the other without a new error estimate.

For any terminal round disk S_b of radius rho, pull it back by this low flow to S_t on [a,b]. Exact Kelvin differentiation and Stokes give

    Gamma_ell(b)-Gamma_ell(a)
         =int_a^b int_S_t curl F_E dot n dA dt,
    |Gamma_ell(b)-Gamma_ell(a)|<=pi rho² Q,                  (7)

where Q=int_a^b exp(int_t^b m_ell(s)ds)||curl F_E(t)||inf dt and m_ell=||grad ell||inf. The area distortion bound used here is the same volume-preserving cofactor estimate as in Section 3. This is the Q of L5-70; it is a force-gradient error, independent of absolute sweeping or pressure. The initial and terminal Gamma_ell refer to the same transported material boundary.

Suppose at a terminal center x, beta=|omega_ell(b,x)|>0, and orient the disk by xi=omega_ell(b,x)/beta. Band limitation and the low derivative kernel give ||grad omega_ell(b)||inf<=C R m_ell(b). Choose

    rho=alpha_1 beta/(R m_ell(b)),

with alpha_1 sufficiently small (m_ell(b)>0 follows from beta>0). Then throughout the disk omega_ell dot xi>=3 beta/4, by the mean value estimate. In particular

    Gamma_ell(b)>= (3/4) pi rho² beta,
    |Gamma_ell(b)-Gamma_ell(a)|/Gamma_ell(b)<=4Q/(3 beta).   (8)

If Q<=beta/4, at least two thirds of the terminal circulation in (8) must already have been present on its initial material loop. The exact area lower bound is A(a)>=(3 beta/4-Q)pi rho²/||omega_ell(a)||inf when that denominator is nonzero. This bound does not assume that the initial transported disk is normal to vorticity; it follows from the upper bound on signed flux by magnitude times area. If the denominator vanishes and the numerator is positive, the stipulated terminal disk cannot occur.

In viscosity-one record coordinates R_n->0 and m_ell<=C. If beta_n>=beta_*>0 at a terminal record, the disk in (8) has Gamma_ell(b)>=c(beta_*) R_n^-2. Physical circulation equals nu times normalized circulation under the L5-66 scaling. On each fixed record slab Q<=C_B(sqrt(c0)+epsilon+o(1)) by L5-69. Under sufficient threshold/tolerance relative to beta_*, the relative Kelvin error in (8) is small, even though the absolute circulation diverges. Thus a broad, strong coherent vortex on the escaping scale cannot have acquired most of its enormous flux during that bounded record slab from the small low Euler defect; it requires inheritance/recruitment of a large material circulation. This coherent-vortex result is conditional on beta_*>0; the unconditional-in-orientation circle detection (4) does not imply a uniform lower beta for the low vorticity. In particular the circles of (4) may enclose small average vorticity and (7) alone need not bound their relative defect.

For a coherent transverse section with signed flux density >=c beta, the area radius sqrt(A/pi) has ratio to the vorticity-based viscous length sqrt(nu/beta) bounded by C sqrt(|Gamma|/nu). This is a direct flux-width inequality, not a claim that every material section is planar or coherent. For a fixed material vortex tube with bounded circulation and a coherent section, repeated stretching may amplify vorticity but cannot make its relative transverse width tend to infinity. To realize the coherent escaping sections just described, circulation must become unbounded, rather than merely stretch a fixed bounded-flux tube. Equations (5)--(8) exhibit two distinct mechanisms by which that can occur: selection of increasingly large pre-existing material circulations and actual non-Euler circulation production. We do not assume that the record-dependent low filters or material loops are nested.

## 5. Disposition

L5-70 used initial line contrast and compressed normal diversity, neither of which follows from volume preservation. The round-circle detection (1)--(4) removes the need for those geometric premises in the necessary circulation condition. It provides an invariant-scale obligation for every A2 gradient-record singularity at the stated sufficient threshold: actual circulation on shrinking circles in units of viscosity must diverge at least as the inverse local selector budget plus history floor. Full actual Kelvin transport (5)--(6) then forces divergence of initial material flux allowance or signed positive viscous flux production. The nearly inviscid escaping low field permits the more precise inheritance conclusion (8) on a bounded record slab with strong coherent vorticity.

The substantive remaining boundary is not a failure of pressure localization or of the existence of material contrasts. Neither the initial circulation of backward material disks nor their positive viscous flux acquisition is bounded by the present A2 hypothesis. The radius-to-area deformation and forcing controls are in the accumulated strain clock, not the selector clock; the small record-slab defect cannot be accumulated over arbitrarily many changing low filters. The results do not exclude material recruitment of unbounded initial flux, nor show that viscous input is nonpositive in the actual geometry. A decisive next step is to control these two mechanisms together, ideally by a direct material circulation inequality charging geometric recruitment and viscosity to the actual active selector. Do not claim that Kelvin conservation of inviscid circulation alone rules out changing material loops in viscous flow. A2 and locked-threshold calibration remain open. No independent certification.

Disposition:
ROUND_CIRCULATION_DETECTS_ANNULAR_DEFORMATION__NECESSARY_DIVERGENT_ACTUAL_CIRCULATION_ON_SHRINKING_CIRCLES_UNDER_A2_SMALL_THRESHOLD__EXACT_MATERIAL_KELVIN_RECRUITMENT_OR_VISCOUS_INPUT__COHERENT_LOW_FLUX_INHERITANCE_ON_FIXED_SLAB__UNIFORM_MATERIAL_FLUX_BUDGET_OPEN.
