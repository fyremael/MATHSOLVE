# HC-R021-L046–L048 — Normal-line cancellation sectors and the elementary-transform first-jet test

Status: internal Solve research subject to exact-head adjudication; not MATHCERT-certified.
Parent: f49ea2a00c469d0c62c69fbe593c87f97cea09e4. Date: 2026-12-07 UTC. Spine: HC-R021-P4-A3.
Scope: the genuine quadratic RM fourfold X and smooth ample divisor Y of class S=kD, L=K_Y=O_Y(S), symbols v1,v2 of L016. L046/L047 and the exclusion in L048 assume explicitly that NS(X)_Q is block-scalar in the two RM planes. This holds if the Rosati-symmetric rational endomorphism space is exactly the real quadratic field; it is NOT inferred merely from real multiplication or from L045. The exact first-jet criterion in L048 does not require this NS hypothesis. No general non-scalar bundle exclusion, positive target representative, full mixed Ext evaluation, six ordinary lifts, rank 20, transport, Hodge theorem or certification.

## 1. Canonical relation and the transfer question

L044/L045 realize nonzero-character simple paired objects on an irrational RM product using extra primitive divisor classes. The actual source still needs a higher-rank substitute. Rather than increase the depth of a normal-line tower, ask which geometric relations can contribute to diagonal cancellation at all. For a two-level extension with arbitrary split line constituents, the relation is a product of an extension class and a reverse morphism. We first determine its possible support exactly; then take a trace on each sector. We separately obtain a necessary and sufficient local-to-global operator test for non-horizontal elementary transforms, and an exclusion of a broad class of actual quotient data on the block-scalar source.

## L046. The line cancellation selection rule

By weak Lefschetz and the exponential sequence, Pic(X)→Pic(Y) is an isomorphism (H¹(O) and integral H² are isomorphisms). Thus lift any line T on Y uniquely to a line on X, using the same notation. A nonzero rational block-scalar class has both real block weights nonzero: the two weights are Galois conjugates because the real quadratic spectral projectors are conjugate and the original class and D are rational. Equivalently a rational block-scalar class supported in just one of the two conjugate blocks must vanish. The abelian index theorem therefore places the cohomology of every line of nonzero numerical class in degree 0, 2 or 4, according to its two nonzero weights, each repeated twice. Nontrivial numerically trivial lines have no cohomology. In particular H¹(X,T)=H¹(X,T^-1)=0 whenever T is not the trivial line.

Claim:

    H¹(Y,T) != 0 and H⁰(Y,L T^-1) != 0
        imply T=O_Y or T=L as actual line bundles.       (S)

Proof: if T is not trivial, use the restriction sequence for O_X(S) T^-1. Its kernel on X is T^-1. Since H¹(X,T^-1)=0, every section of L T^-1 extends to X. A line with a nonzero section on an abelian variety is nef, and if its block-scalar numerical class is nonzero it is nondegenerate, hence ample (both weights positive). If its class is zero, a nonzero section forces it to be actually trivial by positivity of an effective divisor. In the ample case T(-S) is antiample; H²(X,T(-S))=0. Along with H¹(X,T)=0, the restriction sequence then gives H¹(Y,T)=0. In the trivial case O_X(S) T^-1=O_X, so T=L. This proves (S), including Picard-zero twists. Both exceptional pairs really have nonzero factors: H¹(O_Y)=W=H¹(O_X), H⁰(L) contains normal sections, H¹(L)=Lambda² W and H⁰(O_Y)=C. For T=O the product of e in W with a section of L is, under the normal boundary isomorphism H¹(L)→H²(O_X), wedge multiplication of e by the image of the section in W. This is the exact normal connecting formula L016/L039, by cup naturality. All statements use the actual line isomorphism type, not just its numerical class.

## L047. Trace-sector obstruction for arbitrary split line constituents

Let 0→P→V→Q→0 be any locally free extension, where P and Q are arbitrary finite direct sums of line bundles on Y, with repetitions allowed. Write their labelled summands as P_a,Q_b, and all r constituent first Chern classes as c_j, with mean cbar=(sum c_j)/r. No ordering, semistability, sign of differences, common pair of line types or restriction on extension class is assumed. For a nonzero symbol v in span(v1,v2), set h_v(c)=v contraction c in H¹(L). Under the NS hypothesis, h_v is injective on rational divisor classes: the two pure symbol images are nonzero common-normalization multiples of the two independent within-block exterior classes times the corresponding block weight. Even if only one symbol coefficient is nonzero, a rational class with that weight zero is zero by Galois conjugacy.

If the trace-free contracted Atiyah class of V vanishes, L030 gives b:P→Q⊗L and diagonal equations

    h_P+e b=0,   h_Q-b e=0,

