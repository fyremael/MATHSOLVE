# NS-CI-R014-A2-L5-58 — Conservative cross-scale flux and the price of stock normalization

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-57 merge 665c88965c7148126b0a306935a311ee21dec667, blob 0926d82083e3ae06f186a9359594ceb47abcca85. Integration base f49ea2a00c469d0c62c69fbe593c87f97cea09e4. Actual unforced whole-space Leray-Hopf equation. Establish an exact conservative fixed-frequency-cut ledger, represent the L5-57 weighted stock and its complementary source by this ledger, and identify the critical cost of unrestricted cross-bank normalization. Give actual smooth initial data showing that a single activated bank's positive global stock can be arbitrarily large even when its remote pair force and signed resolvent stock are exactly zero. This is a majorant obstruction, not a counterexample to A2, a transfer bound using local stock, or repeated regeneration. No certification.

## 1. One signed flux, opposite entries in neighboring bands

Use unitary Fourier normalization, P_{<=k} the orthogonal Fourier projection onto |xi|<=k (k>0), u_{<=k}=P_{<=k}u, and

    e(k,t)=(1/2)||u_{<=k}||2^2,
    d(k,t)=nu||grad u_{<=k}||2^2,
    Pi(k,t)=-integral (u tensor u):grad u_{<=k} dx.

The tensor convention is (a tensor b)_ij=a_i b_j, gradient partial_j of component i. Pi is signed outward flux from the low ball, not an absolute transfer. The exact weak equation implies at all endpoints a,b in a compact time interval

    e(k,b)-e(k,a)+integral_a^b d(k,t)dt=-integral_a^b Pi(k,t)dt.       (1)

Indeed the compact-frequency projected equation is AC in L2: the Laplacian is bounded on the ball, and the projected derivative of the L1 tensor maps to L2 with finite norm at fixed k (the bounded compact Fourier symbol is in L2). The projection of the weak equation is obtained by smooth Fourier approximations, or distributional Fourier transformation and time integration; the approximate projected source converges in L2 by dominated convergence on the bounded ball, and endpoints are those of the weakly continuous L2 representative. Testing by the projected field is legitimate. Orthogonality and solenoidality remove pressure and the extra projection on the source. No Lp multiplier assertion about a sharp ball for p other than 2 is used.

At a.e. time u is in H1. Split u=u_{<=k}+u_{>k}. Solenoidality and integration by parts give

    Pi(k)= <u_{<=k}, (u dot grad)u_{>k}>
          =-<u_{>k}, (u dot grad)u_{<=k}>.                        (2)

The term with both transported and tested low field vanishes, by div u=0. These products are integrable: u_{<=k} and its gradient are bounded by Fourier Cauchy-Schwarz, all fields are L2, and the a.e. H1 gradients justify the integration by parts (use spatial cutoff then limit). The identity may also be expressed entirely using the last product, which is defined at every time. For a solenoidal bounded coarse advector v and h=u-v, each advector's contribution with the *full* transported velocity u has the same antisymmetry, by div v=div h=0. A spatially constant advector has zero flux across any cut, by Fourier orthogonality and skewness of its derivative. This separates uniform transport from actual interband transfer; it is not an estimate of coarse strain.

For fixed radii 0<k_0<...<k_N, define the disjoint band energy e_i=e(k_i)-e(k_{i-1}), and d_i analogously. Subtraction of (1) yields

    e_i(b)-e_i(a)+integral d_i
          =integral [Pi(k_{i-1})-Pi(k_i)].                         (3)

A positive outward flux through k_i is a debit in band i and an equal credit in band i+1. Every internal boundary cancels upon summation. A nonlocal triad can cross several nested boundaries; the intermediate bands record equal in/out flux, not additional net energy production. This is an identity for a finite fixed partition, not a finite bound on the sum of absolute fluxes. Do not infer full energy equality by sending k_N to infinity: a Leray defect at the terminal limit has not been excluded. No Q derivative, no assertion of bounded selector variation.

## 2. The weighted stock is a priced boundary flux

Let m(k) be a nonnegative, real C1 radial spectral weight, zero for k<=k_* with k_*>0, tending to zero at infinity, and

    integral_0^infty |m'(k)|(1+k^(1/2)) dk < infinity.             (4)

