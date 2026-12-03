# YM-D003-MRS-R002-R2P1-C4 — marked response and two-boundary induction

Status: RESEARCH_CANDIDATE__CONDITIONAL_REDUCTION__C4_OPEN

Protected Solve base: 9ad3589226c09069f3005e495797df4d64bf366d.
Source authorities: Forge 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45.
Parent: C3 completion at fc9ff6e7c346910295e6ee5594fb901b0d77b87f.
Scope: fixed admissible IR regulator, finite UV depth, pure SU(2), MRS route only.

## Missing derivative

C3-B controls momentum derivatives using spatial moments, not counterterm derivatives. The one-activity example $F_\rho(b)=\varepsilon\sin(\rho b)$ maps the interval of radius epsilon into itself, with uniformly bounded amplitude, but its derivative at zero is epsilon times rho. Hence uniform ordinary summability does not imply uniform contraction. This is an abstract logical counterexample, not an MRS activity or a disproof of MRS.

## Marked insertion lemma

On a convex interval I suppose each activity is a finite product of differentiable factors, or an integral of such products dominated by a parameter-independent integrable envelope. Include normalization and subtraction factors. Let M_G be the product (or integrated product) of nonnegative factor envelopes. Assume each differentiated factor is bounded by D times its corresponding envelope, uniformly in depth, and the number of eligible factors is at most K n_G, where n_G is the rooted size charge. By the product rule and integration,

$$
|\partial_b a_G(b)|\le DK n_G M_G.
$$

If for some eta > 0

$$
\sup_{\rho,\Delta}\sum_{G\ni\Delta}e^{\eta n_G}M_G\le A_\eta,
$$

then

$$
\sup_{\rho,\Delta,b}\sum_{G\ni\Delta}|\partial_b a_G(b)|
\le DK A_\eta/(e\eta).
$$

Proof: the maximum of x exp(-eta x) for x >= 0 is 1/(e eta). The mean value theorem and dominated convergence justify termwise differentiation. No division by an actual activity is used. A bounded linear mass projection introduces its operator norm in the same topology. Contraction requires the resulting constant to be strictly below one and an invariant interval; the exponential reserve alone proves neither.

For a differentiable invertible finite-cutoff quadratic operator Q, differentiation of Q Q^{-1}=1 yields

$$
\partial_b Q^{-1}=-Q^{-1}(\partial_b Q)Q^{-1}.
$$

The marked propagator identity is exact. A uniform sliced norm bound for the two propagators and mass insertion, including scale weights, is additional work. All background, determinant, gauge-restoring and forest dependencies must also be differentiated unless proved independent. Exclude the explicit tunable counterterm contribution from F as required by MT1. Do not double-count it.

## Mixed-boundary induction: sufficient abstract theorem

Index scales in the direction in which the mass direction is relevant. Consider dimensionless mass m_j and a marginal vector z_j, 0 <= j <= N, with m_N=0 and z_0=z_*:

$$
m_{j+1}=a_jm_j+u_j(m_j,z_j),\qquad
z_{j+1}=z_j+v_j(m_j,z_j).
$$

Assume path-independent a_j >= a0 > 1. The orientation, boundary, mass normalization and actual flows are to be derived from MRS, not assumed. On rectangles |m_j| <= M and ||z_j-z_*|| <= Z, take M,Z positive; let U_j,V_j bound the magnitudes of u_j,v_j. Put

$$
W_{jk}=\prod_{l=j}^k a_l^{-1}\quad(j\le k<N).
$$

The equivalent path fixed point is

$$
(Tm)_j=-\sum_{k=j}^{N-1}W_{jk}u_k(m_k,z_k),\qquad
(Tz)_j=z_*+\sum_{k=0}^{j-1}v_k(m_k,z_k).
$$

Subtract adjacent weighted sums and prefix sums to recover the recurrences. Empty sums give the boundaries. Suppose uniformly in N,

$$
\sup_j\sum_{k=j}^{N-1}W_{jk}U_k\le M,\qquad
\sum_{k=0}^{N-1}V_k\le Z.
$$

For nonnegative componentwise Lipschitz constants on the rectangles, put

$$
q_m=\sup_j\sum_{k=j}^{N-1}W_{jk}(L^u_{m,k}+Z L^u_{z,k}/M),
$$

$$
q_z=\sum_{k=0}^{N-1}(M L^v_{m,k}/Z+L^v_{z,k}).
$$

If max(q_m,q_z) <= q < 1 independently of N, the path map is a uniform contraction in the normalized max norm

$$
\|(m,z)\|_*=\max_j\max(|m_j|/M,\|z_j\|/Z).
$$

Proof: the amplitude estimates give invariance on the closed product rectangle, which is complete for a finite-dimensional marginal vector. Subtract two path images and apply the componentwise Lipschitz estimates; the normalized row bounds are exactly q_m and q_z. Banach yields a unique path in this domain for each N with the same domain and contraction rate. This does not establish convergence as N increases or identify the dimensionful bare coefficient of MRS III.1.

The inverse relevant evolution has a geometric sum at most 1/(a0-1); uniform small increments can suffice for that direction. Marginal increments lack that geometric gain. Constant drift v_j=epsilon yields z_N=z_*+N epsilon. Bounded increments alone do not control marginal trajectories. One needs summability, an invariant flow, cancellation or a different source-proved evolution. The prefix-sum criterion is sufficient, not necessary.

## C4 residual and continuation

- C4-MARK: derive a differentiated rooted activity bound for one mass mark, including all counterterm forests and background-dependent factors. Prove insertion multiplicity relative to the existing size charge.
- C4-FLOW: derive the actual coupled recursion, dimensionless normalization and boundary, and a uniform invariant domain for marginal coefficients. Do not assume summable marginal beta functions; use the actual MRS running coupling and normalization.
- C4-BRIDGE: prove the strict response bound on the MT1 interval or the alternative nondegeneracy theorem, and map back to b_rho. C5 still addresses full Section VI compatibility.

First derive the single marked sliced propagator bound from the admitted finite-cutoff kernel and mass-insertion normalization; compare its spatial and anisotropic decay with C2/C3 envelopes. If a scale power or stability reserve is lost, exhibit the loss and use the appropriate weighted recursion rather than assuming uniform D. Then inspect all remaining marked factors.

The lemmas are conditional abstract research candidates. C0-C3 are not asserted to supply their hypotheses. Full Taylor projector concordance and the stated majorant reserve remain prerequisites. No global Schwinger convergence, limiting Slavnov identity, IR removal, OS reconstruction, gap, or cross-route Balaban input is used or claimed. C4 and C5 remain open.
