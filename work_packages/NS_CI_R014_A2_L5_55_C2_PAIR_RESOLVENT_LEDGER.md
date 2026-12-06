# NS-CI-R014-A2-L5-55 — Pair resolvent ledger and actual short-time initial-stock obstruction

## Scope

Tracker MATHSOLVE#59. Protected predecessor L5-54 merge 54db123490ee9be0899cde17f33349848a38a118, blob cf8444a53550a811bd76640981855ec7b74b8e9e. Integration base c274b31dda508e2fec22cf5ff5b62804e9af9219. L5-53 optimized heat-compensated complex annular bank and L5-51 Wiener stability are used. The first result is an exact finite-pair normal form on the actual Leray-Hopf equation, separating endpoints from nonlinear regeneration. The second extends the L5-54 initial snapshot to an actual viscous-time nonlinear evolution and excludes a universal *homogeneous* integrated common-budget bound (no initial-stock term). It is not a counterexample to a bound with initial stock, nor a proof of infinitely repeated regeneration, nor an A2 closure. No certification.

## 1. The heat-resolvent of a remote interacting pair

Fix an L5-53 observation bank T(t)=T_(r,n)(t,D) on a window J=[t0,t0+1/(nu lambda^2)], with fixed output label (r,n) in the bank. Write the actual shell equation

    partial_t u_p = nu Delta u_p + N_p,
    N_p=-Delta_p P div(u tensor u).

The output force for an ordered pair is F_pj(t)= -T(t) P div(u_p tensor u_j). Consider comparable shell frequencies lambda_p,lambda_j~K with K>=C lambda, where C is a sufficiently large fixed constant depending on the LP support. The projected output frequency k+l has magnitude at most 4 lambda. On the input/output supports,

    omega(k,l)=nu (|k|^2+|l|^2-|k+l|^2)
              =-2 nu k dot l >= c nu K^2.

The nonzero divisor arises from compensating the output's heat evolution and retaining the two input heat evolutions. Define the bilinear map, for inputs a,b in the respective shell supports,

    B_pj(t;a,b) =
        - integral_0^infinity T(t) exp(-nu s Delta) P div
                  [(exp(nu s Delta)a) tensor (exp(nu s Delta)b)] ds.

Here the inverse heat is only the compactly supported combined output multiplier, never an inverse heat operator on unrestricted data. The map's Fourier symbol is exactly the projected pair-force symbol divided by omega wherever the inputs contribute to the output. This follows by integrating exp(-s omega) on that support. All definitions are for fixed physical shell labels; no selector differentiation is allowed.

Uniform norm estimate:

    ||B_pj(t;a,b)||_infty <= C lambda/(nu K^2) ||a||_infty ||b||_infty.

To justify this including a spatially nonlocal pressure projection, insert smooth annular cutoffs identically one on each input shell. The heat multiplier with cutoff has L1 kernel norm bounded by C (1+nu s K^2)^m exp(-c nu s K^2) for a fixed finite m, using scaled frequency derivatives and integration by parts. The output combined multiplier T(t) exp(-nu s Delta) P div has L1 kernel norm bounded by C lambda (1+nu s lambda^2)^m exp(16 nu s lambda^2). The fixed-bank heat factor exp(nu(t-t0)|k+l|^2) and its rescaled derivatives are uniformly bounded over J. Taking K/lambda sufficiently large, the product of these bounds integrates in s to C lambda/(nu K^2). No pointwise positivity of the projected kernels is assumed. The estimate is uniform in all bank labels.

## 2. Exact normal-form ledger on the actual equation

Let B_pj(t)=B_pj(t;u_p(t),u_j(t)). Differentiating using the shell equations and the output multiplier's time derivative gives

    partial_t B_pj = -F_pj + R_pj,
    R_pj=B_pj(t;N_p,u_j)+B_pj(t;u_p,N_j).

Indeed the sum of the three linear time derivatives in Fourier space is multiplication by -omega, which cancels the divisor. The two remaining terms are exactly the nonlinear regeneration of the pair. Thus at any fixed spatial position and fixed output label,

    integral_a^b F_pj dt = B_pj(a)-B_pj(b)+integral_a^b R_pj dt.

This is a vector-valued signed identity; the two endpoint values cannot be replaced by an unsigned decay estimate if cancellation matters. When the pair evolves only by the heat equation, R_pj vanishes and the entire time integral is its endpoint difference. The normal form is not a claim that the physical pair evolves by heat alone.

