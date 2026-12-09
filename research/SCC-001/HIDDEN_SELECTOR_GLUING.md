# SCC-001: exact one-hidden-selector action and two-selector gluing

Status: author-derived exploratory mathematics, complete finite base certificates and exact regression, not independent adjudication, novelty assessment or Lean certification. Research base 23dc2ca9dd151f4d77f0597cc37ef1964c053ffe. Bounded continuation of [hidden product incidence](HIDDEN_PRODUCT_INCIDENCE.md) and [indexed fibre obstruction](INDEXED_FIBRE_OBSTRUCTION.md). Mixed-context supporting problem, distinct from the canonical determinant benchmark and constructive SAT pivot. No new general acquisition calculus proposed. We characterize the requested compatible multiplication action exactly and exclude the rank-thirteen both-hidden-selector sector of the five-gate independent-two-singleton-plus-pair kernel, with arbitrary local maps and arbitrary hidden source operands. Unrestricted five versus six remains open.

## 1. Exact compatible visible operands

All functions are Boolean, with pointwise binary-field arithmetic. Let X=prod_i X_i be finite anchored independent blocks. Let V=direct_sum_i V_i, with each V_i consisting of anchored functions of block i, and let A=span(1)+V. Let h be a function outside A; put E=A+span(h). No quotient multiplication is assumed. Define

    K0={a in A: ha=0}, K1={a in A: ha=a}, U={a in A: ha in E}.

Then

$$
\boxed{U=\mathrm{span}(1)\oplus K_0\oplus K_1.}
$$

Indeed for a in U there is a unique bit e with ha+eh in A. Put a1=h(a+e), a0=(1+h)(a+e). Both belong to A; a0 in K0 and a1 in K1 by Boolean idempotence. Their sum is a+e. Conversely any such sum lies in U. The two support spaces are disjoint. If 1=a0+a1 were in their sum, multiplying by h would give h=a1 in A, impossible. For this unique decomposition, ha=a1+eh. In particular if K1=0, multiplication sends every compatible visible operand to 0 or h; if K0=0 it sends it to a or a+1+h. The action can be compatible with arbitrarily many visible functions without providing independent split relations: for example h an indicator of one nonanchor point on a product of at least two nontrivial blocks lies outside the full additive local bank, and ha=a(point)h for every a. Thus merely counting compatible operands would overcharge the same hidden direction.

If K0 and K1 are both nonzero, they and U are local to a single common original block (including constants). Here is the detail needed beyond the anchored support lemma. For nonzero a0 in K0, a1 in K1, their product is zero. Write their nonconstant parts in V using the independent block decomposition. Their cross-block tensors vanish. If a0 is nonlocal, the cross-product kernel theorem of HIDDEN_PRODUCT_INCIDENCE makes a1 proportional to a0 modulo constants. Neither function is constant: a nonzero constant in either K forces h constant. Hence a1=a0 or a0+1. The former contradicts a0 a1=0 and the latter forces h=a1 everywhere, since a0+a1=1. Both are impossible. Thus a0 is local, and the cross tensors force a1 to be local on the same block. Fixing one nonzero function in each support space in turn forces EVERY nonzero member of both spaces onto that same block. The formula for U proves its locality. This is an exact dichotomy for the one-hidden-direction action: either genuinely nonzero complementary visible support spaces localize to one block, or the compatible action is trivial in the stated sense. It does not bound the number of compatible operands in the trivial case.

## 2. Two hidden selector operands at evaluated row rank thirteen

Use the exact target of two independent T1 blocks, with anchored row bank V=V1+V2, dim V=12, each V_i the six-dimensional A bank of INDEXED_FACTORIZATION_RIGIDITY. Consider the same independent-two-singleton-plus-pair five-gate kernel as HIDDEN_PRODUCT_INCIDENCE. Its fourteen centered row slots comprise two cores

    K_j=span(q_j,u_j,v_j,q_j u_j,q_j v_j),

and four additional slots t1,t2,w,z. Let W be their entire evaluated span. Assume dim W=13, and now assume BOTH q_j outside V. The sources u_j,v_j may be arbitrary in W, not necessarily in V; the other four slots and opposite bank are arbitrary. We show this sector is impossible. The previous note excluded the six-raw-visible sector; this is a different sector. Anchor normalization and the opposite paired expansion are exactly those of INDEXED_FIBRE_OBSTRUCTION.

Since W contains V, W/V is one-dimensional. Adding q_j to a hidden u_j or v_j makes that operand visible, and leaves K_j unchanged: (u_j+q_j)q_j=u_j q_j+q_j. It also leaves each fixed-opposite-selector variation space span(q_j,q_j u_j+z u_j,q_j v_j+z v_j) unchanged for either bit z. We may therefore use the visible replacements u_j,v_j below, without changing any of the extra slots or the evaluated expansion's possible core differences. This is a change of generators inside the actual core, not a separate circuit or a new local preprocessing assumption.

The two cores together span at least nine dimensions, since four extra slots must complete rank thirteen. Each core has dimension at most five, hence each has dimension at least four. Apply section 1 with h=q_j and E=span(1)+W. Both support spaces K0,K1 from that theorem must be nonzero: if K1=0, q_j u_j and q_j v_j are multiples of q_j, and if K0=0, the formula at the anchor gives q_j u_j=u_j and q_j v_j=v_j (all are centered), in either case core rank at most three. The theorem therefore localizes the compatible visible source functions and visible parts of their products to one block, say i(j). More explicitly, for each source u there is a bit e such that q_j(u+e) is centered in V_i and (1+q_j)(u+e) is in span(1)+V_i. The same holds for v. Thus K_j is contained in V_i+span(q_j). If the two localized blocks were the same, their combined span would have dimension at most six plus two, contrary to nine. Relabel so that core j is localized to block j.

