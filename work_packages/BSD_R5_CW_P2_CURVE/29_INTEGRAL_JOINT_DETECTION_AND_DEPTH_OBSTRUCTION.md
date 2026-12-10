# CURVE-88–92 — effective integral joint detection, rational norm reduction, and an even-depth obstruction

Bounded family-level theorem candidate, continuation #1396. Entering protected main 96364da46b2c9daa960104ef9e507b903176c1cc. Protected inputs: CURVE-83–87 #1574 merge 1ad4ba2812dc83a21b1de42d4cba8e3237519cba, proof b53978bc5933c9b286da6714d418c34e7df5e370; CURVE-37–39 proof 3ba3b7b232d14d7f59e8e40cb9077983f22d6061; CURVE-62–64 proof b9221acad9572aa71d48bc73ab384b4810d87ea4; standard finite Tate/Poitou–Tate duality and compact/discrete limits as in these proofs. Incorporates and sharpens the research candidates on #1396 comments 7586633336, 7586657978, 7586886588. The new exact norm reduction, dimension formula and third-curve hostile control are below. This is not uniform BSD, independent certification, or a source-semantic verdict about Kato.

Let E/Q be semistable of odd conductor, good ordinary at 2, with residual image S3 and transposition complex conjugation. Write V=E[2], D=E[2^infty], T=T2(E), S={2,bad primes,infinity}, Q_infty the real cyclotomic Z2 tower, Gamma its group, Lambda=Z2[[U]], U=[5]-1. Denote by F_{v,j} the j-th LOCAL tower field above Q_v, and by F_{v,infty} their union. For every odd bad prime ell, the local extension is the full unramified Z2-extension, with a finite decomposition delay k_ell=v2(<ell>-1)-2, where <ell> is the sign-corrected unit in 1+4Z2. Thus at global layer n>=k_ell, completions are F_{ell,n-k_ell}; at2 k_2=0. All local places are included in global cohomological maps. Set
    H=H2_Iw(Q,T), L_H=direct sum of finite local H2_Iw(T),
    K=ker(H→L_H).
The selected residual S3 field is disjoint from Q_infty since its unique quadratic subfield is imaginary. Hence V and D have no global invariants over any layer or infinity. Real conjugation gives an induced C2 lattice: lift a residual vector outside the fixed line, and the vector and its conjugate form an integral basis. The real Tate terms vanish, including at literal 2. This is not an assumption of ordinary cd2=2 for arbitrary totally real representations.

## 88. Integral fine Selmer and finite stopping depth

Finite self-dual Poitou–Tate identifies the kernel of degree-two localization for E[2^m] with the dual of the kernel of degree-one localization for the same finite self-dual module. The dual transition of coefficient reduction is coefficient inclusion, and that of corestriction is restriction; compatibility is by Tate duality. Exact inverse limits of finite groups, and filtered direct limits of discrete cohomology, therefore identify
    K^vee = R_infty = ker[H1(G_Qinfty,S,D)→direct sum_w H1(F_w,infty,D)].
The degree-two localization is onto because global dual invariants vanish. Here R_infty is the fine Selmer group with zero local conditions, not the classical Kummer Selmer group. The set of places above S is finite because all decomposition subgroups are open. Standard finite generation of the compact cohomology and Noetherianity imply that K is a finite (finitely generated) Lambda-module; this does not mean finite cardinality.

For each local place put
    B_v=delta(D(F_v,infty)/2D(F_v,infty)) ⊂ H1(F_v,infty,V)
using the actual coefficient sequence 0→V→D --2→D→0. The base joint map is
    Psi:H1(G_Q,S,V) → direct sum_(v∈S finite) H1(F_v,infty,V)/B_v.
Zero global D-invariants give an isomorphism H1(Q_infty,V)≅H1(Q_infty,D)[2]; locally the kernel is exactly B_v. Inflation-restriction with zero global V-invariants identifies invariant classes with H1(G_Q,S,V). A class invariant under Gamma vanishes at all conjugate local places if it vanishes at one above each base prime. Consequently
    ker Psi ≅ R_infty[2]^Gamma ≅ (K/(2,U)K)^vee.
In particular K=0 iff Psi injective (Nakayama; equivalently any nonzero discrete 2-primary continuous pro-2 representation has a nonzero fixed element of order2 by finite orbit span). The equality of dimensions, not just a zero test, is important. Omitting B_v tests the residual localization kernel, not necessarily the integral kernel.

