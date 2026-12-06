# YM-D003 GAP-05 — growing hidden-link worldlines and conditional temporal relaxation

| Field | Result |
|---|---|
| Status | Exact growing-set conditional factorization; volume-independent conditional maximal correlation; endpoint forgetting and physical energy comparison |
| Conditional on | Finite stationary fundamental SU(2) Wilson transfer, even spatial torus side >=4, hidden set with no shared spatial plaquettes, retained temporal-gauge history |
| Strongest claim | For any size of such hidden set, conditional two-time maximal correlation is at most (tanh beta)^n, without an exponential hidden-volume factor. Physical loss controls variance given retained temporal history, not yet variance given only retained midpoint. |
| Not claimed | Uniform instantaneous coarse/fine gap, full physical-scale blocked complement, control of inherited history, assessed phase equivalence, mass gap, novelty or independent certification |
| Foundation | Exact plaquette action, conditional probability, compact positive kernels, tensor products, reversible stationary energy |
| Support route | Actual finite Wilson path law, analytic contraction and rational finite controls |
| Certification | Native provisional research |
| First executable step | Bound instantaneous hidden variance predictable from retained history, or construct history-free comparison across spatial colors without assuming the gap. |

Derivation base bbeb4438da8ab82aefba94e3705d54b3f9677e0a; consumes PR 1478 at 2ab42d1729fa6a29c65d98fbe02ab8a96537f3ec and predecessors 1472,1461,1458,1455. Exact predecessor reopened. Public guide PR 4119 merged at 2b5424cd3b8601c559f3051be7c5a6fba172a658; live previous tranche heading verified. Fundamental SU(2) chart and selected-family/phase caveat unchanged. No controller/certification mutation.

## 1. Actual independent hidden set and conditional path law

On the spatial cubic torus of even side l>=4 let H contain positive x-directed links starting at (x,y,z) with y,z even. It has r=l^3/4 links. A spatial plaquette either has no x edges or has two x edges separated by one unit of y or z. At most one lies in H, including the periodic seam. More generally the proof applies to any H meeting this plaquette condition. Retain R, its complement. This is a genuine growing hidden set, not the full complement of a fixed-physical-size coarse block graph. A hidden link can be measured by the invariant trace of a plaquette containing three retained edges, so this does not merely delete gauge redundancy.

Use the full-link temporal-gauge representative of the stationary physical transfer of PR 1472/1478, K the ground-state Markov transform of T_1(x,y)=w(x)w(y) prod_e k_beta(x_e y_e^-1). Its physical restriction is on gauge-invariant functions and its unique positive ground state psi is invariant. All measures here come from that stationary representative, not a Gibbs sampling chain or the external periodic hierarchy before correspondence.

Fix n>=1 and L>=1. On times -L,...,n+L condition on C_L: every retained R link at every time and complete configurations at the two endpoint times. The stationary path density is proportional to psi(x_-L) psi(x_(n+L)) prod T_1(x_t,x_(t+1)); both psi factors and endpoint half spatial weights are fixed. Every interior spatial plaquette appears once. Temporal plaquettes in this representative couple the same spatial link at neighboring times. Since each spatial plaquette meets H at most once, the conditional density factors into a product over e in H of paths:
$$
\frac1{Z_e}\exp\left(\beta\sum_{t=-L}^{n+L-1}u_t\cdot u_{t+1}
+\beta\sum_{t=-L+1}^{n+L-1}u_t\cdot s_{e,t}\right)\prod_{t=-L+1}^{n+L-1}d\omega(u_t).
$$
Here SU(2)=S^3, endpoints fixed, s_{e,t} is the sum of four retained spatial staples, and omega is normalized Haar. Constants independent of hidden variables are removed. Fields can vary arbitrarily and be frustrated. The common vertex gauge action rotates chains and fields equivariantly. No independent gauge transformations at different times in temporal gauge are needed. On physical functions this is compatible with the retained invariant subgraph projection of PR 1472.

## 2. One-link conditional maximal correlation

