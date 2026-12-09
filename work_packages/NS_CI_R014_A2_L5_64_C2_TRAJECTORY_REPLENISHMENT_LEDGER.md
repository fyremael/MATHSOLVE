# NS-CI-R014-A2-L5-64 — Trajectory-conditioned observation stock and the cost of replenishment

## Scope

Tracker MATHSOLVE#59; protected predecessor L5-63 merge b79bc605e312c0680eb3c9971839aae66e40b8d3, proof blob 4b3e343277c0365fb43e4f0bc38a152fd6b41ae8; integration base fd0370d0f84f1afb1fc51dab2fe72d844a9ee5b3. Work within one actual evolving solution, not another initial-data separator. Establish (i) an exact transport-conditioned observable stock and a two-sided complementary-source accounting inequality on arbitrary compact classical intervals, without collective smallness; (ii) an exponentially discounted physical energy-input bound for late destructive episodes, with no repeated credit for the same injected energy on disjoint episodes of a fixed bank and cut. The second estimate extends at almost-every-time endpoints to Leray-Hopf solutions. The first stock is retrospective/conditional on the actual advecting trajectory through a fixed horizon, not a state-only predictive functional. Reorganization of already present energy is distinct from acquisition of new energy. No A2 closure or certification.

## 1. Keep the actual transporting velocity

Fix one compensated L5-53 observation bank T(t) at frequency lambda, on its original parabolic window, and a compact subinterval [a,B] of that window. Let u be an actual classical finite-energy unforced whole-space solution on this interval, with uniformly bounded sufficiently high Sobolev norms. Fix K>=C_LP lambda, and let P=P_{<=K}, Q=1-P be sharp orthogonal Fourier projections to the low ball and its complement. Write l=Pu, h=Qu, and use mathbb P for the solenoidal projector. This is deliberately a sharp cut, unlike the smooth high passes in L5-57--63. We use only its L2/Sobolev boundedness and orthogonality; no sharp-ball Lp multiplier theorem is assumed. If K is sufficiently greater than Lambda(t) on the interval, the tail is strict-high in the smooth LP sense only insofar as the original u shells meeting the cut are subthreshold. We do NOT assert a uniform L-infinity shell bound for Qu from a sharp-ball L-infinity multiplier estimate. The results here do not require any strict-high smallness, nor does their validity imply that the sharp and smooth observation forces coincide.

The exact tail equation is

    h_t=nu Delta h-Q mathbb P[(u dot grad)h]+J,
    J=-Q mathbb P[(u dot grad)l].                            (1)

Use the actual u as a prescribed solenoidal advector in the linear homogeneous part of (1); denote its evolution operator on the real solenoidal high-supported L2 space by U(t,s), for a<=s<=t<=B. The high support and solenoidality are invariant. For smooth data, testing the homogeneous equation by z gives

    (1/2)d||z||2²/dt+nu||grad z||2²=0,

since Q and mathbb P are self-adjoint and the test belongs to both ranges, and <z,(u dot grad)z>=0 by divergence freedom. Spatial integration by parts is justified by bounded u and L2,H1 regularity, using spatial cutoffs. The high spectral gap gives

    ||U(t,s)f||2 <= exp[-nu K²(t-s)] ||f||2.                (2)

For clarity, existence and the energy estimate for the linear propagator can be constructed first on H^m data by the heat mild equation in the high subspace: the convection is Q mathbb P div(z tensor u), and the heat derivative kernel multiplier is bounded by C(nu(t-s))^-1/2 on L2. Bounded u gives a local contraction in continuous L2 on sufficiently short segments, with linear difference estimate. Bounded sufficiently high Sobolev norms of u similarly give smooth solutions for smooth data by the Sobolev product estimate, continuing over the compact interval by a finite partition (or by the differentiated energy estimate). The energy bound passes by density to arbitrary high-supported L2 initial data; uniqueness and the semigroup composition law U(t,r)U(r,s)=U(t,s) follow from the mild equation. Inhomogeneous variation of constants follows by time integration of that equation or approximation by smooth sources, with strong continuity. In particular J is continuous in L2 under the stated classical regularity, and the actual tail satisfies

    h(t)=U(t,a)h(a)+int_a^t U(t,s)J(s)ds.                    (3)

