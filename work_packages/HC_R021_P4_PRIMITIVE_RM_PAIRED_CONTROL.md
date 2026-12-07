# HC-R021-L044/L045 — Primitive RM geometry and an exact-character simple paired control

Status: internal Solve comparison proof, subject to exact-head review; not MATHCERT-certified.
Parent: 81914d83ab7bd7a30fbaeac2eedd8d48c6ce81ae. Date: 2026-12-07 UTC. Spine: HC-R021-P4-A3.
Scope: explicit principally polarized comparison X0=E^4 with irrational RM eigenspaces, NOT the prescribed genus-four Jacobian or fixed Hodge-generic CM/Weil component. No full mixed Ext vanishing, six ordinary lifts, rank 20, transport, Hodge theorem or certification.

## L044. The resource: primitive divisor classes

L041's exact normal contraction formula says a line admits both actual partial operators iff its first Chern coefficient matrix in the D-normalized RM basis is block diagonal with both block traces zero. The vanishing of the two contracted Atiyah classes is sufficient for actual partial operators by the Atiyah extension. No ordinary connection is inferred. Such a line has degree zero; if its rational c1=B is nonzero, the Hodge index theorem on the threefold gives integral B² D|Y<0. Thus it is a simple paired object with nonzero ch2. If NS(Y)_Q consists of block-scalar classes, this resource is absent.

Take any complex elliptic curve E, X0=E²_+ × E²_-, P=P_+ tensor P_- the product principal line, D=c1(P), where P_± are products of fixed degree-one lines. The signs label rational factors, NOT RM eigenspaces. Let F=[[2,1],[1,1]], f=diag(F,F), d=f^-1, c=f^-2. The symmetric integral automorphism f has irreducible polynomial z²-3z+1, eigenvalues λ,λ^-1 with λ>1, each eigenspace complex dimension two and irrational in the period lattice. D splits into D1,D2 given by Galois-conjugate spectral projectors. Put H=c^*D=aD1+bD2 with a=λ^-4,b=λ^4, ab=1, a+b=47. These are the secant conventions D=g^*Theta,H=(g^-1)^*Theta with g=f, Theta=(f^-1)^*D. The proof of L041 applies here: no common proper invariant support and constant rank for horizontal maps; it uses the irrational spectral projectors, not simplicity of X.

Take M0=P_+ tensor P_-^-1, M1=d^*M0, B0=c1(M0), B1=c1(M1). Within each RM block one complex dimension comes from each rational factor. B0 is diag(1,-1) in both blocks; B1 is diag(sqrt(a),-sqrt(a)) and diag(sqrt(b),-sqrt(b)). Both classes have trace zero within each block. They are independent and yield actual line operator pairs on Y by the preceding criterion. Their squares satisfy the exact rational cohomology identities

    D B0² = -D³/3,      D B1² = -H³/3.

Indeed each primitive diagonal block squares to minus its squared weight times D_i², and its product with D_i is zero. Therefore the cross term of B² is killed by D=D1+D2; use D³=3(D1²D2+D1D2²), H³=3(aD1²D2+bD1D2²). These are class identities, not merely degree matches.

## L045. Exact character at fixed small rank

Fix any positive integer q. By Lagrange four squares choose m_1,...,m_4 with sum m_j²=4q; zero/repeated values allowed. Take even k sufficiently large, smooth connected Y in |P^k|, S=kD,L=P^k|Y=K_Y. Form the actual direct sum V of sixteen line bundles indexed by j=1,...,4 and s,t in {+1,-1},

    M_(j,s,t) = (M0^(k/2) tensor M1^(s m_j))^t |_Y.

For q=m² one may instead use one j with m, obtaining rank four. Write r for either rank. Tensor and dual rules applied to chosen line partial operators give determinant-preserving pairs D_i on V, with identical choices on repeated types. Pairing opposite t cancels ch1 and ch3; summing the two s signs cancels the cross term. Direct expansion gives

    ch₂(V) = r k² B0²|Y/8 + r q B1²|Y/2,
    i_*ch₂(V) = -r S³/24 -r k q H³/6.

In particular ch₂(V) is nonzero. With M=P^(k/2)|Y, F_Y=V tensor M, E_Y=i_*F_Y, N=rk, GRR with the even multiplier 2 sinh(S/2)/S gives

    ch(E_Y)=rS+i_*(ch₂(V)+r S²|Y/24)=N(D-qH³/6).

