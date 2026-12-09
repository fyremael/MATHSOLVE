# YM-D003 — exact thin-skeleton RG obstruction and Maxwell-normalized flow response

| Field | Result |
|---|---|
| Status | Exact full-lattice blocking theorem and massless falsifier; exact Wilson flow response with matched free normalization |
| Scope | Fundamental SU(2) Wilson action on finite periodic four-dimensional lattices; stationary physical transfer for the spatial-blocking part; noncompact Gaussian Maxwell control with compact observations |
| Strongest claim | Exact thin-skeleton coarse action becomes uniformly Haar on each fixed physical box, while its entire centered observable space loses finite-energy spectral overlap. A massless Gaussian control exhibits the same Haar crossover. A distinct, source-defined flow-response functional exactly measures departure from free scaling. |
| Not claimed | Actual positive infrared mass, uniform thermodynamic-volume strong-coupling region, sign of the flow response on the continuum trajectory, full RG closure, phase correspondence or certification |
| Foundation | Conditional Haar tilt, Peter-Weyl, Gaussian Fourier modes, stationary spectral calculus, finite-dimensional smooth gradient flow |
| Next | Prove a nonperturbative lower bound on the Wilson scale response on the running trajectory, and independently link a physically resolved blocking to full spectral control. |

Derivation base bba249212312bd952b2d178ad9c67ed97b2c0f5e. Consumes PR 1511 (34becc5317a48238852c3faa85980a2382c2d02e) and PR 1509,1478,1455. Reopened exact predecessor and external [PublicWilson.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean), [ChallengeSpec.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean) running and insertion support clauses. Public guide 4185 merged 185510cff91d5c7126cb12ed46cdce33ccbc66ab. No controller or certification mutation. The actual selected representation and phase correspondence remain open. No novelty claim.

## 1. The exact full thin-skeleton transformation

Let dimension d be 4 for periodic Euclidean Wilson law, or 3 for the spatial stationary transfer chart. Take fine side ell=km with integers k>=4,m>=2. The coarse vertices are the multiples of k in each coordinate. Each positive coarse edge is the ordered product of its k positive fine links. Write C_k for the map to the N=d m^d coarse edge variables. The maps compose exactly for multiplicative blocking factors in nested grids, without approximating induced interactions.

Select the k-2 interior links of every coarse path, those at offsets 1,...,k-2. Different paths have disjoint edge sets. No two selected links share a fine plaquette. Indeed parallel selected links on distinct lines have transverse coordinates on multiples of k; if distinct transversely they are separated by at least k on the torus. Collinear links cannot share a plaquette. A selected link in direction i has neither endpoint at coordinate divisible by k in direction i. A selected link in another direction has i coordinate divisible by k, so the two cannot share a plaquette. This also holds at the seam. Every coarse product uses only its own selected links and fixed unselected factors.

In d=4 condition on the entire unselected complement; the actual Wilson density exp(-beta H) factorizes over selected links, each a six-staple SU(2) tilt. In d=3, condition additionally on both full adjacent slices of the stationary transfer, so the endpoint ground-state factors cancel and the same six-staple laws hold. All arguments are for the actual conditional law, not an independent approximation to the unconditioned fine action.

From PR 1511 each selected link, after unitary translations, has density p_t=exp(t q_0)/Z_1(t), t<=6 beta. Its centered Haar L2 convolution norm is <=1-c/(1+beta), and ||p_t||_2<=C(1+beta)^(3/4). The product of k-2 independent factors separated by fixed translations therefore has density p_e with
$$
\|p_e-1\|_\infty\le C(1+\beta)^{3/2}\exp[-c(k-4)/(1+\beta)]=:\eta .
$$
Proof: use the first factor's centered L2 density, contract it across k-4 middle factors, then convolve with the last density. Haar Cauchy-Schwarz bounds the resulting supremum by the product of the two L2 norms. Constants are preserved, left/right translations are isometries, and the density is continuous. Conditional on the stated complement, coarse products are independent. The joint density relative to product Haar lies pointwise between l=(1-eta)^N and u=(1+eta)^N when eta<1. The bounds persist after averaging arbitrary conditioned variables, including unconditional 4D pushforward and in d=3 prediction given the full previous slice. For a single coarse edge conditional on all other coarse edges the density lies in [1-eta,1+eta], by mixing its conditional density over the selected complement using conditional independence. This last bound is uniform in volume; it does NOT imply a Dobrushin row sum or spectral gap on a growing coarse volume.

