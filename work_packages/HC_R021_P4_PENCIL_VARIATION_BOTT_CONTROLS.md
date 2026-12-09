# HC-R021-L060–L062 — Actual pencil variation: jet elimination and moving nonzero-Chern Bott controls

Status: internal Solve research, subject to exact-head adjudication; not MATHCERT-certified.
Parent: ecf3448b4ad69acd8f27e786f16cafe8157de08f. Date: 2026-12-09. Spine HC-R021-P4-A3.
Scope: genuine quadratic RM abelian fourfold X, smooth ample Y, normal line L=K_Y, symbols v1,v2. Rank two throughout. High-positive determinant presentations of fixed normalized G (or the bounded family specified below). No block-scalar NS hypothesis. No exact-target paired object, simultaneous nonzero-Chern pair, full-eight closure or certification.

## L060. All final jet defects are correctable in sufficiently positive presentations

Let G be any fixed actual rank-two bundle with det G=O, V=G(-A), A sufficiently positive, M:V→O_Y² a smooth rank-one determinant presentation of L055, Z its divisor of class 2A, Q the quotient pencil line. Use the graph Koszul resolution (G) of L057, tensor by the pullback of L from Y and O(2) from P¹:

    0→L(-2A)⊠O→V L⊠O(1)→L⊠O(2)→L|graph⊗p*O(2)→0.

For sufficiently large A, H^j(Y,L(-2A))=H^j(Y,V L)=0 for j<3 by Serre duality and Serre vanishing. On P¹ all three displayed nonnegative line degrees have no H¹. Taking hypercohomology, the only surviving term in total degree zero is the H0 of L⊠O(2); no differential enters it because the negative terms below degree three vanish. Thus restriction gives an actual isomorphism

    H0(Y,L) tensor H0(P¹,O(2)) ≅ H0(Z,Q² L|Z).          (1)

This is independent of the particular smooth determinant presentation once A is sufficiently positive for fixed G. Uniformity holds for a bounded algebraic family of G by relative Serre vanishing.

In the determinant-preserving variation sheaf T of L059 take N=C M for an arbitrary global C in sl2⊗H0(Y,L). Then det'(N)=det(M) tr C=0. Its first-jet defect is the restriction q C k, with k=(-q2,q1)^t the generator of the kernel line after twisting by Q; this follows directly from L059. In coordinates C=[[a,b],[c,-a]], it is b q1²−2a q1q2−c q2². These span the restriction of every element of H0(L)⊗H0(O(2)), hence by (1) the jet map H0(T)→H0(Q² L|Z) is surjective, already using global regular trace-free polar corrections in the original trivial frame.

Consequently the final affine defect coset of L059 always vanishes after a global lift has been found. For each symbol, and hence for both on the same pencil (no integrability constraint),

    globally liftable residue iff actual projective partial operator on G.  (2)

This is not a statement that the pointwise residue or global lift always exists. It does not assert surjectivity of the canonical multiplication of L057; indeed its cokernel is large. The proof removes the final jet obstruction in this high-positive presentation regime only.

### Actual evaluation of the auxiliary-ray exact-character family

For every general-position L018/L023 normalized Serre bundle G, L022 naturality of Atiyah contraction along the injected line gives the necessary vanishing P_*h_alpha=0 for a nonzero symbol combination, where h_alpha is nonzero by L022 and P_* injective by L023. This argument applies to the actual normalized contracted Atiyah class itself, not just to a full mixed Ext class. Since det G is trivial, vanishing of the projective contraction is equivalent to vanishing of the contraction. Therefore every nonzero symbol fails on these bundles. Present each by arbitrary smooth high-A determinant pencils (existence L055/L056). Equation (2) proves that on EVERY such pencil, for EVERY nonzero symbol, the displacement fails to annihilate W_p^lift. In particular, varying the two generating sections, A within the high range, or the Serre orientations and general-position members in this family cannot give a simultaneous lift. This evaluates the combined pointwise/global-lift test, without asserting which of its two constituent tests fails. All six ordinary lifts, exact auxiliary character, and rank22 for the L023 family retained. We do not resume complementary complete-intersection searches or extrapolate to special Serre members.