Weak justification: for each fixed shell p, u_p is bounded in L2 and its projected nonlinear source is bounded in L2 over compact intervals, by the fixed-frequency convolution kernel from L1 to L2 and the energy bound on u tensor u. The shell's Laplacian is bounded in L2 on its support. The time-integrated weak equation therefore gives an absolutely continuous L2-valued shell representative, with endpoints from weak L2 continuity; differentiation is justified by the Bochner integral. Bernstein on the fixed support upgrades the same time regularity to L-infinity and the needed smooth spatial derivatives. The bounded bilinear map and its time derivative on fixed shell supports obey the product rule. Equivalently one may first use smooth time approximations and then the bounded bilinear maps. All identities hold on the weak equation, with no assumption of smooth continuation. The argument concerns a finite set of pairs, not an unjustified infinite differentiated sum.

For a fixed finite set Sigma of such ordered pairs, let B_Sigma, F_Sigma, R_Sigma denote the sums. With Z=T(t,D)u, the corrected response is

    Z_corr=Z+B_Sigma,
    partial_t Z_corr=F_rest+R_Sigma,
    F_rest=-T P div(u tensor u)-F_Sigma.

This transfers the rapid linear pair forcing into a bounded endpoint correction. To use it with the optimized bank, take supremum over spatial points and bank labels. For A=||Z||_bank and A_corr=||Z_corr||_bank, |A-A_corr|<=||B_Sigma||_bank. The norm derivative is bounded by the norm of its derivative, or one may use the integrated identity directly. Hence on any subinterval [a,b],

    A(a)-A(b)
      <= ||B_Sigma(a)||_bank+||B_Sigma(b)||_bank
         + integral_a^b ||F_rest+R_Sigma||_bank dt.

This avoids differentiating any moving maximizer. The stronger vector identity holds for fixed labels, but integrating the signed radial contribution at changing maximizers does not directly telescope B_Sigma. The corrected envelope estimate is a valid alternative, not that false telescoping assertion. Nor do we automatically inherit L5-53's far-low cancellation for the *uncorrected* bank at corrected maximizing labels.

## 3. What each ledger entry costs

For pairs that are strict-high at the endpoints, with a fixed normalized episode overshoot R=A(t0)/(nu lambda), the endpoint bound gives

    ||B_pj||_bank/A(t0) <= C c0^2/R.

There is no factor of K/lambda remaining. A finite comparable-pair block of J_s distinct shell indices has endpoint credit <=C c0^2 J_s/R, since each shell has only a bounded number of comparable partners. It is not bounded independently of the number of occupied shells by this calculation. One may also apply an L1 tensor bound with the output L-infinity kernel and obtain ||B_pj||_bank<=C lambda^4/(nu K^2)||u_p||_2||u_j||_2 by the same heat integration in L2 for the inputs; this gives an additional energy-dependent bound, not a proof of uniform summability over selected entries.

For regeneration during an interval on which both shells remain strict-high, the exact source terms satisfy

    ||R_pj||_bank/A(t0)
       <= C c0/(nu R K) (||N_p||_infty+||N_j||_infty).

This is a cubic transfer observable, weighted by the pair's heat time. The units and nu powers follow from the B bound and A(t0)=nu lambda R. Unlike the pointwise stress of L5-54, this measures *renewal* of the inputs rather than their existing product. But the N_p include advective transport and pressure-projected interactions; their absolute norms are not proved integrable with this weighting from A2 and Leray. A sign-sensitive or transport-invariant refinement is still needed. If a fixed pair is included only while both shells are strict-high, the exact identity applies on each interval of such inclusion; every new entry/exit incurs an endpoint term. No finite bound on the variation of Q is assumed. For arbitrary measurable selector sets one cannot simply integrate the identity against their indicator and omit the boundary variation. A fixed remote set on a certified interval avoids that issue.

The normal form therefore gives a finite conditional transfer ledger, not a closed common physical budget. To close a selected episode count by this route, one would have to control the combined endpoint stock, the regeneration term, and the remaining near-active force under the actual selector/episode packing.

## 4. The L5-54 snapshot persists for a high-frequency viscous time

