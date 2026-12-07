# YM-D003 GAP-05 — latent staple-field susceptibility and coherent retained-history obstruction

| Field | Result |
|---|---|
| Status | Exact stationary conditional field mixture; dimension-independent covariance-metric derivative budget and sufficient instantaneous coercivity criterion; growing coherent-history falsifier using actual conditional Wilson laws; exact pinned-history relative density and extensive free-energy cost |
| Conditional on | Finite stationary fundamental SU(2) Wilson transfer chart of PR 1478/1488; independent hidden spatial link set; temporal-gauge representative |
| Strongest claim | A bound M on the actual conditional staple-field variance relative to its inverse Fisher metric yields I-K >= [2(1+M)]^-1 Q_R. M=o(1/a) suffices for physical-time fine coercivity and vanishing relative Schur charge. Arbitrarily aligned retained histories can nevertheless have between-history collective variance tending to the entire hidden variance in a test mixture of genuine conditional Wilson laws. The corresponding displaced pinned history has actual relative density exp[-r(122 theta^2/17+o(1))]. |
| Not claimed | Actual field-law bound M=o(1/a), occurrence of coherent histories with specified weights in the true stationary measure, unconditional history reconstruction lower bound, coarse gap, assessed phase equivalence, novelty or certification |
| Foundation | Haar SU(2), conditional variance, Fisher covariance, product law, compact Laplace asymptotics |
| Support route | Actual stationary conditional identities, analytic covariance inequality, actual fixed-boundary test laws with explicitly artificial mixing, exact finite controls |
| Certification | Provisional native research |
| First executable step | Estimate the true conditional staple-field collective susceptibility (not marginal plaquette typicality) on growing hidden sets; obtain a bound on the covariance metric on attainable conditional predictors or identify actual coherent modes. |

Derivation base grandchallenge/MATHSOLVE@81914d83ab7bd7a30fbaeac2eedd8d48c6ce81ae. Reopened PR 1488 protected 0a21038654c18d880edf6b996f64f2f48d118047 and consumes PR 1478,1472,1458. Fundamental representation, finite stationary ground-state and external phase correspondence caveats unchanged. No controller or certification change.

## 1. Exact actual stationary field mixture

Let X_t be the two-sided stationary chain of the positive Wilson physical transfer K in the full-link temporal-gauge representative, with invariant stationary law pi=psi^2 Haar. H is a set of hidden spatial links with no two in the same spatial plaquette, R its complement. Z=X_(0,R), U=X_(0,H), N=(X_-1,X_1). Retained subgraph conditional projection P_R acts on invariant functions as in PR 1472. Conditional on (Z,N) the actual stationary three-time density has fixed endpoint psi factors, the full spatial action at time 0 and the two temporal plaquette layers. Thus the conditional U law is exactly product nu_S, where
$$
S_e=s_e(Z)+X_{-1,e}+X_{1,e},\qquad
d\nu_S(U)=\prod_{e\in H}\frac{e^{\beta U_e\cdot S_e}}{Z_1(\beta|S_e|)}d\omega(U_e).
$$
Here s_e is the sum of four oriented retained spatial staples, all in S^3; Z_1(t)=2I_1(t)/t with Z_1(0)=1. Every S_e has norm <=6. Given (Z,S), the conditional U law remains nu_S by the tower property. Write sigma_z for the actual conditional law of S given Z=z. Then pi_z, the stationary hidden fiber law, is exactly the mixture int nu_S sigma_z(dS). No independence of sigma_z's field coordinates or bound on its density is assumed. Covariant rotations under the common vertex gauge action preserve these formulas. We use raw retained coordinates and then restrict to invariant functions, not an arbitrary coarser loop-trace map.

For an L2 physical h(X_0)=h_z(U), let m_z(S)=E_nuS h_z and v_z(S)=Var_nuS(h_z). For pi_R-almost every z, h_z is Haar L2 because the actual finite-volume stationary conditional density is positive continuous (and the mixture kernels are uniformly positive for fixed beta and r). Thus m_z has smooth extension to all finite S by compact-integral differentiation. Use squared-modulus variance for complex h, or prove real forms and extend.

