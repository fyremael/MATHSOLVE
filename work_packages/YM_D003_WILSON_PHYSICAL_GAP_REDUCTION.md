# YM-D003 — canonical Wilson physical mass-gap proof-seeking reduction

| Field | Result |
|---|---|
| Result status | Continuum physical Gram criterion proved; conditional block coercivity/transport criterion proved; actual finite SU(2) Wilson electric-transfer estimate proved in a specified spatial graph chart |
| Strongest supported claim | Gap is equivalent to a contraction at ONE fixed positive physical time on a dense centered physical domain. Gauge-invariant electric transfer has a loop-support improvement, but global magnetic comparison loses volume uniformity. |
| Conditional on | Assessed Wilson existence interface, phase-compatible OS Gram convergence; for finite transfer comparison finite spatial graph without loops/parallel edges, SU(2), isotropic Wilson weights, ground-state temporal boundary |
| Not claimed | Actual uniform physical-time contraction, phase bridge, continuum limit replay, nonperturbative coarse coercivity, novel literature result, physical mass gap or certification |
| Support class | Analytic reductions, actual finite-lattice bound and exact finite falsifiers; no independent certification |
| First executable step | On the SAME Wilson family, derive the joint law of coarse spatial Wilson holonomies on two time slabs, with a local rather than extensive magnetic comparison; bound coarse contraction and residual predictive leakage at fixed physical time. |

Derivation base 65f32d165644a34c1d1a05d55bae73aeefa76daa. Source identities and scope in companion YM_D003_MRS_SPINE_WILSON_RECONCILIATION.md. Canonical proof-seeking sequence: source/target lock; smallest exact obligation; proof/falsifier; separate adversarial and referee scrutiny; reproducible evidence; protected admission and readback; next obligation. This is research under explicit user direction, not a new certification route.

## 1. Falsifiable physical target

Fix the reviewed Wilson family C for one simple group (SU(2) first), a specified refinement and pure phase xi with its reconstructed positive Hilbert space H_xi, cyclic vacuum Omega, time translation semigroup exp(-tH) with H>=0. Write P0 for the vacuum projection; if kernel(H) is larger than vacuum span, the centered contraction below must fail. Let D be a dense span of OS vectors of gauge-invariant positive-time smeared local words, projected by 1-P0. Density, identification of OS words with physical states and the phase limit are explicit inputs, not inferred from one trace field. For a fixed physical T>0 and 0<q<1, prove
$$
\langle v,e^{-TH}v\rangle\le q\|v\|^2\quad(v\in D).
$$
This is equivalent to H restricted to Omega-perp having spectrum in [Delta,infinity), Delta=-log(q)/T>0. Proof: boundedness extends inequality to closed centered space; if spectral projection onto [0,Delta-epsilon] were nonzero, any nonzero vector in its range violates the inequality. Union over epsilon gives no spectral weight below Delta. Converse by spectral calculus. The norm bound also implies |<v,e^{-tH}w>|<=exp(-Delta t)||v||||w|| for arbitrary centered physical vectors. A nontrivial excited vector has finite spectral mass on some bounded interval, so a gap is not an assertion that all energies are infinite.

One route through the exact family: for any finite list F of positive-time smeared word states, construct phase-compatible lattice representatives, including centering and products; form G_{a,L} reflection Gram and K_{a,L}(T_a) shifted reflection Gram at physical T_a->T. Use separated supports or justify the actual contact prescriptions. On the same refinement, require convergence to the phase-centered G,K and uniform quadratic-form inequality K_{a,L}<=q G_{a,L}. Entrywise convergence for each fixed finite list suffices to pass the PSD inequality to the continuum; constants must be independent of list, coefficients, cutoff and volume along the selected route. This is a one-time test, not a requirement of a uniform norm bound for all raw cutoff observables. A single scalar correlator, positivity of H, clustering without rate, or positive root of a fixed two-point probe cannot replace it. If using a mixed phase average instead, centering by its global mean leaves between-phase variance; prove phase selection or uniform centered phase estimate before transfer. Finite-periodic time trace is not automatically the infinite-time ground state. Do not exchange those limits without an estimate.

Falsifiers: H_n=diag(0,1/n,1) has unique vacuum, positive excited energies and decay for each n, yet no uniform contraction at fixed physical T on the first excited vector. A probe supported solely on the last coordinate sees an apparent gap 1. A direct sum of two vacuum states has an additional zero mode invisible to within-phase centered correlators. Fixed lattice-time ratio must be converted with a_t: lambda_1/lambda_0<=exp(-a_t Delta), or use n(a_t) steps at n(a_t)a_t->T. A bound exp(-C/g^2) in lattice units does not by itself dominate a_t Delta with the source running coupling normalization.

