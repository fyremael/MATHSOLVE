# YM-D003 GAP-05 — physical-time energy amplification and bridge-conditioned information

| Field | Result |
|---|---|
| Status | Exact bridge innovation/redistribution decomposition; scale-summable relative innovation budget; improved Wilson fiber overlap and noncommuting physical-time amplification |
| Conditional on | Finite spatial stationary positive fundamental SU(2) Wilson transfer chart and retained invariant subgraph algebra; external phase correspondence separate |
| Strongest claim | Local midpoint innovations of a future predictor cost at most 2/n times its coarse physical loss in total, regardless of refinement depth. One-step fine coercivity can be amplified in physical time without a commuting projection. An actual fixed-hidden-block bound with exponent 2 beta r yields a vanishing relative Schur charge if n exp(-2 beta r) diverges. |
| Not claimed | Uniform full multiscale fine coercivity on growing blocks, bound on inherited boundary information, independent coarse coercivity, phase bridge, physical mass gap, novelty or certification |
| Foundation | Positive reversible transfer, conditional expectation, operator monotone resolvent, exact Haar SU(2) integration |
| Support route | Analytic identities and actual Wilson kernel inequalities, exact finite regression checks |
| Certification | Provisional native research |
| First executable step | Obtain an actual fine energy comparison for growing retained complements or a scale-resolved inherited-boundary budget, rather than assume independent local refresh. |

Derivation base c274b31dda508e2fec22cf5ff5b62804e9af9219, protected PR 1472 c650db100fe4f5f687c39ce0a3303c1791884306, PR 1461, 1458, 1455. Exact predecessor and source running clause reopened. Fundamental representation and stationary ground-state chart as in those records; no identification with the external selected family or phase asserted. No controller change.

## 1. Bridge filtration and exact summable innovation charge

Let X=X_0 and N=(X_-1,X_1) in the stationary reversible Markov chain of the normalized physical transfer K, 0<=K<=I. Let Z_j=X restricted to nested retained spatial subgraphs, ending at the whole X. Let P_j be conditional expectation given Z_j, and V_j conditional expectation given (Z_j,N), both considered on the enlarged three-time probability space. For coarse f=P_0 f put g=K^n f(X), M_j=P_j g, L_j=V_j g. All conditional projections preserve invariance under the common vertex gauge transformation of the full-link temporal-gauge representative. No claim that every endpoint function is invariant under independent transformations at different times is needed.

Orthogonal increments e_j=L_j-L_(j-1) give
$$
\sum_j\|e_j\|_2^2=E\operatorname{Var}(g(X)\mid Z_0,N)
\le E\operatorname{Var}(g(X)\mid X_{-1})
=\|g\|^2-\|Kg\|^2.
$$
For lambda in [0,1], lambda^(2n)(1-lambda^2)<=2(1-lambda^n)/n, since 1-lambda^n=(1-lambda) sum_{k<n}lambda^k and the sum is >=n lambda^(n-1). The spectral theorem therefore yields
$$
\sum_j\|e_j\|^2\le (2/n)\langle f,(I-K^n)f\rangle
=(2/n)\langle f,E_c f\rangle.
$$
This is an actual energy-relative aggregate budget uniform in volume and number of spatial reveals; at fixed physical T with n a->T it tends to zero. It neither requires a gap nor controls each energy-inverted band separately.

The original midpoint increments d_j=M_j-M_(j-1) split EXACTLY into
$$
d_j=P_j e_j+(P_j-P_{j-1})L_{j-1}.
$$
Indeed P_j V_j=P_j, and P_(j-1)V_(j-1)=P_(j-1). The first term is the direct bridge-conditioned innovation, the second is the redistribution of inherited neighbor information upon the new reveal. Both belong to the same original martingale band, so are not asserted orthogonal to each other. The first contributions across all bands have sum of squared norms <=2 E_c(f)/n. The triangle inequality on the direct sum bounds the square root of original total leakage by sqrt(2 E_c(f)/n) plus the square root of the sum of squared redistribution terms. A bound on the latter is still needed. Equivalently the law of total variance gives
$$
\|(I-P_0)g\|^2=E\operatorname{Var}(g\mid Z_0,N)+E\operatorname{Var}(E[g\mid Z_0,N]\mid Z_0).
$$
The first is small; the second can carry the entire low-frequency information. Do not equate the augmented filtration with the actual physical coarse state or use its small innovation as the physical Schur bound.

