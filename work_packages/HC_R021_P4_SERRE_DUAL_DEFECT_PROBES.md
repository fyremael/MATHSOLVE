# HC-R021 L089–L090 — Serre-dual defect probes

Status: internal Solve candidate; not independently certified. Parent 96c9f3c2c4dda806536e9024e30b2d2c49be19df. 2026-12-11.

Scope: prescribed RM fourfold X and target ch(E)=N(D-qH³/6), N nonzero, q>0. The intrinsic divisor pairing works for any locally free J on a smooth ample divisor. No new rank20 object is constructed.

## L089. Nondegenerate ambient Serre core; extra actions are isotropic

Let V=HT²(X), K=ker(c_beta) (dimension8), U=ev_E(V), M=Ext²_X(E,E). Fix an invariant volume on X for the symmetric nondegenerate Serre pairing on M. Its pullback to V is, by multiplicativity and the trace of the exponential Atiyah class in L007, the coefficient of H⁴(O_X) in gamma acting on alpha acting on ch(E), for alpha,gamma in V (up to a common nonzero volume normalization). Here y wedges, t contracts, and the trace takes the component with no remaining holomorphic forms.

The pairing of HT² with the contraction target H_Omega^-2 by this final contraction is perfect: the scalar exterior block pairs with H²(O), the ordinary block with H³(Omega¹), and the bivector block with H⁴(Omega²), each by complementary exterior pairing. Thus by L006 the pulled-back Serre form has rank20 and radical exactly K. This is a statement about the actual trace pairing on ambient actions, not about the full action rank.

For any complement S of K in V, ev_E(S) is a nondegenerate 20-dimensional subspace of M. The intrinsic radical of U is precisely D_E=ev_E(K), contained in ev_E(S)^perp and totally isotropic. If d=dim D_E, the full rank is 20+d and dim M>=20+2d by nondegeneracy of the orthogonal complement. For the weighted control d=2, the two independent defect classes admit dual probes outside U; pairing them only with ambient degree-two actions cannot detect them. In particular dim M<=21 suffices for rank20, but the supported examples do not supply such a bound. On principally polarized X, for simple E, RR gives chi(E,E)=N² q integral(D H³)/3=4N²q(a+b), using ab=1 and D^4=24. Serre symmetry gives dim M=chi(E,E)-2+2 dim Ext¹(E,E). Thus dimension-only search is not useful for the large-N auxiliary controls.

## L090. Intrinsic divisor duality and the missing-probe quotient

Write E=i_*J for a vector bundle J on a smooth divisor i:Y→X, and L=N_(Y/X)=K_Y. Set A=im(i_*:Ext²_Y(J,J)→M). Regular-divisor duality gives i^!E=Li^*E tensor L[-1], with cohomology J in degree0 and J tensor L in degree1. Its canonical triangle is J→i^!E→J tensor L[-1]→J[1]; the first arrow is the adjunction unit. Applying Hom_Y(J,-[2]) and right adjunction gives the exact sequence
    Ext²_Y(J,J) → M --p--> Ext¹_Y(J,J tensor L) → Ext³_Y(J,J).
Hence A=ker p; put B=im p. The map p is the actual normal edge, not merely a trace of a local operator.

The Serre dual of pushforward Ext²_Y(J,J)→M is p under Serre duality on Y. Indeed the left adjoint Li^* to i_* becomes the right adjoint i^! under the two Serre functors: i^! = S_Y Li^* S_X^-1. The counit Li^*i_*J→J is transformed into the projection i^!i_*J→J tensor L[-1] by the divisor formula, with the volume normalization. Adjunction and naturality of Serre duality identify the transpose on degree-two self-morphisms with precisely the projection on the displayed exact sequence (an overall sign is immaterial). Hence A^perp=ker p=A, so A is maximal isotropic, and the induced pairing A × B→C is perfect. Also the product of two intrinsic degree-two extensions vanishes by Ext⁴_Y(J,J)=0, confirming isotropy.

For any alpha in K with p(ev_E(alpha))=0, its residual belongs to A. Its perfect-pairing functional on B kills p(U) by L089. Therefore it is an element of (B/p(U))*; this is an injection on the entire subspace D_E intersect A. In particular if B=p(U), every such residual vanishes. More generally the rank20 test is exact: first verify p(ev_E(K))=0 on the actual object, then pair the eight actions with lifts of a spanning set of B/p(U). All vanish iff rank20. Lifts exist by definition of B, and the functional is independent of lift because A is isotropic. When the six ordinary directions already lift, only the two mixed actions need testing.

This supplies a concrete intrinsic test complementary to the high-negative source identity of L081/L087. Compute B using the actual connecting map of the truncation triangle, p(U) using actual ambient actions, and the remaining dual probes on Y. No claim that B=p(U) for a current candidate, that the weighted spinor's normal edge vanishes, or that normal-edge vanishing alone implies full mixed vanishing. No transfer of positive-ray data to a negative secant. The next objective is to realize both identities on a different supported exact-character J. Prescribed q, rank20, L021, Route G, all-orders and family coverage remain open. The finite replay checks exterior trace rank/radical and exact rational pairing arithmetic, not independent verification of the geometric proof.
