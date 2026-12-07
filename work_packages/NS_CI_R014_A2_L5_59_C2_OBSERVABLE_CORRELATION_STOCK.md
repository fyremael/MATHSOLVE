# NS-CI-R014-A2-L5-59 — Positive observable heat-stock and the invisible triad obstruction

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-58 merge de375853131a7b9c4b23294f15159b7ace9f8fde, blob 81469cdfe5d77bed5856faf5bcd53be91d7b41f7; integration base a5953272346edcc4bcfb1b97ea51f3a0e6ec4ce1. Actual whole-space unforced Leray-Hopf dynamics. Construct a nonnegative stock of observable pair interference, with an exact linear depletion law and weak nonlinear budget. Prove by smooth activated initial data that this stock alone cannot absorb its pure strict-high nonlinear renewal: initially invisible pairs may acquire visibility through a cubic interaction. No A2 closure, no repeated-loss trajectory, no certification.

## 1. Heat-future observation stock

Use the compensated L5-53 annular bank T(t) at frequency lambda on its parabolic window J, and the fixed smooth high pass H=1-S_K0 of L5-57 with h=Hu, v=u-h. Take K0>=C lambda, sufficiently large that 2K0^2>16 lambda^2. All cutoffs fixed. For a heat-time variable sigma>=0 define the vector-valued bank response

    G(t,sigma)=-T(t) exp(-nu sigma Delta) P div
                       [(exp(nu sigma Delta)h) tensor (exp(nu sigma Delta)h)].

The inverse heat acts only in the compact output multiplier. Let X=C0(R^3 x bank-label-space; C^3) with supremum norm (compact bank-label-space). Each response belongs to X by convolution of L1 tensors with smooth annular kernels. Write F_h(t)=G(t,0), B_h(t)=int_0^infinity G(t,sigma) d sigma and

    S_obs(t)=int_0^infinity ||G(t,sigma)||_X d sigma.

B_h is precisely the signed L5-57 remote-tail resolvent by Fourier support and the L2 sum convergence, or directly by the heat integral. In particular ||B_h||_X<=S_obs. This is a norm of the observed force profile, not a quadratic norm of h. It may vanish for nonzero h. It vanishes in L5-58's invisible-pair fixture because heat multipliers preserve the disjoint input/output supports. Uniform translations preserve the bank supremum and therefore S_obs.

For E=sup_J ||u||2, the high support and Plancherel give ||exp(nu sigma Delta)h||2<=E exp(-nu sigma K0^2). The compact output multiplier kernel has L-infinity bound <=C lambda^4 exp(16 nu sigma lambda^2), by integration of its bounded symbol over the output annulus, with fixed-bank time compensation bounded. Hence

    ||G(t,sigma)||_X <= C lambda^4 E^2 exp[-nu sigma(2K0^2-16lambda^2)],
    S_obs(t)<= C lambda^4 E^2/(nu K0^2).

Take K0 sufficiently large compared with lambda in what follows. This upper bound is not a uniform normalized stock across banks; the benefit is exact spectral sensitivity rather than a better energy-level estimate.

## 2. Exact depletion with nonlinear input

The high-pass equation is h_t=nu Delta h+N_h+J_h, where N_h=-H P div(h tensor h) and J_h=-H P div(v tensor v+v tensor h+h tensor v), as in L5-57. Put N=N_h+J_h. For sigma>0 define

    R(t,sigma)=-T(t) exp(-nu sigma Delta) P div[
        (exp(nu sigma Delta)N) tensor (exp(nu sigma Delta)h)
       +(exp(nu sigma Delta)h) tensor (exp(nu sigma Delta)N)].

Split R=R_self+R_comp by N=N_h+J_h. The compensated time derivative of T is -nu Delta T. For heat-evolving inputs, differentiation in actual time has the same effect as differentiation in auxiliary heat time. For actual h this gives

    (partial_t-partial_sigma) G=R.                              (1)