This is exact even for large collective Fourier norms. The use of the actual u is essential: U is not the nonlinear autonomous flow of the tail alone and is not a propagator calculable from h(a) alone. Holding u fixed when transporting a different field is a conditional linear operation, not the unforced Navier-Stokes solution from that different initial field.

## 2. An observable account with a fixed future horizon

Use the bilinear observation

    O_t(f,g)=-T(t) mathbb P div(f tensor g),  F_h(t)=O_t(h(t),h(t)),

where (f tensor g)_ij=f_i g_j and div contracts the second index. The compensated compact output symbol has derivative kernel supremum at most C lambda^4 uniformly in t and bank labels on the original window. Thus O_t maps L2 x L2 into the bank space X continuously, with

    ||O_t(f,g)||_X <= C lambda^4 ||f||2 ||g||2.             (4)

This uses the L1 tensor bound and the output kernel, not sharp-cut boundedness outside L2. The bank norm is the supremum over positions and original labels. Keep the horizon B fixed for every intermediate time. Define

    S_B(t)=int_t^B ||O_r(U(r,t)h(t),U(r,t)h(t))||_X dr,
    R_B(s)=int_s^B || O_r(U(r,s)J(s),U(r,s)h(s))
                      +O_r(U(r,s)h(s),U(r,s)J(s)) ||_X dr.

Both are nonnegative, with

    S_B(t) <= C lambda^4/(2nu K²) ||h(t)||2²,
    R_B(s) <= C lambda^4/(nu K²) ||h(s)||2 ||J(s)||2.        (5)

They are finite and measurable by strong continuity, (2),(4); integrals include only actual bank times, so there is no inverse-heat growth beyond the original observation window. This stock tests the transported correlations of the present tail against all remaining observations on the *fixed actual advecting path*. It may see future interference not currently visible. It is neither the heat-only stock nor the state-only small-data nonlinear future stock of L5-61. Its upper bound by global energy is not a scale-uniform normalized allowance.

There is a useful exact pair-source identity with no derivative of U required. For any fixed observation time r and s in [a,r], the composition law and (3) give

    U(r,s)h(s)=U(r,a)h(a)+int_a^s U(r,v)J(v)dv.

This is an absolutely continuous L2 function of s with derivative U(r,s)J(s). Apply the bilinear product rule to O_r of this function with itself. For a<=c<=min(d,r) we have

    O_r(U(r,c)h(c),U(r,c)h(c))
      -O_r(U(r,a)h(a),U(r,a)h(a))
       = int_a^c [O_r(U(r,s)J(s),U(r,s)h(s))
                  +O_r(U(r,s)h(s),U(r,s)J(s))]ds.           (6)

The product is a continuous bilinear map to X, so the equality holds by the ordinary integrated AC product rule; no diagonal trace of an arbitrary two-particle L2 tensor is assumed.

For any a<=c<=d<=B, compare the actual force at r in [c,d] to the homogeneous propagation from h(c), using (6) with initial time c and final integration endpoint r. For r in [d,B], compare the stock integrand issued from h(d) to that issued from h(c), now with endpoint d. The reverse triangle inequality in X bounds the absolute discrepancy of the norms by the integrated source norm in (6). Adding both intervals and exchanging the nonnegative integrals (finite by (5)) proves the two-sided estimate

    | S_B(d)+int_c^d ||F_h(r)||_X dr-S_B(c) |
        <= int_c^d R_B(s)ds.                                (7)

In particular any increase in the conditioned stock plus the observable force spent over an interval must be paid by the observable complementary-source account. When J vanishes on [c,d], (7) is an equality with zero discrepancy, even if the actual transporting u has very large nonlinear effects. There is no separate pure self-renewal allowance in this account, because all reorganization by that prescribed actual advector is already included in the inherited stock. Summing over consecutive intervals telescopes the *same* S_B; summing the source budgets over disjoint intervals counts each source time only once, with its price fixed by the common future horizon. Changing the advector, cut, horizon or bank would change the functional and invalidate automatic telescoping.

