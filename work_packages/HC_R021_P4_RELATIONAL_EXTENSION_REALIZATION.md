# HC-R021-L030–L032 — Relational extension calculus and intrinsic Hamiltonian realization

| Field | Result status |
| --- | --- |
| Result status | Internal Solve continuum results, subject to exact-head adjudication; negative scope explicitly stated |
| Conditional on | Genuine quadratic RM source, smooth connected ample divisor Y of class S=kD, L=K_Y=O_Y(S), inherited L006/L007, L015/L016, L021, L026/L027; L031 uses even k |
| Strongest supported claim | An exact two-level extension criterion in terms of operator composition; actual nonambient rank-two bundle on genuine RM with one chosen Hamiltonian partial connection and a nonzero conormal boundary; no two-level extension of copies of two block-scalar ambient lines with nonzero discriminant admits both projective partial connections |
| Not claimed | Simultaneous realization on genuine RM, exact secant character for the positive control, full mixed characteristic vanishing, rank 20, all-orders transport, family coverage, Hodge theorem, or exclusion of arbitrary nonsplit graded constituents |
| Support-route class | Continuum proof (L030/L031); negative result (L032); exact finite matrix fixture separately |
| Foundation | Classical complex projective geometry, Dolbeault/Atiyah theory and square-zero lifting, characteristic zero, rational cohomology |
| Certification state | Not MATHCERT-certified; internal role-scoped logical audit and replay required |
| First executable step | For genuinely higher-rank graded constituents P,Q on Y, calculate the two diagonal equations of L030 and their residual upper obstruction for a fixed extension class; require both actual partial operators, nonzero target discriminant and then full mixed Ext vanishing |

Parent: 1fe15d531b166f02dfd3a13c34880515c8891b1f. Date: 2026-12-05. Spine: HC-R021-P4-A3.

## 1. Canonical formulation and object-obstruction pair

Do not weaken the terminal target HC-R021-A8-CM4-C2: for every abelian variety X' in the fixed Hodge-generic CM/Weil component and every rational codimension-two Hodge class, construct a rational algebraic cycle with precisely that class. The source normalization, fixed-component bridge L021, and separate Route G are unchanged. The first unresolved Route A existence node is a genuine object with the prescribed secant character and all eight characteristic relations, not a numerical character or a pair of abstract cohomology classes. Neither two projective partial connections nor a compatible residue pair is sufficient for that node; the full mixed characteristic classes and six ordinary directions must be checked.

Reframe the local construction in terms of morphisms and their compositions. An extension of bundles is a relation e in Ext¹(Q,P), not merely the sum of their Chern characters. A partial operator with a specified symbol has an induced reverse map b:P→Q⊗L; compositions e b and b e can cancel the diagonal Atiyah defects of the two graded objects. A separate upper error measures whether that cancellation lifts to an actual operator. This gives a compositional construction interface instead of another search over monad or curve presentations.

Smallest working model: on a split smooth rank-two bundle with one upward extension entry e and a downward operator entry b, the diagonal of their commutator is (e b,-b e). The common scalar trace cancels, but the two diagonal components are linked. A chosen nonzero extension can absorb a single cohomological direction without absorbing an independent second direction. Below this matrix observation is proved for actual holomorphic bundles; it is not a toy substitute for the geometric target.

## 2. L030 — Relative extension calculus for a prescribed Hamiltonian symbol

On Y take an arbitrary locally free extension

    0 → P → V → Q → 0,     e∈H¹(Y,Hom(Q,P)).

Here P,Q are bundles, not necessarily line bundles, of ranks p,q_r>0; write r=p+q_r. The symbol v:L^-1→T_Y is any holomorphic map (in particular a linear combination of the two Hamiltonian maps). Let

    h_P = v contraction At(P) - (1/r) v contraction c₁(V) Id_P,
    h_Q = v contraction At(Q) - (1/r) v contraction c₁(V) Id_Q.

