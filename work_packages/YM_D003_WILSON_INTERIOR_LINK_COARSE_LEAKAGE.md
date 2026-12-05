# YM-D003 — exact Wilson interior-link decimation and three-time coarse leakage

| Field | Result |
|---|---|
| Result status | Proved exact interior-link marginal factor, local Hessian and microscopic worst-case influence obstruction; typical alignment under the periodic Wilson law; exact three-time leakage identity |
| Conditional on | SU(2) fundamental normalized trace Wilson action, nondegenerate four-dimensional cubic lattice (side at least four); for temporal-slab identities, actual ground-state stationary transfer and fixed gauge-invariant coarse map |
| Strongest supported claim | Local elimination creates a coupled staple potential with nonvanishing rescaled mixed curvature even at typical weak-coupling alignment; worst-case single-link total-variation influence tends to one. The coarse/fine budget is a positive three-time Gram discrepancy, without assuming a Markov coarse process. |
| Not claimed | Complete blocked Wilson measure, continuum phase identification, uniform physical-time contraction, failure of every local influence method, spectral gap, novelty or certification |
| Support route | Exact finite-lattice integration, analytic estimates, negative result, finite regression checks |
| Foundation | Haar SU(2) as uniform S^3, compact-integral differentiation, stationary reversible physical transfer, conditional expectation |
| Certification | Provisional native research; no independent certification |
| First executable step | Estimate three-time coarse Gram discrepancy and diagonal losses for the actual multiscale law with averaged rather than worst-case microscopic influence; retain phase/temporal boundary bridge. |

Derivation base grandchallenge/MATHSOLVE@dae3ce8f3768cd70997f6fb9f0ee06ceb9248414. Consumes PR 1455, bfc80fde64ea4ad928a7ead33c106c2a3b7071f8, GAP-04/05. Reopened protected proof and external release [PublicWilson.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean), definitions plaquette, wilsonEnergy, wilsonLaw. Source uses 1 minus real trace divided by representation dimension; for fundamental SU(2) chart use u(U)=Re Tr(U)/2. Identification of the actual selected group representation beyond this chart and full Lean replay remain separate. No controller or certification change.

## 1. Actual local Wilson marginal

On a four-dimensional periodic cubic lattice of side >=4 choose a spatial link e. It occurs once in each of six distinct plaquettes, two temporal and four spatial. With all other links fixed, orient the six three-edge paths s_j from the starting to ending vertex of e so the incident plaquette contribution is 1-u(U s_j^{-1}); reversal preserves the real trace. Identify SU(2) with unit quaternions, u(U s^{-1})=U dot s. Set m=6 and S=sum_j s_j in R^4. The action decomposes exactly as H=H_rest+m-U dot S. Integrating U in the Boltzmann density replaces the six plaquette factors by
$$
e^{-m\beta}Z(\beta|S|),\qquad
Z(t)=\int_{S^3}e^{t x_0}\,d\omega(x)
=\frac{2I_1(t)}t
=\sum_{n\ge0}\frac{t^{2n}}{4^n n!(n+1)!}.
$$
Here omega is normalized Haar, Z(0)=1. The last expression follows from the marginal density (2/pi)sqrt(1-x_0^2) on [-1,1] and even moments (2n)!/[4^n n!(n+1)!]. No approximation, truncation or coupling fit is used. Gauge transformations rotate all staples and U by the same orthogonal left/right quaternion multiplication, leaving |S| invariant. The induced action m beta-log Z(beta|S|) depends jointly on the boundary paths.

For stationary transfer T=M_w K_el M_w with normalized Haar electric kernels, lambda_0 largest eigenvalue and positive normalized ground state psi, the n-step ground-state slab law has density lambda_0^(-n) psi(x_0) psi(x_n) prod_{j<n} T(x_j,x_{j+1}) with respect to product Haar. Endpoints may instead be fixed. In temporal gauge the temporal staples on an interior layer are corresponding links at adjacent times; spatial plaquette factors there have full weight (two half weights). The local formula applies with boundary factors untouched. Gauge averaging acts trivially on invariant boundary functions; equivalently use ungauge-fixed path formulation. It does NOT apply directly to endpoint integration containing psi. The reviewed periodic time/phase boundary to this stationary chart is GAP-03.

