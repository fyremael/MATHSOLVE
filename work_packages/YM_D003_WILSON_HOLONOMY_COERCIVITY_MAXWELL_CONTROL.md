# YM-D003 — non-Abelian holonomy frustration at physical length and a massless control

| Field | Result |
|---|---|
| Status | Exact SU(2) commutator coercivity and physical-length connection-Laplacian comparison; coverage extension and rare-region obstruction; exact massless Gaussian physical spectral control |
| Conditional on | Arbitrary finite spatial SU(2) link configuration on cubic torus, prescribed square loops of k edges per side; block coverage hypothesis only for unweighted coercivity |
| Strongest claim | Noncommuting holonomies furnish a gauge-invariant positive local matrix potential for the adjoint spatial covariant gradient, with exact physical length scaling. This distinguishes non-Abelian geometry from Abelian transport, but does not furnish the physical quantum Hamiltonian gap. |
| Not claimed | Typical holonomy incompatibility under the actual running Wilson law, configuration-space quantum coercivity, continuum phase correspondence, mass gap, novelty or independent certification |
| Foundation | Unit quaternions, orthogonal parallel transport, discrete path and Poincare inequalities, free Gaussian transfer |
| Support route | Exact source-compatible lattice geometry and separate free control; finite exact algebra and incidence replay |
| Certification | Native provisional research |
| First executable step | Find a nonperturbative estimate for fixed physical-size loop commutator frustration under the actual Wilson family, and a valid bridge from that geometry to physical observable energy. Do not assume either. |

Derivation base grandchallenge/MATHSOLVE@a5953272346edcc4bcfb1b97ea51f3a0e6ec4ce1; preceding PR 1495 protected 4ea45532601c19d18f20d0311374ae4de2bdd25c. Reopened predecessor; public guide #4155 merged b90d9af131d01ef33b3dd1d23534f03359f2307e and live headings verified. Research redirection: use previous energy and conditional information instruments as auxiliary toolkit, require non-Abelian discrimination and physical-scale source estimates before further conditional reductions. No governance, controller or certification change. General graph connection Laplacian frustration theory is established (Bandeira, Singer, Spielman, [A Cheeger Inequality for the Graph Connection Laplacian](https://arxiv.org/abs/1204.3873), 2013); no novelty over that literature asserted. The present calculation specifies an explicit SU(2) Wilson-loop potential and its lattice-scale factors.

## 1. Exact commutator potential

Let U=(u0,u), V=(v0,v) be unit quaternions representing SU(2). The normalized real trace is the scalar part. Write J(U,V)=1-ReTr(U V U^-1 V^-1)/2. Since quaternion multiplication by a unit is an isometry, |UV-VU|=|UVU^-1V^-1-1|. The imaginary part of UV-VU is 2 u cross v and the scalar part vanishes. Hence
$$
J(U,V)=2|u\times v|^2.
$$
Let A=|u|^2, B=|v|^2 and s=A+B. For adjoint action on R^3, (I-Ad_U)^T(I-Ad_U)=4(A I-u u^T), from the rotation angle 2 arg U, valid also at central elements. Thus the sum of the two mismatch matrices is M=4(s I-u u^T-v v^T). Its smallest eigenvalue is 2(s-sqrt(s^2-4|u cross v|^2)), by the two nonzero eigenvalues of the rank-at-most-two Gram matrix. For s>0 rationalization gives
$$
M\succeq\frac{2J}{s}I\succeq J I
$$
since s<=2. For s=0 both vanish. In particular a noncommuting pair gives positive coercivity on every adjoint vector, invariant under common conjugation. Conversely commuting pairs have a common invariant direction (including central elements); they cannot provide such a bound. The statement is not a quantum physical spectral gap. Adjoint vectors transform covariantly, not invariantly, and can represent infinitesimal gauge directions.

## 2. Physical-length loop estimate

