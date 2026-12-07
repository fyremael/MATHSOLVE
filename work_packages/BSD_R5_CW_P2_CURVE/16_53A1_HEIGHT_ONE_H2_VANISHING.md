# CURVE-52–54 — independent height-one second-cohomology vanishing for 53a1

## Status and exact inputs

**Bounded internal theorem, independent of the candidate Kato period/nonvanishing bridge.** For E=53a1 the ordinary open-S global Iwasawa second cohomology vanishes at the height-one prime (2) of the real cyclotomic Iwasawa ring. Its reduction modulo 2 before localization injects into a two-dimensional vector space with trivial cyclotomic action. This follows from the protected CURVE-37–39 finite-layer residual localization theorem and classical finite-module duality. No assertion of uniform vanishing, actual Kato residual nonvanishing, historical R5-RES reopening, or BSD certification.

Continuation #1396, entering protected MATHSOLVE f49ea2a00c469d0c62c69fbe593c87f97cea09e4. Protected dependencies: CURVE-37–39, 11_53A1_RESIDUAL_LOCALIZATION_TOWER.md and companion exact arithmetic; CURVE-40, 12_INTEGRAL_KATO_AND_SIGN_LATTICE.md; protected WP60A-A1 determinant membership theorem and R5-LIFT/PRIM. The prospective Kato witness CURVE-49–51 (7d8f04e1bb87de4097b1a9f8950346d7019ab0c4) and MATHFORGE #703 exact period reconstruction (91a2a26ddedb755acfdf98b45afc2ffe21cb6c55) are NOT hypotheses for the cohomological vanishing.

Source: Romyar Sharifi, Iwasawa Theory, Appendix A, Theorems A.0.3, A.0.6, A.0.8 and Remark A.0.7, https://math.ucla.edu/~sharifi/notes/iwasawa-app-a.html (read 2026-12-07; finite-module local duality, Poitou–Tate nine-term sequence with real-place Tate modification). These are the same standard duality interfaces already used by CURVE-07; no new arithmetic source-admission claim. Current GI-STEWARD-0003 and GCL-AGENT-STAFFING-001 permit distinct role-scoped logical reviews, no separate identity or generic signoff for bounded internal mathematical work. MATH-PROGRAMME selective verification explicitly cancels a universal specialist gate. The supporting source-review assignment #4151 concerns the different Kato normalization question; it is not a prerequisite to the theorem below.

## CURVE-52. Exact residual H2 at each real cyclotomic layer

Write S={2,53,infinity}, T=T2(E), V=T/2T=E[2], Q_n for the real cyclotomic degree 2^n field (not the local field Q2), S_n for the places above S. The Weil pairing identifies V with V^vee(1). The residual image is S3. The real abelian tower is disjoint from its splitting field since the only possible nontrivial abelian intersection would be the imaginary quadratic subfield Q(sqrt(-53)); hence H0(G_{Q_n,S_n},V)=0. At a real place, complex conjugation is a transposition, so V is free of rank one over F2[C2]. Its Tate cohomology in every degree vanishes; in positive degrees the ordinary real local cohomology vanishes as well. Do not use a blanket assertion of cohomological dimension two for arbitrary 2-primary representations over totally real fields.

Protected CURVE-39 proves that
    H1(G_{Q_n,S_n},V) -> H1((Q_n)_2,V)
is injective at every n, by the exact residual cubic-field computation and the infinite-tower fixed-vector argument. In particular the kernel of localization to the direct sum of all S_n places is zero. Finite-module Poitou–Tate duality identifies the degree-two localization kernel with the Pontryagin dual of the corresponding degree-one localization kernel for V^vee(1). The latter is zero by self-duality and CURVE-39. The final term in the nine-term Poitou–Tate sequence is H0(G_{Q_n,S_n},V^vee(1))^vee=0. Thus the degree-two localization map is an isomorphism
    H2(G_{Q_n,S_n},V) ~= direct sum_{v in S_n finite} H2((Q_n)_v,V).
The archimedean Tate terms are zero as just checked. This is not the claim that each finite local H2 is zero.

The local terms are explicitly constant:
* At 2 there is one place, totally ramified. The residual local image over Q2 is C2, with quadratic splitting field Q2(sqrt(-53)), as established in CURVE-37. This is not the first real cyclotomic quadratic extension Q2(sqrt2). A procyclic Z2 extension has only one quadratic subextension. Consequently this residual local quadratic field stays disjoint from every layer, and V has a one-dimensional fixed line at every layer.
* At 53 the residual inertia image is a transposition (CURVE-16, valuation of the minimal discriminant is one). Since inertia is normal in the local decomposition group and the normalizer of a transposition subgroup in S3 equals that subgroup, the entire local residual image is C2. The real cyclotomic extension is unramified at 53 and so the same inertia image persists at each layer. There is one place above 53 at every layer: 53 is 5 modulo 8, so its sign-free image in 1+4Z2 is a topological generator (the exponent of 5 is odd). Hence the local invariant line at this place is again exactly one dimensional at every layer.

Local Tate duality identifies each of the two finite local H2 groups with the dual of its one-dimensional invariant line. In particular
    dim_F2 H2(G_{Q_n,S_n},V)=2
for every n, including n=0. Corestriction on local H2 is dual to restriction on local H0 of the Tate dual. These latter restriction maps identify the very same fixed lines in V (each extension has retained the C2 image). They are isomorphisms. Local and global localization commute with corestriction, with no sum over multiple primes since both 2 and 53 have a unique place. Thus all transitions on global H2 are isomorphisms. Cyclotomic deck transformations preserve both local summands and act trivially on the individual one-dimensional F2 spaces. This identifies the whole compatible system, not only its dimensions.

