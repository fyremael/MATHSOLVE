# HC-R021-L049/L050 — Actual higher-rank joint cup realization and the quotient-residue trace obstruction

Status: internal Solve research subject to exact-head adjudication; not MATHCERT-certified.
Parent: d959a388be6da88c44851a1c24e88313cac0c087. Date: 2026-12-07. Spine: HC-R021-P4-A3.
Scope: genuine quadratic RM abelian fourfold X, smooth ample divisor Y of class S=kD with k sufficiently large, L=K_Y=O_Y(S), symbols v1,v2 as in L016. No block-scalar NS hypothesis is needed for this tranche. We use B a sufficiently large positive multiple of D|Y. No target-character representative, projective partial operator for the constructed transform, full mixed or ordinary characteristic vanishing, transport or certification.

## 1. What is to be realized

L048 supplies a full necessary boundary-image test and an exact polar first-jet iff for a non-horizontal elementary transform of a trivial bundle by Q=R0(B)|Z, Z smooth of class B. Passing the boundary-image test is not sufficient. Here we construct actual rank-four R0 and quotient generators passing the entire joint image, then prove that the same geometry cannot satisfy the quotient residue and global polar lifting simultaneously. The new obstruction distinguishes independent cohomological cancellations from a common geometrically realizable operator. We do not assert it for arbitrary R0.

Write W=H^1(X,O_X)=H^1(Y,O_Y), H^1(Y,L)=Lambda² W via the normal connecting isomorphism. Use normalized bases y1,y2,y3,y4 adapted to the two RM blocks, with ell_1=y1 wedge y2 and ell_2=y3 wedge y4 after nonzero scaling. For h_(B,i)=v_i contraction c1(B), B a positive multiple of D|Y, these are nonzero multiples of the respective ell_i. The cup formula from L016/L046 is: H^1(O_Y) times H^0(L) maps to exterior multiplication in Lambda² W by the normal connecting image of the section of L. The connecting H^0(L)→W is surjective by the ambient ample restriction sequence. Sections of L extending to X have zero connecting image.

## L049. Actual quotient geometry with full joint cup image

Choose k sufficiently large (even if desired) that O_X(S) is globally generated. Choose a general 2-by-6 matrix of global sections of O_X(S), defining a surjection O_X^6→O_X(S)^2. The nonsurjective matrices have codimension 5 in the space of 2-by-6 complex matrices; evaluation at every point is surjective and dim X=4, so the incidence of rank drop has dimension less than the parameter space. Thus actual matrices with no rank drop exist. Restrict to Y:

    0 → R0 --i--> O_Y^6 --A--> L^2_{direct sum} → 0.

Here the last term means two copies of the line L, NOT its tensor square. R0 is an actual rank-four bundle. Every entry of A extends to X, so the induced map H^1(O_Y)^6→H^1(L)^2 is zero by the cup formula. Hence i_*:H^1(R0)→W^6 is surjective.

Prescribe six classes e_j in H^1(R0) by choosing lifts of the columns E_j of a 6-by-6 W-valued block-diagonal matrix E, consisting of three identical 2-by-2 blocks

    [ y1  y2 ]
    [ y3  y4 ].

The lifts exist by surjectivity; any lifts work for the results below. Maps s:R0→L include restrictions of all rows of six sections of L on the trivial ambient bundle. Their normal boundary row w=(w_1,...,w_6) in W^6 is arbitrary. Their cup values s cup e_j are the corresponding wedge products with E_j, up to one common sign absorbed in w. In each consecutive pair of row indices choose the first w in span(y1,y2) and the second in span(y3,y4). For that pair the two output columns are independently arbitrary linear combinations of ell_1 and ell_2: writing w_first=a y1+b y2 and w_second=c y3+d y4, the two values are b ell_1+d ell_2 and -a ell_1-c ell_2, up to the common sign. All three pairs independent. Thus

    im(Psi) contains span(ell_1,ell_2) tensor C^6,

