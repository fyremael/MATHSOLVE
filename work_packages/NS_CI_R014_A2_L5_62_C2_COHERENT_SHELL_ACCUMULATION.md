# NS-CI-R014-A2-L5-62 — Coherent accumulation and the quadratic shell-threshold obstruction

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-61 merge 2e225642dbdaac279cf50e5bbfdedb345b4c8051, proof blob 9bdc06fab3b9ef0c480ed6742b113ba32dd9fcce; integration base bba249212312bd952b2d178ad9c67ed97b2c0f5e. Establish a uniform square-sum upper estimate for the observable heat-future stock and a matching coherent finite-energy construction, including an internal high-pass second Picard obstruction. The construction tests the quadratic interaction of the auxiliary flow, not a large actual nonlinear future or a time-integrated repeated-destruction trajectory. It excludes a uniform quadratic estimate based on the maximum critical shell amplitude, even on the small collective ball, but does not exclude a nonlinear bound with a fixed nonvanishing allowance or an alternative interaction-sensitive closure. No A2 closure or certification.

## 1. The quadratic observable measures a square sum

Retain the fixed smooth high pass H=1-S_K0, h=Hu, K0>=C lambda, and compensated observation bank T(t) of L5-53. For a real solenoidal high-supported finite-energy field h let h_p=Delta_p h and define

    b_p=||h_p||inf/(nu lambda_p),    b=max_p b_p (sup if infinite).

All nonzero shells have lambda_p>=c K0. At fixed actual time t in J define the L5-59 heat-only future stock S_heat(t,h)=integral_0^infinity ||G(t,sigma;h)||bank d sigma, with G=-T(t) exp(-nu sigma Delta) P div[(exp(nu sigma Delta)h) tensor (exp(nu sigma Delta)h)].

Only comparable ordered pairs |p-j|<=d can meet the compact output annulus, since both inputs are remote. Put K=max(lambda_p,lambda_j) for each such pair. The L5-55 heat kernel estimates apply before the sigma integration and with absolute bank norm: insert fixed smooth input annular guards, whose heat kernels have L1 bounds C(1+nu sigma K²)^m exp(-c nu sigma K²); the compact output derivative inverse heat kernel has L1 bound C lambda (1+nu sigma lambda²)^m exp(16 nu sigma lambda²). For large fixed K0/lambda the product integrates to C lambda/(nu K²). Thus

    S_heat(t,h) <= C nu lambda sum_p b_p².                      (1)

The finite partner count and 2 b_p b_j<=b_p²+b_j² give the square sum. The L2 x L2 -> sup version, using the output kernel supremum C lambda^4 times its heat polynomial/exponential, gives the alternative C lambda^4/(nu K²)||h_p||2||h_j||2 for each integrated pair. Uniformly in t, the two estimates may be combined pairwise by taking their minimum. For b>0 and E=||h||2, use finite partner count and ||h_p||2<=C E to obtain

    S_heat(t,h)/(nu lambda)
       <= C sum_(lambda_p>=c K0) min(b², lambda³ E²/(nu² lambda_p²))
       <= C b² [1+log_+(lambda³ E²/(nu² b² K0²))].             (2)

The last step is the geometric split at lambda_p~lambda^(3/2) E/(nu b), with constants absorbed by 1+log_+. If b=0 the stock vanishes. All sums can first be formed for finitely many input shells. The full pair expansion converges in the time-integrated bank norm by the L2 bound and bounded partner count; at each positive sigma, LP partial sums converge in L2, hence their tensors converge in L1 and the observed response in bank norm. The integral of the omitted tail tends to zero by the L2 geometric bound. This proves (1),(2) without assuming sum b_p² finite, though (1) is informative when it is finite. The logarithm is dimensionless. Neither estimate asserts a bound for the full nonlinear future.

## 2. A coherent family at many separated input scales

