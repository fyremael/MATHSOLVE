# CURVE-77–80 — exact classical leading term and the selected-curve 2-primary BSD identity

**Bounded fixed-curve theorem candidate.** For the actual curve 53a1, the classical normalized leading quotient is exactly 1, and the previously protected primitive cyclotomic leading ideal has the same 2-adic valuation. The proof uses an exact classical Gross–Zagier bridge, not an identification of real and p-adic heights. The proposed selected-instance conclusion is the 2-primary BSD equality for this curve; no uniform BSD-R2-A1 theorem, actual Kato/Coleman source verdict, odd-primary Sha assertion, novelty or independent certification.

Continuation #1396; entering protected main 28181d66fef227edd1e4149172ce4b0ebd7c7929. Exact dependencies: CURVE-43 modular symbols proof 97c346945c09f9d040d0453996622aaffb38c63a/replay 3c5611dc274ccec40306f3f714ac6813c735e85a; CURVE-65 minus modular-symbol certificate proof a32a512c30c9c6860b6185b7a562560dca7451c6/replay 69f1131ddef8e57e994d6de66c61b3c52f4f821e (only the exact classical symbol computations are used); WP55A–58A exact classical normalization chain including WP55A proof 4ae0cfac1dd1728e8116787b8d707c6938db6323, WP56A d0f876260ae30418fe2a4cf1f39f69c41c435aac, WP57A 1da5c8031ea1471e1c873e4f4ece225ffc5311fc and WP58A 408519108aad84f2929523002360fd5b75e1a590; MATHFORGE YZZ base-field source audit 3d947a013d36783f89846fabc8b1a04ef5b1db15. CURVE-71–74 protected #1558, proof 6b7b1c96092a165c6796ded3834c641050890f81; CURVE-75–76 protected #1559, proof a4e88c37b92d1308d80c6dedd0136dc43befdab5. The latter two are used only for the algebraic Sha assertion and p-adic leading ideal comparison, not to derive the real quotient. WP05 supplies the analytic-rank-zero/one Gross–Zagier–Kolyvagin theorem.

