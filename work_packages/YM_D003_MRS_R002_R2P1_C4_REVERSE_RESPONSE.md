# YM-D003-MRS-R002-R2P1-C4 — reverse mass-to-marginal shell response

| Field | Result |
|---|---|
| Result status | Proved restricted leading-order reference formulas and scale-local derivative bounds; conditional full MRS transfer |
| Conditional on | Ordinary Euclidean Feynman gauge, canonical SU(2) action, a smooth fixed radial shell covariance F(p^2)=k^(-2) f(p^2/k^2) with compact support away from zero, fixed other couplings, local Taylor projections; one-loop expansion at t=0 |
| Strongest supported claim | Both quadratic marginal slopes are O(g^2/k^2), both independent quartic slopes O(g^4/k^2), with explicit coefficients; the cubic coupling slope has O(g^3/k^2) power counting under the same smooth-shell assumptions. |
| Not claimed | Full MRS mass-to-marginal slopes, accumulated bare-parameter control, exact critical mass tuning, convergence, physical mass gap |
| Support-route class | Exact finite verification of tensor coefficients; analytic reference-sector derivation and conditional scale estimate |
| Foundation | Classical finite matrix algebra, smooth compactly supported momentum integrals and ordinary perturbative 1PI rules; constructive source/measure and anisotropic bounds deferred |
| Certification | Provisional native research, not independent certification |
| First executable step | Transport the local slopes through the actual coupled relevant/marginal scale recursion, proving a uniform normalized response or exposing its exact instability. |

Exact Solve base 81168ed38d8b3fe39e472c54b26e61e0371f1a30. Consumes coupled-response PR 1424 (e45ecd95e51c5d62a43d24ddecf89824aba6e59f), leading mark PR 1421 (7f1429affab2ba0e524ebf6cd9b75d33b2ca742d), fixed-mean PR 1417, C3-A local projector at fc9ff6e7c346910295e6ee5594fb901b0d77b87f and previous mixed-slice estimate. Source authorities Forge 90254084f3d06dcaad1a6a950039396ea85c23f9, 9b6413a7ca5972b7d724ea8f1594c01b8f46cf45; MRS CMP 155 (1993), 325–383, DOI 10.1007/BF02097397, III.1 and V.E. This work uses the source-concordant local operator list from C3-A and the earlier canonical reference model; it does not assert that the actual anisotropic MRS phase-space propagator equals this shell. No new primary-source byte acquisition or independent semantic review is asserted.

## Object, obstruction and model

Previously we calculated how marginal coefficients influence the artificial mass. Now reverse the arrows. If every propagator at scale k behaves as k^(-2), a mass mark adds one propagator and improves the superficial degree by two. But Taylor projection involves momentum derivatives, which may differentiate cutoff weights; noncommuting gauge vertices must not be replaced by scalar vertices. Work with a real nonnegative smooth profile f supported on a fixed compact subinterval of (0,infinity), and F(s)=k^(-2) f(s/k^2), s=p^2. On its support, the free Feynman propagator is F(s) I, with a mass t deformation F/(1+tF). At t=0 the mark is -F^2. Extend F by zero; compact smooth support permits shifting loop variables and differentiating external momenta without a moving-domain boundary term. A hard shell would need boundary terms. Integrate over all R^4 with dmu=d^4p/(2pi)^4, which is s ds/(16pi^2) after radial averaging. All slopes below refer to induced action coefficients, not compensating counterterm signs (a subtractive counterterm has the opposite sign).

Canonical action coefficients follow PR 1424: c A(-Delta)A, d(div A)^2, a |A|^4/24 and e/4 sum_mu,nu |[A_mu,A_nu]|^2. The classical quartic has coefficient g^2 in the last tensor. Fixed g and no pre-existing marginal insertions for the leading calculation. The local two-point Hessian is t I+2c q^2 I+2d qq^T. The ordinary ghost operator has no explicit t mark with its parameters fixed, not a claim about the full dressed/flow derivative. A constant external field is a formal local Taylor probe, not an integrated zero mode. The gauge-restoring signs and trace normalizations of III.1 must be transported separately.

## 1. Quadratic slopes: explicit marked Taylor jet