On a periodic cubic lattice of side ell, mesh a, fix integer 1<=k<ell. Each positive spatial edge e=(x,y) has link U_e transporting color at y to x; reverse uses inverse. Let phi_x in R^3 transform in the adjoint at x, and D_e phi=phi_x-Ad_(U_e) phi_y. Define E_conn=sum over positive edges |D_e phi|^2. The corresponding physical spatial connection Laplacian has Rayleigh quotient E_conn/(a^2 sum_x |phi_x|^2). For each site x take the three positive-oriented k by k coordinate squares in xy,xz,yz planes based at x, with ordered holonomies H_(x,i,j). These are actual link products, not independent effective variables. For any based loop gamma with m edges, telescoping along its transported edge differences gives
$$
|(I-\operatorname{Ad}_{H_\gamma})\phi_x|^2
\le m\sum_{e\in\gamma}|D_e\phi|^2
$$
with multiplicity, because transport is orthogonal. Define F_k(x) as the maximum of J for any pair among the three square holonomies at x. Section 1 gives F_k(x)|phi_x|^2 bounded by the sum of all three mismatch squares. Each square has length 4k. Across all basepoints and plane choices each positive edge occurs exactly 4k times, counting orientations: two planes containing its direction, each with two parallel sides and k possible offsets along that side. Hence
$$
\sum_x F_k(x)|\phi_x|^2\le16 k^2 E_{conn}.
$$
This holds for every gauge configuration. With L=ka, it is the physical-length weighted inequality
$$
\frac{E_{conn}}{a^2}\ge\frac1{16L^2}\sum_x F_k(x)|\phi_x|^2 .
$$
For F_k>=f0>0 everywhere this yields connection-Laplacian spectral lower bound f0/(16 L^2). The use of physical-size loops matters: for bounded smooth curvature at shrinking loop length L, the two holonomy imaginary parts are O(L^2), so J=O(L^8), and this bound becomes O(L^6). Bare plaquette misalignment alone does not provide a fixed physical mass scale. At fixed L the exact comparison has no mesh penalty if the frustration is genuinely maintained at that length. Nothing here establishes that maintenance in the running Wilson ensemble.

## 3. Coverage instead of everywhere frustration

Suppose k divides ell. Partition sites into disjoint cubes of side k. Assume each cube B has a subset G_B with at least fraction p>0 of its sites where F_k>=f0. No restriction on F_k elsewhere. For f_x=|phi_x|, the reverse triangle inequality gives |f_x-f_y|<=|D_e phi|. Let bar f_B be its block mean. The scalar block Poincare estimate sum_B|f-bar f_B|^2 <= k^2 sum_(internal edges B)|f_x-f_y|^2 follows from the 1D pair-difference telescoping bound and tensorization over the three coordinates. Also N_B bar f_B^2 <=(2/p) sum_G f^2+(2/p) sum_B|f-bar f_B|^2, by comparing the constant mean to f at every good site. Using sum_B f^2=N_B bar f_B^2+sum_B|f-bar f_B|^2 and summing disjoint blocks yields
$$
\sum_x|\phi_x|^2\le
k^2\left(\frac{32}{pf_0}+1+\frac2p\right) E_{conn}.
$$
Thus physical connection-Laplacian loss is bounded below by the inverse of L^2 times the displayed bracket. This is a geometric coverage condition, not an average plaquette energy condition. A mere positive global density of frustrated loops cannot replace it: one can insert an arbitrarily large identity-link region and take phi supported inside it with a smooth scalar cutoff times a fixed color direction. Its Rayleigh quotient is O(physical radius^-2), regardless of geometry outside the region. For example on a growing torus use constant noncommuting link values outside an identity cube; fixed-size loop frustration outside need not vanish. In an Abelian subgroup configuration all links commute and a constant common-axis phi has zero energy even for nonzero curvature. These obstructions apply to the deterministic connection operator. They do not construct a slow physical quantum state or prove gaplessness of Wilson Yang-Mills. A probabilistic estimate must deal with concentration of candidate test fields in rare nearly flat regions, rather than simply substituting average frustration for a positive lower bound.

