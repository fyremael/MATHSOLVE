# NS-CI-R014-A2-L5-56 — Transport-reduced pair renewal and fixed-tail ledger

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-55 merge d624035e9645f5a87bfe6319c0ce8cb9043060f5, proof blob cf724affa04015345b20551f4f1d1e9dc235bc9f; integration base bbeb4438da8ab82aefba94e3705d54b3f9677e0a. Use the L5-53 compensated annular bank on J=[t0,t0+1/(nu lambda^2)] at lambda>=4 and the actual whole-space Leray-Hopf solution. A2 is used only for the common strain budget. The new results are a scale-uniform bilinear coarse-transport commutator, a convergent fixed remote-pair normal form, and an adaptive cutoff controlling all its coarse deformation by the common budget, including the corrected response. The remaining cubic renewal is finite for each fixed bank but not proved uniformly summable across selected banks. No A2 closure or certification.

## 1. Resolvent kernels and commutation with transport

For fixed remote comparable ordered LP shell indices p,j, let K=max(lambda_p,lambda_j), K>=C lambda, and let B_pj be the L5-55 bilinear heat resolvent. Fix enlarged smooth annular cutoffs rho_p,rho_j equal to one on their respective shell supports and on those supports enlarged by a ball of radius lambda/32. Choose them with fixed scaled derivative bounds, supported in comparable annuli away from zero. This extends B_pj to arbitrary inputs; it agrees with L5-55 on the shell inputs and sources, and also when the input is v dot grad u_p for a velocity v supported in |k|<=lambda/32. The extension is fixed in time.

Write B_pj(t;a,b)=-integral_0^infty C_s[(A_s a) tensor (H_s b)] ds, with A_s=rho_p(D)exp(nu s Delta), H_s=rho_j(D)exp(nu s Delta), C_s=T(t)exp(-nu s Delta) P div. Here T is any fixed bank label; its inverse heat is only an annular multiplier. For input kernels K_s of A_s,H_s the bounds

    ||K_s||_1 + || |x| grad K_s ||_1
        <= C (1+nu s K^2)^m exp(-c nu s K^2)

follow by scaled frequency derivative estimates and integration by parts, with m a fixed finite integer. For output kernel L_s of C_s the analogous L1 bound is C lambda (1+nu s lambda^2)^m exp(16 nu s lambda^2); the analogous L-infinity bound is C lambda^4 times the same polynomial/exponential. Increasing m absorbs any derivatives used in the moment bounds. Constants uniform in the bank and t in J. Indeed, at unit rescaled frequency the symbol and finitely many derivatives of each input are bounded by a polynomial in nu s K^2 times the stated exponential; the output has one derivative and the analogous inverse-heat growth. A weighted spatial derivative has the same rescaling as the undifferentiated kernel. Integration in s against the two input factors gives the original lambda/(nu K^2) or lambda^4/(nu K^2) bilinear bound, for sufficiently large fixed K/lambda.

For a bounded spatially Lipschitz solenoidal v and a convolution operator L, integration by parts gives

    [v dot grad,L] f(x)
       = integral (v(x)-v(y)) dot grad K_L(x-y) f(y) dy.

Thus its Lr->Lr norm (1<=r<=infinity) is <=||grad v||inf || |x| grad K_L ||_1, and L1->L-infinity norm is bounded by the corresponding kernel supremum. The identity uses div v=0, and holds for the smooth kernels here by density or distributional integration by parts. In particular constant translation cancels exactly.

Define C_v(B;a,b)=v dot grad B(a,b)-B(v dot grad a,b)-B(a,v dot grad b). Applying the Leibniz rule inside the heat representation gives the exact sum of three linear commutators:

    C_v(B;a,b) = -integral_0^infty {
      [v dot grad,C_s] [(A_s a) tensor (H_s b)]
      + C_s [([v dot grad,A_s]a) tensor (H_s b)
                + (A_s a) tensor ([v dot grad,H_s]b)] } ds.

This formula uses the extended B with fixed input cutoffs, including when the transported inputs leave their original supports. For each term apply the preceding kernel bounds, and integrate the decaying high-frequency heat factors against the output growth. With L=||grad v||inf,

    ||C_v(B_pj;a,b)||inf <= C L lambda/(nu K^2)||a||inf||b||inf,
    ||C_v(B_pj;a,b)||inf <= C L lambda^4/(nu K^2)||a||2||b||2.

