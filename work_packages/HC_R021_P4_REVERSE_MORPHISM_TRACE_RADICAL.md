# HC-R021-L033/L034 — Reverse-morphism compatibility and the trace radical

| Field | Result status |
| --- | --- |
| Result status | Internal Solve continuum proof and negative result, subject to exact-head adjudication |
| Conditional on | Genuine quadratic RM fourfold X, smooth ample Y of class S=kD, L=K_Y, inherited L006/L007, L015/L016, L021, L026–L032; even k for L034 |
| Strongest supported claim | Simultaneous projective Hamiltonian operators on any locally free extension force both reverse maps into the categorical trace radical. A genuine higher-rank nonsplit-constituent construction with exactly the prescribed secant character exists for every integral q>0, but every nonzero symbol in the two-plane fails for that construction. |
| Not claimed | A simultaneous genuine-RM realization, six ordinary lifts of the L034 family, exclusion of every trace-radical construction or every higher-rank extension, full mixed Ext vanishing, rank 20, Hodge theorem or certification |
| Support route | Continuum proof L033; negative result and exact geometric construction L034; finite exact arithmetic regression separately |
| Foundation | Inherited classical complex projective geometry, Atiyah naturality, abelian index theorem, Kodaira, coherent cohomology, rational cohomology |
| Certification state | Not MATHCERT-certified; internal role-scoped audit and exact replay required |
| First executable step | Find distinct genuine graded constituents with nonzero trace-radical reverse maps, test the cup relation independently of e, then solve the diagonal and upper equations on an actual target-character bundle. |

Parent: 65f32d165644a34c1d1a05d55bae73aeefa76daa. Date: 2026-12-05. Spine HC-R021-P4-A3.

## 1. Canonical relational formulation

The terminal target is still HC-R021-A8-CM4-C2, rational cycle-class surjectivity on the prescribed Hodge-generic CM/Weil component. L030 made a local construction interface: a common extension e and two reverse maps b_i with simultaneous composition and upper-error equations. Here we eliminate e from a necessary relation on the b_i. This is a constraint on the morphisms, not an optimization over presentations or numerical invariants.

Small model: for two independent scalars in a vector space H, the equality h1 tensor B2=h2 tensor B1 implies B1=B2=0. The actual geometric relation lies in H¹ of a Hom bundle, not necessarily a tensor product; the categorical trace pairing recovers precisely this small model on its detectable part. Nonzero maps may survive in its radical. The goal is to identify what has to be intrinsically coupled, not to infer a universal no-go from the small model.

## 2. L033 — Compatibility before the extension search

Take any locally free extension 0→P→V→Q→0 on Y, with positive ranks and class e∈H¹(Hom(Q,P)). For v_i:L^-1→T_Y, let h_(P,i),h_(Q,i) be the common-trace-normalized diagonal Atiyah defects of L030, and let ell_i=v_i contraction c₁(L)∈H¹(L). The normal connecting formula of L031 gives independent ell_1,ell_2. Suppose both projective partial operators exist. L030 provides holomorphic b_i:P→Q⊗L satisfying
    h_(P,i)+e b_i=0,    h_(Q,i)-b_i e=0.
Products throughout include the displayed L twists.

Naturality of the Atiyah class for a holomorphic morphism b_j:P→Q⊗L, and the tensor rule for Q⊗L, give
    h_(Q,i) b_j - b_j h_(P,i) = -ell_i b_j
in H¹(Hom(P,Q)⊗L²). The common scalar subtraction cancels from this equality. Substitution of the two diagonal equations yields
    b_i e b_j + b_j e b_i = -ell_i b_j.
Interchange i,j. The left side is identical, since e is the same extension class. Thus
    ell_1 b_2 = ell_2 b_1.                         (C)
This is necessary independently of the upper residual. It applies to arbitrary positive ranks of P,Q, no stability or ambient origin assumed.

Define the trace radical of Hom(P,Q⊗L) as the kernel of the pairing
    Hom(P,Q⊗L) × Hom(Q⊗L,P) → C,
    (b,c) ↦ tr(c b).