These are classes in H¹(End(P)⊗L), H¹(End(Q)⊗L), with the trace normalized across the whole extension.

**Necessary composition equations.** If v contraction At_0(V)=0, there exists a holomorphic b:P→Q⊗L such that, up to a fixed common sign convention on the Atiyah defect,

    h_P + e b = 0 in H¹(End(P)⊗L),
    h_Q - b e = 0 in H¹(End(Q)⊗L).                 (R)

Here e b and b e are the actual cup/composition maps with the indicated twist. The lower component of an operator is not assumed zero or required to preserve the extension.

**Sufficiency with an explicit residual condition.** Choose a smooth splitting V=P⊕Q and a closed Dolbeault representative of e. Choose smooth (1,0) connections on P and Q. Their block-diagonal contraction with v is a smooth partial differential operator of symbol v. Its Dolbeault error has diagonal representatives of the two Atiyah contractions, lower component zero and some upper component. Subtract the common scalar trace divided by r to get a closed trace-free error C of type (0,1) in End_0(V)⊗L.

In this splitting bar∂_V has upper off-diagonal e. For a smooth trace-free zero-order correction

    B = [[a,u],[b,d]],

the lower component of bar∂_(End V)B is bar∂b, the diagonal is (bar∂a+e b, bar∂d-b e), and the upper component is bar∂u+e d-a e (with the line L twist understood). Consequently if C+bar∂B=0 then b is holomorphic and (R) holds. Conversely if (R) holds, choose smooth a,d solving the two diagonal errors; the sum of their traces is a holomorphic section of L and can be removed by subtracting a common scalar on both blocks, without changing e d-a e. With u=0 the remaining error is a closed (0,1)-form in Hom(Q,P)⊗L, since the upper triangular subbundle is holomorphic and the lower and diagonal errors are now zero. The operator exists exactly when there is a choice of b,a,d satisfying these equations for which the remaining class in H¹(Hom(Q,P)⊗L) vanishes. In particular (R) is sufficient if that group is zero. If the determinant is trivial with a fixed trivialization, this projective partial connection is an actual determinant-preserving partial connection on V: the trace part is absent when the initial smooth connections are chosen with determinant connection trivial. More generally it gives the projective Atiyah splitting; no determinant connection is inferred.

This is an exact test on an actual extension. The primary equations may depend on which b is chosen; the upper error need not vanish for an arbitrary diagonal null-homotopy if its group is nonzero. No claim of integrability, simultaneous higher-order lifts, or full mixed obstruction is made. The necessity/sufficiency is independent of the choice of smooth splitting because it characterizes the cohomological contraction of the actual trace-free Atiyah class.

## 3. L031 — A genuine-RM intrinsic realization with nonzero normal boundary

Assume k even and take the actual square root M=O_X((k/2)D)|Y, so M²=L. Let V_e be the rank-two extension

    0→M→V_e→M^-1→0,     e∈H¹(Y,L).

It is locally free and has trivial determinant. The restriction sequence 0→O_X→O_X(S)→i_*L→0 and the cohomology vanishing of ample O_X(S) give H¹(Y,L)≈H²(X,O_X). For v_i in the ith RM block, let h_i=v_i contraction c₁(M). The normal-displacement cup formula of L022/L028 sends h_i to a nonzero multiple of the corresponding within-block exterior two-form; in the D-normalized basis it is ±k² y_a∧y_b. Thus h_1,h_2 are independent. For v=alpha v_1+beta v_2 write h(v)=alpha h_1+beta h_2.

In (R), b∈H⁰(O_Y)=C because Hom(M,M^-1)⊗L=O_Y. The two diagonal conditions reduce to h(v)+b e=0. The upper group is H¹(Y,L²)=0 by Kodaira since K_Y=L. Hence for e≠0,

    v contraction At_0(V_e)=0  iff  h(v)∈C e.        (E)

