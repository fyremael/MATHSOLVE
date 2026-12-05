# HC-R021-L035/L036 — Nilpotent reverse-map realization and the subquotient composition obstruction

| Field | Result status |
| --- | --- |
| Result status | Internal Solve continuum results, subject to exact-head adjudication |
| Scope | Genuine quadratic RM fourfold X, smooth ample Y with even class S=kD, L=K_Y, M²=L actual ambient half-normal line; L030–L034 |
| Positive result | Actual nonsemisimple graded constituents with independent nonzero trace-radical reverse morphisms satisfying ell1 b2=ell2 b1; can simultaneously arrange exact supported secant character for every integral q>0 |
| Negative result | For common half-normal twists of a two-level extension, simultaneous operators with reverse maps annihilating the upper subbundle and factoring through the lower quotient are impossible. The explicit exact-character nonsemisimple family is excluded for every outer extension. |
| Not claimed | Simultaneous partial connections, six ordinary lifts of the exact-character family, full mixed classes, exact obstruction rank, arbitrary nilpotent or distinct-constituent exclusion, all-orders transport, Hodge theorem, certification |
| First executable step | Find graded constituents for which admissible radical maps do not all factor through one common two-step subquotient, or distinct graded objects; test the subquotient conditions before solving L030. |

Parent: 50f015f9efb54e75867c83ba8cc1a15de4fcc305. Date: 2026-12-05. Spine HC-R021-P4-A3.

## 1. Canonical relational question

The terminal target HC-R021-A8-CM4-C2 remains rational algebraic cycle-class surjectivity on the fixed Hodge-generic CM/Weil component. L033 eliminates the shared outer extension e from the cup compatibility equation of its reverse maps. We now ask whether the surviving trace radical is geometrically nonempty and whether its maps can actually cancel the diagonal Atiyah defects. We distinguish three levels: actual compatible morphisms; actual projective partial operators; full characteristic vanishing on a target-character supported sheaf. The first is established below, the second fails in the constructed family, and the third remains open. No numerical matching or abstract matrix example is a substitute for an actual bundle.

## 2. L035 — A geometric realization of compatible radical maps

Let G0 be the actual L031 rank-two bundle with extension class f=h1 (nonzero), where h1=v1 contraction c1(M), in
    0→M→G0→M^-1→0.
Its determinant is trivial. Every endomorphism preserves M because Hom(M,M^-1)=H⁰(L^-1)=0. Its two diagonal scalars must coincide by functoriality of the nonzero extension class. Therefore
    H⁰(End G0)=C Id ⊕ H⁰(L)
with the second summand interpreted as endomorphisms j s p, where j:M→G0, p:G0→M^-1 and s:M^-1→M is a section of L. Products of any two such endomorphisms vanish because p j=0. Thus the second summand is the Jacobson radical and is precisely the trace radical. The algebra is nonsemisimple.

Take P=G0⊗M, Q=G0⊗M^-1, so Q⊗L=P. Each such radical endomorphism supplies a reverse map b:P→Q⊗L. Take independent nonzero sections s1,s2∈H⁰(L) (ample L and the four independent normal-displacement sections ensure dimension at least two). The actual b1,b2 are linearly independent and trace-invisible. In H¹(End G0⊗L) their normal-line cup products ell_i b_j factor through the upper Hom line L², whose first cohomology vanishes by Kodaira. Consequently
    ell1 b2=ell2 b1=0.
This is an actual positive geometric control for the L033 necessary compatibility equation on genuine RM, not merely an algebra model. Any outer extension e∈H¹(End G0⊗L) is locally free; nonzero e exists from the direct scalar summand H¹(L). The equations above alone do NOT give the operators.

## 3. The subquotient composition test

We prove a general conditional obstruction for common half-normal twists of a two-level inner extension. Let U,W be nonzero constant multiplicity spaces of dimensions p,w, n=p+w. Write
    A=M⊗U, B=M^-1⊗W,
    0→A --j→G --p_G→B→0,
    f∈H¹(L)⊗Hom(W,U).
A common ambient line twist R of both A and B makes no difference to this argument: it cancels in common-trace normalization and in the Hom bundles. Use P=G⊗M, Q=G⊗M^-1 and any outer extension V of Q by P with class e∈H¹(End G⊗L). Suppose a projective partial operator of symbol v exists on V, and its identified reverse map b∈H⁰(End G) satisfies b j=0 and p_G b=0. Thus b factors through B→A, not merely being nilpotent. This hypothesis is essential. Put ell=v contraction c1(L).

The common trace normalization is c1(V)/(2n)=c1(G)/n=(p-w)c1(L)/(2n). The two L030 diagonal equations are
    h_P+e b=0, h_Q-b e=0.