where h_P,h_Q on each constituent are h_v(c_j-cbar) times its identity. Entries e_ab and b_ba can both be nonzero only if their line difference P_a Q_b^-1 is O or L, by L046. Partition the entire labelled list of summands of P and Q into sectors of Pic(Y)/<L>, where <L> is the infinite cyclic subgroup of powers of L. This is a finite partition of the actual list. Take the trace of the P and Q diagonal equations over all constituents of a sector and add. Every nonzero product from e b has a matching product from b e in the same sector, with opposite sign, since the two factors have cohomological degrees one and zero and are line-valued. Cross-sector products vanish by (S); off-diagonal matrix entries do not enter the trace. Thus for every sector C,

    h_v(sum_(j in C) c_j - |C| cbar)=0.

Rational injectivity forces each sector's mean to be cbar. Within a sector all line differences are integral multiples of S, so every c_j-cbar is a rational multiple t_j S, regardless of sector, and sum t_j=0. Additivity of Chern character gives the exact discriminant identity

    Delta(V)=c1(V)^2-2r ch₂(V)=-r sum_j (c_j-cbar)^2
            =-r (sum_j t_j²) S²|Y.

In particular its ample degree is nonpositive, strictly negative unless all numerical classes coincide. This excludes a normalized bundle with the required L015 pushed discriminant r² S³/12+r N q H³/3 (strictly positive ample pairing), even for ONE nonzero contracted Hamiltonian symbol. It excludes all extensions with split line subbundle and split line quotient in the stated NS regime, even when each has arbitrarily many different twists, with arbitrary cross-sector e. It does not assert such extensions cannot admit operators with zero or negative discriminant, or that all filtrations with three or more nonsplit levels reduce to one such extension. No assertion about an individual full mixed class or ordinary lift.

## L048. Exact first-jet test for a non-horizontal elementary transform

Let Z be a smooth connected effective divisor in Y of class B, with inclusion j. Take any actual surjection q:O_Z^r→Q, Q locally free of rank d, 0<d<r, and V=ker(O_Y^r→j_*Q). V is locally free, det V=O_Y(-dB). No horizontality is imposed on this sequence. For a symbol v, represent it in a local frame of L by the derivation delta. Outside Z the trivialization of O^r identifies V with O^r, so a projective partial operator is uniquely represented there by delta+C with trace-free zero-order matrix C, in the fixed trivial frame. The following is an exact affine-linear test.

There must exist a global section C of End_0(O_Y^r)⊗L(B), viewed as a meromorphic coefficient matrix with at most a simple pole along Z. Locally take an equation z=0 and a holomorphic invertible matrix g whose first d columns give a quotient basis on Z and remaining columns a basis of ker q. Such frames exist by local lifting of the quotient basis. The V-frame is g P with P=diag(z I_d,I_(r-d)). Put C'=g^-1 C g+g^-1 delta(g) in the local L frame and R=z C'. A projective partial operator on V exists iff the following local linear conditions hold:

    R_11 = -(1-d/r) delta(z) I_d mod z,
    R_22 = (d/r) delta(z) I_(r-d) mod z,
    R_12 = 0 mod z²,
    R_21 unrestricted.                                      (J)

Indeed in the V-frame the coefficient is P^-1 C' P+P^-1 delta(P). Its diagonal blocks are C'_11+(delta z/z) I_d and C'_22, its upper right C'_12/z, lower left z C'_21. Its trace is d delta z/z plus the regular trace of g^-1 delta(g); projective holomorphicity means the trace-free part is regular, precisely (J). Conversely those conditions make the trace-free part regular in each V-frame; the meromorphic projective operator on the complement therefore extends across Z. Conversely any such projective operator, written in a local V-frame with regular trace-free coefficient, conjugates to the trivial frame off Z with at most a simple pole after removing its scalar trace (the conjugation by P and its derivative have at most simple poles). Uniqueness of the normalized coefficient in the trivial frame glues it to a global section C. This proves the iff, independent of choices of frames or equations. The symbol and L-twist are fixed throughout; it does not impose flatness or commutation. For both symbols solve two such systems on the SAME quotient data. Conditions can be evaluated as restrictions of finite-dimensional section spaces to Z and its first infinitesimal neighborhood; the second-order divisibility of R_12 is essential.

The zeroth-order residue consequence is intrinsic. Let sigma_v be the normal displacement delta(z)|Z, a section of L(B)|Z. The polar residue R|Z acts by (d/r) sigma_v on ker q and by -(1-d/r) sigma_v on Q. Subtracting the scalar (d/r) sigma_v leaves a map killing ker q, hence factoring as a twisted map s:Q→O_Z^r⊗L(B) with

    q s = -sigma_v Id_Q.

The residue statement alone is insufficient for (J), both because a residue may not lift to a global polar matrix and because the upper-right first-jet condition remains. This construction test applies to genuinely higher-rank quotient data, not only to lines, and does not require that the quotient or inclusion be horizontal.

