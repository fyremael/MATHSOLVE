# NS-CI-R014-A2-L5-66 — Galilean-invariant deformation records and scale escape

## Scope

Tracker #59. Predecessor L5-65 protected merge 96364da46b2c9daa960104ef9e507b903176c1cc, blob bab42ca3f5e75098cd42f2db335835a0b1ebced0. Integration base 118858a507c7869751b6a662b81a331556cafbcd. Work along a single hypothetical A2 first-singular trajectory. Replace absolute velocity records by global velocity-gradient records, use moving-frame annular estimates independent of absolute velocity, and prove that the principal deformation must escape to spatial scales larger than its gradient-based viscous length. Derive a necessary large upper-activity Reynolds ratio and a vorticity growth price in the escaping low deformation. All implications requiring small c0 are explicitly conditional on an LP-dependent sufficient bound; no change to the locked selector, no proof of a general A2 theorem, no claim of independent certification.

## 1. Gradient record rescaling

Use the locked dyadic partition, homogeneous annular extension Delta_p for p in Z, and S_j=sum_{p<j} Delta_p in its homogeneous low-cutoff sense. Constants depend on the fixed cutoffs and norm conventions, not terminal frequency. On a classical finite-energy interval beginning at a regular time t_b, assume a first singular time T and int_0^T Lambda² finite. The supremum norm of the velocity gradient is unbounded as t approaches T: otherwise the vorticity/enstrophy energy estimate with bounded gradient gives bounded H1 and regular continuation (or the differentiated smooth energy estimates with the standard H1 local continuation criterion). We take the gradient tensor norm consistently as the Euclidean matrix norm. Choose first hitting times t_n of increasing dyadic gradient records M_n=2^n M_base exceeding the initial norm. Then t_n->T and sup_{t_b<=t<=t_n}||grad u(t)||inf=M_n. Choose dyadic K_n so sqrt(M_n/nu)<=K_n<2 sqrt(M_n/nu). Put

    v_n(s,y)=u(t_n+s/(nu K_n²),y/K_n)/(nu K_n),
    m_n=M_n/(nu K_n²) in (1/4,1].

Thus v_n solves viscosity-one NSE on [-D_n,0], where D_n=nu K_n²(t_n-t_b)->infinity, and its gradient is bounded by m_n there, equal to m_n in supremum at zero. We do not assume v_n is uniformly bounded in absolute velocity. All estimates below are Galilean-invariant. On any fixed slab [-B,0],

    int (Lambda(t_n+s/(nu K_n²))/K_n)² ds ->0.                 (1)

Every fixed homogeneous rescaled annulus p is an actual original annulus p+log2 K_n for all large n. Outside a set of time measure at most 2^(-2p) times (1), its amplitude satisfies ||Delta_p v_n||inf<=c0 2^p. The terminal record time itself need not initially belong to this good set.

## 2. Moving-frame annular estimates independent of sweeping

Consider a smooth viscosity-one finite-energy solution v with ||grad v||inf<=m on a classical interval [a,b]. All needed quantities are bounded on the compact interval for this individual solution; absolute velocity bounds will not enter constants. For any terminal point x at time t choose the material path X(s) with X'=v(s,X), X(t)=x. Smooth bounded velocity and gradient on the individual interval ensure its existence and the invertibility of the flow. Put b(s)=v(s,X(s)), V(s,y)=v(s,X(s)+y)-b(s). Then |V(s,y)|<=m |y| for all y. Every homogeneous annular projected equation in these translated coordinates is exactly

    partial_s Delta_p V=Delta Delta_p V-Delta_p mathbb P div(V tensor V).

Indeed translation adds b dot grad v, the two constant/velocity tensor orderings reproduce constant transport after projection, and the purely constant tensor and derivative of b vanish under the annulus. Equivalently derive it from the original pressure-projected equation at fixed annulus before changing coordinates. No bounded pressure in the moving frame is assumed. For each individual solution V is a bounded field plus a spatial constant, so the annular convolutions and mild identity are well defined; the linear bound m|y| is only used inside their kernel moments.

At zero in the moving frame the instantaneous annular time derivative obeys

    |d/ds Delta_p v(s,X(s))|
        <= C (m 2^p + m² 2^(-p)).                           (2)

The first term uses the zero-mean Delta Delta_p kernel, replacing v by V and integrating its first moment. The second uses the annular projected divergence kernel and |V|²<=m²|y|²; its second moment scales as 2^(-p). Taking suprema over points at either endpoint, using the bijective flow in both directions, proves that s->||Delta_p v(s)||inf is Lipschitz with that constant. This is not an estimate of the derivative of a maximizing path. It holds also for all finite p when the absolute velocity is very large.

The same moving-frame annular heat Duhamel identity gives the gradient estimate, for a<t<=b,

    ||grad Delta_p v(t)||inf <=
        C m exp(-c 2^(2p)(t-a))+ C m² 2^(-2p).              (3)