Sources rechecked on 9 December 2026: Philippe Michaud-Jacobs, *Computing points on bielliptic modular curves over fixed quadratic fields*, Bull. Austral. Math. Soc. 109 (2024), 6–13, §3.1, DOI 10.1017/S0004972723000333, actual displayed degree-two quotient map and Weierstrass model in the [publisher HTML](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/computing-points-on-bielliptic-modular-curves-over-fixed-quadratic-fields/1CF646A46C7FF7CA6213A8A3E882F0FC); Česnavičius [arXiv:1703.02951v3](https://arxiv.org/pdf/1703.02951), printed p2 Thm 1.2 (semistable optimal Manin scalar), page image inspected; Cai–Shu–Tian [arXiv:1408.1733v2](https://arxiv.org/pdf/1408.1733), printed p2 Thm1.1 and p18 note following (2.4), both page images inspected; Pal [arXiv:1012.0094v2](https://arxiv.org/pdf/1012.0094), pp2,6,7, all page images inspected, including Cor2.6 and Thm3.2. These are named classical source interfaces, not a claim of a new independent provider verdict. LMFDB 53.a1 and isogeny-class record were checked only as concordance, not used as a numerical BSD oracle.

## CURVE-77. Bind the actual modular parametrization and the auxiliary twist

Use the minimal equation E: y²+xy+y=x³−x², discriminant −53, conductor 53, ordinary at 2. Its nonzero residual 2-torsion representation is irreducible as in CURVE-37 and WP12. Michaud-Jacobs §3.1 identifies the Fricke quotient X0+(53) with precisely this Weierstrass equation and gives the quotient map of degree two. Translate its cusp image to O; call the resulting map f:X0(53)→E. It induces the associated newform quotient of J0(53): at prime level no weight-two oldforms occur, and the pullback of the invariant differential spans the eigenspace for the associated elliptic newform. The quotient is optimal. Indeed factor the induced surjection of Jacobians through its connected kernel and a rational isogeny onto E. The degree of that isogeny divides the degree two of f (the Abel–Jacobi composite is a nonconstant map of curves). Degree two would give a rational 2-isogeny out of E by duality, contradicting irreducibility. Thus it has degree one. Optimality implies surjectivity of integral H1 on the complex homology lattices, by the exact sequence of complex tori with connected kernel. The Manin theorem for squarefree conductor now gives the **exact** differential scalar C_f=1 in absolute value, not just an odd scalar. The actual Fricke eigenvalue is +1 and the weight-two functional equation has sign −1.

Choose the new auxiliary field K=Q(sqrt(−7)). Its fundamental discriminant −7 is 1 modulo 8, is coprime to 2·53, and is a quadratic residue modulo 53 (indeed 29²≡−7 mod 212). Thus both required primes split, and u_K=[O_K^*:±1]=1. One need not assume the twist rank or any BSD formula for the twist. We establish its nonzero normalized central value next.

At 2 and 3, direct point counts give #E(F2)=4 and #E(F3)=7. Prime-to-residue-characteristic torsion injects under good reduction. Therefore no odd torsion can survive reduction at 2, and no 2-power torsion can survive at 3; E(Q)_tors=0. The rational cusps of X0(53) are 0 and infinity; their difference maps to a rational torsion point by Manin–Drinfeld, so it maps to O. Consequently integration of f^*omega along any integral relative path between cusps lies in the actual period lattice, and those images generate the whole lattice since absolute homology already surjects.

Let b=|Omega_E^-|, the magnitude of the primitive imaginary eigenperiod, and Omega=integral over all E(R) of |omega|. The negative discriminant means a connected real curve and an index-two period lattice, so its imaginary projections form (b/2) Z. This is exactly the lattice argument of WP57A, now with no odd denominator from torsion or an isogeny. With the differential scalar equal to one, the integer functional
    M_minus(path) = 2 Im(integral_path 2 pi i phi(z) dz)/b
is primitive on relative homology and satisfies the protected weight-two Manin and T2 equations. The rank-53 certificate and primitive integer vector of CURVE-65 show that this is exactly that vector up to orientation sign; no rational scaling remains. On the six paths infinity→a/7 (a=1,...,6) the vector is
    (-1,-1,0,0,1,1).
The primitive odd quadratic character of conductor seven has signs (1,1,−1,1,−1,−1). Their dot product is −4. The Fourier/Gauss-sum identity (integrate the newform q-series at positive height then take cusp limits) gives
    |L(E^−7,1)| = 2 b/sqrt(7).
The odd character cancels real parts, and the Gauss sum has magnitude sqrt(7); the imaginary period denominator two was retained. This is a primitive L-value, not an imprimitive value with the Euler factor at 53 removed.

By Pal Cor2.6, the twist minimal-model correction is exactly one since −7≡1 mod4 and gcd(7,53)=1. Its discriminant has the same negative sign as E (twisting multiplies by a sixth power and minimal scaling by a twelfth power), so c_infty(E^−7)=1, not 2. Pal Thm3.2 gives Omega(E^−7)=b/sqrt(7), hence
    |lambda_−7|=|L(E^−7,1)/Omega(E^−7)|=2.
The sign will be fixed below without a conjectural positivity premise. In particular the twist has analytic rank zero, and by the known rank-zero theorem its rational Mordell–Weil rank is zero. No rank-zero Sha formula is required. The exact value here is obtained from the actual primitive minus-period functional, not from the predicted BSD order.

## CURVE-78. A rational bound for the real regulator, including global primitivity

Use the BSD regulator convention
    h_E(Q)=lim_(k→infty) 4^(−k) log max(|A_k|,|B_k|),
where x(2^k Q)=A_k/B_k in lowest terms and B_k>0. This is the height for the symmetric divisor 2(O), equivalently the diagonal of the canonical Neron–Tate pairing with the principal polarization; the convention defining the canonical height for (O) is half this and must not be substituted without multiplying by two. With a primitive generator P, Reg_E=h_E(P). The source CST height is over K, so the admitted YZZ base-field scaling gives hhat_K(P_K)=2 h_E(P_K) for the same geometric height datum. The source note after (2.4) confirms that CST uses height over K rather than over Q. This makes the two height normalizations explicit.

We obtain a rational interval for h_E(P) with P=(0,0), without an analytic Sha estimate or a floating-point height computation. The duplication map on projective x-coordinates is
    F(A,B)=A^4−A² B²−2 A B³+B^4,
    G(A,B)=4 A³ B−3 A² B²+2 A B³+B^4.
For coprime A,B, put H=max(|A|,|B|) and d=gcd(F,G). Homogenizing the following exact univariate identities to degree seven gives 53 B^7 and 53 A^7 as combinations of F and G:
    (48x²−24x+23) F(x,1) + (−12x³−3x²+10x+30) G(x,1) = 53,
    (12x³+26x²−28x+53) F(1,x) + (−12x³+22x²+12x+7) G(1,x) = 53.
Hence d divides 53, and 53 H^7 ≤172 H³ max(|F|,|G|), since the sums of absolute coefficients in the two identities are at most 172. Also max(|F|,|G|)≤10 H^4. Dividing by the actual gcd proves
    H^4/172 ≤ H_new ≤ 10 H^4.
For a nontorsion point there is no infinite x-coordinate in the doubling orbit. Telescoping and summing a geometric series therefore give the rigorous bounds
    4^(−k)(log H_k−log(172)/3) ≤ h_E(Q) ≤
    4^(−k)(log H_k+log(10)/3).
The same formulas at k=0 are uniform naive-height difference bounds.

Starting at (A,B)=(0,1), four exact doublings give (1,1),(-1,4),(369,64),(17805417409,11399405824). The final height H4 is strictly between 2^34 and 2^35. Use 2/3<log2<7/10, log172<6, log10<3, all elementary rational exponential-series bounds checked in the replay. Thus
    31/384 < h_E(P) < 51/512 < 1/10.
The point P is nontorsion because the rational torsion group is zero. Analytic rank one will also follow directly from section 79's derivative bound (or use the protected rank-one premise); the rank-zero/one theorem then gives rank one and finite Sha.

The point P is a primitive generator globally, not just at 2. If P=nQ for a rational point Q and |n|≥2 (torsion is zero), then h_E(Q)<1/40. The uniform lower height bound gives log H(x(Q))<1/40+2=81/40<log8 (use log2>56/81 from the first two terms of the atanh series). Thus H(x(Q))≤7. Exhaust the coprime pairs |A|≤7, 1≤B≤7. A rational x=A/B lies on E iff 4x³−3x²+2x+1 is a rational square. Exact enumeration gives precisely
    x in {−1/4,0,1,2}.
The two points at each are respectively ±4P, ±P, ±2P, ±3P, by the rational chord law (P, 2P, 3P, 4P have coordinates (0,0),(1,−2),(2,1),(−1/4,−5/8)). No such nonzero point can divide the nontorsion P by |n|≥2. Therefore P is primitive once rank one is known, and the lower regulator bound is strict:
    Reg_E > 31/384.
All finite arithmetic including the identities, doublings, square enumeration, group law and rational logarithm bounds is checked by the companion standard-library replay.

## CURVE-79. Strict rational upper bound on the complex leading quotient

The real cubic g(x)=4x³−3x²+2x+1 is strictly increasing (derivative 12x²−6x+2 is positive) and has unique root r between −31/100 and −3/10 by exact substitution. The minimal invariant differential is dx/(2y+x+1); integrating both real arcs gives
    Omega=2 integral_r^infty dx/sqrt(g(x)).
Substitute x=r+t²; then invert t on [1,infty). With A=12r−3, B=12r²−6r+2, both denominators are positive and
    Omega=4 integral_0^1 [1/sqrt(4t^4+A t²+B)+1/sqrt(Bt^4+A t²+4)] dt.
Here A<−33/5, B<51/10, B+A<0. The first polynomial in t² is convex, hence its maximum on [0,1] is bounded by the larger endpoint, which is <51/10. The second is ≤4 since B t²+A<0. Since 51/10<(16/7)², the integrand bound gives
    Omega > 4(7/16+1/2) = 15/4.
This is the full real period; no half-period is substituted.

Write c=2 pi/sqrt(53). The actual functional equation of the weight-two newform of sign −1, after splitting its completed Mellin integral at the fixed point y=1/sqrt(53) and differentiating at 1, yields the absolutely convergent series
    L'(E,1)=2 sum_(n≥1) (a_n/n) E1(c n),
    E1(x)=integral_x^infty e^(−t) dt/t.
Indeed the two Mellin halves give 2 log(t) at s=1; termwise integration by parts on t≥1 gives E1(c n)/(c n), and the completion scalar cancels c. L(E,1)=0 by the sign. Hasse's bound and the Hecke prime-power recursion give |a_n|≤d(n) sqrt(n) including bad Euler factors (at 53, |a_53|=1); d(n)≤2 sqrt(n), so |a_n|/n≤2. This ensures absolute convergence of all termwise operations and gives a simple rigorous tail bound.

Put c0=17/20, q=43/100. The elementary bounds 3.14<pi<22/7 and 7<sqrt53<7.3 give c0<c<9/10. The finite exponential series gives e^(−c)<q (sum through degree four at c0 exceeds 100/43). Since E1(x)≤e^(−x)/x, the total absolute contribution from n≥5 is at most
    B_tail=4 q^5/[5 c0 (1−q)].
The first four coefficients are (1,−1,−3,−1) by the point counts and a4=a2²−2. Dropping the three negative contributions gives
    L'(E,1) < 2 q/c0 + B_tail = 6274508443/6056250000.
For positivity, use the integral over [c,c+1] and the elementary bounds e^(−9/10)>2/5 and e^(−1)<2/5:
    E1(c) > (2/5)(3/5)/(19/10)=12/95.
The sum of absolute negative contributions n=2,3,4 and the tail is bounded by
    q²/(2c0)+2q³/(3c0)+q⁴/(8c0)+B_tail
    = 2284840733/11400000000 < 24/95.
Thus L'(E,1)>0. This both proves analytic rank exactly one and fixes the sign of the twist central value via the positive Gross–Zagier height and product formula. Using the rank-zero/one theorem, E(Q) has rank one and finite Sha, as used in section 78, and E(K) has rank one by the decomposition into E(Q) and the twist over Q after tensoring with Q. The numerical inequalities are all rational; no approximation to E1 or regulator is used.

In particular
    0 < L'(E,1)/(Omega Reg_E) < 4,
since the upper L' bound is less than 4*(15/4)*(31/384)=155/128. This is only an interval, not yet the exact identity; its force comes from the integral discreteness of the next section.

## CURVE-80. Gross–Zagier forces the exact square and completes the fixed-curve classical 2-primary comparison

Over the chosen quadratic K no nonzero E[2] can be fixed (the residual image is S3 and the stabilizer of a nonzero vector has index three). Thus E(K)_tors has odd order. The action of complex conjugation on the rank-one free lattice is +1 since E(Q) already has rank one. Any Q in E(K) satisfies conj(Q)−Q=t torsion with conj(t)=−t. Adding the unique half of t in the odd torsion group gives a rational point. Hence E(Q)/tors→E(K)/tors is an isomorphism, not merely a rational rank equality. This is the exact descent argument needed for this particular K; no assumption of a twist rank-zero BSD formula or cancellation of overlapping finite Selmer subgroups. The conductor-one trivial-character Heegner trace P_K(f) of the actual optimal parametrization thus has the form mP+T, m an integer. It is nontorsion because L'(E/K,1)=L'(E,1)L(E^−7,1) is nonzero and the classical Gross–Zagier formula applies. Its K-normalized height is exactly 2m² Reg_E, with the convention of section 78.

All local factors in CST Theorem1.1 are now fixed: ring class conductor one, gcd(53,7)=1 so mu(N,D)=0, u_K=1, trivial character, 53 split. The finite L-functions satisfy the exact base-change factorization (including the bad finite Euler factors). The actual degree-two f sends infinity to O and f^*omega=±2 pi i phi(z) dz. Its modular-area identity is
    4 pi² (phi,phi)/deg(f)=A_E
where A_E=(i/2) integral_E(C) omega wedge bar(omega)=Omega b/2 for the rhombic period lattice. The degree is not dropped; it is canceled by this exact area identity. CST then yields
    L'(E,1)L(E^−7,1)
      = (2 A_E/sqrt7) * (2 m² Reg_E).
Since this is positive and L'(E,1)>0, L(E^−7,1)>0. Section 77 therefore gives lambda_−7=2 exactly. Substituting A_E=Omega b/2 and L(E^−7,1)=2b/sqrt7 yields
    L'(E,1)/(Omega Reg_E) = m².
Equivalently this is the protected WP57A formula 2 m²/(C_f² c_infty(E^−7) lambda_−7) with every term now evaluated. It is an exact identity on a rational line, not a numerical assertion that a real approximation happens to be close to one.

The strict interval 0<m²<4 from section 79 forces m=±1. Consequently the exact classical quotient is
    L'(E,1)/(Omega Reg_E)=1.
This supplies WP59's fixed-instance combined residual 2 v2(m)−v2(lambda_−7)=−1, and delta2=1+0−0−1−0=0. The only bad prime is 53, with minimal discriminant valuation one, so the multiplicative type I1 has Tamagawa number one (including nonsplit); all other local Tamagawa numbers are one. Rational torsion is trivial as established above. The protected CURVE-73 theorem gives Sha(E/Q)[2^infty]=0 using the actual primitive classical Selmer module and integral base control. Thus
    v2(L'(E,1)/(Omega Reg_E))
    = v2(#Sha(E/Q) prod c_l/#E(Q)_tors²)=0.
This proves the classical 2-primary BSD equality for the selected actual curve under the stated protected algebraic results and named classical interfaces. It does not identify the odd-primary Sha group, prove the full classical BSD formula at all primes, or extend to a uniform class. It is a direct fixed-curve use of Gross–Zagier plus bounded rational inequalities; not a claim to novelty of the known small-conductor instance.

### The exact comparison with the previously proved p-adic leading ideal

CURVE-75–76 gives F_E=U times a Lambda-unit in the actual Neron-period ordinary real interpolation convention, so F'_E(0) is a 2-unit, and the primitive WP35 determinant has unit augmentation leading ideal. The exact rational real quotient just proved is 1; their leading ideals agree:
    (F'_E(0)) Z2 = (L'(E,1)/(Omega Reg_E)) Z2 = Z2.
This resolves the requested real valuation transport for the fixed instance without assuming equality of a real and p-adic height. In the coordinate U=5^(s−1)−1, the p-adic s-derivative has valuation two (v2(log5)=2). The trivial-character ordinary Euler factor (1−alpha^(−1))² has valuation four, because (1−alpha)(1−beta)=4, alpha unit and beta even. If that factor is removed, the s-leading quotient has valuation −2, not zero. In the smoothed auxiliary class of CURVE-66 the augmentation multiplier has valuation four, and an integral plus-eigenvector adds a factor two; those separate source-dependent normalizations are not silently transferred to F_E. The statement is equality of correctly specified ideals, not equality of real and p-adic derivatives or a new p-adic Gross–Zagier theorem. The actual Kato/Coleman class comparison #239/#4151 remains open as a separate question about those source objects.

Trust quartet: proved exact twist coefficient, global generator primitivity, strict analytic bounds, exact Heegner index and classical quotient, and the fixed-instance 2-primary equality using the already protected algebraic theorem; checked named classical source formulas, exact finite arithmetic, and prior analytic ideal; open actual Kato/Coleman source adjudication, uniform real/p-adic height identity, broader finite equivariant repair, general BSD and independent certification. No historical status/receipt mutation, no automatic promotion of uniform R5 or BSD-R2-A1. No new CI workflow.
