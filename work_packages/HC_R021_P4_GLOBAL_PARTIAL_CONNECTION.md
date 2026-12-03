# HC-R021-P4 — Global partial connections and discriminant test

**State:** Solve research result, subject to internal role-scoped adjudication; not MATHCERT-certified  
**Parent:** `58e6b149afe24f22ca8700adaaf7e0a64ccba866`  
**Date:** 2026-12-03  
**Campaign:** HC-001; restricted target HC-R021-A8-CM4-C2

## L016 — Global partial connection and the sharp cohomological boundary

Retain L006/L007 and L015. Let X be the genus-four RM abelian fourfold, i:Y→X a smooth connected divisor with class S=bD, b>0, and F a vector bundle of rank r on Y. Let E=i_*F have ch(E)=N(D-qH^3/6), N,q>0; hence b=N/r. Write L=O_Y(Y)=K_Y (fix a nonzero invariant volume form on X to identify them). Set G=End(F), and Delta=2r c2(F)-(r-1)c1(F)^2=-ch_2(G).

If both mixed annihilator classes k7,k8 vanish on E, then G admits holomorphic differential operators along the globally defined two Hamiltonian maps

    v_i:L^{-1} → T_Y,     v_i(s mod s^2)=pi_i^sharp(ds)|Y,

where s is a local generator of the divisor ideal and pi_1=t1 wedge t2, pi_2=t3 wedge t4. In particular

    (i_{v_i})_*(At(G))=0 in H^1(Y,GEnd tensor L),
    (i_{v_i})_*(Delta)=0 in H^2(Y,Omega_Y^1 tensor L), i=1,2.

Here GEnd=End(G). The second pair of linear tests on H^2(Y,Omega_Y^2) has common kernel of dimension exactly two. Under i_*:H^{2,2}(Y)→H^{3,3}(X) it is exactly span_C{D^3,H^3}. Therefore these two discriminant contraction identities are compatible with the required L015 discriminant. They cannot by themselves exclude higher-rank bundles. This is not a sufficiency claim for the partial connections or for the eight relations.

### 1. The global operator and the scalar descent ambiguity

For one mixed class alpha=gamma+pi, gamma in H^2(O_X), use the first-order HKR deformation of the category of coherent modules (Toda, Lowen; abelian X has trivial Todd class). It is represented by the global first-order product on local functions

    a*b = ab + epsilon pi(da,db)/2,

and a scalar Cech two-cocycle 1+epsilon gamma_abc. There is no H^1(T_X) component and hence no first-order change of coordinate transition maps. On overlaps the local rings are the restrictions of the same deformed ring. The characteristic obstruction is the obstruction to an R-flat module lift of E in this twisted category (R=C[epsilon]/epsilon^2). Equivalently the module bar/Cech obstruction has local degree-two multiplication error, overlap degree-one compatibility error and scalar triple-overlap error. Vanishing allows a degree-one correction giving local flat modules and module isomorphisms on overlaps with the prescribed scalar twist. This is the first-order object obstruction theorem, not an assumption of an all-orders quantization. For a sheaf in degree zero the flat object lift is a flat sheaf: the exact triangle from multiplication by epsilon and reduction gives cohomology in degree zero and identifies ker(epsilon) with im(epsilon). One can alternatively use the obstruction theorem directly in the flat abelian category of coherent modules.

On a chart with equation s for Y, multiplication by s on the lifted module is epsilon T_s because s kills E on reduction. Here T_s:F→F is independent of a chosen local R-linear splitting, and the commutator identity yields

    [T_s,a] = pi(ds,da)|Y Id_F.

These are precisely the differential operators of L015. Any overlap module isomorphism reduces to the original identification of F and intertwines the operator epsilon T_s; therefore T_s for the same equation agrees on overlaps under the original identification, even though the lifts themselves have scalar gerbe descent. For s'=us, using u*s=us+epsilon pi(du,ds)/2 gives

    T_{us}=u|Y T_s - pi(du,ds)|Y Id_F/2.

This is the exact scalar ambiguity. Pass to G=End(F) and define

    nabla_s(A)=[T_s,A].

The commutator is an O_Y-linear endomorphism of F, and nabla_s is a differential operator on G with symbol v(s) Id_G. Scalars disappear, so nabla_{us}=u|Y nabla_s. Thus s mod s^2 maps O_Y-linearly to a differential operator on G with symbol v(s). This gives a splitting after pulling the Atiyah extension of G back by v:L^{-1}→T_Y. Equivalently it kills the contracted Atiyah class as stated. No flatness, involutivity or simultaneous lift over a two-parameter base is claimed; the two first-order lifts can be different.

The normalized Atiyah square represents ch_2(G). Contraction obeys the exterior Leibniz rule with its ordinary graded signs; if the contracted Atiyah class is zero, the contracted trace of its square is zero. This gives the claimed Delta identities globally, even where either v_i vanishes.

