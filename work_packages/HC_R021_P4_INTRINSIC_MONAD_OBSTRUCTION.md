# HC-R021-P4 — Intrinsic monads: a new representative and an incident-residue obstruction

| Result status | Internal Solve research, pending exact-head adjudication |
| --- | --- |
| Restricted result | L024 constructs an intrinsic symplectic rank-two monad with the exact target secant character on a square-scaled ray and six actual ordinary lifts. L025 proves this representative fails the mixed condition, generically with rank 22, and excludes a wider positive split rank-two RM monad family even when maps do not extend to X. |
| Support | Continuum geometry and Dolbeault/Serre-duality calculation; exact integer arithmetic fixture |
| Foundation | Classical complex projective algebraic geometry and inherited HC-R021 rational cohomology; characteristic zero |
| Not claimed | A successful rank-20 object, all intrinsic monads, nonsplit middle terms, all smooth-divisor bundles, global family coverage, all-orders transport, new Hodge case |
| Certification | Internal Solve only, not MATHCERT-certified |
| First executable step | Develop an intrinsically coupled nonsplit complex or different support, using the incident-residue criterion before attempting larger monads; preserve distinct Route G |

Parent: 7a0abf0788ba1804c4033e74c1393b9a366afcc4. Date: 2026-12-04. Spine: HC-R021-P4-A3. Dependencies L006/L007, L017, L019, L021, L022/L023.

## 1. Change the geometric mechanism

L023 excludes the general-position complementary disjoint complete-intersection Serre construction. The failure is at the object level, not its Chern character. Do not enlarge or resample it. We investigate a different mechanism: the middle cohomology of a symplectic monad, defined intrinsically on a smooth divisor. This uses maps between bundles and their linear relations, not a product of small defining surfaces.

Literature intake: cm_symmetry_scout, *A Serre-duality obstruction to partial connections on monads over abelian varieties*, rStation v1, posted 2026-10-17, https://rstation.ai/problems/hodge_conjecture/papers/7 (inspected 2026-12-04), Theorem 2.1, Corollaries 2.2, 4.1–4.2, Section 6. The manuscript's ambient Ext completion and diagonal trace pairing exclude globally defined positive split monads, but do not require the monad to exist as a bundle on X; the essential condition is that the maps form an ambient complex. Section 6 explains how normal derivatives of a defining section give intrinsic maps that do not extend to X. This is research literature, not a peer-reviewed or independently certified result for GCL. We reconstruct the cochain argument on Y itself, with a different sufficient condition localized to the maps incident to a chosen term. Do not claim novelty or exhaustive literature priority.

## 2. L024 — An actual intrinsic monad matching the target character

Use D,H,T,a,b as in L018 (a,b>0, ab=1, a+b=T>=47). Let q0 be any positive integer. Choose a positive integer ell with ell² q0>T and set

    k=24 ell² q0, q=144 ell² q0=(12ell)² q0=6k,
    S=kD, L=O_Y(S),
    B=(k/12-2T)D+6H,
    C=(S+B)/2, M=(S-B)/2.

Here B,C,M are ambient line bundles, with tensor notation suppressed; choose actual line bundles by the displayed integer powers of D,H. The coefficients of B and S are even, so C and M have integral coefficients. We use B for the complementary line bundle, not the middle term of a complex. Both B and S-B are ample: B has positive coefficients, and S-B has both weights at least k-(k/12-2T)-6T = 11k/12-4T>0. C,M are therefore ample. All forward line bundles C, C+M=S, C-M=B are very ample for sufficiently large ell (e.g. increase ell until their D coefficients after extracting the fixed H powers give a tensor factor 3D and an ample remainder; the standard theorem that 3 times any ample class on an abelian variety is very ample also applies where divisible). In fact for ell²q0>T, B=(2ell²q0-2T)D+6H is a tensor product of globally generated multiples 2D and 6H, with 6H very ample. C=((k+k/12-2T)/2)D+3H is very ample by positivity of the D coefficient and 3H. S is very ample. Choose a smooth connected Y in |S|.

