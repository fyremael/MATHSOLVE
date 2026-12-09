# NS-CI-R014-A2-L5-63 — Actual coherent accumulation and an uncharged half-crossing

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-62 merge 2330a690bc0fcc90e49df0cfb3257ebe1f21187b, blob 5e8aa84e65dfc17cd3dbeff2ca9f5a145037cfa7; integration base ecf3448b4ad69acd8f27e786f16cafe8157de08f. We establish an actual whole-space smooth finite-energy half-crossing of the L5-53 optimized compensated bank with an entirely strict-high remote tail, in which the common selector and Leray expenditures can be made arbitrarily small. This upgrades the quadratic heat-stock construction to genuine nonlinear evolution, using exact triangular shear dynamics and a controlled slow modulation realization. It refutes a stock-free common-budget charge per half-crossing, not a stock-inclusive estimate or A2 itself. No repeated crossing in a single trajectory, no infinite-time singularity, no certification.

## 1. Exact triangular nonlinear dynamics and parameterized initial data

First use dimensionless viscosity one, observed frequency one, and fast periodic coordinates x=(x1,x2,x3) of period 2pi. These periodic fields are intermediate algebraic/analytic constructions, not asserted to be finite-energy whole-space solutions.

Fix a sufficiently small gamma>0 (depending only on the strict-high threshold c0 and LP constants), a dyadic separation M>=16 sufficiently large for disjoint LP neighborhoods, and an integer N. Take K_i=K_1 M^(i-1), i=1,...,N, with dyadic K_1 arbitrarily large, and T=K_1^-2. Put

    L(t)=gamma²/2 sum_i (1-exp(-2 K_i² t)),
    R=L(T)=gamma²/2 sum_i (1-exp(-2 M^(2(i-1)))).

R is independent of K_1 and is comparable to gamma² N. Choose N sufficiently large so that the initial compensated bank amplitude (specified below) meets the fixed activation overshoot R_* of L5-53 with strict margin. All subsequent limits keep gamma,N,M,R fixed; K_1 tends to infinity. This is a many-pair construction at fixed activation overshoot, not a fixed-K_1 large-N limit.

For a parameter a in [0,1] let the real periodic velocity w^a=(0,U^a,W^a) be

    U^a(t,x1)=a gamma sum_i K_i exp(-K_i² t)
                             (exp(i K_i x1)+exp(-i K_i x1)),
    W^a(t,x1,x2)=exp(i x2)V^a(t,x1)+exp(-i x2)conj(V^a(t,x1)),
    V^a(0,x1)=a(i R+gamma sum_i K_i exp(-i K_i x1)).

The triangular form is divergence-free. Its entire convective term is (0,0,U^a partial_2 W^a), itself divergence-free, with zero pressure gradient. Thus the exact unforced periodic equation reduces to

    partial_t U^a=partial_1² U^a,
    partial_t V^a=(partial_1²-1)V^a-i U^a V^a.                 (1)

This linear equation for V with the prescribed real shear is globally smooth; all higher-order nonlinear interactions of the original triangular velocity are included by solving (1). Every horizontal Fourier mode of V is a multiple of K_1, since the initial modes and U are supported on that lattice and the equation preserves it. All modes of W have vertical-in-x2 frequency +/-1. Hence the only velocity modes in the annular bank [1/4,4] are the pair +/-e2, with vector polarization e3.

Write ||.||_A for the periodic Fourier coefficient absolute sum in x1. Set V_lin^a=e^{t(partial_1²-1)}V^a(0), E^a=V^a-V_lin^a. Heat contraction and Duhamel imply

    sup_[0,T] ||E^a||_A <= exp(int_0^T ||U^a||_A)
                             int_0^T ||U^a||_A ||V_lin^a||_A.

The following bounds are uniform in a,N,K_1:

    int_0^T ||U^a||_A <= 2gamma sum_i K_i^-1 <= C gamma/K_1,
    int_0^T ||U^a||_A ||V_lin^a||_A
       <= C R gamma/K_1 + C gamma² sum_(i,j) K_i K_j/(K_i²+K_j²)
       <= C R gamma/K_1+C gamma² N.

