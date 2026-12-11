# NS-CI-R014-A2-L5-67 — Pressure localization and the directional stretching alternative

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-66 merge e6689981d0bf0e51b9cb9c1a2a2d05992b5f466b, blob 3e9d6ba729af56087d87f5b186340ad5fe6575d7; integration base 773d472743d584eb4a458b28857c5839b5decd97. Work on actual gradient-record slabs of one putative A2 first-singular solution. Establish stronger Galilean-invariant spatial estimates for the gradient and pressure Hessian, localize a possible large pressure-Hessian amplitude to an intermediate frequency range, and derive an explicit directional pressure/strain-anisotropy alternative for sustained vortex-aligned stretching. No additional initial-data example, no closure of A2 or claim that all singularities must be vortex-aligned. All small-error conclusions quantify the dependence on the unchanged locked c0. No independent certification.

## 1. Setting and pressure identity

Use L5-66 notation: M_n are first gradient records, K_n dyadic with sqrt(M_n/nu)<=K_n<2sqrt(M_n/nu), v_n viscosity-one rescaled actual solutions, A_n=grad v_n (A_ij=partial_j v_i). The rescaled past gradients obey ||A_n||inf<=1, the terminal supremum is at least 1/4, and the past domains exhaust the negative half-line. For each fixed slab [-B,0], define pressure Hessian H_n=grad² p_n with the canonical whole-space pressure (spatial constants immaterial). The classical finite-energy solution supplies the pressure by the Fourier multiplier on v_i v_j. With f_n=tr(A_n²), the equation gives -Delta p_n=f_n and

    H_(n,ij)=R_i R_j f_n,  tr H_n=-f_n,
    H_n^D=H_n+(f_n/3) I.

Here R_i is the Riesz transform, Fourier multiplier i xi_i/|xi|. The equality of the two pressure representations is valid for the smooth finite-energy solution: div div(v tensor v)=tr(A²), and the pressure Hessian has no polynomial addition under the canonical pressure. We do not assume an L-infinity bound for the Riesz transforms. All multiplier estimates below use smooth annular localization.

Put a_(n,q)=sup_{s in [-B,0]}||Delta_q A_n(s)||inf. From L5-66, for each fixed q,

    limsup_n a_(n,q) <= C min(c0 2^(2q),2^(-2q)),              (1)

and for all n sufficiently large (depending on B) we have the uniform bound a_(n,q)<=C min(1,2^(-2q)) for q>=0 and a_(n,q)<=C for q<0. These use the actual material-frame estimates, gradient record bound and ancient elapsed time, not a bounded absolute velocity. Constants depend only on LP kernels. In what follows assume 0<c0<=1; if c0=0, the limiting estimates with positive powers of c0 hold with value zero by dominated summation.

## 2. Spatial variation is small, even for the pressure Hessian

Bernstein and homogeneous reconstruction give

    ||grad A_n||_(Linf slab) <= C sum_q 2^q a_(n,q).

The series is uniformly summable by the preceding bounds, including the negative tail 2^q and positive tail 2^-q. The finite-energy classical gradient has no affine/polynomial reconstruction ambiguity. Fatou's lemma for the upper limit with a common summable majorant and (1) imply

    limsup_n ||grad A_n||_(Linf slab) <= C c0^(1/4),          (2)

by splitting the geometric sum of min(c0 2^(3q),2^-q) at 2^q comparable to c0^-1/4. In contrast to the unweighted gradient of L5-66, the low polynomial part is annihilated by this extra derivative.

For any fixed p, choose the integer offset d large enough (depending on the partition) that the product of two S_(p-d)-low fields has support disjoint from the pth annulus. Decompose A_n=L+Z with L=S_(p-d)A_n; ||L||inf<=C and ||Z||inf<=sum_(q>=p-d) a_(n,q). The annular kernel for Delta_p R_i R_j has uniformly bounded L1 norm. Since f_n-tr(L²)=tr(Z A_n+L Z), it follows that

    sup_s ||Delta_p H_n||inf
       <= C min(1, sum_(q>=p-d) a_(n,q)).                     (3)

