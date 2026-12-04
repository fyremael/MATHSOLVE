# HC-R021-L026/L027 — Presentation-independent Hamiltonian residue criterion

**State:** internal Solve research, subject to exact-head role-scoped adjudication. Not MATHCERT-certified.
**Parent:** 178a5ed6563b04157c914e0a2acab53c80f06c56. Date: 2026-12-04.
**Scope:** smooth reduced divisor support; locally free F with the exact secant character. No assumptions of stability, simplicity, a Serre presentation, a monad, or reduced Gauss degeneracy schemes.

## 1. Object, obstruction, and design change

Retain L006/L007, L015/L016, L021, L023 and L025. Instead of constructing a bundle with the numerical character and subsequently testing partial connections, identify the precise intrinsic cohomological data that simultaneous projective Hamiltonian partial connections demand. This is a necessary test for all smooth-divisor representatives, not an existence theorem. Let X be the source RM abelian fourfold, Y a smooth connected ample divisor of class S=kD, i:Y→X, L=O_Y(Y)=K_Y after fixing invariant volume, and E=i_*F with F locally free of rank r and ch(E)=N(D-qH³/6), k=N/r>0, q>0. Let A=End_0(F), the trace-free endomorphism bundle (the symbol A here is not the sum of small divisors in L020). Write a=At_0(F) in H¹(Omega_Y¹ tensor A), the trace-free Atiyah class normalized consistently with Chern classes. In particular tr(a²)/2=ch₂(F)-c₁(F)²/(2r)=-Delta(F)/(2r).

The two invariant RM plane bivectors pi_i give Hamiltonian maps v_i:L^-1→T_Y. If both mixed characteristic classes vanish, L016 gives a partial operator on End(F) for each v_i. By naturality At(End F)=ad(At(F)). The fiberwise adjoint map End_0 F→End(End F) admits an equivariant left inverse (the trace pairing on the adjoint image is nondegenerate in characteristic zero: Tr(ad A ad B)=2r tr(AB) for traceless matrices). Therefore v_i contraction a=0 in H¹(A tensor L) for both i. Rank one already excluded by L015; assume r>=2. No square root of L or determinant trivialization is required for this projective statement.

## 2. L026 — Two separate residue requirements

Write the ambient invariant cotangent space as P_1^*⊕P_2^* and the conormal morphism L^-1→O_Y^4 as the pair of two-component normal sections n_1,n_2 in P_i^* tensor L. Define C_i as the scheme cut out by the two entries of n_i. These are the zeros of v_i, since the block bivector is nondegenerate on its two-plane. The Gauss map Y→P³, defined by all four normal sections, is a morphism because Y is smooth. Its pullback of O(1) is ample L, so it is finite (a positive-dimensional projective fiber would contain a curve with L of degree zero); since dim Y=3, its image is all P³. The inverse images of the two complementary projective lines are disjoint nonempty schemes of pure codimension two. In the regular local rings of Y the two defining sections are a regular sequence, hence their Koszul sequences are exact, even if C_i is singular or nonreduced. In particular their classes are c₁(L)². No reducedness or generic Hessian condition is used.

Contraction with v_i is the composite
    Omega_Y¹ --p_i→ I_(C_i) L → L.
The conormal exact sequence and the two-entry Koszul resolution give exact sequences
    0 → L^-1 --n_i→ P_i^* tensor O_Y → I_(C_i) L → 0,
    0 → P_(3-i)^* tensor O_Y → Omega_Y¹ --p_i→ I_(C_i) L → 0.
For the second, represent a cotangent element by its two ambient blocks modulo (n_1,n_2)L^-1. The first block in the kernel is a multiple of n_i by Koszul exactness; subtract the diagonal conormal to obtain a representative entirely in the complementary block. That representative is unique since n_i is injective as a sheaf map. This proves exactness everywhere, not only on the regular distribution locus.