For the initial term commute the gradient through the annular heat multiplier, whose L1 norm is <=C exp(-c 2^(2p)(t-a)). For the source, take a spatial gradient of the projected divergence heat kernel and integrate against V tensor V at the moving origin. Its second absolute spatial moment is <=C exp(-c 2^(2p)(t-s)). To verify the moment estimate, rescale the symbol to a fixed compact smooth annulus: the gradient and divergence contribute 2^(2p), the moment contributes 2^(-2p), and a finite number of symbol derivatives of the heat multiplier produce only a polynomial in 2^(2p)(t-s) times exponential decay, absorbed by reducing c. Integration in s gives the second term of (3). The translated coordinate is fixed in the convolution at each time, and evaluating at the terminal origin bounds the gradient at every terminal x. No comparison of two nonlinear solutions or assumption of small data is used. The estimate at fixed viscosity nu before rescaling has terms C m exp(-c nu 2^(2p)(t-a)) and C m²/(nu 2^(2p)). This is a genuine bound on the actual nonlinear evolution.

## 3. Threshold inheritance through the gradient record and uniform upper-scale depletion

Apply (2) with m=m_n<=1 to v_n. At every fixed p and slab [-B,0], (1) forces

    limsup_n sup_(s in [-B,0]) 2^(-p)||Delta_p v_n(s)||inf <= c0. (4)

For if there is a fixed strict margin at any time, uniform Lipschitz continuity supplies an interval of positive length of violations (use a one-sided interval at an endpoint, and enlarge B if needed), contradicting (1). This does not require convergence of v_n or a bound on its drift. Bernstein on the annulus gives limsup sup ||grad Delta_p v_n||inf<=C c0 2^(2p). Apply (3) from the rescaled initial time -D_n; for fixed p the initial heat term tends to zero uniformly on [-B,0], so the other bound is C 2^(-2p). For p>=0, once D_n-B>=1, (3) is uniformly bounded by C'2^(-2p), summable at infinity. For any fixed j, split the upper sum into finitely many indices and that uniform positive-index tail, then pass limsup. The homogeneous reconstruction for the high pass follows from the LP partition and absolute convergence of its gradient sum. We obtain

    limsup_n sup_(s in [-B,0]) ||grad(1-S_j)v_n(s)||inf
        <= C sum_(p>=j) min(c0 2^(2p),2^(-2p))
        <= C_* sqrt(c0).                                    (5)

The last bound follows by splitting the geometric sum near 2^p=c0^(-1/4) (if c0=0, the limiting sum is zero). It is uniform in fixed j and B. It controls the actual high gradient, not just each shell separately. Its two bounds use opposite ends of the spectrum, avoiding an unweighted logarithmic shell sum. This argument does not rely on the bounded-velocity ancient rigidity lemma of L5-65.

Choose a sufficient smallness condition C_* sqrt(c0)<=1/16 (constants can be calibrated from fixed annular multiplier moments and Bernstein). Since m_n>1/4, (5) shows that for every fixed j the low gradient at the record is at least 3/16 in liminf (or >=1/8 for all sufficiently large n). The locked source threshold is symbolic; the comparison with this sufficient bound has not been completed, and we do not substitute a new threshold. Equations (1)--(5), including the explicit upper bound by C_* sqrt(c0), hold for the locked threshold without the extra comparison. The following positive lower bounds use it.

Select a diagonal j_n->-infinity slowly enough that (5) holds up to a vanishing error for j=j_n on any fixed backward slab, and j_n+log2 K_n->infinity. For example for each integer l choose the tail of the sequence where j=-l, B=l obey (5) with error <=1/l and log2 K_n>=2l; let l grow monotonically sufficiently slowly. In physical coordinates put k_n=2^(j_n) K_n. Then k_n->infinity, k_n/K_n->0, and

    ||grad S_{log2 k_n}u(t_n)||inf >= c M_n.                 (6)

The same diagonal selection bounds the omitted high gradient on each fixed slab by (C_* sqrt(c0)+o(1)) nu K_n². Thus the escaping component is genuinely a much larger spatial scale than the deformation-based viscous length 1/K_n. This is not an assertion that the entire normalized gradient tends to an exactly affine field: at fixed c0 a small nonaffine portion is allowed. On each fixed rescaled ball the low-gradient part is asymptotically spatially constant since ||grad² S_(j_n)v_n||inf<=C2^(j_n) m_n by the low-kernel derivative applied to grad v_n. Its value and time evolution need not be constant, and its amplitude need not tend to zero.

## 4. A necessary high-Reynolds band, not just a uniform drift

Let E=sup||u||2 (positive and finite by Leray), and use the smooth low cutoff kernel L2-to-L-infinity estimate

    ||grad S_q u||inf <= C_E E 2^(5q/2).                    (7)

Here C_E is a fixed LP kernel constant. From (6), k_n >= c (M_n/E)^(2/5), so the escaping cutoff cannot stay bounded. To locate the responsible shells, select dyadic lower cutoff d_n=2^(a_n) comparable, with a sufficiently small fixed factor, to (M_n/E)^(2/5), ensuring (7) at d_n <= half the lower bound in (6). Then d_n<k_n, and

    ||grad (S_(log2 k_n)-S_(a_n))u(t_n)||inf >= c' M_n.