Define
$$
W(h)=E[v_Z(S)],\qquad V(h)=E\operatorname{Var}_{\sigma_Z}(m_Z).
$$
The exact instantaneous fine variance is ||Q_R h||^2=W(h)+V(h), Q_R=I-P_R. Moreover the Markov property at the two neighboring full slices implies the conditional law of X_0 given Z,N and the entire retained history R_infty equals its law given Z,N. Indeed finite path densities factor past and future from X_0 once N is fixed, and conditioning on Z at time 0 preserves that separation; extend to the full history by martingale convergence. Hence E[h|R_infty]=E[m_Z(S)|R_infty]. By conditional Jensen,
$$
\|E[h|R_\infty]-P_Rh\|^2\le V(h).
$$
This gives a direct sufficient route to the unresolved history projection; sigma_z is a larger latent environment, not identical to the retained history. Also W(h)=E Var(h|Z,N)<=E Var(h|X_-1)=||h||^2-||Kh||^2<=2 E_1(h), since 0<=K<=I. This holds on the actual stationary law for every L2 h, with no gap assumed. Thus E_1(h)>=(1/2)W(h).

### Actual adjacent-slice density of the mixing law

There is an explicit expression for the environmental law whose susceptibility must be controlled. Use unnormalized temporal electric factors exp(beta x_e dot y_e); their constant normalization cancels. Let w(x)=exp(-beta H_sp(x)/2), with H_sp the spatial Wilson deficit. Conditional on Z=z, integrate U_0 from the stationary three-time density. The density of (x_-,x_+) relative to product Haar, up to its z-dependent normalizer, is exactly
$$
\psi(x_-)w(x_-)\psi(x_+)w(x_+)
\exp\left[\beta\sum_{e\in R}z_e\cdot(x_{-,e}+x_{+,e})\right]
\prod_{e\in H}Z_1\left(\beta|s_e(z)+x_{-,e}+x_{+,e}|\right).
$$
All purely retained midpoint spatial terms are constant in this conditioning and disappear. The field law sigma_z is the pushforward of THIS density under S_e=s_e(z)+x_{-,e}+x_{+,e}. The induced log interaction between the adjacent slices is local in the hidden-link index, but the endpoint weights psi(x)w(x) are not proved product, local, or uniformly mixing. Replacing them by independent factors would change the actual law. This expression is a direct stationary counterpart of the exact overlapping patch factors, and supplies a concrete integration target rather than a guessed effective action.

For a further exact diagnostic, put Y=X_1, and write the conditional first and covariance matrices of its hidden-link quaternion vector given X_0 as mu(X_0) and C(X_0). Reversibility and the stationary Markov property make X_-1 and X_1 independent with the same law given X_0. At fixed retained z, the vector s(z) is constant. Therefore
$$
\operatorname{Cov}_{\sigma_z}(S)=
2 E[C(X_0)\mid Z=z]+4\operatorname{Cov}(\mu(X_0)\mid Z=z).
$$
This follows by total covariance, with both terms positive semidefinite. The second term is precisely a coherent conditional-predictor covariance; diagonal one-link bounds do not bound its largest collective eigenvalue independently of r. This diagnostic is for linear field observables and does not replace the nonlinear attainable-predictor susceptibility in section 3. It identifies the inherited component without invoking any gap.

## 2. Dimension-independent information metric budget

For each field S_e let C_e=Cov_nuS(U_e) be its real 4x4 covariance. It is positive definite: the density is everywhere positive on S^3 and any nonzero linear function is nonconstant. For a real h_z, exact differentiation gives
$$
g_e=\nabla_{S_e}m_z=\beta\operatorname{Cov}_{\nu_S}(h_z,U_e).
$$
Product independence implies orthogonality of the centered coordinate vectors at distinct links. Project h_z-m_z onto the finite-dimensional span of these coordinate vectors. Its squared norm is precisely the sum of the covariance vectors contracted with their inverse covariance matrices. Orthogonal projection cannot increase norm, so
$$
\sum_{e\in H}g_e^T(\beta^2 C_e)^{-1}g_e\le v_z(S).
$$
This is an inverse Fisher information metric on the staple fields (the score is beta(U_e-EU_e)). The bound is one, independent of r, not r. For complex h apply to real and imaginary parts and add. It handles arbitrary functions of all hidden links, not just additive or smooth hidden functions. The smoothness is in the conditional predictor's field parameters. No differentiation of the unknown ground state is involved.