### Full boundary image for sufficiently positive extended quotient data

For Q=R0(B)|Z with R0 any actual vector bundle on Y, suppose H¹(Y,R0^*⊗L(-B))=0, so that every section of Q^*⊗O_Z(B)⊗L=R0^*⊗L|Z extends to Y. Let q_j be the r quotient generators and e_j their connecting classes in H¹(Y,R0) from 0→R0→R0(B)→j_*Q→0. The entire boundary of L042 is then the image of the single linear cup map

    Psi:H⁰(Y,R0^*⊗L) → H¹(Y,L)^r,
    s ↦ (s cup e_j)_j.                                    (B)

Proof: dualize the elementary transform. V^* embeds in O_Y(B)^r, and its quotient modulo O_Y^r is Q^*⊗O_Z(B), embedded in O_Z(B)^r by the dual of q. This follows locally from the same lattice P. Twisting by L, naturality identifies the L042 boundary with the connecting map for O_Y(L+B)^r applied to (s|Z q_j)_j. If s extends, multiply local lifts of q_j by s; their Čech differences are exactly s cup e_j (up to a common connecting sign). Every s|Z lifts by hypothesis, so the image equality holds. For a fixed R0 and B sufficiently ample the vanishing hypothesis holds by Serre duality/Serre vanishing. The extension e_j need not be arbitrary for a fixed quotient; conversely if H¹(R0(B))=0 any e_j lift to sections, but generation must still be checked. Neither (B) nor its dimension test is sufficient for (J).

### Exclusion for an ambient extended line quotient, including actual nonambient sections

Under the block-scalar NS hypothesis take R0=T a line, fix it, take B sufficiently ample (e.g. large multiples of H) for the preceding vanishing, and any actual line quotient Q=T(B)|Z of O_Z^r with r>=3. All such sufficiently positive quotients fail every nonzero symbol in span(v1,v2). Indeed L042 requires im Psi to contain h_v(B)⊗C^r, where h_v(B)=v contraction c1(B) is nonzero because B is ample block-scalar. If T is neither O nor L, (S) makes Psi zero. If T=L, the domain H⁰(O)=C has dimension one, too small even for one direction.

If T=O, Psi has jth component e_j wedge w for a common w in W (normal connecting formula); every w occurs and all sections with zero normal boundary give zero. If v has both pure-symbol coefficients nonzero, h_v(B) is a sum of two nonzero exterior forms on disjoint two-planes, hence nondecomposable (its exterior square is nonzero), whereas each e_j wedge w is decomposable. If v is pure, h_v(B) spans the exterior square of one two-plane W_i. Containment of h_v(B)⊗C^r requires each e_j to be nonzero and lie in W_i, since some wedge with it must give h_v(B). For an output in that tensor span, w must then lie in W_i: wedging a nonzero e_j in W_i with a nonzero complementary component produces a nonzero mixed component. Thus the preimage of the required tensor span maps from a space of dimension at most two, not r>=3. Contradiction. This is a full image obstruction, not just a source dimension bound; in particular large h⁰(L) does not help. It includes nonextendable quotient sections: for large B, T=O, H¹(O_Y(B))=0 and the boundary H⁰(Z,O_Z(B))→H¹(O_Y) is surjective. A general tuple of r>=3 sections generates the ample globally generated line on the surface Z (incidence dimension), and at least one can be chosen nonextendable, since both generation and nonextendability are nonempty open conditions. These give actual modifications with nonambient quotient data; all fail the contracted test, not a positive construction. No claim for arbitrary quotient lines not extended from Y, insufficiently positive B, or higher-rank R0.

## Continuation and trust quartet

L046 identifies the exact cohomological selection rule; L047 closes all split-line two-level extension families in the block-scalar NS regime for the positive target discriminant; L048 gives the full affine first-jet operator criterion for arbitrary divisor elementary transforms, factors the boundary for sufficiently positive extended quotients, and closes the extended-line quotient case at r>=3. The next meaningful mechanism is an actual higher-rank R0 (or quotient intrinsic to Z) for which the joint map Psi has full required tensor-span image, then both first-jet systems (J). Seek nonzero ch₂ simple paired geometry on the prescribed source, and require the exact supported character and all eight characteristic relations separately. Verify the NS hypothesis before applying the exclusions to an individual source; no claim that all higher-rank objects are excluded. L021 and Route G remain intact. Internal continuum proof subject to role-scoped audit; exact exterior/matrix/sector fixtures are regression support, not independent proof. External inputs: classical abelian index theorem, weak Lefschetz/exponential sequence, Atiyah splitting and L030/L042, Serre duality/vanishing, elementary divisor transform and positivity. No certification or priority claim.