The second estimate uses input L2->L2 and output L1->L-infinity, including for their commutators. There is no factor K/lambda. The result is a transport commutator, not an assumption of a material derivative commuting with heat.

## 2. Actual shell renewal modulo coarse transport

Let 0<mu(t)<=lambda/64 be measurable, v=S_mu u with the low pass from L5-53, and w=u-v. Both are divergence-free. The algebraic splitting of the actual convective term is

    (u dot grad)u=(v dot grad)u+(w dot grad)v+(w dot grad)w.

Write T_p=Delta_p P, T_out=T P, Z=T u. Then

    (partial_t+v dot grad)u_p=nu Delta u_p+E_p+M_p,
    E_p=[v dot grad,T_p]u-T_p[(w dot grad)v],
    M_p=-T_p div(w tensor w).

The tensor convention is (a tensor b)_ij=a_i b_j, divergence in j. Here T_p u=u_p. This identity is distributional and pointwise in time wherever the source is defined. No time derivative of v or mu is taken. Similarly, the output heat compensation gives

    (partial_t+v dot grad)Z=E_out+F_w,
    E_out=[v dot grad,T_out]u-T_out[(w dot grad)v],
    F_w=-T P div(w tensor w).

In E_out only the wider guard band from L5-53 is needed. Both terms in the commutator are exactly unchanged when u is replaced by U_g=g(D/lambda)u, where g=1 on [lambda/5,5lambda], supported in (lambda/8,8lambda). Indeed the output support of T is [lambda/4,4lambda] and multiplication by v shifts frequencies by at most lambda/32; also T_out u=T_out U_g. In the second term w may be replaced by U_g for the same reason, since v has no support there. Put G=||U_g||inf. The uniform zeroth-order annular kernel and commutator moment bound yield ||E_out||bank<=C L G. This proof works at all x and labels, not just maximizing points.

For the remote shell p use an analogous fixed smooth guard g_p, equal to one on its shell support and all shifts of that support by <=lambda/32, supported in a fixed enlarged comparable annulus. Let H_p=||g_p(D)u||2. The family of guards has bounded overlap, and the guard is one on the support of u_p; ||u_p||2<=C H_p. The same support localization and L2 convolution commutator estimate give

    ||E_p||2 <= C L H_p.

In addition E_p is supported in the union of the original shell and its enlargement by <=lambda/32. M_p is supported in the original shell. Thus the extended resolvent above accepts all transported sources with no fictitious frequency truncation. At a.e. time with u in H1,

    ||M_p||2 <= C K ||w||4^2 <= C K ||u||4^2

when lambda_p~K, by the projected derivative multiplier and uniform L4 boundedness of the low pass.

Combining the L5-55 linear heat identity with the transport commutator gives exactly

    (partial_t+v dot grad)B_pj = -F_pj + V_pj + W_pj,
    V_pj=B_pj(E_p,u_j)+B_pj(u_p,E_j)+C_v(B_pj;u_p,u_j),
    W_pj=B_pj(M_p,u_j)+B_pj(u_p,M_j).

Here F_pj is the original signed compensated output stress of u_p,u_j, B_pj on the left is evaluated on the two actual shells. V_pj is coarse deformation including the resolvent commutator; W_pj is weighted nonlinear renewal from w against itself. This removes transport exactly; W_pj can still include transport by frequencies above the chosen mu, so no claim that all of W_pj is genuine destructive renewal is made. The estimates are

    ||V_pj||bank <= C L lambda^4/(nu K^2) H_p H_j,
    ||W_pj||bank <= C lambda^4/(nu K) ||u||4^2 (H_p+H_j).

Weak justification for each fixed pair: the actual shells are AC in L2 with bounded time derivatives on compact intervals, as in L5-55. The smooth bandlimited spatial factors and the bounded Lipschitz v permit the spatial product rule and the convolution commutator at almost every time. The sources M_p can also be defined distributionally for all times by the L1 stress and smooth kernel; the displayed L2 bound using L4 is a.e. No regularity of the full u along trajectories is assumed.

## 3. Infinite fixed remote ledger at one output scale