Here we prove that a homogeneous estimate on the integrated destructive strict-high stress by the same three common densities as L5-54 fails even on actual smooth solution intervals. This does not exclude a bound with endpoint stock. Take nu=1, the fixed b,e,f0,a0 and R from L5-54 (the positive a0 is the scale-one initial bank maximum of f0). Fix gamma>0 sufficiently small depending on the LP partition and c0. Let lambda grow dyadically, K_h=lambda^(5/4), eps=lambda/K_h=lambda^(-1/4). Use high-frequency variables

    y=K_h x, s=K_h^2 t, u(t,x)=K_h U(s,y).

The L5-54 data become

    U(0,y)=gamma w_eps(y)+(R/a0) eps f0(eps y),
    w_eps=P[e b(eps y) cos(y_1)].

The high reference W(s)=gamma exp(s Delta) w_eps has Fourier support in balls of radius (3/2)eps about +/-e_1. Let ||.||_W denote the Fourier L1 norm in the L5-51 convention. Uniformly for 0<=s<=1,

    ||W||_W<=C gamma,
    ||W-gamma exp(-s) e b(eps y) cos(y_1)||_W<=C gamma eps,
    ||P[(W dot grad)W]||_W<=C gamma^2 eps.

The second bound uses the O(eps) error in both the Leray projection on the caps and the heat multiplier relative to exp(-s). For the third, L5-51's signed-cap geometry and solenoidality give |What(k) dot l|<=3 eps |What(k)| for both choices of signs. No higher derivatives of the actual solution or small physical energy imply these estimates; they follow from the specific heat reference.

Set z=U-W. The mild equation of L5-51 and the heat derivative estimate yield, while ||z||_W<=gamma,

    ||z(s)||_W <= C_R eps+C gamma^2 eps
      + C gamma integral_0^s (s-r)^(-1/2)||z(r)||_W dr.

Take gamma small enough that the convolution coefficient times integral_0^1 r^-1/2 dr is at most 1/2. Taking the supremum gives ||z||_W<=C_R' eps, with gamma bounded by a fixed constant. For eps sufficiently small this strictly closes the bootstrap. Local H^m existence and the Sobolev continuation estimate in L5-51, using bounded supremum, supply a smooth finite-energy solution on the whole s in [0,1]. No uniform H^m bound in eps is asserted. All generated nonlinear modes are included in z, not assumed to have cap support.

Consequently the physical error has Fourier L1 at most C_R' lambda throughout this interval. On every physical shell of frequency above C_R'' lambda not meeting the high reference caps, its block supremum is <=C C_R' lambda and lies below c0 lambda_p by choosing C_R'' large enough. Shells meeting the high reference have lambda_p~K_h, with reference amplitude <=C gamma K_h and error <=C_R' lambda; choose gamma small and then eps small to keep the total strictly below threshold there as well. This proves the **actual** selector upper bound Lambda(t)<=C_R'' lambda over the entire interval, and every block of the high reference lies above Q(t). The partial LP sum defining U^+ has a uniformly bounded Fourier symbol (fixed finite overlap). Thus in high variables the strict-high velocity is W+z^+, with ||z^+||_W<=C_R eps regardless of changes in Q. No stability of Q itself is needed.

## 5. Uniform inward force on the optimized response

In high variables the L5-53 bank observes scale eps, with heat factor exp(s|k|^2), support eps/4<|k|<4 eps. It is exactly the physical bank under scaling, with the response divided by K_h; denote this response by Z_e and its supremum by A_e. At s=0 it is

    Z_e(0,y,r,n)=(R/a0) eps (T_1(0,D)f0)(eps y,r,n),
    A_e(0)=R eps.

The symbol of the differentiated projected bank has magnitude <=C eps uniformly in s<=1. Since ||U||_W<=C gamma+C_R eps, for eps small enough

    ||partial_s Z_e||_bank<=C eps gamma^2,
    ||Z_e(s)-Z_e(0)||_bank<=C eps gamma^2.

In particular A_e(s)>=R eps/2 and <=2R eps for fixed sufficiently large R and sufficiently small gamma. This also ensures the lower selector bound Lambda>=c lambda if R is chosen large enough in the activation estimate. At any maximizing (y,r,n) at time s, set q=Z_e(s)/|Z_e(s)|. Then

    Re(qbar dot Z_e(0,y,r,n))
       >= A_e(s)-C eps gamma^2 >= (R-2C gamma^2) eps,

so Re(qbar dot (T_1(0,D)f0)(eps y,r,n))>=a0/2. This lower bound holds even when the maximizing labels or position change.