Use the standard ordinary cubic tensor with external momentum q and internal p,-p-q:
V_(mu alpha beta)=delta_(mu alpha)(q-p)_beta+delta_(alpha beta)(2p+q)_mu+delta_(beta mu)(-p-2q)_alpha.
Contract the two internal Lorentz indices. In d=4,

$$
K_{\mu\nu}=\delta_{\mu\nu}(2p^2+2p\cdot q+5q^2)+10p_\mu p_\nu+5(p_\mu q_\nu+q_\mu p_\nu)-2q_\mu q_\nu.
$$

This follows by expanding the nine products (or using a=q-p,b=2p+q,c=-p-2q, a+c=-b: K=delta(a^2+c^2)+2bb^T+ac^T+ca^T). The unmarked gluon bubble is -g^2 integral F(p^2)F((p+q)^2)K, from adjoint Casimir 2 and symmetry factor 1/2. Differentiating marks either line. Change p -> -p-q in the second term, using K symmetry, to obtain

$$
\partial_t\Pi^{\rm bubble}_{\mu\nu}(q)=2g^2\int F(s)^2F((p+q)^2)K_{\mu\nu}(p,q)\,d\mu.
$$

The quartic tadpole mark is independent of q and contributes only to mass. The ghost mark vanishes at fixed ghost parameters. Put q=epsilon v, contract with a unit polarization u, h=u dot v. The q^2 jet uses F((p+q)^2)=F+2epsilon(p dot v)F'+epsilon^2[F'+2(p dot v)^2 F'']+o(epsilon^2). Angular averages E[(p dot v)^2]=s/4 and E[(p dot v)^2(p dot u)^2]=s^2(1+2h^2)/24 give the marked epsilon^2 coefficient divided by 2g^2:

