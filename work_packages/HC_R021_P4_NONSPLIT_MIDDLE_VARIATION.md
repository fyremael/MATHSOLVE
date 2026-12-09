# HC-R021 — Nonsplit symplectic middle-term variation (L063–L064)

Status: internal Solve candidate, not MATHCERT-certified. Parent fd0370d0f84f1afb1fc51dab2fe72d844a9ee5b3. Date 2026-12-09.
Scope: genuine quadratic RM fourfold X and sufficiently positive smooth ample Y, L=O_Y(S)=K_Y, the two pure Hamiltonian classes h1,h2 of L016. No block-scalar NS hypothesis. Actual rank-two cohomology bundles with nonzero c2, not the secant target. No actual simultaneous operators or new one-direction operator established here.

## L063. Realize and evaluate a two-block nonsplit middle family

Let W=H1(X,O_X) with basis f,a0,g,b0 adapted to the two RM blocks, so h1,h2 are nonzero multiples of f wedge a0,g wedge b0. Fix the actual unipotent bundles E_f,E_g on X given by Dolbeault differentials bar-d + f N and bar-d + g N, where N=[[0,1],[0,0]] in a smooth trivial rank-two frame and f,g are invariant (0,1)-forms. They are nonsplit extensions of O by O, with flat holomorphic connections (constant invariant connection forms, closed and square zero) and invariant symplectic determinant forms. Their direct sum E=E_f⊕E_g is a rank-four symplectic bundle. These holomorphic bundles are algebraic by GAGA. We also write E for its restriction to Y. For sufficiently large S=kD, E_X(S) is globally generated, hence E L is globally generated. A general section u of E L has no zeros by rank four > dim Y=3 and the surjective evaluation incidence argument. The symplectic form identifies its transpose b:E→L; b u=0 and both arrows have constant rank one. Thus the monad L^-1→E→L has actual locally free rank-two cohomology G, determinant trivial, c2=S²|Y by K-theory (E has zero positive Chern classes). For every such G, L055 yields actual smooth determinant pencils and L060 applies for sufficiently positive presentation. The construction varies u, not only the presentation. We do not claim the cohomology bundle is indecomposable merely because its middle term is nonsplit.

Here are exact cohomology computations for this family. For any constant commuting nilpotent matrices N_i defining a unipotent bundle by bar-d+sum y_i N_i on a compact complex torus, its Dolbeault cohomology is computed by invariant forms with differential sum y_i wedge N_i. Indeed expand smooth coefficients in Fourier modes on the underlying real torus. For every nonzero character the scalar (0,1) differential is wedge by a nonzero covector alpha. Choose a contraction vector t with alpha(t)=1; the anticommutator of differential with contraction is I+sum y_i(t)N_i, invertible by nilpotence. Multiplying contraction by its inverse gives a contracting homotopy, with polynomially bounded Fourier multiplier (choose t proportional to conjugate alpha divided by squared norm), preserving smoothness. This applies also to End and dual representations: induced commuting nilpotents have jointly nilpotent algebra (or use the common upper triangular filtration). Products of invariant representatives compute cohomological cup products. This is a proof of the cohomology model, not an assumption that finite random matrices model a Jacobian.

Unipotent filtrations give H^j(X,E_X(-S))=0 for j<4 and H^j(X,E_X(S))=0 for j>0; same for End and dual, by ample/antiample line vanishing. Hence H1(Y,E*)=H1(X,E_X*) and H1(Y,E)=H1(X,E_X); H1(Y,End E L)=H2(X,End E_X) via boundary, and H0(Y,E L) maps onto H1(X,E_X). Scalar and dual versions also hold. The normal boundary respects multiplication by restricted classes, by the connecting cup formula. We may prescribe any closed invariant representative lambda of the connecting class of u; any such prescribed class has a lift, and variation by ambient sections (globally generated E_X(S)) permits arbitrary evaluations at every point of Y. The same incidence argument proves actual nowhere-zero lifts for every prescribed class.

As in L062, the negative degree -2 component of a primitive for a vanishing contracted Atiyah class can be removed using H²(L^-1)=0. The middle Atiyah curvature is zero by the flat connection on E_X; endpoint curvature is (-h,h). The degree -1 component gives classes x in H1(E*) and y in H1(E), while the normal images of the arrows are lambda and nu=lambda^t J. The middle equation in H2(X,End E_X) is
    lambda_i wedge x_j + nu_j wedge y_i = 0 modulo exact End-valued two-forms.
The endpoint requires h in the scalar cup sum lambda_i wedge x_i up to common sign. These are necessary conditions, derived with the same internal odd anticommutator and cup conventions as L062. In particular trace-free projective vanishing equals full contraction since det G=O.

Write representatives in the two blocks:
    lambda_A=(a, beta f), lambda_B=(b, delta g),
    x_A=(r f,s), x_B=(t g,z),
    y_A=(u,v f), y_B=(w,l g),
    nu_A=(-beta f,a), nu_B=(-delta g,b).
Here a,b,s,z,u,w in W; beta,delta,r,t,v,l scalars. Every closed invariant one-form representative has exactly this shape since the lower vector component must wedge to zero with f or g, and the dual top component similarly. Gauge changes by exact representatives do not affect the equations in cohomology.