Fix nu>0 and an LP partition and bank as in the preceding work. Write e1,e2,e3 for coordinate vectors. For a target output frequency rho>0 let q=rho e2. Choose a nonnegative even smooth scalar Fourier bump phi supported in the unit ball, normalized to integral one, positive on a neighborhood of zero. For a small fixed eta>0 let phi_rho(xi)=(eta rho)^(-3) phi(xi/(eta rho)). Its L1 norm is one and squared L2 norm is C_phi(eta rho)^(-3).

Take K_i=M^i rho, i=1,...,N, with M a fixed sufficiently large power of two (may be enlarged in terms of the remote cutoff factors and LP constants). Use positive carriers

    k_i=K_i e1,   l_i=-K_i e1+q

and polarizations e2 and e3 respectively. Both polarizations are transverse at their own centers. For gamma>0 define the real solenoidal Schwartz packet h_i by its Fourier transform

    hhat_i(xi)=gamma nu K_i P_xi [
        e2 (phi_rho(xi-k_i)+phi_rho(xi+k_i))
       +e3 (phi_rho(xi-l_i)+phi_rho(xi+l_i))].

Use any fixed Fourier normalization; constants in convolution and inversion are positive. All four caps are disjoint for eta sufficiently small. Set h_N=sum h_i. The supports of distinct packets are disjoint and separated enough that a nonzero LP shell meets at most one packet. Uniform convolution kernel bounds (or Fourier L1) imply

    sup_p ||Delta_p h_N||inf/(nu lambda_p) <= C gamma,
    ||h_N||2² <= C gamma² nu² rho^(-3) sum_i K_i²
              <= C gamma² nu² M^(2N)/rho.                    (3)

At the upper end of the support K_i the LP frequencies are comparable to K_i, so constants uniform in N,rho. For gamma sufficiently small this is strictly below half the campaign threshold c0 on every nonzero shell. Choose rho growing like a fixed constant times M^(2N), so the energy in (3) is bounded uniformly. The field is actual smooth finite-energy initial data, not a periodic plane wave or a finite Fourier truncation interpreted as a solution.

Consider the observation multiplier L_q whose symbol is a nonnegative smooth cap supported within |xi-q|<=4 eta rho, equal to one on |xi-q|<=2 eta rho. At any output in this cap the only input pairs from the support of h_N are the k_i,l_i positive pair (two orders) for the same i. Indeed for distinct scales the horizontal e1 component has magnitude at least |K_i-K_j|-2 eta rho, much larger than rho. Within one packet the pair sums are near zero, +/-q or remote, and only the stated pair sums to q. For the observed bank at rho, the label radial parameter 1 and direction e2 is positive with a uniform lower bound on |xi-q|<=2 eta rho if eta is small. The same construction can use L_q as an internal high-pass observation instead.

For central pair inputs the pressure-projected derivative coefficient with the two tensor orderings is

    -i P_q[(e2 dot q)e3+(e3 dot q)e2]=-i rho e3.

At nearby cap frequencies alpha,beta with alpha+beta=xi, use the actual transverse vectors P_alpha e2 and P_beta e3. The e3 component of the real projected expression without -i is >=c rho on the whole pair neighborhood. To check uniformity, divide by rho, note |xi/rho-e2|<=2 eta, |P_alpha e2-e2|+|P_beta e3-e3|<=C eta rho/K_i, and use continuity of the output projector near e2. The dot products use the output xi, by the actual divergence multiplier; no derivative of the carrier scale K_i is substituted for rho. For eta sufficiently small these errors are less than half the central positive coefficient. Heat multipliers and nonnegative cap bumps preserve the sign. The product convolution has nonzero total mass (integral one for each bump), and all its output lies in |xi-q|<=2 eta rho. Thus evaluation at x=0 of the imaginary e3 component of the complex cap response gives a coherent lower bound for every auxiliary time; no cancellation from the negative q component (excluded by the cap). Specifically, writing w(s)=exp(nu s Delta) h_N,

    ||L_q[-P div(w(s) tensor w(s))]||inf
        >= c rho sum_i (gamma nu K_i)^2 exp(-C nu K_i² s).    (4)