## 2. Transfer of the GCL coupled coercivity principle

At fixed lattice volume with the positive physical transfer operator normalized by its largest eigenvalue, use an identified ground-state transform to a stationary reversible Markov operator K (one physical slab, not Monte Carlo). Let P be conditional expectation onto the gauge-invariant algebra generated by coarse spatial link holonomies: take ordered link products along specified block-edge paths, then gauge-invariant functions thereof; no gauge choice required. Let Q=I-P on the centered space. All norms use the actual stationary measure. Let A=PKP, D=QKQ, B=QKP. Suppose one can prove independently
$$
I-A\succeq\delta_c I,\quad I-D\succeq\delta_f I,\quad \|B\|\le b,\qquad b^2<\delta_c\delta_f.
$$
Then for u=v+w in the orthogonal coarse/fine decomposition,
$$
\langle u,(I-K)u\rangle\ge
(1-b/\sqrt{\delta_c\delta_f})(\delta_c\|v\|^2+\delta_f\|w\|^2).
$$
Proof: Cauchy-Schwarz on the off-diagonal form, then 2xy<=x^2+y^2 after weighting by sqrt(delta_c),sqrt(delta_f). Thus K<=1-delta with delta=min(delta_c,delta_f)(1-b/sqrt(delta_c delta_f))>0. This is the Schur budget: off-diagonal coupling is paid by PRODUCT of diagonal coercivities, not an independently prescribed common scale. Unlike the non-self-adjoint MRS mass Jacobian the two off-diagonal blocks are adjoints; do not import its g-power estimates. For nested orthogonal bands with diagonal slacks delta_i>0 and off-diagonal bounds b_ij, the same proof gives gap >=(1-||R||) inf delta_i, where symmetric R has zero diagonal and R_ij=b_ij/sqrt(delta_i delta_j). Use a bounded operator on the coefficient l2 space (or finite bands and uniform bound). Summable weighted row bounds suffice by Schur test. This transfers the mathematical principle, not physical evidence.

The coarse A is exactly the two-time marginal on coarse variables under the true stationary two-slab measure; not a postulated Wilson action at a new coupling. In Markov form QKP f is the difference E[f(C(Y))|X]-E[f(C(Y))|C(X)] for a coarse observable f. This identifies the concrete leakage to estimate: fine initial information beyond its coarse holonomies in prediction of the future coarse state. Conditional on absolute continuity of the two conditional laws with respect to the stationary coarse marginal pi_c, write their densities p_x and p_{C(x)}. By Cauchy-Schwarz in pi_c, ||QKP||^2 <= integral pi(dx) integral pi_c(dz) |p_x(z)-p_{C(x)}(z)|^2. This sufficient bound may be too strong in large volumes; a local/weighted operator estimate is preferable. No independence or Markov property of coarse process assumed. Fine contraction is a distinct coercivity estimate for functions with zero conditional expectation; coarse contraction is the main nonperturbative IR debt. Do not assert either from UV power counting.

## 3. Actual finite Wilson calculation: electric transfer and gauge support

Use a finite spatial graph of girth at least four, no parallel edges or self-loops (open cubic boxes, or sufficiently large periodic cubic tori). On SU(2) put u(U)=Re Tr(U)/2, k_beta(U)=exp[-beta(1-u(U))]/z_beta with Haar integral 1, beta>0. Let K_el be the tensor product of central convolutions by k_beta over links. The exponential of beta times the fundamental character divided by two has nonnegative character coefficients: tensor powers have nonnegative multiplicities. Uniform absolute convergence follows from the dimension bound on characters; every irrep occurs in a tensor power. Normalized convolution eigenvalues r_j on Peter-Weyl blocks are therefore positive, r_0=1. Since z_beta<=1, k_beta>=exp(-2 beta). Subtract the constant Haar kernel; the remainder divided by 1-exp(-2 beta) is a probability convolution. Thus on nontrivial blocks
$$
0<r_j\le r:=1-e^{-2\beta}<1.
$$

Gauge-invariant Peter-Weyl tensors with nontrivial support cannot have a vertex of degree one: averaging its lone nontrivial irrep annihilates that tensor. Every nonempty support contains a cycle, hence at least four edges. Vertex averaging is the orthogonal gauge projection and commutes with the electric convolution. Therefore on the Haar-constant orthogonal physical subspace
$$
0\le K_{el}\le r^4 I.
$$
No volume factor is required for this ELECTRIC estimate. Replace 4 by graph girth if appropriate. A tree has only constant pure-link invariant functions, not excited states.