## 2. Actual local bridge energy and rare-event bound

For the stationary chain, joint law on three adjacent time slices has Haar density proportional to psi(x_-) T_1(x_-,x) T_1(x,x_+) psi(x_+), with the true transfer normalization. Conditioning on x_-,x_+ cancels both endpoint ground-state factors. The midpoint law has full spatial Wilson action and the two temporal plaquette layers. For one midpoint spatial link with the rest fixed, its law is the six-staple integral of PR 1458:
$$
d\nu_S(U)=Z(\beta|S|)^{-1}e^{\beta U\cdot S}dU.
$$
Define local removable energy D=|S|-U dot S>=0, frustration F=6-|S|>=0; the six-plaquette deficit is exactly F+D. Conditional on the environment G consisting of the neighboring slices and the other midpoint links, F is fixed. For t=beta|S|, elementary integration of the S^3 marginal yields c e^t/(1+t)^(3/2)<=Z(t)<=C e^t/(1+t)^(3/2), uniformly t>=0: for t>=1 use y=1-u, density proportional to sqrt(y(2-y)), lower integral on [0,1/t], upper on [0,infty); for t<=1 use continuity and boundedness. Hence for 0<s<1,
$$
E[e^{s\beta D}\mid G]=e^{st} Z((1-s)t)/Z(t)\le C_0(1-s)^{-3/2}.
$$
This is a uniform conditional exponential moment, including S=0. In a set of r midpoint links with no shared plaquettes, conditional law given their complement and neighbors factorizes, so the sum of removable energies has exponential moment bounded by [C_0(1-s)^(-3/2)]^r. No claim of independence of adjacent links. For a single link Pr(beta D>=q|G)<=C_s exp(-s q). For a union of r such events use the union bound; for a sum use the product moment. These are conditional bridge tails, not tails for the stationary ground state with only spatial boundaries retained.

Let A be such a bridge event with conditional probability <=p given G. For the future predictor g,
$$
E[1_A|g|^2]\le 2 E\operatorname{Var}(g\mid G)+2p\|g\|^2
\le (4/n)\mathcal E_n(f)+2p\|g\|^2.
$$
Here G includes N, and the inequality follows by subtracting the conditional mean and using squared triangle. The first term is energy-relative, the second is a norm debt; it cannot be absorbed uniformly into E_c without another estimate. Also F may be large for an environment with cancelling staples even when D=0, so conditional removable-energy tails cannot control the full plaquette deficit. This identifies the precise missing part of a rare-state argument. No assumption of full conditional mixing or global spectral gap is used.

## 3. Improved actual Wilson fiber comparison via overlap

Let P be conditional expectation onto a retained raw-link subgraph, restricted to invariant functions as in PR 1472, Q=I-P. Its complement contains r hidden links. For x,x' in one fiber the transition density ratio of the actual stationary K has log-oscillation at most 4 beta r, as shown in PR 1472. This is a four-point estimate, not an absolute ratio of ground-state densities. Use overlap rather than pointwise minorization.