The last sum is <=CN by K_i K_j/(K_i²+K_j²)<=M^(-|i-j|) and geometric summation. With R comparable to gamma² N and gamma/K_1 small, we obtain

    sup_(a,t) ||E^a(t)||_A <= C R.                             (2)

The low horizontal coefficient of V is of special interest. Define V_0^a as its coefficient at x1 frequency zero. Integrating (1) after multiplying this coefficient by exp(t), and separating V_lin from E, gives the exact identity

    exp(t)V_0^a(t)=i(a R-a² L(t))+r^a(t),
    r^a(t)=-i int_0^t exp(s) (U^a(s) E^a(s))_0 ds,
    sup_(a,t) |r^a(t)| <= C R gamma/K_1.                     (3)

The same-scale products of the positive U carrier and negative V carrier give L(t); all other products with V_lin have nonzero horizontal frequency. The initial iR term in V_lin has no zero-mode interaction with U. The bound on r uses (2) and the integrated shear norm, not a truncation of V. Choose K_1 sufficiently large that this error is <=R/16. At t=T, L(T)=R, and

    sup_a |exp(T)V_0^a(T)| <= R max_(0<=a<=1) a(1-a)+R/16
                           =5R/16.                          (4)

At t=0 the corresponding maximum is R. This is nonlinear survival of the aligned contributions over all their successive viscous times. The high-to-low forcing is not cancelled by the full higher-order transport: the total correction is O(R gamma/K_1).

## 2. Finite-energy whole-space realization

We now rigorously transfer the periodic parameter family to actual R^3 solutions. Fix N,K_1,M,gamma,R,T for this step. Constants in the approximation may depend arbitrarily on these fixed parameters; they are not used as uniform dynamical estimates in the final sequence.

Choose a real Schwartz b on R^3, with compact Fourier support, 0<=b<=1 and b(0)=1. For example square a real even inverse Fourier transform of a nonnegative compact smooth bump normalized to take value one at zero. Write y for an independent slow coordinate, and define

    w(t,x,y)=w^{b(y)}(t,x),    w_e(t,x)=w(t,x,e x),   0<e<=1,
    U_e^app(t)=P w_e(t).

Here P is the whole-space Leray projector. The function w is smooth in t, periodic fast x, Schwartz in y, uniformly on the compact interval [0,T]. Indeed the linear equation (1) has smooth dependence on a by differentiating its heat Duhamel equation in a and x1, with uniform bounds of every fixed derivative order on [0,T] x [0,1]; w^0=0, and composition with the Schwartz function b makes every slow derivative rapidly decaying, including order zero. All fast Fourier modes have nonzero integer vector m: U has nonzero x1 modes and W has x2 frequency +/-1. In particular no zero fast carrier can introduce a discontinuous pressure-projection limit.

Use the weighted whole-space Wiener norms ||f||_{W^j}=int (1+|xi|)^j |fhat(xi)| dxi (integer j>=0; Fourier normalization constants immaterial). If w_m(t,y) are the fast Fourier coefficients, all sums

    sum_m int (1+|m|+|eta|)^j |hat_y w_m(t,eta)| d eta

are bounded uniformly on [0,T], and likewise for a fixed finite number of t derivatives. This follows from the uniform smooth periodic/Schwartz derivative bounds by Fourier integration by parts in x and y. The Fourier transform of a lifted summand exp(i m dot x) w_m(t,e x) is e^-3 hat_y w_m(t,(xi-m)/e). Thus lifting is uniformly bounded into every W^j by these sums. The same holds for products and slow derivatives. Since P_m w_m=w_m and |m|>=1, the estimate

    ||P_(m+e eta)-P_m|| <= C min(1,e|eta|/|m|)

away from the null set xi=0 gives

    sup_t ||U_e^app-w_e||_{W^j} <= C_j e                        (5)

for each fixed j, by the summable moment bound. It also applies to time derivatives. This is a Fourier projection estimate, not a uniform L-infinity bound of P on arbitrary inputs.

The fast equation has zero pressure gradient and div_x w=0 for each y. The chain rule under lifting replaces partial_x by partial_x+e partial_y. Therefore

    sup_t ||partial_t w_e-Delta w_e+(w_e dot grad)w_e||_{W^j}
       + sup_t ||div w_e||_{W^j} <= C_j e.

