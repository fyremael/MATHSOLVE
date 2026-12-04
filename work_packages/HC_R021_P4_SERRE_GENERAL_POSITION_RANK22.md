# HC-R021-L023 — Exact mixed obstruction rank for the general-position Serre family

| Result status | Internal Solve proof, subject to exact-head review and protected admission |
| --- | --- |
| Restricted claim | The L018 general-position complementary complete-intersection Serre construction has characteristic obstruction rank exactly 22. |
| Support route | Uniform geometric proof, not numerical interpolation or a computation of a huge Ext matrix |
| Dependencies | L006/L007, L018/L019, L020/L022; classical divisor restriction, ampleness, Kodaira/Serre duality |
| Not claimed | All rank-two bundles, non-general-position degenerations, singular or thickened divisor supports, alternate rays, Route G, or a new Hodge case |
| Certification | Not MATHCERT-certified |
| Next | Seek a different object for rank 20, or advance the distinct equivariant route. Do not repeat the excluded general-position Serre search. |

Parent: c4066560032f74bfc12a0c5b4c25e9e173a5b187. Date: 2026-12-04. Spine: HC-R021-P4-A3.

## Object and smallest obstruction

Retain the L018 smooth ample divisor Y in the RM abelian fourfold X, its canonical line bundle L of ambient class S=kD, and the oriented Serre extension 0→O_Y→F→I_Z L→0. Write A_j,B_j for the actual restricted complementary line bundles (tensor notation written additively), with A_j+B_j=L. Let a_j,b_j be their defining sections. The curve Z_j=(a_j=b_j=0) is smooth, and the Z_j are pairwise disjoint. Let A=sum A_j and P=product a_j, a section of A. Write D_j=(a_j=0) as divisors ON Y (these D_j are not the RM blocks of L006). Let D_P=(P=0).

For this result take the additional explicit general-position hypotheses: the small divisors D_j are smooth, reduced, with no common components; every D_j∩D_l is a smooth projective curve (possibly disconnected), and within each D_j the pairwise intersection divisors D_j∩D_l for l≠j have no common irreducible component. It suffices to choose the small divisors with simple normal crossings. These are simultaneous nonempty Zariski-open conditions for the very ample linear systems used in L018: general successive divisors cut the preceding smooth strata transversely, with no intersection of four of them on the threefold. After these choices the large sections can still be chosen with smooth Z_j and pairwise disjoint curves: general b_j cuts D_j transversely; the finite sets Z_l∩D_j for earlier l are avoided by b_j. Those finite sets are indeed finite for general earlier b_l, since D_l∩D_j is a projective curve and b_l can avoid vanishing identically on each component. Thus this is a nonempty general-position subfamily of the original construction. We do not claim arbitrary degenerate small divisors satisfy the proof.

The exact positivity established in L020 is that S-2A is ample (where ambient classes are understood before restriction). In particular all A_j and S-A_j are ample on X, and H^1(Y,A_j)=0 from the restriction sequence on X, using Kodaira and Serre duality in dimension four. All pairwise quotients with class A+A_j+A_l-S are antiample since S-2A is ample and A-A_j-A_l is a sum of the remaining ample classes (possibly zero). This strict inequality is the mechanism.

## Lemma: injectivity of product-section multiplication

The Cartier divisor exact sequence, since Z is a subscheme of D_P, is

    0 → L --P→ I_Z(L+A) → I_(Z/D_P)(L+A)|D_P → 0.

The quotient ideal here is the kernel of O_(D_P)→O_Z. To prove that the induced map H^1(Y,L)→H^1(Y,I_Z(L+A)) is injective, it suffices by the long exact sequence to lift every global section of the quotient ideal to a global section of I_Z(L+A).

Let f be such a quotient section. Restrict to D_j. Since it vanishes on Z_j, and Z_j is the effective Cartier divisor of b_j on D_j, it is uniquely of the form

    f_j = b_j t_j,  t_j∈H^0(D_j,(A+A_j)|D_j).

On W_jl=D_j∩D_l the two restrictions of f agree:

    b_j t_j = b_l t_l.

The restrictions of b_j and b_l have no common zero on W_jl: a common zero would lie in Z_j∩Z_l. Thus at every point where b_l vanishes, b_j is a unit in a local frame and t_j is divisible by b_l. On the complement of the zeros of b_l, division is regular as well. If b_l vanishes identically on a connected component of W_jl, the equality and absence of common zeros force t_j=0 on that component directly. Otherwise t_j/b_l is a global section on that component of

    (A+A_j-B_l)|W_jl = (A+A_j+A_l-L)|W_jl.