### 2. Compute the common discriminant kernel

Let V=H^0(T_X), W=H^1(O_X), and choose D-normalized bases as in L006, so D=sum x_j y_j with x_j dual to t_j and y_j basis of W. Decompose V=P1+P2 into the two real eigenspaces.

The normal sequence is

    0 → T_Y → V tensor O_Y → L → 0.

Weak Lefschetz identifies H^1(O_Y) with W and H^1(Omega_Y^1) with H^{1,1}(X). Kodaira vanishing on X in the sequence 0→O_X→O_X(Y)→i_*L→0 gives H^1(L) ≅ H^2(O_X). Under this last identification the map

    V tensor W → H^1(L)

is cup with contraction of S, up to common sign. To see the identification, differentiate local equations of the global divisor section in an invariant vector direction t; their differences after identifying the local line-bundle frames are the section times the logarithmic derivative of the line-bundle transition function. The connecting map H^0(L)→H^1(O_X) thus sends the normal displacement of t to t contraction c1(O_X(Y)), up to sign. Taking cup product with any W class, which is the restriction of a class on X, gives the stated H^1 map by naturality of the connecting homomorphism. Since S=bD with b nonzero, in the chosen bases this is antisymmetrization of a 4-by-4 matrix. Consequently

    image(H^1(T_Y) → V tensor W)=Sym^2(C^4),

of dimension 10, with matrices M symmetric.

By Serre duality on the threefold Y, the dual of the map

    H^2(Omega_Y^2) → H^2(Omega_Y^1 tensor L)

given by contraction with v_i is, up to common sign,

    H^1(Omega_Y^2 tensor L^{-1}) → H^1(Omega_Y^1).

Use Omega_Y^2 tensor K_Y^{-1}=T_Y and L=K_Y. This dual map sends t to contraction with the ambient invariant two-form omega_i=pi_i contraction vol_X, restricted to Y. Pointwise, choose n with ds(n)=1, write vol_Y=(n contraction vol_X)|TY, and contract vol_Y with v_i and t. The normal factors cancel: v_i=pi_i^sharp(ds), and the component of pi_i in wedge^2 T_Y contributes zero to the restriction of its contraction with vol_X. What remains is, up to sign, (t contraction omega_i)|TY. This proves the identity globally including at the zeros of v_i. For pi_1 the two-form omega_1 is a nonzero multiple of x_3 wedge x_4; for pi_2 it is a multiple of x_1 wedge x_2.

Thus the sum of the two dual images in H^1(Omega_Y^1)=V^* tensor W consists exactly of matrices whose two diagonal 2-by-2 blocks each have trace zero and whose two off-diagonal blocks are arbitrary. Indeed multiplication by the alternating 2-by-2 matrix J sends symmetric 2-by-2 matrices isomorphically to trace-zero matrices; the off-diagonal block of a symmetric 4-by-4 matrix is arbitrary, and projecting onto either row block loses the relation with the transpose block. Each dual image has dimension 3+4=7 and they occupy complementary row blocks. Their sum has dimension 14 in the 16-dimensional space H^1(Omega_Y^1).

Serre duality now gives common kernel dimension 16-14=2. Under Poincare duality and weak Lefschetz, the Gysin map H^4(Y,C)→H^6(X,C) is an isomorphism (dual to H^2(X,C)→H^2(Y,C)); it identifies the relevant pairing with integration on X. Both D^3 and H^3 pair to zero against the trace-zero-block subspace: in the diagonal RM normal form only the trace of each diagonal block can contribute to the top exterior power. D^3 and H^3 are independent since the ratios of the two complementary-index coefficients are distinct, as a!=b in L006. They span the two-dimensional annihilator. QED.

### 3. Consequence and a necessary next test

The L015 requirement is

    i_*Delta(F)= r^2 S^3/12 + (rNq/3) H^3.

It lies in the exact common kernel just computed. Thus the linear discriminant conservation law furnished by the two contractions does not decide existence. One cannot claim that Delta=0 from the partial connections. On the locus where both v_i are nonzero, their directions span a rank-two distribution, so the degree-two Atiyah class of G vanishes in H^2(U,Omega_U^2) by the ordinary Atiyah-form wedge argument (or Bott-type vanishing for noninvolutive distributions, Abate–Bracci–Suwa–Tovena). The Gauss map of a smooth ample divisor is finite: it is defined by the globally generated ample normal line L, the pullback of O(1); any positive-dimensional fiber would have a curve on which L has degree zero. The singular locus of the distribution consists of the inverse images of the two complementary projective lines, and has dimension one. This gives a concrete locus for residue analysis, but vanishing of a Dolbeault class on the noncompact open U does NOT alone imply de Rham vanishing there, or that Delta is a sum of fundamental classes of the degeneracy curves. Do not use such a conclusion without an actual localization theorem and residue computation. The relevant literature is Abate–Bracci–Suwa–Tovena, Localization of Atiyah classes, Rev. Mat. Iberoam. 29 (2013), 547–578, DOI 10.4171/RMI/730.