Put a_i=(p_i)_*(a) in H¹(I_(C_i) L tensor A). We claim a_i is nonzero for EACH i for any F of the required character, even before testing mixed vanishing. If a_i=0, exactness would give a lift of a to H¹(P_(3-i)^* tensor A). Its trace square then has a representative in the image of wedge² P_(3-i)^* tensor H²(O_Y) in H²(Omega_Y²). Cup product with i^*D_(3-i) vanishes identically because all three holomorphic factors belong to the same two-dimensional block. Here D=D_1+D_2 in the normalized real diagonal basis; H=a_H D_1+b_H D_2, a_H b_H=1, a_H,b_H>0. The names a_H,b_H are weights, not Atiyah classes. Thus the pairing of Delta(F) with i^*D_(3-i) would be zero. But L015 gives
    i_* Delta = (r²/12) S³ + (rNq/3) H³.
With D principal, integral_X D_1²D_2²=4, integral_X D³ D_j=12. The two pairings are exactly
    integral_Y Delta i^*D_2 = r² k³ + 4rNq a_H,
    integral_Y Delta i^*D_1 = r² k³ + 4rNq b_H.
Both are strictly positive. Contradiction. Cup products are taken in coherent Hodge cohomology on the compact projective Y; no inference from Dolbeault vanishing on an open noncompact space to topological localization is involved.

Now tensor 0→I_(C_i)L→L→L|C_i→0 by A. Its connecting map identifies
    R_i = coker[H⁰(Y,A tensor L)→H⁰(C_i,(A tensor L)|C_i)]
with the kernel of H¹(I_(C_i)L tensor A)→H¹(A tensor L), via an injective map d_i. Therefore if mixed direction k_(6+i) vanishes, a_i=d_i(rho_i) for a unique rho_i∈R_i, and rho_i≠0. In particular if either restriction map is surjective, the corresponding mixed class is nonzero and rank(ob_E)>=21. Surjectivity of both does NOT alone prove independence of the two mixed Ext classes. For a fixed bundle, the exact criterion for the contracted trace-free Atiyah class to vanish in direction i is that a_i belongs to d_i(R_i). That is necessary but not sufficient for vanishing of the full mixed characteristic class.

Interpretation as an actual residue: when a partial lift exists, choose local ordinary holomorphic connections on F and subtract their v_i directional operators from the local T_s in L016. Project to trace-free endomorphisms. The resulting local sections of A tensor L have differences equal, up to sign convention, to the contractions of the trace-free Atiyah transition cocycle. These differences vanish on C_i; hence restriction gives a global section of (A tensor L)|C_i. Scalar ambiguity in changing s disappears on taking trace-free part. Its connecting class is a_i, up to common sign. Changing the partial operator by a global trace-free zero-order correction changes this section by a global restriction, exactly the quotient R_i. Equivalently this construction follows directly from a local null-cochain for v_i contraction a. The residue is a twisted endomorphism, not a scalar or an ordinary endomorphism independent of L. Nonzero rho_i means it cannot be removed by such a global correction. The word residue denotes this precise quotient class; it is not a Baum–Bott numerical residue or a topological localization formula.

## 3. L027 — Exact coupled compatibility and a quick rigidity exclusion

Let J=I_(C_1)L⊕I_(C_2)L. Combining the two Koszul resolutions and dividing the diagonal conormal gives
    0 → L^-1 → Omega_Y¹ → J → 0.
The left map sends a local element z to the class of (n_1 z,0) (equivalently (0,-n_2 z)). The first map is injective, and the kernel of the last map consists of the difference of the two normal multiples modulo the diagonal. Thus the connecting morphism after tensoring A and taking H¹(J tensor A)→H²(A tensor L^-1) is the difference δ_1−δ_2, where δ_i is the connecting morphism of the individual two-entry Koszul sequence tensor A. This follows by naturality under the quotient of the direct sum of resolutions; the induced map on their two kernels is (z_1,z_2)↦z_1−z_2. Consequently necessary residue pairs obey
    δ_1 d_1(rho_1) = δ_2 d_2(rho_2) in H²(A tensor L^-1).

