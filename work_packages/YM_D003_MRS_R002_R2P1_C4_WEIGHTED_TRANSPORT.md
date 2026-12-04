# YM-D003-MRS-R002-R2P1-C4 — weighted coupled Jacobian transport

| Field | Result |
|---|---|
| Result status | Proved conditional finite-depth transport theorem with depth-uniform constants |
| Conditional on | Scalar relevant direction with uniform expansion, slowly varying positive coupling weights, weighted off-diagonal bounds, dominated marginal block; additional bounded marginal reference evolution for full mixed-boundary estimate |
| Strongest supported claim | Relative mass feedback is quadratically summable in the coupling weight, and the normalized terminal mass derivative remains bounded above and away from zero; bounded reference marginal transport survives this feedback. |
| Not claimed | Actual MRS coefficient bounds, invariant nonlinear trajectory, mass root existence without bracket, Section VI stability, continuum theory or physical gap |
| Support-route class | Exact finite verification supports native analytic theorem, conditional on stated bounds |
| Foundation | Classical finite-dimensional normed linear algebra, real analysis; constructive MRS source chart and anisotropic marked estimates deferred |
| Certification | Provisional native research; exact arithmetic replay, not independent certification |
| First executable step | Establish weighted block estimates and bounded reference marginal evolution in actual MRS coordinates, starting with the anisotropic marked Taylor moment loss. |

Exact Solve base 007ee10e4ecfcf8a1abafd75f06145ade1ed7c67. Consumes C4 two-boundary recurrence (PR 1405), coupled response PR 1424 e45ecd95e51c5d62a43d24ddecf89824aba6e59f, reverse response PR 1425 007ee10e4ecfcf8a1abafd75f06145ade1ed7c67, C3-A and mixed-slice mark PR 1408. Source authority inherited from Forge 90254084f3d06dcaad1a6a950039396ea85c23f9 and 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45; no new primary-source concordance claimed.

## Object, obstruction and working model

A mass perturbation expands in the relevant direction of a scale flow. Small marginal responses can feed back at each scale. Bounding the whole product by a product of matrix norms can hide the distinction between intended expansion and dangerous additional growth. We separate these exactly by following the moving mass direction, then bounding its deviation from the unmixed mass multiplier. The reciprocal task is to control the remaining marginal transport; a small local marginal beta function alone is insufficient.

Let the dimensionless linearized recursion along a given admissible finite path be
$$
x_{i+1}=A_i x_i+B_i y_i,\qquad
y_{i+1}=C_i x_i+D_i y_i,\quad 0\le i<N.
$$
Here x is real scalar, y in a fixed finite-dimensional normed real vector space, A scalar, B linear functional, C vector, D endomorphism. All operator norms are subordinate. Scale-dependent coordinate changes may be incorporated before this theorem; in that case D,C include the output-coordinate transformation and B uses the input coordinate. No claim that this is already the actual MRS path.

## 1. Weighted reference orders and hypotheses

Set epsilon_i>0, typically g_i^2, with epsilon_i<=epsilon_* and epsilon_i/epsilon_(i+1)<=R. Assume
$$
A_i\ge\lambda>1,\quad \|D_i\|\le d,\quad
\|B_i\|\le b\epsilon_i,\quad \|C_i\|\le c\epsilon_i,\qquad
Rd<\lambda.
$$
Let L>0 satisfy
$$
\lambda_*=\lambda-bL\epsilon_*^2>1,\qquad
R(c+dL)\le L\lambda_*.
$$
For example if c>0 choose L=2Rc/(lambda-Rd), then require bL epsilon_*^2 <= (lambda-Rd)/2 and lambda_*>1; for c=0 any suitable positive L suffices. Also assume S=sum epsilon_i^2 bounded uniformly in N and delta_*=bL epsilon_*^2/lambda<=1/2. The gap and slow-weight condition are substantive; all constants are independent of depth. The epsilon sequence may run in either scale orientation, provided the ratio bound holds. An inverse relevant factor is not a claim of physical mass positivity.

Motivation from previous local reference calculations, not a derivation for MRS: scale k_i and dimensionless mass m=t/k_i^2. At fixed reference g_i>0 use marginal perturbation weights (delta c,delta d,delta a/g_i^2,delta e/g_i^2,delta g/g_i). The forward Jacobian mass row then has order g_i^2 in these weighted variables (quartic unweighted derivatives order one, quadratic order g_i^2, coupling order g_i). The reverse column has order g_i^2 using the reverse response orders after the same weighting. If output coordinate weights at i+1 are used, bounded adjacent coupling ratios are required; scale rescaling and all actual marginal derivatives must still be included. Weights are fixed reference values for a given linearization, not a nonlinear change whose derivatives have been silently discarded.


## 2. Invariant slope and normalized mass derivative