## 4. What this controls on gauge configuration space

Use the product bi-invariant metric on spatial SU(2) links, with tangent vectors represented by left logarithmic velocities eta_e=(dU_e/dt) U_e^-1 in imaginary quaternions. A vertex gauge change U_e->g_x U_e g_y^-1 with g_x(t)=exp(t phi_x) has left velocity D_e phi. Consequently D*D is exactly the infinitesimal gauge-orbit metric, not the quantum Hamiltonian. On configurations satisfying the coverage hypothesis D is injective and the orthogonal horizontal projector in link tangent space is Pi=I-D(D*D)^-1 D*. This uses the regular stratum of the finite-dimensional quotient; it makes no assertion at reducible connections where D has a kernel.

Let D vary along a smooth link curve, and let D^+=(D*D)^-1 D*. Differentiating the projector onto range(D) gives
$$
\dot\Pi=-\Pi\dot D D^+-(\Pi\dot D D^+)^* .
$$
Indeed differentiating D(D*D)^-1D* and expanding the inverse derivative cancels the two vertical terms. With the norm of imaginary quaternions, |[eta,v]|<=2|eta||v|. Thus (dot D phi)_e=-[eta_e,Ad_(U_e) phi_y], and ||dot D||<=2 sqrt(3)||eta||_infty on the cubic graph, by summing incoming positive edges. Since ||D^+||=1/s_min(D), section 3's coverage bound gives
$$
\|\dot\Pi\|\le4\sqrt3 L\sqrt{32/(pf_0)+1+2/p}\,\|\eta/a\|_\infty .
$$
This is a mesh-uniform local sensitivity estimate on the regular configurations meeting the stated physical-length hypothesis, for link velocities scaling as a times a continuum connection velocity. The derivative formula is invariant under fixed gauge changes of the entire curve. It is not a bound on sectional curvature of the quantum orbit measure, nor a proof of a weighted Poincare inequality for physical wavefunctions. The inverse orbit metric enters horizontal projection; bounding it only removes one possible geometric singularity. Further curvature terms, the Wilson weight and the ground state must be treated.

## 5. Exact massless spectral control

