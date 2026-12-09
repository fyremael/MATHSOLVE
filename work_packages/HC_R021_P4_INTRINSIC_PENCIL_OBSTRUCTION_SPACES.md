# HC-R021-L057–L059 — Intrinsic pencil obstruction, polar lifting and the final jet map

Status: internal Solve research subject to exact-head adjudication; not MATHCERT-certified.
Parent: bba249212312bd952b2d178ad9c67ed97b2c0f5e. Date: 2026-12-09 UTC (2026-12-08 Pacific). Spine HC-R021-P4-A3.
Scope: rank-two pencils of L055/L056 on a smooth ample threefold Y in the genuine RM abelian fourfold X. No block-scalar NS assumption. L057/L058 exact dual tests apply to arbitrary smooth connected Z with a basepoint-free two-generator line Q, B=[Z]=2A; splitting and lower bound require sufficiently positive A=mD|Y for fixed normalized rank-two G. L059 exact jet test applies without positivity beyond smoothness. No new simultaneous nonzero-character pencil, full mixed vanishing or certification.

## L057. Pointwise residue obstruction and relative cohomology

Write K=K_Z=L(B)|Z, q=(q1,q2), Q=p*O(1), k=(-q2,q1)^t. Here k in this local pencil notation denotes the column of generators, not the integer in S=kD. The basepoint-free Koszul sequences are

    0→K Q^-2→(K Q^-1)^2 --mu--> K→0,
    0→O_Z --k--> Q^2_direct_sum --q--> Q^2_tensor→0.

The pointwise condition q s=-sigma for s in H0(K Q^-1)^2 is exactly membership of sigma in im mu. Serre duality identifies (coker mu)^* with the canonical space

    W_p=ker[H2(O_Z) --q^t--> H2(Q)^oplus2].

Signs or exchanging the two generator coordinates in the second Koszul sequence do not affect this kernel. Equivalently W_p is the image of the boundary H1(Q^2_tensor)→H2(O_Z) in the second sequence. Thus both pointwise residues exist iff both sigma_i annihilate W_p under the canonical Serre pairing. This tests two specified displacements, not surjectivity of mu.

Suppose now Z is a smooth determinant of M:V=G(-A)→O_Y² with fixed actual G of rank two, det G=O, A=mD sufficiently positive, as in L055/L056. The graph of p is the zero locus of the section q M of V*⊠O(1) on Y×P1. This identifies the graph scheme-theoretically: at a rank-one point of M the unique quotient row is its left nullspace, and the incidence has local equations equivalent to z=0 and the row coordinate equation (diagonal normal form). Its Koszul resolution is

    0→O_Y(-2A)⊠O(-2)→V⊠O(-1)→O→O_graph→0.        (G)

The map p is nonconstant for sufficiently large A by the fiber class A²+c2(G) paired with an ample divisor. Every fiber is a Cartier curve on the smooth surface, hence flat over the nonsingular curve base (local uniformizer nonzero divisor). Each fiber is also a regular codimension-two zero scheme of a section of V* on Y; its Koszul resolution is the restriction of (G). For sufficiently large A, H^j(O_Y(-2A))=H^j(V)=0 for j<3 by Serre duality and vanishing. The fiber Koszul resolution then gives H0(O_F)=C for every fiber, including nonreduced fibers; in particular p_*O_Z=O, and E=R1 p_*O_Z is locally free by cohomology and base change, since the arithmetic genus is constant and h0=1. All ranks and genus use the arithmetic genus, not an assumption of smooth fibers.

Apply relative hypercohomology along Y×P1→P1 to (G), with columns -2,-1,0. In total degree one only H1(O_Y)⊗O and the subquotient of H3(O_Y(-2A))⊗O(-2) can survive. The former survives unchanged (incoming d2 from H2(O_Y(-2A))=0, no other incoming or outgoing). The latter is a subbundle or coherent subsheaf of H3(O_Y(-2A))⊗O(-2), obtained as kernel of d1 and d2, with no incoming differential. Hence

    0→W⊗O→E→J→0,     J embeds in H3(O_Y(-2A))⊗O(-2).

Here W=H1(O_Y) has dimension four. J is torsion-free on P1 and thus locally free. Its Birkhoff–Grothendieck summands have degrees <= -2, since any O(a) with a>-2 has no nonzero map to O(-2). The extension splits because Ext1(O(-a),O)=H1(O(a))=0 for a>=2. Therefore

    E ≅ O^4 ⊕ direct_sum_(a>=2) O(-a)^n_a.           (S)