The trace of a global endomorphism is a constant on the connected projective Y. For every holomorphic c:Q⊗L→P, compose (C) with c and take trace. Then
    tr(c b_2) ell_1 = tr(c b_1) ell_2
in H¹(L). Independence forces both scalars to be zero. Thus both reverse maps belong to the trace radical. In particular any reverse map with a left or right inverse is excluded, since the trace of the resulting identity (or nonzero split projector) is positive rank. No pencil member alpha b_1+beta b_2 can be an isomorphism; when ranks coincide its determinant vanishes identically as a section for every scalar pair. More generally any map with a nonzero split summand detected by some c is excluded. A map invisible to this trace test need not vanish or have small generic rank.

If P=G⊗M and Q=G⊗M^-1, M²=L, identify Q⊗L=P and write b_i as elements of H⁰(End G). If the algebra of global endomorphisms is semisimple, its fiberwise trace pairing is nondegenerate. Indeed a faithful finite-dimensional representation of a product of complex full matrix algebras is a sum of their standard modules with positive multiplicities. Evaluation at a point is faithful for this algebra: its kernel is an ideal, and any nonzero ideal contains a nonzero central idempotent, whose associated nonzero summand has positive constant rank on connected Y. The trace is therefore a positive-multiplicity weighted sum of matrix traces. Thus b_1=b_2=0. More generally the trace radical of H⁰(End G) is its Jacobson radical: elements of the radical are nilpotent and pair to zero with the whole algebra; a composition series of any fiber as a module has positive multiplicities for each simple block of the quotient (each nonzero lifted primitive central block has positive rank, or use faithfulness on idempotents), giving nondegeneracy on the quotient. For the semisimple case alone the preceding elementary argument suffices. No identification with a radical of the sheaf End G is asserted.

For the common half-normal twists, if both b_i vanish the diagonal equations imply h_(P,i)=h_(Q,i)=0. But after identifying End(P)=End(Q)=End(G), their difference is ell_i Id_G, whose trace is rank(G) ell_i≠0. Contradiction. Therefore no such common-twist extension with semisimple global endomorphism algebra admits both partial operators, whatever e or upper errors. In the general common-twist case both b_i must lie in the radical, so invertible or semisimple-visible reverse operators cannot solve the equations. This necessary condition does not eliminate radical maps.

## 3. L034 — Exact-character higher-rank construction and its disposition

The following is a real geometric test of L033, with nonsplit rank-two graded building blocks rather than copies of one line type. It is deliberately a bounded negative construction: the ranks from rational multiplicities can be large, but no giant matrix is needed. It does not assert six ordinary lifts of its constituents.

Use the notation D=D1+D2, H=a D1+b D2, ab=1, T=a+b≥47 integral, order a>b. For a block-scalar class B=xD+yH define
    A(B)=-3x²-2Txy-y²,    J(B)=-2xy-Ty².
The identity
    -D B² = [A(B) D³ + J(B) H³]/3
follows by expanding both blocks (D1³=D2³=0 and ab=1). This is the exact two-coefficient arithmetic, not a single degree matching.

Fix any positive integral q (in particular the exact prescribed q0; no square scaling needed). Put A_+=T²-2T-7 and A_-=T²+2T-7. Choose an even k>0 with k²>A_+ q/4, and integer s>k/4. Take the actual line classes on X
    B_+ = s[(T+1)D-2H],
    B_- = 2s[-(T-1)D+2H].
Then
    (A(B_+),J(B_+))=(s² A_+,4s²),
    (A(B_-),J(B_-))=(4s² A_-,-16s²).
Both A values positive, both B classes have opposite RM weights, and the sums of their weights are respectively 2s and 4s. Their five distinct line types 0,±B_+,±B_- have all nonzero pairwise differences of mixed sign. To check: a∈(T-1,T), b∈(0,1). Orient the two nonzero positive-first/negative-second vectors as -B_+ and B_-; B_- dominates -B_+ in absolute value in each block, since their difference divided by s is 2H-(T-3)D with positive first and negative second weight. Sums with equal orientations remain mixed; differences involving negatives follow by reversal. For each B, 2B-S is also mixed: the positive weight of 2B exceeds k by the bounds T≥47 and s>k/4, and its negative weight stays negative.