## L061. Actual nonzero-character one-direction pencils with moving successful symbol

Take any nondegenerate constant bivector pi in the two-dimensional span of pi1,pi2, i.e. both coefficients nonzero. The Gauss conormal exact sequence is

    0→L^-1→U⊗O→Omega_Y→0,
    0→T_Y→U*⊗O→L→0.

Here U=H0(X,Omega_X), dual invariant tangent coordinates, and the normal derivative row n=(n1,...,n4) has connecting images a basis of W=H1(O_X) since S is ample. The Hamiltonian vector map v_pi=pi n^t defines an injection L^-1→T_Y with no zeros because pi is invertible and n is nowhere zero as a row. Define the actual rank-two quotient

    G_pi=T_Y/v_pi(L^-1).

Equivalently it is middle cohomology of the symplectic monad L^-1 --pi n^t--> O^4 --n--> L. It is locally free, det G_pi=O, ch2(G_pi)=-S²|Y and c2(G_pi)=S²|Y by K-theory. This is a nonzero Chern character on the genuine source, not the required independent H³ secant correction.

The characteristic line distribution is regular, automatically involutive in rank one. Its Bott operator on G_pi is actual: locally for a generator v of the line and a lift w in T_Y, send w mod v to [v,w] mod v. The result is independent of the lift because [v,fv] is in the line. Replacing v by f v multiplies the output by f modulo the line, so these local operators glue to G_pi→G_pi⊗L with the prescribed symbol. It is not an integrability assumption on two symbols. This gives an actual partial operator, hence projective one, for pi. The bundle depends algebraically on the parameter [pi] in P¹ minus the two degenerate endpoints, since the universal image is a subbundle after including the tautological parameter twist. This is a finite-type bounded family, so the high-A vanishings of L060 and global generation of G_pi*⊗A can be imposed uniformly by relative Serre vanishing. For every parameter, general pairs of sections produce smooth connected determinant surfaces by L055; equivalently the good presentation locus is a nonempty open in each fiber of the relative parameter space. These are actual varying pencils, not merely cohomology matrices. On each, the successful normal displacement annihilates W_p^lift and the first jet is correctable. No numerical Jacobian or explicit section equations supplied; existence is geometric.

## L062. Evaluate the whole moving family and the general rank-two symplectic normal monads

We prove that this successful direction is EXACTLY one-dimensional, and more generally no locally free rank-two monad

    L^-1 --u--> O_Y^4 --b=u^t J--> L

with a fixed invertible alternating matrix J and arbitrary sections u of L, with constant ranks 1,1, admits both contracted projective operators. This includes every parameter in L061 and does not rely on the positive split incident criterion L025 (which can be silent here). No restriction of ambient extendability on the sections. The target character of this class is fixed c2=S², not the required one.

Use the Dolbeault total endomorphism complex of this locally free monad, twisted by L. The internal degrees -2,-1,0 have sheaves L^-1, O^8, and (C⊕End(C^4)⊕C)⊗L. The contracted Atiyah cocycle has only internal degrees 0 and 1, with the degree-zero curvature component representing diagonal classes (-h,0,h) where h=v contraction c1(L). This follows by using connections on the line terms and the trivial connection on the middle; the other component is the derivative of the differential, as in L025. The monad represents G in the derived category, so exactness of the contracted Atiyah class implies it is a total coboundary. det G=O, so projective vanishing implies full contracted Atiyah vanishing. A primitive of total degree zero has components of internal degrees -2,-1,0 and Dolbeault degrees 2,1,0. Its -2 component is closed, since the target cocycle has no negative internal degrees. As H²(Y,L^-1)=0 by Serre duality and Kodaira, subtract the total differential of a degree -1 primitive to remove that component. The remaining -1 component is closed; write its row and column cohomology classes as x_j,y_i in W=H1(O_Y).