By the cap approximation and the product estimate in Fourier L1, the projected output from W tensor W is

    -T_eps(s) P div(W tensor W)
       = -gamma^2 exp(-2s) eps (T_1(0,D)f0)(eps y)
         + O_W(gamma^2 eps^2)

in supremum uniformly in all bank parameters (the displayed O_W denotes a supremum error controlled by the Fourier L1 estimate). The main product has slow part b(eps y)^2 e tensor e/2 and fast part near +/-2 e_1, outside the bank. The projection and heat approximation error in the product is O(gamma^2 eps), and the output derivative supplies a further eps. Replacing the compensated output multiplier by its initial value on the slow part incurs O(gamma^2 eps^3) since its support is O(eps). This calculation is the time-dependent L5-54 signed mechanism. The products involving z^+ add at most C_R eps^2 by the same output derivative bound and the uniform Fourier L1 norm estimates. Hence at EVERY maximizing observation throughout 0<=s<=1, for sufficiently small eps,

    -Re(qbar dot F_++^e) >= c gamma^2 eps,
    -Re(qbar dot F_++^e)/A_e >= c gamma^2/R.

Here F_++^e is the actual strict-high pair force in high variables. The constants may depend on the fixed profile and filter; the smallness threshold for eps may depend on R,gamma. Exactly the same force bound for the full stress holds because U=W+z with the same small remainder; in particular the total radial derivative is negative on this short interval. The envelope does not halve, as shown by its uniform response difference. The high-wave stress thus has a real nonzero integrated negative radial effect, not just a large instantaneous derivative.

Restoring physical variables, the ratio of force to amplitude gains K_h^2 while the time element loses K_h^2. On I_lambda=[0,K_h^-2] we have

    integral_I -Re(qbar dot F_++)/A dt >= c gamma^2/R > 0.

The choice of maximizing labels can be measurable as in L5-53, or the bound holds for every such choice. The bank may be defined on a full output-viscous window using a Leray-Hopf extension beyond the smooth interval (standard existence and weak-strong uniqueness); no later property is needed. The assertion is only on I_lambda.

## 6. The common costs on this actual interval vanish

The selector upper bound proves integral_I Lambda^2 dt<=C_R lambda^2/K_h^2=C_R eps^2 ->0. The smooth energy identity and L5-54 initial-energy estimate yield

    integral_I D dt <= (1/2)||u(0)||_2^2
          <= C_R lambda^(-1)+C gamma^2 lambda^(-1/2) ->0.

By Cauchy-Schwarz, integral_I Lambda sqrt(D) dt ->0 as well. These are actual costs on actual smooth solution intervals, with fixed R and gamma, uniformly bounded initial energies and no changing viscosity. The positive lower bound for integrated destructive relative strict-high force therefore refutes a universal estimate of that integral by a constant times the sum of the three common costs on arbitrary such intervals (even constants depending on fixed R, c0 and a uniform upper energy bound). This is stronger than the initial snapshot but is still NOT a counterexample to A2: it concerns separate solutions and short subintervals, not infinitely many losses or full half-crossing episodes along one solution. It does not exclude an estimate with an initial-stock term, endpoint correction, or a constant depending on stronger data. Indeed the signed effect here is supplied by initial high-wave stock; no need for repeated regeneration has been demonstrated.

## 7. Frontier

The normal form identifies a precise renewal observable and endpoint stock. The actual evolution separator shows that initial stock cannot be charged entirely to the integrated A2 and Leray densities on its own short observation interval. The crucial remaining question is whether a stock carried forward between selected episodes, together with weighted nonlinear renewal *modulo transport*, admits a globally finite budget. In particular, control of repeated entries under changing Q, the endpoint stock of all relevant scales, and near-active interactions cannot be replaced by summing independent initial credits each time. A promising next task is to commute the pair resolvent with coarse advection and isolate genuine strain/triadic regeneration, then test the residual against the common budgets; or construct a precise obstruction. No packing theorem, no A2 closure, no certification. L5 active, L3/L4 closed, MATHCERT interface-only; independent blind cohort untouched.

Candidate disposition:
HEAT_PAIR_RESOLVENT_EXACT_ENDPOINT_RENEWAL_LEDGER__ACTUAL_SHORT_TIME_INITIAL_STOCK_EXCLUDES_HOMOGENEOUS_INTEGRATED_COMMON_BUDGET__TRANSPORT_REDUCED_RENEWAL_AND_STOCK_PACKING_OPEN.