Precompose the first with j (using the half-normal twists to identify domains). Because b j=0, naturality forces the scalar class
    alpha ell j=0 in H¹(Hom(A,G)⊗L),
    alpha=1-(p-w)/(2n)>0.
Postcompose the second with p_G. Because p_G b=0, naturality similarly forces
    -gamma ell p_G=0 in H¹(Hom(G,B)⊗L),
    gamma=1+(p-w)/(2n)>0.
These follow by Atiyah naturality for the inclusion and quotient, and the fact that the upper line in P is L and the lower line in Q is L^-1. They do not assume that the outer partial operator preserves either inner subbundle.

The two Hom exact sequences induced by the inner extension are
    0→End(U)⊗L→Hom(A,G)⊗L→Hom(U,W)⊗O_Y→0,
    0→End(W)⊗L→Hom(G,B)⊗L→Hom(U,W)⊗O_Y→0.
The connecting maps from their constant global Hom(U,W) spaces to H¹(L)⊗End(U) and H¹(L)⊗End(W) are respectively f C and ±D f, up to convention, by composition with the inner extension. Exactness therefore requires constant maps C,D:U→W with
    f C=alpha ell I_U,    D f=gamma ell I_W
after absorbing an irrelevant sign into D. These are new necessary subquotient relations independent of the outer e, the upper residual and the choice of the upper reverse map b. If ell≠0, apply a linear functional lambda:H¹(L)→C with lambda(ell)=1. Then lambda(f)C=alpha I_U, D lambda(f)=gamma I_W. The first forces p≤w, the second w≤p. Hence p=w and lambda(f), C, D are isomorphisms. The first equation then gives f=ell⊗T for an invertible constant T. Since ell1 and ell2 are independent, the same nonzero f cannot satisfy the necessary conditions for both pure Hamiltonian symbols. If f=0 the equations themselves already fail. This proves the obstruction for all p,w, whenever both reverse maps have the stated strictly upper factorization. It does not exclude radical maps with nonzero diagonal components on a filtration, several independent images/kernels, or distinct objects P,Q.

For G0 in section 2, the trace-radical requirement of L033 forces both reverse maps to have exactly this strictly upper form. Therefore no choice of outer extension e gives simultaneous partial operators. Even the actual nonzero compatible pair exhibited above cannot be completed to such operators. This failure is stronger than merely failing the upper residual: the diagonal equations already fail.

## 4. L036 — Exact-character test with nonsemisimple graded constituents

We now arrange the exact prescribed secant character in an actual family that passes L033's reverse-map test. This separates the subquotient obstruction from numerical mismatch and the earlier semisimple-algebra obstruction. It is a bounded negative construction, not a claim that the target has been realized.

Use L034's notation H=aD1+bD2, a+b=T≥47, ab=1, a>b; define A_+=T²-2T-7, A_-=T²+2T-7. Fix any integral q>0, choose even k≥4 with k²>A_+q/4 and s integer >k/4, and define B_+=s[(T+1)D-2H], B_-=2s[-(T-1)D+2H]. The identity -DB²=(A(B)D³+J(B)H³)/3 gives coefficient pairs (s² A_+,4s²) and (4s² A_-,-16s²). Set
    w_-=(7k²/4-A_+q/4)/(4s²(A_++A_-)),
    w_+=q/(4s²)+4w_-,
    w_0=1-w_+-w_-.
The two equations are
    sum w_j A(B_j)=7k²/4,
    sum w_j J(B_j)=q,
with B_0=0. The weights are positive: the first two by the k inequality, and w0>0 because min(A(B_+),A(B_-))>7k²/4 (s>k/4, A_+>28). Clear denominators by m, m_j=m w_j. Take actual line bundles O_X(B_j) and restrict them. Form the bundle
    G = direct sum over j=+, -, 0 of [(G0⊗O_Y(B_j))⊕(G0⊗O_Y(-B_j))]^(⊕m_j).
For j=0 this means 2m0 copies of the same G0. Its rank is n=4m, det G trivial, ch₂(G)=2 sum m_j B_j² + m S²/2 and ch₃(G)=0 on Y. These follow from ch(G0)=exp(S/2)+exp(-S/2) and cancellation of odd terms in paired twists. Hence the two equations give
    -i_*ch₂(G) = n S³/6 + n kq H³/6.
Indeed -S sum w_j B_j²=(7S³/12)+(kq/3)H³, so multiplying by 2m and subtracting m S³/2 gives the displayed identity.