Products are Wiener algebra products, with the derivative controlled by W^(j+1). Projecting the lifted equation and using (5) yields a divergence-free residual

    partial_t U_e^app-Delta U_e^app
            +P div(U_e^app tensor U_e^app)=f_e,
    sup_t ||f_e||_{W^j} <= C_j e.                              (6)

Indeed div(w_e tensor w_e)=(w_e dot grad)w_e+w_e div w_e, and the additional term is O(e); replacing w_e by P w_e inside the tensor is O(e) in W^(j+1). P is bounded on these Fourier-L1 spaces by its pointwise symbol. This proves a uniform small residual on the whole space, including in the envelope transition regions. A mere cutoff of a fixed periodic solution would not satisfy (6), because the nonlinear product has a squared amplitude; the parameterized family is essential.

For each e, take the exact unforced whole-space solution u_e from u_e(0)=U_e^app(0). The initial field is real solenoidal and belongs to every H^m, since w_e is Schwartz and P is bounded on H^m. For e sufficiently small the classical solution exists on [0,T] and

    sup_[0,T] ||u_e-U_e^app||_{W^0} <= C e.                    (7)

For completeness this is a standard mild stability estimate with an elementary proof. The Fourier multiplier heat estimate for the projected derivative is <=C(t-s)^-1/2 in W^0. On a segment [a,a+d], subtract the mild equations, using (6), the algebra property and sup||U_e^app||W^0<=M_0 independent of e. If D is the supremum of the difference norm on that segment then

    D <= ||u_e(a)-U_e^app(a)||W^0+C e d+C sqrt(d)(2M_0+D)D.

Choose d>0 depending on M_0 and fixed constants so the last coefficient is <1/2 whenever D<=1. Starting at zero, bootstrap and iterate over the finitely many segments to obtain (7) for sufficiently small e. Local mild existence in W^0 intersect H^m follows by the same integrable kernel and the product estimate ||fg||H^m<=C_m(||f||W^0||g||H^m+||g||W^0||f||H^m) from Fourier convolution and polynomial weights. The bounded W^0 norm prevents failure to continue on these segments: the mild H^m estimate on a sufficiently short subsegment absorbs the coefficient C_m sqrt(d)||u_e||Linf W^0, giving a finite H^m norm, and restarting yields continuation to T. This works for every fixed sufficiently large m, giving a classical finite-energy solution and the usual smooth energy equality. No uniform H^m norm in e is asserted. In particular E_e=||u_e(0)||2 can be huge but finite. This step is actual PDE evolution, not an application of a quadratic approximation to the original data.

## 3. The full optimized bank loses half its amplitude

Let T_(r,n)(t,D) be the L5-53 compensated bank at normalized frequency one, t in [0,T] subset [0,1], with m and chi as there. Its symbol is uniformly Lipschitz in xi over compact labels and this time interval. For any lifted fast coefficient field, the difference between its whole-space bank response and the lift of the fast Fourier response is bounded in W^0 (for each label) by

    C e sum_m int |eta| |hat_y w_m(t,eta)| d eta.

This follows by subtracting the multiplier at m+e eta and m under the lifted Fourier integral. The bound is uniform over positions, labels and t. The same estimate holds for any fixed smooth high/low-pass symbol and for the bank derivative symbol -T P div (smooth on the compact output support), acting on lifted tensors. Equations (5),(7) therefore give uniform bank errors O(e) for the exact u_e, including its compensated force.

Only +/-e2 of the fast w family lie in the bank. The nonnegative angular cap chi is zero for n dot xi/|xi|<=1/2, so a single label cannot see both conjugate modes. Define C_B>0 as the maximum bank multiplier at frequency e2 at t=0 over labels (also the maximum at -e2 by symmetry of the label set). On the lifted family the complex bank modulus at a position is at most C_B |exp(t)V_0^{b(e x)}(t)|, and the maximum over labels equals this value. At t=0 the maximum over x is exactly C_B R because b(0)=1. From (4),(7) the actual envelope A_e satisfies

    |A_e(0)-C_B R|<=C e,
    A_e(T)<= (5/16) C_B R+C e.