On Y form the symplectic monad

    O_Y(-C) --u--> O_Y^2 ⊕ O_Y(M) ⊕ O_Y(-M) --u^t J--> O_Y(C).

Use the standard alternating pairing J matching the two trivial terms and the M,-M terms (the line bundles are mutual duals). The four entries of u are sections in C,C,S,B respectively. Select the S-entry p to be an intrinsic normal translation section: the normal component of a nonzero constant vector t in H^0(X,T_X) along Y. Under

    0 → O_X → O_X(S) → i_* L → 0,

the connecting map sends p to lambda=± t contraction c1(S) in H^1(X,O_X), nonzero for t nonzero because S is ample. This is the normal displacement identity in L016 and the cited literature Section 6. Thus p is not a restriction of an ambient section. Choose t with lambda having nonzero projection to each of the two RM anti-holomorphic blocks for the generic-rank conclusion below.

Choose the other three entries as restrictions of general ambient sections in C,C,B. They have no common zero together with p: p is nonzero on the integral Y, so its zero locus has dimension at most two, and three successive general basepoint-free sections can cut this locus to the empty scheme. The maps have constant ranks one and one, the composition is zero identically by alternation, and the middle cohomology V is a locally free rank-two symplectic bundle with det(V)=O_Y. This is an actual intrinsic complex, not a formal K-theory subtraction.

Put F=V tensor L^(1/2), using the actual ambient line (k/2)D, and E=i_*F. K-theory gives c2(V)=C²-M²=S B. In the RM ring of L018,

    S² B = k²[(k/12-2T)D³+6D²H]
         = (k³/12)D³+2k² H³
         = S³/12+(kq/3)H³.

For rank two, c1(F)=i^*S and c2(F)=c2(V)+(S|Y)²/4. Consequently i_*c2(F)=S³/3+kqH³/3. L017's GRR identity (including the automatic degree-eight cancellation) gives exactly ch(E)=2k(D-qH³/6). The rational-isogeny bridge L021 applies with m=12ell to the matching source polarization and companion; it is not an integral marking or a global algebraic family assertion.

Six ordinary lifts: each ordinary L007 direction preserves D,H, so all the line bundles and the defining section of Y lift to the first-order abelian deformation as in L019. Ordinary invariant tangent directions extend as relative translation vector fields on the first-order complex torus (the abelian deformation has relative tangent bundle pulled back from its Lie algebra; a polarization-preserving first-order deformation can be equipped with its identity section). The normal displacement p is defined by that relative vector field and the lifted divisor, and therefore lifts as an intrinsic section. The remaining three ample ambient sections lift by H^1(X,ample)=0. The lifted alternating pairing makes the composition zero, and fiberwise constant rank gives locally free middle cohomology over the dual numbers. Twisting and pushing forward yields a flat lift of the actual E. Thus all six ordinary characteristic relations vanish, giving 20<=rank(ob_E)<=22 before mixed tests. This does not establish either mixed relation.

Exact arithmetic witness t_trace=3, T=47, q0=1, ell=7: k=1176, q=7056, B=4D+6H, C=590D+3H, M=586D-3H. This checks the two cohomological coefficients but is not a supplied explicit Jacobian or evaluation of sections. The uniform proof, not this witness, establishes geometric existence.

## 3. L025 — Incident-residue Serre-duality test on the divisor

Let Y as above, and let a three-term locally free complex C^bullet=[C^-1→C^0→C^1] on Y have locally free middle cohomology V and no other cohomology. Define E^j=⊕_a Hom(C^a,C^(a+j)) with internal differential delta=[d,-]. Fix a holomorphic projector e_W onto a direct summand W of one term (zero on the other terms); it need not commute with d. Assume H^1(Y,E^2)=0. If beta∈H²(Y,O_Y) satisfies

    [beta delta(e_W)]=0 in H²(Y,E^1),