The exact coarse law density p has effective action S_eff=-log p relative to product Haar. Its oscillation is <= log(u/l). This accounts for all induced interactions jointly, without splitting them into a Wilson term and a remainder. Along fixed L=ka>0, fixed m and beta=O(log(1/a)), eta goes to zero faster than any power of a. Thus the full effective action tends uniformly to a constant, a zero Wilson coefficient Haar limit, for any fixed coarse box. The same holds for polynomially growing N for which N eta->0; no uniform all-volume estimate follows. A raw thin-skeleton RG can enter the trivial-looking Haar regime regardless of infrared physics.

## 2. Physical spectral loss of the entire blocked observable space

In the stationary spatial chart let p_x be the coarse density at the next time given full current X=x, and p its stationary density. Both satisfy [l,u] pointwise. For any square-integrable coarse observable f with integral zero under p, use
$$
|E[f(C_k(X_1))\mid X_0=x]|
\le\left(\frac{u}{l}-1\right)\|f\|_{L^2(p)}=:\tau\|f\|_{L^2(p)} .
$$
Indeed p_x/p lies in [l/u,u/l] and subtract the zero stationary mean, then Cauchy-Schwarz. Let P be the physical invariant conditional projection onto C_k (restricted to centered functions); gauge covariance of the map and gauge invariance of the stationary law make this well-defined. On its range, ||Kf||<=tau||f||, uniformly over ALL L2 coarse functions, including mesh-dependent and unbounded normalizations. In particular ||PKP||<=tau and for H_a=-a^-1 log K and its spectral projection E_[0,M],
$$
\|E_{[0,M]}P\|\le e^{aM}\tau,
\qquad
\|PE_{[0,M]}\|\le e^{aM}\tau
$$
on centered physical space, by spectral calculus and adjoints. For any fixed physical energy M and fixed coarse box this tends to zero. Thus ANY nonzero normalized finite-energy centered state in that chart has vanishing overlap with the coarse algebra. If a nontrivial continuum physical sector is realized by this chart, this projection is necessarily unsuitable for preserving it. This is an operator statement, not limited to bounded individual loop functions. Rescaling a thin-loop observable cannot fix this loss. The proof says nothing about whether there are arbitrarily low energies. In the previous relative Schur approach it is the hidden sector that must now retain essentially all finite-energy information; small coarse interactions alone cannot pay its physical loss.


## 3. Full Haar crossover in an exactly massless control

Take noncompact quadratic Maxwell on the periodic fine four-torus, removing linear gauge directions and harmonic modes. On real transverse one-forms orthogonal to constants use the Gaussian density proportional to exp[-beta ||dA||^2/2] in the Euclidean lattice convention, where d is the oriented coboundary. Its precision eigenvalues are beta lambda(p), lambda(p)=4 sum_mu sin^2(p_mu/2), 0<lambda<=16. Independently introduce uniform compact toron angles theta_mu in [0,2pi) and independent Haar U(1) vertex gauges on the coarse sites. The coarse compact observations are exp(i sum of A on the straight path + i theta_mu/m) multiplied by their endpoint gauge factors. These extra variables are a definition of the observed compact holonomies; the nonzero-mode Maxwell theory is unchanged. Its gauge-invariant soft physical modes are those of PR 1509. No assertion about the full compact U(1) Wilson model is made.