The first bound comes directly from ||f_n||inf<=1. No assertion that pressure is local in velocity Fourier support is made: high-high interactions are included in Z A_n. Summing with the derivative weights and interchanging the positive sums,

    ||grad H_n||_(Linf slab)
       <= C sum_p 2^p sum_(q>=p-d) a_(n,q)
       <= C' sum_q 2^q a_(n,q).

Reconstruction is justified by absolute convergence of the differentiated annular series and the canonical pressure for the individual smooth finite-energy solution; e.g. H_n and its derivatives belong to L2 on each compact classical interval by the Riesz representation. Hence

    limsup_n ||grad H_n||_(Linf slab) <= C c0^(1/4).          (4)

The same estimate holds for grad H_n^D because grad f_n is bounded by C||grad A_n||inf. In particular pressure Hessian variation over a fixed normalized distance r is at most (C c0^(1/4)+o(1)) r, uniformly over centers and slab times. This controls spatial variation, not the absolute value or temporal derivative of H_n. A large spatially nearly constant Hessian can remain.

## 3. The pressure amplitude has a localized frequency range

For a fixed integer j, (3) and reconstruction give

    ||(1-S_j)H_n||_(Linf slab)
       <= C sum_(q>=j-d) (q-j+d+1) a_(n,q).

For q>=0 the common majorant is C(1+q+|j|)2^-2q, summable; the negative part here is finite for fixed j. By (1) and geometric summation,

    limsup_n ||(1-S_j)H_n||_(Linf slab)
       <= C sqrt(c0) [1+|j|+log(1/c0)]                       (5)

for j<=0. Indeed the crossover q_* is within a bounded integer distance of (1/4)log2(1/c0); the weighted sum of the increasing and decreasing geometric sides is at most C sqrt(c0)(1+|j|+q_*). The trace-free Hessian satisfies the same estimate since the pressure multiplier for H^D is the annular Riesz product plus a multiple of the identity. At j=0 this shows that pressure Hessian amplitude at or above the normalized viscous gradient scale is small for sufficiently small c0. The bound deteriorates when j tends to minus infinity; it does not show that all pressure outside a moving cutoff j_n->-infinity is small.

The other end of the spectrum is controlled by finite physical energy. For original physical velocity u with E=sup||u||2, use the canonical pressure equation -Delta p=partial_i partial_j(u_i u_j). Its Hessian on annulus p is an order-two Fourier symbol times u_i u_j; its kernel supremum is <=C 2^(5p), by rescaling in dimension three. The low Hessian (sharp pressure multiplier at zero is avoided by summing annuli) satisfies

    ||S_q grad²p||inf <= C E² 2^(5q).

The trace-free part has the same estimate. Equivalently at gradient records define dyadic physical cutoff d_n comparable to eta (M_n/E)^(2/5), where eta>0 is fixed sufficiently small; let r_n=log2(d_n/K_n), which tends to minus infinity since K_n~sqrt(M_n/nu). The physical pressure Hessian rescales by nu² K_n^4, comparable to M_n². Therefore

    ||S_(r_n) H_n^D||_(Linf slab) <= C eta^5.                 (6)

This bound holds throughout the slab since the global energy bound is uniform; choosing a smaller eta only enlarges the intermediate band. Combining (5) at j=0 and (6),

    H_n^D = P_n + err_n,
    P_n=(S_0-S_(r_n)) H_n^D,
    limsup ||err_n||_(Linf slab)
       <= C [eta^5+sqrt(c0)(1+log(1/c0))].                   (7)

The same decomposition applies to H_n. Thus a large pressure Hessian at gradient records, if present, is supplied to this accuracy by output frequencies between order eta(M_n/E)^(2/5) and order K_n. These are pressure-output frequencies, not necessarily the velocity-input frequencies generating them. Remote pairs may contribute to P_n. For each fixed j<=0 the analogous upper endpoint is 2^j K_n with the additional |j| term in (5). We do not claim an o(K_n) pressure cutoff at fixed c0.

