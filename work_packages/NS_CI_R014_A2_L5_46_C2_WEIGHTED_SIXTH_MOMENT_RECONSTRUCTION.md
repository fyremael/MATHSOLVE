# NS-CI-R014-A2-L5-46 — Weighted sixth-moment damping and positive-measure reconstruction

## Scope and inputs

Tracker: MATHSOLVE#59. Protected predecessor: L5-45, merge b9e41f38a438fd3e039cf55fb59d7cd1ae0d1bc8. Integration base d2238ff8204ba6d84172299ce6b3a451ec52a15b. Inputs: L5-44 critical density balance, L5-45 moment separator, and the L5-35 limiting frame and physical reconstruction contract as reproduced in the protected compression-ledger handoff. This is a conditional internal research result, not independent blind Assignment A and not MATHCERT. A2 remains open.

## 1. Exact higher-moment evolution

Let xi=H/J, rho=J R, R=|A|^2, alpha=(partial_Y v) o chi, g=(partial_Y G) o chi. The protected equations give xi_s=g-alpha xi and rho_s=(alpha-2 xi^2)rho. For k>=1,

    (rho xi^(2k))_s = -(2k-1) alpha rho xi^(2k)
                      + 2k rho xi^(2k-1) g - 2 rho xi^(2k+2).

Write Q_j=integral rho |xi|^j dZ for j=0,2,4,6; Q_0=M0 and D_j=integral_0^S Q_j ds. On smooth finite-moment frames with differentiation and integration justified, k=2 yields

    (rho xi^4)_s = -3 alpha rho xi^4 + 4 rho xi^3 g - 2 rho xi^6.

For a=alpha_- and y=xi^2>=0, the maximum over y>=0 of 3 a y^2 - y^3/2 is 16 a^3 (attained at y=4a). Also 4 |xi|^3 |g| <= |xi|^6/2 + 8 |g|^2 by the square identity. Consequently

    (rho xi^4)_s + rho xi^6 <= rho (16 alpha_-^3 + 8 |g|^2).

With H(0)=0, integration gives

    Q4(S)+D6 <= K := integral_0^S integral rho (16 alpha_-^3+8 |g|^2) dZ ds.

These estimates are intrinsic to the extracted direction and phase fields. They do not assume uniform all-label strain, nor use inverse amplitude. The weighted cubic compression and squared phase-source budgets are NEW sufficient hypotheses, not derived from A2/Leray. In particular this estimate does not control the signed source or expansion in the L5-44 ledger by existing scalar budgets.

## 2. D4-plus-sixth-moment reconstruction (positive-measure times)

For a family of selected limiting packets on a fixed critical time interval [0,S], S>0, suppose uniformly:

    M0(s)<=M,  M>0;
    D4>=d>0;
    D6<=K<infinity, K>0.

No lower bound on M0 is needed for the absolute (unnormalized) annular mass estimate below. A normalized physical reconstruction requiring additional mass bounds retains those hypotheses. All statements are on a common measure space for time and labels per packet, with nonnegative rho. By spacetime Cauchy-Schwarz,

    D4^2 <= D2 D6,   so D2 >= L := d^2/K > 0.

By spacetime Holder,

    D4 <= (MS)^(1/3) K^(2/3) =: B.

Pointwise Q2^2 <= M0 Q4 <= M Q4, hence integral Q2^2 <= MB.

Define m=L/(4S), T=16 M B^2/L^2 and
    E={s: Q2(s)>=m and Q4(s)<=T}.

The integral of Q2 on {Q2<m} is <=L/4. The measure of {Q4>T} is <=B/T; its Q2 integral is <=sqrt(MB)*sqrt(B/T)=L/4. Thus integral_E Q2>=L/2, and another Cauchy-Schwarz yields

    |E| >= eta := L^2/(4 M B)>0.

This is uniform for the selected family. It does not require that E contain an interval.

## 3. Finite-h annulus and physical interface

Assume the existing limiting-to-physical scaled Fourier moment transfer holds for M0,Q2,Q4 at almost every time of each selected packet, with common constants above. For each s in E where transfer holds, for sufficiently small h the finite-h moments obey M0_h<=2M, Q2_h>=m/2, Q4_h<=2T. For a family with varying limiting packet the transfer must hold uniformly in measure on its E sets (pointwise convergence for a single fixed limit is enough by dominated convergence of bad-set indicators). This uniformity is an explicit extra requirement, not implied by separate fixed-limit convergence.

Choose a^2=m/(16M), b^2=16T/m. The low and high contributions to Q2_h outside a<=|hn|<=b are bounded by a^2 M0_h<=m/8 and Q4_h/b^2<=m/8 respectively. Therefore

    sum_{a<=|hn|<=b} |c_n^(h)(s)|^2 >= m/(4 b^2).

The cutoffs are fixed and ordered: nonempty E implies m^2<=MT. For a single fixed limit the measure of successful times is at least eta/2 for sufficiently small h; for varying limits this follows under the stated uniform-in-measure transfer. No sixth Fourier moment transfer is invoked: Q6 is only a limiting-frame auxiliary moment.

If the protected LP threshold reconstruction applies pointwise on this measurable time set with uniform constants, Lambda >= c N/h there, and dt=h^2/(nu N^2) ds then gives integral Lambda^2 dt >= c^2 eta/(2 nu). If reconstruction is available only for an entire interval, an additional time-persistence theorem (or an extension to measurable time sets) remains necessary. No such extension or packet-selection theorem is asserted here.

## 4. What the dynamics do and do not supply

Section 1 gives an explicit sufficient mechanism for the sixth-moment bound used in Section 2. If the selected frames have a uniform upper mass bound and the weighted budget K is uniformly finite, positive D4 cannot escape exclusively into vanishing mass at arbitrarily high scaled frequency. The L5-45 separator has D6 tending to infinity at fixed D4, so it violates exactly this added budget. The proof is not a realization of that separator by NSE.

A uniform upper M0 follows conditionally from a uniform upper J and initial label mass, since R_s<=0; it is not an unconditional whole-space NSE bound. Neither the weighted cubic strain nor weighted squared phase-gradient source is known to be controlled by A2/Leray. The compression ledger also does not force D4>=d if the other channels absorb compression. No first-order frame transfer under unbounded derivatives, selector disjointness/packing, or U2/U3/U4 estimate is proved.

## 5. Disposition and next research

Candidate disposition:
D4_PLUS_WEIGHTED_SIXTH_MOMENT_BUDGET_YIELDS_POSITIVE_MEASURE_CRITICAL_BAND__SELECTED_NSE_SOURCE_STRAIN_AND_TRANSFER_OPEN.

Next: derive or separate the uniform packet-weighted budget integral rho(alpha_-^3+|g|^2) from actual selected unforced NSE; audit the LP measurable-time reconstruction contract and the required uniform-in-measure transfer. Keep expansion and signed-source escape channels live. A2 remains unproved, L5 active, L3/L4 closed, MATHCERT interface-only. No external certification or novelty claim. Existing blind dispatches #424/#425 untouched.