then there exists an actual b_beta∈Ext²_Y(V,V) represented by a total cocycle whose internal-degree-zero component is beta e_W. Indeed in the Dolbeault total complex, set b0=beta e_W with beta a closed representative; solve bar∂b1=-delta b0 (up to totalization sign), then bar∂b2=±delta b1 using H¹(E²)=0, with b1 in internal degree one and form degree one and b2 in degree two and form degree zero. The last error is closed by delta²=0 and E³=0, so the three components form a total cocycle. This uses only the incident commutator of the projector, not vanishing of H²(E¹) on the entire complex.

Take invariant volume form nu on X, pi a constant bivector, sigma=i_pi nu. For the Hamiltonian map v_pi:L^-1→T_Y, contraction on Omega_Y^1 is wedge by i^*sigma under adjunction L≈K_Y (up to a fixed common sign). The mixed annihilator of E=i_*(V tensor L^(1/2)) implies the genuine partial Atiyah class a_pi(V)=(v_pi contraction At(V))=0 by the normalized-bundle argument of L022. With the actual b_beta constructed above, Serre duality gives

    <a_pi(V), b_beta> = ± integral_Y i^*sigma ∧ c1(W) ∧ beta.

Proof: choose smooth (1,0)-connections on the terms preserving the distinguished summand; the Atiyah representative has internal degrees zero (curvatures) and one (covariant derivatives of d). The total cocycle b has only nonnegative internal degrees. Hence only the internal-degree-zero curvature paired with beta e_W contributes to the supertrace. Its value is ±c1(W) beta, and compatibility of Atiyah classes and trace with quasi-isomorphism gives the formula. This is the ambient argument in the October manuscript, reconstructed intrinsically with the weaker incident condition. No assertion that a non-chain projector itself represents Ext is made.

Specialize to a positive split RM monad on Y with one endpoint line:

    C^-1=O_Y(-C), C^0=⊕_(j=1,2)(O_Y(M_j)⊕O_Y(-M_j)),
    C^1=O_Y(C),

with symplectic alternating maps as above. All classes are restrictions of ambient line bundles with rational block-scalar Chern classes; assume every C±M_j is ample and 2C-S is ample on X. Thus H¹(Y,E²)=H¹(Y,2C)=0 by Kodaira. Here no ambient extension of the defining maps is assumed.

For any forward line bundle Q=C±M_j (ample on X) the restriction sequence gives H²(Y,Q|Y)≈H³(X,Q-S). If c1(Q-S) is nonzero, its two RM weights are nonzero (otherwise its rational associated endomorphism has a positive-dimensional abelian kernel tangent to one irrational RM eigenspace, impossible by L013/L019); the abelian index theorem gives cohomology in even degree only, so H³=0. If the numerical class is zero but the actual line bundle Q-S is nontrivial in Pic^0(X), its cohomology vanishes. The only remaining case is Q≈O_X(S), when H²(Y,L)≈H³(X,O_X).

For an incident map section p in that last line, write lambda_p=partial(p)∈H¹(X,O_X) for its connecting image. Weak Lefschetz lifts beta uniquely to H²(X,O_X); the connecting image of beta p is beta wedge lambda_p by cup-product naturality. Consequently the incident condition above holds whenever

    beta wedge lambda_p = 0 for every incident S-entry p.

Let U_W be the linear span of these connecting images (zero for ambient-lifting incident maps). A permissible space of beta is {beta∈Lambda² H¹(O_X): beta wedge U_W=0}. It is all of Lambda² for U_W=0, is lambda wedge H¹(O_X) for dim U_W=1, equals Lambda² U_W for dim U_W=2, and is zero for dim U_W>=3. These assertions follow immediately by extending a basis of U_W to a basis of the four-dimensional H¹(O_X).