The exact radial covariance eigenvalues for S_e!=0 are A'(t) longitudinally and A(t)/t transversely, t=beta|S_e|, A=Z_1'/Z_1. At t=0 all eigenvalues are 1/4. These follow from the Hessian of log Z_1(beta|S_e|); all positive. From the tilted Haar density y=1-U dot n with n=S_e/|S_e|, E[y^j]<=C_j t^-j for t>=1 (PR 1458), hence A'(t)<=C/t^2 and A(t)/t<=1/t. On t<=1 use unit covariance norm <=1. Thus C_e<=C_0/(1+t) I uniformly, with an absolute C_0. In particular the simpler scalar weighted gradient budget
$$
\sum_e \frac{1+\beta|S_e|}{C_0\beta^2}|g_e|^2\le v_z(S)
$$
also holds. The full inverse covariance metric accounts for anisotropy between longitudinal and angular fluctuations; it is not a claim about the geometry of sigma_z's support.

## 3. Sufficient environmental susceptibility criterion and its precise scaling

A sufficient estimate on the ACTUAL conditional field law sigma_z is the following inequality, for pi_R-almost all z and all attainable predictors m_z of section 1, with common constant M>=0:
$$
\operatorname{Var}_{\sigma_z}(m_z)\le M\int\sum_e(\nabla_e m_z)^T(\beta^2 C_e)^{-1}\nabla_e m_z\,d\sigma_z.
$$
An ordinary weighted Poincare inequality for all smooth functions of S in this metric is stronger than needed; the attainable predictor class suffices. Functions here have ambient smooth extensions from their conditional integral, even if the field-law support is constrained. A scalar metric (1+beta|S_e|)/(C_0 beta^2) also suffices if the corresponding weighted inequality can be proved. Neither inequality is asserted for the actual sigma_z. More generally the integrated form of this estimate with common M suffices; no worst-case over zero-probability z is needed.

The exact metric charge of section 2 then gives V(h)<=M W(h). Combining section 1 identities yields BOTH
$$
\|E[h|R_\infty]-P_Rh\|^2\le\frac{M}{1+M}\|Q_Rh\|^2,
\qquad I-K\succeq\frac1{2(1+M)}Q_R .
$$
This identifies an energy-weighted susceptibility bound for the random environment, rather than an assumption that the conditional hidden chains mix. Unlike directly requiring a cutoff-independent history fraction gamma<1, we can use the second inequality with growing M. If M(a)=o(1/a) uniformly in spatial volume along the actual stationary chart, physical-time amplification in PR 1478 with delta=1/[2(1+M)] gives fine loss tending to one and relative Schur charge tending to zero at fixed positive physical T. Indeed n delta diverges for n a->T. Even M(a)<=C/a permits n delta bounded above the golden-ratio sufficient threshold by choosing fixed T sufficiently large. This gives a precise target in the physical time units without a numerical bare slope assumption. Independent coarse coercivity and phase-compatible transfer are still necessary. The original comparison is only for this independent H, not for the full complement of a fixed physical-size block graph.

An exact necessary collective test for V<=M W on the stationary law is obtained from additive physical observables h_z=sum_e c_e(z) W_e(z,U_e), where W_e is a bounded real gauge-invariant local loop function and coefficients are invariant and measurable. With m_e=E_nuSe W_e, v_e=Var_nuSe W_e, product independence gives conditional W_z= sum_e c_e^2 E_sigma v_e, while V_z=c^T Cov_sigma(m)c. For uniform conditional comparison the covariance matrix of the latent loop means must be dominated by M diag(E_sigma v_e). If the integrated comparison holds for every z-dependent invariant choice, it gives the same form inequality on accessible invariant coefficient functions, with localization on invariant z-events. The matrix on its own does NOT suffice for nonlinear collective observables. The metric criterion above handles those. Marginal estimates on each field or plaquette cannot bound the operator norm of this collective covariance, since coherent off-diagonal entries can add over the hidden set.

