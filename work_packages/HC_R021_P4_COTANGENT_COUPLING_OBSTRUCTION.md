# HC-R021-L039/L040 — Intrinsic cotangent coupling and its exterior-algebra obstruction

Status: internal Solve continuum research, subject to exact-head adjudication; not MATHCERT-certified.
Parent: c274b31dda508e2fec22cf5ff5b62804e9af9219. Date: 2026-12-06. Spine: HC-R021-P4-A3.

Scope: genuine quadratic RM source X, smooth connected ample divisor Y of class S=kD, L=K_Y, conormal and normal sequences, the two Hamiltonian symbols and independent normal classes ell_i of L031/L033. The terminal target remains rational cycle-class surjectivity in the fixed CM/Weil component. This work does not claim a target character or simultaneous operators, six ordinary lifts, exact full characteristic rank, general higher-rank exclusion, all-orders transport, or certification.

## 1. Change of geometry, not depth

L037/L038 close ordered normal-line towers. The cotangent bundle K=Omega_Y^1 (rank three; K is not the canonical line, denoted L) has actual endomorphism-valued Atiyah defects, rather than scalar line defects. Its dual T_Y supplies a distinct graded geometry. We examine arbitrary extensions with these terms, not a particular sampled cocycle. The conormal sequence is

    0 -> L^-1 --n--> U tensor O_Y --p--> K -> 0,

where U=H^0(X,Omega_X^1), dim U=4. Fix a basis x_j of U and write n=sum x_j n_j with n_j in H^0(L). Smoothness means the four sections have no common zero; their Gauss map to P(U) is finite and surjective as in L026. Put W=H^1(X,O_X), identified with H^1(Y,O_Y) by Lefschetz. Normalize a basis y_j of W by taking the normal-sequence connecting images of n_j (absorbing the nonzero common polarization factor k). Then

    H^1(Y,L) = Lambda^2 W,
    [n_j] cup w = y_j wedge w

under the normal-line restriction connecting isomorphism, up to one fixed sign, absorbed in the identification. This follows from 0->O_X->O_X(S)->i_*L->0, ample vanishing and cup naturality (L016/L028). Under this identification ell_1 and ell_2 are nonzero multiples of y_1 wedge y_2 and y_3 wedge y_4. Rescaling symbols permits the two normalized basis classes. For any nonzero symbol in their span, ell is nonzero.

Use Kodaira and Serre duality on the threefold: H^1(L^-d)=H^2(L^-d)=0 for d>=1. From the conormal sequence H^1(K)=U tensor W, and H^1(K L^-1)=0 by the twisted sequence. Also H^0(K L^-1)=0. These identifications are on the compact Y; no inference from vanishing on an open set.

## 2. L039 — Detect the cotangent defect through invariant generators

The sequence twisted by L gives

    0 -> O_Y -> U tensor L -> K tensor L -> 0.

Consequently the kernel of U tensor H^1(L) -> H^1(K tensor L) is precisely the image of W under

    w -> sum_j x_j tensor (y_j wedge w).             (N)

This image contains no nonzero pure tensor x tensor eta. Indeed choose a basis with x=x_1, changing the y basis contragrediently to maintain the normal pairing; a pure tensor in the image would imply y_j wedge w=0 for j=2,3,4, hence w=0. Equivalently the map U^* -> Lambda^2 W represented by (N) has rank three when w != 0, and a nonzero pure tensor has rank one.

Naturality of the Atiyah class for p:U tensor O_Y->K gives At(K) p=0 in Ext^1(U tensor O_Y,K tensor Omega_Y^1). If the contracted trace-free class of K vanished along v, then At(K) contracted would be (ell/3) Id_K, since det K=L. Precomposition with every nonzero invariant generator x would force the nonzero pure tensor x tensor ell to vanish in H^1(K L), contrary to (N). Thus K fails even a single nonzero projective Hamiltonian contraction, and so does T_Y by duality. This is a defect of the actual bundle, not a Chern-trace test. The same obstruction persists under a line twist. More generally a nontrivial irreducible representation of SL_3 on a functorially associated bundle from K cannot cure this trace-free defect: the differential on sl_3 is injective by simplicity, and its adjoint-equivariant left inverse is supplied by the nondegenerate trace pairing (the trace form of a nontrivial finite-dimensional representation is a nonzero multiple of the Killing form). This last assertion concerns actual algebraic representations of GL_3 restricting nontrivially to SL_3; determinant-only representations are excluded. The naturality of associated-bundle Atiyah classes follows by differentiating their transition representations.