For probability densities p,q with m<=p/q<=M, 0<m<=1<=M, M/m<=R, the common mass w=int min(p,q) is at least 2/(1+sqrt(R)). To prove: the convex function (u-1)_+ lies below its secant through m,M; integrating u=p/q under q gives TV<= (1-m)(M-1)/(M-m). Maximizing under M/m<=R gives (sqrt(R)-1)/(sqrt(R)+1) by direct differentiation, attained at m=1/sqrt(R), M=sqrt(R). The constant-ratio case gives w=1. Thus
$$
\omega=\frac{2}{1+e^{2\beta r}}
$$
is a uniform lower bound on the overlap of K(x,.) and K(x',.) in a retained fiber.

For h in L2(pi), multiply |h(x)-h(x')|^2 by the common mass and integrate the inequality |h(x)-h(x')|^2<=2|h(x)-h(y)|^2+2|h(x')-h(y)|^2 against the minimum of the two transition laws. Average x,x' independently conditional on their retained coordinates. Stationarity and the fiber variance identity yield
$$
2\omega\|Qh\|^2\le 4 E|h(X)-h(Y)|^2=8\mathcal E_1(h).
$$
Consequently, as forms,
$$
I-K\succeq \delta Q,\qquad \delta=\frac1{2(1+e^{2\beta r})}.
$$
This improves the worst-case exponent 4 beta r of PR 1472 to 2 beta r. The estimate is valid for all h on the full-link stationary representative and hence physical invariant functions. It does not bound ground-state conditional density globally and is volume-independent at fixed r. For r=0 Q=0 and the fine estimate is vacuous.

## 4. Noncommuting physical-time amplification and exact relative charge

Set E=I-K and E_n=I-K^n. The scalar inequality for lambda in [0,1],
$$
1-\lambda^n\ge \frac{n(1-\lambda)}{1+n(1-\lambda)}
$$
follows from (1-t)^n<=1/(1+nt), t=1-lambda (including endpoints by continuity). The function x->nx/(1+nx)=I-(I+nx)^-1 is operator monotone on positive operators by inverse order. Thus E>=delta Q gives
$$
E_n\succeq nE(I+nE)^{-1}\succeq\frac{n\delta}{1+n\delta}Q.
$$
This needs NO commutation of K and Q. It corrects the limitation of PR 1472: the pointwise row minorization itself does not amplify upon iteration, but its one-step energy-form consequence DOES. The amplification is a lower bound on the fine form only, not a full physical gap.

For f=Pf, let B_n=Q K^n P, E_c=P E_n P and E_f=Q E_n Q on their respective spaces. The scalar inequality n(1-lambda)lambda^(2n)<=1-lambda^n follows from the geometric sum. Hence
$$
\|B_nf\|^2\le\delta^{-1}\mathcal E_1(K^nf)\le(n\delta)^{-1}\langle f,E_cf\rangle.
$$
Using the amplified lower bound for E_f gives the exact sufficient relative estimate
$$
B_n^*E_f^{-1}B_n\preceq\frac{1+n\delta}{(n\delta)^2}E_c.
$$
Write x=n delta. For x>(1+sqrt(5))/2 the right coefficient is strictly below one. As x->infinity fine coercivity tends to one and relative Schur charge tends to zero. No independent lower bound on E_c is used in this statement. A full physical gap still requires a uniform lower bound on E_c and the phase bridge.

Source scaling: pinned external ChallengeSpec.lean at 3456e5e75cf8d4cd558955a5c7638fba2d68f464, WilsonRegularity.running, asserts a positive slope b of beta/log(1/a), uniformly in volume index, NOT a numerical b. In the fundamental stationary chart conditional on this running and n a->T>0, for fixed r>=1,
$$
n\delta=a^{2br-1+o(1)}\,\Theta(1).
$$
If 2br<1, the amplified fine coercivity and relative charge meet the fixed-time criterion above. If 2br>1 the guaranteed x tends to zero; equality is undecided by the stated slope alone. This is a conditional success region for a fixed hidden set, not an assertion that the actual selected family is in it. A growing hidden complement gives no such conclusion from this comparison. Do not infer a multiscale sum by applying the bound separately to a newly revealed link while other links remain hidden: PR 1472's redistribution term obstructs that substitution.

A useful alternative sufficient criterion now has precise units: any proved actual one-step form E>=delta(a)Q for the desired physical coarse projection with delta(a)/a->infinity suffices to make the fine physical-time loss tend to one and relative cross charge vanish. The scale a is the physical time mesh in this isotropic chart. More generally if n delta stays uniformly above the golden-ratio threshold, a uniform strict Schur margin follows. This changes the research target from order-one microscopic mixing to a lower bound of order a, with a sufficiently large coefficient (or slower decay), at the selected physical time.

## 5. Falsifiers and remaining boundary term

Small innovation alone does not imply a gap. On four states with uniform stationary law let H project onto functions constant on pairs {0,1},{2,3}, C onto constants, and P onto functions constant on {0} and {1,2,3}. For n>=2 let K_n=(1-1/n^2)H+(C+I)/(2n^2). It is a positive definite, strictly positive reversible stochastic matrix; constants have eigenvalue one, the centered H-direction has eigenvalue 1-1/(2n^2), and its orthogonal fast complement has eigenvalue 1/(2n^2). K_n^n tends to H. On the centered space, its surviving unit slow vector has squared P-projection norm 1/3. In the plane of its coarse and fine projections the limiting diagonal losses are 2/3 and 1/3, cross-coupling squared 2/9. Their Schur ratio tends to one although the bridge innovation bound is O(1/n). The missing inherited term is not controlled by smoothing alone. This is an algebraic falsifier, not a Wilson counterexample.

Also a rare set can support a slow normalized observable in an arbitrary reversible transfer: choose a two-state stationary law (p,1-p), p->0, with transfer (1-epsilon)I+epsilon C_pi, epsilon=o(1/n); the centered standardized rare-set indicator has physical loss 1-(1-epsilon)^n->0 while the event probability tends to zero. Thus a norm debt p||g||^2 cannot be uniformly paid out of the physical energy merely by choosing p small. This is not evidence for such a Wilson metastable set.

The exact inherited boundary term remains in section 1. To establish the requested uniform cost across every spatial scale, prove one-step energy comparison on the ACTUAL full hidden complement for a physically meaningful coarse algebra, with n delta above a strict threshold, or derive a weighted relative multiscale estimate of the inherited terms with a uniform fine-band margin. Neither follows from the present local comparison or conditional bridge tails. One must control frustration and boundary redistribution, not only the removable excess. Independent coarse coercivity remains the main nonperturbative infrared obligation; no equivalence to the desired gap may be passed off as its proof.

## 6. Replay and trust quartet

CONTROL replay 8a7d1296718841219d2845b444c6787c, output SHA256 ee78d24994cd5751f6c86d25cfd308878d152717470bdb138a6bf3cbfe14014d: 1610 exact rational spectral inequalities, 24 exact three-time nested conditional expectation tests, five slow-mode controls with Schur ratios tending towards one. CONTROL replay 7514699670cf40b28bf6df79cc1c3510, output SHA256 12f3b951e6a5689e9baff2cb0ee27fe7c19b27c4737fbe7ea5a69a62bf182d5b: 2320 exact scalar inequalities, 256 rational probability-overlap inequalities, 32 rational noncommuting energy amplification and relative leakage matrix tests (all principal minors). These are finite regression tests, not independent proofs or Wilson simulation. Source running clause readback d1b2ccf9f36d46909efe34d33ab4fe64.

| Node | Disposition |
|---|---|
| GAP-05 bridge innovation | Exact uniform energy-relative sum bounded by 2/n |
| GAP-05 inherited boundary information | Exact decomposition; strict uniform bound OPEN |
| GAP-05 actual Wilson one-step fine loss | Fixed-hidden-fiber overlap improvement, exponent 2 beta r |
| GAP-05 physical-time amplification | Proved without commutation; conditional success if n delta sufficiently large |
| GAP-05 full growing-block sum | OPEN; cannot replace total hidden complement by local reveal size |
| GAP-04 coarse loss | OPEN independent infrared estimate |
| GAP-03 phase correspondence | OPEN |
| GAP-06 physical gap | OPEN |

Trust quartet: proved bridge-conditioned innovation bound, actual local exponential moment, overlap and noncommuting energy-form amplification and relative criterion; checked finite exact algebra and source running clause; open inherited boundary transport, frustration, growing-block fine loss, independent coarse loss, phase bridge; independent scrutiny required before promotion. No controller or certificate change.

Next bounded target: exploit the one-step energy form on the actual spatial midpoint fibers by integrating independent link sets under the bridge law and testing whether conditional Poincare or block factorization can give delta(a) of order a or larger for the full retained-complement projection. Separate the conditional innovation from inherited neighbor information; do not assume that the former is the whole variance. If a proposed bound has a hidden assumption equivalent to slow physical decay, state it explicitly and redirect to a genuine geometric or dynamical estimate. No new fixed-size patch examples without a growing-scale estimate.