This constructs an actual partial operator, not only a Chern-trace cancellation. In particular choose e=h_1 (or e=h_2). Then the corresponding block Hamiltonian partial connection exists, and the other independent direction is obstructed already at the contracted Atiyah level. For any nonzero e in the span of h_1,h_2 exactly one line of Hamiltonian symbols has vanishing contraction; if e is outside that span no nonzero symbol in the span vanishes. This is a statement about the two-dimensional partial-Atiyah test, not the full Ext² obstruction of a supported sheaf.

**Intrinsic normal boundary, explicitly nonzero.** Let Y^(1)=2Y be the square-zero first infinitesimal neighbourhood of Y in X, with ideal L^-1 on Y. Denote by L_(1) the restriction of O_X(S) to 2Y. The exact sequences

    0→O_X(-S)→O_X(S)→i_(2Y)*L_(1)→0,
    0→O_Y→L_(1)→L→0

give H¹(2Y,L_(1))=H²(2Y,L_(1))=0 (ample and antiample cohomology on the fourfold). The boundary

    epsilon:H¹(Y,L) → H²(Y,O_Y)

of the second sequence is therefore an isomorphism. It agrees with the ambient connecting map followed by restriction to Y, by naturality. Thus epsilon(e) is nonzero for e≠0.

Put A=End_0(V_e) and B=trace-free endomorphisms preserving the subline M. The two triangular exact sequences, after tensoring by L^-1, are

    0→O_Y→B⊗L^-1→L^-1→0,
    0→B⊗L^-1→A⊗L^-1→L^-2→0.

Their H² maps from H²(O_Y) to H²(A⊗L^-1) are injective because H¹(L^-1)=H¹(L^-2)=0 by Serre duality and Kodaira. Call the composite j. The obstruction to lifting V_e to 2Y is, up to a fixed sign,

    o_(2Y)(V_e)=j(epsilon(e))≠0.

Indeed both line bundles have actual ambient lifts. On an affine cover, take their lifted transitions and lift the upper extension cocycle to L_(1). The failure of the cocycle identity for the upper triangular transition matrices on triple intersections is exactly the connecting cocycle epsilon(e) in Hom(M^-1,M)⊗L^-1=O_Y. Its image in End_0(V_e)⊗L^-1 is the ordinary square-zero bundle-lifting obstruction. The injectivity just proved shows it cannot be removed by allowing general, non-upper-triangular corrections. Alternatively, any hypothetical bundle lift permits lifting the inclusion of M since H¹(V_e⊗M^-1⊗L^-1)=0 by its two-step filtration; the quotient line then lifts uniquely since H¹(L^-1)=0, and the lifted extension must split because H¹(2Y,L_(1))=0. Reduction would contradict e≠0.

By the standard Atiyah–conormal obstruction formula for a smooth closed immersion (Illusie; see source below), this obstruction is minus the image of At(V_e) under the connecting map

    ∂_con:H¹(Omega_Y¹⊗A)→H²(A⊗L^-1)

of the conormal exact sequence (det V_e trivial, so trace-free Atiyah equals Atiyah). In L026/L027 notation the diagrams from the conormal sequence to each two-entry Koszul resolution use the identity on the left L^-1 and the block projection in the middle. Hence for the actual Atiyah projections a_i,

    δ_1(a_1)=δ_2(a_2)=∂_con At_0(V_e)=±j(epsilon(e))≠0.   (B)

For e=h_1, (E) yields a nonzero residue rho_1 in R_1 with kappa_1(rho_1)=this nonzero class. The second projection has the same nonzero boundary, but does NOT belong to the image of the residue connecting map d_2, by (E). Thus this is an actual intrinsic realization of one side of the coupled nonzero-boundary requirement on the genuine RM source. It does not assert a second residue, let alone simultaneous vanishing. The e=h_2 case reverses the roles. For both-block combinations the symbol need not have a degeneracy curve; no pure-block residue is claimed for such a combination.