Define e_m=(1/2)int m(|xi|)|uhat|^2 dxi and d_m=nu int |xi|^2 m(|xi|)|uhat|^2 dxi. Then

    e_m=-integral_0^infty m'(k)e(k) dk,
    d_m=-integral_0^infty m'(k)d(k) dk,

by m(r)=-int_r^infty m'(k)dk and Fubini. This holds at every energy endpoint and a.e. time for d_m. Multiplying (1) by -m'(k) and integrating gives

    e_m(b)-e_m(a)+integral_a^b d_m dt
        =integral_a^b integral_0^infty m'(k)Pi(k,t) dk dt.        (5)

All flux exchanges here are absolutely integrable, not a formal integration of a signed divergent series. Set E=sup||u||2, g=||grad u||2. At a.e. time

    |Pi(k)| <= ||u||4^2 ||grad u_{<=k}||2
       <= C E^(1/2) g^(3/2) min(k E,g)
       <= C E g^2 k^(1/2).

The second inequality uses interpolation/Sobolev on R^3; the third uses min(x,y)<=sqrt(x y). The bound is integrable in time by Leray, and in k by (4). The endpoint and dissipation exchanges follow from |e(k)|<=E^2/2 and d(k)<=nu g^2, with |m'| integrable. Dependence on k is measurable by the Fourier projections (indeed strong L2 continuity at each k). Thus (5) is an exact AC weighted energy identity. No full energy equality or prior critical integrability is needed.

For the L5-57 fixed high pass H_{K0} with symbol H(r/K0)=1-S(r/K0), H=0 below 1 and H=1 above 2, and 1/4<s<1, take

    m_{s,K0}(r)=H(r/K0)^2 r^(-2s).

Condition (4) holds: on the compact transition interval the derivative is bounded, and beyond 2K0, |m'|=2s r^(-2s-1); the half-power moment is finite precisely for s>1/4 in this tail estimate. The exponent range includes s=1/2 from L5-57. Then e_m=E_s and d_m=D_s of L5-57. The stock pricing is not a constant conversion of units: m' can be positive in the transition region and is negative beyond it. A positive outward flux can credit a stock at one boundary and debit it at another according to the actual spectral weight.

More precisely, keep the L5-57 algebraic split h=H_{K0}u, v=(1-H_{K0})u and define

    Pi_h(k)=-integral (h tensor h):grad u_{<=k} dx,
    Pi_J(k)=-integral (v tensor v+v tensor h+h tensor v):grad u_{<=k} dx.

Then Pi=Pi_h+Pi_J, and the same absolute integrability estimate holds for both by uniform L4 boundedness of the smooth high/low multipliers. Fubini in the test (or truncate k and pass using the same estimates) gives

    T_s(t)=integral m'_{s,K0}(k) Pi_h(k,t) dk,
    I_s(t)=integral m'_{s,K0}(k) Pi_J(k,t) dk,

where T_s,I_s are exactly L5-57's self-transfer and complementary input, since H_{K0}|D|^(-2s)h=m_{s,K0}(D)u. To justify test interchange at a.e. H1 time, grad P_{<=k}u has L2 norm <=g, and int|m'| finite; its Bochner integral against -m' equals grad m(D)u by Fourier multiplication. This proves the equality for each tensor in L2 at a.e. time. Importantly Pi_h and Pi_J individually need not be antisymmetric transfers between the two physical cutoff regions: the transported and tested fields in this split differ, and H is not orthogonal. Equation (2) is for the full velocity, or for a fixed solenoidal advector transporting the full velocity. One must not identify the signed I_s with an absolute debit from v alone or with a bound on the mixed pair renewal W_J.

For a finite family of weighted stocks with nonnegative fixed coefficients c_i, summing (5) uses a single flux function Pi with combined price M'(k)=sum c_i m_i'(k). In a piecewise constant weight on a finite fixed partition, the same formula reads sum_i w_i[Pi(k_{i-1})-Pi(k_i)]: the coefficient at interior k_i is w_{i+1}-w_i. Thus the flux may be recorded once at each boundary, with a difference of weights, not as two independent nonnegative credits. Equal weights cancel exactly; differing prices leave a signed defect. Neither the sign of Pi nor a uniform bound for this defect is implied by antisymmetry.

## 3. Unrestricted normalized stocks recover critical energy