Choose K0>=C lambda and fix a set Sigma of ordered comparable pairs with both shell frequencies >=K0 and |p-j|<=d, where d is a fixed LP support separation constant. This may include all such pairs or any subset, finite or infinite. It is fixed throughout the episode and does not track Q. Every omitted noncomparable remote pair is identically zero in the observed bank if d and C are chosen by the LP support triangle inequality. Pairs across the fixed boundary K0 with one index below remain in the residual; none are silently dropped. The set may include pairs that are not strict-high at some times; endpoint subthreshold credits require actual endpoint strict-highness.

Define the nonnegative stock majorant

    S(t)=lambda^4/nu sum_(p,j in Sigma) K^(-2) H_p(t) H_j(t).

By finite partner count, guard overlap and Plancherel,

    S(t)<=C lambda^4/(nu K0^2) E^2,   E=sup_J ||u||2.

The signed stock sum B_Sigma converges in bank norm, uniformly in time: its tail with K>=L0 is bounded by C lambda^4 E^2/(nu L0^2), using the L2 form of the resolvent bound. The spatial derivatives of this sum obey analogous bounds with factors lambda to the derivative order because all outputs are annular. The same estimates give ||V_Sigma||bank<=C L S. The remaining cubic source sum satisfies

    sum ||W_pj||bank
        <= C lambda^4/nu ||u||4^2 sum_(lambda_p>=K0) lambda_p^(-1) H_p
        <= C lambda^4/(nu K0) E ||u||4^2.

The second inequality is Cauchy-Schwarz in the shell index with the geometric inverse-frequency square sum. Under Leray, interpolation and Sobolev give ||u||4^2<=C E^(1/2)||grad u||2^(3/2), integrable over finite J by Holder in time. Thus W_Sigma is absolutely integrable in bank norm at each fixed observation scale. The same bound for the tails has K0 replaced, up to fixed constants, by the large tail cutoff, proving convergence in L1_t bank norm. This is not uniform in lambda and is not the desired common density estimate.

For the original forces F_pj use ||F_pj||bank<=C lambda^4 ||u_p||2||u_j||2. The sums converge at each time by finite partner count and the L2 shell square sum; convergence in L1_t bank follows by dominated convergence with bound C lambda^4 E^2. Alternatively apply the tail gradient bound C lambda^4 L0^-2 ||grad u||2^2 for L1_t convergence. The original Eulerian regeneration R_pj in L5-55 has the same L2 estimate as W_pj with u tensor u instead of w tensor w, so it also converges in L1_t bank. The integrated Eulerian normal form for finite sums therefore passes to the limit and gives absolute continuity of B_Sigma in bank norm, with derivatives and identities in L1_t. All kernels and sums depend continuously on the compact bank labels; the uniform bounds and dominated convergence justify use of the bank of C0 spatial responses. Time-dependent cutoffs are measurable by strong measurability of u and continuity of the multiplier in its positive scale; no cutoff time derivative occurs.

At fixed scale, v is bounded and Lipschitz uniformly in time by the energy bound and mu<=lambda/64, so v has a global invertible Caratheodory flow on J. This remains true as mu tends to zero. The corrected response Z_corr=Z+B_Sigma has an AC time representative in bank norm and bounded continuous spatial derivatives, uniformly on J. Integrating its material equation along the flow is justified by the chain rule for such fields (or smooth approximation in time followed by integrated convergence); the output gradient convergence follows from fixed-annulus convolution. All statements can also be obtained by integrating the finite pair material identities and passing to the convergent sums along the same flow.

Since w_p=u_p on all selected remote shells, the fixed pair force F_Sigma is exactly a sub-sum of F_w, via the LP partition of w and L2 convergence of its partial sums. Subtracting it does not double count the coarse commutator. We obtain the actual corrected equation

    (partial_t+v dot grad) Z_corr
         = (F_w-F_Sigma)+W_Sigma+(E_out+V_Sigma).

In particular uniform sweeping is removed on the corrected response itself, not inferred from stationarity at an uncorrected maximizing point. The remaining near-active and other omitted interactions are exactly in F_w-F_Sigma.

## 4. A common budget for the whole coarse deformation

Let A0=||Z(t0)||bank>0, independent of the current time. Choose

    theta(t)= A0/(A0+G(t)+S(t)),
    mu(t)=min(lambda/64,(theta(t) Lambda(t))^(2/3))