This criterion has a bounded local stopping depth even without the special dyadic type of section 89. At 2 let t=v2(alpha-1)∈{1,2}, where alpha is the unit arithmetic Frobenius eigenvalue. Indeed a2=±1 and (1-alpha)(1-beta)=#E(F2), beta even. The ordinary filtration of D has connected character cyclotomic times an unramified unit character, and unramified etale quotient. On inertia over the real local tower the sign of the cyclotomic character persists, so the connected invariant subgroup is killed by2. The etale invariant subgroup has order 2^t since Frobenius is unchanged in the totally ramified tower. Hence D(F_2,infty) has at most 2^(t+1) elements. Each orbit under the local procyclic pro-2 action has length a power of2 bounded by this number. Therefore every invariant torsion point occurs at F_{2,t+1}.

At an odd bad prime ell, let a_ell=v2(v_ell(Delta_min)). The multiplicative curve is split over the first unramified quadratic layer. Its actual Tate parameter q lies in Q_ell, since the nonsplit case is the unramified quadratic twist of the split Tate curve with the same j-invariant. Its valuation is v_ell(Delta_min). Tate uniformization over the full local tower gives
    0→mu_(2^infty)→D(F_ell,infty)→Z/2^a_ell→0.
The last map is normalized valuation divided by v(q), modulo Z. A root q^(1/2^a_ell) exists in the unramified tower: its valuation is integral, and the residue of its unit part has such a root at local degree 2^m, m=max(1,a_ell), since (ell^(2^m)-1)/(ell-1) is divisible by 2^m. Principal units are uniquely 2-divisible. This produces a generator of the valuation quotient; all 2-power roots of unity also occur in the tower. The divisible subgroup contributes zero to D/2, so B_ell is zero for a_ell=0, otherwise a line given by the boundary of the actual Tate point q^(1/2^a_ell). This generator already occurs at F_{ell,m}.

Set m_2=t+1 and m_ell=max(1,a_ell). For any local tower field, the kernel of restriction H1(F_{v,j},V)→H1(F_{v,infty},V) is inflated from H1 of the remaining procyclic group acting on V(F_{v,infty}). The action on this invariant space has order dividing two: the mod2 ordinary or multiplicative filtration has two trivial rank-one constituents over F2. A cocycle of the procyclic generator restricts on its fourth power to its four-term norm, zero in characteristic two. Thus the restriction kernel is killed after two additional local layers.

For a base class, membership in B_v after infinite restriction is equivalent to membership in the finite boundary at F_{v,m_v+2}. Indeed choose a point realizing the infinite boundary class at level m_v (as above); subtract its finite connecting class; the residual difference killed at infinity is killed two layers later. Conversely finite boundary membership persists by functoriality. This proves an explicit finite test of ker Psi at a common global depth
    n_* = max(t+3, max_ell(k_ell+max(1,a_ell)+2)).
Use the actual finite coefficient torsion and boundary subspaces at those fields, not an ordinary mod2 Selmer approximation. A bound on the number of layers is not a polynomial-time complexity bound for number-field computations. The special type next eliminates tower computations altogether.

## 89. Exact rational norm reduction for the dyadic type of 53a1 and 61a1

Let C be the cubic field of the three nonzero 2-torsion points, and assume
    C tensor Q2=Q2 × M, M ramified quadratic disjoint from the real local tower,
    D(F_2,infty)=Z/2 generated by the base rational point R of order2,
    the extended Kummer class of R has quadratic-to-simple ratio [-1] in M*/M*²,
    [2],[-1] independent in M*/M*².
These are hypotheses, verified in the two protected instances, not general consequences of ordinary reduction.

The sum-zero permutation splitting (degree three odd) identifies base H1 with cubic square classes modulo the rational diagonal. Locally at2 the map of square classes is the ratio z_b/z_r of the quadratic and simple components. Its kernel under restriction to M F_2,infty is exactly span([2]) because the procyclic tower has a unique quadratic subextension. The boundary B_2 is generated by restriction of kappa(R). Thus the inverse image of B_2 is exactly span([2],[-1]).

**New norm simplification.** The quadratic norm on square classes
    N:M*/M*²→Q2*/Q2*²
has kernel of dimension two: the source has dimension four (degree2 dyadic local square-class formula), the target dimension three, and the norm image has index two in Q2* by the quadratic local norm theorem; rational squares are norms. Both [2] and [-1] are in the kernel because they are rational and the extension has degree two. Independence therefore proves
    ker N=span([2],[-1]).
The entire integral dyadic test is consequently just
    N_M/Q2(z_b/z_r)=1 in Q2*/Q2*².