Write d=tanh(beta). In a fixed path environment the conditional transition is proportional to exp(beta u dot v) times a positive function of v (field and backward message). The reverse conditional transition has the same form with roles exchanged and its own message. For u,u' the log ratio oscillation over v is at most 4 beta, since |(u-u') dot (v-v')|<=4. By the probability overlap lemma of PR 1478, forward and reverse channels have total-variation row distance <=d=1-2/(1+exp(2 beta)). No uniform bound on the fields, messages or marginal density is needed.

Let mu,nu be actual two successive interior marginals in the conditioned path. Let C:L2(nu)->L2(mu) be conditional expectation from later to earlier. C* is reverse conditional expectation, both preserve constants and centered spaces. The pair density is continuous and strictly positive on the compact group, so C has a bounded continuous kernel relative to mu,nu and is Hilbert-Schmidt. For bounded real h, osc(Ch)<=d osc(h) by TV, and likewise for C*. Hence positive compact self-adjoint C*C contracts oscillation by d^2. Every eigenfunction with nonzero eigenvalue is bounded by its kernel and Cauchy-Schwarz. On the centered space a nonzero real eigenfunction has nonzero essential oscillation, so its eigenvalue is <=d^2. Compactness, positivity and the spectral theorem give ||C|| on centered L2 <=d. Complex functions follow by real/imaginary decomposition. The reverse channel and compactness are important; no general one-way TV-to-L2 inference.

The single hidden link chain is Markov conditional on the environment by its nearest-neighbor path density. Composition from time 0 to n maps centered L2 of successive marginals to centered L2 with norm <=d^n. The constants map isometrically; no conditional stationarity is needed.

## 3. Tensorization across growing hidden sector

Conditional on C_L all hidden trajectories are independent, so the pair law at times 0,n is the product of per-link pair laws. The conditional expectation channel is their tensor product. Decompose each L2 marginal into constants and centered functions. The product decomposes into orthogonal sectors indexed by subsets of the r links, and the channel preserves sector labels. In a sector with k>=1 centered factors its norm is <=d^(nk)<=d^n. Thus the norm on the ENTIRE centered conditional L2 space is <=d^n, not r d^n or exp(-beta r). Arbitrary square-integrable slice functions are covered, not just additive ones. Retained values at times 0,n are fixed but may differ.

For a spatial observable h let V_t(C_L)=Var(h(X_t)|C_L), using squared modulus for complex h. Conditional covariance at 0,n has modulus <=d^n sqrt(V_0 V_n). Adding the squared conditional mean difference and using 2 sqrt(V_0 V_n)<=V_0+V_n gives
$$
E[|h(X_0)-h(X_n)|^2\mid C_L]\ge(1-d^n)(V_0(C_L)+V_n(C_L)).
$$
Reversibility and reflection of the interval about n/2 imply equal expected variances. With E_n(h)=<h,(I-K^n)h>=E|h(X_0)-h(X_n)|^2/2,
$$
E_n(h)\ge(1-d^n) E\operatorname{Var}(h(X_0)\mid C_L).
$$
Uniform in r,L,n except the stated d^n. On invariant h this is a physical stationary energy bound. No independent update or norm estimate on a spatial-only hidden fiber has been assumed.

## 4. Forgetting endpoints and temporal localization of induced law

For positive functions f,g on S^3 write D(f,g)=osc(log(f/g)). For Lh(u)=int exp(beta u dot v) h(v)d omega(v),
$$
D(Lf,Lg)\le d D(f,g),\qquad d=\tanh\beta .
$$
Proof: interpolate h_s=g exp(s log(f/g)), s in [0,1]. Derivative of log Lh_s(u) is expectation of log(f/g) under the tilted row. For two rows the difference is at most d D(f,g) by section 2, independent of s. Integrate and take oscillation. Multiplying both messages by a common positive field leaves D unchanged. All finite conditioned Wilson messages are positive continuous.

Changing a fixed endpoint gives a first propagated message ratio oscillation <=4 beta. After L edges with unchanged intermediate fields it is <=4 beta d^(L-1). The pair density at 0,n with fixed retained history and hidden endpoints is a product of left message at 0, common interior factors and right message at n. For two choices of hidden endpoints its log ratio oscillation summed across r lines is <=epsilon_L=8 beta r d^(L-1). Normalization gives pointwise density comparison by exp(+-epsilon_L). All endpoint choices are admissible in the positive finite density. Any fixed reference endpoints give a product pair law nu. Actual pair law mu conditional only on retained history R_L=(X_{t,R}:-L<=t<=n+L), mixing the true correlated hidden endpoints, also satisfies exp(-epsilon_L)nu<=mu<=exp(epsilon_L)nu.

Apply the product correlation estimate to nu, transfer squared difference integral to mu and each variance back to mu. Variance comparison follows by minimizing integral |h-c|^2 over constants. Reflection identifies expected two variances, yielding
$$
E_n(h)\ge e^{-2\epsilon_L}(1-d^n)E\operatorname{Var}(h(X_0)\mid R_L).
$$
At fixed finite spatial volume and beta, let L->infinity; conditional projections converge strongly on L2 by the increasing sigma-algebra martingale theorem. Since epsilon_L->0,
$$
E_n(h)\ge(1-d^n)E\operatorname{Var}(h(X_0)\mid R_\infty),
$$
where R_infty is all retained links at all integer times of the two-sided stationary chain. This has no hidden-volume penalty, though the history limit is taken separately at each finite spatial volume. No continuum/infinite-volume exchange.

The induced retained-history interactions can also be localized. Conditional hidden path log partition F_e(s)=log Z_e with fixed endpoints is smooth in R^4 fields s_t. Its first derivative is beta E[u_t], mixed field Hessian between t,v is beta^2 Cov(u_t,u_v). By section 2,
$$
|\partial_{s_t,a}\partial_{s_v,b}F_e|\le\beta^2 d^{|t-v|}|a||b|.
$$
At equal times use unit-vector variance bound. Directions a,b are arbitrary R^4 vectors; no weak-field assumption. The induced negative action is -sum_e F_e plus purely retained action. For distinct interior times t,v a unit-speed tangent variation of a retained spatial link affects at most four incident spatial plaquettes, each contributing at most one unit-norm staple derivative to one hidden field (or none). Unit quaternion left/right multiplication and inversion preserve tangent norm. A hidden field contains at most twelve staple-link occurrences. Hence for a fixed retained link at t, the sum over retained spatial links at v of absolute mixed derivatives of the induced log weight, in arbitrary unit tangent directions, is <=48 beta^2 d^|t-v|. This uses multiplicities: sum of derivative norms over hidden fields <=4 for first variation, <=12 over all retained links for each field at other time. No mixed field second derivative when t differs from v. Retained-only temporal plaquettes have nearest-time coupling. Endpoint ground-state factors are fixed; this concerns induced interior interactions, not global boundary normalization. The two-sided temporal tail at separations >=m>=2 is <=96 beta^2 d^m/(1-d), uniform in spatial volume. Near-time sum can be large; this is not retained-law mixing.

For individual hidden conditional pair laws, if two field histories agree on [-m,n+m] and differ outside, a field change at one outside time v gives initial log-ratio oscillation <=2 beta |s_v-s'_v|<=16 beta, contracting by d^distance to the nearest observed slice. Summing changes and including endpoints yields log-ratio oscillation <=32 beta d^(m+1)/(1-d)+8 beta d^(L-1) per line (L>=m+1). A set of changed lines costs the sum of these exponents. No volume-independent total-variation bound for arbitrary full hidden laws. This establishes temporal locality for arbitrary frustrated fields, not small influence within the window.

## 5. Physical scaling and remaining instantaneous-history comparison

The pinned external [ChallengeSpec.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean) WilsonRegularity.running gives beta/log(1/a)->b>0 uniformly in volume index, not a numerical b. Conditional on this running in the fundamental stationary chart and n a->T>0,
$$
d^n\le\exp[-2n/(1+e^{2\beta})].
$$
If 2b<1, d^n->0 for arbitrary growing independent H, not only fixed r. This improves the prior sufficient 2br<1 condition, BUT for a different conditional variance. If L a tends to a fixed positive buffer length and r grows at most polynomially in 1/a, epsilon_L->0 as well. The temporal derivative tail at m a tending to a fixed positive length likewise tends to zero for 2b<1. At arbitrarily large volume for fixed a, finite-history comparison still has r dependence, whereas infinite-history form bound is uniform in r. For 2b>=1 the slope alone does not give vanishing d^n (at equality subleading behavior matters). No numeric source slope or actual chart identification asserted.

Let P_R be instantaneous conditional expectation onto X_(0,R), Q_R=I-P_R. Since retained history includes X_(0,R), exactly
$$
\|Q_Rh\|^2=E\operatorname{Var}(h(X_0)\mid R_\infty)
+\|E[h(X_0)\mid R_\infty]-P_Rh\|^2 .
$$
The second term is inherited retained-history information. Every approximately conserved observable is approximately predictable from the retained history if 1-d^n is bounded below. It need not be predictable from the retained spatial slice. A sufficient next lemma is a uniform gamma<1 such that
$$
\|E[h(X_0)\mid R_\infty]-P_Rh\|^2\le\gamma\|Q_Rh\|^2
$$
for all physical h. It would imply E_n>= (1-d^n)(1-gamma)Q_R as forms. Endpoint forgetting does not prove this: nearby retained histories can reveal information absent from the instantaneous slice. Even this H removes only a fixed fraction of microscopic links, not a complete physical block complement. Iterating spatial colors requires joint control of variances under their true marginals, not independent-color summation.

Do not substitute R_infty for the desired physical coarse projection. The amplified form and relative Schur criterion of PR 1478 require an actual instantaneous comparison (or a new proof avoiding it). Independent coarse infrared coercivity and phase-compatible transfer remain necessary.

## 6. Replay and trust quartet

CONTROL replay ae7cb73d29714725bd6e6407f81f57b6, output SHA256 b814e1023bb2ddf1867c782f2fd1063f2533e583f30b3c624a4204efe3cf34cd: actual independent-set incidences on five cubic torus sizes 4,6,8,10,12 (hidden counts 16,54,128,250,432); 48 exact rational positive-kernel message and one-step maximal correlation tests, 144 nonstationary multistep correlation matrix tests, 8 product channel tests. These are finite algebra checks, not Wilson Monte Carlo or independent verification. The proofs use actual continuous Haar kernels.

| Node | Disposition |
|---|---|
| GAP-05 growing independent hidden set | exact conditional worldline factorization |
| GAP-05 collective relaxation | volume-independent conditional maximal correlation d^n |
| GAP-05 endpoint and distant retained-field influence | explicit log-density forgetting and induced interaction tail |
| GAP-05 instantaneous hidden complement | OPEN; inherited nearby retained-history prediction bound |
| GAP-04 | OPEN independent coarse infrared coercivity |
| GAP-03 | OPEN phase correspondence |
| GAP-06 | OPEN physical mass gap |

Trust quartet: proved conditional factorization, two-sided channel and tensor contraction, conditional energy form, endpoint/field forgetting and mixed Hessian tail; checked exact lattice incidence and rational algebra; open history-to-instantaneous transfer, complete physical blocking, actual running chart and phase, coarse coercivity and physical gap; independent scrutiny required before promotion. No certification or controller change.

Next bounded target: derive an energy-relative estimate on the nearby retained-history prediction of an instantaneous hidden observable, or establish an alternative instantaneous comparison by a sequence of independent spatial colors. Test whether induced temporal interactions and their bounded spatial incidence supply a noncircular inequality. Failure must identify the actual retained-history or overlapping spatial constructor, not merely repeat fixed-link contraction. No assumption of global clustering, uniform conditional mixing or strong-coupling endpoint.

Admission-base replay: 3bf634e98e65ce2eb2e6fd061641fc3f9f4f5325, compared six intervening HC/SCC/NS commits, no YM dependency changes. CONTROL 5404022f7dc248cead412a98180760ef, output SHA256 c6d0119acc944183250929acc1e1c8006a607a901097d5b46ecf5536645a53e6: fresh replay of all preceding tests plus exact staple-link multiplicity budget for each of the five lattices. Maximum row incidence 24 in the selected set; analytic bound 48 retained for general independent sets. No changed scientific hypotheses.