and this entire 12-dimensional target span is obtained using only maps R0→L extending over O^6. No conjectural cup-product surjectivity or rank-count sufficiency is used. We do not claim Psi surjects onto all 36 dimensions of H^1(L)^6.

Realize these classes by actual quotient generators: take B a sufficiently large multiple of D|Y, choose a smooth connected Z in |B|, and set Q=R0(B)|Z. By Serre vanishing H^1(R0(B))=0, so every e_j lifts to a section q_j of Q under the restriction connecting map. Also R0(B) is globally generated. In the affine space of tuples with these fixed connecting classes, evaluation at every point of Z surjects onto all 4-by-6 matrices because each tuple can be varied by restrictions of sections of R0(B). Rank drop has codimension 3, larger than dim Z=2. The incidence argument therefore gives a generating tuple among those fixed-class tuples. It yields an actual surjection q:O_Z^6→Q and a locally free rank-six elementary transform V=ker(O_Y^6→j_*Q). For large B, H^1(R0^* L(-B))=0 by Serre duality/vanishing; thus the full boundary of L048 is exactly Psi. In particular the constructed transform satisfies the joint boundary necessary condition for both symbols. The data are nonextendable because the prescribed E_j are nonzero. This is actual higher-rank quotient geometry on the genuine RM divisor, not a special product comparison.

For numerical orientation c1(R0)=-2S|Y, d=4,r=6. Divisor GRR gives ch1(V)=-dB and ch2(V)=-dB²/2+2BS|Y, hence Delta(V)=d(d+r)B²-4r BS|Y=40B²-24BS|Y. It has strictly positive polarization degree for large B. It is a pure normal-square class for our choice B proportional to D|Y, not the independent H³ target. We do not claim either actual operator exists.

## L050. The quotient-residue trace obstruction

We prove a general result for this type of syzygy quotient. Let 0→R0 --i--> O_Y^n --A--> L^{oplus m}→0 be any exact sequence with m>0, all entries of A extending to X, and d=n-m>0. Let r>d and Q=R0(B)|Z, with actual generators q_j, classes e_j in H^1(R0), E_j=i_* e_j in W^n. Assume B sufficiently positive for H^1(R0^* L(-B))=0. Assume the cup map on the extendable row maps O^n→L alone has image containing span(ell_1,ell_2) tensor C^r. These assumptions hold in L049. Then no projective partial operator for any symbol v with h_B=v contraction c1(B) nonzero can exist on the elementary transform. The proof uses the polar residue and its global lifting; it does not require first-jet vanishing, so is stronger than a first-jet failure for this family.

Suppose such an operator exists. By L048 its global polar coefficient has residue on Z of the form

    rho=(d/r) sigma I_r + s q,

where sigma is the normal displacement of Z along v, s:Q→O_Z^r⊗L(B), and

    q s = -sigma Id_Q.                                  (R1)

Indeed the residue minus its prescribed scalar on ker q kills that kernel and descends to s; on the quotient the scalar difference is -sigma. The section sigma belongs to H^0(Z,L(B)|Z), and its boundary in H^1(L) for 0→L→L(B)→L(B)|Z→0 equals h_B up to the same normal sign convention: differentiate local defining equations and compare their transition functions. Denote this actual boundary by h, which is nonzero under the hypothesis. The assumption on H^1(R0^*L(-B)) makes each component of s extend to a map s_j:R0→L on Y; choose any extensions. Taking the connecting boundary of the entries of rho (which lift globally because the polar coefficient is global) yields

    s_j cup e_k = -(d/r) h delta_jk in H^1(L).            (R2)

Taking the boundary of (R1) in the restriction sequence for End(R0)⊗L(B) gives

    sum_j e_j s_j = -h Id_R0 in H^1(End(R0)⊗L).           (R3)

Both equalities follow by multiplying local lifts of q_j with the globally extended s_j and taking their differences; the same connecting sign is used. Equation (R2) controls every generator, whereas (R3) is the independent requirement that the residue induce the prescribed operator on the quotient itself. Tracing (R3) alone is consistent with (R2) because rank R0=d. The obstruction is not that elementary trace identity.

