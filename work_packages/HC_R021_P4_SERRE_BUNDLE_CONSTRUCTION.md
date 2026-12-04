# HC-R021-P4 — A rank-two Serre bundle with six vanishing obstruction directions

| Result status | Constructive internal Solve result, pending exact-head logical adjudication |
| --- | --- |
| Conditional on | Source RM genus-four datum, L006/L007 characteristic identities, classical Hartshorne–Serre and deformation theory |
| Strongest supported claim | A smooth-divisor rank-two vector bundle with target Chern character on a squareclass-preserving auxiliary ray; six ordinary complex-deformation directions vanish. It is indecomposable. |
| Not claimed | Simplicity, mixed annihilator, rank 20, equivalence of marked period components for different q, all-orders transport, new Hodge case |
| Support route | Continuum proof of the stated local construction; exact finite verification of arithmetic fixture separately |
| Foundation | Classical complex projective algebraic geometry, characteristic zero, rational cohomology; algebraic cycles and actual vector bundles; inherited HC-R021 profile |
| Certification | Internal Solve only; not MATHCERT-certified |
| First executable step | Compute the two mixed characteristic classes on this specific Serre extension and determine simplicity and the marked source-component bridge |

**Parent:** `943a96825058af1c9292f23ad28a22e439a0a1b9`  
**Date:** 2026-12-04  
**Spine:** HC-R021-P4-A3, dependencies L006/L007/L014–L017.

## 1. The object and why this construction matters

We need an actual sheaf, not only a cohomology class, to transport a nonzero Weil component. The previous gluing construction attached a separate correction curve to a divisor; its exposed one-dimensional support created a finite-rank trace obstruction (L014). Hiding the curve in a rank-one ideal sheaf on a smooth divisor did not help (L015): the mixed relations force local freeness. L016 found precisely two surviving discriminant directions, and L017 specified the necessary rank-two Chern classes. Here we encode the correction in the zero locus of a section of an everywhere locally free bundle. The curve is not a separate support component of the pushed-forward sheaf.

A complete intersection of two divisors on a smooth threefold has determinant of normal bundle equal to the tensor product of the two defining line bundles. If several such curves are disjoint and every pair of line bundles has the same product L, their union is still a codimension-two local complete intersection with determinant normal bundle L restricted to the union. Hartshorne–Serre then supplies a single rank-two bundle with this union as the zero scheme of one section. This is the geometric mechanism that allows Chern classes to add without taking a direct sum of line bundles.

## 2. Restricted claim L018

Let X be the source genus-four abelian variety with real multiplication, principally polarized by Theta, with nontrivial norm-one integral automorphism g from the quadratic field. Set D=g*Theta and H=(g^-1)*Theta; use the same letters for divisor classes and fix corresponding line bundles. For any positive integer q0 there are a positive integer ell, q=(6ell)^2 q0 and an even positive integer k, and a smooth connected divisor i:Y→X of class S=kD, together with an indecomposable rank-two vector bundle F on Y such that

    det(F)=O_Y(Y)=L,
    i_* c2(F)=S^3/3 + kq H^3/3,
    ch(i_*F)=2k [D - q H^3/6].

The six L007 directions in H^1(T_X) vanish under the actual characteristic map of E=i_*F. Consequently

    20 <= rank(ob_E) <= 22.

The two mixed directions k7,k8 remain to be calculated; rank 20 is equivalent to both vanishing. This proves existence at the stated auxiliary q, not at an arbitrarily prescribed exact q0. The fields F(sqrt(-q)) and F(sqrt(-q0)) coincide, but equality of abstract fields does not identify the polarized marked period components. Any use for a fixed target component must establish that bridge separately. The family in Markman Lemma 11.2.8 uses the first companion secant class at the SAME q.

## 3. Exact arithmetic of the curve class

In L006's D-normalized coordinates write D=D1+D2, H=aD1+bD2 where each D_i is a two-dimensional block, D_i^3=0, ab=1, and a,b are the two positive weights lambda^-4, lambda^4. Put t=Tr(f), T=a+b=t^4-4t^2+2>=47 by L012. In H^6(X,Q),

    D^2 H = (T D^3 + H^3)/3,
    D H^2 = (D^3 + T H^3)/3.