This follows by integrating the Fourier coefficient of the response at x=0, using the uniform lower bound just proved and the upper bound C K_i² on the sum of input squared frequencies. The field and force before the cap multiplier are real; the complex single-cap readout is exactly the kind of readout allowed in the original bank. No imaginary physical velocity is introduced.

## 3. Sharp observable heat-stock obstruction at an activated bank

Set rho=lambda, take K0=L lambda with L sufficiently large compared to bank and selector constants, and choose M sufficiently large relative to L so all h_i lie above 2K0. At the start t0 of the compensated window T(t0) has the original bank symbol. For the label r=1,n=e2 it is uniformly positive on the cap near q and excludes the cap near -q; the only output pair sums in its support are those near +q. The inverse heat multiplier is positive there and >=1. Apply the same Fourier sign argument as (4) directly to this bank label. Integrating over 0<=sigma<=1/(nu lambda²) gives

    S_heat(t0,h_N) >= c gamma² nu lambda N,                    (5)

since int_0^(1/(nu lambda²)) exp(-C nu K_i² sigma)d sigma>=c/(nu K_i²) for every i. This lower bound uses the actual heat-only stock, not an energy majorant. It is compatible with and sharp in shell count for (1): only O(N) LP indices meet the packets and b<=C gamma. With lambda chosen dyadic of order M^(2N), (2) has order O(1+N) at fixed gamma and E bound, so the logarithmic scale growth is attained up to constants. One may also fix an arbitrary positive gamma and choose the fixed multiplicative scale factor in lambda sufficiently large to keep E within a desired fixed upper bound.

Add the usual real solenoidal scale-lambda low packet of L5-58 with initial observed amplitude A0=nu R lambda for fixed sufficiently large R. Its support is within a fixed multiple of lambda and its energy is O(nu² R²/lambda); H removes it, and h_N is preserved. High packets miss the bank as individual velocities. Activation and the strict-high margins from (3) ensure c lambda<=Lambda(t0)<=C lambda, independently of N, with K0 above the required selector comparison constant. The complete initial field is real Schwartz, finite energy with a uniform upper energy bound, and admits a local classical unforced solution for each finite N. All shells above a fixed multiple of lambda have a strict margin initially, and strong high Sobolev continuity preserves this on some positive interval (no uniform lifetime asserted).

Consequently at actual activated strictly subthreshold initial data

    S_heat(t0,h_N)/A0 >= c gamma² N/R -> infinity.             (6)

The stock is the hypothetical heat future of the actual initial tail, not the force integral along the full nonlinear solution. This distinction is essential: nonlinear cross-scale interactions could subsequently change the coherence. Unlike L5-58's invisible reservoir, all the counted pairs here reach the observer coherently.

## 4. Internal second Picard term and the nonlinear quadratic bound

To test contraction of the auxiliary autonomous high-pass evolution itself, use the same construction with rho=4K0=4L lambda, choosing lambda of dyadic order M^(2N) and retaining the activated low packet at lambda. All h_i are above 2K0. The target cap near rho e2 now lies entirely in H=1, rather than the low observed bank. The quadratic Duhamel coefficient of the auxiliary flow at time s_*=(nu rho²)^(-1) is

    Z_2(s_*)=-int_0^(s_*) exp(nu(s_*-s) Delta)
                         H P div(w(s) tensor w(s)) ds.

After L_q, the output heat factor is real positive and at least exp(-C) for all 0<=s<=s_* on the cap. The sign proof (4) therefore gives ||L_q Z_2(s_*)||inf>=c gamma² nu rho N. The multiplier L_q has uniformly bounded L1 kernel norm under rescaling, and its support meets only finitely many LP shells of frequency comparable to rho. Consequently for the critical shell norm

    B(f)=sup_p lambda_p^(-1)||Delta_p f||inf

one has ||L_q f||inf<=C rho B(f), by inserting the LP partition and the finite support count. Thus

    B(h_N)<=C gamma nu,    B(Z_2(s_*))>=c gamma² nu N.        (7)

