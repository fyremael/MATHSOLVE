# YM-D003 GAP-05 — nested physical information budget and local Wilson fiber coercivity

| Field | Result |
|---|---|
| Status | Exact multiscale aggregate leakage identity and bound; actual volume-independent fixed-hidden-block Wilson energy comparison; quantitative continuum scaling obstruction to the bound |
| Conditional on | Positive stationary fundamental SU(2) Wilson transfer in the chart of PR 1455, retained spatial subgraph, finite lattice; phase-compatible transfer remains open |
| Strongest supported claim | All nested midpoint variance charges are paid once and bounded by the coarse physical loss. A fixed hidden link block admits a strict energy-relative Schur margin uniform in total volume and number of temporal steps, without a global bound on the ground state. Its explicit worst-case lower bound degenerates on the continuum trajectory. |
| Not claimed | Uniform strict continuum margin, scale-local summable small charges, coarse physical gap, complete phase bridge, novelty or independent certification |
| Foundation | Conditional expectation, reversible positive transfer, Haar SU(2), positive quadratic forms |
| Support route | Analytic exact identities and actual Wilson kernel comparison, rational finite checks |
| Certification | Provisional native research |
| First executable step | Control the redistribution of the remaining hidden boundary law upon one multiscale reveal, or replace worst-case fiber comparison by an actual averaged relative energy estimate uniform on growing blocks. |

Admission base 54db123490ee9be0899cde17f33349848a38a118; derivation and initial replay base 7d8f04e1bb87de4097b1a9f8950346d7019ab0c4. Compared one intervening NS-only proof commit, no YM dependency changed. Consumes PR 1461 a19816b298c28cc71aa1062f5f0eef1f4f8dc449, PR 1458 and PR 1455. Fundamental Wilson chart as in those records; external PublicWilson.lean at 3456e5e75cf8d4cd558955a5c7638fba2d68f464 specifies the plaquette trace weight and periodic family. No new identification of the selected representation or temporal boundary. No controller change.

## 1. Orthogonal budgets and the strictness obstruction

On the finite spatial graph take nested retained subgraphs R_0 subset R_1 ... subset R_m=all links. R_0 can be the union of fine paths defining a block graph; if paths are internally disjoint and their interior vertices have degree two in R_0, gauge-invariant functions of those paths are exactly functions of their ordered holonomies invariant under vertex gauge transformations at retained block vertices. This follows by gauging each path's internal edges to identity. In the general subgraph use its entire gauge-invariant algebra, not merely individual loop traces. Let pi=psi^2 Haar be the normalized stationary distribution of the positive physical Wilson transfer. Conditional expectation onto the retained raw link coordinates maps invariant functions to invariant functions because pi is invariant under vertex gauge transformations and the retained projection is equivariant. Thus restricted to physical functions it agrees with projection onto the retained invariant algebra. Let P_j be these projections and J_j=P_j-P_(j-1). The J_j are orthogonal projections with sum I-P_0. For T=K^n, n>=1, and coarse f=P_0 f, set A=P_0 T P_0 on the coarse space, B=(I-P_0)T P_0. Exactly,
$$
B^*B=\sum_{j=1}^m P_0 T J_j T P_0=P_0 T^2 P_0-A^2.
$$
Hence
$$
\sum_j\|J_j Tf\|^2\le\langle f,(A-A^2)f\rangle\le\langle f,(I-A)f\rangle .
$$
This is uniform aggregate summability on the actual stationary physical space. It needs neither patch independence nor small bare coupling. It does NOT prove summable majorants of the individual normalized operator charges uniformly in regulator or tightness of their tails. A bounded sum can move its mass to the last scale as depth increases. It does not give a strict margin relative to independently established fine coercivity. In fact with E_c=I-A,
$$
E_c-B^*B=E_c^2+P_0(T-T^2)P_0 .
$$
The ratio can approach zero on slow states; positivity alone cannot resolve this. On a two-dimensional centered space take T the projection onto the unit direction (1,1)/sqrt(2) and P_0 onto the first coordinate. Both diagonal losses are 1/2 but B=1/2 and the Schur complement vanishes. This is an algebraic falsifier, not a Wilson configuration. It can be approximated by positive contractions with strictly positive losses. For example a four-state uniform reversible Markov transfer which mixes within the two pairs of a partition, with a small global reset, has a slow centered direction; choosing the coarse partition so the slow direction has projections into both sectors exhibits the same limiting phenomenon. No claim of Wilson gaplessness follows.