Six ordinary lifts on this control: each ordinary direction preserves D and the actual normal line and half-root, so Y and M lift. In the first-order abelian deformation, relative H²(O_X) is locally free and commutes with base change (the abelian cohomology exterior algebra), and relative higher cohomology of the ample normal line vanishes. The relative restriction sequence identifies relative H¹(Y,L) with relative H²(X,O_X); every e lifts. The lifted extension is locally free, and twisting by M and pushing forward supplies six actual ordinary lifts of the supported control. But its character is

    ch(i_*(V_e⊗M)) = ch(i_*(L⊕O_Y)) = exp(S)-exp(-S)=2S+S³/3,

not the required 2k(D-qH³/6). In particular its normalized c₂=-S²/4, not the required positive pushed class. The control is valuable for the exact intrinsic normal boundary and partial-operator mechanism, not an all-eight target candidate.

## 4. L032 — Uniform two-level block-scalar line exclusion, including multiplicity

Consider any locally free extension of the form

    0→M⊗U→V→N⊗W→0,

where M,N are restrictions of actual ambient line bundles, U,W nonzero finite-dimensional complex vector spaces (p,q_r), and c₁(MN^-1) is a rational block-scalar class. Put P0=M_X N_X^-1 on X (so the coefficient line on Y is P0|Y). If c₁(P0)=0, the discriminant is zero rationally: the Chern character of the extension is the sum of two line characters with identical rational first Chern class. Hence it misses the required target.

Suppose c₁(P0)≠0. Both real weights of this rational block-scalar class are nonzero by the quadratic RM eigenspace/Galois argument (a rational class cannot have support solely in one block). For h_i^diff=v_i contraction c₁(P0|Y) the ambient normal formula gives nonzero independent block two-forms under H¹(Y,L)≈H²(X,O_X). Thus h^diff(v)≠0 for every nonzero v in the span of v_1,v_2. The trace-free diagonal defects in (R) are

    (q_r/r) h^diff(v) Id_U,   -(p/r) h^diff(v) Id_W.

If the extension class is zero, the composition terms vanish, so no such nonzero v has zero contraction.

If the extension is nonzero, H¹(Y,P0|Y)≠0. Every nondegenerate ambient block-scalar line bundle on the RM fourfold has index 0,2,4 (each real weight is repeated twice), so H¹(X,P0)=0. A nonzero rational block-scalar class is nondegenerate as above. A nontrivial topologically trivial ambient line bundle has no cohomology. By the restriction sequence, H¹(Y,P0|Y) injects into H²(X,P0(-S)). Consequently either P0(-S) is the actual trivial line, or its nonzero numerical class has index two, i.e. its two weights have opposite signs. In the latter case the inverse O_X(S)P0^-1 is also mixed index two, so H⁰(X,O_X(S)P0^-1)=0, and H¹(X,P0^-1)=0. Restriction therefore gives H⁰(Y,L⊗P0^-1|Y)=0. The reverse map b in (R) must vanish, so again no nonzero Hamiltonian symbol has zero contracted trace-free Atiyah class. This reasoning uses the actual line identity for the trivial case, not only numerical equality; nontrivial Pic⁰ has no cohomology.

The sole remaining case P0=O_X(S) has e∈H¹(Y,L)⊗Hom(W,U), b∈Hom(U,W), and the upper residual group H¹(Y,L²)⊗Hom(W,U)=0. The necessary and sufficient primary equations become

    e b = -(q_r/r) h^diff(v) Id_U,
    b e = -(p/r) h^diff(v) Id_W.                  (M)

Choose any linear functional on H¹(Y,L) with value one on h^diff(v), and apply it to e. The resulting two matrix products are nonzero scalar identities. They force p=q_r and b invertible. Then (M) forces

    e = h^diff(v) tensor T