## 4. Coherent weak-angle histories: actual conditional Wilson test, artificial mixing

Use exactly the independent hidden set of PR 1488: on the even spatial torus side l>=4, hidden x-links start at even y and z, r=l^3/4. Consider the finite five-layer path -2,-1,0,1,2 with both full endpoint configurations fixed to identity and retained midpoint configuration z all identity. Evaluate the conditional laws at two retained histories, with every other retained direction (y,z) identity. History 0 has retained x-links identity throughout. History 1 sets every retained x-link at times -1 and +1 to q_theta=(cos(theta/sqrt(beta)), sin(theta/sqrt(beta)) e_1), with theta=17/4; at time 0 and endpoints all retained links identity. These are genuine configurations, not assignments of mutually incompatible plaquette fields. For each hidden link the four opposite x-links in its xy/xz plaquettes are retained. With the other links identity, the four oriented staples at t=-1,+1 are q_theta; at t=0 they are identity. All lines have the same retained fields, and no spatial plaquette contains two hidden links. Thus conditional on either history and endpoints the actual hidden paths are independent and identically distributed.

For one line q_t, t=-1,0,1, the exact conditional law, apart from constants, is proportional to
$$
\exp\left[\beta\sum_{t=-2}^{1}q_t\cdot q_{t+1}+4\beta\sum_{t=-1}^{1}q_t\cdot w_t\right]\prod_{t=-1}^{1}d\omega(q_t),
$$
where q_-2=q_2=1, w_0=1, and w_-=w_+=1 or q_theta according to history. This follows by direct source action factorization; retained-only action and fixed endpoint psi factors cancel from each normalized conditional law. The specified histories/endpoint values are evaluations of continuous conditional densities, not positive-probability point events.

We take an EXPLICIT TEST MIXTURE of the two conditional laws with a common binary label of probability 1/2. These weights are imposed for the falsifier, not derived from the stationary marginal of the retained histories. This is a counterexample to inferring volume-uniform history control from the conditional kernel estimates and small local fluctuations ALONE. It is NOT a counterexample to the sought inequality under the true Wilson history weights.

Use geodesic coordinates q_t=exp(x_t/sqrt(beta)), x_t in R^3 with norm <pi sqrt(beta); Haar has radial Jacobian proportional to beta^(-3/2) [sin(|x|/sqrt(beta))/(|x|/sqrt(beta))]^2. For fixed theta, Taylor expansion on compacts of the nonnegative energy beta[sum(1-q_t dot q_(t+1))+4 sum(1-q_t dot w_t)] gives
$$
\tfrac12\sum_{t=-2}^{1}|x_t-x_{t+1}|^2+2\sum_{t=-1}^{1}|x_t-b_t|^2,
$$
where x_-2=x_2=0, b_0=0, b_-=b_+=0 or theta e_1. For domination, Euclidean chord distance obeys |q-1|<=|q-w|+|w-1| and |q-1|>=2|x|/(pi sqrt(beta)); also |w-1|<=theta/sqrt(beta). The four spatial anchors imply beta energy >=c sum |x_t|^2-C theta^2 with positive absolute c and finite C, by the squared triangle bound. Temporal terms are nonnegative. The scaled Haar Jacobian is bounded and tends to one up to constant. Dominated convergence of normalized density and every fixed polynomial moment follows, uniformly in hidden-set size at the single-line level because the conditional single-line law is identical on all selected lattices. No full Wilson weak-coupling Gaussian assumption.

The limiting precision for each color component is
$$
L=\begin{pmatrix}6&-1&0\\-1&6&-1\\0&-1&6\end{pmatrix},
$$
and the linear source in the chosen direction is (4 theta,0,4 theta) or zero. The midpoint variance per component is 3/17 and midpoint mean is 4 theta/17=1 in that direction for history 1, zero for history 0. The nonshared spatial plaquette containing the hidden link at time 0 has normalized real trace q_(0,0), because the three retained edges are identity. Thus W_e=2 beta(1-u(U_p)) is a genuine gauge-invariant loop observable and tends to |x_0|^2 in law and moments (bounded by |x_0|^2 in the scaled coordinates). Its limiting means are 9/17 and 26/17, and variances 54/289 and 258/289, respectively, by Gaussian square-norm moments. This observable does not rely on a gauge-dependent imaginary component.