## L017 — No line-bundle direct summand; rank-two numerical interface

Assume all eight annihilator directions kill E (not just k7,k8). If F contains a line-bundle direct summand A, then E contains i_*A as a direct summand. Naturality of the characteristic action and semiregularity implies the eight directions annihilate ch(i_*A) under contraction. Weak Lefschetz lifts c1(A) uniquely to a rational (1,1) class a on X. Put B=a-S/2. GRR gives ch1(i_*A)=S, ch2(i_*A)=SB, ch3(i_*A)=S B^2/2+S^3/24.

The six internal block-symmetric H^1(T_X) generators kill S, and kill SB. By hard Lefschetz, multiplication by S on H^2(X) is injective, so they kill B. In the D-normalized basis this forces B=b_1 D_1+b_2 D_2, where D_1=x1 y1+x2 y2 and D_2=x3 y3+x4 y4. Explicitly the matrix of B must satisfy that M^T B is symmetric for every symmetric block-diagonal M; taking the two block projectors kills off-diagonal blocks, and taking the elementary symmetric matrices in either 2-by-2 block forces each block scalar. (Transposing the matrix convention does not change this conclusion.)

The H^{0,2} component of each mixed contraction of ch(i_*A) is pi_i contraction SB; there is no rank component because the sheaf is divisor-supported. With B as above this component is a nonzero scalar times b_i y_{2i-1} wedge y_{2i}, so b_i=0 for both i. Thus B=0. Write c=-q/6<0. The mixed generators have gerbe parts gamma_i satisfying gamma_i D+c pi_i contraction H^3=0. For the line summand the H^{1,3} component would then be

    gamma_i S + pi_i contraction (S^3/24)
      = (b^3/24 - b c p_i) (pi_i contraction D^3),

where p_1=a_H^2 b_H and p_2=a_H b_H^2 are strictly positive, the ratios in the L006 normal form H=a_H D_1+b_H D_2. This is nonzero since b>0 and c<0. Contradiction. Therefore no such line direct summand exists, regardless of the rank of F. Nonsplit extensions are not excluded by this argument; do not infer the same property for subbundles or quotients.

For rank two the numerical target takes a convenient form. Since D is integral primitive, S=kD for k=N/2 a positive integer. L015 implies c1(F)=i^*S and

    i_* c2(F)=S^3/3 + Nq H^3/6.

The rank-two identity ch3(F)=(c1^3-3 c1 c2)/6 makes the degree-eight GRR term vanish automatically with c1(F)=i^*S. Thus the desired determinant can be taken to be L (up to the appropriate Picard choice); the above c2 equation is the entire remaining numerical Chern-character requirement for such a rank-two bundle. A concrete construction avenue is Hartshorne–Serre: seek an lci curve Z in Y with omega_Z ≅ L^2|Z and the indicated pushed-forward class, so an extension 0→O_Y→F→I_Z tensor L→0 can be locally free. The usual obstruction H^2(Y,L^{-1}) vanishes by Serre duality and Kodaira (dual to H^1(Y,L^2)). This is a specified constructive search interface, not a claim that such a curve or annihilator-compatible bundle exists. The exposed-curve obstruction applies to F's support, not to the zero scheme of a section of a locally free F. A split extension is impossible if all eight vanish, by the previous paragraph.

## Source and claim boundary

- Markman arXiv:2509.23079v1 and v2 (revision 2026-11-16), Question 11.2.2, Corollary 11.2.6, Example 11.2.7, Lemma 11.2.8. Relevant target and class agree; v1 remains the historical lock, v2 is additional concordance evidence, not an automatic replacement.
- Toda, Deformations and Fourier-Mukai transforms, arXiv:math/0502571; Lowen, Hochschild cohomology, the characteristic morphism and derived deformations, arXiv:0707.2602. The first-order twisted-module obstruction theorem is imported, not newly proved here.
- L006/L007, L014/L015; standard Atiyah extension, GRR, Lefschetz, Serre duality, Kodaira, Hartshorne–Serre.
- Bhattacharjee and Bhattacharya, Secant Objects for Weil Classes on Abelian Varieties, preprint v1, posted 2026-11-06, https://www.preprints.org/manuscript/202611.0672: Theorem 43, Corollary 18, Remark 34. Reports overlap with local reduced-curve and ideal-curve obstructions and explicitly leaves smooth divisorial vector bundles. No novelty or priority claim; the preprint is not peer-reviewed and is not used as independent certification of our results.
- Internal Solve review only. L016/L017 supply necessary conditions and precise non-implications. No existence, rank-20, all-orders, restricted-Hodge or MATHCERT claim. The next actual mathematical task is to construct or exclude a nonsplit higher-rank bundle (starting with the rank-two numerical interface), and test the projective partial-connection equations themselves, including the degeneracy-curve residue contribution.