for an invertible T:W→U (the constants absorbed in T). Conversely this condition with p=q_r supplies b=-T^-1/2 and the vanishing upper group supplies the actual operator. After a constant change of bases this extension is a direct sum of the single rank-two relation, up to its common line twist. Therefore increasing these multiplicities cannot create a second independent Hamiltonian direction: the same fixed nonzero e cannot be a tensor of two independent H¹(L) directions with invertible matrices.

This proves a uniform exclusion for the stated two-level extension family, including arbitrary ranks of its constant multiplicities and all extensions between the indicated two block-scalar ambient line types. It is not an exclusion of general line filtrations with more than two levels, non-block-scalar lines, genuinely higher-rank graded constituents, different support, or all intrinsic bundles. The exact target character was not needed for the composition obstruction when the difference is nonzero. The rationally equal-line case has zero discriminant, so none of these two-level candidates meets the target all-eight criterion.

## 5. The new executable construction problem

Retain L028 as a positive simultaneous split control, L031 as a positive intrinsic one-direction/nonzero-boundary control, and L032 as the exact two-level line-family firewall. The next object must solve the simultaneous pair of relations (R) with a *common* e for two directions. Candidate graded constituents P,Q should have actual endomorphism-valued diagonal Atiyah defects, not just distinct scalar line weights. The two reverse maps b_1,b_2 must cancel those defects simultaneously and the upper residual errors must vanish. Test whether the required target character is even possible from ch(P)+ch(Q) before the more expensive Ext calculation. A candidate with nonzero common conormal boundary cannot lift to 2Y; conversely a nonextendable bundle alone need not have either residue or connection. This is a constructive criterion, not a new universal necessity. An extension whose all-eight property is untested is not a target witness.

| Debt | Discharge condition |
| --- | --- |
| A3-MIX / MISSING_LEMMA | Construct P,Q,e,b_1,b_2 solving the two actual operator equations and upper errors on genuine RM, or prove a new exact obstruction. Determine target character and actual residue coupling. |
| A1 / MISSING_LEMMA | Test two full mixed characteristic classes and six ordinary relations on the resulting supported object, not just their trace-free contractions. |
| A2 / UNPROVED_BRIDGE | All-orders algebraicity transport after a genuine rank-20 result. |
| G3/G6 / UNPROVED_BRIDGE | Preserve separate equivariant route and explicit family coverage. |

No proof obligation is discharged by an abstract compatible pair, an invariant Hodge/Chern class, a numerical character match, or an independently unverified assertion. L021 remains intact. No novelty claim.

**Trust quartet:** Proved internally subject to exact-head adjudication: relative extension criterion L030; actual intrinsic rank-two single-direction construction, nonzero normal obstruction and six ordinary lifts L031; uniform two-level block-scalar line exclusion L032. Checked: exact finite composition/independence fixtures; not proof by enumeration. Open: simultaneous genuine-RM realization, target character with all eight relations, all-orders and family coverage, terminal Hodge theorem. External verification: classical index theorem, Kodaira/Serre, abelian base change, and Atiyah/conormal square-zero lifting; independent evidence reserved for certification.

Source: standard Illusie Atiyah–Kodaira–Spencer obstruction formula for the first infinitesimal neighbourhood; explicit modern statement/proof in *Deformations of modules and of their morphisms*, Theorem 3.10, https://openmaths.org/courses/cotangent-complexes-and-deformations-in-ringed-topoi/deformations-of-modules-and-of-their-morphisms.html (inspected 2026-12-05). Inherited L006/L007, L015/L016, L021/L022, L026–L029. This source identifies the conormal boundary with bundle-lifting obstruction; the extension-specific injection and operator criterion above are separate deductions.

**First executable step:** choose an explicit nonsplit pair of higher-rank graded constituents P,Q with nonproportional Atiyah defects and target-compatible summed Chern data; evaluate the linear maps e↦(e b_i,b_i e) and actual upper residual class for both symbols. Record an actual simultaneous operator construction or a precise failure, before any further enlargement of the object.