For a quantitative example of the obligation, if S_B(c)<=delta A_ref, S_B(d)>=r_0 A_ref and int_c^d ||F_h||>=theta A_ref, then

    int_c^d R_B(s)ds >= (r_0+theta-delta) A_ref             (8)

whenever the right side is positive. By (5), this also requires

    int_c^d ||h(s)||2 ||J(s)||2 ds
       >= (nu K²/(C lambda^4))(r_0+theta-delta) A_ref.

This is a necessary input cost for recharging the conditioned reservoir, with a specified fixed horizon. It is not a bound on signed physical energy flux: a source orthogonal to h can change the correlations without adding kinetic energy. Nor does (8) show that a stock defined solely by present observable force cannot increase with J=0. The initial S_B already contains any later observable interference produced by internal reorganization through the actual u. This retrospective conditioning is a real limitation, not a causal closure of A2.

## 3. A physical memory-loss estimate, independent of the conditional stock

The signed actual cross-cut outward energy flux of L5-58 is

    Pi(K,t)=-int (u tensor u):grad l dx
           =-<h,(u dot grad)l>=<h,J>.

For a classical solution testing (1) with h yields the exact physical balance

    (1/2)y'(t)+nu||grad h||2²=Pi(K,t),  y(t)=||h(t)||2².

Let kappa=2nu K² and Pi_+=max(Pi,0). Dropping negative flux and using the spectral gap,

    y'(t)+kappa y(t)<=2Pi_+(K,t).

The integrating factor gives the physical memory bound

    y(t)<= exp[-kappa(t-a)] y(a)
             +2 int_a^t exp[-kappa(t-s)] Pi_+(K,s)ds.       (9)

This is meaningful even when the phases of the high field change drastically: without positive energy acquisition, its entire residual energy decays exponentially, and hence so does every quadratic observed force under (4). It does not say that every episode of phase reorganization must add energy.

For Leray-Hopf u on the original finite bank window, the low ball satisfies the exact low energy balance of L5-58 by its bounded-frequency projected weak equation. Subtract that equality from the strong full energy inequality at its admissible start times. Orthogonality of both the energies and the gradients gives

    y(t)-y(s)+2nu int_s^t ||grad h||2² <= 2 int_s^t Pi(K,r)dr

at almost every start s (and at the initial energy time), for almost every terminal t. Pi is time-integrable at fixed cut: with E=sup||u||2, g=||grad u||2, the L5-58 estimate is |Pi(K)|<=||u||4² min(KE,g)<=C E K^(1/2)g². All terms are locally integrable. The integral inequality implies y'+kappa y<=2Pi_+ in distributions, for example by multiplying the inequality at s,s+delta by nonnegative compactly supported time tests, integrating s and dividing by delta before taking delta to zero. The integrating-factor distribution then has a nonincreasing representative after subtracting its absolutely continuous source primitive; (9) follows at Lebesgue endpoints a,t. This suffices for all subsequent integrated estimates. No claim of an energy equality for the full weak solution or of uniqueness of its transport propagator is made. The conditional stock (7) was proved only in the classical regime, but (9) and the next result use the actual weak energy inequality alone.

## 4. The same acquired energy cannot be counted again on disjoint windows

For an observation subinterval I=[c,d] contained in [a,B], define its exact discount weight

    W_I(s)= kappa int_{I intersect [s,B]} exp[-kappa(t-s)]dt,
              a<=s<=B.

This vanishes for s>=d. For earlier s it is nonnegative and bounded by exp[-kappa(c-s)_+], where (c-s)_+=max(c-s,0). In particular W_I(a)=exp[-kappa(c-a)](1-exp[-kappa(d-c)]). For pairwise disjoint interiors I_j in the same fixed horizon,

    sum_j W_{I_j}(s)<=kappa int_s^B exp[-kappa(t-s)]dt<=1      (10)

for every s, including the starting time. This is an exact geometric accounting identity for arbitrarily many windows; the same positive injection cannot earn a new full credit at every restart.

Using (4),(9), integrating in t over I and applying Tonelli to the nonnegative memory kernel gives

    int_I ||F_h(t)||_X dt <= (C lambda^4/kappa)
           [ y(a) W_I(a)+2 int_a^B W_I(s) Pi_+(K,s)ds ].     (11)