Let n be a vector of N integer coarse edge exponents. The Fourier coefficient of the coarse compact law is zero unless n is a conserved current, by vertex gauge averaging. For a conserved current its total directional sums are multiples of m: conservation forces the net current through each transverse cut to be the same integer. Toron averaging then kills any nonzero winding. In the remaining case, the fine lifted current J is obtained by putting n_e on every link of the straight coarse path. It is divergence free, has zero harmonic part, and ||J||^2=k sum_e n_e^2 by disjointness of paths. On this subspace the covariance is bounded below by 1/(16 beta) times identity. The Gaussian Fourier formula gives
$$
|\widehat p(n)|=\exp[-\tfrac12\langle J,\operatorname{Cov}(A)J\rangle]
\le \exp[-k\|n\|^2/(32\beta)].
$$
For all nonzero n not satisfying the current constraints the coefficient is zero, which satisfies the same bound. Consequently the compact coarse law has a continuous density with respect to product Haar and
$$
\|p-1\|_\infty\le
\left(1+2\sum_{j\ge1}e^{-kj^2/(32\beta)}\right)^N-1 .
$$
Absolute Fourier convergence proves the density equality by uniqueness of Fourier coefficients. At fixed m and physical L=ka and logarithmic beta (or fixed positive beta), this vanishes. Its effective action tends to a constant just as in the SU(2) calculation. Nevertheless the transverse Maxwell centered quadratic soft mode has physical energy tending to 4 pi/R as the physical spatial period R goes to infinity (PR 1509). Compact observation of the field has not generated a photon mass. Hence uniform approach of the entire thin blocked density to Haar in fixed boxes is NOT a discriminating crossover mechanism. The comparison is between different gauge groups and exact observation maps, not a theorem identifying their original continuum theories. It falsifies using the resulting small coarse-action norm alone to infer mass generation.

## 4. A different, actual forward scale response

