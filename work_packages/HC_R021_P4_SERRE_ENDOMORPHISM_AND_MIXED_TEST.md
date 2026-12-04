# HC-R021-P4 — The Serre bundle's nilpotent endomorphisms, rational isogeny bridge and mixed restriction test

| Result status | Internal Solve research result, conditional on exact-head adjudication |
| --- | --- |
| Conditional on | L006/L007, L016, L018/L019, source RM datum and classical complex projective geometry |
| Strongest supported claim | The constructed bundle is nonsimple and unstable; a quantitative square-zero subspace of endomorphisms exists. Square scaling is bridged by pointwise rational isogenies of the source period domains. A specific two-dimensional necessary mixed test is identified on the actual oriented bundle. |
| Not claimed | A value of the mixed test for general choices of defining equations; rank 20 or rank 22; all-orders transport; new Hodge case; identical integral markings; simplicity required by Markman's Question 11.2.2 |
| Support route | Continuum proof of the endomorphism and rational comparison results, exact reduction of one mixed obstruction test; finite arithmetic replay separately |
| Foundation | Inherited HC-R021 classical characteristic-zero complex projective/rational cohomology profile |
| Certification | Internal Solve only; not MATHCERT-certified |
| First executable step | Evaluate the two explicit restriction-cokernel classes in L022 (or identify a different rank-20 object); if they vanish, test the remaining global Ext obstruction |

Parent: d2238ff8204ba6d84172299ce6b3a451ec52a15b. Date: 2026-12-04. Spine: HC-R021-P4-A3.

## Object, obstruction and smallest model

L018 constructs a section of a rank-two bundle F on Y whose zero scheme is a disjoint union Z of curves. Each curve is cut by a small divisor A_j and a complementary large divisor B_j with A_j+B_j=S=kD. The entire union lies on the single product divisor of the small defining sections. That product is much smaller than half of S. It reveals a hidden line subsheaf of F.

A nonsplit rank-two bundle need not be simple. At a generic point, a line inside a two-dimensional vector space allows the matrix [[0,c],[0,0]]: nonzero, square zero, and not a splitting idempotent. The construction below globalizes exactly this matrix. It is not the earlier direct-summand obstruction L017.

## L020 — A quantitative nonsimplicity obstruction for every L018 member

Use the actual line bundles of L018, with tensor notation suppressed for divisor sums. Let A be the sum of all the small defining classes, counting multiplicities:

    A = 6H + sD,   s=5n5+6n6+7n7,
    M = L tensor A_Y^-1,   L=O_Y(Y)=K_Y.

Here A_Y denotes restriction of the line bundle A, not merely its cohomology class. If P is the product of their defining sections, P is nonzero in H^0(Y,I_Z A_Y). Write T=a+b, ab=1 for the positive relative weights of H, and h=12T-24. In L018, 7n7-5n5=h, so s>=7n7>=h, and k=3(s+2T-2). Both weights of S-2A are

    k-2s-12a = s+6T-6-12a > 6T-30,
    k-2s-12b = s+6T-6-12b > 6T-30.

The strict inequalities use a,b<T and T>=47. Hence S-2A is ample on X, by positivity of its Hermitian form. So are A, S-A, and the restrictions to Y.

Twist the Serre sequence by M^-1:

    0 -> M^-1 -> F tensor M^-1 -> I_Z A_Y -> 0.

H^1(Y,M^-1)=0 by Serre duality and Kodaira, so P lifts to a map tau:M→F. It is injective as a sheaf since it is generically nonzero and M is torsion-free on the integral Y. We do not assert that it is a subbundle at its zero locus. Its slope exceeds that of F with respect to every ample polarization on Y since 2c1(M)-c1(F) is the ample class S-2A. Thus F is slope unstable.

Wedge with tau yields a nonzero map w:F→det(F) tensor M^-1=A_Y, with w tau=0. For each u in H^0(Y,L tensor A_Y^-2), define

    phi_u = tau ∘ u ∘ w : F -> F.