For interior links such that no plaquette contains two of them, conditional integration factors as the product of these local factors, keeping all other links fixed. This is genuine partial layer decimation, not the closed law of all coarse block holonomies: adjacent-link elimination induces new interactions. If four spatial staples sum to zero, the remaining factor, with the normalizing constants of two electric kernels included and the constant spatial weight separated, is k_beta*k_beta of the two temporal holonomies, with Peter-Weyl eigenvalues r_j(beta)^2 by Schur orthogonality. This is a special conditional patch; the actual spatial sum is generally nonzero. Replacing all factors by two-link convolution would discard magnetic interaction.

## 2. Local differential response

F(S)=log integral exp(beta U dot S)dU. Under normalized conditional nu_S, compact differentiation gives grad F=beta E[U], Hess F=beta^2 Cov(U). For t=beta|S|>0, n=S/|S| and A(t)=Z'(t)/Z(t),
$$
\nabla^2 F=\beta^2 A'(t)nn^T+\frac{\beta A(t)}{|S|}(I-nn^T).
$$
At S=0 it is beta^2 I/4 by Haar symmetry. For distinct staples varied along tangents v,w, their mixed derivative of F is v^T Hess F w; independent paths have no mixed second derivative in S. The action has opposite sign. At six aligned staples take a common unit tangent v. The mixed derivative of F for the temporal pair is beta A(6 beta)/6. It is not suppressed relative to beta as beta grows; A(t)->1. At cancelling three staples +1 and three -1, common tangents exist and the mixed derivative is beta^2/4. Both configurations are realizable by choosing the distinct opposite parallel link in each staple path while holding other links fixed. Derivatives on staple spheres are along smooth curves with these velocities. Dividing mixed curvature by beta gives the interaction in weak-coupling angle units beta^(-1/2). A termwise vanishing rescaled coupling assumption for this local patch is false.

Let y=1-U dot n in [0,2]. Its tilted density is proportional to sqrt(y(2-y)) exp(-t y). For t>=1 the normalizer is at least c t^(-3/2) by integrating [0,1/t]; the j-th numerator is at most C_j t^(-j-3/2) by extension to infinity. Thus E[y^j]<=C_j t^-j, A(t)=1-O(1/t), 0<=A'(t)=Var(y)<=C/t^2. In particular ||Hess F||<=C beta/|S| for t>=1, always <=beta^2 by covariance of unit vectors. Uniform in other links.

## 3. Failure of microscopic worst-case influence

Hold five staples equal to 1; change the sixth from +i to -i (unit imaginary quaternion). Realize this by changing only its opposite parallel link, not by postulating incompatible plaquettes. Conditional directions n_+=(5,+1,0,0)/sqrt(26) and n_-=(5,-1,0,0)/sqrt(26) have same t=beta sqrt(26). E[|U-n|^2]=2(1-A(t))<=C/t, so each conditional concentrates at its direction. Event U_1>0 has probabilities tending to one and zero respectively; Markov's inequality gives error O(1/beta). The single-neighbor total-variation influence coefficient is at least 1-C/beta. The construction applies to each of six distinct opposite links. Ordinary unweighted worst-case Dobrushin row sum for raw link Gibbs conditionals is at least 6(1-C/beta), so cannot be <1 on the running weak-coupling trajectory. This refutes that microscopic conditional scheme, not the physical transfer spectrum; gauge quotient, averaged or multiscale influence and other contraction mechanisms are not refuted. No inference from sampling to physical time.

## 4. Typical alignment under the actual periodic Wilson weight

