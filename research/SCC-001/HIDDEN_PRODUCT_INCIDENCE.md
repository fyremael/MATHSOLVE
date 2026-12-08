# SCC-001: hidden product incidence and one-direction selector exclusion

Status: author-derived exploratory mathematics and complete finite base certificates, not independent adjudication, Lean certification or novelty assessment. Research base f4859883974ce82c350d8505a96ab44f4e73786f. Continues [indexed fibre obstruction](INDEXED_FIBRE_OBSTRUCTION.md), [hidden selector acquisition](HIDDEN_SELECTOR_ACQUISITION.md), and [five-gate indexed rigidity](FIVE_GATE_INDEXED_RIGIDITY.md). Free affine operations and arbitrary local truth functions; charge mixed ANDs; one Boolean output. This note concerns the supporting mixed-context test case, not the canonical determinant M3 obligation. It supplies a joint charge on actual hidden product directions and excludes a specified rank-loss sector of five-gate independent-selector histories. The unrestricted five-versus-six interval remains open.

## 1. A product quotient without assuming multiplicative projection

Let X be the Cartesian product of b finite sets X_i with chosen anchors. In the Boolean function algebra B_X let B_i^0 denote functions on X_i vanishing at its anchor, extended to X. The anchored function-space decomposition is the direct sum over subsets J of blocks of the tensor products of B_i^0 for i in J (the empty summand is constants). This follows by tensoring the decompositions into constants and anchored functions. Let V=direct sum_i V_i, where V_i is a subspace of B_i^0. Work in the full anchored function space, with quotient by V. Its direct-sum coordinates are the single-block quotients B_i^0/V_i and the unchanged tensor products for subsets of size at least two. There is no multiplication on this quotient being assumed. For a bank extension W containing V, let H=W/V have dimension d; it is a subspace of this quotient.

For any visible centered q,u in V, the nonlocal component of qu on a distinct pair i,j is exactly

$$
q_i\otimes u_j+u_i\otimes q_j.
$$

The cross-block map C_q:u -> this entire list has kernel V_i when nonzero q is supported on just block i; if q has at least two nonzero block components, the kernel is span(q). In the latter case, pick any two nonzero q components. Equality of the two rank-one tensors forces the corresponding u components to be proportional by the same scalar (over F2), including the zero case. Comparing every other block forces the same scalar on nonzero q components and zero on the others. The former case is immediate from the tensor injection by a nonzero q_i. In particular for a nonlocal q and a visible source subspace U with qU contained in W,

$$
\dim(U+\mathrm{span}(q))-1\leq d.
$$

Indeed C_q(U) lies in the projection of H to the pair coordinates, of dimension at most d, and rank-nullity gives the left side. If d=1, three independent visible functions q,u,v whose two products qu,qv belong to W force q to be local. This uses the actual products in W; replacing them by products of quotient projections would be invalid.

## 2. Shared hidden product incidence: a capacity of two per direction

For each block i collect an arbitrary family of visible selectors q supported on block i and visible source functions u with qu in W. Let H_i be the span in H of their product classes qu+V, including every selected pair and all linear combinations. Every such product has quotient support only on coordinates labelled {i} or {i,j}. Indeed its same-block term may leave V_i, and its external term is q_i tensor u_j; there are no higher-block products. Let E_i be the coordinate support subspace of precisely these singleton and pair coordinates. Then H_i is contained in H intersect E_i. Choose any basis in each quotient coordinate component, giving an ordinary coordinate basis of the quotient; choose d coordinates whose restrictions to H give an isomorphism to F2^d (a row information set of a basis matrix). On H intersect E_i this projection remains injective and has image supported on only the chosen coordinates belonging to E_i. Each chosen coordinate belongs to at most TWO E_i. Thus

$$
\boxed{\sum_i\dim H_i\leq 2\dim H.}
$$

This includes arbitrarily many product relations on each block, and charges their joint image, not their count. More precisely, if d_1,d_2,d_3 are the numbers of chosen coordinates of subset sizes one, two, and at least three, the sum is <=d_1+2d_2. The bound is sharp: take independent nonzero visible q_i in distinct blocks and include one hidden product q_i q_j for each selected edge of a simple graph. Different edges are independent in the quotient, and each is acquired as a product relation for either endpoint. Then the sum is exactly twice the number of selected edges. Even one edge yields a single hidden direction serving two blocks. There is no assertion that these hidden functions cost exactly one original mixed AND each; this is a terminal quotient capacity, not a universal per-gate potential. Repeated selectors on one block are deliberately charged by their union H_i, and hidden raw selectors or sources are not covered by the incidence bound.