Take the noncompact quadratic lattice Maxwell theory on a periodic cubic spatial torus side ell, with spatial mesh and Euclidean time step both a. Remove spatial zero modes, and restrict to transverse spatial Fourier modes, i.e. quotient by linear gradient gauge directions. This is a deliberately massless Gaussian control, not the full compact U(1) model at arbitrary coupling. The spatial curl form on transverse modes has eigenvalue
$$
\lambda(p)=4\sum_{i=1}^3\sin^2(ap_i/2).
$$
For example take p=(2 pi/(a ell),0,0) and a real transverse sine mode with polarization in direction 2. Its amplitude q is a linear gauge-invariant magnetic observable after division by the nonzero curl singular value. In rescaled variables (absorb the positive bare coupling into q), the one-mode Wilson quadratic transfer kernel is proportional to
$$
\exp[-((q'-q)^2+\lambda(q^2+q'^2)/2)/2]
=\exp[-\alpha(q^2+q'^2)/2+qq'],
\qquad \alpha=1+\lambda/2.
$$
For lambda>0 let gamma=sqrt(alpha^2-1)>0. Direct Gaussian integration shows the ground state is proportional to exp(-gamma q^2/2), with eigenvalue proportional to sqrt(2 pi/(alpha+gamma)). Positivity identifies it as the top eigenstate. Its stationary Markov transform has conditional Gaussian mean q/(alpha+gamma)=e^-omega q and variance 1/(alpha+gamma), where
$$
\omega=\operatorname{arcosh}(1+\lambda/2)
=2\operatorname{arsinh}(\sqrt\lambda/2).
$$
The stationary variance is 1/(2 gamma). Hence the centered quadratic q^2-1/(2 gamma) is an exact nonconstant eigenfunction of K with eigenvalue e^(-2 omega). For three independent color copies of this linearized free model the sum of the three centered quadratics is invariant under global adjoint SO(3) rotations, and remains an eigenfunction with the same eigenvalue. Each copy's linear gradient gauge directions were already quotiented out. This demonstrates that the addition of a global color-singlet restriction to a free control does not itself generate a gap; the quadratic control is NOT asserted to satisfy the nonlinear non-Abelian Gauss law.

In physical units, the energy of this centered quadratic mode is
$$
\frac{2\omega}{a}=\frac4a\operatorname{arsinh}(\sin(\pi/\ell)).
$$
At fixed physical spatial period R=a ell and a->0 this tends to 4 pi/R, which tends to zero as R->infinity. Consequently no positive volume-uniform physical gap is possible in this control, even in the displayed singlet sector. The observable is a spatially smeared field-strength mode squared; the test concerns uniform finite-volume spectral coercivity rather than an assertion about convergence of a particular compactly supported local word along the reviewed Wilson hierarchy. In Abelian adjoint transport all holonomies act trivially and J=0 identically. In the formal quadratic expansion of non-Abelian Wilson action about identity, the commutators first enter beyond its free Gaussian part. Thus a proof using only the quadratic theory, projection identities and generic conditional relaxation must confront the massless control. The present noncommuting-loop estimate does discriminate algebraically, but a quantum spectral proof needs its nonperturbative realization under the interacting measure.

## 6. Trust quartet and revised research target

CONTROL a0350862fc5a46cabfa0db94c8c30ac0, output SHA256 3eaeea228683003e20e8a24746c5811aadc0228775dec1f0b588b767968435fa: 128 rational SU(2) unit-quaternion adjoint matrix inequalities (principal minors), 5 actual translated-square edge incidence enumerations, and 5 floating dispersion consistency checks. The analytic dispersion and limit follow exactly from Gaussian integration, not from the numerical checks. No sampling of actual Wilson fields or independent proof review.

| Node | Disposition |
|---|---|
| Non-Abelian geometric discriminator | Exact commutator potential, identically zero in Abelian case |
| Physical-length scaling | Exact fixed-size-loop weighted gradient inequality; conditional block coverage estimate |
| Gauge-orbit metric | Explicit regular-stratum horizontal projector sensitivity bound |
| Massless control | Exact Gaussian transfer soft quadratic mode, survives global color-singlet restriction |
| Actual running Wilson geometry | OPEN: fixed physical-size frustration, including rare regions and admissible weighted fields |
| Quantum geometric bridge | OPEN: orbit metric/curvature to energy of physical states; connection spectrum is not Hamiltonian spectrum |
| GAP-03/04/05/06 | No promotion; phase, coarse and fine physical coercivity, gap remain open |

Next bounded proof attempt: investigate the actual fixed-physical-size Wilson holonomy commutator, with source normalization, under blocking or character expansion. Test whether noncommutativity is generated and maintained in physical units, and whether a weighted orbit-metric estimate can be established that pays for rare nearly reducible regions. Simultaneously derive a genuine configuration-space physical-energy identity that uses this geometric object; if it cannot enter the physical spectral inequality, reject it as a mass-gap mechanism rather than proliferating conditional connection estimates. Retain the Maxwell control at every proposed promotion. Prior information-budget and Schur tools remain available but are not the primary research target. No claim of independent verification, novelty, or mass gap.

Additional replay on derivation base: CONTROL 2d1292cf663743deae38d959534e1fd6, output SHA256 552e115f13a470b639473e43cb47ee6f8e0168fc27fa6700b507181426d53d03, 32 exact rational full-rank horizontal projector differential identities and 32 scalar coverage/Poincare controls. These test the algebra, not the actual Wilson measure or physical energy bridge.