This is an X-valued identity for sigma>0. The weak justification is as follows. For each fixed positive sigma, exp(nu sigma Delta)h has an AC L2 representative on J: both the heat-smoothed Laplacian and the heat-smoothed projected L1 tensor source are bounded in L2 at fixed sigma by the energy bound and Fourier Cauchy-Schwarz. The integrated weak equation identifies its endpoints by weak L2 continuity. The same argument gives joint continuity in positive sigma locally and differentiability in sigma, using bounded heat multiplier derivatives. Products map L2 x L2 continuously to L1 and the output kernel maps L1 to X. On compact sigma intervals away from zero the t derivatives are bounded in X and sigma derivatives are continuous in sigma and measurable in t. Thus the product rule, including the output compensation, gives (1) with the actual sources. All estimates can first be proved on fixed compact sigma intervals, with limits taken afterwards.

The full source satisfies, at a.e. t, by Plancherel and the high support of H,

    ||exp(nu sigma Delta)N||2
       <= C (nu sigma)^(-1/2) exp(-nu sigma K0^2/2) ||u||4^2.

Indeed the projected derivative symbol has norm at most |xi| and the factor |xi| exp(-nu sigma |xi|^2/2) is bounded by C(nu sigma)^(-1/2); retain the other half of the heat factor for high support. The same bound holds separately for N_h,J_h using the uniform L4 boundedness of the smooth high and low passes. Consequently

    int_0^infinity ||R(t,sigma)||_X d sigma
        <= C lambda^4 E ||u||4^2/(nu K0),                       (2)

and the same bound with an adjusted constant holds for the sum of the two split norms. The sigma^-1/2 singularity is integrable at zero; the high exponentials dominate the output inverse heat for sufficiently large K0/lambda. The time integral is finite at fixed bank and tail because ||u||4^2<=C E^(1/2)||grad u||2^(3/2) is integrable on finite J under Leray. This is not a scale-uniform estimate.

For 0<epsilon<M, apply the norm inequality to (1) along characteristics of partial_t-partial_sigma (or the Lipschitz norm chain inequality in the two variables). More explicitly on compact positive sigma strips the scalar g=||G||_X is locally Lipschitz in both variables, using the bounded smoothed time derivative and sigma derivative; at almost every point its directional derivative along (1,-1) is <=||R||_X by the reverse triangle inequality and the integrated vector identity along that direction. This yields the distribution inequality (partial_t-partial_sigma)g<=||R||_X, including its continuous boundary traces. Integrate the rectangle [a,b] x [epsilon,M]:

    int_epsilon^M g(b,sigma)d sigma-int_epsilon^M g(a,sigma)d sigma
      +int_a^b g(t,epsilon)dt
        <= int_a^b g(t,M)dt+int_a^b int_epsilon^M ||R||_X d sigma dt.

The term at M vanishes by uniform exponential decay. At each fixed t, the heat semigroup is strongly continuous on h(t) in L2, the output multiplier converges in kernel supremum, and thus G(t,epsilon)->F_h(t) in X. Dominated convergence using the uniform energy majorant passes this boundary term and the endpoint stocks. Equation (2) passes the source. The resulting positive ledger is

    S_obs(b)+int_a^b ||F_h(t)||_X dt
       <= S_obs(a)+int_a^b int_0^infinity ||R(t,sigma)||_X d sigma dt. (3)

This holds at all endpoints of J. It directly controls the absolute observed pair force without summing independent shell majorants. Under pure heat evolution there is equality: G(b,sigma)=G(a,sigma+b-a), because of compensation and the semigroup law, so the stock decreases by the actual intervening force norm integral. There is no repeated initial allowance at adjacent intervals of the same fixed bank and tail; the scalar stocks telescope. The signed resolvent also follows by integrating (1) without the norm. No material commutator for this new aggregate norm is proved here; spatially uniform transport leaves the norm invariant, but deformation of the full profile under nonuniform advection needs its own estimate.

## 3. A cubic visibility obstruction