Indeed the coefficients of D1^2 D2 and D1 D2^2 in D^3 are (3,3), in H^3 are (3a,3b), in D^2 H are (2a+b,a+2b), and in D H^2 are (a^2+2,b^2+2). This proves both identities using ab=1. No claim about equality of Chow cycles is needed.

Use one curve cut on Y by line classes A=6H and B=kD-6H, with A+B=S. Its pushed-forward class is

    S A B = k[(2kT-12)D^3 + (2k-12T)H^3].

Use additional curves cut by pairs jD,(k-j)D, with j=5,6,7, in multiplicities n5,n6,n7. Each adds k j(k-j) D^3. We seek

    q=6(k-6T),
    sum_j n_j j(k-j)=k^2/3 - 2kT + 12.

Here is an explicit general solution. Set h=12T-24 (an even positive integer). Choose n7>=ceil(h/7) with 7n7 congruent to h modulo 5; set n5=(7n7-h)/5. Both nonnegative. Increasing n7 by 5 increases n5 by 7 and increases 5n5+7n7 by 70. Because h is even, 5n5+7n7 is even. Choose ell large and set

    s=2+2q0 ell^2.

Among the first three possible choices of the pair (n5,n7) obtained by the increment (7,5), one has 5n5+7n7 congruent to s modulo 6: the even residues cycle by 70 congruent to 4. Choose ell large enough that n6=(s-5n5-7n7)/6>=1 for all three choices. Finally let

    k=3(s+2T-2)=6(T+q0 ell^2),
    q=6(k-6T)=36 q0 ell^2.

Then k is a multiple of six and k>6T; sum_j j n_j=s. Moreover

    sum_j j^2 n_j = 6s - 5n5 + 7n7
                  = 6s + h = 2k-12.

Hence sum_j j(k-j)n_j = k s-(2k-12)=k^2/3-2kT+12. All coefficients are positive where required, and the pushed-forward total curve class is exactly

    [i(Z)]= (k^3/3) D^3 + (kq/3) H^3.

A finite witness for the arithmetic is t=3, T=47, q0=1, ell=20, k=2682, q=14400, n5=4, n6=37, n7=80. There are 122 complete-intersection pieces including the asymmetric one. This is a numerical fixture, not an assertion that an arbitrary t=3 Jacobian has been explicitly supplied or that the construction is computationally cheap. The general proof above, not the finite fixture, establishes the integer identities.

## 4. Actual geometric existence

The line bundles kD, jD, (k-j)D for j=5,6,7 are very ample (powers at least three of an ample line bundle on an abelian variety). The line bundle 6H is very ample; kD-6H=6[(k/6)D-H] is very ample because k/6=T+q0 ell^2>max(a,b), so the bracketed integral class is ample by its positive Hermitian form. Choose Y smooth in |kD| by Bertini, connected by the usual ample divisor connectedness theorem.

For each required pair A,B choose general members of the restricted basepoint-free linear systems on Y. Their intersection is a smooth nonempty curve (regular sequence of two sections, positivity of intersection with an ample class). These curves can be chosen pairwise disjoint: the first divisor of a new pair meets each previously chosen curve in a finite scheme and contains no component; the second can avoid that finite set while remaining a general smooth transverse section. The finitely many nonempty open conditions can be met over C. Thus Z is the disjoint union of the required complete intersections, a nonempty codimension-two lci subscheme. Each pair uses actual line bundles with product O_Y(Y)=L, not only cohomological classes. The determinant normal identification det N_(Z/Y)=L|Z follows on each component and glues over the disjoint union. Adjunction gives omega_Z=L^2|Z since K_Y=L.

By Serre duality and Kodaira vanishing,

    H^1(Y,L^-1)=H^2(Y,L^-1)=0

(the dual groups H^2(Y,L^2) and H^1(Y,L^2) vanish). The local-to-global Ext exact sequence for I_Z L gives

    Ext^1_Y(I_Z L,O_Y) ≅ H^0(Z,det N_(Z/Y) tensor L^-1).

The chosen trivializations give an everywhere generating unit on Z. The corresponding extension

    0 → O_Y → F → I_Z L → 0