Let r_0=0 and recursively set
$$
h_i=A_i+B_i r_i,\qquad
r_{i+1}=(C_i+D_i r_i)/h_i.
$$
Then h_i>=lambda_* and ||r_i||<=L epsilon_i by induction: the denominator is bounded below by lambda-bL epsilon_i^2, and the numerator is bounded by (c+dL)epsilon_i<=L lambda_* epsilon_(i+1). The solution with initial (x_0,y_0)=(1,0) is x_i=product_(j<i) h_j, y_i=r_i x_i. All h positive, so no undefined projective chart. This is a finite discrete Riccati identity plus an invariant cone estimate, not an asymptotic expansion.

Since |h_i/A_i-1|<=bL epsilon_i^2/lambda<=1/2, the log inequality |log(1+v)|<=2|v| proves
$$
e^{-2bLS/\lambda}\le
\frac{x_N}{\prod_{i<N} A_i}
\le e^{2bLS/\lambda}.
$$
Thus the coupled correction to the mass multiplier is O(g_i^4) locally and uniformly bounded multiplicatively over all scales if sum g_i^4 is uniformly finite. The intrinsic diagonal mass correction O(g_i^2) is not proved summable and stays in the normalization. For any subinterval the same ratio bound holds for its product of h/A along the constructed slope path. This is stronger than summing the one-shell feedback in isolation: it controls the actual iterated feedback subject to the stated bounds.

If S small enough that s0=bLS/lambda<1, elementary product inequalities also give 1-s0<=product h/A<=1/(1-s0): product(1-delta_i)>=1-sum delta_i, and 1+delta_i<=1/(1-delta_i). No smallness of S beyond finiteness is needed for the exponential estimate.

## 3. Exact mixed-boundary Green operator

Set w_i=y_i-r_i x_i. Direct substitution yields
$$
w_{i+1}=E_i w_i,\quad E_i=D_i-r_{i+1}B_i,\qquad
x_{i+1}=h_i x_i+B_i w_i.
$$
The r equation cancels the mass input in w exactly. For specified y_0=eta and x_N=xi, w_0=eta since r_0=0; solve w forward, x backward:
$$
w_i=E_{i-1}\cdots E_0\eta,\quad
x_j=H_{jN}^{-1}\xi-\sum_{k=j}^{N-1}H_{j,k+1}^{-1}B_k w_k,
\qquad H_{jk}=\prod_{\ell=j}^{k-1}h_\ell .
$$
Empty products are identity. Recover y_j=w_j+r_j x_j. These formulas prove unique solvability for every finite N and every pair of boundary data. They are linearized mixed-boundary solvability, not a nonlinear existence theorem. If sup_i||w_i||<=K_E||eta||, then
$$
\sup_j|x_j|\le|\xi|+\frac{b\epsilon_* K_E}{\lambda_*-1}\|\eta\|,
\qquad
\sup_j\|y_j\|\le K_E\|\eta\|+L\epsilon_*\sup_j|x_j|.
$$
Here geometric inverse evolution bounds the backward mass sum, without demanding summability of B alone.


## 4. Marginal stability: a summable perturbation of a reference evolution

The marginal block is not automatically stable. Assume the uncoupled reference transition products obey
$$
|D_{j-1}cdots D_k|le K,qquad 0le kle jle N,quad Kge1.
$$
No inverse of D is needed. Write E_i=D_i+Q_i. From the slope formula,
`||r_(i+1)|| <= (c+dL) epsilon_i/lambda_*`; hence
`||Q_i|| <= b(c+dL) epsilon_i^2/lambda_*`.
Let q=b(c+dL)/lambda_*. Variation of constants from any index k gives
$$
|w_j|le K|w_k|+
Ksum_{i=k}^{j-1}|Q_i||w_i|.
$$
The elementary discrete Gronwall bound (induct using the telescoping expansion of the product) gives
$$
|w_j|le Kprod_{i=k}^{j-1}(1+K|Q_i|)|w_k|
le K e^{KqS}|w_k|.
$$
Thus the reference marginal evolution survives the full feedback with a uniform constant K_E=K exp(KqS). This uses only a uniform transition-product bound, not summability of ||D_i-I|| or a strict marginal contraction.

The condition is genuinely needed for a uniform bound on arbitrary marginal boundary variations. In the decoupled scalar example A_i=2, B_i=C_i=0, D_i=1+1/(i+8), the marginal product from 0 to N is (N+8)/8. The coupling weights epsilon_i=1/(i+8) meet the square-summability and gap assumptions, but arbitrary nonzero marginal initial variation grows without bound. At depth 1000 the factor is exactly 126. This is not a counterexample to MRS; it refutes the inference that O(g^2) marginal increments and O(g^4) feedback alone ensure uniform marginal control.

## 5. Nonlinear tuning interface and precise remaining debt