Since both q_j represent the unique nonzero class of W/V, q1+q2=a1+a2 for unique centered a_i in V_i. For core i let S_i be the union of the local supports of the four functions q_i(u_i+e_i), (1+q_i)(u_i+e_i), q_i(v_i+f_i), (1+q_i)(v_i+f_i). These functions are local by section 1, including the possible constant in the zero branch. They assign a well-defined label l_i on S_i, zero on zero-branch support and one on one-branch support: on every point of the corresponding slab the actual q_i equals this label. S_i is nonempty since the core has rank at least four. On the product S1 times S2, the equality q1+q2=a1+a2 gives

    l1(x1)+a1(x1)=l2(x2)+a2(x2)=c

for a SINGLE constant c in F2. Thus q_i agrees on its relevant slab with the local affine function a_i+c. Put h'=q1+a1=q2+a2, which is centered and outside V. For each normalized source u_i, its shifted function u_i+e_i is supported on S_i. Therefore the actual equality of functions is

    q_i(u_i+e_i)=(a_i+c)(u_i+e_i).

It follows that q_i u_i=a_i u_i+c u_i+e_i h'+e_i c. The anchor forces e_i c=0; the same holds for f_i c. Also q_i u_i+e_i q_i belongs to V_i, so a_i u_i belongs to V_i. Similarly a_i v_i belongs to V_i. In other words the two hidden selector cores admit local visible replacements for their actual multiplication relations, together with a single common residual h'. This conclusion was forced by agreement on the rectangle of support slabs, not by assuming that projection preserves multiplication.

Define local cores L_i=span(a_i,u_i,v_i,a_i u_i,a_i v_i) contained in V_i. Each has dimension <=4 by the complete base profile in INDEXED_FIBRE_OBSTRUCTION (if a_i=0 it has dimension <=2). The actual combined core span K=K1+K2 lies inside L1+L2+span(h'), dimension at most nine. Its lower bound of nine therefore forces equality, both local cores have dimension four, and the four extra slots give a basis of W/K. In particular the local cores themselves are contained in K. Project within K onto L1 along L2 and h'; this is a linear projection applied ONLY to the already expanded product identities. For either fixed opposite selector bit z (including its offset), the variation space of the first group projects to

$$
D_{z+c}=\mathrm{span}(a_1,a_1u_1+(z+c)u_1,a_1v_1+(z+c)v_1),
$$

while that of the second projects to zero. The visible replacements of the original source operands made earlier leave these variation spaces unchanged.

Fix the second target column coordinate and any fibre C of the prescribed B coefficient set of the first block modulo L1. The corresponding target column differences belong to L1, and therefore to K. The basis of W/K fixes all four extra-slot coefficients on this fibre, including both opposite selector bits. Subtracting the actual centered expansions of any two columns in the fibre eliminates all extra-slot contributions. Applying the linear projection above shows C+C contained in D_(z+c) for one and the SAME bit on the entire fibre. But the complete finite base certificate (36 rank-four local triples, 144 incompatible opposite fibres) excludes this. The proof did not require the opposite bank to be visible or any restriction on local maps. Hence no five-gate independent-two-singleton-plus-pair history of evaluated row rank thirteen can have both selectors hidden, regardless of visibility of the source operands. This eliminates the both-hidden-selector possibility left outside the raw-visible exclusion of HIDDEN_PRODUCT_INCIDENCE.

## 3. Exact evidence and limits

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/hidden_selector_gluing_replay.py (seed 2026120907). Exhausts every anchored hidden function outside the full affine additive bank on Cartesian sizes (2,2),(2,3),(3,3),(3,4),(4,4): 34,988 functions, 3,060 genuine complementary support cases and 31,928 trivial-action cases. Independently reconstructs the exact A,B base sets and rechecks all 36 local cores and 144 incompatible fibres. Tests 6,000 explicitly constructed two-hidden-selector gluing fixtures on the actual 256-point two-block row domain, 24,000 fixed-bit projection checks, 4,532 rank-nine core spans, 2,999 nonzero affine-offset cases and 12,097 original hidden source replacements. These fixtures verify exact algebra, not existence of full target factorizations. PASS capture 0057ec11bc0649ec8723358b886af322; SHA-256 af578158d9d323b12a528731e0e2687942f3e0244a4da4f23c8b7b5e9be7245e. The arbitrary-dimensional action dichotomy and the conditional kernel exclusion follow from the symbolic proofs together with the complete base certificate, not random sampling. No independent verification.

The remaining one-hidden-row-direction sector has at least one visible selector and at least one hidden source operand (except configurations already excluded separately). Both selectors hidden is now impossible; all six raw source/selector functions visible was excluded before. Row rank fourteen and genuinely interacting feedback remain open. Do not infer unrestricted five-gate exclusion or superlinear lower bounds. Next narrow task: handle the mixed visible-selector/hidden-source product relation q(h+a), retaining the actual product constraint instead of treating its projection as multiplicative. A counterexample is equally informative if it realizes the exact target.

Boundary: EXACT_ONE_HIDDEN_ACTION_DICHOTOMY__TWO_HIDDEN_SELECTORS_GLUED_TO_LOCAL_VISIBLE_CORES__RANK_THIRTEEN_BOTH_HIDDEN_SELECTOR_EXCLUSION__VISIBLE_SELECTOR_HIDDEN_SOURCE_AND_INTERACTING_HISTORY_OPEN.