We show that (3)'s pure-tail renewal cannot generally be absorbed by a multiple of the instantaneous observed force, or by a multiple of the observed stock, merely from the strict-high threshold. The failure arises already at smooth initial data. It is not a claim about L5-57's larger energy majorant.

Fix lambda>=4, nu>0, sufficiently large R0 for activation, and let K0=L lambda with L a sufficiently large fixed number. Take K=4 K0 and q=lambda e3. In the following central-frequency calculation use the three high wavevectors and transverse polarizations

    k1=(K,0,0),       a1=(0,1,0),
    k2=(0,K,0),       a2=(0,0,1),
    k3=(-K,-K,lambda),a3=(1,-1,0).

All ki dot ai=0, and k1+k2+k3=q. The pair sums of the six signed carriers +/-ki are either zero or have magnitude at least c K (including identical signs of the same carrier). For K/lambda sufficiently large they miss the entire observation annulus [lambda/4,4lambda]. The only triple sums near q are permutations of the three positive carriers: cancellation of the horizontal components forces equal net signed counts of all three types, and three entries require all positive or all negative (giving q or -q respectively). All other triple sums have large horizontal component. 

For clarity compute the Fourier coefficient for ideal complex positive carriers of unit amplitude, with the real field also containing conjugate negative carriers. This is algebra of the symbol, not use of infinite-energy plane waves as a Leray solution. The coefficient of -P div(h tensor h) at ki+kj from the two orderings is -i n_ij, where

    n_ij=P_(ki+kj)[(ai dot kj) aj+(aj dot ki) ai].

At these pair sums H is one. The differentiated pair force at q due to this nonlinear source interacting with the remaining carrier ar is

    C_ij=-P_q[(n_ij dot q) ar+(ar dot q)n_ij].

The two factors of -i give the minus sign. The three distinct contributions are

    C_12=(-K lambda, K lambda,0),
    C_13=(K lambda,-2 K lambda^3/(K^2+lambda^2),0),
    C_23=(0,K lambda(K^2-lambda^2)/(K^2+lambda^2),0).

Thus

    C_12+C_13+C_23
      = [2K lambda(K^2-lambda^2)/(K^2+lambda^2)] e2 !=0.        (4)

This is a pressure-projected incompressible cubic coefficient, not a scalar interaction model. The calculation can be reproduced by multiplying P_k=I-kk^T/|k|^2; the two ordered terms at each stage are included exactly once.

Turn this symbol calculation into actual finite-energy data. Choose a nonnegative even C-infinity compact Fourier bump phi supported in a ball of radius delta, positive near zero. At each +/-ki insert a Fourier cap with vector amplitude gamma P_xi ai phi(xi∓ki), where gamma>0 is fixed sufficiently small. Sum all six caps to define the real solenoidal Schwartz field z. Choose delta sufficiently small compared with lambda, and then if necessary smaller so that the full e2 component of the symmetrized cubic symbol on the three positive caps and their output near q has the same positive real sign as (4), with a fixed positive lower bound. This follows from continuity of all the projected symbols on these neighborhoods, since pair and triple outputs here avoid zero and the high pass is one on the relevant pair sums. Fourier normalization contributes only positive constants; the convolution phi*phi*phi is positive near zero. Thus the e2 Fourier component of the pure nonlinear derivative of the observed pair force near q is nonzero before applying T. Choose the bank label with r=1, n=e3, which has positive symbol near q by the fixed radial plateau and angular cap of L5-53. After applying T(0) the derivative is still nonzero. Negative carrier triples near -q cannot cancel this Fourier component. Pair products of z itself remain outside the whole bank (choose 2delta<lambda/4 and K large). This proves exact zero of the initial observed force profile for every heat time, not an approximation from small cap width.