Suppose for each N the actual C1 nonlinear flow exists on a full admissible interval of initial dimensionless mass m_0, with fixed marginal initial values. Suppose its Jacobian along every trajectory satisfies Sections 1–2 with uniform constants, and that a path-independent positive reference normalization P_N obeys
$$
|log(prod_{i<N} A_i/P_N)|le C_0.
$$
For example A_i=alpha_i(1+u_i), where alpha_i>0 are path-independent leading factors, |u_i|<=1/2 and sum |u_i| uniformly bounded, permits P_N=product alpha_i and C_0=2 sum |u_i|. The path-independent leading factor may include the canonical relevant growth and its nonsummable leading mass renormalization. Then the normalized terminal residual M_N(m_0)=m_N(m_0)/P_N has derivative in [exp(-C_0-2bLS/lambda),exp(C_0+2bLS/lambda)]. It is strictly increasing; a sign-changing endpoint bracket gives a unique zero in the interval by continuity, with a uniform inverse-Lipschitz estimate for normalized residuals. The mean value theorem also gives a bracket if |M_N(center)| is less than the lower derivative bound times the interval radius. These statements require actual existence and admissibility across the interval, not merely along one tuned trajectory.

Without a path-independent comparison P_N, Section 2 gives a derivative ratio along each path, not a uniform derivative for m_N divided by a path-dependent normalization away from a zero. At a zero the derivative of the denominator term drops out, but this does not establish a bracket. Mapping m_0 back to the dimensionful bare b_rho and the exact fixed-IR mass equation is a separate source-normalization obligation.

## Spine, trust quartet and reader example

D003 -> MRS-R002 -> MT1-A1 -> C4-FLOW weighted transport. Consumes previous conditional marked local response orders; does not assert that the MRS anisotropic moment estimates or nonlinear scale map satisfy them.

**Proved:** invariant slope, normalized product bounds, exact mixed-boundary triangularization and Green formula, stability under summable marginal perturbation, conditional root interface. **Checked:** 747 exact rational step identities across 48 signed systems with two marginal coordinates, both coupling orientations, and the decoupled drift obstruction. **Open:** source-specific weighted Jacobian, anisotropic marks, reference marginal stability or alternative weights, path-independent diagonal normalization, admissible interval and Section VI compatibility. **External verification:** independent analytic scrutiny and exact source correspondence before theorem promotion.

| Debt class | Node | Completion criterion |
|---|---|---|
| ANALYTIC_ESTIMATE | C4-MARK | Prove marked anisotropic quadratic Taylor moments and quartic localization with required coupling powers |
| SEMANTIC_CORRESPONDENCE | C4-FLOW | Derive actual MRS local recursion, scale direction and coordinate weights |
| MISSING_LEMMA | C4-FLOW | Establish bounded reference marginal transition products, or source-justified alternate norms and corresponding cone estimates |
| MISSING_LEMMA | C4-BRIDGE | Identify diagonal leading normalization and uniformly summable remainder along admissible interval |
| UNPROVED_BRIDGE | C4-BRIDGE/C5 | Prove root bracket, bare parameter mapping and full determinant/counterterm stability |
| FOUNDATIONAL_PROFILE_GAP | C4-BRIDGE | Establish actual constructive differentiability and source chart |

Reader exercise: for A=2, D=1, B=C=epsilon, starting from (1,0) gives y_1/x_1=epsilon/2. On the next step the mass multiplier becomes 2+epsilon^2/2, not 2+epsilon. The feedback must travel in both directions; its two factors of epsilon explain the improved order. A fixed epsilon over infinitely many scales is not square-summable, so this exercise is not an infinite-depth bound.

Replay CONTROL capture 8c944b5a78a94fc0affbe619e5e9e5e5, output SHA256 32a3323e16a4b7502755fae480cb5e4ee1948505c8465fe70c4301c0c40ad445. Fraction arithmetic; 48 systems of depths 8–24, 747 steps. Parameters lambda=2,d=5/4,R=9/8,b=c=1,L=4,epsilon_*=1/8, satisfying the explicit threshold. Compared direct forward products to slope products and recovered specified mixed boundaries by backward solve. Exact product inequalities replayed in rational form for the tested small S. The arithmetic checks do not prove the analytic theorem or validate MRS input. One bounded CPU run; no GPU or training.

First executable step: use the actual C3 marked Taylor jet and anisotropic mixed-slice estimates to bound the time and space second moments of a mass-marked two-point activity. Identify the exact reserve needed to offset any temporal scale loss and determine whether the original vertical graph weight supplies it or an additional cancellation is mandatory. Output a uniform weighted block estimate or a precise failed inequality, not another untyped reference calculation. C4-MARK/FLOW/BRIDGE and C5 remain open; no continuum, IR removal, OS or mass gap claim.