This excludes a cutoff- and scale-uniform estimate of the second Picard coefficient of the form sup_s B(Z_2(s))<=C B(h)^2/nu, even with finite-energy high-supported data of uniformly bounded energy and strict-high amplitudes. It does not assert nonlinear norm inflation of Phi, as the higher-order terms have not been bounded at s_*. It does exclude a standard bilinear fixed-point contraction in a solution norm uniformly controlled by B(h) and uniformly controlling sup_s B(z(s)), with constants independent of scales and without other input resources.

There is also a direct implication for the actual L5-61 nonlinear future stock on its established collective small ball. For any fixed finite h_N of Section 3, take the initial high field alpha h_N with alpha>0 tending to zero. For sufficiently small alpha this belongs to the collective X^-1 ball of L5-61. Let z_alpha=Phi(alpha h_N), w=exp(nu sigma Delta)h_N. Its weighted mild norm satisfies

    Y(z_alpha)<=C alpha X^-1(h_N),
    Y(z_alpha-alpha w)<= C alpha² X^-1(h_N)^2/nu,

by the L5-61 bilinear Duhamel estimate. The weighted output norm difference between the nonlinear profile and alpha² times the heat profile, integrated in sigma, is therefore <=C lambda alpha³ X^-1(h_N)^3/nu², by weighted L2 X^0 Cauchy-Schwarz exactly as in L5-61. The reverse triangle inequality for the bank norm yields

    lim_(alpha downarrow 0) alpha^(-2) S_NL(t0,alpha h_N)
        = S_heat(t0,h_N).                                    (8)

This limit is for each fixed N; no uniform remainder in N is used. If there were a universal estimate S_NL(t0,h)<=C lambda B(h)^2/nu, with C independent of observation scale and shell count (even restricted to the established collective small ball and bounded-energy strict-high activated data), apply it to alpha h_N and divide by alpha². The low activating packet is unchanged; high shell margins only improve. Let alpha tend to zero first. Equations (5),(8) contradict the proposed estimate as N increases. Thus the quadratic response of the convergent nonlinear stock itself cannot be uniformly majorized by the largest critical shell amplitude squared. This is not a lower bound of order N for S_NL at fixed gamma, nor a refutation of a bound C c0² with a fixed allowance independent of the actual amplitude of the tail: (8) alone does not refute such a nonhomogeneous bound. Nor is a nonperturbative geometry-based norm ruled out.

## 5. Frontier

The collective issue is now observable and not merely a defect of Fourier L1 summation. Many well-separated strict-high pairs can deliver aligned quadratic stress into one and the same bank, or generate a large quadratic internal Picard coefficient. Their integrated heat contributions have a square-sum cost; the log upper bound with finite energy is attained in scale order. The positive nonlinear future stock incorporates all orders on the collective ball, but its quadratic sensitivity already excludes a uniform bound homogeneous of degree two in the maximum shell amplitude. A successful next estimate must use actual dynamics, relative timing, signed cancellation, spatial localization or an interaction-sensitive cumulative resource, rather than deducing independent contributions from shell separation. In particular test whether the actual nonlinear future modifies the coherent quadratic accumulation before the successive viscous intervals expend it, and whether any such modification can be paid by A2/Leray densities. This requires actual nonlinear estimates, not a claim of norm inflation from a Picard term. Complementary transport/replenishment, changing-bank stock conservation and episode packing remain open. No general Leray nonlinear future theorem, no A2 closure, no certification; L5 active, L3/L4 closed, MATHCERT interface-only, independent blind cohort untouched.

Disposition:
OBSERVABLE_HEAT_STOCK_SQUARE_SUM_AND_SHARP_COHERENT_LOG_ACCUMULATION__INTERNAL_SECOND_PICARD_THRESHOLD_NORM_OBSTRUCTION__NONLINEAR_STOCK_QUADRATIC_MAX_SHELL_BOUND_FALSE__NONPERTURBATIVE_SELECTED_BUDGET_OPEN.