If d=1 and nonzero product defects occur for selectors on two distinct blocks i,j, the unique nonzero class lies in E_i intersect E_j, the pair coordinate {i,j}. For fixed nonzero local selectors q_i,q_j, their cross terms in that coordinate are q_i tensor u_j and v_i tensor q_j. Equality forces both outside factors to be exactly the other selector, since the scalar field is F2. Consequently the hidden class is represented by q_i q_j itself, and W=V+span(q_i q_j). This identifies the shared direction rather than simply counting it. If two selectors on the same block share a nonzero cross defect, the same rank-one identity forces them equal and the outside source component identical. If the defect has no cross component, all the corresponding visible source functions are local to that block. These statements refer to nonzero product classes; products with zero class for a local selector necessarily have no external source component.

## 3. Exact exclusion of the one-hidden-row-direction raw-visible sector

Use T1 and its A,B coefficient sets from INDEXED_FACTORIZATION_RIGIDITY. Consider two independent T1 blocks, target centered row bank V=V_1 direct_sum V_2, dimension twelve. Suppose a five-gate kernel consists of two independent singleton selectors and one additional quadratic pair, as in INDEXED_FIBRE_OBSTRUCTION. Its fourteen formal row slots comprise two cores (q_j,u_j,v_j,q_j u_j,q_j v_j) and four extra slots (t_j=p_j+u_j v_j for each selector and w,z for the independent pair). Opposite slots are paired as in that note, with arbitrary selector offsets c_j. Normalize anchors by the permitted raw coordinate shifts there; every function discussed below is centered. Let W be the span of all fourteen evaluated row slots; W contains V. Suppose dim W=13, and that all six raw q_j,u_j,v_j are in V. No visibility assumption on the t slots, quadratic pair slots or opposite bank. We prove this entire sector impossible.

Let K_j be the evaluated core span of group j. Necessarily dim(K_1+K_2)>=9 since the four extra slots add at most four. Each core has dimension <=5. In each group q,u,v must be independent: otherwise if q=0 the core has dimension <=2; if q!=0, the raw span has dimension <=2 and multiplication by q adds at most one dimension (q^2=q), so the core dimension is <=3. Either contradicts the required total core dimension >=9. Section 1 with d=1 now forces both q_j to be local. Every fully visible core has dimension at most four by the complete base profile and localization theorem of INDEXED_FIBRE_OBSTRUCTION; a core of dimension four belongs to a single original block. If both cores are visible their combined dimension is <=8, impossible.

If precisely one core is visible, its dimension is exactly four, the other exactly five, and the two core spaces have direct sum of dimension nine. The four extra slots form a basis modulo that sum in W. In the opposite centered coefficient expansion, therefore, the quotient fixes the two opposite selector bits and the independent-pair coefficients. Fix the other target block and take any opposite fibre modulo the visible four-dimensional core. Pairwise differences within that fibre have zero extra-slot differences and, by the direct sum, zero contribution from the other core. The same D_z containment from INDEXED_FIBRE_OBSTRUCTION is necessary for this fibre. Its complete 36-triple/144-fibre base certificate excludes it. This argument does not assume that the nonvisible core or the extra slots are in V, or that the opposite bank is visible.

It remains to treat both cores nonvisible. Each must have a nonzero product class in H=W/V, since its raw functions are visible. If their local selectors occupy the same original block, every raw source's external component is either zero or the single outside vector determined by the common nonzero product class and its local selector. If that class has no cross component, all raw sources are local. If it has a cross component, section 2 forces the selectors equal and gives the SAME outside vector for both. In either case the combined core span lies in the six-dimensional original bank plus at most one outside direction plus one hidden direction, dimension <=8. This contradicts >=9.

Thus the two selectors occupy distinct blocks, say q_1 in V_1 and q_2 in V_2. Section 2 identifies the common hidden class exactly: W=V+span(h), h=q_1 q_2. For each group j and the other group l, write

    u_j=u'_j+e_j q_l,    v_j=v'_j+f_j q_l,