No semipositivity theorem or assumption on smoothness of every fiber is needed. Leray and the projection formula identify H2(O_Z)=H1(P1,E), H2(Q)=H1(E(1)), and H1(Q^2_tensor)=H0(E(2)) (since H1(O(2))=0). The Koszul boundary in L057 is, in these identifications, the base Euler-sequence connecting homomorphism H0(E(2))→H1(E). One may alternatively use the kernel description directly: multiplication by both base coordinate sections on H1(O(-a)) has zero common kernel for a>=3, by Serre duality on P1 and the surjectivity of H0(O(a-3))^2→H0(O(a-2)); for a=2 the entire one-dimensional H1 is killed. Thus W_p is precisely the contribution of the O(-2) summands to H1(E). Its dimension is n_2. The subspace W_p is canonical even though a splitting is not.

Let C=c2(G) and S=kD|Y. Fiber class j_*b=A²+C by L056; by adjunction its arithmetic genus g=1+integral_Y (S+2A)(A²+C)/2. Rank E=g. The exact ample restriction sequence for Z, Kodaira and Serre duality give p_g=h2(O_Z)=6+h0(L(2A))-h0(L). On Y, c1(T_Y)=-S,c2(T_Y)=S², integral S³=24 k^4, chi(L)=k^4 and h0(L)=k^4+3 since h1(L)=6,h2(L)=4,h3(L)=1. Riemann–Roch and Kodaira give

    p_g=3+integral_Y (4 A³/3+S A²+S² A/3).

By (S), g-4=sum n_a, p_g=sum (a-1)n_a. Hence

    n_2 >= 2(g-4)-p_g
        = integral_Y (2 A³/3-S² A/3+(S+2A) C) - 9.       (N)

The lower bound grows cubically in m for fixed G. This applies to both known controls when the same normalized G is fixed and its presentation class increases. In particular even the zero-Chern actual-operator pencil has a large nonzero multiplication cokernel for large A: its sigma_1,sigma_2 annihilate that space by L055, not because mu is surjective. The exact-character auxiliary-ray control has the same lower bound with its C; no claim that its sigma_i do or do not annihilate W_p. The bound does not exclude either displacement and does not determine the splitting of a specific pencil.

## L058. Exact dual global polar-lifting test

Set H=H0(K Q^-1)^oplus2, mu(s)=q s. For any column s in H define gamma(s)=s q-(mu(s)/2)I_2, a trace-free K-valued matrix on Z. The residue prescribed by L048 for rank r=2,d=1 is rho=gamma(s) with mu(s)=-sigma. Define

    beta:H→sl2⊗H1(Y,L), beta(s)=partial gamma(s),

where partial is the connecting map of 0→L→L(B)→j_*K→0 entrywise. Thus both pointwise residue and global polar lifting along a symbol are equivalent to -sigma∈mu(ker beta). If beta(s)=0, exactness lifts gamma(s) to a section of sl2⊗L(B), interpreted as the meromorphic coefficient with at most simple poles. Trace-free lifting is legitimate because sl2 is a direct summand in characteristic zero. No first-jet inference.

The transpose of beta for Serre duality on Y,Z and the nondegenerate trace form is, up to the common connecting sign, A0↦q(A0|Z), where A0∈sl2⊗H2(Y,O_Y). This follows from trace(gamma(s) A0)=q A0 s since A0 trace-free, and the duality between boundary on L(B)|Z and restriction on O. The transpose of mu is x↦q x for x∈H2(O_Z). Consequently the exact obstruction space for globally liftable residues is

    W_p^lift={x∈H2(O_Z): q x=q(A0|Z)
                         for some A0∈sl2⊗H2(Y,O_Y)}.    (D)

Indeed annihilator of mu(ker beta) is the inverse image under mu* of im beta*. Both displacements must annihilate this same space, and that condition is necessary and sufficient for the existence of two globally liftable residues on the same pencil (the two lifts may be chosen independently). W_p⊆W_p^lift, and dim(W_p^lift/W_p)≤18 since dim H2(O_Y)=6 and dim sl2=3. No claim of equality or independence of these extra constraints.

Equivalently, after choosing any pointwise solution s0, the freedom is s=s0+k w with w∈H0(K Q^-2). The obstruction beta(s0) can be removed iff it is in the image of w↦-beta(k w). Its dual test uses the kernel of

    sl2⊗H2(Y,O_Y)→H2(Z,Q²),       A0↦q(A0|Z) k.        (A)

The polynomial q A0 k is b0 q1²−2a0 q1q2−c0 q2² for A0=[[a0,b0],[c0,-a0]]. Under (S) and Leray, (A) is multiplication by quadratic base sections on the ambient subspace of H1(E). The summands O(-2) and O(-3) do not contribute to H1(E(2)); summands O(-a), a>=4 can contribute. This identifies the ambient lifting obstruction separately from the intrinsic degree -2 pointwise obstruction. The exact condition retains the actual restriction of ambient cohomology, not merely the splitting multiplicities. For L055 the lifted residues exist by the known operators. For L056 the full mixed failure does not by itself determine (D) or the contracted Atiyah class. No assertion that lifting already implies first-jet regularity.