Use the full isotropic periodic fundamental SU(2) Wilson law on the four-dimensional torus, not a ground-state boundary. Write H=sum_p(1-u(U_p)), N_e=4V and N_p=6V for V sites. Let Z_full(beta)=integral exp(-beta H) product Haar. For beta>=1 restrict each link to the Euclidean quaternion ball of radius beta^-1/2 about 1. Its Haar probability is >=c beta^-3/2 uniformly (local smooth S^3 area density). Inverse and unit quaternion multiplication are isometries; telescoping a four-link product gives |U_p-1|<=4 beta^-1/2 and 1-u(U_p)=|U_p-1|^2/2<=8/beta. Thus
$$
Z_{full}(\beta)\ge e^{-8N_p}(c\beta^{-3/2})^{N_e}.
$$
Since H>=0, d log Z_full/d beta=-E_beta H and its second derivative is Var_beta H>=0. In particular -log Z_full(beta)=integral_0^beta E_t H dt>=beta E_beta H. Translation and coordinate symmetries give equal expected deficits for every plaquette, hence
$$
E_\beta[1-u(U_p)]\le C\frac{1+\log\beta}{\beta}
$$
with C independent of lattice side. This energy-density bound is not an exponential tail bound and is not established here for the ground-state chart.

For any link e with six unit staples, S=sum_j s_j, U dot S<=|S|. Therefore
$$
0\le 6-|S|\le\sum_{p\ni e}(1-u(U_p)).
$$
Under the periodic Wilson law, E[6-|S|]<=C(1+log beta)/beta and Pr(|S|<=3)<=C(1+log beta)/beta, uniformly in side length. For S nonzero, n=S/|S|, sum_j |s_j-n|^2=2(6-|S|). These are gauge-invariant alignment statements despite random n. On |S|>3 the Hessian bound of section 2 gives ||Hess F||<=C beta; on its complement use beta^2. Thus E||Hess F||<=C beta(1+log beta). No summability of the total number of bad links or small influence at a physical blocking scale follows.

Consider the mixed derivative of F with respect to the two temporal staples along a common unit v perpendicular to both staples and S. Such v exists in R^4, since at most three vectors span a subspace. Each direction is a legitimate tangent, so mixed derivative divided by beta equals A(beta|S|)/|S| for S nonzero (beta/4 when S=0). As beta grows, uniformly in lattice sizes, |S| tends to 6 in probability by the deficit estimate. On |S|>3, A(beta|S|) tends uniformly to one. Hence the rescaled mixed derivative tends to 1/6 in probability. A vanishing mixed-curvature bound even in probability for these staple directions under the actual periodic Wilson weight is false. This is NOT a lower bound on predictive leakage of gauge-invariant coarse states: holonomy-observable derivatives, averaging and remaining link correlations could cancel or absorb this interaction. The energy estimate does not automatically transfer to a ground-state boundary or assessed phase hierarchy.

## 5. Exact three-time coarse leakage diagnostic

Return to stationary reversible ground-state transfer K of GAP-04/05, on the physical space L2(pi) with pi=psi^2 Haar (or gauge quotient). K is positive self-adjoint Markov; K^n represents n physical lattice time steps, not a Gibbs sampler. Let X_-, X_0, X_+ have stationary joint law at times -n,0,+n. Conditional on X_0, X_- and X_+ are independent with same transition K^n by reversibility. Let C(X) be a gauge-invariant coarse variable, P conditional expectation onto C and Q=I-P on centered space. Set A_n=P K^n P, B_n=Q K^n P, A_{2n}=P K^{2n}P. The identity
$$
A_{2n}-A_n^2=B_n^*B_n\succeq0
$$
follows by inserting I=P+Q. For centered coarse f in L2(pi_c),
$$
\langle f,(A_{2n}-A_n^2)f\rangle
=E\left|E[f(C(X_+))\mid X_0]-E[f(C(X_+))\mid C(X_0)]\right|^2.
$$
This equals E Cov(f(C(X_-)),f(C(X_+)) | C(X_0)), conjugating the first argument for complex f. The fine midpoint makes past and future independent; total conditional covariance leaves the variance of their common predictor. No coarse Markov property is assumed. If the coarse process were Markov at step n, discrepancy would vanish. The operator norm of the discrepancy is precisely ||B_n||^2.

