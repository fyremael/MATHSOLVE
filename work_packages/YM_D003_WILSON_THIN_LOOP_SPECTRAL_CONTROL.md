# YM-D003 — thin Wilson loop randomization and ultraviolet spectral separation

| Field | Result |
|---|---|
| Status | Exact uniform conditional Haar randomization for two physical-size thin loops; high-probability block frustration coverage; actual physical-transfer fast-observable bound |
| Conditional on | Finite stationary fundamental SU(2) Wilson transfer as in PR 1478; spatial cubic torus side ell>=2k, square loop side k; positive running slope for asymptotic scaling |
| Strongest claim | The joint conditional law of two orthogonal thin square holonomies approaches independent Haar at rate C(1+beta)^(3/4) exp(-c(k-1)/(1+beta)). Under physical-length refinement their commutator deficit has mean 3/4 and variance 13/48 asymptotically, yet the centered observable loses its low physical-energy spectral weight. Coverage of this frustration is overwhelmingly likely in each prescribed block. |
| Not claimed | A physical mass gap, renormalized holonomy limit, actual all-volume coverage, full phase correspondence, independent certification or novelty |
| Foundation | Exact Wilson midpoint conditional, SU(2) Peter-Weyl and Bessel integrals, orthogonal conditional expectation, physical transfer spectral theorem |
| Support route | Analytic actual stationary chart estimates, exact lattice incidences and Haar moments, special-function regression checks |
| Certification | Provisional native research |
| Next | Replace unsmeared holonomies by a physically resolved gauge-covariant object and prove a nontrivial physical-energy bridge; avoid using raw loop randomization as evidence of infrared mass. |