There is also a uniform-in-time but nonuniform-in-n amplitude upper bound. Each intermediate annulus has ||Delta_p H_n^D||inf<=C by (3), and the number of intermediate annuli is O(1+|r_n|). Thus for fixed eta,c0,

    ||H_n^D||_(Linf slab) <= C (1+log_+(K_n/d_n)) + o(1).

This logarithm can diverge. It is not controlled by A2's vanishing rescaled selector integral. Neither a bound on the spatial derivative (4) nor a low-output band restriction (7) removes an approximately constant pressure anisotropy on normalized balls.

## 4. A coarse exact-trajectory strain equation with small error

Fix S_0, a real even smooth low filter with integral-one convolution kernel phi, fixed normalized length, and finite absolute moments. Set bar A_n=S_0 A_n, bar H_n=S_0 H_n. Use no positivity assumption on phi. Let delta_n=||grad A_n||_(Linf slab)+||grad H_n||_(Linf slab). Equations (2),(4) give limsup delta_n<=C c0^(1/4). Approximation by convolution and the first moment imply ||bar A_n-A_n||inf+||bar H_n-H_n||inf<=C delta_n. Also ||bar A_n||inf<=C and |tr bar A_n|=0.

The actual gradient equation is (partial_s+v_n dot grad) A_n=-A_n²-H_n+Delta A_n. Filtering, the convection commutator equals

    v_n(x) dot grad S_0 A_n(x)-S_0(v_n dot grad A_n)(x)
       = int phi(y) [v_n(x)-v_n(x-y)] dot grad A_n(x-y) dy.

It is at most C delta_n by the gradient bound and first moment, regardless of absolute velocity. Diffusion Delta bar A_n is at most C delta_n by moving one derivative to the kernel. The product error S_0(A_n²)-(bar A_n)² is at most C delta_n by the pointwise Lipschitz estimate, uniform bound of A_n, and the same kernel moment. Thus along every actual material trajectory X'=v_n(s,X), for B_n(s)=bar A_n(s,X(s)),

    B_n'=-B_n²-H_n(s,X)+e_n,   sup|e_n|<=C delta_n.

Since tr B_n=0, taking trace-free parts gives the exact equation with controlled error

    B_n'=-B_n²+(tr B_n²/3) I-P_n(s,X)+e_n^D+err_n^D,        (8)

where here err_n^D=-[H_n^D-P_n]. Both pressure and P_n are symmetric and trace-free in this equation. For subsequent directional calculations, retain the exact H_n^D instead of P_n until the final substitution; the error is then only O(delta_n). Equation (8) is a material-frame coarse gradient equation on the actual solution, not an assertion that the unfiltered gradient's Laplacian is small or a globally affine limiting solution. It controls deformation even if the absolute pressure Hessian is large.

## 5. The directional pressure/strain-anisotropy alternative

For a single such trajectory on a subinterval [c,d] of the slab let B=B_n, S=(B+B^T)/2 and W=(B-B^T)/2. Define the coarse vorticity omega by W x=(omega cross x)/2; this is curl(S_0 v_n) along the trajectory. Suppose |omega|>=beta>0 on [c,d]. This condition is a case of the directional estimate, not an assertion that every gradient record meets it. Let xi=omega/|omega|, a=xi^T S xi, b=(I-xi tensor xi) S xi, and D the symmetric trace-free operator on xi-perpendicular obtained from the transverse compression:

    D=(I-xi xi^T) S (I-xi xi^T)+(a/2)(I-xi xi^T).

The matrix norms of b,D are Euclidean/Frobenius. The skew part of the coarse gradient equation with exact H^D gives omega'=S omega+O(delta_n). To verify this, for any trace-free symmetric S and cross-product matrix [omega]_x, S[omega]_x+[omega]_x S=[(tr S I-S)omega]_x=-[S omega]_x; pressure is symmetric. Thus

    xi'=S xi-a xi+O(delta_n/beta).

The symmetric part of the same equation gives

    S'=-S²-W²+(tr B²/3)I-H^D+O(delta_n).

Because W xi=0, differentiate a and use the equation for xi:

    a'=|S xi|²-2a²+tr B²/3-xi^T H^D xi+O(delta_n(1+beta^-1)).