is locally free of rank two by Hartshorne–Serre. Locally the assertion is the Koszul extension of a regular sequence; a unit multiple of the generator gives a free middle term. Its section has zero scheme Z, det F=L and c2(F)=[Z]. The extension does not split as this exact sequence: I_Z L is not locally free along Z. GRR with c1(F)=S|Y and the above c2 gives ch1(E)=2S, ch2(E)=0, ch3(E)=S^3/3-i_*c2(F)=-kq H^3/3 and ch4(E)=0 (rank-two GRR cancellation from L017), and rank(E)=0. Thus ch(E)=2k beta'. The support is only Y. The construction meets the L017 numerical requirements by an actual bundle.

## 5. L019 — Six actual first-order lifts

Each of the six block-symmetric directions xi in H^1(T_X) of L007 annihilates D and H separately under contraction (both have scalar weights on each block). Therefore both D and H line bundles extend to the first-order commutative deformation X_R with Kodaira–Spencer class xi, R=C[epsilon]/(epsilon^2): the line bundle obstruction is xi cup c1, in H^2(O_X). Choose lifts of those two line bundles and define all the other lifted line bundles by their same tensor powers and inverses, so the product identities A_R B_R=O_(X_R)(Y_R) hold exactly. The chosen sections of all defining ample line bundles on X lift since H^1(X,M)=0 for each such ample M by Kodaira on X. We choose the construction in section 4 using sections from X, restricted to Y.

The lifted sections define a relative smooth divisor Y_R and relative lci curves Z_R (regular-sequence/flatness criterion over the square-zero base, smooth special fibers; disjointness is unchanged on the underlying space). Their determinant normal trivializations lift from the defining pairs. Kodaira/Serre vanishing on the special fiber and the square-zero filtration imply H^1(Y_R,L_R^-1)=H^2(Y_R,L_R^-1)=0. Apply the same local Koszul calculation and local-to-global Ext sequence over R: the lifted orientation determines a locally free rank-two extension F_R, reducing to the original oriented extension F by the uniqueness from H^1(Y,L^-1)=0. In particular the chosen F, not merely some other bundle with its Chern character, extends. Its pushforward E_R is flat over R. Thus ob_E(xi)=0 by the ordinary first-order characteristic obstruction theorem.

All six relations vanish on this actual E. L006/L007 give rank at least 20 and the six independent kernel directions give rank at most 22. This is not inferred merely from the cohomological invariance of ch(E). A useful exact residual formulation is the two classes ob_E(k7), ob_E(k8); rank(ob_E)=20+rank(ob_E restricted to their span), where the latter rank is 0,1,2. The construction tests actual ordinary deformation directions, not the mixed noncommutative directions.

## 6. The bundle is indecomposable

A nonsplit extension is not automatically an indecomposable bundle. We prove the latter separately. If F=A' direct_sum B' for line bundles on Y, each pushforward summand inherits the six vanishing ordinary directions by naturality of the characteristic action. The semiregularity compatibility implies their Chern characters are annihilated. Weak Lefschetz and hard Lefschetz applied to ch2(i_*A')=S(a'-S/2) imply that the six directions kill a', the unique lift of c1(A') to H^2(X,Q). By the block matrix argument of L017, a' has scalar weights on the two RM blocks. The same holds for b'. Pic(X)→Pic(Y) is an isomorphism by the integral Lefschetz/exponential-sequence theorem for a smooth ample divisor of dimension three; thus the line bundles themselves extend to X.

For any rational divisor class with scalar weights on the two RM blocks, if one weight is zero and the other nonzero, its associated rational endomorphism (using the principal polarization D) has a rational nonzero kernel exactly the zero-weight block. This would give a positive-dimensional abelian subvariety with tangent inside one RM eigenspace, impossible by the irrational-period-lattice argument of L013/L014. Thus a nonzero such class is nondegenerate. A nondegenerate line bundle on X has cohomology only in its index, the number of negative eigenvalues of its Hermitian form (Mumford index theorem). Here the index is even since each weight has multiplicity two.

If A' has a nonzero effective divisor of zeros, its ambient lift M cannot have numerically trivial class. If M were not ample, H^0(X,M)=0 by the index theorem, and H^1(X,M(-Y))=0 since the class of M(-Y) is block scalar, nonzero (otherwise M ample), and nondegenerate with even index. The restriction exact sequence would give H^0(Y,A')=0, a contradiction. Thus A' is ample. The same applies to B'. The section defining Z has two components in this hypothetical splitting, and each must define a nonempty effective divisor: an identically zero component would give an empty or divisorial zero locus, and a nowhere zero component would give the empty zero locus. Both are therefore ample.