For the collective midpoint average W_bar=r^-1 sum_e W_e, conditional independence gives within-history variance equal to the single-line variance divided by r. Under the test mixture of the two histories the between-history variance is the squared difference of their means divided by four. Therefore as beta->infinity with fixed r, the fraction of variance explained by the common history tends exactly to
$$
\frac{1/4}{1/4+156/(289r)}=\frac{289r}{289r+624}.
$$
In a joint limit with beta->infinity and any r->infinity, this fraction tends to one: for sufficiently large beta the per-line means differ by at least 1/2 and their variances are bounded by a common constant, independently of r. The conditional kernel and its moments have no hidden dependence on r. The two histories differ by O(beta^-1/2) angles in the retained geometry. The anchor domination and Gaussian moment convergence imply O(beta^-1) mean deficit on each hidden-incident spatial or temporal plaquette; the retained-only plaquettes are deterministic with deficit O(beta^-1) as well, including the endpoint temporal links. Thus marginal small local energy and conditional tensorization cannot alone exclude almost complete collective reconstruction from nearby retained histories. The same warning applies to bounds on the number of frustrated links or pointwise covariance of a single hidden link. The actual conditional field and history mixing weights must be controlled. A positive-weight claim about these two coherent boundary patterns would require new analysis of their actual probabilities. In particular no inference about the physical mass gap from the artificial mixture is made.

### Actual relative density of the two pinned retained histories

The artificial equal weights above can be tested against the actual conditional path density, rather than left as an unsupported picture of typicality. Keep full endpoints at identity and retained midpoint z at identity. View the retained interior history as the variable, with the hidden paths integrated out. Write I_theta(beta) for the single hidden-line integral with exponent minus beta times its nonnegative spatial and temporal deficits, including four spatial anchors at each interior time and four temporal edges. It differs from the exponential expression in section 4 only by a constant independent of theta. The reference is theta=0. Every retained-only spatial plaquette has zero deficit in both histories: if it contains x-links both are retained and equal, while the other directions are identity. There are exactly 3r retained x-links, each with four temporal edges connecting the prescribed alternating values 1,q_theta,1,q_theta,1. Hence the exact ratio of the actual conditional retained-history densities relative to the same product Haar measure is
$$
\frac{p_\beta(\text{history }\theta)}{p_\beta(\text{history }0)}
=e^{-12\beta r(1-\cos(\theta/\sqrt\beta))}
\left(\frac{I_\theta(\beta)}{I_0(\beta)}\right)^r.
$$
The endpoint ground-state and spatial factors, retained midpoint terms and conditional normalization cancel. This is a pointwise ratio of continuous conditional densities, not the ratio of probabilities of singleton histories.

The dominated Laplace calculation above also gives the ratio of the hidden partition integrals. Their Gaussian precisions are identical. In the displaced direction the quadratic energy is (1/2)x^T L x - b^T x +4 theta^2 with b=(4 theta,0,4 theta). The minimizing x=L^-1 b=(12 theta/17,4 theta/17,12 theta/17); the minimum is 4 theta^2-(1/2)b^T L^-1 b=20 theta^2/17. Thus I_theta/I_0 tends to exp(-20 theta^2/17). Including the retained temporal action yields
$$
\lim_{\beta\to\infty}\frac1r\log\frac{p_\beta(\text{history }\theta)}{p_\beta(\text{history }0)}
=-\frac{122}{17}\theta^2.
$$
This limit is uniform in the size of this selected hidden set, because the exact per-line expression has no r dependence. For theta=17/4 the coefficient is -1037/8. In particular for any fixed nonzero theta and sufficiently large beta, the specified shifted coherent history has conditional density exponentially suppressed in r relative to the reference. This is a genuine energy cost of this coherent disturbance in the pinned chart, not a consequence of artificial mixture weights. The mixture test demonstrates information amplification IF both histories carry substantial weight; the actual relative density calculation exhibits a mechanism suppressing that possibility for this precise pair of pinned patterns. Neither result estimates the total mass of neighborhoods of histories, their entropy, a different endpoint environment, or the stationary conditional susceptibility. In particular a pointwise density ratio cannot prove a uniform Poincare inequality. The remaining task is a free-energy and covariance estimate on the true mixing law, including competing coherent configurations and their entropy.