The bank-scaled L5-57 positive stock is P_s=lambda^4 E_s/(nu K0^alpha), alpha=2(1-s). Its normalization by an observed starting amplitude A0=nu lambda R is essential for counting fixed relative losses. To test a common cross-bank ledger, fix s in (1/4,1), L sufficiently large (the remote factor), R>0, and compare the reference family of all dyadic observed scales lambda_q=2^q>=lambda_min>=4, with K0,q=L lambda_q and common normalization R. The associated positive spectral weights are exactly

    w_q(r)= lambda_q^3/(nu^2 R (L lambda_q)^alpha)
                      H(r/(L lambda_q))^2 r^(-2s).

This is a test of the proposed aggregate majorant, not an assertion that all these banks are activated or simultaneously eligible for L5-57 absorption. A2 and strict-high interval selection have not been used to choose this family. For r>=2 L lambda_min, let W(r)=sum_q w_q(r). Since H vanishes for r<=L lambda_q, only lambda_q<r/L contribute. Since H<=1 and 3-alpha=1+2s>0, geometric summation gives

    W(r) <= C_s r/(nu^2 R L^3).

For the lower bound, choose the largest dyadic lambda_q<=r/(2L), so r/(4L)<lambda_q<=r/(2L). Then H=1 and this one term gives

    W(r) >= c_s r/(nu^2 R L^3).

Both bounds are uniform in r. For r below 2 L lambda_min the weight is bounded, and zero below L lambda_min. By Tonelli the unrestricted sum of normalized stocks is therefore equivalent, on the high-frequency region, to the critical homogeneous H^(1/2) energy times 1/(nu^2 R L^3), and the sum of normalized viscous expenditures is equivalent there to nu times the H^(3/2) squared norm with the same factor:

    sum_q P_s,q/A0,q = (1/2)int W(r)|uhat|^2 dxi,
    sum_q L_s,q/A0,q = nu int r^2 W(r)|uhat|^2 dxi.             (6)

In finite terminal truncations these identities are exact, with uniform upper bounds and lower comparisons up to the corresponding range (r<=2 L lambda_last, r>=2 L lambda_min); monotone convergence yields (6) in the extended nonnegative sense. Do not pass the flux identity (5) to the infinite family without proving convergence: W grows as r and no longer satisfies the decaying-weight hypothesis. The critical stock is not bounded uniformly by L2 energy; the critical expenditure is not bounded uniformly by the Leray gradient energy. Nor does A2 by itself provide these quantities through this calculation. Indeed H^(1/2) bounded in time and H^(3/2) in L2_t would already imply the desired L4_t L6_x via interpolation and Sobolev, so invoking those bounds would be circular for this route.

For normalizations R_q uniformly between two fixed positive constants, the same comparison holds with constants depending on them. A varying remote factor or a truly sparse selected family can change the weight; no impossibility claim for such a selection. However, merely imposing a small scale-independent multiplicity on the fixed relative-cutoff family does not turn its stock into kinetic energy. For any attenuation weights beta_q>=0, if sum beta_q w_q is to be bounded by a fixed multiple of an L2 energy weight for all high frequencies, testing at r=2L lambda_q (where H=1) forces beta_q lambda_q<=C (with constants depending on nu,R,L). Thus simply attenuating each large-scale-index credit to obtain a uniform L2 majorant necessarily loses a scale-independent credit. This is an algebraic constraint on that particular family, not a theorem about all possible ledgers.

## 4. A selected-bank separator: global stock without an observable pair

The previous calculation sums a reference family, so it does not by itself rule out selection using actual activation. Here is a stronger single-bank obstruction to paying the L5-57 positive global majorant with ordinary kinetic energy, even at an actual activated bank whose high tail is strictly subthreshold.

Fix nu>0 and R sufficiently large for L5-53 activation. Fix a real divergence-free Schwartz field f with compact Fourier support in a fixed annulus inside the scale-one bank and positive bank maximum a0 (e.g. project a smooth even Fourier bump near opposite unit wavevectors onto a transverse direction; positivity follows from cap averaging). For dyadic lambda tending to infinity let

    u_low(x)=(nu R/a0) lambda f(lambda x).

Its Fourier support is in a fixed multiple of lambda and the scale-lambda initial bank maximum is exactly nu R lambda. Fix L large enough for the remote support condition and the strict-high condition below, K0=L lambda. Choose a real nonzero Schwartz scalar b with smooth even compact Fourier support in |xi|<=1, and e=e_2. Let

    K_h=4 L lambda,
    z_lambda=P[e b(x) cos(K_h x_1)],
    u_lambda(0)=u_low+z_lambda.