The complete intersection of these two ample effective divisors on Y with regular-sequence zero scheme Z would be connected. Indeed its Koszul sequence and Kodaira/Serre vanishing give H^1(I_Z)=0 since H^1(A'^-1 direct_sum B'^-1)=H^2(L^-1)=0, and then H^0(O_Z)=C. But Z was constructed with at least two disjoint nonempty curves. Contradiction. This proves indecomposability, not simplicity; nilpotent non-scalar endomorphisms are still a possible issue.

## 7. Exact mixed-obstruction test and debt

For a locally free F on the smooth divisor, sheaf Ext_X^j(i_*F,i_*F) is i_*End(F) for j=0, i_*(End(F) tensor L) for j=1, and zero for j>=2, by the local length-one Cartier resolution. Thus the local-to-global spectral sequence gives a filtration of Ext^2 with possible pieces from H^2(End F) modulo d2 from H^0(End F tensor L), and ker(d2:H^1(End F tensor L)→H^3(End F)). The local trace obstruction on exposed curves no longer applies. In L016 the contracted projective Atiyah classes in H^1(End(End F) tensor L) are necessary consequences of mixed vanishing; their discriminant traces satisfy the numerical identities, not necessarily the actual class vanishing.

The next test is to calculate the mixed characteristic classes using the Cech–Koszul presentation of the specific oriented Serre extension (local multiplication lift, overlap intertwiners and scalar triple-overlap cocycle), tracking both filtration pieces; a nonzero image of either generator excludes the object, while two zero classes close the first-order condition. No claim of that calculation being complete. Use det F=L and its square root L^(1/2) (k even) to normalize F; then the scalar transformation T_(us)=uT_s+v_s(u)/2 from L016 cancels in F tensor L^-1/2, yielding a necessary global partial operator along each v_i on that normalized bundle. This is an additional concrete test, not a sufficient global lift. In particular a numerical discriminant check is not an object-level test.

| Debt | Classification | Discharge |
| --- | --- | --- |
| HC-R021-A3-MIX | MISSING_LEMMA | Compute both mixed Ext classes for the constructed F; rank 0 of their restriction is the success criterion |
| HC-R021-A3-SIMPLE | MISSING_LEMMA | Determine End(E)=C or specify a substitute preserving the relevant deformation theorem |
| HC-R021-A3-CM-MARK | SEMANTIC_CORRESPONDENCE | For fixed source q0, identify the marked polarized component for q=(6ell)^2q0, or construct on exact q0; abstract field equality is insufficient |
| HC-R021-A2 | UNPROVED_BRIDGE | All-orders obstruction-image stability after positive first-order test |
| HC-R021-G3/G6 | UNPROVED_BRIDGE | Independent equivariant mechanism and explicit family coverage |

**Trust quartet.** Proved internally subject to review: L018 construction and L019 ordinary lifts/indecomposability with the stated scope. Checked: exact finite arithmetic at 98 trace values and seven squareclasses (686 cases). Open: both mixed obstructions, simplicity, fixed-component bridge, all-orders transport, target conjecture. External verification: imported Hartshorne–Serre, index theorem, deformation-obstruction and source identities; independent evidence for MATHCERT/external promotion. No novelty or priority claim. No new Hodge case.

**Source identity:** Markman arXiv:2509.23079v1 (historical lock), v2 (2026-11-16), Question 11.2.2, Example 11.2.7 and Lemma 11.2.8 (reinspected v2 HTML at https://arxiv.org/html/2509.23079v2). The lemma uses any object with the indicated Chern character, with matching companion at q; it does not supply semiregularity. E. Arrondo, A home-made Hartshorne–Serre correspondence (Rev. Mat. Complut. 20 (2007), 423–443); standard local Koszul proof used here. Mumford index theorem, Lefschetz and GRR are imported classical inputs. L016/L017 protected at 8bd9f665da8176337593ebc5ffc75be2aa048cab.

**First executable step:** on the chosen oriented disjoint CI construction derive the actual overlap obstruction for each mixed generator and compute its two local-to-global filtration components, with exact source/cocycle conventions. A successful vanishing calculation must identify the object and compatible correction cochains, not only characteristic traces. If nonzero, retain the explicit failure and vary the construction only within the proved numerical/ordinary-lift family.