Choose a smooth connected divisor Y of class S=kD (k may be increased to at least 4 if necessary), and M=O_X((k/2)D)|Y. We now construct actual nonsplit rank-two bundles
    0→O_Y(B_±)→G_±→O_Y(-B_±)→0.
For B=B_± with weights u,v, the ambient line 2B has only index-two cohomology, of dimension (4uv)² by Riemann–Roch on the principally polarized abelian fourfold. Similarly 2B-S has index two and dimension [(2u-k)(2v-k)]². The product
    (2u-k)(2v-k)=4uv+k²-2k(u+v)
is strictly more negative than 4uv, because 2(u+v)>k. Hence the map H²(X,2B-S)→H²(X,2B) has nonzero kernel, equal to H¹(Y,O_Y(2B)) by the restriction long exact sequence. Pick any nonzero class in it; the extension is locally free. Both have trivial determinant.

For any two distinct line types above, H⁰ of their difference on Y vanishes: the ambient difference is mixed, so its H⁰ is zero; H¹ of the ambient difference minus S is zero by the even-index theorem (if a nonzero rational block-scalar class had one zero weight it would be entirely in one Galois block, impossible; a numerically trivial difference cannot occur here because the difference is mixed). Restriction gives the conclusion. In particular an endomorphism of G_B preserves its subline, and its two diagonal scalars must coincide since the defining extension is nonzero; the upper Hom is zero. Thus G_± are simple. The Hom groups between G_+,G_- and O_Y in either direction vanish by their filtrations and the same line-Hom vanishings. These are actual nonsplit simple rank-two graded building blocks, not semisimple line filtrations.

Set the following positive rational fractions of rank-two pairs:
    w_-=(k²-A_+ q/4)/(4s²(A_++A_-)),
    w_+=q/(4s²)+4 w_-,
    w_0=1-w_+-w_-.
By choice k²>A_+q/4, w_-,w_+>0. They solve
    w_+ A(B_+)+w_- A(B_-)=k²,
    w_+ J(B_+)+w_- J(B_-)=q.
Since min(A(B_+),A(B_-))>k² (s>k/4, A_+>16), their sum is strictly less than one. Choose a common positive denominator m for the three weights, with integer m_i=m w_i. Form
    G=G_+^(⊕m_+) ⊕ G_-^(⊕m_-) ⊕ O_Y^(⊕2m_0),
    n=rank(G)=2m.
Its determinant is trivial, its global endomorphism algebra is the product Mat_(m_+) × Mat_(m_-) × Mat_(2m_0), and its Chern character is computed by the two nonsplit line extensions. In particular ch₂(G)=sum of m_± B_±² and ch₃(G)=0. These identities do not assume that the extensions themselves split.

Let P=G⊗M, Q=G⊗M^-1. Choose any e∈H¹(End(G)⊗L) and form the locally free extension V. There are nonzero choices, for instance the image of H¹(L) under the split scalar summand in End(G). The result applies to every such e, including off-diagonal cohomology components if present. We do not require e to preserve the isotypic decomposition. Put F=V⊗M and E=i_*F. Then r=rank(V)=2n, N=rk. The exact arithmetic gives
    -S ch₂(G) = m S³/3 + m kq H³/3
               = n S³/6 + n kq H³/6.
Also ch₂(V)=2 ch₂(G)+n S²/4 on Y, det V trivial and ch₃(V)=0, by additivity. Here products with S in the pushed formulas mean Gysin of restricted ambient classes. By GRR for i, the half-normal twist multiplies ch(V) by 2 sinh(S/2)/S = 1+S²/24+... before pushing. Thus
    ch(E)=r S + i_*(ch₂(V)+r S²/24)
         =N D - (Nq/6) H³.
Degree-four and degree-eight components on X vanish because ch₁(V)=ch₃(V)=0 and the multiplier is even. The target character is exact at q itself. This proves existence of higher-rank extensions with the precise character, not their deformability.