in the fixed reference frequency units of L5-53 (insert fixed units if needed). At exceptional times with infinite selector choose lambda/64; A2 makes them a null set. The selector is measurable and positive in the fixed inhomogeneous convention. The choice is algebraic and instantaneous, and S,G depend on u and the fixed guards, not on mu, so no implicit equation or cutoff variation is needed. Bernstein gives L<=C mu^(3/2)||grad u||2. Consequently

    ||E_out+V_Sigma||bank/A0
        <= C L(G+S)/A0
        <= C Lambda ||grad u||2
        = C nu^(-1/2) Lambda D^(1/2),  D=nu||grad u||2^2.

Its integral is finite under A2 and Leray with constant independent of lambda,K0, the number of pairs, or the stock/guard ratio. This is a uniform budget for all coarse-deformation terms of the corrected equation, stronger than just the original bank result. As in L5-53 the price is a possibly smaller mu and more interactions in w. The source W_Sigma is not eliminated by the adaptive choice.

Since the coarse flow is onto at both endpoints, its transport preserves the supremum norm of a passively advected response. Integrating along the flow and using the endpoint stock corrections yields, for [a,b] subset J,

    (A(a)-A(b))/A0 <=
        (||B_Sigma(a)||bank+||B_Sigma(b)||bank)/A0
        + integral_a^b (||F_w-F_Sigma+W_Sigma||bank/A0) dt
        + C nu^(-1/2) integral_a^b Lambda D^(1/2) dt.

Here A(t)=||Z(t)||bank. The signed vector identity along fixed flow labels is stronger; the inequality accommodates changing optimized bank maxima without claiming signed telescoping at those maxima. If the same fixed bank and pair set are continued along the same flow, vector endpoint terms telescope over adjacent intervals; norm bounds on different banks or maximizing points do not automatically telescope. No selector entry/exit derivative appears because Sigma is fixed, but the cost of active pairs and changing banks has not disappeared.

At a first half crossing A(t1)=A0/2, either the two endpoint stock norms consume at least A0/6, the common coarse strain budget contributes at least a fixed positive constant, or the normalized integrated remaining force contributes at least a fixed positive constant (by splitting the displayed upper bound into thirds, with constants adjusted). Persistent episodes retain the L5-53 selector charge. Counts for disjoint strain-funded or persistent episodes follow from common integrals. Neither endpoint-stock nor remaining-force crossings are thereby counted. For a fixed finite pair set strict-high at both endpoints, L5-55's bound C c0^2 J_s/R still applies; for arbitrary fixed tail the energy bound on S is not scale-uniform relative to A0. A2 does not imply fixed remote tails stay strict-high.

## 5. Frontier and limitations

The entire fixed-tail ledger is now a legitimate weak-equation object at one bank scale, with no differentiating an infinite selector-dependent sum. Coarse transport is removed from the corrected dynamics and all coarse deformation is paid by a common integrable A2/Leray density after adaptive cutoff. The stock-inclusive residual consists of a finite endpoint allowance at each fixed scale and the actual cubic renewal W_Sigma plus the uneliminated interactions F_w-F_Sigma. Fixed-scale time integrability of W_Sigma is not a global budget across selected scales: the displayed bound grows like lambda^4/K0 before normalization, and the fixed endpoint energy bound also grows with lambda. The adaptive cutoff does not by itself control above-cutoff transport or sign cancellations. Neither repeated regeneration nor global stock conservation nor episode packing is resolved.

Next: decompose W_Sigma by input-output triad geometry and selector status, seeking a relative renewal bound that is uniform in the observed scale or a separator. In particular test whether strict-high self-renewal can be absorbed by viscous stock expenditure in a positive majorant ledger, without charging near-active replenishment twice. A2 OPEN; L5 active; L3/L4 closed; MATHCERT interface-only; independent blind cohort untouched.

Candidate disposition:
TRANSPORT_COMMUTATOR_PRESERVES_PAIR_HEAT_WEIGHT__FIXED_INFINITE_REMOTE_LEDGER_WELL_DEFINED__ADAPTIVE_COARSE_DEFORMATION_SUMMABLE_UNDER_A2_LERAY__UNIFORM_CUBIC_RENEWAL_AND_STOCK_PACKING_OPEN.