Choose e small enough that each bank error is <=C_B R/32. Then A_e(T)<A_e(0)/2, and A_e(0)>=R_* with strict margin by the initial N choice. The bank is continuous in time, so there is a first half-crossing t_e in (0,T] with A_e(t_e)=A_e(0)/2 and A_e(t)>=A_e(0)/2 up to it. This is loss of the optimized phase/polarization-insensitive envelope over all positions and labels, not cancellation at only one fixed probe or a signed scalar coordinate.

## 4. Strict-high tail and remote origin of the loss

The full solution remains uniformly subthreshold at sufficiently high shell indices, with cutoff independent of K_1 (and e after choosing e small). To see this, decompose w_e into the lifted linear heat carriers and the lifted E^a remainder. The latter has pointwise norm <=C R by (2), uniformly in x, since the Fourier A norm bounds each V. Each LP block has uniformly bounded convolution L1 norm. The linear part is b(e x) times the finite original carrier sum with coefficients of size <=gamma K_i (and low coefficient R). Its Fourier support is a union of radius O(e) caps because b has compact Fourier support. Every LP annulus above a fixed constant meets at most one K_i group and at most four carriers of that group, and K_i is comparable to its shell frequency. Thus its high shell bound is <=C gamma lambda_p, uniformly in e,K_1,N. Equations (5),(7) add an error of supremum norm <=C e; take e small enough that this is <=1. It follows

    ||Delta_p u_e(t)||inf <= C gamma lambda_p + C R+C

for every sufficiently high shell, all 0<=t<=T, with uniform constants in K_1 and e. Choose gamma originally so C gamma<c0/4. Choose a fixed B_0 sufficiently large compared with (R+1)/c0 and the low support constants. All shells lambda_p>=B_0 are then strictly below their viscous thresholds with margin. Consequently the actual selector obeys Lambda_e(t)<=C B_0 on [0,T] in normalized units (on the physical dyadic rescaling below the same assertion holds with B_0 multiplied by lambda). Before the crossing it has also the L5-53 lower comparison by activation. No differentiation of Q or assertion about the interval after T is needed.

Fix a remote high-pass H=1-S_{L}, with L sufficiently large compared with B_0 and the bank and LP support constants. Increase K_1 so K_1>4L. Then the fast high pass keeps every nonzero horizontal U and W mode, and removes exactly the low W modes at +/-e2. It contains only strictly subthreshold actual shells when applied after the whole-space realization, by the fixed comparison constants. Denote h_e=H u_e. On the fast parameter family, the bank force of the full tensor w tensor w equals the bank force of the pure remote tensor (H_fast w) tensor (H_fast w). Indeed the only convective term is U partial_2 W, which is divergence-free; the low horizontal coefficient is supplied entirely by U times the nonzero horizontal W modes. Multiplying U by the zero horizontal W mode produces remote, not bank, output. The low field has no self-advection, and its transport of U or W is zero because of x3 independence. These statements use the exact full fast V, not its linear part.

The multiplier lifting estimates in Section 3 and the Wiener algebra, (5),(7), imply

    sup_[0,T] ||F_e(t)-F_{h_e}(t)||bank <= C e,

where F_e=-T P div(u_e tensor u_e) and F_{h_e}=-T P div(h_e tensor h_e). This comparison is in normalized variables for fixed parameters, with no uniform bound on the constant in K_1 needed. Since the compensated actual bank satisfies partial_t Z_e=F_e exactly, the half-crossing entails

    int_0^{t_e} ||F_{h_e}(t)||bank dt >= A_e(0)/2-C e T.       (8)

Indeed the norm decrease of Z_e is at most the integral of ||F_e||, and the complementary error can be subtracted. The same comparison at a.e. maximizing label gives integrated destructive radial pure-high force at least A_e(0)/2-C e T, by L5-53's differentiable maximum identity. We can therefore arrange that a fixed positive fraction of the active amplitude is lost by actual pure remote strict-high forcing. There is no appeal to a heat-only future stock in (8).

## 5. Simultaneously small common physical expenditures