Now |S xi|²=a²+|b|², ||S||_F²=(3/2)a²+2|b|²+||D||_F² and tr B²=||S||_F²-|omega|²/2. Substitution yields the precise directional identity

    a'= -(1/2)a²-(1/6)|omega|²
         +(5/3)|b|²+(1/3)||D||_F²-xi^T H^D xi
         + O(delta_n(1+beta^-1)).                            (9)

This is derived from actual three-dimensional strain and pressure, with viscous/filter errors controlled by (2),(4). In the exactly affine inviscid gradient equation the error would be zero. We do not use a restricted-Euler closure or replace the true pressure by its trace.

Combining (7),(9) and integrating, we obtain the signed necessary balance on the fixed trajectory,

    int_c^d [-xi^T P_n xi +(5/3)|b|²+(1/3)||D||_F²] ds
       = a(d)-a(c)+int_c^d [(1/2)a²+(1/6)|omega|²] ds
          + O(epsilon_n(beta,eta)(d-c)),                     (10)

where

    limsup epsilon_n(beta,eta)
       <= C [(1+beta^-1)c0^(1/4)+eta^5
                    +sqrt(c0)(1+log(1/c0))].

The constants are independent of n, material trajectory, and subinterval. Formula (10) is a quantitative alternative: sustained stretching in an aligned, nearly axisymmetric configuration demands favourable directional anisotropic pressure; if that pressure is absent or insufficient, misalignment and transverse strain anisotropy must supply the missing contribution. The local isotropic trace of pressure has already been included in the negative terms of (9).

For example, assume a>=alpha>0, |omega|>=beta, a(d)>=a(c), and pointwise (5/3)|b|²+(1/3)||D||²<=sigma on [c,d]. Then

    int_c^d -xi^T P_n xi ds
       >= (alpha²/2+beta²/6-sigma-epsilon_n)(d-c).           (11)

If the coefficient is positive, the integrated negative directional pressure from the intermediate band is necessary. One may replace a(d)>=a(c) by the explicit signed endpoint difference in (10). A positive signed integral also gives a lower bound on its positive part. This is a dimensionless necessary pressure cost on a specified sustained-stretching interval of an actual solution, independent of the absolute velocity and physical frequency. It applies to one trajectory with no use of future-conditioned stock. It does NOT imply that a putative singularity necessarily maintains this alignment, axisymmetry, endpoint behaviour or a fixed interval length. The anisotropy alternative in (10) is essential.

## 6. Does A2 prohibit that cost?

Not yet. A2 supplies (1) and hence the spatial flatness and upper pressure depletion estimates. It does not bound the signed intermediate pressure term in (10) or the transverse strain terms by int Lambda². Equation (3) allows output at small normalized frequency even from separated high inputs; its unweighted shell sum carries a logarithm, while the weighted derivative sum (4) is small. A nearly spatially constant pressure anisotropy may have order-one or larger amplitude on the normalized ball. The energy bound removes very low outputs but permits a growing intermediate band. In particular the positive coefficient in (11), when its geometric hypotheses hold, is a pressure expenditure, not an A2 charge.

The original question is now reduced to a specific actual-flow alternative: either sustain a favourable directional pressure anisotropy in the intermediate band, or generate compensating transverse/misaligned strain. To exclude a singularity under A2, one needs a scale-independent selector-occupancy estimate for this alternative (or a different mechanism controlling L5-15 upper-band overshoot). A universal inference that pressure must pay positive cost for every singularity would wrongly discard the anisotropy terms and assume persistent stretching geometry. We have not established the necessary occupancy, the exact locked threshold calibration, or any general A2 theorem. No independent certification.

Disposition:
A2_GRADIENT_RECORD_SPATIAL_PRESSURE_FLATNESS_AND_INTERMEDIATE_OUTPUT_LOCALIZATION__CAUSAL_COARSE_STRAIN_EQUATION__SIGNED_DIRECTIONAL_PRESSURE_OR_TRANSVERSE_ANISOTROPY_NECESSITY__SCALE_UNIFORM_SELECTOR_OCCUPANCY_OPEN.