To ensure actual activation, add a low real divergence-free Schwartz packet with Fourier support in small caps near +/-lambda e1 and with scale-lambda initial bank maximum A0=nu R0 lambda. It is obtained from a fixed scale-one profile by spatial rescaling and amplitude normalization as in L5-58. Choose its caps sufficiently narrow so that neither is near q. With L sufficiently large the high pass removes the low packet, and all shells above a fixed multiple of lambda are initially zero except those meeting z. The latter have bounded block amplitudes proportional to gamma, which can be made strictly below half their viscous thresholds. Activation and support give c lambda<=Lambda(0)<=C lambda, and take L above the corresponding strict-high comparison constant. This fixes K0 so that h(0)=z and its entire support is strictly above Q. The smooth finite-energy actual initial field has a local classical unforced solution. By high Sobolev continuity the strict margins for all shells above C lambda persist on a sufficiently short positive interval (possibly dependent on the data), so the fixed tail stays strict-high there. No uniform lifespan or c0 calibration beyond positive threshold is needed for this separator; gamma may be arbitrarily small and nonzero.

At t=0, the complementary terms cannot cancel (4) near q. Indeed a triple consisting of one low carrier and two high carriers can reach a low output only when the high carriers are opposite of the same type; the resultant then lies near a low cap +/-lambda e1, not q. Two low and one high are remote, and all-low source is removed by H. Heat evolution and the explicit compensated multiplier time derivative do not generate support near q from the initial invisible pair. Shrink all cap widths to ensure these disjointness statements. Therefore the actual derivative of F_h at zero has nonzero Fourier component near q, entirely supplied there by the pure high source. The classical solution is differentiable in sufficiently high Sobolev norms at zero (smooth compact Fourier data), so F_h is differentiable in X there. In particular ||F_h(t)||_X>0 for all sufficiently small t>0. Since G(t,sigma) is continuous at sigma=0, S_obs(t)>0 on those times.

At t=0 the stock and force satisfy

    S_obs(0)=0,   ||F_h(0)||_X=0,
    int_0^infinity ||R_self(0,sigma)||_X d sigma >0.             (5)

The last fact follows from (4) at sigma=0 and continuity in sigma for the smooth data. The pure renewal source is continuous in t and sigma near zero in X for the classical solution. Thus its integrated norm stays bounded below on a short positive interval, while the instantaneous force and stock tend to zero as t decreases to zero (stock continuity follows by dominated convergence). This rules out any finite pointwise constant bounding pure renewal by the force norm alone or by the observable stock alone, even on actual strictly subthreshold intervals and at an activated bank. A homogeneous pure-renewal absorption inequality that claims (without any other source) the observable stock can never increase from zero is likewise impossible for pure self-interaction considered in isolation at this configuration. We do not infer failure of a stock-plus-hidden-resource bound, nor that the full complementary renewal integral vanishes: its other output frequencies may be nonzero.

## 4. Frontier

The positive heat-future stock resolves spectral invisibility and gives exact heat depletion with a finite actual nonlinear source at each fixed scale. The zero-stock cubic obstruction shows that an observer-visible pair is not a dynamically closed resource. High triads invisible at quadratic order can create such pairs, despite subthreshold amplitudes. This is a new limitation of a force-sensitive majorant, distinct from the global-energy overcount in L5-58. Next seek a positive account of the *potential for visibility to be generated*: e.g. a finite hierarchy of heat-weighted triad correlations, with a precise test of whether higher-order renewal forces an unbounded hierarchy or admits a uniform physical budget. Require transport compatibility and selected-bank normalization, retain initial hidden stock, mixed renewal and packing. No claim of arbitrary higher-order obstruction, no closure of A2, no certification. L5 active, L3/L4 closed, MATHCERT interface-only; independent blind cohort untouched.

Candidate disposition:
OBSERVABLE_HEAT_FUTURE_STOCK_EXACT_DEPLETION_AND_FIXED_SCALE_RENEWAL__ACTUAL_STRICT_HIGH_INVISIBLE_TRIAD_GENERATES_VISIBLE_PAIR__OBSERVABLE_PAIR_ONLY_ABSORPTION_FALSE__HIDDEN_CORRELATION_BUDGET_OPEN.