This is antiample, hence has no nonzero sections on any projective curve component. Consequently t_j|W_jl=0 in every case. The reduced, pairwise no-common-component intersection divisors W_jl on the smooth D_j imply divisibility by their product: locally their distinct prime factors have order at least one, so the Cartier divisor of t_j contains their sum (equivalently, use the regular local ring or the normal divisor criterion). If t_j is identically zero the same conclusion holds with zero quotient. Write P_j=product_(l≠j) a_l. We have

    t_j = (P_j|D_j) u_j,  u_j∈H^0(D_j,2A_j|D_j).

The exact sequence 0→A_j→2A_j→2A_j|D_j→0 and H^1(Y,A_j)=0 give a lift U_j∈H^0(Y,2A_j) of u_j. Set

    F_lift = sum_j b_j P_j U_j ∈ H^0(Y,L+A).

Every summand vanishes on every Z_l: when j=l it has factor b_l, and when j≠l it has factor a_l. Therefore F_lift belongs to H^0(Y,I_Z(L+A)). Its restriction to D_j is precisely f_j, because all other summands contain a_j. Since D_P is reduced, restrictions to its irreducible components detect sections of its invertible sheaf (and therefore sections of the quotient ideal contained therein). Hence F_lift|D_P=f. This proves the required surjectivity, and the connecting homomorphism from H^0 of the quotient ideal to H^1(Y,L) vanishes. Thus

    P_*:H^1(Y,L)→H^1(Y,I_Z(L+A))

is injective. This statement is independent of the choice of Serre orientation.

## Consequence for the two mixed classes

L022 identifies h_1,h_2∈H^1(Y,L) with independent nonzero multiples of the two RM-block forms under the ambient connecting isomorphism. For any mixed linear combination alpha, vanishing of its actual characteristic class forces P_*h_alpha=0. By the injectivity just proved, no nonzero mixed combination can vanish. Hence the restricted two-dimensional mixed map has rank two, even though we did not compute a full Ext basis.

By L006/L007 and the six actual vanishing relations of L019, the overall rank is at most 22 and at least 20+2=22. Thus

    rank(ob_(i_*F)) = 22

for every member satisfying the stated general-position conditions. The kernel is precisely the span of the six ordinary relations. This answers the L022 rank test uniformly and negatively resolves A3-MIX for this general-position Serre family. It is not a claim that every smooth rank-two representative or special degenerating Serre member fails. It does not use instability or nonsimplicity as a surrogate for an obstruction.

## Pedagogical and resource interpretation

The union of small divisors is a network of surfaces; its edges are their pairwise intersection curves. A section on the network that vanishes on the correction curves has local factors b_j. Agreement on each edge forces another factor, but that quotient would have negative degree, so the section must vanish along that edge. This forces the product of all other small factors on each surface. The remaining pieces have class 2A_j and lift by a single cohomology vanishing. Thus every compatible section already comes from the ambient threefold. The resulting injectivity obstructs the bundle, not just its Chern-character shadow.

This avoids enumerating the >307 billion-dimensional endomorphism lower bound of the arithmetic witness in L020. It is a continuum proof under explicit geometric hypotheses. No explicit Jacobian, sample matrix, random section trial, or finite check is being passed off as a uniform theorem.

## Route disposition and next bounded target

- L018/L019: existence and six ordinary lifts retained.
- L020: nonsimplicity retained; not the reason for failure.
- L021: rational-isogeny bridge retained, conditional on a future algebraicity theorem; global family G6 still open.
- L022: necessary test now evaluated by L023.
- A3-MIX for the general-position Serre family: negative closure, rank 22.
- A1: open for a genuinely different object or special member not covered by the argument. In particular, merely making the previous section systems larger, changing orientations, or sampling general choices cannot succeed.
- A2 remains conditional on an actual positive first-order result. Route G3/G6 is not disposed of.

Next mathematical target: identify a higher-rank smooth-divisor construction not admitting this complementary disjoint complete-intersection product mechanism, or develop an alternative ray/singular support/equivariant construction. For any proposed object, first test the eight actual characteristic relations; if a special degeneration is proposed, establish the relevant relative Ext and obstruction map rather than extrapolating from a general-position failure. No theorem promotion or novelty claim.

**Trust quartet:** Proved internally under stated dependencies: exact injection and rank 22 for general-position L018. Checked: logical passes, protected replay/readback; no numeric matrix is required. Open: remaining direct and equivariant routes, all-orders transport and Hodge target. External verification: imported classical geometry and source identities; independent certification remains reserved.