Let lambda_i be the connecting images of u_i in W and nu_j those of b_j; the two lists span the same subspace U0 of W since J invertible. The internal-zero degree-one coboundary equation, passed to H1(L)=Lambda²W via the normal boundary, has middle matrix

    lambda_i wedge x_j + nu_j wedge y_i = 0              (3)

for all i,j, after absorbing the common totalization sign into x,y. The endpoint equation requires h to lie in the linearly produced span of sum_j lambda_j wedge x_j (up to an overall sign). The same cochain provides all three diagonal blocks; signs follow from the graded commutator of two internal odd maps (plus sign), and the normal cup formula, since u,b have Dolbeault degree zero. Necessity only: no inference that solving the degree-zero equation suffices for the full Atiyah class.

If dim U0=0, the endpoint h must vanish. If dim U0=1, it lies in U0 wedge W, which cannot contain both complementary pure classes h1,h2: a decomposable nonzero pure two-form in that image must have its two-plane contain U0. If dim U0>=2, for any nonzero nu_j choose lambda_i independent of it. Wedging (3) with nu_j forces x_j in span(lambda_i,nu_j)⊆U0; when nu_j=0, the intersection of kernels lambda_i wedge x_j is zero because there are two independent lambda_i. Hence all x_j in U0. The endpoint h lies in Lambda² U0. For dim U0=2 or 3, both complementary pure classes cannot belong to that exterior square (their supporting planes span W). This closes all boundary ranks below four for simultaneous operators.

For dim U0=4 the four lambda_i and four nu_j are both bases. For fixed nonzero nu_j, two lambda_i independent modulo its span give two planes whose intersection is C nu_j. Equation (3) therefore implies x_j=t_j nu_j. The symmetric argument gives y_i=w_i lambda_i. For every pair with lambda_i,nu_j independent, (3) gives t_j=w_i. The bipartite graph on the two bases with edges for independent pairs is connected: every vertex misses at most one vertex of the opposite part, so any two same-part vertices share a neighbor. All scalars coincide. The endpoint h is thus proportional to the single exterior class sum_j lambda_j wedge nu_j. This class is nonzero because nu is obtained by an invertible skew pairing from the basis lambda. Since h1,h2 independent, at most one symbol direction can have vanishing contracted class. For G_pi from L061, the Bott operator gives that one direction, hence the successful symbol space is precisely C pi (using injectivity of the symbol contraction map on c1(L), L016).

Combining with (2), on every sufficiently positive smooth determinant pencil of G_pi the subspace of displacements admitting global polar lifts is exactly the moving line C sigma_pi in span(sigma1,sigma2). The displacements are independent since their ambient boundaries are independent for A proportional to D. In the entire varying family the rank of the two-dimensional map to the dual of W_p^lift is one; there is no parameter where it drops to zero. First jets are always correctable whenever the corresponding lift exists. This is a uniform actual evaluation, not a dimension bound or a simulated geometric sample. The endpoint degeneration pi1 or pi2 is not a locally free quotient by the characteristic line (it has zeros); no extension of the family across them or conclusion for singular supports. More general nonsplit monads or other quotient geometries are not excluded.

## Continuation

L060 removes the final jet search in the high-positive pencil regime; L018/L023 actual exact-character family fails combined lifting for every nonzero symbol, independent of presentation. L061/L062 construct and vary actual nonzero-Chern pencils on the genuine source, with a moving one-dimensional successful residue/operator subspace, and prove no parameter yields both. The whole trivial-middle symplectic normal monad family is excluded for simultaneous contraction by a direct degree-zero cochain calculation. This is not the exact target character, and no paired nonzero-Chern object was constructed. The next genuine construction must change the normalized bundle, not just its determinant presentation or the regular characteristic line. In particular a nonsplit middle-term geometry or intrinsic pencil whose normalized bundle is not in this monad class is needed. For high-positive presentations focus on the two displacement annihilations of W_p^lift (jets automatic), preserving exact character and then testing full eight relations. L021 and Route G remain. No independence/certification or novelty assertion. Classical inputs: Koszul, Serre duality and vanishing, Bott partial connection, Dolbeault endomorphism complex and Atiyah trace splitting; finite exterior and polynomial fixtures are support only.