The intervening and top components vanish by the odd-component cancellation. No q rescaling or large-rank search. Both projective contractions vanish on F_Y because V carries the actual operators, and End(F_Y) has the induced pair. By L026 the target discriminant's positive pairings force each actual residue nonzero. Their boundaries agree by L027, and in fact each is zero since the Atiyah class of the ambient-restricted V lifts through the ambient cotangent bundle. No full mixed Ext vanishing inferred.

## Simple operator action on this same bundle

Every constituent line has degree zero. A degree-zero subbundle of their direct sum is a direct summand and consists of constant subspaces within isotypic multiplicity spaces: put zero-slope Hermitian–Einstein metrics on the lines by the scalar Laplace equation. The subbundle degree formula is minus the squared norm of its second fundamental form; equality gives an orthogonal holomorphic splitting. Its holomorphic projector is block constant since a nonzero map between degree-zero lines is an isomorphism (a nonzero effective zero divisor would have positive degree). The line tensor rules for D_i agree on identical types, so D_i preserve all such subbundles. Independence of B0,B1 ensures repetitions have identical exponent pairs. This is polystability of the underlying sum, not ordinary simplicity.

Fix y in Y. Connect labelled summands by bidirectional edges between all distinct vertices with equal t, and between (j,s,t) and (j,-s,-t). The graph is connected, including repetitions. On equal-t edges, twisted Hom is the restriction of P^k tensor M1^e for finitely many e independent of k; choose k sufficiently large for global generation by Serre. Across the other edges the difference is ±k B0 and the actual Hom twist is P^k tensor M0^(±k)=P_±^(2k), globally generated (elliptic degree >=2). Thus each directed edge has a twisted Hom section nonzero at y.

Choose A in H⁰(End_0 V tensor L) a diagonal trace-zero matrix with distinct eigenvalues times a section nonzero at y. Choose B in that same space with nonzero-at-y off-diagonal sections on every directed edge and zeros elsewhere. Set nabla_1=D_1+A,nabla_2=D_2+B. These are actual determinant-preserving operators. Any proper nonzero horizontal subobject is locally free and of degree zero by L041. The base D_i preserve it, so A(y),B(y) preserve its fiber. Distinct diagonal eigenvalues force the fiber to be spanned by a subset of labelled coordinate lines. B(y) forces an invariant subset to contain all vertices connected to it, hence all vertices. Contradiction. Thus V with its pair is simple in C_H(Y) despite the underlying split bundle. We have an actual nonzero-Chern simple paired control at exact secant character and irrational RM.

## Boundary and next objective

The additional primitive rational algebraic divisor classes on this special decomposable principally polarized product are not provided on the prescribed Jacobian. If its NS is block-scalar, no such paired line with nonzero rational c1 exists there. L021's rational parameter isogeny does not identify this comparison with the fixed source. No specialization or transport claim.

Even here the full characteristic action respects underlying direct summands of E_Y, irrespective of the selected partial operators. For any line summand its normalized class is t(k B0/2+s m_j B1), nonzero trace-free block diagonal, not block-scalar. L017's hard Lefschetz and symmetric matrix argument says six ordinary annihilators on that line-supported summand would force block-scalar normalized class. Thus at least one ordinary relation fails. Paired simplicity does not eliminate underlying line-supported direct summands. This is not a rank-20 witness, and full mixed classes have not been evaluated.

The next genuine-source objective is higher-rank primitive characteristic geometry replacing the comparison's extra line classes; require actual simultaneous operators, compatible nonzero residues, exact character and all eight relations. The comparison proves irrational eigenspaces alone do not force zero Chern characters of paired simples. It does not establish universal necessity of this precise line mechanism. Preserve L021 and Route G.

Trust quartet: internal L044/L045 comparison proof subject to audit; exact cohomology/minor and graph arithmetic replay separately; fixed-source realization and all downstream obligations open; classical Lefschetz, Hodge index, Atiyah, Lagrange four squares (https://mathworld.wolfram.com/LagrangesFour-SquareTheorem.html), Hermitian subbundle degree formula, Serre/Bertini, GRR imported. No priority or independent certification.
