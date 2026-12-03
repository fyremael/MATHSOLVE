# HC-R021-P4 — Arbitrary-multiplicity local trace obstruction

**State:** candidate Solve lemma; not certified  
**Parent:** `a5f3ab906e4f7c4a3a624d98ef709187b1d6f0de`  
**Date:** 2026-12-03  
**Campaign:** HC-001; target HC-R021-A8-CM4-C2

## HC-R021-L014 (candidate)

Retain the L006/L007 real-multiplication hypotheses and mixed generators k7,k8. Let E be a coherent sheaf on X whose Chern character is N beta', N nonzero, and whose support has an exposed irreducible one-dimensional component C: at a general point of C the support of E is set-theoretically just C. No reducedness, local freeness on a reduced curve, local complete-intersection condition, or multiplicity bound is imposed.

Then the restriction of ob_E to span(k7,k8) is injective. Under L006/L007 this implies rank(ob_E)>=22.

In particular the entire finite-incidence gluing family of Example 11.2.7 modeled in L010 is excluded from D20, conditional on mathematical adjudication of L006/L007 and this lemma. This does not rule out sheaves with no exposed curve component, derived replacements, or other Chern-character rays in B.

## 1. Local obstruction lemma

Let p be a smooth point of the reduced support curve, and shrink the analytic germ so there are no other support components. Use translation coordinates on the abelian fourfold, so an invariant bivector pi is constant. Write A for the ring of convergent power series in the four coordinates, M for the stalk of E^an, and ell for the reduced curve tangent.

Suppose there are linear coordinates z,x,y (three independent linear functions on the chart) such that

    dz|ell != 0,
    pi(dz,dx) = pi(dz,dy) = 0,
    pi(dx,dy) = c != 0.

Then the characteristic action of pi on M is nonzero in Ext^2_A(M,M).

### 1a. From characteristic action to a first-order module lift

Let R=C[epsilon]/(epsilon^2). On A_R=A tensor R define the first-order product

    a*b = ab + epsilon/2 pi(da,db).

Associativity follows from the biderivation rule; this requires no second-order deformation. The corresponding Hochschild cocycle is h(a,b)=pi(da,db)/2. Its characteristic image on M is represented on the ordinary module bar resolution by the cochain (a,b,m) -> h(a,b)m.

For completeness: the first jet extension of M in the analytic germ admits the C-linear splitting with module action

    a.(u,m) = (a u + da tensor m, a m)

on (Omega^1_A tensor_A M) direct_sum M, where Omega^1 means analytic differentials. Thus a bar representative of the Atiyah class is (a,m) -> da tensor m (up to the common convention for sign). Composing the first jet extensions with the locally free analytic cotangent factors and antisymmetrizing yields the bar representative (a,b,m) -> da wedge db tensor m for the alternating Atiyah square. Pairing with pi and dividing by the HKR normalization gives h(a,b)m up to a nonzero scalar. This construction uses analytic jets, not an identification of all abstract algebraic differentials of a convergent power series ring with analytic differentials. Algebraic-to-analytic restriction and stalk restriction are exact and carry the jet extension and its products to their analytic counterparts (principal parts of order one along the smooth diagonal); thus global vanishing of at_E(pi plus a class in H^2(O_X)) implies vanishing of this local cochain class. The H^2(O_X) part has zero image at the germ because the Ext^2_A(A,A) group is zero.

If this bar class is zero, there is a C-linear one-cochain T(a,m) with

    a T(b,m) - T(ab,m) + T(a,bm) = h(a,b)m.

Define a lifted left action on M_R=M tensor R by

    a.m = am + epsilon T(a,m)

for a in A, extended R-linearly. The displayed coboundary identity is exactly associativity for the product *. The unit acts as identity (substitute a=b=1 into the identity). Hence vanishing produces an R-flat module over A_R. This argument only uses first order and ordinary bar cochains; it does not assume that a formal all-orders quantization exists, nor require continuity of T. The obstruction principle is also the general characteristic-morphism theorem of Lowen, arXiv:0707.2602, Theorem 1.1.

### 1b. Finite rank over a transverse coefficient field

Let B=C{z}, the local analytic ring of the one-dimensional coordinate. Since dz|ell is nonzero, the reduced curve germ is a graph over z by the analytic inverse function theorem. Its reduced ideal has three generators w_i-h_i(z), where w_i complete z to a coordinate system. As M is a finite A-module with that radical support ideal, a power of that ideal annihilates M (Noetherianity). The quotient by this power is finite over B: after the graph-coordinate change, monomials of total degree below the power in the three transverse variables generate it. Thus M is finite over B and its localization at K=Frac(B) has positive finite dimension m; the support projects onto the z germ so M is not B-torsion.

In the deformed algebra B_R=B tensor R is still a commutative subalgebra: the Poisson bracket of any two functions of z is zero. Also x and y commute under * with every element of B_R, not merely with z, by the chain rule and the prescribed constant brackets.

The hypothetical M_R is finite as a B_R-module: lift finite B-generators of its reduction, then subtract their lifted linear combinations and use epsilon M_R and epsilon^2=0 to express every remainder. Localize as B_R-module at B minus zero (no need to localize the entire noncommutative algebra). The resulting L is finite over K_R=K[epsilon]/(epsilon^2); x,y act K_R-linearly because they centralize B_R. Localization is exact and preserves the relation ker(epsilon)=epsilon M_R coming from R-flatness. Therefore ker(epsilon on L)=epsilon L. L/epsilon L is K tensor_B M of dimension m>0; lifting a K-basis gives an isomorphism K_R^m -> L (surjectivity by nilpotence and injectivity by the kernel relation). In particular L is free of rank m over the commutative coefficient ring K_R.