The band is the finite sum of annuli a_n<=p<log2 k_n. Write R_p=||Delta_p u(t_n)||inf/(nu 2^p). Annular Bernstein gives

    c' M_n <= C nu sum_(a_n<=p<log2 k_n) R_p 2^(2p)
             <= C' nu k_n² max_band R_p.

Consequently there exists an actual shell p_n in this band with

    c (M_n/E)^(2/5) <= 2^(p_n) <= k_n=o(sqrt(M_n/nu)),
    R_(p_n) >= c M_n/(nu k_n²) -> infinity.                   (8)

In particular for large n it violates the viscous threshold, hence p_n<=Q(t_n) by the actual selector. This lower cutoff has the same energy/Bernstein exponent underlying the L5-15 four-fifths reduction: since M_n is comparable to nu K_n², d_n is of order (nu/E)^(2/5) K_n^(4/5). The upper cutoff is o(K_n). We do not identify p_n with the top active shell or assert that it lies in the upper fifth relative to the actual Q(t_n), which may be larger. This is a quantitative scale separation at gradient records, with diverging actual shell overshoot, not the nonzero uniform velocity ambiguity of L5-65. It does not by itself give a nonsummable time charge.

## 5. Consequence for actual vorticity reconstruction on the record slabs

Write omega_n=curl v_n and L_n=S_(j_n)v_n. Vorticity in the actual normalized trajectory satisfies

    partial_s omega_n+(v_n dot grad)omega_n
          =Delta omega_n+(omega_n dot grad)v_n.

The maximum principle (apply to |omega_n|² and a spatial cutoff, then let its radius increase; the individual smooth bounded solution has bounded drift) gives for -B<=c<=d<=0

    ||omega_n(d)||inf <= ||omega_n(c)||inf
        exp( int_c^d ||grad L_n(s)||inf ds
                     + (C_*sqrt(c0)+o(1))(d-c)).

We used (5) with the diagonal cut on the whole slab; the o(1) is uniform in c,d there. If vorticity is nonzero at the start and grows by a factor exp(theta), this yields the necessary deformation input

    int_c^d ||grad L_n(s)||inf ds
       >= theta-(C_*sqrt(c0)+o(1))(d-c).                     (9)

The upper-scale remainder may be charged only for its actual bounded contribution; a gain of order one in a bounded normalized time must therefore involve the escaping low-scale deformation whenever the right side is positive. This is a direct stretching inequality on the actual trajectory, not an assumption of vorticity doubling coincident with gradient records. The gradient records themselves need not be vorticity records. The norm on the right can be replaced by the symmetric part of grad L_n in the maximum argument, since antisymmetric matrices do not stretch a vector, with the same bound on the high remainder. No lower bound on actual positive alignment of every pointwise vortex is asserted. Physical time restores int ||grad S_{log2 k_n} u||inf dt with the same dimensionless value.

## 6. Exact remaining obstruction

The bounded ancient velocity argument of L5-65 removed a uniform velocity. A gradient-scale limit can instead have an affine spatial part. Homogeneous annular blocks annihilate affine functions, so the inherited threshold cannot detect them directly. E.g. a trace-free symmetric matrix A(s) defines the smooth local polynomial exact NSE field v(s,y)=A(s)y, with pressure -y^T(A'(s)+A(s)^2)y/2, and its gradient can vary in time while every annular block vanishes. This is an algebraic warning about the limiting equation and pressure, not a finite-energy counterexample, not a proposed singular trajectory, and not a claim that such an affine limit is realized by the finite-energy solutions in question. Its vorticity is zero; the example does not model actual vorticity amplification. In the real finite-energy problem the large-scale field and its nonlocal pressure determine any such limiting deformation. One cannot discard this part by a Galilean translation, which removes a constant velocity but not a gradient.

The actual result above bypasses the need to assert compactness of the moving-frame pressure. It proves that any A2 first singularity, at sufficiently small c0, must realize a low-frequency, high-Reynolds deformation mechanism on intermediate scales (8). If vorticity grows significantly on those record slabs, it must pay (9) in the escaping strain. A2 only controls int Lambda²; the ratio R_p in (8) is unbounded, so this strain price has not been shown to imply nonvanishing A2 expenditure. In particular (9) is not a bound of the escaping strain by Lambda² and does not contradict A2. The next precise target is to control the evolution or pressure/strain compatibility of the escaping low-gradient band between successive records, with a quantitative lower bound on selector occupancy or a bound on the L5-15 overshoot integral. Do not use a polynomial affine example as an actual PDE counterexample or infer singularity from this necessary condition. No new independent initial-data separator, no general A2 closure, no reopening of L3/L4 or independent certification.

Disposition:
MOVING_FRAME_ANNULAR_GRADIENT_ESTIMATE_NO_ABSOLUTE_VELOCITY__A2_THRESHOLD_INHERITANCE_AT_DEFORMATION_RECORDS__CONDITIONAL_ESCAPING_HIGH_REYNOLDS_STRAIN_BAND_AND_VORTICITY_RECONSTRUCTION_PRICE__NONLOCAL_AFFINE_STRAIN_AND_A2_BUDGET_OPEN.