Dualize the syzygy sequence and twist by L:

    0 → O_Y^m → L^{oplus n} → R0^*⊗L → 0.               (D)

Its first map is the transpose of A, so H^1(O)^m→H^1(L)^n is zero by extendability of the entries. Hence H^1(L)^n→H^1(R0^*⊗L) is injective. Write xi_j in W^m for the connecting image of s_j from (D); it measures failure of s_j to extend over O^n. Push (R3) forward under i on the output (not on its input), to H^1(O^n⊗R0^*⊗L). Its right side -h i is in the image of H^1(L)^{n-by-n}. Applying the next connecting map of (D), tensored with O^n, therefore gives zero. On the left, cup naturality and the connecting Leibniz rule give, in H^2(O)^{n-by-m}= (Lambda² W)^{n-by-m},

    sum_j E_j wedge xi_j = 0.                            (R4)

A global sign from the degree-one connecting rule has no effect on this zero relation.

We now use the FULL joint image, not a dimension estimate. Fix a component of xi_j in W (for each of the m components independently). For any extendable row with normal boundary w in W^n, wedge (R4) with that row and sum over its n entries. Associativity of the exterior product gives

    sum_j (s cup e_j) wedge xi_j = 0 in Lambda³ W.

By hypothesis the output can be ell_1 in any single column j, zero elsewhere, and likewise ell_2. Consequently ell_1 wedge xi_j=ell_2 wedge xi_j=0 for every j. The kernel of exterior multiplication by ell_1 on W is its two-plane, that for ell_2 is the complementary two-plane. Their intersection is zero. Thus all xi_j vanish. All s_j must extend across the ambient trivial O^n; choose extensions a_j:O^n→L.

Now form the matrix E with columns E_j and the matrix of these extended rows a. Their cohomological compositions are defined by the ordinary cup maps. Equation (R2) says aE=-(d/r) h I_r in H^1(L)^{r-by-r}. Pushing (R3) along i gives (Ea+h I_n) i=0 in H^1(O^n⊗R0^*⊗L). By injectivity from (D), this implies Ea=-h I_n in H^1(L)^{n-by-n}. Trace is cyclic for the degree-zero and degree-one factors, so

    -d h = tr(aE) = tr(Ea) = -n h.

Since n>d and h≠0, this is impossible. The trace discrepancy is between the actual quotient and the larger ambient generator object after the nonextendable corrections have been forced to vanish. No sign mismatch between (R2) and (R3) is allowed: both are obtained with the same boundary of sigma. This proves the stated exclusion for every generating tuple with the prescribed classes, not just a particular choice of global lifts.

In particular for L049, n=r=6,d=4 and h nonzero for any nonzero symbol in the span of the two Hamiltonian symbols when B is a positive multiple of D. Hence the actual transform with full joint boundary image fails the globally liftable residue test even for one direction. There is no need to attempt the upper-right first jet on an impossible residue. No exclusion of general higher-rank quotients, nonextendable correction maps in other syzygies, or intrinsic bundles on Z.

## Continuation and trust quartet

L049 establishes actual nonextendable higher-rank quotient data on the genuine RM divisor with full joint boundary image and positive discriminant degree. L050 proves a new relational consistency requirement and an obstruction for the specified ambient syzygy family. The next objective is to realize BOTH matrix-valued residue equations (R2),(R3) without forcing the corrections to extend through a larger trivial bundle; then solve the first-jet condition of L048 and check characteristic classes. The boundary-image test alone is demonstrably insufficient. The fixed-source NS hypothesis from L046 remains unverified for an individual source, but L049/L050 do not need it. Retain L021 and Route G. Internal continuum proofs subject to exact-head audits; finite exact exterior and trace fixtures support, do not replace, the argument. Standard inputs: Serre vanishing/global generation, Bertini, determinantal incidence, divisor GRR, functorial connecting maps and L016/L048. No new Hodge case or independent certification.