## 2. Actual local conditional channel bound

Use the full-link representative of the physical finite spatial Wilson transfer
$$
T_1(x,y)=w(x)w(y)\prod_e k_\beta(x_e y_e^{-1}),
\qquad k_\beta(u)=Z_\beta^{-1}\exp(\beta\operatorname{ReTr}(u)/2).
$$
The scalar normalization of k is irrelevant here. The restriction to invariant functions implements the vertex gauge projection. Simultaneous gauge transformations commute with T_1, and strict positivity and compactness yield a unique positive ground state psi which is invariant; its norm is one in Haar L2. The Markov transform K(x,dy)=T_1(x,y)psi(y)/(lambda_0 psi(x)) Haar(dy) is stationary reversible with pi=psi^2 Haar, and positive self-adjoint because T_1 is positive. We work on invariant functions of this full-link representative. All comparisons below concern the actual stationary transfer of this chart, not a sampling chain or the reviewed periodic law before phase correspondence.

Fix a retained set R and let H be its complement of r hidden spatial links. If x,x' agree on R, then the ratios of electric kernels have log-oscillation in y bounded by 4 beta r. In quaternion coordinates each contribution to the difference of log ratios at y,y' is beta (x_e-x'_e) dot (y_e-y'_e), of absolute value at most 4 beta. The magnetic weights and psi factors independent of y cancel in this oscillation, as does psi(y). Since K(x,.) and K(x',.) are both normalized probability measures, their density ratio has inf<=1<=sup; therefore, writing epsilon=exp(-4 beta r),
$$
K(x,dy)\ge\epsilon K(x',dy)
$$
as measures. Integrate against the remaining n-1 transitions to get the SAME bound for K^n, all n>=1. No exponential-in-volume ground-state comparison or global magnetic factor is used. This inequality is conditional on identical retained raw links; it is not a comparison for arbitrary configurations with merely the same selected loop traces. The invariant subgraph projection from section 1 is the chart where it applies. If the coarse map retains fewer observables than the full invariant subgraph algebra, a separate estimate is needed.

Let X,Y denote the stationary endpoints at separation n, Z=X_R, and mu_z the conditional law of X given Z=z. Average the preceding inequality over x' drawn from mu_z. With nu_z the law of Y given Z=z, K^n(x,.)>=epsilon nu_z on the fiber, so joint conditional law of (X,Y)|Z=z dominates epsilon mu_z times nu_z. For any L2 h, variance decomposition or expansion around E[h(X)|Z] gives
$$
\mathcal E_n(h):=\tfrac12 E|h(X)-h(Y)|^2
=\langle h,(I-K^n)h\rangle\ge\frac{\epsilon}{2}\|(I-P_R)h\|^2 .
$$
Indeed on the dominated independent part, E[|h(X)-h(Y)|^2|Z,Y] is at least Var(h(X)|Z). This supplies actual fine diagonal coercivity delta_f>=epsilon/2, uniform in total spatial volume and n. The constants do not require the ground-state probability of a particular boundary to be bounded below. It is weak at large beta or r.

## 3. Strict Schur margin at fixed hidden block

Put P=P_R, Q=I-P, E=I-K^n, E_c=P E P on P-space, E_f=Q E Q on Q-space, B=Q K^n P. Since 0<=E<=I,
$$
\mathcal E_n(Ph)^{1/2}\le\mathcal E_n(h)^{1/2}+\mathcal E_n(Qh)^{1/2}
\le(1+\sqrt{2/\epsilon})\mathcal E_n(h)^{1/2}.
$$
This yields E>=kappa P E P as forms, kappa=(1+sqrt(2/epsilon))^-2>=epsilon/6. Here the form on the right is on the full space, zero on Q. For any coarse v, minimize over fine w in h=v+w. Since E_f>=epsilon I/2, the minimizer is E_f^-1 Bv and the exact loss is <v,(E_c-B*E_f^-1 B)v>. Therefore
$$
B^*E_f^{-1}B\preceq(1-\kappa)E_c .
$$
This is an actual strict relative energy estimate, volume-independent at fixed r and beta, uniform in n. No assumption of coarse coercivity is required to derive it. It does not give a positive global physical gap by itself.

There is also a direct two-sided comparison. Let p_n(x,y) be the positive transition density of K^n relative to pi, symmetric by reversibility. For two retained boundary values z,z' and full configurations x,y in their fibers, section 2 and symmetry give p_n(x,y)>=epsilon^2 p_n(x',y') for x',y' in the same respective fibers. Average over independent draws from mu_z and mu_z'. The actual joint law conditional on the two retained boundaries dominates epsilon^2 mu_z times mu_z' (because the normalizing conditional density is precisely that average). On this independent part,
$$
\mathcal E_n(h)\ge\epsilon^2[\mathcal E_n(Ph)+\|Qh\|^2].
$$
The projected energy uses the true retained two-time marginal, not a replacement transition. This yields the alternative strict Schur margin epsilon^2 and fine loss epsilon^2; use the larger established lower bound for each purpose. All these arguments remain valid on invariant functions. For r=0 there is no fine sector and the Schur estimate is vacuous.

A corresponding single terminal reveal variance estimate: condition on Z and let g(X)=E[f(Y)|X]. The mixture K^n(x,.)=epsilon nu_z+(1-epsilon) nu'_x gives g(X)=epsilon E[f(Y)|Z]+(1-epsilon) E_nu'_x[f]. Averaging nu'_x over mu_z yields nu_z. Jensen therefore gives
$$
E\operatorname{Var}(g(X)\mid Z)\le(1-\epsilon)^2 E\operatorname{Var}(f(Y)\mid Z).
$$
In particular the final martingale layer, hiding r fixed links, has an actual conditional variance charge with coefficient strictly below one. For f retained, the right hand side is (1-epsilon)^2 <f,(I-A_R^2)f>, A_R=P_R K^n P_R. This is not sufficient on its own to pay the energy-relative Schur budget; the strict result above uses the joint form and fine loss. When epsilon=1 the conditional channel is independent of the hidden coordinates and the variance is zero.

## 4. A scale-resolved sufficient criterion and exact remaining term

For the nested graph filtration of section 1 let E_j=J_j E J_j restricted to its band, B_j=J_j T P_0, E_f=Q_0 E Q_0. The exact Schur correction is B*E_f^-1 B, not the sum of separately inverted diagonal bands. If E_j>=delta_j I and on the fine space
$$
E_f\succeq \eta\bigoplus_{j=1}^m E_j,\qquad \eta>0,
$$
then inverse order gives
$$
B^*E_f^{-1}B\preceq\eta^{-1}\sum_j B_j^*E_j^{-1}B_j.
$$
Thus the actual energy-relative charge target is B_j*E_j^-1 B_j<=c_j E_c with sum c_j<=eta(1-theta), theta>0 uniform in refinement; a uniform positive inf delta_j and independent coarse gap then close the fixed-physical-time Schur criterion. Fine-band domination may be proved by weighted off-diagonal estimates as in PR 1455, but is not assumed established. The aggregate unweighted charge sum of section 1 gives no such strict weighted sum: replacing E_j^-1 by the inverse of its known lower bound can overwhelm the entire budget. This identifies the needed multiscale estimate without double counting overlapping reveal increments. A summable majorant of operator charges is a stronger target than pointwise aggregate variance summability.

Indeed, for each band j, J_j functions have zero expectation conditional on R_(j-1), so section 2 gives delta_j>=exp(-4 beta |H_(j-1)|)/2. This uses ALL hidden links in the complement, not just the new reveal. It is uniform in total lattice size only when that complement is bounded. One cannot silently substitute the size of the newly revealed block.

To locate the missing boundary term, write z for previously retained coordinates, u for the newly revealed block and o for still-hidden coordinates. Under the actual stationary law pi, with predictor g(z,u,o)=K^n f(z,u,o), put G_z(u)=integral g(z,u,o) pi(do|z,u). The j-th martingale charge is exactly E Var(G_z(u)|z), or half the expected squared difference of G_z(u),G_z(u') for two independent u,u' given z. Decompose that difference exactly:
$$
G_z(u)-G_z(u')=
\int [g(z,u,o)-g(z,u',o)]\,\pi(do|z,u)
+\int g(z,u',o)[\pi(do|z,u)-\pi(do|z,u')].
$$
The first term changes only the newly revealed block with the remainder fixed. The second transports the remaining hidden boundary distribution. Local transfer ratio estimates control the first conditional channel, but do not bound the second by the size of the revealed block. In this chart pi has density psi^2 relative to Haar; even the finite conditional marginal involves the actual ground state. Integrating local six-staple factors alone does not control this distribution. Any claimed local per-reveal estimate must bound this second term jointly with the physical energy and overlapping induced interactions, or use a proof avoiding that decomposition. No independence or Markov property of the coarse process assumed.

## 5. Continuum scaling and the exact failed route

The pinned external [ChallengeSpec.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean) WilsonRegularity.running asserts beta/log(mesh^-1) tends to a positive slope uniformly in volume index. The present fundamental chart must still be identified with the selected family (GAP-03). Along such a trajectory a->0, beta=(b+o(1))log(1/a), b>0, epsilon=a^(4br+o(1)) for fixed r>=1. The proven fine loss lower bound and strict Schur margin vanish even at r=1. With growing r(a), epsilon=exp[-4(b+o(1))r(a)log(1/a)] deteriorates further. This is failure of the GUARANTEED estimate to remain uniform, not an upper bound on the actual loss or margin. Merely iterating K over n(a)a->T preserves the same lower bound, not an amplified one, because projections do not commute with K and no independent refresh across steps has been proved.

The raw conditional row log-oscillation 4 beta r is attainable: on each changed link take antipodal x,x' and antipodal y,y' aligned to their difference. Magnetic and ground-state factors cancel in the four-point log ratio. This is a raw-coordinate worst-case obstruction, not a proof that gauge-invariant or averaged estimates saturate it. No global magnetic factor is needed, but the local worst-case exponent cannot be removed just by improving the algebraic summation. At a physical block with many fine links, these charges are not known to be summably small.

Therefore the next proof attempt must move from worst-case pointwise kernel ratios to an energy-weighted conditional variance estimate for the actual averaged retained boundary law, or a different nonperturbative method. The exact unweighted budget is closed; the needed uniform strict weighted budget remains open. Do not infer a physical mass gap from it.

## 6. Actual stationary weak-coupling energy-density bound

There is a useful way to move toward averaged estimates without passing from the periodic time trace to the ground state by an unproved phase limit. Work directly in the finite-spatial stationary chart on a periodic cubic spatial lattice of side >=4. Use the unnormalized electric weights exp[-beta(1-u(x_e y_e^-1))]; this only rescales T_1 and lambda_0 and leaves K and pi unchanged. Write the kernel as exp(-beta V(x,y)), where
$$
V(x,y)=\tfrac12 H_{sp}(x)+\tfrac12 H_{sp}(y)+\sum_e(1-u(x_e y_e^{-1})).
$$
Here H_sp is the spatial Wilson energy. V>=0. At beta=0 the kernel is the constant one and lambda_0=1. For each beta>=0, compactness and strict kernel positivity give a simple top eigenvalue with normalized positive eigenfunction. The variational characterization may restrict to nonnegative real trial functions because replacing a vector by its modulus cannot decrease the quadratic form. For each such trial vector its quadratic form is a positive Laplace integral, log-convex in beta by Holder. The supremum remains log-convex. Thus log lambda_0 is convex; analytic dependence of this simple isolated eigenvalue, or ordinary differentiable eigenvalue perturbation, gives
$$
-\frac{d}{d\beta}\log\lambda_0(\beta)
=\frac{1}{\lambda_0}\int\psi(x)\psi(y)V(x,y)e^{-\beta V(x,y)}\,dx\,dy
=E_{stat} V(X,Y).
$$
The integrals are in normalized product Haar. No derivative of psi remains by normalization and the eigenvalue equation. The expectation is with the actual stationary one-step joint law.

For beta>=1 take the set D of spatial configurations whose every link is within Euclidean quaternion distance beta^-1/2 of 1. Its Haar measure is at least (c beta^-3/2)^{N_e}, with c>0 independent of volume. For x,y in D, every spatial plaquette deficit is <=8/beta by telescoping its four unit quaternion factors and using 1-u(U)=|U-1|^2/2. Each temporal deficit is <=2/beta by the two-link distance bound. With N_p spatial plaquettes and N_e spatial links, V(x,y)<=(8N_p+2N_e)/beta. The normalized indicator 1_D/sqrt(Haar(D)) is an admissible trial function on the full link Hilbert space. It need not be gauge invariant: the full positive top eigenvalue equals the physical top eigenvalue by uniqueness and gauge symmetry, as established in section 2. The Rayleigh quotient yields
$$
\lambda_0(\beta)\ge e^{-8N_p-2N_e}(c\beta^{-3/2})^{N_e}.
$$
Convexity and lambda_0(0)=1 imply beta E_stat V<=-log lambda_0(beta). Since N_e=N_p=3V_sites on the cubic spatial torus, translation and cubic axis symmetries make the spatial plaquette means equal and the temporal link plaquette means equal within their own classes. Stationarity gives E_stat V=E_stat H_sp(X)+sum_e E_stat[1-u(X_eY_e^-1)]. Both terms are nonnegative. Consequently each of those two plaquette classes has the bound
$$
E_{stat}[1-u(U_p)]\le C(1+\log\beta)/\beta
$$
uniform in the total spatial volume. Here temporal plaquettes use the full-link temporal-gauge stationary representative; the trace is invariant under the remaining simultaneous gauge action. This establishes typical local alignment in the actual stationary chart, not just in the periodic four-torus law. It is not an identification of the assessed phase with this chart.

In particular for a hidden single spatial link e, choose one adjacent spatial plaquette whose other three links are retained, and denote its oriented staple by s(z). Given Z=X_R, independent X_e,X'_e from the same conditional fiber satisfy
$$
E|X_e-X'_e|^2\le 4 E|X_e-s(Z)|^2
\le C(1+\log\beta)/\beta.
$$
The first inequality follows from the squared triangle bound (indeed a factor 2 is possible by the conditional variance identity). The second follows from the spatial plaquette deficit bound. For a fixed independent hidden set for which every link has such a retained staple, summing this inequality gives C r (1+log beta)/beta; no independence of hidden link draws within a fiber is required, only independent whole-fiber draws. The pointwise log-oscillation between two such draws is at most 2 beta sum_e |X_e-X'_e| by section 2, so its expected upper bound is C r sqrt(beta(1+log beta)). This improves the scaling of the worst-case estimate in expectation, but is not uniformly bounded and cannot be substituted into an L2 operator comparison.

These are actual averaged local inputs. They do not bound the remaining-hidden-law transport term in section 4 or the normalized energy of arbitrary coarse observables supported on rare boundaries. Even a small probability of a bad configuration cannot be multiplied by an unrestricted L2 observable without further conditional or energy control. The finite stationary chart now provides two separate estimates: strict pointwise fiber coercivity with deteriorating constant, and volume-uniform typical alignment with no strict uniform operator margin. The next task is to combine energy-weighted bad-boundary control with the actual conditional variance decomposition, rather than simply use typicality as uniform mixing.

## 7. Evidence, dispositions and next obligation

Replay CONTROL 5a4f2d06a0a04f39bf2bc1dc0390408f, output SHA256 e8ec64900e00eb0f693af484a86f3ee97fd5a3d441b36e0c9b0a9e85c6ffac71: 256 exact rational quaternion four-point log-ratio bounds, 48 rational positive reversible operators with nested projection, minorization, energy-form and two-sided comparison tests, plus exact zero-margin falsifier. These are algebra regression checks, not a numerical Wilson sample, continuum evidence or independent proof. Source running clause readback CONTROL 1b2b2c0199c04f74a31c609e715cb800. The stationary variational bound is an analytic derivation from the specified actual kernel.

| Node | Disposition |
|---|---|
| GAP-05 aggregate variance | exact bounded sum, no double counting |
| GAP-05 relative weighted sum | open; fine-band domination and uniform strict charge estimate needed |
| GAP-05 fixed hidden fiber | actual strict Schur margin and fine coercivity at finite beta,r; independent of total volume and n, not cutoff-uniform |
| GAP-05 stationary alignment | volume-uniform average spatial/temporal plaquette deficit; no rare-state operator control |
| GAP-04 | independent coarse coercivity open |
| GAP-03 | source family and phase-compatible physical Gram transfer open |
| GAP-06 | physical gap open |

Trust quartet: proved exact aggregate identity, conditional Wilson transfer ratio and energy comparisons, relative band criterion, exact boundary transport term, stationary energy-density estimate; checked rational algebra and source running clause; open uniform strict multiscale energy budget and phase/physical gap; independent scrutiny required before promotion.

Next bounded target: derive an energy-weighted bound on the actual boundary-law transport contribution for a nested block reveal, using the stationary plaquette deficit and fine fiber coercivity without converting typicality into a uniform assertion. In particular test whether a local conditional energy inequality can control observables concentrated on bad plaquette sets with a scale-summable charge, and account for the full ground-state conditional law. If a necessary estimate is equivalent to the desired physical gap, expose that circularity. No further isolated patch examples; no assumed global clustering, uniform conditional mixing or strong-coupling endpoint. No independent certification or controller change.