For a finite coarse list f_1,...,f_k, let G be its stationary centered Gram, J_2n its two-time Gram at separation 2n, and M the Gram of E[f_i(C(X_+))|C(X_0)]. Then B_n*B_n has Gram J_2n-M on the test list. Do not substitute squared compression to the test-list span for M: unless invariant under A_n, the former underestimates M and overestimates leakage. True conditional predictors may be infinite-dimensional. An actual lower bound on J_2n-M can falsify a candidate leakage budget; uniform upper bounds across dense coarse domain can establish it. A finite test cannot certify the latter.

Since 0<=K^n<=I, K^{2n}<=K^n, hence
$$
0\preceq B_n^*B_n\preceq A_n-A_n^2.
$$
This generally does not give strict Schur budget b^2<delta_c delta_f; it allows leakage comparable with diagonal loss. Next target is a stricter joint estimate relative to actual diagonal losses, at n(a)a->T in physical units. A one-link Hessian is not this operator. Section 1 supplies exact elimination factors for the path law without global magnetic volume comparison; energy-weighted gauge-invariant multiscale integration remains needed. Endpoint psi and phase selection cannot be dropped.

## 6. Disposition, falsifiers and next obligation

| Node | Outcome |
|---|---|
| GAP-04/local patch | Exact six-staple partial marginal and independent-set decimation; overlapping elimination and complete coarse holonomy law open |
| GAP-04/microscopic influence | Unweighted worst-case raw-link Dobrushin criterion fails at weak coupling; typical rescaled mixed curvature tends to 1/6, not zero |
| GAP-05/leakage | Exact positive three-time Gram discrepancy and conditional variance interpretation; quantitative uniform bound open |
| GAP-03 | Periodic/ground-state phase-compatible Gram transfer open |
| GAP-06 | No physical gap conclusion |

Replay CONTROL a33a95bc43e84c199b9db45019db3fbd, output SHA256 e268c0cc4844b3d18760f91d663210a79959f92003abb91439b60f0cb070c688. 256 exact rational unit-quaternion staple identities; six rational series enclosures for beta=1,2,4,8,16,32 with exact interval widths <10^-30; zero-staple Haar covariance 1/4; 100 rational reversible four-state compression/leakage identities. Series truncation N=240, monotone ratio for remaining differentiated positive terms gives geometric tail enclosure. Floating print widths may underflow to zero; exact rational comparisons do not. First replay f40eae1ccd8040fca16f9fc58fe160fe failed at beta=32 because 100-term enclosure was too loose, not because the identity failed; corrected and rerun. Regression checks are not independent proof or continuum evidence.

Trust quartet: proved local integration, Hessian, raw-link influence obstruction, periodic typical alignment estimate and three-time leakage identity; checked finite algebra and coefficient enclosures; open full coarse marginal, physical-time coarse/fine contraction, leakage and phase bridge; external scrutiny before promotion.

Next executable obligation: for an explicit gauge-invariant block-holonomy map on the same fundamental SU(2) Wilson lattice, use exact interior decimation factors to derive a three-time marginal of adjacent coarse loops with fixed retained boundary. Identify induced terms at overlapping plaquettes and formulate a relative quadratic-form bound for conditional midpoint covariance rather than raw-link worst-case norm. Establish its uniform extension or identify the term defeating it. No assumption of strong coupling after blocking or substitution of a fitted local Wilson action. Any verified bound must use physical time and actual diagonal losses. Full phase-compatible bridge and gap remain open.
