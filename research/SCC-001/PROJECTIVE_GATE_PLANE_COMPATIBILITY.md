# SCC-001: projective gate-plane compatibility and obstruction transport

Author-derived exploratory mathematics, bounded exact verification. Continues CUBIC_EXTENSION_OBSTRUCTION.md (#1487), AFFINE_REFINEMENT_COMPATIBILITY.md (#1489), GATE_LABELLED_AFFINE_FRONTIER.md and the synchronized acquisition programme at protected base 81914d83ab7bd7a30fbaeac2eedd8d48c6ce81ae. One Boolean output, free affine operations, charged AND, arbitrary reuse. No independently materialized selector outputs, Lean certification, independent adjudication or novelty claim.

## 1. Exact transport of the cubic extension obstruction

Use the notation of #1487. At p, W is an affine-compatible direction for a cubic target f. Its candidate quotient is H=K(W)/W, with quadratic obstruction beta:H->W*. Let v represent a nonzero zero class of beta, so W'=W+span(v) is compatible. Define

$$
\tau_v:H\longrightarrow W^*,\qquad
\tau_v(z)(u)=T(u,v,z).
$$

This is well-defined: both v and representatives of z lie in K(W), and T vanishes with two W directions and a K direction. The class of v lies in its kernel by alternation. Put A=ker tau_v, rho=rank tau_v. Expanding the pairs in W' shows exactly

$$
K(W')/W'\cong A/\langle[v]\rangle,\qquad
d'=d-\rho-1,\quad d=\dim H.
$$

On this new quotient the old scalar equations restrict and descend; Q_u(v)=0 and their polar pairing with v is tau_v(-)(u)=0 on A. The only additional scalar equation is Q_v(z)=D_p(v,z), well-defined modulo W and v on A by the second-difference addition identity, compatibility of W', and tau_v=0. Under W'=W direct sum span(v), beta_(p,W') is precisely the old restricted equations together with Q_v. This is an exact coupled transport, not three separately fitted extensions.

Let sigma=2s-l be the weighted equation-space dimension from #1487 (s dimension of the scalar span, l dimension of its linear members). Restriction and descent cannot increase sigma: choose a basis with l linear members, retain an independent subset of the restricted linears and extend with the remaining restricted quadratics. Adjoining one quadratic raises sigma by at most two (and may add no new equation). Thus sigma'<=sigma+2. The exact change of the parity slack d-sigma is

$$
(d'-\sigma')-(d-\sigma)=-1-\rho-(\sigma'-\sigma).
$$

If d'>sigma', further compatible extension is guaranteed by #1487's parity proof. Along a chain of compatible extensions the total losses sum exactly: sum rho = d_initial-d_final-number of extensions. These are direction-acquisition identities, NOT gate costs. They cannot yield a superlinear gate bound just by counting a flag of subspaces. The next result gives a distinct transport under actual Boolean gates.

## 2. A gate supplies a whole plane, not a chosen query

Let C be a nonempty subset of the input cube, V the available truth-function span containing 1 and raw coordinates, and g=uv with u,v in V. Write V'=V+span(g). If g|C is already in V|C, no new local feature is needed. Otherwise u,v are independent modulo constants in V|C: if either is constant or u+v constant, Boolean idempotence makes their product an old form. Their classes span a two-dimensional plane P in V|C/<1> with three nonzero slopes [u],[v],[u+v]. For each slope choose a representative h and either level b, write C_(h,b)={x in C:h(x)=b}. On every one of the six branches,

$$
V'|C_{h,b}=V|C_{h,b}.
$$

For u or v this is substitution of the fixed value. For u+v, use v=u+b, so uv=(1+b)u. Representatives differing by a constant only exchange branch names. The same product is eliminated in all cases. This applies at ANY actual reachable state, regardless of nonlinear reuse or whether C is affine. The two-dimensional span, rather than a single chosen operand, is the invariant.

## 3. Exact recursive necessary compatibility game

Fix a nonnegative point weight w (unit weights for truth-table error). On C define E_0(V,C)=min over a in V of the total weighted disagreement between a and the target f on C. For t>=1 define

$$
E_t(V,C)=\min\left(E_0(V,C),\
\min_{P}\max_{h\in P\setminus\{0\}}
\big[E_{t-1}(V,C_{h,0})+E_{t-1}(V,C_{h,1})\big]\right),
$$

where P ranges over two-dimensional subspaces of V|C modulo constants and h denotes a representative. If no plane exists omit the inner minimum. In words, choose a common plane, let an adversary select any of its three slopes, then account for BOTH complementary branches. Stop with an old affine-in-features label at any time. These are finite recursive numbers; the game is an auxiliary relaxation, not an AND circuit and not a claim of efficient computation.

The game is nonincreasing in t and under enlargement of V, by induction and the inclusion of every old plane. It is also hereditary under restriction C->D subset C with the SAME weights. Proof by induction on the budget: restrict an optimal stop label, or restrict the chosen plane. If its quotient rank stays two, all three slope choices restrict to their corresponding splits and induction bounds the weighted child sums. If its rank drops below two, some nonzero original slope is constant on D. The entire D lies in one corresponding child. Induction bounds its E_(t-1) by that child's cost, which is no larger than the original worst child sum by nonnegativity. Since E_t<=E_(t-1), the desired inequality holds. This is why all THREE slopes are required: with two designated basis slopes, their restrictions may become equal nonconstant functions, and neither would be constant. Empty regions have zero error. Dependence only on the restricted feature space is immediate from the recursion.

**One-gate zero-error transport and robust actual-circuit bound.** For zero error with positive weights, heredity gives the valid unit depth transport: P_V(f;C)<=1+P_V'(f;C), where P_V is the least t with E_t=0. For a locally redundant gate the depth is unchanged. Otherwise the actual gate plane and heredity allow the successor zero-error strategy on all six branches. Together with feature inclusion, 0<=P_V-P_V'<=1. For weighted errors, separate restriction monotonicity only bounds each child by the original error; a bound on the sum for an arbitrary optimized successor game would require an additional joint restriction theorem. We do not assume it. For arbitrary weights a correct robust formulation is **fixed-reference approximation transport**. If a single function a on C can be computed by at most t further gates from V, then E_t(V,C)<=weighted distance(f,a). Proof by induction on the actual circuit: t=0 by its output label; if first gate locally old, remove it on C and replace later operands by old representatives there, or if nonredundant choose its actual plane. On each of the three complementary pairs, the same remaining circuit restricted to each child has at most t-1 gates with old initial features (substitute the first gate's restriction). Induction bounds the two child costs by the two distances to the SAME a. Their sum equals the original distance, for EVERY slope. Taking the maximum and then the minimum proves the claim. Thus the required robustness survives reuse without independently optimized target approximations on different branches. No arbitrary optimized-error one-step Lipschitz law is needed or claimed.

The error recurrence dominates the ordinary one-query affine-tree recurrence (minimum over one slope instead of minimum of a maximum over a plane). For one gate it equals the optimal one-gate approximation error on any C: a single query h with old labels a0,a1 yields a0+h(a0+a1) with one product; conversely every one-gate circuit satisfies the plane bound just proved. Stop labels cost zero gates. This establishes E1 exactly. For higher budgets it is a lower bound, not asserted sufficient. On the full n-bit domain P_V<=max(n-1,0): starting from affine coordinates, at any affine cell of dimension at least two choose any two independent affine coordinate slopes on that cell, each split lowers dimension by one, and all functions on a one-dimensional affine cell are affine. Extra features cannot worsen this. No superlinear bound follows from the scalar depth potential.

## 4. Strict six-input certificate: even two good slopes are not enough

On x_0,...,x_5 let f have truth table mask 0xe99bb66eb98f26e0, bit x at the integer binary input x. It can be specified without a truth-table oracle by two small branch circuits on x_0,...,x_4. For each branch encode affine expressions as coefficient masks on the ordered list [1,x_0,x_1,x_2,x_3,x_4,g_1,g_2], with strictly earlier gates only in operands:

| branch x_5 | first AND operands | second AND operands | output mask |
| --- | --- | --- | --- |
| 0 | 52,61 | 89,31 | 255 |
| 1 | 53,46 | 83,25 | 191 |

Evaluate each branch's two gates and output a0,a1, then f=a0+x_5(a0+a1). This is a five-gate upper bound, not an assumption that a successful circuit materializes both branches.

At V=Aff on six inputs with unit weights, for every nonzero affine slope h compute its continuation score c(h)=E_2(V,C_h0)+E_2(V,C_h1). Use integer masks for slopes on the six input bits. Exact counts:

| c(h) | number of slopes |
| ---: | ---: |
| 0 | 2 |
| 4 | 45 |
| 8 | 16 |

The zero-score slopes are 32 and 58; their sum is 26, whose score is four. No two-dimensional plane lies in the zero-score set. Enumerating all 651 planes (63*62/6), the minimum over planes of the largest score is four. The stop error is at least four. Thus E_3=4 and every <=3-AND circuit differs on at least 4 of 64 inputs, or 1/16 uniformly. Since one viable slope gives an ordinary depth-three affine tree (the branches have actual two-gate implementations), that older tree obstruction is zero; even accepting two viable root slopes with genuine plane-continuations on their branches would fail to detect this incompatibility. Their sum is the missing constraint.

The target has degree four and six essential directions modulo affine functions (the common constant-derivative space is zero); the elementary degree-minus-one and raw essential-dimension/2 lower bounds both give three, not four. Hence 4<=C_times(f)<=5. The exact optimum and the attainability of the error floor by three gates remain open. The example was selected in a bounded seeded search of two-gate selector branches, then frozen; the proof uses exhaustive scores of the fixed target, not a statistical claim about the search. This is a genuinely single-output, unrestricted reuse bound, not a general SAT or superlinear result.

## 5. Exact verification and next step

Run python3 research/SCC-001/projective_gate_plane_replay.py. The replay uses exact truth masks; affine half restrictions are reparameterized by an explicit pivot coordinate. It computes the complete plane-game score with recursive exact affine-label distances (one-round shortcut separately justified). It checks the two actual branch witnesses and the fixed mask, degree and essential directions, all 63 scores and 651 planes. Additional finite checks test actual gate-plane substitutions, arbitrary region restriction, zero-error depth transport and weighted fixed-reference error bounds on small nonlinear feature histories. Cubic transport checks are on actual compatible subspaces and extendible classes, with exact quotient ranks and equation-space degree counts; the #1487 fixture is included. These tests support the proof and finite fixture, not independent attestation.

The new obstruction is a constraint on a family of continuations forced by a common operand plane; it retains a genuine gate relation discarded by independent queries. The proof does not establish that compatible planes across recursive branches can be realized by the same future gates. Scalar depth is still bounded by the input dimension. To exceed that ceiling, retain the identity of the subsequent products across the three eliminations, including constraints on how their operand forms are transported by the same substitution. Avoid summing overlapping continuation costs or treating an independent child strategy as a shared circuit. Compare with the hidden-interface (#1482), selector revelation (#1474) and direct-sum packing (#1492) barriers. No independent mathematical certification, priority claim, unrestricted superlinear lower bound or SAT separation.

Boundary: CUBIC_EXTENSION_EXACT_QUOTIENT_TRANSPORT__THREE_SLOPE_GATE_ELIMINATION__HEREDITARY_PLANE_COMPATIBILITY__FIXED_REFERENCE_ROBUST_DEMAND__STRICT_SIX_BIT_FOUR_GATE_LOWER_BOUND__SYNCHRONIZED_DESCENDANT_ACQUISITION_OPEN.