Every product phi_u phi_v vanishes. The map u↦phi_u is injective by generic fibers. The ample ambient line S-2A has nonzero sections, all restricting injectively to Y because H^0(X,-2A)=0. In fact H^1(X,-2A)=0 by duality and Kodaira, so restriction gives equality of section spaces. By RR on X and Kodaira,

    dim H^0(Y,L tensor A_Y^-2)
      = integral_X (S-2A)^4/24
      = [(k-2s)^2 - 12T(k-2s) + 144]^2.

The last equality uses the principal polarization D and its two double RM weights. Therefore

    dim End_X(i_*F) = dim End_Y(F)
      >= 1+[(k-2s)^2-12T(k-2s)+144]^2.

The identity is independent of the square-zero subspace since it is not nilpotent. For L018's arithmetic witness T=47,k=2682,s=802, the lower bound is 307177543697. This is a conditional exact arithmetic instance of the geometric formula, not a numerical measurement on a supplied Jacobian. Nonsimplicity holds for every geometric member of the constructed family, regardless of choices of general equations and orientations. This does not contradict indecomposability: no nonzero square-zero map is an idempotent.

Source scope: Markman v2 Question 11.2.2 asks for a coherent F2 with the indicated Chern-character criterion and injectivity of semiregularity on the characteristic-image; it does not require simplicity. Example 11.2.7 constructs a simple example; Lemma 11.2.8 allows any derived object of the given nonzero character. Thus nonsimplicity closes the simplicity question negatively for L018; it is not a proof that its mixed classes are nonzero. Any all-orders theorem that actually requires simplicity still needs a substitute or a different object.

## L021 — Square scaling is a rational isogeny bridge

Retain the source construction of Markman v2 Sections 5.1, 9.2, 11.1, including equations (11.1.3)-(11.1.4), and let q=m^2 q0 for positive integral m, with the same real field F and principal polarization Theta. Identify K=F(sqrt(-q0))=F(sqrt(-q)) by sqrt(-q)=m sqrt(-q0). Let U=H^1(X,Q), U'=H^1(Xhat,Q) and theta:U'→U be contraction with Theta, in the source identification. Over K the eigenspaces defining the embedding are the two graphs

    W_q={(-sqrt(-q) theta(y),y)}, bar W_q={(sqrt(-q) theta(y),y)}.

