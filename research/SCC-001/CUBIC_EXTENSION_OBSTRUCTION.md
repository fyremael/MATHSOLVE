# SCC-001: quadratic extension obstructions for a single cubic output

2026-12-06 UTC. Author-derived exploratory proof and bounded exact replay; no independent adjudication, Lean certification or novelty assessment. Continues COMMON_ISOTROPIC_CAPACITY.md (#1465), SELECTOR_ACQUISITION_TRANSPORT.md (#1474), and the synchronized acquisition programme at protected research base c3136cc8febdd1d799ed681db8f323fbbf40f245. Free affine operations, charged Boolean AND, unrestricted reuse, ONE target on the full input space. The selector-revealed rank barrier remains intact: we do not require a circuit to materialize separate residual outputs.

## 1. A necessary common-fibre condition for the selector target

Let X=F2^n, Y=F2^m and q_i be quadratic Boolean functions on X, with alternating polar forms B_i. Set f(x,y)=sum_i y_i q_i(x). The affine-cell partition theorem of COMMON_ISOTROPIC_CAPACITY applies to the full X direct sum Y. Any t-gate circuit admits a partition into affine cells of codimension <=t, on which all available functions, and in particular f at completion, are affine. This follows by splitting each current affine cell into the level sets of one affine operand of the next product. A constant operand needs no split. Reuse and arbitrary nonlinear intermediates are permitted.

For a cell through p=(x_*,y_*), let W be its direction, U=W intersect X (identifying X with X direct sum 0), and V=projection_Y(W). Then dim W=dim U+dim V. The restriction to p+U must be affine, so B_(y_*)=sum y_*i B_i vanishes on U times U. For u,u' in U and any lift (a,v) in W of v in V, the third finite difference of f in these three directions is sum_i v_i B_i(u,u'). It must vanish. Thus V annihilates the span of the vectors (B_i(u,u'))_i in Y*. Denote that span's dimension by r(U). Then dim V<=m-r(U), yielding the necessary bound

$$
t\ge \max_{y_*\in Y}
\min_{\substack{U\le X\\B_{y_*}|_{U\times U}=0}}
 (n-\dim U+r(U)).
$$

This argument uses the actual shared cell, not separately optimized restrictions. It only tests some of the required finite differences and is not a sufficient extension criterion. In the six-input fixture of #1465 with three selector bits the exact minimum costs, for y_*=0,...,7 in binary mask order, are 3,4,3,4,3,4,3,4. For the selected rank-six form y_*=3 there are 135 three-dimensional isotropic spaces; 51 have r(U)=1 and 84 have r(U)=2. These confirm the earlier four-gate bound for the nine-input single output. In particular not every nonzero selector has rank six; the seven nonzero ranks are 4,4,6,4,6,4,6. We now strengthen the bound by retaining the missing mixed compatibility.

## 2. The extension obstruction, on the actual full domain

For an arbitrary Boolean polynomial f of degree at most three on E=F2^N, define the finite differences

$$
\begin{aligned}
D_p(u,v)&=\Delta_u\Delta_v f(p),\\
T(u,v,w)&=\Delta_u\Delta_v\Delta_w f(p),\\
\Delta_u f(p)&=f(p+u)+f(p).
\end{aligned}
$$

The third difference is independent of p and alternating trilinear, by expansion on square-free monomials of degree <=3 (equivalently the degree and the identity Delta_(a+b)=Delta_a+Delta_b+Delta_a Delta_b). For any basis of W, f on p+W is affine iff all second differences at p for distinct basis pairs and third differences for distinct basis triples vanish. Indeed these are exactly the degree-two and degree-three coefficients of its polynomial in the basis coordinates. This criterion allows arbitrary translations and mixed x/y directions.

Fix p and a subspace W already affine for f at p. Define the linear space of candidate directions satisfying all third-order constraints with two old directions,

$$
K(W)=\{v\in E:T(u,u',v)=0\text{ for all }u,u'\in W\}.
$$

Because T vanishes on W, W is contained in K(W). Define

$$
\beta_{p,W}:K(W)/W\longrightarrow W^*,
\qquad \beta_{p,W}([v])(u)=D_p(u,v).
$$

This is an intrinsic quadratic map (not generally linear). Proof: D_p(u+u',v)=D_p(u,v)+D_p(u',v)+T(u,u',v), so for v in K it is linear in u on W. Replacing v by v+w for w in W changes D_p(u,v) by D_p(u,w)+T(u,v,w)=0. Thus it descends to the indicated quotient. Its polarization in the second variable is the W*-valued pairing whose evaluation at u is T(u,v,v'); this also descends since v,v' in K. No quotient representative or arbitrary identification of distinct selector contexts is required.

**Exact one-direction extension theorem.** For every nonzero class [v] in K(W)/W, the larger subspace W+span(v) is affine for f at p iff beta([v])=0. Necessity follows from its second and third differences. For sufficiency, extend a basis of W by v. The only new coefficients are the pair differences with v and triple differences with v and two old directions; all vanish by the conditions. The nonzero classes of the zero set are in bijection with compatible one-dimensional extensions (over F2 there is exactly one nonzero vector in a line). A maximal compatible W has beta inverse image of zero exactly {0}. This is maximal under inclusion, not necessarily maximum dimension. A global lower bound must exclude all sufficiently large compatible cells through at least one point, not just exhibit a locally maximal W.

The obstruction has two levels: the linear third-order candidate space K and a joint quadratic system on its quotient. Passing all separate scalar constraints on different directions does not solve the joint system.

## 3. Exact dual count and a capacity limit on compatibility obstructions

Put d=dim(K/W), k=dim W. For u in W let Q_u([v])=beta([v])(u). This is a homogeneous-at-zero Boolean polynomial of degree <=2, possibly with a linear part. The extension count including the zero class is

$$
Z(p,W)=2^{-k}\sum_{u\in W}\sum_{z\in K/W}(-1)^{Q_u(z)}.
$$

This follows from character orthogonality on W*: a nonzero functional has equally many zero and one evaluations. The criterion is Z>1 for extension. This is a joint, signed count, not a sum of separate allowed-direction dimensions.

Each inner sum is computable from the polar form and linear data on its radical. If the quadratic Q_u is nonzero on its radical (where it is linear), translation by a radical vector of value one negates the sum, so the sum is zero. Otherwise it factors through the quotient by the radical. On that quotient choose a symplectic basis a_i,b_i for the alternating polar form, of even rank r=2h; such a basis follows by splitting off nondegenerate two-planes. The sum over each two-plane is 2*(-1)^(Q_u(a_i)Q_u(b_i)), by checking its four values. Orthogonal planes add in the exponent. The full sum is therefore sign times 2^(d-r/2), with sign (-1)^(sum_i Q_u(a_i)Q_u(b_i)); the rank-zero constant-zero case is included. This proof is elementary quadratic-character algebra, not a new cohomology theorem.

There is also an independently justified upper limit on the obstruction's capacity. Let S=span{Q_u:u in W} in the function space on K/W. Write s=dim S and l=dim(S intersect affine functions). Since Q_u(0)=0, the affine members are linear. Choose a basis of S consisting of l linear and s-l genuinely quadratic polynomials. The indicator of their common zero locus is the product of (1+Q) over that basis. Its Boolean degree is at most l+2(s-l)=2s-l. If d>2s-l, the parity of its sum over F2^d is zero: every monomial of degree less than d has even weight. Since the zero class is a solution, at least one other solution exists. Thus a necessary condition for a maximal W is

$$
\boxed{\dim(K(W)/W)\le 2s-l.}
$$

This is the binary parity version of the polynomial zero-count argument; no novelty claim for Chevalley-Warning type reasoning. It detects dependencies between scalar constraints by using their actual function span, not the number of equations. Also K(W) has codimension at most binomial(k,2), and s<=k. Hence any inclusion-maximal affine direction through any point of any cubic on N bits obeys N<=3k+binomial(k,2). In particular every point lies in some affine restriction of dimension at least the least k satisfying that inequality, by finite extension to a maximal W. This last consequence limits what affine-cell obstructions alone can prove; it is NOT a lower bound on actual gate complexity. The quotient degree criterion is necessary, not sufficient for maximality when the inequality holds.

## 4. An irreducible collective obstruction in the exact fixture

Use q_1=x_0 x_3+x_1 x_4+x_4 x_5, q_2=x_1 x_3+x_1 x_5+x_2 x_4, q_3=x_0 x_1+x_1 x_5+x_2 x_5. Put f=sum_i y_i q_i, encoding x as bits 0..5 and y as bits 6..8. Take p=75 (x=11, y=1), W with basis integer masks 1,2,4,32. This is an actual affine restriction of f. K(W)/W has dimension three; the coset representatives in increasing mask order are 0,8,16,24,64,72,80,88. Their beta values, as masks in the dual basis of W, are

    0, 1, 10, 11, 1, 1, 1, 1.

Writing a,b,c for the quotient directions of masks 8,16,64, the independent equations are Q=a+c+ac and R=b+bc, and beta has coordinates (Q,R,0,R). Each of Q, R and Q+R has a nonzero zero: the counts including zero are 2,6,2 respectively. Yet their common zero set consists only of zero: Q=0 forces a=c=0, and R=0 then forces b=0. Every scalar linear combination of all four coordinates individually admits a nonzero direction; even testing ALL combinations for separate satisfiability misses the obstruction. The effective two-dimensional equation space has no nonzero linear element (s=2,l=0). Its signed sums follow directly from twice the zero count minus eight: Q=-4, R=4, Q+R=-4. Thus Z=(8-4+4-4)/4=1. The negative contributions matter. These are exact compatibility counts for the same quotient, not independently chosen candidate extensions. The dimension bound d<=2s-l is respected (3<=4).

This local obstruction alone only proves W cannot be extended. To exclude every five-space through p, the following independent exhaustive certificate is necessary.

## 5. Global certificate and robust single-output lower bound

The finite replay enumerates all five-dimensional linear subspaces of F2^9 exactly once by reduced row-echelon bases (leftmost pivot convention). For a pivot set, assign all free nonpivot entries strictly right of each row's pivot. The Gaussian binomial count is 3,309,747. Precompute the affine-in-p function D_p(u,v) for all distinct directions as a ten-bit coefficient mask (nine linear coefficients and constant). T(u,v,w) is its linear part evaluated at w. For each five-space, test all distinct basis triples; if these vanish, intersect the zero sets of all distinct pair differences on the 512 possible centers p. By the basis criterion in section 2 this is exact, not a random search or a test limited to unmixed x/y cells.

There are 3,595 directions passing the third-order tests, of which 1,056 support an affine translate. Their union of admissible centers has exactly 467 points. Thus 45 points, including p=75, lie in NO affine five-flat. A larger affine flat would contain a five-flat through each of its points. Every circuit with at most four ANDs must give an affine cell of dimension >=5 through every point. Therefore

$$
\boxed{C_{\times}(f)\ge5.}
$$

Every fixed-selector q_y has polar rank <=6 and hence a circuit using <=3 ANDs: choose a symplectic basis of its alternating polar form, express the quadratic as the sum of r/2 products of linear coordinates plus an affine function. A nine-gate upper bound for f uses the six products for q_1,q_2,q_3 in #1465 and three products by y_i. Thus 5<=C_times(f)<=9. The exact optimum is unknown. The construction does not imply that computing the selector target acquires the three residual outputs.

For uniform approximation, let an arbitrary <=4-gate circuit give its actual affine partition. Every cell meeting the 45 bad centers has a nonzero difference polynomial between f and the circuit's affine restriction. Its degree is <=3. A nonzero Boolean polynomial of degree <=3 on a d-dimensional cube has weight at least 2^(d-3): for a highest-degree monomial, split on a variable appearing in it and induct on the nonzero derivative, since every nonzero derivative forces a nonzero value in the paired inputs. Constants are immediate. All cells have size a multiple of 32. The union of cells meeting the bad centers therefore has at least 64 points, and at least one eighth of that union is in error. Hence every <=4-gate circuit has at least eight incorrect truth-table entries, i.e. uniform disagreement >=1/64. No approximation lower bound for five gates is claimed. The bound on error is a rigorous floor, not a measured optimum.

## 6. Evidence and scope

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/cubic_extension_obstruction_replay.py. Exact checks include all subspaces of F2^6 for the earlier selector inequality, the full F2^9 five-space certificate, direct evaluation of the local quotient map, scalar Walsh sums and the nine-gate upper bound on all 512 inputs. A separately constructed exact local check uses the full D_p compatibility relation to exclude every five-space through p by a recursive extension search. The analytic results apply to arbitrary cubic targets; finite tests establish only the stated fixture. Exact replay counts recorded in the PR evidence.

The new result is a legitimate single-output transfer, without using selector-revealed rank as a gate count. It adds the genuinely coupled quadratic extension obstruction to the earlier common-isotropy test and identifies an intrinsic dual certificate. It still has an absolute linear ceiling N (an affine cell can always have dimension zero). It is not a superlinear lower bound, SAT result, general cohomological obstruction theory, or a certification claim. The next useful research target is to develop a transport law for these obstruction systems under actual acquisition, or a higher-degree target-conditioned continuation hierarchy that preserves common directions without charging repeated revelation. Any such law must be tested against #1474's equality-wrapper and #1482's hidden-interface counterexamples.

Boundary: SINGLE_OUTPUT_SELECTOR_FIBRE_DEMAND__INTRINSIC_QUADRATIC_EXTENSION_OBSTRUCTION__EXACT_DUAL_ZERO_COUNT__DEPENDENCY_SENSITIVE_PARITY_CEILING__FIVE_GATE_CUBIC_LOWER_BOUND__SUPERLINEAR_ACQUISITION_OPEN.