For the full finite-spatial isotropic Wilson transfer, up to a scalar, T=M_w K_el M_w on physical states, w=exp[-beta S_sp/2], S_sp=sum spatial plaquettes (1-u(U_p)). Temporal gauge makes each temporal plaquette one link kernel; integrating temporal links implements vertex gauge projection, identity on physical states. Neighboring spatial half actions give w on both boundaries. This is the usual finite-spatial transfer chart; no ground-state identification with the reviewed periodic continuum limit assumed. Character positivity establishes operator positivity, not merely positive kernel entries. Compactness and strict kernel positivity imply simple largest eigenvalue lambda_0 with positive eigenfunction: replacing a maximizing vector by its modulus cannot lower the form; equality excludes sign/phase variation; orthogonal positive maximizers impossible. Gauge invariance follows by uniqueness. On the codimension-one subspace <wf,1>_Haar=0, <f,Tf><=r^4 max(w^2)||f||^2. Minmax gives lambda_1<=r^4 max(w^2). The trial vector w^-1 gives lambda_0>=min(w^2). Thus
$$
\frac{\lambda_1}{\lambda_0}\le
\min\{1,e^{2\beta N_p}(1-e^{-2\beta})^4\},
$$
where N_p is the number of spatial plaquettes. The finite-volume gap is positive by compactness and simplicity; the estimate is nontrivial for sufficiently small beta at fixed N_p, but the extensive magnetic price destroys volume-uniform inference. Even the exact electric eigenvalues would not remove that price. Failure of this comparison is not a proof that Wilson is gapless.

Strong-coupling fixed-spacing uniform gap is known; compare [Park, fixed-beta transfer gap](https://zenodo.org/records/24363113), [Shabir et al., finite-a strong coupling](https://documentserver.uhasselt.be/handle/1942/48635) (abstracts only inspected, no independent validation). See Luescher's 1977 transfer matrix construction. No novelty claim. The source Wilson family has beta increasing logarithmically as mesh decreases, not fixed small beta. We must replace the global magnetic comparison with a local multiscale comparison. Do not confuse sampling Markov-chain gaps with physical transfer.

## 4. Canonical obligation DAG

| ID | Exact target / acceptance test | Status |
|---|---|---|
| GAP-00 | Pin assessed Wilson family, phase and theorem scope | Qualified source interface; GCL full replay pending |
| GAP-01 | Dense centered OS Gram one-time contraction implies gap, spectral falsifiers | Proved abstract interface |
| GAP-02 | Finite SU(2) electric loop-support bound and full transfer comparison including volume failure | Proved in stated chart |
| GAP-03 | Phase-compatible lattice Gram convergence on dense words, contact and boundary conventions; periodic trace versus ground-state bridge if used | Open SEMANTIC_CORRESPONDENCE / ANALYTIC_ESTIMATE |
| GAP-04 | Coarse two-slab coercivity at fixed physical T for exact blocked Wilson law on running family | Open MISSING_LEMMA; principal IR objective |
| GAP-05 | Fine conditional coercivity and predictive leakage with b^2<delta_c delta_f uniformly | Open ANALYTIC_ESTIMATE |
| GAP-06 | Combine uniform contraction and phase transfer, independent scrutiny/formalization/certification | Open |

No assumed spectral gap, global exponential clustering or strong-coupling endpoint at fixed physical scale in GAP-04/05. A finite compression may falsify a constant if it contains a slow vector; cannot certify all states. First concrete object: exact two-slab marginal of coarse block holonomies, with temporal transfer and boundary state fixed. Integrate one layer/patch by character expansion, track induced nonlocal terms, test local conditional influence estimates paying magnetic coupling without extensive factor. A failure must name actual plaquette/representation or boundary constructor, not another free model. Start SU(2); other groups separate. No large sampling run absent source-bound falsifiable target.

Replay CONTROL capture 817df065c45141119ace5fbb2374914d, output SHA256 7706807f5de8ba84d9bc666897600f7bf568e3d31dded0cf60fd69b4b3475cdb: 4095 edge subsets of open 3x3 graph, 42 min-degree-two supports, 32 SU2 tensor powers (dimension/parity recurrence), 3179 rational Schur quadratic tests and anisotropic Taylor control. Finite regression checks, not continuum or independent verification.

Trust quartet: proved conditional Gram and Schur bounds and finite physical electric estimate; checked source statements and finite algebra; open phase-compatible transfer, IR coercivity and local magnetic coupling; external scrutiny pending. No MATHCERT, novelty, physical mass gap or full MRS closure claim.