It holds on the actual classical interval and also for the Leray-Hopf setting at the stated start times. If an episode has destructive pure sharp-tail force integral at least theta A_ref (a half-crossing charged to this force, after subtracting other sources, would imply this), then its norm integral has the same lower bound. Here A_ref=nu lambda R is a fixed reference amplitude, theta>0. Equation (11) implies the necessary energy-input estimate

    2 int_a^B W_I(s) Pi_+(K,s)ds
      >= theta A_ref kappa/(C lambda^4)-y(a)W_I(a).          (12)

Once the discounted old energy term is less than half the right-hand demand, the episode must receive strictly positive new energy through this fixed cut, measured with the discount weight. A sufficient washout time is c-a >= kappa^-1 log_+(2 C lambda^4 y(a)/(theta A_ref kappa)). This statement is about exhaustion of the inherited *energy allowance*, not merely S_heat or the currently visible pair. Energy-neutral phase reconstruction from a still-large high reservoir is not excluded by (12).

For a finite or countable family of disjoint windows with the same bank, cut and reference units, (10),(11) imply

    sum_j int_{I_j} ||F_h||_X dt
          <= (C lambda^4/kappa)[y(a)+2 int_a^B Pi_+(K,s)ds].

More precisely each window retains the necessary local discounted cost (12) with the same discount weights. If n windows each have relative destructive demand >=theta A_ref, then

    n theta A_ref kappa/(C lambda^4)
        <= y(a)+2 int_a^B Pi_+(K,s)ds.                       (13)

There is no replenishment by resetting an initial allowance at intermediate times. This is a quantitative necessary resource within a single trajectory. The absolute value and positive-part budgets need not be equalities: back-transfer and cancellations may consume less than these allowances. The assertion does not require any episode-selection mechanism and does not imply that every full-bank half-crossing is attributable to the sharp remote tail.

## 5. What the cost does and does not establish

The energy cost scale after washout is A_ref kappa/lambda^4, of order nu² R K²/lambda³. With K=L lambda at fixed relative remote factor L it is of order nu² R L²/lambda, tending to zero as lambda increases. Thus (12) is not a scale-independent lower charge for one crossing, and (13) is not a common bound across arbitrarily increasing bank frequencies or migrating cuts. The positive energy flux estimate |Pi(K)|<=C E K^(1/2)||grad u||2² is only a fixed-cut integrability estimate. No uniform normalized estimate of R_B or Pi_+ by A2/Leray densities has been derived. The requirement of sufficiently remote K relative to Lambda is not implied on whole selected intervals by A2; no time-dependent sharp cut was differentiated.

The results identify two different replenishment obligations. After the *conditional* observable stock has been depleted, (7),(8) require complementary observable input to recover it or expend further force, while all reorganizations along the fixed actual advector are already priced into the old stock. After enough *physical memory loss* through the spectral gap, (11),(12) force acquisition of positive energy across the fixed boundary for later substantial interference. The latter claim is causal in the physical energy variables and remains valid for weak solutions. The former is an exact retrospective conditional account, not a causal construction of the autonomous future of the high field. Neither proves that new destructive phase relationships must be accompanied by positive energy transfer before the energy reservoir is exhausted.

The next target is consequently narrower: estimate the cost of changing correlations of the remaining reservoir, independently of its total energy and without conditioning its initial price on the entire actual future velocity. Seek a transport comparison or local correlation metric that charges such reorganization to a scale-normalized resource, with the physical memory kernel controlling old contributions and no reset at selected-bank boundaries. It is not appropriate to manufacture more independent initial-data counterexamples for this tranche. A2 and global selected packing remain open; no independent certification. L5 active; L3/L4 closed; MATHCERT interface-only; blind cohort untouched.

Disposition:
ACTUAL_TRAJECTORY_CONDITIONED_OBSERVABLE_LEDGER_NO_COLLECTIVE_SMALLNESS__EXACT_FIXED_CUT_EXPONENTIAL_ENERGY_MEMORY_AND_DISCOUNTED_REPLENISHMENT_NECESSITY__NO_DUPLICATE_FIXED_BANK_CREDIT__CAUSAL_CORRELATION_REORGANIZATION_AND_SCALE_UNIFORM_BUDGET_OPEN.