A bounded arithmetic witness T=47,q=1,k=24,s=7 has A_+=2108,A_-=2296 and m=863184 with m_+=4600,m_-=49,m_0=858535, hence r=3452736. This is a uniform proof witness; the large rank is not a resource recommendation and no dense computation or explicit sample Jacobian was used. The rational construction for other parameters requires only arithmetic and nonvanishing of the stated cohomology groups.

**Disposition, stronger than the two-direction obstruction.** L033 already excludes both partial operators for this family because End(G) is semisimple. In fact no nonzero symbol v in the Hamiltonian two-plane admits a projective partial operator for any e in this family. Suppose one exists and identify P,Q by the half-normal twists as above. With trivial determinant G the two L030 diagonal equations sum to
    2 h_G(v)+e b-b e=0
in H¹(End(G)⊗L), where h_G(v)=v contraction At(G). Restrict to the diagonal block G_+⊗C^(m_+) (m_+>0). The global reverse map b is block diagonal and on this block is the identity on G_+ tensored with a constant matrix. Off-diagonal extension components cannot contribute to that diagonal commutator. Take the partial trace over its multiplicity space: the commutator disappears by ordinary matrix trace cyclicity, yielding
    2 m_+ h_(G_+)(v)=0
in H¹(End(G_+)⊗L). But G_+ is a two-level nonsplit line extension with coefficient 2B_+ and 2B_+-S mixed. The reverse Hom is zero by L032, and its nonzero block-scalar difference has independent nonzero contractions in both blocks. L032 therefore excludes every nonzero v. Contradiction. This is an actual Atiyah obstruction, not merely an absence of a suitable Chern character. It does not give the full rank of ob_E, since six ordinary lifts for this family have not been proved. Nor does it exclude arbitrary higher-rank P,Q, in particular ones with nonzero trace-radical reverse morphisms not detected by this argument.

## 4. Research consequence and debt audit

L033 reduces the next search before any extension is selected: compute the two spaces of maps between the candidate graded constituents and their reverse trace pairing. Require nonzero reverse maps in its radical satisfying ell_1 b_2=ell_2 b_1; do not assume either b_i must be nonzero for arbitrary P,Q if its diagonal defects already vanish. In common-twist constructions a nonzero radical is necessary, though not sufficient. In other constructions the reverse maps may be nonisomorphisms even if both graded terms are simple. The remaining composition and upper-error equations must be solved on the same e. L034 is a target-character negative construction that shows why replacing lines by a collection of simple nonsplit graded objects with a semisimple global endomorphism algebra is not the required coupling. The next useful mechanism is a nonsemisimple relation algebra or two genuinely different graded constituents with trace-invisible reverse maps. A zero common boundary or a nonzero one alone is not sufficient.

| Debt | Completion test |
| --- | --- |
| A3-MIX / MISSING_LEMMA | Exhibit actual graded constituents admitting reverse maps in the trace radical with the cup compatibility of L033, and solve both L030 systems and both upper residuals; or prove a precise obstruction. Target character required for target success. |
| A1 / MISSING_LEMMA | Evaluate both full mixed Ext classes and six ordinary relations on that actual supported object. L034 does not claim ordinary lifts. |
| A2 / UNPROVED_BRIDGE | All-orders transport or adequate alternative after a positive first-order result. |
| G3/G6 / UNPROVED_BRIDGE | Preserve distinct equivariant route and explicit family coverage. |

Trust quartet: proved internally subject to exact-head audit: reverse compatibility and trace-radical criterion, exact higher-rank character construction and its failure for every nonzero contracted symbol. Checked: exact arithmetic, index dimension inequalities, pairwise mixed weights and trace tests by finite regression. Open: simultaneous genuine-RM target object, nonsemisimple construction, full characteristic classes, all-orders transport, G6 and terminal Hodge theorem. External verification: inherited classical Atiyah naturality/tensor formula, abelian index theorem, RR, Kodaira and GRR; independent certification reserved. No novelty or priority claim.

**First executable step:** for a pair P,Q not related by the excluded semisimple common twist, calculate Hom(P,Q⊗L), its pairing with Hom(Q⊗L,P), and the kernel of the linear map (b1,b2)↦ell_1 b_2-ell_2 b_1. If viable, impose both relative operator composition systems and residuals on an actual extension with exact target character. Do not enlarge the L034 family.