For a global square class z this norm is N_C/Q(z)/z_r^3, so its square class equals N_C/Q(z)/z_r. In the canonical norm-one square-class representative z/N_C/Q(z) it is simply the class of the rational branch value. No enumeration of quadratic units, no finite tower, and no arbitrary choice of local basis is needed. The norm group dimension and local norm theorem are the classical local class field theory facts (e.g. https://openmaths.org/courses/NT-CFT/local-reciprocity-and-norm-groups.html, quadratic norm index, and https://openmaths.org/courses/NT-CFT/hilbert-symbols-and-local-conics.html, explicit square classes; checked 2026-12-10). The square-class dimension follows also by the unit filtration formula for a finite extension of Q2, dimension degree+2. Norms of a ramified quadratic field have valuation v_M (residue degree one), so this two-bit condition consists of one valuation bit and at most one unit bit. For a unit of norm+1 in C it reduces exactly to its simple rational value being a square, not merely a sufficient test.

## 90. Complete odd-place rows and dimension obstruction

At a multiplicative odd prime with a_ell=0, inertia is a nontrivial transvection (Tate parameter odd valuation). The cubic algebra has one simple rational and one ramified quadratic factor. At infinity residue units have become squares and principal units are squares. The surviving square-class coordinate is ramified valuation parity of the quadratic branch; the rational diagonal has even ramified valuation. Here B_ell=0, so the row is exactly that parity.

For a_ell>0 the mod2 representation is unramified with Frobenius identity or transposition, all three branches split over the unramified tower. The local square-class quotient at infinity is F2³/diagonal, one valuation bit per branch. Label the root-of-unity point T0 first. The actual boundary point from section 88 has inertia cocycle T0: its half q^(1/2^(a+1)) has half-integral valuation with odd numerator, and tame inertia acts on it by sign. In the Weil pairing identification V with the sum-zero permutation plane, T0 corresponds to (0,1,1), or (1,0,0) modulo diagonal. Thus quotienting B_ell leaves the single row "sum of the valuation bits on the OTHER two branches". If Frobenius swaps those branches their base valuations agree and the row vanishes identically on base classes. If Frobenius fixes both, the row is a nonzero functional on the full space of base valuation parities modulo diagonal. These are the actual integral boundary rows; an even-depth prime loses one potentially independent bit relative to the dimension n_ell-1 of its base valuation quotient, where n_ell is the number of primes of C over ell.

For clarity, the global domain is not just S-units. Let S_C be all primes over the finite S, W the square classes in C with even valuations outside S_C, and c=dim_F2 Cl(O_{C,S_C})[2]. The usual ideal-square map gives the exact sequence
    0→O_{C,S_C}*/squares→W→Cl(O_{C,S_C})[2]→0.
The norm followed by restriction is cubing on rational classes, so the rational S-unit diagonal injects. Shapiro and the permutation splitting identify the domain of Psi with W modulo this diagonal. Since C has signature (1,1), Dirichlet's theorem gives
    dim H1(G_Q,S,V)=1+sum_(v∈S finite)(n_v−1)+c.
Assume the dyadic type in section 89, so n_2=2. Let d be the number of even-depth multiplicative primes (a_ell>0). The joint row rank is at most 2+sum_ell(n_ell−1)−d. Subtracting this from the domain dimension and applying section 88 yields
    dim_F2 K/(2,U)K ≥ d+c.
In particular any even-depth prime or nonzero S-class-group 2-torsion forces K≠0. The inequality is about an integral fine-Selmer kernel; it does not imply positive height-one length, a nonzero mu-invariant, or a failure of BSD. Finite K and positive Z2-rank K are not distinguished by this inequality.

## 91. Sharp rank formula when the full cubic class group has odd order

Assume in addition that the FULL class group of C has odd order (stronger than c=0). All S-prime parity vectors are realized, since each prime has an odd principal power. A class whose valuation parity is zero everywhere comes from a unit, since the square ideal has a principal square root by absence of class-group 2-torsion. After quotienting the rational diagonal, the domain is an extension of the direct sum of local valuation quotient spaces of dimensions n_v−1 by a single unit bit (positive norm fundamental unit epsilon, after quotient by -1).

First impose the odd rows of section 90 and the dyadic ramified valuation row. All nonzero rows on the independent valuation quotients are independent, and all vanish on the unit bit. At odd depth the row removes its one valuation bit; at even depth exactly one bit remains (split case: two minus one; swapped case: one minus zero). The dyadic valuation row removes its one valuation bit. The resulting subspace W0 of the global domain has dimension d+1, and its dyadic norm image is contained in the valuation-zero portion of the quadratic norm group in Q2*/squares. This portion has dimension one, since the norm group has dimension two and contains an odd-valuation class (a uniformizer norm). Write e=rank of this last norm functional on W0, e∈{0,1}. Then exactly
    dim_F2 K/(2,U)K = d+1−e.
If the simple value epsilon_r is nonsquare, e=1, hence the obstruction has exactly d minimal Lambda-generators. If d=0, the unit bit is the whole W0 and
    K=0 iff epsilon_r is nonsquare in Q2.
If epsilon_r is square and d>0, the remaining valuation directions may still make e=1; no inference of e=0 from the unit test alone. This sharpens the previous sufficient criterion to an equivalence on the stated odd-depth subfamily, and gives an exact generator count on the mixed-depth family subject to the explicit full class-group and norm hypotheses. Neither class-number oddness nor the special dyadic type is asserted uniformly.

## 92. Exact hostile control, not another assumed success

For 53a1 and 61a1 the protected cubic fields have class number one and the actual dyadic hypotheses of section 89. Each has one bad prime of depth one, so d=0. Their positive norm fundamental-unit square classes are represented respectively by 2theta−1 and 1+2theta+2theta², and simple evaluations 5 mod8. Hence the norm criterion proves K=0 for both, consistently with their earlier exact integral H2 computations. It does not replace their separate global generator and real leading-term arguments.

Now consider the explicit curve
    E_*: y²+xy=x³−2x−15.
The displayed model has c4=97, Delta=−94509=−3²·10501. The prime 10501 is prime by trial division through 102. Since gcd(c4,Delta)=1 this is globally minimal and semistable, good ordinary at2 with the same mod2 model as 61a1 (#E(F2)=4). The model has negative discriminant. In the monic cubic model X=4x, Y=4(2y+x), the cubic polynomial is X³+X²−32X−960. Put theta=1−(X²+X)/8. The exact identities in the cubic algebra give
    f(theta)=theta³+5theta²−12theta+1746=0,
    X=(theta²+2theta−18)/15.
The polynomial f has no root modulo13 and is irreducible; its discriminant is 900 Delta, negative nonsquare, hence residual image S3. No class-number calculation for this control is needed.

The simple odd root r is 53 mod64. The other factor is Eisenstein at2, with local root b satisfying b²=−(5+r)b+1746/r. The quadratic factor has square class Delta≡3 mod8, so M=Q2(sqrt3), disjoint from the real tower. The rational classes 2 and -1 remain independent in M (the only nontrivial rational square class killed in M is 3). The replay verifies modulo8 that X_r=7, X_b=0, and so X_r−X_b=7 mod8 O_M, which has square class -1 by Hensel (v_M(8)=6>2v_M(2)=4). The simple component of the extended Kummer of R is the norm of the quadratic difference, a square since the latter has class -1. Hence the local ratio is -1. This class stays nonsquare over M F_2,infty: the unique quadratic extension over M within the tower is M(sqrt2), and -1 is in neither span of the rational square classes 3,2. Thus R cannot be divided by2 at any finite real layer. The unique nonzero 2-torsion stays unique because the quadratic factor stays nonsplit. The invariant 2-primary torsion over infinity is exactly Z/2. All dyadic hypotheses are verified.

At3 the valuation of the minimal discriminant is two (a_3=1 in the depth notation, not the trace), and at10501 it is one. Therefore d=1, and the dimension obstruction proves
    K_* ≠ 0
for this genuine semistable, ordinary, S3 curve. In fact the cubic algebra at3 has unramified quadratic factor (the quadratic discriminant class −10501 is nonsquare mod3), so the odd-place integral row at3 is identically zero. This demonstrates why joint detection cannot be asserted universally even when all bad places are retained. No rank-one assumption or numerical Sha datum was needed for this negative control, and no claim is made about its Mordell–Weil rank or membership in the rank-one campaign. The obstruction theorem is independent of rank. Its finiteness, height-one length, augmentation contribution and impact on the classical Selmer module remain open; do not confuse it with a counterexample to BSD.

**Next substantive target.** For d>0 or c>0, retain K rather than aim for impossible exact vanishing. Determine its finite-versus-positive-Z2-rank structure and the induced correction to the classical Selmer leading term. For the odd-depth/odd-full-class-number lane use the rational-branch norm test and separately establish global integral generator and local regulator projection. The source-semantic Kato question and general real leading-term transport remain independent.

Trust quartet: proved finite stopping bound, actual fine-kernel criterion, norm simplification and exact rank formula under explicit hypotheses; checked positive and hostile arithmetic controls with the companion integer replay; open finiteness/characteristic ideal of nonzero K, extension beyond the dyadic type, uniform BSD and independent certification. No actual Kato/Coleman source decision, historical R5 reopening, new CI workflow or claim of literature novelty.