For large lambda the high wave has support in the two radius-one caps centered at +/-K_h e_1; the Leray projection there is smooth and differs from the identity on e by O(K_h^-1). Consequently ||z_lambda||inf and its Fourier L1 norm are uniformly bounded, and ||z_lambda||2^2 tends to ||b||2^2/2>0 (Plancherel on the disjoint caps, with the transverse projection converging uniformly). The full initial field is solenoidal Schwartz, finite energy, with ||u_lambda(0)||2^2=O(1) since the low component's squared norm is O(lambda^-1) and the supports are disjoint. Local classical existence produces actual unforced solutions from these data.

The high wave is outside the observed bank, so A0=nu R lambda exactly. Every LP shell meeting the high wave has frequency comparable to K_h, and its block supremum is bounded independently of lambda. It is strictly below its own threshold c0 nu lambda_p for large lambda. All other shells above a fixed multiple of lambda are zero. Activation yields c lambda<=Lambda(0)<=C lambda, with constants independent of L once L is sufficiently large. Choose L above the fixed LP comparison constant times this upper-bound constant, so K0>=C_LP max(lambda,Lambda(0)); also choose it large enough that the high pass is zero on u_low. The fixed H_{K0} is one on z_lambda. Thus h(0)=z_lambda, all its shells are strict-high, and

    P_s(0)/A0 = lambda^3 E_s(0)/(nu^2 R K0^alpha)
              >= c_{s,L,b} lambda/(nu^2 R) -> infinity.         (7)

Indeed E_s(0) is comparable to K_h^(-2s)||z_lambda||2^2 and alpha+2s=2. For each fixed lambda the smooth local solution also has an interval of positive length on which the initial upper selector bound (up to fixed constants) persists: strong H^m continuity with m>5/2 gives uniform sup control of LP perturbations, and all shells above C lambda initially have a strict threshold margin (at least a fixed fraction of their thresholds). No uniform interval length is asserted or used.

But at the initial time every product of two h shells has Fourier support in the union of the radius-two balls centered at 0 and +/-2K_h e_1. None intersects the observed bank lambda/4<|xi|<4lambda for large lambda. Projection and the divided-symbol heat resolvent do not enlarge support. It follows exactly, at every bank label and position,

    F_h(0)=0,   B_h(0)=0,

and in fact every individual contributing pair force and signed stock is zero. The large positive majorant is charging an energetically substantial but spectrally invisible reservoir. This is not a large actual destructive stress construction, nor an integrated-time obstruction with a half-crossing. It isolates a different flaw from L5-55: the global L2 majorant can diverge relative to a genuinely activated observation even when there is no pair expenditure to account for. The example is valid at any fixed positive c0; no threshold calibration needed for this obstruction.

## 5. Frontier

We now have exact conservative boundary transfer in physical energy units, an exact decaying-weight pricing formula for the L5-57 self and complementary source, and a proof that unrestricted positive stock normalization recovers a critical, not energy-level, quantity. The activated-bank separator shows the issue is not only counting infinitely many banks: the global majorant itself can register stock invisible to the observer. Thus a successful next ledger must be observation-sensitive, detecting the part of pair correlation able to reach the bank, not merely total high-tail energy. Its positive resource must survive localization/transport, retain a uniform strict-high absorption mechanism or another valid bound, and admit shared transfer across selected banks with fixed endpoints and no double spending. Candidates include low-output projected tensor or localized pair-density majorants, but positivity, source bounds and possible cancellation defects must be proved, not assumed. Complementary W_J and near-active force, endpoint s=1 of L5-57, threshold calibration, fixed-tail selection and packing remain open. No A2 closure, independent certification or reopening of L3/L4; L5 active, MATHCERT interface-only, blind cohort untouched.

Candidate disposition:
CONSERVATIVE_FIXED_CUT_FLUX_AND_EXACT_WEIGHTED_COMPLEMENTARY_PRICING__UNRESTRICTED_NORMALIZED_STOCK_IS_CRITICAL_ENERGY__ACTIVATED_BANK_GLOBAL_STOCK_CAN_DIVERGE_WITH_ZERO_OBSERVED_PAIR__OBSERVATION_SENSITIVE_POSITIVE_LEDGER_OPEN.