In fact the following is an exact computation of the vector space of possible simultaneous trace-free Atiyah classes, for a fixed coefficient bundle A. Let K be the kernel of the two contractions H¹(Omega_Y¹ tensor A)→H¹(A tensor L)^2. Then
    K / image[H¹(A tensor L^-1)→H¹(Omega_Y¹ tensor A)]
      ≅ ker[(rho_1,rho_2)↦δ_1 d_1(rho_1)-δ_2 d_2(rho_2)] on R_1⊕R_2.
Proof: the image of H¹(Omega tensor A) in H¹(J tensor A) is the kernel of the combined connecting map; the additional two contraction conditions say that its components lie in the injective images of d_i; its kernel is precisely the image of H¹(A tensor L^-1). This proves both surjectivity and injectivity of the indicated quotient isomorphism. It is an exact linear description for the fixed A, not a construction of F realizing an arbitrary compatible pair. For the secant character each component must be nonzero by L026. An actual candidate must have its own Atiyah class in this subspace and must then pass the remaining global mixed Ext obstruction.

A sufficient exclusion test, independent of how F is presented, follows from the individual Koszul sequences:
    dim H¹(I_(C_i)L tensor A) <= 2 h¹(A) + h²(A tensor L^-1)
                              = 2 h¹(A) + h¹(A tensor L²).
The equality is Serre duality on Y with K_Y=L and the self-dual trace pairing of A. In particular the required character is incompatible with BOTH h¹(A)=0 and h¹(A tensor L²)=0, even before testing partial connections. More generally computing restriction maps of A tensor L to C_i suffices to reject either mixed direction when the corresponding R_i=0. If the kernel in the coupled equation contains no pair with both components nonzero, simultaneous partial connections are impossible. This is stronger than checking the two scalar discriminant contractions of L016; those contractions cannot detect these actual trace-free residue quotients.

## 4. A control construction and its limitation

The finite Gauss map provides a natural alternative source of intrinsic bundles: pull back a vector bundle from P³. Such bundles have Chern classes polynomial in c₁(L), since H*(P³,Q) is generated by the hyperplane class. Any bundle obtained by successive extensions of these pullbacks also has this property by additivity of the Chern character. Tensoring with a line bundle whose first Chern class is proportional to S does not change it. Their pushed-forward discriminants are multiples of S³, and cannot equal the required L015 class, because H³ is independent of D³ and q>0. This excludes the Gauss-only construction mechanism regardless of whether a chosen bundle carries partial connections. It does not exclude pullbacks combined with other nonproportional twists or intrinsically different modifications. Nor does it assert arbitrary residues are supported on the curves in singular cohomology.

## 5. Design interface and claim boundary

The next construction should supply a bundle with nontrivial R_1,R_2 and a compatible pair of nonzero residues under the length-two boundary maps, then identify its actual Atiyah class and both full mixed characteristic classes. This targets an intrinsic cohomological coupling rather than replacing one split presentation with another. Natural candidates include nonsplit complexes with terms designed to have nonextendable trace-free sections along the two Gauss degeneracy schemes. Mere residue-space compatibility does not prove such a bundle exists. A useful quick test is to reject any construction for which the restriction maps are surjective, or whose discriminant is confined to the Gauss hyperplane ring. Preserve L021 and distinct Route G3/G6. No rank-20 representative, all-orders transport, or Hodge case is claimed.

**Trust quartet:** proved internally subject to review: exact residue quotients and separate nonzero requirements, coupled linear compatibility, rigidity and Gauss-only exclusion. Checked: exact exterior algebra and positivity fixture. Open: actual bundle realizing compatible nonzero residue pair and all eight characteristic relations; all-orders, G6 and target. External verification: inherited classical Atiyah/naturality, Kodaira/Serre, Lefschetz and Koszul facts; independent evidence reserved for certification. Compare Abate–Bracci–Suwa–Tovena, Localization of Atiyah classes, Rev. Mat. Iberoam. 29 (2013) 547–578, DOI 10.4171/RMI/730, https://ems.press/journals/rmi/articles/11948 (abstract inspected); this work uses compact coherent-cohomology exact sequences and does not invoke their localization theorem. No priority claim.