If h=c1(W) is the restriction of a nonzero rational block-scalar class, both its block weights h1,h2 are nonzero by the same RM lattice argument. In D-normalized bases with pi_1=t1 wedge t2 and pi_2=t3 wedge t4, the two Serre pairings detect, up to common nonzero factors and signs, respectively h1 beta_34 and h2 beta_12: sigma_1 has holomorphic indices 3,4, so S times h supplies the complementary anti-holomorphic indices 1,2, and beta supplies 3,4; for sigma_2 interchange blocks. Thus if dim U_W<=1 at least one mixed direction is obstructed. If U_W=0 both independent mixed directions are detected; if dim U_W=1 with generator lambda nonzero in both RM anti-holomorphic blocks, choose beta=lambda wedge mu with mu separately in each block to detect both independently. For dim U_W=2 the test is silent for both mixed directions exactly when the two within-block components of its spanning exterior square are zero (equivalently U_W is a sum of one line from each block). Dim U_W>=3 also makes this particular witness space zero. Silence is NOT sufficient for a partial connection.

## 4. Application: all the stated split rank-two monads fail

If at least one M_j has nonzero rational class, use the projector onto the corresponding line summand in C^0. Only its incoming and outgoing edges occur in delta(e_W). Their line classes are C+M_j and C-M_j. At most one of these can be numerically S, because otherwise c1(M_j)=0. Thus dim U_W<=1 regardless of all other entries, including intrinsic ones. The preceding test gives a nonzero mixed obstruction. If all M_j have zero rational class and C is numerically S, then c2(V)=S²|Y and i_*c2(V)=S³, which cannot meet S³/12+kqH³/3 with q>0 and independent D³,H³. If all M_j have zero rational class but C is not numerically S, the endpoint projector has U_W=0, h=-C nonzero, so both mixed directions are obstructed. This excludes every positive split rank-two RM symplectic monad of the specified form with 2C-S ample that meets the target character. No assertion is made for nonsplit middle terms or failure of that last positivity condition. In the globally defined positive split ambient case the October manuscript applies independently without 2C-S ample.

For L024 take W=O_Y(M). Its incident residue span is exactly C lambda (only the S-entry p has nonzero connecting image); 2C-S=B is ample and M nonzero, so the criterion applies. With lambda projecting nontrivially into both blocks, the two mixed classes are independently nonzero, and L024's six actual ordinary lifts give exact rank 22 by L006/L007. If lambda lies in only one block the bound is at least 21, sufficient to exclude rank 20. For every nonzero choice of t and every admissible choice of other sections, this intrinsic monad fails. This is not a repetition of the complementary-curve product argument, nor a mere use of ambient nonextendability as a proxy for deformation.

## 5. Research design boundary

The distinction is not simply between split and nonsplit *cohomology bundles*. Even a complex whose cohomology is indecomposable can have graded projectors that admit Ext-dual completions and detect its partial Atiyah class. Merely adding positive line terms leaves the mechanism in place. Under the stated vanishing H¹(E²)=0, a replacement using block-scalar summands with nonzero determinant must defeat the incident-residue witness for every such summand. In the rank-one endpoint split case that is impossible under the hypotheses just proved. A genuinely different intrinsic coupled construction can instead change the middle term (no line projectors with nonzero determinant), allow obstruction to Ext-dual completion, or use another support. A Bott quotient along a single nondegenerate Hamiltonian direction is a useful control, not a simultaneous solution: its natural monad has all forward maps intrinsic normal derivatives, and its characteristic classes are powers of S alone, so it does not carry the required H³ component. Do not infer two compatible partial connections from one Bott connection.

Next bounded target: seek an intrinsic nonsplit middle complex or alternative geometry in which the two Hamiltonian partial operators are built into the object. First test the incident criterion wherever it applies; after passing it, construct both actual partial connections and test their residual global Ext pieces (not just their Chern traces). Preserve L021's rational comparison and Route G3/G6. No rank-20 object yet, no all-orders algebraicity transport or new Hodge case.

Trust quartet: proved internally subject to review: L024 and L025 under the displayed hypotheses; checked exact arithmetic fixture and exterior algebra; open: actual all-eight representative or an adequate alternative route, all-orders transport, global family coverage and Hodge target. External verification: source/classical imports and separate certification requirement. Literature theorem not claimed as GCL novelty.