Exact-head replay at 8c902f77182f62e09e8e58ed8e9ef0f4b2ca74b0, CONTROL 8e2f618004f1441b91bfb113518cd4b7, SHA256 2107d3b4e56a9065b74fea92ff6f0fb94e47ff916faa35785a42186b670b3fe7: five exact retained-only incidence enumerations, 12r retained temporal factors, exact hidden minimum 20 theta^2/17 and total coefficient 122 theta^2/17.

## 5. Exact checks, limits and proof debt

CONTROL replay d17667e13f5942bea267c1d320583990, SHA256 fe6d1d1a5e6bf9569f8ba27416a65dba4b30e30a82821bfa8a076405e28a8b9a: 80 exact rational product score projection tests, nine Bernoulli finite-mixture variance controls and five Gaussian bridge coefficient controls. The latter simpler two-field tests are algebra diagnostics, not the retained-history construction. CONTROL replay 6a446d2bb42a484b8df1d2b243e789d4, SHA256 17548f4ad026db741b4f7215001f082cbb5f44f3d2a648fb3c99f0b5d4c0a91e: five actual lattice geometry checks of the four retained opposite links and seven exact rational collective conditional variance ratios, including the derived three-layer precision and linear source. These are finite algebra and incidence checks, not simulations of the true Wilson stationary marginal or independent proof reviews.

| Obligation | Disposition |
|---|---|
| Actual stationary hidden mixture | Exact with sigma_z conditional law of the six-staple fields given instantaneous retained links |
| Uniform hidden-volume score budget | Proved for attainable conditional predictors |
| Environmental weighted variance | OPEN: actual collective variance constant M(a)=o(1/a), or O(1/a) with sufficiently long fixed physical time |
| Coherent history obstruction | Proved for a test mixture of actual conditional paths, not actual stationary weights |
| Full physical coarse projection | OPEN: independent H only, no successive-color closure |
| Coarse physical infrared coercivity | OPEN |
| Phase-compatible transfer | OPEN |
| Physical mass gap | OPEN |

Trust quartet: proved exact stationary mixture, variance and covariance metric identities, sufficient energy comparison and coherent conditional-history asymptotics; checked rational projection algebra and incidence on refreshed exact base; open actual conditional field-law susceptibility, complete physical blocking, infrared coarse loss, external phase correspondence; independent scrutiny before promotion. No controller or certification change.

Next bounded target: derive an actual collective covariance or susceptibility estimate for sigma_z (or for the attainable predictor class) with the retained instantaneous boundary held fixed. The temporal staples are drawn from the actual adjacent-slice conditional law, not independent prescribed fields. Exploit the stationary two-sided factorization given X_0 and the retained Wilson action, track any induced coherent field covariance through the ground-state conditional distribution. Test if the necessary additive covariance matrix estimate can be established uniformly in the physical-volume limit, before extending to nonlinear predictors. Avoid assuming a uniform latent Poincare inequality without proof. A further fixed-patch conditional example alone does not advance this obligation.

Refreshed replay base 665c88965c7148126b0a306935a311ee21dec667, one intervening NS-only work package, no YM dependency changes. CONTROL ba17a74ecc7249d5a43c2225cc246796, SHA256 e3b1168a3308a67c015bdf04650bbf0911e84d2a17d0c19a947ed7a5673b02e5: fresh 80 score projections, 9 finite mixtures, 5 incidence budgets, 12 Gaussian ratio checks, and 32 exact two-sided vector conditional covariance identities. Admission branch base 97d6dc5707edc7d3f7a32f20997429dc28dd1e48; compared subsequent two HC-only commits, no changed YM scientific hypotheses or dependencies.