where the primed functions are in V_j and e_j,f_j are bits. This follows from the zero or nonzero cross projection of its actual product class. Since q_j u_j and q_j v_j are in W and h is pure cross, both local products q_j u'_j and q_j v'_j belong to V_j. Define the local cores

    W_j=span(q_j,u'_j,v'_j,q_j u'_j,q_j v'_j) <= V_j.

Each has dimension <=4 by the exact base profile. Every actual core slot belongs to W_1+W_2+span(h), because each external addition is a multiple of the other q, and each hidden term is a multiple of h. The required combined core dimension >=9 forces equality: both W_j have dimension four, their sum with span(h) has dimension nine and equals K_1+K_2. The four extra slots again form a basis modulo that sum in W. Consequently all their opposite coefficients are fixed on an opposite target fibre modulo W_1 (or W_2), holding the other target block fixed.

Subtract the centered expansions of two columns within such a fibre for W_1. Project the result onto V_1 along V_2 and the hidden span(h); this is a LINEAR projection used only on the expanded products, not assumed multiplicative. The contribution of the first core belongs to

$$
D_z=\mathrm{span}(q_1,q_1u'_1+zu'_1,q_1v'_1+zv'_1),
$$

where z is the fixed opposite selector bit plus its offset. The second core can contribute to V_1 only a multiple of q_1, since its external raw terms are multiples of q_1 and its hidden products project to zero. Thus it contributes nothing outside D_z. All extra-slot coefficients cancel. The actual target difference belongs to W_1, so it equals its projection and must lie in D_z. One and the same z must work for the whole fibre. But W_1 is a rank-four local core on the obstructed base, and the complete base fibre certificate excludes every such triple. (Rank four forces nonzero q,u',v' and unequal u',v'; their order is immaterial.) This finishes the proof.

Therefore every five-gate independent-two-singleton-plus-pair realization with evaluated row rank thirteen would need at least one of its six raw centered source/selector functions OUTSIDE the target row bank. This holds for either possible opposite rank twelve or thirteen. The previous row-visible theorem excluded row rank twelve. At row rank fourteen, two hidden dimensions are available and the present proof does not apply. Nor is the independent selector kernel a normal form for all five-gate histories. The general interval five to six remains open. The theorem excludes both the unilateral and shared hidden-product cases when the raw inputs of both cores are visible; it is not an exclusion of all one-hidden-direction embeddings.

## 4. Evidence and successor

Run PYTHONDONTWRITEBYTECODE=1 python3 research/SCC-001/hidden_product_incidence_replay.py. Exact cross-product kernel checks on 176 nonzero selectors over four block dimension profiles; 800 seeded hidden subspaces for incidence (plus five explicit edge-space controls), 18 equality instances in the combined set. Independently reconstructs the A and B coefficient sets and all 36 rank-four base cores/144 excluded opposite fibres. Checks 46,656 shared two-core variations of the coefficient identities for the localized cores, including all allowed external bits and both selector choices. These are exact finite tests; the arbitrary-dimensional incidence bound and the conditional exclusion follow from the proofs, not a random search. Seed 2026120801. PASS capture 48662e5e36d24bb2ba716117ed9afd80, SHA-256 b1da618bb268c587abe607fa955efbc5ba99a08f90e775817be56b00fb1f20d9. No independent verification.

The key distinction is between hidden product classes generated by visible sources and hidden raw inputs that can participate in nonlinear products themselves. For the former, incidence gives a sharp two-block charge rather than an unrestricted sum of local deficits. The next task is to extend to raw hidden inputs: with W=V+span(h), express q=q_0+epsilon h and u=u_0+eta h and retain the terms h(q_0 eta+u_0 epsilon+epsilon eta), rather than treating quotient projection as multiplicative. This is a different compatibility problem; the present incidence theorem does not bound it. No unrestricted six-gate or superlinear acquisition claim.

Boundary: VISIBLE_PRODUCT_QUOTIENT_INCIDENCE__SHARP_TWO_BLOCK_HIDDEN_DIRECTION_CHARGE__ONE_HIDDEN_ROW_RAW_VISIBLE_TWO_SELECTOR_EXCLUSION__HIDDEN_RAW_AND_INTERACTING_KERNELS_OPEN.