## L059. The remaining first-jet map is a determinant-preserving variation

Use the actual inclusion M:V→O², with det M=z a section of O(B) after choosing det V≅O(-B). Locally the divisor equation z and trivializations of L may vary; the formulas describe global twisted sheaves. Identify End(V) and End(O²) meromorphically by M off Z. Define T as the sheaf of trace-free meromorphic coefficient differences that satisfy the homogeneous residue condition of L048, twisted by L. In an adapted original frame with M=diag(z,1), these are exactly matrices

    [ a  b ]
    [ c/z  -a ],

with regular L-valued coefficients. This follows from zero diagonal residues and zero upper-right residue; lower-left may have a simple pole. Thus T identifies with the kernel

    0→T→Hom(V,O²)⊗L --det'--> L(B)→0,

where det'(N)=tr(adj(M)N) is the determinant derivative (equivalently z tr(N M^-1)). This map is a surjective sheaf map because M has rank at least one at every point, and local normal form verifies the kernel via C=N M^-1. The definition is invariant under changes of V-frame and trivialization of det V. In particular the space of differences between any two globally lifted polar coefficients for a FIXED displacement is H0(T), with no first-jet condition yet. It is a finite space of actual infinitesimal variations N of M with zero derivative of determinant, twisted by L, not arbitrary matrix sections on Z.

The normalized first-jet defect lies in H0(Z,Q² L|Z). More explicitly the transformed coefficient in the V frame has only a possible upper-right simple pole after the prescribed residue cancellation. Its residue is a map from ker(q)=Q^-1 to Q(-B) tensored with K_Z=L(B)|Z, hence a section of Q² L|Z. The identifications follow from restricting the elementary transform sequence: 0→Q(-B)→V|Z→Q^-1→0. For differences C=N M^-1 in T, its defect in this line is the map Q^-1→Q L induced by q N|Z on V|Z (it kills Q(-B) because det'(N)=0). Locally N=[[za,b],[c,-a]], so the defect is b mod z. Thus one has the exact sequence of sheaves

    0→End_0(V)⊗L→T --jet--> j_*(Q² L|Z)→0.            (J)

Surjectivity is checked locally by arbitrary upper-right coefficient b, and the kernel is exactly regular projective endomorphisms in the transformed frame. The global statement for a given symbol is now: choose any globally lifted residue (if it exists by L058); let its first-jet defect be tau in H0(Q² L|Z). Both global lifting and actual projective operator existence hold iff tau belongs to im[H0(T)→H0(Q² L|Z)] (sign irrelevant to image). Its coset is independent of initial choice. No integrability is imposed. This gives an exact three-stage linear test for each symbol on the SAME fixed pencil, with a canonical pointwise obstruction, finite ambient lifting test, and determinant-preserving jet correction. The global first-jet defect is a residue of a meromorphic projective operator on V, so its trace-free coefficient transforms tensorially despite local connection terms; the affine defect and homogeneous map are intrinsic.

In particular for the positive zero-discriminant L055 pencil, both defects have zero coset because actual operators are known. This is a consistency control, not an independent nonzero-character construction. For a target pencil the three tests are not inferred from its characteristic data. The exact full mixed Ext relations and six ordinary relations remain separate.

## Continuation and trust quartet

L057 identifies the pointwise obstruction precisely with degree -2 relative cohomology and proves a growing lower bound on its dimension for sufficiently positive determinant presentations. Large multiplication cokernel is compatible with actual two-symbol residues: the special displacements, not all canonical sections, must annihilate it. L058 computes the additional global lift obstruction, of relative dimension at most 18, using actual ambient restriction. L059 identifies the final jet freedom with determinant-preserving variations of M. Next: construct a new target pencil, or vary the auxiliary exact-character family while evaluating these three maps on the same object. In particular seek simultaneous annihilation of W_p and W_p^lift by both normal displacements and vanishing final jet cosets; do not optimize surjectivity of mu or increase rank. No claim of having evaluated these maps on an explicit Jacobian target or changed L023 full mixed failure. Full eight characteristic relations, L021, Route G and all-orders/family obligations remain. Classical inputs Koszul resolution, Serre duality and vanishing, relative hypercohomology, cohomology/base change, Birkhoff–Grothendieck, adjunction and GRR. Exact finite arithmetic and local matrix checks separately; not independent certification.