Choose a sequence K_1 tending to infinity dyadically, keeping gamma,N,M,R,B_0,L fixed as above, and select e=e(K_1)>0 sufficiently small for all the preceding approximation errors, including C e T/A_e(0) tending to zero. The normalized actual solution has finite initial energy E_e²; this is not required to be uniform. For each such solution select an arbitrarily large dyadic observed scale lambda>=4 and set, for the original fixed viscosity nu>0,

    u_phys(t,x)=nu lambda u_e(nu lambda² t,lambda x).

This is an exact unforced whole-space Navier-Stokes solution, smooth on the rescaled interval. The physical compensated bank is the scaled normalized bank, with A_phys(t)=nu lambda A_e(nu lambda² t); hence the first half-crossing is at t_*=t_e/(nu lambda²)<=1/(nu lambda² K_1²) and A_phys(0)/(nu lambda) remains comparable to fixed R with activation margin. The dyadic LP blocks at the relevant high frequencies rescale exactly (the inhomogeneous bottom block is irrelevant to the upper selector bound), so Lambda_phys(t)<=C B_0 lambda throughout. Thus

    int_0^{t_*} Lambda_phys² dt <= C B_0²/(nu K_1²) ->0.

The smooth energy equality and scaling give

    ||u_phys(0)||2²=nu² lambda^-1 E_e²,
    int_0^{t_*} nu ||grad u_phys||2² dt <= (nu²/(2 lambda)) E_e².

Choose lambda sufficiently large after e,K_1 so both right sides tend to zero along the sequence. This is permitted because the ratios of the observed, cutoff and carrier scales and the normalized overshoot are unchanged. Cauchy-Schwarz also gives int Lambda_phys sqrt(nu||grad u_phys||2²) dt ->0. Formula (8) in physical units, divided by A_phys(0), remains bounded below by 1/2-o(1); the same holds for the signed destructive radial contribution integrated along maximizing labels. The entire remote tail remains strictly subthreshold throughout the crossing.

The solution can be continued as a Leray-Hopf solution after the smooth interval if needed to define the original full observation window; no regularity or A2 assumption after that interval is used. In fact each local smooth crossing has finite A2 integral. This is a family of actual smooth half-crossings with vanishing common budget integrals and even vanishing initial kinetic energy. It rules out a universal stock-free per-crossing lower charge by any fixed linear combination of these common budget integrals (or an upper bound on relative destructive loss tending to zero with them, at fixed overshoot). It does not rule out a charge that includes initial observation-sensitive stock or other resources. The scale-normalized initial stock is substantial here; the data are deliberately aligned. There is no claim of infinitely many such crossings in one trajectory, of failure of A2, or of finite-time blowup.

## 6. Frontier

The question of nonlinear survival has a positive answer in a controlled actual-flow regime. Exact triangular shear dynamics show why cancellation is not inevitable: the time-integrated transporting shear is small, while the accumulated cross-pair impulse is order gamma² N. The finite-energy realization uses a parameter family to solve the slow-envelope transition, not periodic infinite-energy data or an uncontrolled plane-wave argument. The full optimized bank loses half its amplitude, with essentially all destructive forcing supplied by pure remote strict-high modes. Ordinary common expenditure over that crossing tends to zero.

The stock-free episode-packing route is therefore blocked by actual dynamics, not only a quadratic calculation. The remaining substantive obligation is to account for initial coherent stock and its replenishment over multiple episodes of one solution. In particular distinguish a one-time prepared reservoir from sustained re-creation of such alignment under actual dynamics. A proof of impossibility of repeated renewal, or a global observation-sensitive conserved budget, is still needed. Do not infer a global theorem or its negation from a family of rescaled local solutions. No independent certification. L5 active; L3/L4 closed; MATHCERT interface-only; blind cohort untouched.

Disposition:
ACTUAL_NONLINEAR_COHERENT_SURVIVAL__WHOLE_SPACE_FINITE_ENERGY_OPTIMIZED_HALF_CROSSING_WITH_STRICT_HIGH_REMOTE_FORCE__VANISHING_COMMON_STOCK_FREE_CHARGES__REPEATED_REPLENISHMENT_AND_A2_OPEN.