## CURVE-53. Iwasawa integral consequence

Let Lambda=Z2[[U]], U=[5]-1, A=F2[[U]], and M=Lambda tensor_Z2 T with the inverse cyclotomic coefficient action. Set C_Iw=R Gamma(G_{Q,S},M), using ordinary continuous global cohomology. Its reduction modulo 2 has coefficients Mbar=A tensor_F2 V. For compact coefficients finite-layer Shapiro and inverse limits identify
    H2(G_{Q,S},Mbar)=lim_n H2(G_{Q_n,S_n},V)
with corestriction. To justify this passage, use the surjective inverse system of finite coefficient modules; continuous cochains lift through finite coefficient surjections by finite set sections, and the Milnor lim^1 H1 term vanishes since the finite-layer H1 groups are finite and hence Mittag-Leffler. The maps are the actual Shapiro-compatible corestrictions, not restrictions. CURVE-52 therefore proves
    H2(G_{Q,S},Mbar) ~= (A/(U))^2.
In particular U annihilates the entire residual degree-two Iwasawa group. No asymptotic class-group extrapolation, analytic interpolation, Kato class or derivative theorem enters this computation.

Multiplication by 2 is injective on M, and the quotient is Mbar. The compact continuous coefficient sequence is exact (continuous set sections also exist for this reduction, e.g. coefficientwise binary digits). The long exact sequence gives
    H2(C_Iw)/2 H2(C_Iw) -> H2(G_{Q,S},Mbar)
injectively. Therefore U annihilates H2(C_Iw)/2. We use standard finite generation of global Iwasawa cohomology in degree two for the finite free cyclotomic coefficient module over a finite S, already present in the protected WP60A-A1/R5-LIFT determinant hypotheses. In the present residual S3 case the real restriction of T is even integrally an induced C2-module: choose a vector whose reduction is not fixed by conjugation; it and its conjugate are a Z2 basis by Nakayama. Thus the real Tate correction at the coefficient level is acyclic. The result here concerns the ordinary open-S C_Iw, not an assertion that every alternative real-corrected complex has the same individual cohomology groups.

Localize at q=(2), R=Lambda_q. This is a DVR with uniformizer 2, and U is a unit. Exactness of localization implies
    H2(C_Iw)_q / 2 H2(C_Iw)_q = 0.
By finite generation and Nakayama,
    H2(C_Iw)_q=0.
This is the claimed vanishing of the entire localized ordinary second cohomology, not just a conditional equality of two valuations. More generally a finite set of additional unramified odd primes, if explicitly required in a different open-S complex, would need a separate comparison; do not silently identify arbitrary Selmer or compactly supported complexes with this one.

## CURVE-54. Exact scope of the determinant implication

Under the protected WP60A-A1 rank-one/two-term determinant presentation for the matching ordinary open-S complex, the determinant lattice at q is
    Fitt^0_R(H2(C_Iw)_q) H1(C_Iw)_q = H1(C_Iw)_q.
The equality of the determinant and ordinary cohomology lattices follows from CURVE-53 regardless of whether any candidate analytic class is primitive. The protected R5-LIFT real-place comparison contributes a unit determinant factor and its finite strict/Kummer control corrections vanish after localization at q (R5-LIFT §§7,11). Retain those comparisons explicitly if referring to the protected primitive determinant line; do not infer that their individual cohomology groups are identical to the ordinary complex.

For a selected integral Kato class a in G=H1(C_Iw), CURVE-40's order-three argument applies with the real ring A: the coefficient action of an order-three residual element in the cyclotomic kernel is trivial, and h-1 is invertible on V. Consequently G/2G is torsion-free over A. It follows that a/1 in G_q is primitive exactly when a has nonzero image in G/2G. Indeed localization at q inverts precisely elements with nonzero reduction in A, and torsion-freeness makes reduction inject into its fraction-field localization. Finite-layer nonzero residual image suffices by the specialization map; conversely if every finite image vanishes then the residual inverse-limit cohomology image is zero by Shapiro and lim^1 H0=0, and the injection G/2G into that residual cohomology forces a in 2G. With the equality of lattices above, this is exactly the determinant-generator test for the matching class. This recovers the earlier conditional implication in issue #1396 comment 7477469829 and strengthens its algebraic side: vanishing of localized H2 is now proved without the Kato witness.

No claim that every integral class generates the line, that a particular auxiliary class is nonzero, or that every cyclotomic Selmer mu invariant equals zero. H2 here is ordinary global cohomology of the specified Tate representation and S. The source/period normalization and actual analytic class nonvanishing remain separate. For the original-tower class in CURVE-49–51 the existing source packet and degree-four witness supply a candidate for that final test, not a hypothesis of CURVE-52–53.

## Evidence and next action

**Proved:** exact finite H2 description and corestriction, residual Iwasawa H2, integral height-one vanishing, and determinant-lattice implication under the matching protected presentation. **Checked:** protected CURVE-37–40 dependencies, standard finite duality sequence, local decomposition at 2 and 53, finite inverse-limit and Nakayama arguments. The small finite group action and cyclotomic exponent replay accompanies this theorem. **Open:** actual Kato class nonzero under the exact source normalization, selected-instance disposition, leading-term and uniform lane. **External verification:** applicable actual claim-certification authority; this internal theorem is not a MATHCERT certificate. Supporting specialist #4151 remains valid for the separate material source decision, not a general stop condition. No new CI workflow or claim promotion. First executable step: apply this duality reduction to other selected curves by testing their finite residual localization kernels, and in parallel scrutinize the actual Kato normalization. Do not extrapolate 53a1's explicit residual localization computation to another curve without its own proof.