The rational map R_m=diag(m Id_U,Id_U') carries W_q0 and bar W_q0 to W_q and bar W_q, hence intertwines the K-actions: eta_q(z) R_m=R_m eta_q0(z). It commutes with the real multiplication action, and is a positive similitude of the source's split symmetric form B, with B(R_m x,R_m y)=m B(x,y). The source period domain is defined by a B-orthogonal complex structure commuting with the K-action, the prescribed balanced eigenspace dimensions and positivity of Xi_t(x,Iy), where t in K_- and Xi_t(x,y)=B(eta(t)x,y). For fixed t as an element of the identified K,

    Xi_(q,t)(R_m x,R_m y)=m Xi_(q0,t)(x,y).

Consequently conjugation I↦R_m I R_m^-1 preserves all these requirements and identifies the domains; it takes the connected component through the source product complex structure to the corresponding component because R_m commutes with that product structure. Equivalently, the conjugated complex structure lies in the identity-connected special-unitary description in Markman 9.1-9.2: conjugation preserves the isometry, K-eigenspace and determinant-one constraints, and the component through the base point. The inverse rational similitude gives the reverse map. The polarization here is the source form Xi_t; if a different scaling of the polarization is used in the target, only positive scalar rescalings or explicitly matched source t are covered.

For each marked complex structure I in the q0 component and its image in the q component, the rational cohomology isomorphism R_m is integral on the product H^1 lattice and invertible over Q. On homology its transpose gives a lattice homomorphism with finite cokernel; it commutes with the respective complex structures. Thus it induces an isogeny of the associated abelian varieties in the contravariant direction on H^1. The dual/inverse rational isogeny transports rational algebraic cycle classes by pullback and normalized pushforward. The intertwining preserves the Weil subspace (the relevant exterior powers over K) and carries divisor-product classes to divisor-product classes, so preserves the Hodge-generic decomposition used in HC-R021. Therefore an algebraicity result on every Hodge-generic point of the auxiliary component would imply the same on every point of the fixed source component. This is a pointwise rational-isogeny bridge sufficient for that implication; not equality of integral polarized moduli or an assertion of a global relative algebraic isogeny on an unconstructed moduli carrier. Route G6 family coverage remains open. It also does not supply algebraicity at the auxiliary parameter.

In particular L018's m=6ell can be used with the matching source companion at q rather than forcing the arithmetic construction to use exact q0. This closes A3-CM-MARK at the pointwise rational Hodge-surjectivity level for the source polarization datum, conditional on future auxiliary-family transport. No modification of the target quantifier or source lock.

## L022 — An explicit object-level restriction-cokernel test

Let F0=F tensor L^-1/2 and M0=M tensor L^-1/2, with L^1/2 the restriction of (k/2)D (choose the line-bundle square root using L018's actual powers). The two mixed directions have bivectors pi_i and scalar twists. As in L016, if a mixed class alpha with bivector pi vanishes, flat twisted-module lifts give local operators T_s on F satisfying [T_s,f]=v_s(f) and T_(us)=uT_s+v_s(u)/2, where v_s=pi(ds,-)|Y and s is a local divisor equation. On F0, changing the frame of L^-1/2 by u^1/2 cancels the derivative term: u T_s(u^-1/2 f)u^1/2 + v_s(u)f/2 = u T_s(f). Thus F0 itself has a partial differential operator with symbol v:L^-1→T_Y, equivalently

    C_pi(F0)=(v contraction At(F0)) in H^1(Y,End(F0) tensor L) is zero.

This is a necessary test, not sufficient for the mixed class in Ext^2_X(E,E).

Apply naturality of Atiyah classes to tau:M0→F0. If C_pi(F0)=0 then the image of h_pi=v contraction c1(M0) in H^1(F0 tensor M0^-1 tensor L)=H^1(F tensor A_Y) under tau is zero. The ordinary trace of C_pi(F0) is zero because det F0 is trivial; the present pullback along a particular subsheaf is not that trace.

Compute h_i exactly up to a common nonzero sign/normalization of the Atiyah class. In the D-normalized bases of L006, put m1=k/2-s-6a and m2=k/2-s-6b. Both are positive by L020. Under the connecting isomorphism H^1(Y,L)≈H^2(X,O_X) of L016, for pi_1=t1 wedge t2 and pi_2=t3 wedge t4,

    h_1 ↦ ±2k m1 (y1 wedge y2),
    h_2 ↦ ±2k m2 (y3 wedge y4).

Indeed v_i is the antisymmetric combination of the two normal displacement sections of the invariant t's. Contract c1(M0)=m1 D1+m2 D2 with those t's, then the connecting map sends each normal displacement section to ±k y_j and respects cup product with H^1(O_X). The two wedge terms add with common nonzero factor. This proves linear independence of h_1,h_2 before applying the object-specific map.

Twisting the original Serre sequence by A_Y yields

    0 -> A_Y -> F tensor A_Y -> I_Z(L tensor A_Y) -> 0.

H^1(Y,A_Y)=H^2(Y,A_Y)=0: in the ambient restriction sequence both A and S-A are ample, and on the fourfold cohomology of ample or antiample line bundles is concentrated in degrees 0 or 4. Therefore H^1(F tensor A_Y)≈H^1(I_Z(L tensor A_Y)). The composite of tau tensored by L with the quotient to I_Z(L tensor A_Y) is exactly multiplication by P (up to a fixed choice of orientation sign). The line-pullback test is thus

    P_* h_i in H^1(I_Z(L tensor A_Y)).

Since L+A_Y is ample beyond K_Y, H^1(Y,L tensor A_Y)=0 by Kodaira. The target is concretely the cokernel

    C = coker[H^0(Y,L tensor A_Y) -> H^0(Z,(L tensor A_Y)|Z)].

For a Cech representative h_i of H^1(L), solve delta w_i=P h_i in the sheaf L tensor A_Y (possible by the vanishing). The restriction w_i|Z is a global section on Z; its class modulo ambient restrictions is independent of choices and equals P_* h_i up to sign. Thus a rank e in {0,1,2} of the two explicit cokernel vectors gives rank(ob_E) >= 20+e by L007 and L019. If e=2, the mixed map is injective and this object is excluded. If e=1 at least one mixed direction fails. If e=0 this necessary test does not decide vanishing; compute the full normalized Atiyah contraction and the residual global Ext filtration piece. This formula is a linear-algebra interface on the specific defining sections and orientations rather than a discriminant trace.

We have NOT evaluated C or its two vectors for a chosen geometric member. L018 is a general existence construction, not a supplied Jacobian with section equations; its arithmetic witness alone cannot determine restriction maps. Do not infer nonvanishing from h_i independence before P_* or from nonsimplicity, and do not infer vanishing from Chern-character contraction. The exact section-dependent evaluation remains a substantive mathematical obligation. One may seek a uniform restriction theorem or instantiate a source RM Jacobian and actual equations; the latter must respect realistic resource bounds (the L018 arithmetic witness has a very large ample system).

## Spine, support and debt

L018/L019 -> L020 (negative simplicity disposition), L021 (pointwise rational source-component comparison), L022 (necessary actual mixed test) -> A3-MIX -> A1 -> A2. L020 does not negate L018/L019. Route G and familywise G6 are untouched. Proofs above are mathematical deductions conditional on the inherited classical/source inputs; arithmetic replay is finite only.

| Debt | Completion test |
| --- | --- |
| A3-SIMPLE | Negative for the L018 family by L020; if a subsequent theorem needs simple input, replace it or prove an adequate nonsimple version |
| A3-CM-MARK | Pointwise rational source-component bridge supplied by L021; integral marking/relative family carrier not claimed |
| A3-MIX | Evaluate the L022 restriction-cokernel vectors; if zero, compute the remaining characteristic-class components |
| A2 | All-orders obstruction control, after actual first-order success |
| G3/G6 | Equivariant route and explicit family coverage |

**Trust quartet:** proved internally under stated hypotheses: nonsimplicity and bound, rational comparison, necessary mixed test. Checked: exact finite arithmetic; source graph equations and period-domain definitions. Open: rank of the two mixed Ext classes, all-orders transport and the restricted/general Hodge conjecture. External verification: source/classical imports and reserved certification; no novelty claim.

Sources: Markman arXiv:2509.23079v2 (revision 2026-11-16), Sections 5.1, 9.1-9.2, 11.1, (11.1.3)-(11.1.4), Question 11.2.2 and Lemma 11.2.8; https://arxiv.org/html/2509.23079v2 (inspected 2026-12-04). Historical v1 lock unchanged. Protected L006/L007/L016/L018/L019. Standard Serre duality, Kodaira, RR and naturality of the Atiyah class.

**First executable step:** for the product section P and the exact defining curves of L018, compute the restriction-cokernel image of the two block forms using a Čech–Koszul resolution of the disjoint union and its restriction map. A rank-two image is a finite obstruction certificate for the chosen geometric object; a uniform theorem needs proof across all choices. Do not spend resources on huge numerical section matrices without first exploiting the product structure. No mixed evaluation, certification, or Hodge theorem is being asserted.