An infrared mechanism must be sought through a physically resolving map, not by discarding the soft modes. As a concrete scalar scale diagnostic start from the exact periodic Wilson law on SU(2) in four dimensions with ell>=4, V=ell^4, Np=6V, and H=sum_p(1-u(U_p)). Use the product S^3 metric of unit quaternions. Define the Wilson flow U_s by dU_s/ds=-grad H(U_s), initial U_0 distributed by exp(-beta H) product Haar. The compact smooth manifold gives global solutions; flow is gauge equivariant. The parameter s is dimensionless, with physical smoothing length proportional to a sqrt(s); the linearized flow is the ordinary transverse heat equation, since H=||dA||^2/2 to quadratic order about identity. This diagnostic is a finite lattice version of the gradient flow coupling; it is not an exact RG integration or an assertion of equality with a specific continuum scheme. Established numerical SU(2) finite-volume step scaling with twisted boundaries is described by [Ramos, JHEP 11 (2014) 101](https://arxiv.org/abs/1409.1445). We use periodic boundaries and different explicit free normalization; do not import that numerical result as a bound for this diagnostic.

Let
$$
D(s)=\frac92\sum_{p\ne0}e^{-2s\lambda(p)},
\qquad
R(s)=9\sum_{p\ne0}\lambda(p)e^{-2s\lambda(p)}=-D'(s).
$$
The momenta are the four-torus discrete momenta, lambda as in section 3. D(s) is exactly the expected quadratic action after free heat flow in the three independent color copies of unit inverse-coupling Maxwell with linear gradients and harmonics removed. Each nonzero momentum has three transverse polarizations and three colors. Real Fourier conjugacy is accounted for by counting all momenta. Define the tree-normalized actual Wilson response
$$
g_{\mathrm{res}}^2(s)=\frac{E_\beta[H(U_s)]}{D(s)} .
$$
For the Gaussian free control at inverse coupling beta this is identically 1/beta for every s and lattice size. No continuum approximation is used in the normalization. In Wilson theory exact differentiation gives
$$
\frac{d}{ds}g_{\mathrm{res}}^2(s)=
\frac{g_{\mathrm{res}}^2(s)R(s)-E_\beta[\|\nabla H(U_s)\|^2]}{D(s)} .
$$
This follows from dH/ds=-||grad H||^2, and boundedness on the finite product group justifies differentiation of the expectation. At positive s the log physical length derivative, at fixed a, is 2s times this expression. Equivalently the sign of the response is the sign of
$$
\frac{R(s)}{D(s)}-\frac{E_\beta[\|\nabla H(U_s)\|^2]}{E_\beta[H(U_s)]}.
$$
It compares the actual fractional decay of the Wilson curvature energy under smoothing with the free decay at the same resolution. It is exactly zero in Maxwell. It is a source-defined integral of the actual Wilson law, not a coupling inferred from the thin coarse action. The running trajectory of the assessed family would still have to be matched to this observable. On its own even strictly positive running cannot imply a quantum spectral gap; the flow is a deterministic smoothing, not the physical time transfer.

There is an exact initialization identity for every beta>0. For each plaquette trace u_p, its Laplacian on any one of its four link spheres is -3 u_p, since it is linear in that link quaternion. Thus the full product Laplacian gives Delta H=12(Np-H). Integration by parts against the Wilson density yields the Schwinger-Dyson identity
$$
\beta E_\beta\|\nabla H\|^2=12(N_p-E_\beta H).
$$
At s=0, D(0)=9(V-1)/2 and R(0)=72V (sum lambda over all momenta equals 8V). Hence for beta>0 the initial flow response is positive precisely if
$$
E_\beta H>\frac{12N_p}{12+16\beta V/(V-1)} .
$$
No weak-coupling sign is asserted. At beta=0 the Haar expectation E H=Np, Var H=Np/4: two distinct plaquette traces are orthogonal by integrating a link exclusive to one, and a single Haar plaquette trace has variance 1/4. Unweighted integration by parts gives E||grad H||^2=12 Var H=3Np. Therefore the initial derivative of g_res^2 is strictly positive at beta=0, with fractional rate 16V/(V-1)-3. By finite-volume analyticity this holds in a neighborhood of beta=0 at each fixed lattice. This is a proved strong-bare-coupling initialization check, not a uniform neighborhood or result at large beta.

## 5. Specifically non-Abelian contribution to the continuum force

For a smooth periodic continuum connection with invariant inner product, set F_mu nu curvature, D the covariant derivative and J_nu=sum_mu D_mu F_mu nu. In the convention E=1/4 integral sum_mu nu |F_mu nu|^2, the Yang-Mills gradient flow satisfies dE/dt=-I where I=integral sum_nu |J_nu|^2. Covariant Bianchi and integration by parts yield the exact identity
$$
\int\sum_{\rho,\mu,\nu}|D_\rho F_{\mu\nu}|^2
=2 I+2\int\sum_{\rho,\mu,\nu}\langle F_{\mu\nu},[F_{\rho\mu},F_{\nu\rho}]\rangle.
$$
Indeed substitute D_rho F_mu nu=-D_mu F_nu rho-D_nu F_rho mu into the squared derivative form, rename mu,nu in the second term, integrate D_rho by parts and commute D_rho D_mu. The D_mu D_rho term equals 2I. The commutator vanishes for Abelian fields and has no pointwise sign as a polynomial in independent Lie-algebra curvature components (for SU(2) the bracket is proportional to the vector cross product). This identity singles out a non-Abelian term entering the force; it does not establish its ensemble sign or a corresponding renormalized continuum identity on nonsmooth Wilson fields. Do not identify this smooth identity with the finite-lattice gradient-flow law without proving the limit. A useful analytic target is a lower bound for the actual scale response via this commutator and the covariant derivative contribution, with cutoff control, rather than assuming the perturbative beta function governs the crossover.

## 6. Disposition

The naive exact thin-path RG entry into Haar is rejected as a physical mass-generation mechanism by an actual full-action estimate, a whole-space spectral exclusion, and a massless full-action control. The alternative finite-lattice resolved response is exact and has a nontrivial strong-bare-coupling sign check; its sign and accumulated size along the running weak-bare-coupling trajectory remain open. Even a positive response would not establish that an exact physically resolved coarse action enters a coercive region, or that it preserves the dense physical observable sector. We do NOT claim that the proposed flow response generates the mass scale. The next genuinely substantive task is to control the actual nonperturbative response on that trajectory (or obtain a different justified RG estimate) and show retention of physical low-energy content under the same physically resolved coarse map. A further sufficient spectral criterion without source estimates is not progress toward this task.

Initial CONTROL be4cee16c8d640f49aae6226f192a407, output SHA256 22cc67fa16a3d731ba2744f4882f48036f2e58b5d7857766de6a7a2c10ce9441: six exact 3D/4D skeleton geometry checks, three conserved current lift checks, 64 rational conditional L2 controls. No Wilson ensemble simulation or independent review claimed. The proofs above are analytic.

Trust quartet: proved full thin blocking and spectral loss, massless Fourier control, exact finite Wilson flow response and initialization, smooth covariant identity; checked finite geometry and algebra; open continuum running response, resolved coarse spectral retention and coercivity, phase and physical gap; independent verification required before promotion.

Admission base 2330a690bc0fcc90e49df0cfb3257ebe1f21187b, compared two intervening SCC/NS changes, no changed YM dependencies. Exact-candidate replay recorded in admission comments.