The five midpoint classes 0,±B_+,±B_- are pairwise distinct with mixed-sign differences; in fact the absolute values of BOTH RM weights of each difference are >k. For verification, a∈(T-1,T), b∈(0,1). B_+ has negative first weight with magnitude >s(T-3), positive second >s(T-1). B_- has positive first >2s(T-1), negative second magnitude >2s(T-3). Orient -B_+ and B_- in the positive-first direction. Their difference B_-+B_+=s[(3-T)D+2H] has positive first >s(T+1), negative second magnitude >s(T-5). All sums or doubles with the same orientation increase the absolute weights. Thus every distinct difference has both magnitudes >s(T-5)>k. Adding 0 or ±S leaves mixed sign. Between any of the two line constituents in one midpoint twist and either in a distinct midpoint twist, the difference is exactly one of these mixed classes plus 0 or ±S. As in L034, the ambient even-index theorem and restriction sequence give no H⁰ of these differences. By the two filtrations there are no Hom between distinct midpoint twists. Within each isotypic block the global algebra is a matrix algebra over H⁰(End G0)=C⊕H⁰(L); its radical consists of strictly upper maps on the inner two-level filtration (matrix entries in the square-zero ideal). The total algebra is the product of these blocks; it is nonsemisimple. Both reverse maps in any hypothetical simultaneous operators must be in this radical by L033. Conversely we can explicitly choose two independent such maps (supported for instance on the B0 block, or choose the same two upper sections on all copies in all blocks), and the cup products ell_i b_j vanish because each upper Hom cup factors through H¹(L²)=0.

Use P=G⊗M, Q=G⊗M^-1, any outer extension V of Q by P, F=V⊗M, E=i_*F. Nonzero outer extensions exist by the scalar direct summand as above. With r=2n and N=rk, additivity gives det V trivial, ch₂(V)=2ch₂(G)+n S²/4, ch₃(V)=0. The half-normal GRR multiplier 1+S²/24+... yields exactly
    ch(E)=N(D-q H³/6),
including the vanishing degree-four and degree-eight components, by the pushed ch₂(G) identity. There is no square scaling of q. The bundle is an actual higher-rank geometric construction, not a virtual class.

**Why every outer extension still fails.** Because G is a direct sum by midpoint and the reverse maps are radical and block diagonal, restrict the diagonal equations of L030 to the B0 block (inclusion and projection). The diagonal block of the product e b only uses the diagonal block of e and likewise for b e; off-diagonal outer extension components cannot help. The common trace subtraction is zero because det G trivial. The B0 block is a two-level inner extension with U=W=C^(2m0), f=h1⊗I. Its two radical reverse maps factor through its upper and lower subquotients. The test in section 3 applies (the block trace normalization is also zero). It would force f to be proportional to ell2 as well as ell1, impossible. Thus the actual prescribed-character family, despite its viable independent radical maps satisfying L033, has no simultaneous projective partial operators for any e. This is a negative result under the specific common-twist and two-level hypotheses. It does not compute exact full characteristic rank or six ordinary lifts. The arbitrary e allowance includes off-diagonal e.

Numerical witness T=47,q=1,k=24,s=7 gives m=863184, (m_+,m_-,m0)=(6328,481,856375), r=6905472. This is an exact arithmetic existence witness, not a proposed dense matrix computation or explicit Jacobian. The geometric existence proof is uniform.

## 5. Next finite construction target

We have now proved nonempty compatibility of actual trace-radical maps even with the target character. What fails is their common factorization through one two-step filtration. The next search should no longer increase these multiplicities or use copies of the same inner relation. Seek distinct graded constituents or a genuinely multi-level nonsemisimple relation algebra, with radical maps whose kernels and images do not force the same scalar inner extension to absorb both independent normal classes. Compute the induced subquotient compositions and the actual L030 upper residuals; no operator is inferred from passing L033. Test full mixed and six ordinary characteristic classes only on actual candidates. L021 and distinct Route G remain intact. No all-eight representative, no all-orders transport, no independent certification.

Trust quartet: proved internally subject to role-scoped exact-head adjudication: actual compatible radical maps and subquotient test L035, exact-character compatible-map family and negative operator disposition L036. Checked: exact rational arithmetic, mixed-weight inequalities, scalar/matrix constraints and graph replay. Open: actual simultaneous genuine-RM target, full characteristic classes, all-orders and family coverage, terminal Hodge theorem. External verification: classical Atiyah naturality and connection/extension interpretation, e.g. Atiyah class of a module, https://openmaths.org/courses/cotangent-complexes-and-deformations-in-ringed-topoi/the-atiyah-class-of-a-module.html (inspected 2026-12-05), classical Kodaira, abelian index theorem and GRR; separate certification required. No priority claim.