$$
\int F^2\{(5-2h^2)F+(11/2+5h^2)sF'+(11/6+5h^2/3)s^2F''\}\,d\mu.
$$

The coefficients of 1 and h^2 extract the c and d slopes (the factor 2 in the Hessian cancels the factor 2 in the marked bubble). Define
$$
I=\int_0^\infty s F^3\,ds,\qquad J=\int_0^\infty s^3 F(F')^2\,ds.
$$
Integration by parts, using smooth compact support, gives integral s^2 F^2 F' = -2I/3 and integral s^3 F^2 F'' = 2I-2J. Thus
$$
\boxed{\partial_t c_{\rm ind}=\frac{g^2}{16\pi^2}(5I-11J/3),\qquad
\partial_t d_{\rm ind}=\frac{g^2}{16\pi^2}(-2I-10J/3).}
$$
Both I and J scale exactly as k^(-2). For nonzero nonnegative F, the longitudinal induced slope is strictly negative; the kinetic slope depends on the profile. These are reference induced coefficients, not a Slavnov-identity assertion or actual MRS counterterm signs. Subtracting the full C3 two-point jet removes these local pieces from the irrelevant remainder but does not remove their reinsertion into the running marginal parameters.


## 2. Quartic slopes: two non-equivalent background probes

Let A_mu=s0 W_mu, W_mu in R^3=su(2) with bracket the cross product. Use L_mu v=W_mu cross v, skew real matrices. For momentum p=r n, write the fluctuation Hessian as H_0+s0 g r B+s0^2 g^2 C. Ordinary gauge fixing is independent of the background. Direct expansion of F(A+psi)^2/4: linearized curvature is D_mu psi_nu-D_nu psi_mu; the remaining quadratic term is g/2 sum F_mu,nu dot [psi_mu,psi_nu]. Hence with q_mu=p_mu I-i g s0 L_mu the curvature Hessian is delta sum q_j^2 - q_nu q_mu + [q_mu,q_nu]. Subtract its zero-background part and add ordinary fixed gauge fixing. In dimensionless blocks,
$$
B_{\mu\nu}=-i(2\delta_{\mu\nu}\sum_j n_j L_j-n_\mu L_\nu-n_\nu L_\mu),\quad
C_{\mu\nu}=-\delta_{\mu\nu}\sum_j L_j^2-L_\mu L_\nu+2L_\nu L_\mu.
$$
B,C Hermitian on the 12 fluctuation coordinates. The extra curvature commutator is essential for noncommuting W. The one-loop mass derivative is Tr H^(-1)/2. Expand the inverse to fourth order in s0. Since H_0^(-1)=F I, cyclic trace identifies the three orderings of two B and one C:
$$
[s_0^4]\,\partial_t\Gamma_{1\ell}
=\frac{g^4}{2}\int\{F^3\operatorname{Tr} C^2-3sF^4\operatorname{Tr}(B^2C)+s^2 F^5\operatorname{Tr} B^4\}\,d\mu .
$$
Here s=p^2, not s0. For the angular evaluation use 24 equally weighted directions (±e_i±e_j)/sqrt(2), i<j. Their second moments are delta/4 and fourth moments agree with the sphere: diagonal 1/8, distinct paired 1/24, odd moments zero. Since the traces have degree at most four in n, this is exact cubature, not Monte Carlo. Results (trace over all 12 coordinates):
| Probe | Tr C^2 | mean Tr B^2 C | mean Tr B^4 |
|---|---:|---:|---:|
| W_1=e_color1, others 0 | 6 | 15/2 | 37/2 |
| W_1=e_color1, W_2=e_color2, others 0 | 26 | 53/2 | 158/3 |
| W_1=W_2=e_color1, others 0 | 24 | 30 | 74 |

The third is an exact commuting control: rotation of the spacetime direction and doubling squared norm multiplies the quartic traces by four. The local O(4)- and adjoint-rotation-invariant quartic polynomial of a real 4 by 3 field lies in span of (Tr W^TW)^2 and Tr[(W^TW)^2] (singular values, symmetric degree-two polynomial in their squares). Equivalently use norm quartic and commutator quartic; parity-odd epsilon contraction vanishes for constant fields with only three color directions. Radial integration preserves the symmetries. Thus the first two probes identify both coefficients uniquely. The first probe evaluates a/24, the second a/6+e/2. Extract a by 24 times first, e by twice (second minus four times first). Including the determinant half-factor gives

$$
\boxed{\begin{aligned}
\partial_t a_{\rm ind}
&=g^4\int(72F^3-270sF^4+222s^2F^5)\,d\mu,\\
\partial_t e_{\rm ind}
&=g^4\int(2F^3+(21/2)sF^4-(64/3)s^2F^5)\,d\mu .
\end{aligned}}
$$
All integrals scale as k^(-2). For a plateau F=1/s, the local integrands become 24g^4/s^3 and -(53/6)g^4/s^3, respectively. Cutoff transitions may alter the integrated signs. This establishes two independent slopes, not merely a norm-quartic estimate or an assumption of vanishing commutator channel.


## 3. Cubic slope and conditional coupled remainder

For the ordinary one-loop three-point sector, let X(A) be the Hessian term linear in the external field, and Y(A) the quadratic term. The coefficient homogeneous of degree three in the mass-marked trace is
`Tr[G X G Y G+G Y G X G-G X G X G X G]/2`,
where products carry internal momentum shifts. This follows directly from the Neumann expansion. X carries one g and one momentum, Y carries g^2 and no momentum; the local cubic derivative projection extracts one external momentum. On fixed smooth compact shells, its derivative either replaces a momentum by a constant or differentiates a covariance, costing k^(-1). Thus both traces have bound C_f g^3 k^(-2) after integration and projection: the first has three propagators, one momentum and one external derivative; the second has four propagators, three momenta and one external derivative. The ghost explicit mark is zero; the bare coupling has no explicit mass derivative. This is a bound for any fixed bounded projection of the ordinary local cubic jet, not a calculation of its coefficient or a proof that MRS homothetic gauge uses that coordinate.

Collecting the reference local increments:
- k^2 |partial_t c_ind| and k^2 |partial_t d_ind| <= C_f g^2;
- k^2 |partial_t a_ind| and k^2 |partial_t e_ind| <= C_f g^4;
- k^2 |g partial_t g_ind| <= C_f g^4.

All constants depend on the fixed shell profile, not k. Scaling p=k P in the smooth-shell integrals proves this directly. Under the other reference hypotheses in PR 1424, substituting these *local* slopes into its local Jacobian gives O(g^4) feedback per shell. This is an explicitly checked leading-order instance of the proposed small-slope criterion. It does not identify slopes with derivatives of cumulative running coefficients. Sign of subtractive counterterms is opposite to the induced action coefficients; absolute bounds unaffected.

## 4. Precise transfer obstruction

The actual MRS shell label (i,alpha) has different temporal and spatial scales. The compact isotropic shell proof uses one k for every momentum derivative. In the anisotropic problem the time moment may cost M^(-alpha) rather than M^(-i); the missing mixed graph reserve and full local Taylor projection must restore the appropriate gains. Neither the current proof nor a change of notation establishes that. Similarly, a derivative with respect to the common bare mass requires multiplication by all preceding scale Jacobians, including marginal-to-marginal transport. One cannot sum O(g_i^4) local estimates and infer a uniform bare derivative without a transport theorem.

At finite cutoffs, the derivative of a scale recursion U_(i+1)=T_i(U_i) is D T_i(U_i) times the previous derivative. In dimensionless coordinates m_i=t_i/k_i^2 and marginal vector z_i, the above calculation identifies the reference orders of the mass-to-marginal block. To turn this into C4 closure, derive the actual source-localized map, isolate the leading mass multiplier and prove controlled transport of its off-diagonal blocks. A separate determinant/background compatibility estimate and actual root existence are still required.

## Spine and trust quartet

D003 -> MRS-R002 -> MT1-A1 -> C4-MARK -> reverse local response; consumes C3-A and the forward Jacobian PR 1424. The local reverse calculation discharges only the ordinary reference calculation, not source transfer or scale induction.

**Proved:** the smooth-shell two-point formulas, quartic projection formulas and leading reference derivative orders. **Checked:** 3888 exact tensor contraction components, 72 quartic angular direction evaluations, commuting scaling and exact spherical cubature. **Open:** actual MRS marked local slopes, anisotropy, rescaling, forests, determinant, cumulative normalized flow. **External verification:** independent analytic/source-semantic scrutiny before claim promotion.

| Debt class | Node | Completion criterion |
|---|---|---|
| SEMANTIC_CORRESPONDENCE | C4-MARK | Map canonical operators and shell cutoff to actual MRS normalization and projector |
| ANALYTIC_ESTIMATE | C4-MARK | Establish marked anisotropic moments and higher-order remainder with correct scale powers |
| MISSING_LEMMA | C4-FLOW | Prove cumulative coupled Jacobian transport in actual running coordinates |
| UNPROVED_BRIDGE | C4-BRIDGE/C5 | Verify exact mass equation, invariant domain and background/determinant normalization |
| FOUNDATIONAL_PROFILE_GAP | C4-BRIDGE | Construct actual admissible source chart and justified differentiation |
| EXTERNAL_SOURCE | C4-MARK | Independent source-concordance review |

Replay CONTROL capture 18d16bc776734a9481b59146c1c0ba93, output SHA256 6342afcaae673e38e43516fffa9b6fdc4ddc90ed7837aebac27da402c7382530. Integer matrices for L, R=iB, C; trace B^2 C=-Tr R^2 C; rational angular factors 1/2 and 1/4 for the quadratic and quartic traces. 81 momentum vectors times three external vectors times 16 tensor entries. Exact direction cubature and three independent probe evaluations. No actual MRS graph replay. Resource budget: one bounded CPU arithmetic run, no GPU or training.

Reader exercise: at the plateau F=1/s, compute 72-270+222=24; the second independent probe gives 2+21/2-64/3=-53/6. Why can neither coefficient alone predict a sharp-cutoff integrated value? For the quadratic slopes, show that J>=0 and d_ind' is strictly negative for a nonzero nonnegative profile. Then substitute the scale transformation F=k^(-2)f to see the extra k^(-2).

First executable step: take the C4 two-boundary scale recurrence and form its dimensionless Jacobian. Derive a weighted transport lemma controlling the leading relevant multiplier, local off-diagonal feedback and accumulated marginal evolution; identify the precise source-localized assumptions required. Completion test: uniform-in-depth estimates with an explicit smallness or failure threshold and no replacement of an actual MRS coefficient by the reference coefficients. C4/C5 remain open. No continuum/OS/IR removal or physical mass gap is claimed.