### A distinct-constituent extension test

Take any actual extension 0->K->V->O_Y->0, with e in H^1(K)=U tensor W. Such extensions are locally free and nontrivial examples exist (dimension 16). The trace normalization of L030 is ell/4 on both terms. A partial operator would supply b:K->L with

    h_K+e b=0,  h_O-b e=0,  h_K=v contraction At(K)-(ell/4) Id_K.

Precompose the first equation by p. Every possible b is obtained from a constant skew matrix A: the normal sequence twisted by L is 0->T_Y L->U^* tensor L->L²->0, and the exact Koszul complex of the nowhere-zero n gives 0->L^-2->(L^-1)^4->O_Y^6->T_Y L->0. Negative H^1,H^2 vanish, so H^0(T_Y L)=Lambda² U^*, with b p_j=sum_l A_jl n_l. Set z_j=sum_l A_jl y_l, write e=sum_i x_i tensor u_i. By (N), the equation on the jth invariant generator requires w_j in W satisfying, for every i,j,

    z_j wedge u_i - delta_ij eta = y_i wedge w_j,     (Q)

where eta=ell/4, nonzero. A common sign in the cup identification can instead be absorbed in u_i and w_j. The normal y basis transforms dually to x under changes of coordinates, so A transforms by congruence as an alternating form on U.

If A has rank zero or two, choose a nonzero constant vector in its kernel; precomposing by this vector kills e b but forces the nonzero pure tensor x tensor eta to vanish, already excluded by (N). If A has rank four, use the alternating-form normal basis with z_1=y_2,z_2=-y_1,z_3=y_4,z_4=-y_3. For fixed i, use the off-diagonal equations in (Q) and wedge with y_i. The two choices of j from the other pair have z_j independent modulo y_i, so u_i belongs to both span(y_i,z_j), hence u_i=lambda_i y_i. For fixed j the two other-pair indices i give w_j+lambda_i z_j in span(y_i). Since z_j is independent of those two y_i, the lambdas on that pair agree and w_j=-lambda_i z_j. The diagonal equation then forces eta to be a multiple of y_j wedge z_j. For j=1 and j=3 these exterior lines are independent, so eta=0, contradiction. Thus every extension in this genuine rank-four family fails every nonzero contracted symbol. The proof does not even require the second diagonal equation or upper residual. No full mixed Ext rank claim. Its discriminant is 5 c1(L)^2 by additivity, also not the required character.

## 3. L040 — Cotangent–tangent coupling and the full reverse-map space

Let P=K tensor A, Q=T_Y tensor B for nonzero constant multiplicity spaces A,B (we use these letters only here as vector spaces). A common line twist of both objects is harmless. For any actual extension 0->P->V->Q->0, the reverse maps for L030 lie in

    Hom(P,Q tensor L) = Hom(K,Lambda² K) tensor Hom(A,B),

using T_Y tensor K_Y = Omega_Y². We calculate this space and the L033 cup condition exactly. Actual nonsplit extensions exist: H^1(K tensor K) contains (H^1(K))^4 since H^1(K L^-1)=0 in the tensored conormal sequence, hence dimension at least 64. For arbitrary multiplicity the Ext group is that group tensored with Hom(B,A). No stability or special extension choices are required.

The exterior conormal sequence is

    0 -> K tensor L^-1 -> Lambda² U tensor O_Y -> Lambda² K -> 0.

The map on the left sends a local element to n wedge its lift. Since H^0 and H^1(K L^-1) vanish, H^0(Lambda² K)=Lambda² U. Any global morphism K->Lambda² K precomposed with p is therefore a constant map F:U->Lambda² U. It descends iff F(x) belongs to x wedge U for every line C x in the Gauss image, hence for all x by surjectivity. This forces F(x)=a wedge x for a fixed a in U. To see it, write F(x_j)=a_j wedge x_j; applying the condition to x_i+x_j says the coefficients of a_i,a_j outside positions i,j agree. These common coefficients define a, and F(x_j)=a wedge x_j. Conversely wedge multiplication by the global section p(a) defines such a map. The parameter a is unique (if a wedge x=0 for every x then a=0); p^2 on global constant exterior sections is injective. Thus all reverse maps are wedge multiplication by invariant one-forms, with arbitrary constant coefficient matrices on multiplicities. In particular there are many actual nonzero reverse maps before testing compatibility.