### 1c. Trace contradiction

Let Xop,Yop be the endomorphisms of L given by x,y. Associativity of the hypothetical module action implies

    [Xop,Yop] = epsilon c Id_L.

Over the commutative ring K_R, the trace of a commutator is zero, whereas the trace of the right side is epsilon c m, nonzero in characteristic zero. Contradiction. The characteristic image cannot vanish. QED.

## 2. Coordinate existence for every mixed direction

Write V=T_p X=P1 direct_sum P2 for the two RM planes and let

    pi = a t1 wedge t2 + b t3 wedge t4

be the bivector part of a k7 + b k8, with (a,b) != (0,0). The H^2(O_X) parts restrict to zero as above.

If a,b are both nonzero, pi is a nondegenerate alternating pairing on V*. Choose a covector dz nonzero on ell. The orthogonal complement W=(dz)^perp has dimension 3; its radical is span(dz). W/span(dz) is a two-dimensional nondegenerate alternating space. Choose dx,dy in W whose pairing is nonzero. The three covectors are independent, and satisfy section 1.

If exactly one coefficient is nonzero, pi has rank two and its radical in V* is the annihilator of the corresponding plane P_i. There is a suitable smooth point of the reduced irreducible support C at which ell is not contained in P_i: otherwise the translated tangents of C all lie in P_i, by irreducibility and closedness of the Gauss condition, and the positive-dimensional abelian subvariety generated by C-C has tangent in P_i (the differential of a dominant sufficiently large sum of C-C is generically surjective). But g acts on P_i by an irrational real scalar (the corresponding conjugate of f; norm one and f^2!=1 imply irrationality). A nonzero period in the period lattice of that abelian subvariety would be sent to an irrational scalar multiple of itself lying in the integral period lattice of X, impossible in a lattice basis. This is the geometric argument in L013; it applies to the reduced underlying curve regardless of multiplicity.

At such a point choose dz in the radical nonzero on ell, and dx,dy with nonzero pi pairing. Again the covectors are independent and satisfy section 1.

In either case the local obstruction lemma rules out vanishing of the given nonzero mixed combination. Therefore the global characteristic map is injective on span(k7,k8). With ker(ob_E) subset ker(c_beta') and dim ker(c_beta')=8 by L006/L007, the restriction of ob_E to that eight-space has rank at least two. Thus dim ker(ob_E)<=6 and rank(ob_E)>=28-6=22. QED.

## 3. Apply to the gluing family without multiplicity assumptions

For Example 11.2.7, the correction curve has class

    (N/6)(d D^3 - q H^3).

It is nonzero: the L006 adapted RM coordinates show that D^3 and H^3 have two distinct relative weights (lambda^4 and lambda^-4, each twice in the complementary-index basis), so are not proportional under f^2!=1. The class is represented by a nonempty curve under the source assumption.

The L010 finite-incidence family has each curve/divisor intersection finite and the glued quotient Q supported on those finite incidences. Thus every one-dimensional component of the correction curve has a nonempty open subset disjoint from the divisorial supports and Q. At such points the glued kernel E is exactly the line bundle on the curve pushed forward to X. Its reduced support is one-dimensional and its stalk is a nonzero finite module, regardless of its nilpotent structure. Section 2 applies, without invoking the smooth-subscheme Koszul resolution from L013.

Therefore D20 has no points in this finite-incidence admissible family, **conditional on the mathematical adjudication of this candidate**. This is not a claim of emptiness for arbitrary perfect complexes, gluing models allowing a curve component contained in a divisor, or all sheaves with ch=N beta'. A divisor-supported sheaf with lower-dimensional defects lying inside its divisorial support is not excluded by this local argument.

## 4. Revised research frontier

- The direct search P4-A0d in the finite-incidence L010 family should be suspended as a candidate negative route, pending specialist scrutiny; no active DAG mutation yet.
- Instead investigate a representative of the secant Chern character with no isolated lower-dimensional support component: for example a pure divisorial sheaf, with the curve-class correction encoded internally by modifications or complexes rather than an exposed curve gluing. Such a proposal must independently establish its Chern character, simplicity, source compatibility and rank condition; no existence asserted here.
- Weak equivariant semiregularity (Route G) remains a different question. This local calculation does not prove that the corresponding total-object obstruction cannot be killed by a different choice of factors or mechanism.
- No all-orders transport, restricted Hodge theorem, novelty or certification claim.

## 5. Sources and verification boundary

- Markman, arXiv:2509.23079v1, Question 11.2.2, Corollary 11.2.6 and Example 11.2.7 (source HTML inspected 2026-12-03): https://arxiv.org/html/2509.23079v1
- Lowen, *Hochschild cohomology, the characteristic morphism and derived deformations*, arXiv:0707.2602, Theorem 1.1; DOI 10.1112/S0010437X08003655. https://arxiv.org/abs/0707.2602
- Protected L006/L007, L010 and candidate L013 (local obstruction and RM Gauss-map argument). The proof uses a first-order module calculation, not the all-orders involutivity theorem for quantization modules.
- Status: candidate research lemma, not a proof promotion. Require specialist scrutiny of analytic restriction/Atiyah compatibility, source family scope, and inherited contraction/semiregularity identities. CI and internal logical review are not independent mathematical certification.