Set F=span(f,g) and let bars denote classes modulo F. Project scalar two-forms modulo C(f wedge g). The endpoint is the sum
    f wedge(-r a+beta s) + g wedge(-t b+delta z).
In that quotient the subspaces f wedge (W/F) and g wedge (W/F) are a direct sum (choose a complement of F). The two desired h1,h2 are independent nonzero directions, one in each subspace.

For a cross block Hom(E_g,E_f), the exact forms are
    f wedge N B - g wedge B N
for B a matrix of W-valued entries. Their (2,1) component is zero, (1,1) is in f wedge W, (2,2) is in g wedge W. Applying these necessary entrywise tests to the middle equation and its reverse yields
    beta t+delta v=0, delta r+beta l=0,
    t bar(a)+delta bar(u)=0, beta bar(z)-v bar(b)=0,
    r bar(b)+beta bar(w)=0, delta bar(s)-l bar(a)=0.
The diagonal trace on the A block gives
    beta(bar(s)-bar(u))-(r+v)bar(a)=0,
and on B the analogous relation. These follow directly from lambda_i∧x_j+nu_j∧y_i; diagonal exact forms have zero trace since both connections in a diagonal block use the same invariant covector. No cross-block trace or projection assumed to be a chain map unless the displayed entry of the actual differential justifies it.

If beta delta !=0, the projected endpoint is
    -2r f wedge a -2t g wedge b  modulo f wedge g.
The trace equations force (r-beta t/delta)bar(a)=0 and (t-delta r/beta)bar(b)=0. If either bar(a) or bar(b) vanishes, the corresponding endpoint component vanishes. Otherwise r/beta=t/delta, so the projected endpoint image has dimension at most one. If beta=0,delta!=0, the cross (2,1) relation forces r=0 and the f component is zero; symmetric for delta=0,beta!=0. If both are zero, the projected endpoint is -r f wedge a-t g wedge b, and cross (1,1) gives t bar(a)=r bar(b)=0. If either upper class projects to zero the corresponding endpoint component is zero, otherwise r=t=0. In every case the projected image cannot contain both required pure directions. This proves simultaneous contracted operators impossible for all sections of this actual nonsplit middle family, regardless of their normal boundary. The obstruction is to the specified family with f and g in the respective two RM planes; no general exclusion of all flat middle bundles.

## L064. A genuinely indecomposable symplectic middle term, varied over three extension classes

Take independent invariant covectors f,g,h in W and the rank-four smooth trivial bundle with upper triangular Dolbeault differential
    bar-d + [[0,M],[0,0]],   M=[[f,g],[g,h]]
in 2+2 blocks. All products of the nilpotent matrices vanish, they preserve the standard symplectic form pairing upper and lower halves, and invariant forms yield a flat connection as above. This is an actual nonsplit extension O² by O² on X. It is indecomposable: invariant cohomology in degree zero for End shows every holomorphic endomorphism is a constant matrix commuting with every coefficient matrix. Independence of f,g,h gives the full space of symmetric two-by-two matrices in the upper-right nilpotent blocks. For a commuting block matrix [[A,B],[C,D]], the identity symmetric coefficient forces C=0,A=D, and commutation with every symmetric coefficient forces A scalar. The endomorphism algebra is scalar plus the square-zero ideal of upper-right blocks, so it has no nontrivial idempotent. This proves indecomposability on X; H0(End E_X)→H0(End E_Y) is iso by the antiample unipotent filtration, so also on Y.

Vary the three independent covectors and the normal section u, for sufficiently large S for global generation of E_X(S). For fixed such E all boundary classes admit nowhere-zero lifts as in L063, and the same actual monad and determinant-pencil construction produces nonzero-c2 rank-two bundles (no assertion of indecomposability of G). The endpoints are again wrong secant character. Invariant closed one-forms with values in E have lower entries p,q in W obeying
    f wedge p+g wedge q=0, g wedge p+h wedge q=0.
The first forces p,q in span(f,g) by projecting against a complement; the second puts them in span(g,h). Hence both are multiples of g, then the displayed equalities force both zero. All H1(E) classes therefore have upper-only representatives. The symplectic dual identification shows H1(E*) has lower-only row representatives, so the scalar cup H1(E*)×H1(E)→H2(O_X) is identically zero. The endpoint necessary equation from L063 then cannot realize any nonzero h, for every u. The extra indecomposable coupling destroys even the scalar endpoint pairing. No claim about other nonsplit middle bundles, including those with nonzero contracted middle curvature.

## Disposition

Both actual families carry nonzero c2=S², and neither supplies two Hamiltonian operators: L063 excludes both simultaneously, L064 excludes every nonzero direction. For high-positive determinant pencils L060 transfers these negative evaluations to the combined global-lift annihilation tests, with jets automatic after lifting. The first family has a cochain-level one-dimensional endpoint image for the fixture lambda=(a0,f,b0,g); the second has zero scalar cup image. Neither fixture is a claim of an actual positive operator or an explicit coordinate Jacobian. The exact finite replay supports the continuum computations. This tractable variation does not realize the requested joint target. The next mechanism must avoid both the coupled flat block constraints and annihilation of the scalar pairing; in particular try a nonflat symplectic middle constituent with compensating contracted curvature, rather than merely add more unipotent parameters. Exact secant character, full eight relations, L021, Route G and family transport remain open. No independent certification.