Twist the exterior sequence by L. The kernel of Lambda² U tensor H^1(L)->H^1(Lambda² K tensor L) is precisely the image of H^1(K)=U tensor W under the map

    F0(u)=sum_i (x_i wedge -) tensor (y_i wedge -) applied to u.   (E)

This follows by naturality from the exterior conormal injection and (N); if u=sum_q u_q tensor y_q the coefficient of y_p wedge y_q is x_p wedge u_q - x_q wedge u_p. No assumption of surjectivity onto H^1(Lambda² K L) is needed.

For a proposed pair of reverse maps, apply the L033 equation ell_1 b_2=ell_2 b_1 in H^1(Hom(P,Q) L²), precompose with p and take each multiplicity matrix coefficient. We obtain, for a_1,a_2 in U and every j,

    (a_2 wedge x_j) tensor (y_1 wedge y_2)
      - (a_1 wedge x_j) tensor (y_3 wedge y_4)
      = F0(u^(j))                                             (C)

for some u^(j) in U tensor W. The ell scaling is absorbed in the a parameters. This is a cohomological necessity; no partial operators assumed to preserve the extension.

**Exterior rigidity lemma.** If F0(u) has zero coefficients on all mixed antiholomorphic pairs (one index in each block), then u_q=lambda_q x_q. Indeed the mixed coefficient equations x_p wedge u_q=x_q wedge u_p imply, after wedging with x_p, that u_p is in span(x_p,x_q) for both q in the complementary block. Their intersection is C x_p. Substitute to get lambda_p+lambda_q=0 for every mixed pair. Thus lambda_1=lambda_2=t, lambda_3=lambda_4=-t and

    F0(u)=2t[(x_1 wedge x_2) tensor (y_1 wedge y_2)
              -(x_3 wedge x_4) tensor (y_3 wedge y_4)].

Apply to (C). For j in the second block, a_2 wedge x_j cannot be a nonzero multiple of x_1 wedge x_2, so t_j=0. For j in the first block a_1 wedge x_j cannot be a nonzero multiple of x_3 wedge x_4, again t_j=0. Therefore a_1 wedge x_j=a_2 wedge x_j=0 for every j, hence a_1=a_2=0.

The argument holds entrywise for arbitrary A,B. Thus the L033 compatibility kernel for the two reverse maps is zero in this family. If simultaneous partial operators existed, both b_i would be zero, and L030 would force h_(P,i)=0; projecting to any K summand and subtracting its own trace would imply v_i contraction At_0(K)=0, contradicted by L039. This is an exclusion for every outer extension and arbitrary constant multiplicities, independent of upper residuals. For a=dim A,b=dim B the total discriminant is [(a-b)^2+3(a+b)^2] c1(L)^2, a pure normal square, not the target with independent H³ component. It would be unjustified to infer exclusion of arbitrary higher-rank graded objects or arbitrary filtrations from these specific cotangent results.

## 4. Interpretation and next executable step

The distinct cotangent and tangent constituents genuinely escape the scalar sl2 tower ansatz. Their endomorphism-valued defects are nonzero and their reverse morphisms are geometric wedge operations. Yet their invariant ambient generators force a different rigidity: the normal connecting map is an exterior-algebra diagonal map, and the two independent cup classes cannot be coupled by wedge multiplication. This is stronger than trying one extension, but not a positive two-operator construction. The exact non-scalar controls here have wrong character; no further multiplicity adjustment to this excluded family is warranted.

A next mechanism should not be generated solely by the ambient conormal sequence or Gauss hyperplane ring. Seek graded constituents with actual non-ambient sections/cohomology, for example modifications with interacting intrinsic subvarieties, or a different support or derived construction that produces a coherent sheaf and has computable full characteristic action. For the smooth-divisor route the next finite test is to compute the reverse-map cup kernel for such a candidate and verify both L030 diagonal and upper equations; retain the exact target Chern character, L021 and Route G3/G6. A nonzero kernel is only necessary. Do not mistake these exclusions for a universal obstruction or the Hodge theorem.

Trust quartet: internal continuum proof L039/L040 (subject to role-scoped adjudication); exact finite exterior fixtures separately; actual simultaneous target, full characteristic classes, all-orders and family coverage open; classical conormal/Koszul exactness, Kodaira, Lefschetz and Atiyah naturality imported. For the Atiyah obstruction interpretation see https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/atiyah-class-on-algebraic-stacks/92C44757D4DCF43E4B6F368DDC5179EC (source search inspected 2026-12-06); the necessary finite-dimensional and geometric deductions above are proved here. No independent certification or novelty claim.