Derivation base 0a195e3c2bf4a500bd5ffc6bdb0a260f79a35191 (PR 1509). Consumes exact holonomy inequality, coverage and Maxwell control in that record, and the stationary bridge law from PR 1478/1495. No controller or certificate change. This analysis concerns the fundamental SU(2) finite stationary temporal-gauge representative, not the selected external phase before correspondence. Related established context: Wilson lines have length-dependent ultraviolet divergences; see [Monahan 2018](https://doi.org/10.1103/PhysRevD.97.054507). No priority claim. The present bounds are derived directly from the exact conditional Wilson kernel, not a perturbative divergence formula.

## 1. Exact uniform one-link Fourier contraction

Condition on both adjacent full slices and all but a set H of midpoint links with no shared spatial plaquette. As in PR 1495, the remaining law is a product of densities proportional to exp(beta U_e dot S_e), with six unit staples, |S_e|<=6. Write t=beta|S_e|. By left multiplication of SU(2) each factor is a translate of the central probability density
$$
p_t(q)=e^{t q_0}/Z_1(t),\qquad Z_1(t)=2I_1(t)/t.
$$
At t=0 it is Haar. The character of the irreducible representation of dimension d is sin(d theta)/sin(theta), q_0=cos(theta), and Haar angle density is (2/pi)sin^2(theta). Using 2 sin(theta) sin(d theta)=cos((d-1)theta)-cos((d+1)theta), and the integral definition of integer-order I_d, the normalized Fourier scalar is
$$
r_d(t)=\frac{I_{d-1}(t)-I_{d+1}(t)}{d Z_1(t)}=\frac{I_d(t)}{I_1(t)}.
$$
The recurrence follows also by integration by parts. These scalars are positive for t>0 by the Bessel series. For integer j>=1, use the positive integral representation
I_j(t)=c_j t^j int_{-1}^1 e^{tx}(1-x^2)^(j-1/2) dx, c_j=1/[2^j sqrt(pi) Gamma(j+1/2)]. Integration by parts shows I_(j+1)/I_j equals the mean of x under this tilted integral, strictly between 0 and 1 for t>0. Thus every nontrivial Fourier scalar r_d, d>=2, is bounded by r_2=I_2/I_1. This is the mean q_0 under p_t. For t>=1, the integral of y=1-q_0 over [1/(2t),1/t] under the density proportional to sqrt(y(2-y)) e^-ty is bounded below by c/t, using the upper normalization C t^-3/2. For 0<=t<=1 continuity and strict inequality give the same bound with 1+t. Therefore
$$
\sup_{d\ge2}|r_d(t)|\le1-\frac{c}{1+t}\le1-\frac{c'}{1+\beta}.
$$
Take c'>0 sufficiently small, independent of all fields. Translations and inversion are isometries on Haar L2 and preserve constants. By Peter-Weyl, convolution by each factor contracts the centered Haar L2 norm by the same bound. The two-sided radial estimate from PR 1478 yields
$$
\|p_t\|_2^2=Z_1(2t)/Z_1(t)^2\le C(1+t)^{3/2}.
$$
Hence a product of k conditionally independent such links, interspersed with arbitrary fixed unit quaternions or inverted as needed, has density p with
$$
\|p-1\|_2\le C(1+\beta)^{3/4}\exp[-c'(k-1)/(1+\beta)]=:\epsilon.
$$
This is uniform in staple values, volume and interspersed fixed links. Proof: start with one density and successively convolve its centered part, or multiply its representation coefficients by unitary factors. No independence of the environment itself is needed.

## 2. Two loops with actual independent exclusive sides

At a vertex x choose the positive xy and xz square loops of side k<ell. Each uses k x-directed links on its opposite side, at transverse locations (y+k,z) and (y,z+k), respectively. These two sets are exclusive to their own loop. No two of their links share a spatial plaquette: collinear x-links cannot occur together on a square, and the two transverse locations differ in BOTH coordinates. Condition on both neighboring full slices and every midpoint link outside these 2k selected links. The conditional Wilson law factorizes as in section 1; each loop product depends on its own independent set, with all other factors fixed. Each conditional loop density satisfies the bound epsilon. Thus their conditional joint density differs from Haar product by L1 norm at most 2 epsilon, by telescoping products and Cauchy-Schwarz. This is also a bound after averaging ANY of the conditioned variables, in particular given the full previous slice alone or given both neighbors. Haar product is invariant under simultaneous conjugation, so no gauge fixing of the basepoint is used beyond the stationary representative.

For any bounded real gauge-invariant function F of these two holonomies, write m_F for its product-Haar mean. Then
$$
|E[F\mid X_{-1}]-m_F|\le2\epsilon\|F\|_\infty
$$
uniformly, and similarly with both neighbors or the full selected complement. The same estimates apply to F^2. At fixed positive L=ka as a->0 with beta=O(log(1/a)), epsilon tends to zero faster than every power of a. This uses k~L/a and does not require a numerical running slope or a physical gap. It applies equally at fixed beta and growing k. The actual selected-family correspondence remains separate.

## 3. The raw commutator is a fast physical observable

Let J=1-ReTr(U V U^-1 V^-1)/2=2|u cross v|^2, with u,v the imaginary parts of the loop quaternions. Under independent Haar, their squared norms A,B have mean 3/4 and second moment 5/8 by the sphere moments, and the cosine between their independent uniform S^2 axes is uniform on [-1,1]. Thus
$$
E_{Haar^2}J=3/4,\qquad E_{Haar^2}J^2=5/6,\qquad Var_{Haar^2}J=13/48.
$$
Section 2 gives the same limiting stationary moments, uniformly in volume. In particular the physical centered observable f=J-E_pi J has squared norm tending to 13/48, not zero. By the Markov property and reversibility, K f(X_-1)=E[f(X_0)|X_-1]. The conditional bound in section 2 and its averaged version imply ||K f||_infty<=4 epsilon ||J||_infty. Consequently the normalized Rayleigh quotient of I-K on f tends to one, and ||K f||_2/||f||_2=O(epsilon). For the finite stationary physical energy generator H_a=-(1/a)log K on the centered invariant Hilbert space, let E_[0,M] be its spectral projection onto energies at most any fixed M>=0. Since K is positive and injective in this finite spatial chart (strictly positive Fourier scalars of the electric factors and invertible magnetic multiplication), spectral calculus gives
$$
\|E_{[0,M]}f\|^2\le e^{2aM}\|K f\|^2=O(e^{2aM}\epsilon^2).
$$
This tends to zero, relative to the nonvanishing norm of f, even for M of order 1/a. The statement concerns the spectral distribution of this bounded raw observable, not the infimum of energy on ALL physical observables. For fixed physical positive T, <f,K^n f>/||f||^2 also tends to zero for n a->T by positivity and contractivity. It is consistent with slow physical modes orthogonal or almost orthogonal to these raw loop observables. No mass-gap claim follows. The same argument applies to any fixed bounded simultaneous-conjugation invariant function of the loop pair with nonzero Haar variance.

The previous geometric discriminator is therefore not yet a diagnostic of infrared physics: its incompatibility can be entirely randomized at microscopic time scales by thin-link perimeter fluctuations. We have established an actual physical-energy statement for the raw loop observable itself, not a lower bound on the energy of every state from connection coercivity. This result reinforces the Maxwell control: one must not infer a dynamically generated physical mass from a bare geometric quantity that loses its finite-energy content in the refinement.

## 4. Block coverage under the actual stationary law

We can strengthen the local frustration result to the precise coverage hypothesis of PR 1509, on any prescribed cube of k^3 basepoints. Take ell>=2k and a block of k consecutive coordinates in each direction. Translating the block, use coordinates x,y,z in {0,...,k-1}. Partition its basepoints into k^2 groups indexed by fixed x and t in {0,...,k-1}, with y varying and z=(y+t) mod k. In a group, y and z are each distinct. The selected opposite-side x-links for the xy loop at a basepoint have transverse locations (y+k,z) and those for its xz loop (y,z+k). For distinct basepoints within the same group, neither selected side appears in another loop in the group: the xy planes have distinct z, xz planes distinct y, and the shifted y and z ranges are disjoint from their unshifted ranges on the torus. All 2k^2 selected links are distinct and no two share a spatial plaquette: within a side the links are collinear, between sides of one type both transverse coordinates differ, and between types both coordinates lie in disjoint ranges. These arguments also apply across a periodic seam because ell>=2k. No independence between groups is assumed.

Condition on all other midpoint links and the two neighboring full slices. Within a group the k commutator deficits are independent because each depends on disjoint selected factors, and each conditional mean is at least 1/2 for sufficiently small epsilon. Since 0<=J<=2, P(J>=1/4 | environment)>=1/7>=1/8: E J <=1/4+(2-1/4) P(J>=1/4). The elementary Hoeffding bound for independent Bernoulli indicators (conditional here) gives probability <=exp(-k/128) that fewer than k/16 of the group are good. Averaging and union bounding over groups yields
$$
P(\#\{x\in B:J_x\ge1/4\}<k^3/16)\le k^2 e^{-k/128}.
$$
The same bound holds conditional on the two full neighboring slices, since the estimates were uniform in the remaining midpoint links. It applies to each specified block, with no dependence on total spatial volume or beta once epsilon is small. Since the previous F_k(x) is the maximum over pairs of the three coordinate square holonomies, F_k>=J_x, this proves the previous deterministic coverage premise with p=1/16,f0=1/4 with high probability for a given block. When k divides ell, a union bound on all blocks gives (ell/k)^3 k^2 exp(-k/128), which tends to zero for bounded physical volume (and even some growing volumes) on refinement. It is not uniform over arbitrarily large ell at fixed a. The rare-region obstruction and localization of arbitrary L2 states remain; a probabilistic coverage event cannot be substituted for a uniform deterministic form. Even where coverage holds, the established bound is on the spatial connection Laplacian, NOT on the full physical transfer energy. Section 3 provides a reason not to interpret this thin-loop coverage as infrared evidence.

## 5. Consequence and scope of redirection

The correct next geometric object cannot be just an unsmeared product of microscopic links around a contour, even one of fixed physical size. A necessary test for a proposed replacement is that it preserve nontrivial finite physical-energy spectral content, and have a justified source correspondence (for example gauge-covariantly smoothed holonomies at a fixed physical smoothing radius, or appropriately renormalized extended observables). These are candidates, not adopted results: smoothing changes the geometric orbit-metric comparison, and renormalized scalar loop expectations need not define group-valued holonomies. One must establish a new deterministic comparison on the resolved geometry AND an actual quantum energy identity for the same variables, not assume the raw comparison transfers. The phase-compatible bridge to the reviewed Wilson hierarchy remains open. The known weighted orbit-curvature approach (e.g. [Mondal, 2023](https://doi.org/10.1007/JHEP12(2023)191), [Moncrief et al.](https://arxiv.org/abs/1809.06318)) also emphasizes that quantum energy depends on the ground-state weight; unweighted orbit curvature alone is not enough. No assertion of a checked weighted curvature lower bound or Hamiltonian correspondence.

Trust quartet: proved uniform Fourier contraction and joint thin-loop randomization, exact Haar moments, actual stationary physical-transfer spectral exclusion for the raw commutator, and prescribed-block coverage; checked lattice geometry and algebra, not sampled physical continuum; open resolved holonomy mechanism, physical quantum coercivity and phase correspondence; independent scrutiny required. No novelty, controller promotion or certification.

Initial replay CONTROL 98f5913323ab4d858e15feede8f6fdde, output SHA256 e03a3ecbb93f3a6b2cb317a0b02b287c1bb651ccc240a77e288233af133d201f: six exact periodic block geometries (ell,k)=(4,2),(6,3),(8,4),(9,3),(12,6),(12,4), all groups, selected side exclusivity and no shared plaquette. CONTROL 7358054d66cc4cabb5dbcebf03641b28, output SHA256 974ff72076405da19a39682aa3e7127a8b46513b3b643d71214817969df1ac51: exact Haar commutator moments and 180 floating Bessel coefficient order consistency checks, not proof of the uniform analytic bound. Proof is in section 1.

Admission base d959a388be6da88c44851a1c24e88313cac0c087; compared one intervening NS-only work package, no YM dependency changed. Final candidate replay is recorded in the exact-head admission comments.
